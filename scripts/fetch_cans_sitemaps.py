# -*- coding: utf-8 -*-
"""
Maximiza packshots oficiales EXACTOS para las 122 latas aún en "personal":
  1. 6 tiendas Shopify de sodas/bebidas exóticas vía sitemap_products_*.xml (secuencial, 0.8s pausa, cacheado).
  2. Consum API España (HTTP 200 verificado).
  3. Open Food Facts v2 API (HTTP 200 verificado, rechazando marcas blancas).
- NO toca las 6 latas ya verificadas como "official".
- Reglas ultra-estrictas: Lata != Botella, cero multipacks, edición/personaje exacto, Zero/Sin Azúcar exacto.
- Genera hojas QA SOLO de las nuevas en _work_heic/qa_official/qa_cans_new_*.jpg.
"""

from __future__ import annotations

import hashlib
import html as html_lib
import io
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

PROJECT_DIR = Path(__file__).resolve().parent.parent
WORK_DIR = PROJECT_DIR / "_work_heic"
SITEMAP_DIR = WORK_DIR / "sitemaps"
QA_DIR = WORK_DIR / "qa_official"
CANS_DIR = PROJECT_DIR / "images" / "cans"
REAL_DIR = PROJECT_DIR / "images" / "cans_real"
RESULTS_PATH = QA_DIR / "results.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalog_manifest import ITEMS  # noqa: E402

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "Accept": "application/xml,application/json,text/xml,*/*;q=0.8",
}

SHOPIFY_HOSTS = [
    "exoticblvd.com",
    "sodapoponline.com",
    "exoticpop.com",
    "poppin-candy.com",
    "candymail.co.uk",
    "sugoimart.com",
]

STORE_BRANDS = ("hacendado", "consum", "carrefour", "dia ", "freeway", "auchan", "eroski", "lidl", "aldi", "mercadona", "el corte ingles")

PACK_WORDS = (
    "pack", "caja", "6x", "12x", "24x", "4x", "8x", "3x", "2x",
    "6-pack", "12-pack", "24-pack", "4-pack", "8-pack", "lote", "bundle", "multipack",
    "case of", "box of", "ramen", "snack", "chips", "patatas", "galleta", "caramelo",
    "chicle", "gominola", "chocolate", "helado", "salsa", "jarabe", "syrup",
    "candy", "gummies", "gum", "cookie", "mints", "jelly", "lip balm", "shirt", "hat",
    "hoodie", "glass", "mug", "mini fridge", "fridge", "plush", "sticker", "mystery",
    "box", "crate", "sampler", "variety", "set of", "sorbet", "ice cream", "popcorn",
)

STOP_WORDS = {
    "lata", "botella", "botellin", "estandar", "standard", "sleek", "alta", "pequena",
    "ml", "cl", "oz", "fl", "sin", "con", "de", "del", "la", "el", "los", "las", "y",
    "edicion", "edition", "sabor", "original", "classic", "normal", "especial", "special",
    "limited", "limitada", "can", "bottle", "soda", "drink", "refresco", "bebida", "usa",
    "uk", "japan", "jp", "china", "eu", "europe", "imported", "import", "american",
    "single", "each", "diseno", "logo", "vertical", "clasica", "clasico", "dis", "ed",
    "pose", "flavor", "flavour", "japanese", "chinese", "korean", "thai", "spanish",
}

SKIP_NAME_PATTERNS = (r"\bgonzalo\b", r"\badvens\b", r"\bfamilia\b", r"\bamigo", r"\bcompaner")

BRAND_KEYWORDS = (
    "coca", "coke", "fanta", "dr pepper", "pepper", "ocean bomb", "duff",
    "mahou", "san miguel", "jack daniel", "ballantine",
)

TR_MAP = {
    "naranja": "orange", "limon": "lemon", "fresa": "strawberry", "uva": "grape",
    "sandia": "watermelon", "melocoton": "peach", "cereza": "cherry", "pina": "pineapple",
    "manzana": "apple", "frambuesa": "raspberry", "vainilla": "vanilla", "lima": "lime",
    "mango": "mango", "pomelo": "grapefruit", "crema": "cream", "coco": "coconut",
    "lichi": "lychee", "lychee": "lichi", "verde": "green", "azul": "blue",
    "tropical": "tropical", "frutas": "fruit", "bosque": "berry", "arandano": "blueberry",
    "platano": "banana", "maracuya": "passion", "kiwi": "kiwi", "pera": "pear",
    "orange": "naranja", "lemon": "limon", "strawberry": "fresa", "grape": "uva",
    "watermelon": "sandia", "peach": "melocoton", "cherry": "cereza", "pineapple": "pina",
    "apple": "manzana", "vanilla": "vainilla", "lime": "lima", "grapefruit": "pomelo",
    "spiced": "spiced", "oreo": "oreo", "beetlejuice": "beetlejuice", "rosalia": "rosalia",
    "marshmello": "marshmello", "y3000": "y3000", "starlight": "starlight",
    "dreamworld": "dreamworld", "intergalactic": "intergalactic", "move": "move",
    "kwave": "wave", "halloween": "halloween", "chucky": "chucky",
    "cafeina": "caffeine", "caffeine": "cafeina", "azucar": "sugar", "sugar": "azucar",
}

TARGET_W, TARGET_H = 440, 620
PAD_PCT = 0.08
RATE_LIMIT_HIT = False


def norm_text(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    s = s.lower()
    s = re.sub(r"[^a-z0-9\s-]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def tokenize(s: str) -> set[str]:
    t = norm_text(s).replace("-", " ")
    return {w for w in t.split() if len(w) >= 2 and w not in STOP_WORDS and not w.isdigit()}


def expand(toks: set[str]) -> set[str]:
    out = set(toks)
    for w in toks:
        if w in TR_MAP:
            out.add(TR_MAP[w])
    return out


def fetch_cached(url: str, ext: str = "xml", pause: float = 0.8) -> str | None:
    global RATE_LIMIT_HIT
    SITEMAP_DIR.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()
    cp = SITEMAP_DIR / f"{key}.{ext}"
    if cp.exists() and cp.stat().st_size > 40:
        return cp.read_text(encoding="utf-8", errors="ignore")
    if ext == "xml" and RATE_LIMIT_HIT:
        return None
    time.sleep(pause)
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=16) as r:
            raw = r.read()
        txt = raw.decode("utf-8", "ignore")
        cp.write_text(txt, encoding="utf-8")
        return txt
    except urllib.error.HTTPError as e:
        print(f"  HTTP {e.code} en {url[:72]}")
        if e.code == 429 and ext == "xml":
            RATE_LIMIT_HIT = True
        return None
    except Exception as e:
        print(f"  ERR en {url[:72]}: {str(e)[:50]}")
        return None


def load_shopify_drinks() -> list[dict[str, str]]:
    global RATE_LIMIT_HIT
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for host in SHOPIFY_HOSTS:
        if RATE_LIMIT_HIT:
            break
        idx_xml = fetch_cached(f"https://{host}/sitemap.xml", "xml", 0.8)
        if not idx_xml:
            continue
        pmaps = [html_lib.unescape(u) for u in re.findall(r"<loc>([^<]*sitemap_products[^<]*)</loc>", idx_xml, re.I)]
        cnt = 0
        for mu in pmaps:
            if RATE_LIMIT_HIT:
                break
            xml = fetch_cached(mu, "xml", 0.8)
            if not xml:
                continue
            for blk in re.findall(r"<url>(.*?)</url>", xml, re.S):
                m_loc = re.search(r"<loc>([^<]+)</loc>", blk)
                m_img = re.search(r"<image:loc>([^<]+)</image:loc>", blk)
                if not m_img:
                    continue
                img_u = html_lib.unescape(m_img.group(1)).strip()
                if img_u.startswith("//"):
                    img_u = "https:" + img_u
                bu = img_u.split("?")[0]
                if bu in seen:
                    continue
                m_t = re.search(r"<image:title>([^<]*)</image:title>", blk)
                title = html_lib.unescape(m_t.group(1)).strip() if m_t else ""
                if not title and m_loc:
                    title = html_lib.unescape(m_loc.group(1)).rsplit("/", 1)[-1].replace("-", " ")
                tn = norm_text(title)
                if not any(bk in tn for bk in BRAND_KEYWORDS):
                    continue
                if any(pw in tn for pw in PACK_WORDS):
                    continue
                seen.add(bu)
                out.append({"title": title, "tn": tn, "img": img_u, "host": host})
                cnt += 1
        print(f"  [{host}] {len(pmaps)} mapas -> {cnt} latas/refrescos")
    return out


def load_consum_drinks() -> list[dict[str, str]]:
    queries = [
        "coca cola lata", "coca cola zero lata", "coca cola light", "fanta lata",
        "fanta zero lata", "dr pepper", "mahou lata", "san miguel lata",
        "jack daniels coca cola", "ballantines cola",
    ]
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for q in queries:
        url = f"https://tienda.consum.es/api/rest/V1.0/catalog/searcher/products?q={urllib.parse.quote(q)}&limit=30"
        txt = fetch_cached(url, "json", 0.5)
        if not txt:
            continue
        try:
            d = json.loads(txt)
        except Exception:
            continue
        for p in d.get("products") or []:
            pd = p.get("productData") or {}
            name = str(pd.get("name") or "").strip()
            brand = str((pd.get("brand") or {}).get("name") or "").strip()
            fmt = str(pd.get("format") or "").strip()
            img_u = str(pd.get("imageURL") or "").strip()
            if not img_u and pd.get("media"):
                img_u = str((pd["media"][0] or {}).get("url") or "").strip()
            if not img_u:
                continue
            title = f"{brand} {name} {fmt}".strip()
            tn = norm_text(title)
            if any(sb in tn for sb in STORE_BRANDS):
                continue
            if any(pw in tn for pw in PACK_WORDS):
                continue
            if re.search(r"\b(pack|6\s*u|12\s*u|24\s*u|x\s*6|x\s*12|x\s*24|botella\s*2l|1\.5l|1,5l|2l)\b", tn):
                continue
            bu = img_u.split("?")[0]
            if bu in seen:
                continue
            seen.add(bu)
            out.append({"title": title, "tn": tn, "img": img_u, "host": "consum.es"})
    print(f"  [consum.es] {len(out)} productos de marca")
    return out


def load_off_drinks() -> list[dict[str, str]]:
    brands = [
        ("coca-cola", 60),
        ("fanta", 60),
        ("dr-pepper", 30),
        ("ocean-bomb", 40),
        ("duff", 20),
    ]
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for btag, psize in brands:
        url = (
            f"https://world.openfoodfacts.org/api/v2/search"
            f"?brands_tags={btag}&fields=product_name,brands,quantity,image_front_url,packaging_tags&page_size={psize}"
        )
        txt = fetch_cached(url, "json", 0.7)
        if not txt:
            continue
        try:
            d = json.loads(txt)
        except Exception:
            continue
        for p in d.get("products") or []:
            img_u = str(p.get("image_front_url") or "").strip()
            if not img_u:
                continue
            # Preferir imagen de alta resolución (.400. -> .full. o dejar .400.)
            img_u = img_u.replace(".400.jpg", ".jpg")
            name = str(p.get("product_name") or "").strip()
            brand = str(p.get("brands") or "").strip()
            qty = str(p.get("quantity") or "").strip()
            pk = " ".join(p.get("packaging_tags") or [])
            title = f"{brand} {name} {qty} {pk}".strip()
            tn = norm_text(title)
            if any(sb in tn for sb in STORE_BRANDS):
                continue
            if any(pw in tn for pw in PACK_WORDS):
                continue
            bu = img_u.split("?")[0]
            if bu in seen:
                continue
            seen.add(bu)
            out.append({"title": title, "tn": tn, "img": img_u, "host": "openfoodfacts"})
    print(f"  [openfoodfacts] {len(out)} productos con foto frontal")
    return out


def score_can(cand: dict[str, str], it: dict[str, Any]) -> float:
    tn = cand["tn"]
    if any(sb in tn for sb in STORE_BRANDS):
        return -999.0
    if any(pw in tn for pw in PACK_WORDS):
        return -999.0

    is_bottle = it.get("format_type", "lata") != "lata"
    if is_bottle:
        if ("lata" in tn or re.search(r"\bcan\b|\bcans\b", tn)) and not ("botell" in tn or "bottle" in tn):
            return -999.0
    else:
        if ("botell" in tn or "bottle" in tn or "pet " in tn or "glass" in tn or "cristal" in tn or "1l" in tn or "2l" in tn or "1.5l" in tn) and not ("lata" in tn or re.search(r"\bcan\b", tn)):
            return -999.0

    brand_n = norm_text(it.get("brand", ""))
    brand_toks = tokenize(brand_n)
    title_toks = tokenize(tn)

    # Marca exacta
    if "coca" in brand_n and "jack" in brand_n:
        if not ("jack" in tn and ("coca" in tn or "coke" in tn)):
            return -999.0
    elif "coca" in brand_n:
        if not ("coca" in tn or "coke" in tn):
            return -999.0
    elif "fanta" in brand_n:
        if "fanta" not in tn:
            return -999.0
    elif "pepper" in brand_n:
        if not ("dr pepper" in tn or ("pepper" in tn and "dr" in tn)):
            return -999.0
    elif "ocean" in brand_n:
        if "ocean bomb" not in tn:
            return -999.0
    elif "ballantine" in brand_n:
        if "ballantine" not in tn:
            return -999.0
    elif "mahou" in brand_n:
        if "mahou" not in tn:
            return -999.0
    elif "san miguel" in brand_n:
        if "san miguel" not in tn:
            return -999.0
    elif "duff" in brand_n:
        if "duff" not in tn:
            return -999.0
    elif brand_toks and not (brand_toks & title_toks):
        return -999.0

    # Ediciones especiales obligatorias
    ed_n = norm_text(it.get("edition", ""))
    name_n = norm_text(it.get("name", ""))
    if ed_n and ed_n not in ("estandar", "normal", "regular", ""):
        ed_toks = expand(tokenize(ed_n)) - brand_toks - {"fifa", "world", "cup"}
        if "fifa" in ed_n or "world cup" in ed_n:
            if not any(k in tn for k in ("fifa", "world cup", "copa", "mundial")):
                return -999.0
        elif ed_toks and not (ed_toks & expand(title_toks)):
            return -999.0
    # Para colaboraciones concretas en el nombre (Star Wars personajes, Marvel personajes, Creations)
    for must_tok in ("beetlejuice", "yoda", "vader", "leia", "maul", "kylo", "chewbacca", "oreo", "rosalia", "marshmello", "y3000", "starlight", "dreamworld", "intergalactic", "labubu", "xbox", "goku", "vegeta", "trunks", "buu", "frieza", "wolverine", "deadpool", "iron man", "hulk", "thor", "black widow", "daredevil", "scarlet", "captain", "supercan", "eurocopa", "nintendo"):
        if must_tok in name_n and must_tok not in tn:
            return -999.0

    # Sabor / variante
    target_toks = expand(tokenize(f"{it.get('name', '')} {it.get('variant', '')}")) - brand_toks - {"coca", "coke", "cola", "fanta", "dr", "pepper"}
    overlap = target_toks & expand(title_toks)
    if target_toks and not overlap:
        return -999.0

    score = 26.0
    if target_toks:
        score += 48.0 * (len(overlap) / max(1, min(len(target_toks), 4)))

    # Zero / Light / Sin Cafeína estrictos
    want_zero = any(z in name_n for z in ("zero", "sin azucar", "sugar free"))
    cand_zero = any(z in tn for z in ("zero", "sin azucar", "sugar free"))
    if want_zero != cand_zero:
        score -= 32.0

    want_light = ("light" in name_n) or ("diet" in name_n)
    cand_light = ("light" in tn) or ("diet" in tn)
    if want_light != cand_light:
        score -= 30.0

    want_ncaf = ("cafeina" in name_n) or ("caffeine" in name_n)
    cand_ncaf = ("cafeina" in tn) or ("caffeine" in tn)
    if want_ncaf != cand_ncaf:
        score -= 28.0

    vol = it.get("volume_ml")
    if vol and re.search(rf"\b{vol}\s*ml\b", tn):
        score += 12.0

    # País/idioma coherente
    cl = norm_text(it.get("country_lang", ""))
    if ("china" in cl or "japon" in cl or "jp" in cl) and cand["host"] == "sugoimart.com":
        score += 10.0
    if ("ee uu" in cl or "usa" in cl) and cand["host"] in ("exoticblvd.com", "exoticpop.com", "sodapoponline.com", "poppin-candy.com", "candymail.co.uk"):
        score += 8.0
    if ("china" in cl or "japon" in cl or "tailandia" in cl or "vietnam" in cl) and cand["host"] == "consum.es":
        score -= 30.0

    return score


def download_bytes(url: str) -> bytes | None:
    if "cdn.shopify.com" in url and "width=" not in url:
        sep = "&" if "?" in url else "?"
        url = f"{url}{sep}width=640"
    req = urllib.request.Request(url, headers={"User-Agent": HEADERS["User-Agent"], "Accept": "image/*"})
    try:
        with urllib.request.urlopen(req, timeout=12) as r:
            b = r.read()
        return b if len(b) >= 2800 else None
    except Exception:
        return None


def frame_can(raw_bytes: bytes) -> Image.Image | None:
    try:
        im = Image.open(io.BytesIO(raw_bytes))
        if im.mode in ("RGBA", "LA", "P"):
            rgba = im.convert("RGBA")
            bg = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
            bg.alpha_composite(rgba)
            rgb = bg.convert("RGB")
        else:
            rgb = im.convert("RGB")
    except Exception:
        return None
    w, h = rgb.size
    if w < 220 or h < 220 or max(w / h, h / w) > 2.8:
        return None
    arr = np.asarray(rgb, dtype=np.uint8)
    nw = np.any(arr < 244, axis=2)
    ys, xs = np.where(nw)
    if ys.size > 400 and xs.size > 400:
        y0, y1, x0, x1 = int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())
        if (y1 - y0) >= 0.18 * h and (x1 - x0) >= 0.12 * w:
            rgb = rgb.crop((x0, y0, x1 + 1, y1 + 1))
    iw = int(round(TARGET_W * (1.0 - 2.0 * PAD_PCT)))
    ih = int(round(TARGET_H * (1.0 - 2.0 * PAD_PCT)))
    rgb.thumbnail((iw, ih), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (TARGET_W, TARGET_H), (255, 255, 255))
    canvas.paste(rgb, ((TARGET_W - rgb.width) // 2, (TARGET_H - rgb.height) // 2))
    return canvas


def get_font(sz: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for p in (r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\arial.ttf"):
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            continue
    return ImageFont.load_default()


def generate_new_qa(new_recs: list[dict[str, Any]]) -> None:
    for old in QA_DIR.glob("qa_cans_new_*.jpg"):
        old.unlink()
    if not new_recs:
        return
    cols, rows = 4, 5
    per_page = cols * rows
    cw, ch = 360, 260
    fb, fs = get_font(12), get_font(10)
    for page in range((len(new_recs) + per_page - 1) // per_page):
        chunk = new_recs[page * per_page : (page + 1) * per_page]
        sheet = Image.new("RGB", (cols * cw, rows * ch), (18, 22, 30))
        draw = ImageDraw.Draw(sheet)
        for i, rec in enumerate(chunk):
            r, c = divmod(i, cols)
            x0, y0 = c * cw, r * ch
            cid = rec["id"]
            draw.rectangle([x0 + 8, y0 + 6, x0 + 174, y0 + 206], fill=(246, 247, 250))
            op = CANS_DIR / f"{cid}.jpg"
            if op.exists():
                io_ = Image.open(op).convert("RGB")
                io_.thumbnail((156, 192), Image.Resampling.LANCZOS)
                sheet.paste(io_, (x0 + 8 + (166 - io_.width) // 2, y0 + 6 + (200 - io_.height) // 2))
            draw.rectangle([x0 + 184, y0 + 6, x0 + 352, y0 + 206], fill=(32, 36, 46))
            rp = REAL_DIR / f"{cid}.jpg"
            if rp.exists():
                ir = Image.open(rp).convert("RGB")
                ir.thumbnail((156, 192), Image.Resampling.LANCZOS)
                sheet.paste(ir, (x0 + 184 + (168 - ir.width) // 2, y0 + 6 + (200 - ir.height) // 2))
            draw.text((x0 + 8, y0 + 210), f"{cid} ({rec['score']:.0f}) · {rec['host'][:18]}", fill=(90, 225, 145), font=fb)
            nm = f"{rec['brand']} — {rec['name']}"[:50]
            mt = rec["matched_title"][:52]
            draw.text((x0 + 8, y0 + 226), nm, fill=(235, 238, 245), font=fs)
            draw.text((x0 + 8, y0 + 240), mt, fill=(145, 160, 185), font=fs)
            draw.rectangle([x0, y0, x0 + cw - 1, y0 + ch - 1], outline=(55, 62, 78), width=1)
        out = QA_DIR / f"qa_cans_new_{page + 1}.jpg"
        sheet.save(out, "JPEG", quality=85, optimize=True)
        print(f"QA NEW cans sheet: {out.name} ({len(chunk)} items)")


def main() -> None:
    results = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in results}
    used_urls = {r["url"].split("?")[0] for r in results if r.get("status") == "official" and r.get("url")}
    pending = [it for it in ITEMS if by_id.get(it["id"], {}).get("status") != "official"]
    print(f"Latas ya oficiales: {len(ITEMS) - len(pending)} | Pendientes: {len(pending)}")

    pool: list[dict[str, str]] = []
    pool.extend(load_shopify_drinks())
    pool.extend(load_consum_drinks())
    pool.extend(load_off_drinks())
    print(f"Pool total bebidas: {len(pool)}")

    cands_map: dict[str, list[dict[str, Any]]] = {}
    for it in pending:
        cid = it["id"]
        nn = norm_text(f"{it.get('name', '')} {it.get('distinguishing_details', '')}")
        if any(re.search(pat, nn) for pat in SKIP_NAME_PATTERNS):
            cands_map[cid] = []
            continue
        cands = []
        for p in pool:
            if p["img"].split("?")[0] in used_urls:
                continue
            sc = score_can(p, it)
            if sc >= 56.0:
                cands.append({"score": round(sc, 2), "host": p["host"], "title": p["title"], "url": p["img"]})
        cands.sort(key=lambda c: -c["score"])
        cands_map[cid] = cands[:5]

    picked: dict[str, dict[str, Any]] = {}
    new_used = set(used_urls)
    for cid in sorted(cands_map.keys(), key=lambda c: -(cands_map[c][0]["score"] if cands_map[c] else -1)):
        for c in cands_map[cid]:
            bu = c["url"].split("?")[0]
            if bu in new_used:
                continue
            picked[cid] = c
            new_used.add(bu)
            break

    print(f"Descargando {len(picked)} nuevas latas oficiales candidatas...")
    new_recs: list[dict[str, Any]] = []
    items_by_id = {it["id"]: it for it in ITEMS}
    for cid, cand in sorted(picked.items()):
        it = items_by_id[cid]
        raw_b = download_bytes(cand["url"])
        if not raw_b:
            continue
        im = frame_can(raw_b)
        if im is None:
            continue
        im.save(CANS_DIR / f"{cid}.jpg", "JPEG", quality=86, optimize=True)
        rec = {
            "id": cid, "brand": it["brand"], "name": it["name"],
            "status": "official", "score": cand["score"], "host": cand["host"],
            "matched_title": cand["title"], "url": cand["url"],
        }
        by_id[cid] = rec
        new_recs.append(rec)

    out_list = [by_id[it["id"]] for it in ITEMS]
    RESULTS_PATH.write_text(json.dumps(out_list, ensure_ascii=False, indent=2), encoding="utf-8")
    generate_new_qa(new_recs)
    tot_off = sum(1 for r in out_list if r["status"] == "official")
    print(f"LISTO LATAS SITEMAPS: +{len(new_recs)} nuevas | Total oficiales: {tot_off}/{len(ITEMS)} | 429={RATE_LIMIT_HIT}")


if __name__ == "__main__":
    main()
