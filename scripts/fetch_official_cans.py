# -*- coding: utf-8 -*-
"""
Descarga packshots oficiales limpios de latas y botellines usando 4 fuentes SIN 429 verificadas:
  1. japonshop.com/sitemap.xml (2.476 productos, bebidas asiáticas/exóticas/ediciones especiales)
  2. tasteofamerica.es/sitemap.xml (391 productos USA con large_default)
  3. tienda.mercadona.es/api/categories/{158,159,161,162,163}/ (refrescos de supermercado España)
  4. americanmarket.es/wp-sitemap-posts-product-1.xml + WC Store API (HTTP 200)
- Reglas ultra-estrictas anti-falsos positivos (Lata != Botella, cero multipacks, sin latas personalizadas).
- Conserva siempre las fotos reales en images/cans_real/.
- Genera hojas QA comparativas lado a lado (OFICIAL | REAL) en _work_heic/qa_official/.
"""

from __future__ import annotations

import html as html_lib
import io
import json
import re
import shutil
import sys
import unicodedata
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

PROJECT_DIR = Path(__file__).resolve().parent.parent
WORK_DIR = PROJECT_DIR / "_work_heic"
QA_DIR = WORK_DIR / "qa_official"
CANS_DIR = PROJECT_DIR / "images" / "cans"
REAL_DIR = PROJECT_DIR / "images" / "cans_real"
RESULTS_PATH = QA_DIR / "results.json"
OVERRIDES_PATH = Path(__file__).resolve().parent / "official_can_overrides.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalog_manifest import ITEMS  # noqa: E402

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "Accept": "text/html,application/xml,application/json,image/*,*/*;q=0.8",
}

PACK_WORDS = (
    "pack", "caja", "6x", "12x", "24x", "4x", "8x", "3x", "2x",
    "6-pack", "12-pack", "24-pack", "lote", "bundle", "multipack",
    "ramen", "snack", "aros", "patatas", "chips", "galleta", "caramelo",
    "chicle", "gominola", "chocolate", "helado", "salsa", "jarabe", "syrup",
    "candy", "gummies", "gum", "wrigley", "skittles", "mentos", "tic tac",
    "masticable", "piruleta", "baston", "pocky", "kitkat", "kit-kat", "mochi",
    "taza", "vaso", "bolsa", "sobre", "caja",
)

STOP_WORDS = {
    "lata", "botella", "botellin", "estandar", "standard", "sleek", "alta", "pequena",
    "ml", "cl", "oz", "fl", "sin", "con", "de", "del", "la", "el", "los", "las", "y",
    "edicion", "edition", "sabor", "original", "classic", "normal", "especial", "special",
    "limited", "limitada", "can", "bottle", "soda", "drink", "refresco", "bebida",
    "japonshop", "productos", "www", "com", "es", "large", "default", "prd",
}

SKIP_NAME_PATTERNS = (
    r"\bgonzalo\b",
    r"\badvens\b",
    r"\bfamilia\b",
    r"\bamigo",
    r"\bcompaner",
)

TARGET_W, TARGET_H = 440, 620
PAD_PCT = 0.08


def norm_text(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    s = s.lower()
    s = re.sub(r"[^a-z0-9\s-]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def tokenize(s: str) -> set[str]:
    t = norm_text(s).replace("-", " ")
    return {w for w in t.split() if len(w) >= 2 and w not in STOP_WORDS and not w.isdigit()}


def get_text(url: str, timeout: int = 12) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "ignore")


def download_bytes(url: str, timeout: int = 12) -> bytes | None:
    if not url:
        return None
    req = urllib.request.Request(url, headers={"User-Agent": HEADERS["User-Agent"], "Accept": "image/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = r.read()
        return data if len(data) >= 2500 else None
    except Exception:
        return None


def frame_can_canvas(raw_bytes: bytes) -> Image.Image | None:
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
    non_white = np.any(arr < 244, axis=2)
    ys, xs = np.where(non_white)
    if ys.size > 400 and xs.size > 400:
        y0, y1 = int(ys.min()), int(ys.max())
        x0, x1 = int(xs.min()), int(xs.max())
        if (y1 - y0) >= 0.18 * h and (x1 - x0) >= 0.12 * w:
            rgb = rgb.crop((x0, y0, x1 + 1, y1 + 1))

    iw = int(round(TARGET_W * (1.0 - 2.0 * PAD_PCT)))
    ih = int(round(TARGET_H * (1.0 - 2.0 * PAD_PCT)))
    rgb.thumbnail((iw, ih), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (TARGET_W, TARGET_H), (255, 255, 255))
    canvas.paste(rgb, ((TARGET_W - rgb.width) // 2, (TARGET_H - rgb.height) // 2))
    return canvas


def load_japonshop_catalog() -> list[dict[str, str]]:
    out = []
    try:
        xml = get_text("https://www.japonshop.com/sitemap.xml", timeout=15)
        for m in re.finditer(r"<url>(.*?)</url>", xml, re.S):
            blk = m.group(1)
            ml = re.search(r"<loc>([^<]+)</loc>", blk)
            mi = re.search(r"<image:loc>([^<]+)</image:loc>", blk)
            if not ml or not mi:
                continue
            loc, img = ml.group(1), mi.group(1)
            if "/bebidas/" not in loc:
                continue
            slug = loc.rsplit("/", 1)[-1].replace("-", " ")
            out.append({"title": slug, "img": img, "host": "japonshop.com"})
    except Exception as e:
        print("WARN japonshop:", e)
    return out


def load_taste_catalog() -> list[dict[str, str]]:
    out = []
    try:
        xml = get_text("https://www.tasteofamerica.es/sitemap.xml", timeout=15)
        for m in re.finditer(r"<url>(.*?)</url>", xml, re.S):
            blk = m.group(1)
            ml = re.search(r"<loc>([^<]+)</loc>", blk)
            mi = re.search(r"<image:loc>([^<]+)</image:loc>", blk)
            if not ml or not mi:
                continue
            loc, img = ml.group(1), mi.group(1)
            slug = loc.rsplit("/", 1)[-1].replace(".html", "").replace("-", " ")
            if not any(b in slug.lower() for b in ("coca", "coke", "fanta", "sprite", "pepsi", "dr pepper", "monster", "mountain dew", "root beer", "a&w", "arizona", "calypso", "schweppes", "canada dry", "minute maid", "powerade", "gatorade", "prime", "ramune", "crush", "sunkist", "mug", "barq", "7up", "seven up", "chupa", "ocean", "jarritos", "fresca", "mellow", "pibb", "warheads", "faygo")):
                continue
            out.append({"title": slug, "img": img, "host": "tasteofamerica.es"})
    except Exception as e:
        print("WARN tasteofamerica:", e)
    return out


def load_mercadona_catalog() -> list[dict[str, str]]:
    out = []
    for cat_id in (158, 159, 161, 162, 163):
        try:
            d = json.loads(get_text(f"https://tienda.mercadona.es/api/categories/{cat_id}/", timeout=10))
            for sc in d.get("categories", []):
                for p in sc.get("products", []):
                    name = str(p.get("display_name") or "").strip()
                    pk = p.get("packaging") or ""
                    pi = p.get("price_instructions") or {}
                    usize = pi.get("unit_size")
                    fmt = pi.get("size_format") or ""
                    # Omitir multipacks
                    if pi.get("pack_size") and float(pi.get("total_units") or 1) > 1:
                        continue
                    thumb = str(p.get("thumbnail") or "").strip()
                    if not thumb:
                        continue
                    if "imgix.net" in thumb:
                        thumb = thumb.split("?")[0] + "?fit=fill&bg=ffffff&h=620&w=440"
                    size_s = f"{int(round(float(usize) * 1000))}ml" if usize and fmt == "l" else (f"{usize}{fmt}" if usize else "")
                    out.append({
                        "title": f"{name} {pk} {size_s}".strip(),
                        "img": thumb,
                        "host": "mercadona.es",
                    })
        except Exception as e:
            print(f"WARN mercadona cat {cat_id}:", e)
    return out


def load_americanmarket_catalog() -> list[dict[str, str]]:
    out = []
    try:
        xml = get_text("https://americanmarket.es/wp-sitemap-posts-product-1.xml", timeout=12)
        locs = re.findall(r"<loc>([^<]+)</loc>", xml)
        drink_locs = [u for u in locs if any(b in u.lower() for b in ("coca", "coke", "fanta", "sprite", "pepsi", "pepper", "monster", "dew", "arizona", "calypso", "crush", "sunkist", "jarritos", "prime", "ramune", "faygo", "warheads", "chupa", "7up", "schweppes"))]
        for u in drink_locs[:120]:
            try:
                body = get_text(u, timeout=6)
                m_og = re.search(r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)', body, re.I)
                m_t = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
                if m_og and m_t:
                    t = html_lib.unescape(re.sub(r"<[^>]+>", "", m_t.group(1))).strip()
                    out.append({"title": t, "img": html_lib.unescape(m_og.group(1)), "host": "americanmarket.es"})
            except Exception:
                continue
    except Exception as e:
        print("WARN americanmarket:", e)
    return out


def score_can(cand: dict[str, str], it: dict[str, Any]) -> float:
    tn = norm_text(cand["title"])
    if any(pw in tn for pw in PACK_WORDS):
        return -999.0

    is_bottle = it.get("format_type", "lata") != "lata"
    if is_bottle:
        if ("lata" in tn or " can " in f" {tn} ") and ("botell" not in tn and "bottle" not in tn):
            return -999.0
    else:
        if ("botell" in tn or "bottle" in tn or "cristal" in tn or "pet" in tn) and ("lata" not in tn and "can" not in tn):
            return -999.0

    brand_toks = tokenize(it.get("brand", ""))
    title_toks = tokenize(cand["title"])
    if brand_toks:
        ok_brand = bool(brand_toks & title_toks) or ("coca" in brand_toks and "coke" in title_toks) or ("pepper" in brand_toks and "dr" in title_toks)
        if not ok_brand:
            return -999.0

    target_str = f"{it.get('name', '')} {it.get('variant', '')} {it.get('edition', '')}"
    tr_map = {
        "naranja": "orange", "limon": "lemon", "fresa": "strawberry", "uva": "grape",
        "sandia": "watermelon", "melocoton": "peach", "cereza": "cherry", "pina": "pineapple",
        "manzana": "apple", "frambuesa": "raspberry", "vainilla": "vanilla", "lima": "lime",
        "mango": "mango", "pomelo": "grapefruit", "crema": "cream", "coco": "coconut",
        "orange": "naranja", "lemon": "limon", "strawberry": "fresa", "grape": "uva",
        "watermelon": "sandia", "peach": "melocoton", "cherry": "cereza", "pineapple": "pina",
        "apple": "manzana", "vanilla": "vainilla", "lime": "lima", "grapefruit": "pomelo",
        "labubu": "labubu", "star wars": "star wars", "halloween": "halloween",
    }
    tnorm = norm_text(target_str)
    for k, v in tr_map.items():
        if k in tnorm:
            target_str += f" {v}"

    t_toks = tokenize(target_str) - brand_toks - {"coca", "coke", "cola"}
    overlap = t_toks & title_toks

    # Si es una edición/colaboración (Star Wars, Labubu, Halloween, Oreo, Marshmello, etc.) EXIGIR ese token exacto!
    edition_n = norm_text(it.get("edition", ""))
    if edition_n and edition_n not in ("estandar", "normal", "regular", ""):
        ed_toks = tokenize(edition_n) - brand_toks
        if ed_toks and not (ed_toks & title_toks):
            return -999.0

    if t_toks and not overlap:
        return -999.0

    score = 26.0
    if t_toks:
        score += 46.0 * (len(overlap) / max(1, min(len(t_toks), 4)))
    else:
        score += 20.0

    # Zero / sin azúcar debe coincidir
    want_zero = any(z in tnorm for z in ("zero", "sin azucar", "light", "diet", "sugar free"))
    cand_zero = any(z in tn for z in ("zero", "sin azucar", "light", "diet", "sugar free"))
    if want_zero != cand_zero:
        score -= 30.0

    # Volumen exacto
    vol = it.get("volume_ml")
    if vol and re.search(rf"\b{vol}\s*ml\b", tn):
        score += 12.0

    # País / idioma (evitar poner lata española si la de Gonzalo es Japón/China/USA)
    cl = norm_text(it.get("country_lang", ""))
    if ("china" in cl or "japon" in cl or "jp" in cl) and cand["host"] == "japonshop.com":
        score += 10.0
    elif ("china" in cl or "japon" in cl) and cand["host"] == "mercadona.es":
        score -= 30.0
    if ("ee uu" in cl or "usa" in cl) and cand["host"] in ("tasteofamerica.es", "americanmarket.es"):
        score += 10.0
    elif ("ee uu" in cl or "usa" in cl) and cand["host"] == "mercadona.es":
        score -= 30.0

    return score


def get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for p in (r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\arial.ttf"):
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()


def generate_qa_sheets(matched: list[dict[str, Any]]) -> None:
    QA_DIR.mkdir(parents=True, exist_ok=True)
    for old in QA_DIR.glob("qa_cans_*.jpg"):
        old.unlink()
    if not matched:
        return
    cols, rows_per_page = 4, 5
    per_page = cols * rows_per_page
    cw, ch = 360, 260
    fb, fs = get_font(12), get_font(10)

    for page in range((len(matched) + per_page - 1) // per_page):
        chunk = matched[page * per_page : (page + 1) * per_page]
        sheet = Image.new("RGB", (cols * cw, rows_per_page * ch), (18, 22, 30))
        draw = ImageDraw.Draw(sheet)
        for i, rec in enumerate(chunk):
            r, c = divmod(i, cols)
            x0, y0 = c * cw, r * ch
            cid = rec["id"]

            draw.rectangle([x0 + 8, y0 + 6, x0 + 174, y0 + 206], fill=(246, 247, 250))
            off_p = CANS_DIR / f"{cid}.jpg"
            if off_p.exists():
                im_o = Image.open(off_p).convert("RGB")
                im_o.thumbnail((156, 192), Image.Resampling.LANCZOS)
                sheet.paste(im_o, (x0 + 8 + (166 - im_o.width) // 2, y0 + 6 + (200 - im_o.height) // 2))

            draw.rectangle([x0 + 184, y0 + 6, x0 + 352, y0 + 206], fill=(32, 36, 46))
            real_p = REAL_DIR / f"{cid}.jpg"
            if real_p.exists():
                im_r = Image.open(real_p).convert("RGB")
                im_r.thumbnail((156, 192), Image.Resampling.LANCZOS)
                sheet.paste(im_r, (x0 + 184 + (168 - im_r.width) // 2, y0 + 6 + (200 - im_r.height) // 2))

            draw.text((x0 + 8, y0 + 210), f"{cid} ({rec['score']:.0f}) · {rec['host'][:18]}", fill=(90, 225, 145), font=fb)
            nm = f"{rec['brand']} — {rec['name']}"
            if len(nm) > 50:
                nm = nm[:49] + "…"
            draw.text((x0 + 8, y0 + 226), nm, fill=(235, 238, 245), font=fs)
            mt = rec.get("matched_title", "")
            if len(mt) > 52:
                mt = mt[:51] + "…"
            draw.text((x0 + 8, y0 + 240), mt, fill=(145, 160, 185), font=fs)
            draw.rectangle([x0, y0, x0 + cw - 1, y0 + ch - 1], outline=(55, 62, 78), width=1)
        out = QA_DIR / f"qa_cans_{page + 1}.jpg"
        sheet.save(out, "JPEG", quality=84, optimize=True)
    print(f"QA sheets de latas generadas en {QA_DIR}")


def main() -> None:
    CANS_DIR.mkdir(parents=True, exist_ok=True)
    REAL_DIR.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)

    for it in ITEMS:
        cid = it["id"]
        rp, cp = REAL_DIR / f"{cid}.jpg", CANS_DIR / f"{cid}.jpg"
        if not rp.exists() and cp.exists():
            shutil.copy2(cp, rp)

    print("Indexando catálogos sin rate-limit (japonshop, tasteofamerica, mercadona, americanmarket)...")
    pool: list[dict[str, str]] = []
    j_cat = load_japonshop_catalog()
    t_cat = load_taste_catalog()
    m_cat = load_mercadona_catalog()
    a_cat = load_americanmarket_catalog()
    pool.extend(j_cat)
    pool.extend(t_cat)
    pool.extend(m_cat)
    pool.extend(a_cat)
    print(f"  japonshop={len(j_cat)} | tasteofamerica={len(t_cat)} | mercadona={len(m_cat)} | americanmarket={len(a_cat)} | total={len(pool)}")

    overrides: dict[str, Any] = {}
    if OVERRIDES_PATH.exists():
        overrides = json.loads(OVERRIDES_PATH.read_text(encoding="utf-8"))

    # Scoring por lata
    all_cands: dict[str, list[dict[str, Any]]] = {}
    for it in ITEMS:
        cid = it["id"]
        ov = overrides.get(cid)
        if ov and ov.get("skip"):
            all_cands[cid] = []
            continue
        if ov and ov.get("image_url"):
            all_cands[cid] = [{"score": 999.0, "host": "override", "title": ov.get("title", it["name"]), "url": ov["image_url"]}]
            continue
        nn = norm_text(f"{it.get('name', '')} {it.get('distinguishing_details', '')}")
        if any(re.search(pat, nn) for pat in SKIP_NAME_PATTERNS):
            all_cands[cid] = []
            continue
        cands = []
        for p in pool:
            sc = score_can(p, it)
            if sc >= 54.0:
                cands.append({"score": round(sc, 2), "host": p["host"], "title": p["title"], "url": p["img"]})
        cands.sort(key=lambda c: -c["score"])
        all_cands[cid] = cands[:5]

    used_urls: set[str] = set()
    chosen: dict[str, dict[str, Any] | None] = {}
    for cid in sorted(all_cands.keys(), key=lambda c: -(all_cands[c][0]["score"] if all_cands[c] else -1)):
        picked = None
        for cand in all_cands[cid]:
            bu = cand["url"].split("?")[0]
            if bu in used_urls and cand["host"] != "override":
                continue
            picked = cand
            used_urls.add(bu)
            break
        chosen[cid] = picked

    def _dl_one(it: dict[str, Any]) -> dict[str, Any]:
        cid = it["id"]
        cand = chosen.get(cid)
        out_p, real_p = CANS_DIR / f"{cid}.jpg", REAL_DIR / f"{cid}.jpg"
        if cand:
            raw_b = download_bytes(cand["url"])
            if raw_b:
                im = frame_can_canvas(raw_b)
                if im is not None:
                    im.save(out_p, "JPEG", quality=86, optimize=True)
                    return {
                        "id": cid, "brand": it["brand"], "name": it["name"],
                        "status": "official", "score": cand["score"], "host": cand["host"],
                        "matched_title": cand["title"], "url": cand["url"],
                    }
        if real_p.exists():
            shutil.copy2(real_p, out_p)
        return {
            "id": cid, "brand": it["brand"], "name": it["name"],
            "status": "personal", "score": 0, "host": "", "matched_title": "", "url": "",
        }

    final_results: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(_dl_one, it) for it in ITEMS]
        for fut in as_completed(futs):
            final_results.append(fut.result())

    final_results.sort(key=lambda r: r["id"])
    RESULTS_PATH.write_text(json.dumps(final_results, ensure_ascii=False, indent=2), encoding="utf-8")
    matched = [r for r in final_results if r["status"] == "official"]
    generate_qa_sheets(matched)
    print(f"RESULTADO LATAS: {len(matched)}/{len(final_results)} candidatas oficiales descargadas para QA visual.")


if __name__ == "__main__":
    main()
