# -*- coding: utf-8 -*-
"""
Ronda 2 de packshots oficiales para mis-latas (conservando intactas las 14 ya verificadas):
  1. Consum API (estructura corregida: d['catalog']['products'] + imageURL /600x600/ con fallback /300x300/).
  2. 4 nuevas tiendas Shopify verificadas vía sitemap_products_*.xml (secuencial, 0.8s pausa, cacheado).
  3. Open Food Facts v2 (reintento con pausa suave 0.8s).
- Genera hojas QA SOLO de las nuevas en _work_heic/qa_official/qa_cans_r2_*.jpg.
"""

from __future__ import annotations

import html as html_lib
import json
import re
import sys
import urllib.parse
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_cans_sitemaps as fcs  # noqa: E402
from catalog_manifest import ITEMS  # noqa: E402

CANS_DIR = fcs.CANS_DIR
REAL_DIR = fcs.REAL_DIR
QA_DIR = fcs.QA_DIR
RESULTS_PATH = fcs.RESULTS_PATH

EXTRA_SHOPIFY = [
    "candyfunhouse.ca",
    "exoticsnackguys.com",
    "snackathonfoods.com",
    "sodafinder.com",
]


def load_consum_fixed() -> list[dict[str, str]]:
    queries = [
        "fanta", "coca cola", "coca-cola", "mahou", "san miguel",
        "dr pepper", "jack daniels", "ballantines", "aquarius", "sprite",
    ]
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for q in queries:
        url = f"https://tienda.consum.es/api/rest/V1.0/catalog/searcher/products?q={urllib.parse.quote(q)}&limit=40"
        txt = fcs.fetch_cached(url, "json", 0.5)
        if not txt:
            continue
        try:
            d = json.loads(txt)
        except Exception:
            continue
        prods = (d.get("catalog") or {}).get("products") or d.get("products") or []
        for p in prods:
            pd = p.get("productData") or {}
            name = str(pd.get("name") or "").strip()
            brand = str((pd.get("brand") or {}).get("name") or "").strip()
            fmt = str(pd.get("format") or "").strip()
            img_u = str(pd.get("imageURL") or "").strip()
            if not img_u:
                continue
            title = f"{brand} {name} {fmt}".strip()
            tn = fcs.norm_text(title)
            if any(sb in tn for sb in fcs.STORE_BRANDS):
                continue
            if any(pw in tn for pw in fcs.PACK_WORDS):
                continue
            if re.search(r"\b(pack|6\s*u|12\s*u|24\s*u|x\s*6|x\s*12|x\s*24|botella\s*2\s*l|1\.5\s*l|1,5\s*l|2\s*l)\b", tn):
                continue
            bu = img_u.split("?")[0]
            if bu in seen:
                continue
            seen.add(bu)
            out.append({"title": title, "tn": tn, "img": img_u, "host": "consum.es"})
    print(f"  [consum.es] {len(out)} productos de marca (estructura corregida)")
    return out


def load_extra_shopify() -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for host in EXTRA_SHOPIFY:
        if fcs.RATE_LIMIT_HIT:
            break
        idx_xml = fcs.fetch_cached(f"https://{host}/sitemap.xml", "xml", 0.8)
        if not idx_xml:
            continue
        pmaps = [html_lib.unescape(u) for u in re.findall(r"<loc>([^<]*sitemap_products[^<]*)</loc>", idx_xml, re.I)]
        cnt = 0
        for mu in pmaps:
            if fcs.RATE_LIMIT_HIT:
                break
            xml = fcs.fetch_cached(mu, "xml", 0.8)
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
                tn = fcs.norm_text(title)
                if not any(bk in tn for bk in fcs.BRAND_KEYWORDS):
                    continue
                if any(pw in tn for pw in fcs.PACK_WORDS):
                    continue
                seen.add(bu)
                out.append({"title": title, "tn": tn, "img": img_u, "host": host})
                cnt += 1
        print(f"  [{host}] {len(pmaps)} mapas -> {cnt} latas/refrescos")
    return out


def load_off_retry() -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for btag, psize in [("fanta", 60), ("dr-pepper", 30), ("mahou", 20), ("san-miguel", 20)]:
        url = (
            f"https://world.openfoodfacts.org/api/v2/search"
            f"?brands_tags={btag}&fields=product_name,brands,quantity,image_front_url,packaging_tags&page_size={psize}"
        )
        txt = fcs.fetch_cached(url, "json", 0.8)
        if not txt:
            continue
        try:
            d = json.loads(txt)
        except Exception:
            continue
        for p in d.get("products") or []:
            img_u = str(p.get("image_front_url") or "").strip().replace(".400.jpg", ".jpg")
            if not img_u:
                continue
            title = f"{p.get('brands','')} {p.get('product_name','')} {p.get('quantity','')} {' '.join(p.get('packaging_tags') or [])}".strip()
            tn = fcs.norm_text(title)
            if any(sb in tn for sb in fcs.STORE_BRANDS) or any(pw in tn for pw in fcs.PACK_WORDS):
                continue
            bu = img_u.split("?")[0]
            if bu not in seen:
                seen.add(bu)
                out.append({"title": title, "tn": tn, "img": img_u, "host": "openfoodfacts"})
    print(f"  [openfoodfacts retry] {len(out)} productos")
    return out


def generate_r2_qa(new_recs: list[dict[str, Any]]) -> None:
    for old in QA_DIR.glob("qa_cans_r2_*.jpg"):
        old.unlink()
    if not new_recs:
        return
    cols, rows = 4, 5
    per_page = cols * rows
    cw, ch = 360, 260
    fb, fs = fcs.get_font(12), fcs.get_font(10)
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
            draw.text((x0 + 8, y0 + 226), f"{rec['brand']} — {rec['name']}"[:50], fill=(235, 238, 245), font=fs)
            draw.text((x0 + 8, y0 + 240), rec["matched_title"][:52], fill=(145, 160, 185), font=fs)
            draw.rectangle([x0, y0, x0 + cw - 1, y0 + ch - 1], outline=(55, 62, 78), width=1)
        out = QA_DIR / f"qa_cans_r2_{page + 1}.jpg"
        sheet.save(out, "JPEG", quality=85, optimize=True)
        print(f"QA R2 cans sheet: {out.name} ({len(chunk)} items)")


def main() -> None:
    results = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in results}
    used_urls = {r["url"].split("?")[0] for r in results if r.get("status") == "official" and r.get("url")}
    pending = [it for it in ITEMS if by_id.get(it["id"], {}).get("status") != "official"]
    print(f"R2 Latas — Oficiales: {len(ITEMS) - len(pending)} | Pendientes: {len(pending)}")

    pool: list[dict[str, str]] = []
    pool.extend(load_consum_fixed())
    pool.extend(load_extra_shopify())
    pool.extend(load_off_retry())
    print(f"Pool R2 bebidas: {len(pool)}")

    cands_map: dict[str, list[dict[str, Any]]] = {}
    for it in pending:
        cid = it["id"]
        nn = fcs.norm_text(f"{it.get('name', '')} {it.get('distinguishing_details', '')}")
        if any(re.search(pat, nn) for pat in fcs.SKIP_NAME_PATTERNS):
            cands_map[cid] = []
            continue
        cands = []
        for p in pool:
            if p["img"].split("?")[0] in used_urls:
                continue
            sc = fcs.score_can(p, it)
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

    print(f"Descargando {len(picked)} nuevas latas R2...")
    new_recs: list[dict[str, Any]] = []
    items_by_id = {it["id"]: it for it in ITEMS}
    for cid, cand in sorted(picked.items()):
        it = items_by_id[cid]
        url = cand["url"]
        raw_b = None
        if "/300x300/" in url:
            raw_b = fcs.download_bytes(url.replace("/300x300/", "/600x600/"))
        if not raw_b:
            raw_b = fcs.download_bytes(url)
        if not raw_b:
            continue
        im = fcs.frame_can(raw_b)
        if im is None:
            continue
        im.save(CANS_DIR / f"{cid}.jpg", "JPEG", quality=86, optimize=True)
        rec = {
            "id": cid, "brand": it["brand"], "name": it["name"],
            "status": "official", "score": cand["score"], "host": cand["host"],
            "matched_title": cand["title"], "url": url,
        }
        by_id[cid] = rec
        new_recs.append(rec)

    out_list = [by_id[it["id"]] for it in ITEMS]
    RESULTS_PATH.write_text(json.dumps(out_list, ensure_ascii=False, indent=2), encoding="utf-8")
    generate_r2_qa(new_recs)
    tot_off = sum(1 for r in out_list if r["status"] == "official")
    print(f"LISTO LATAS R2: +{len(new_recs)} nuevas | Total oficiales: {tot_off}/{len(ITEMS)} | 429={fcs.RATE_LIMIT_HIT}")


if __name__ == "__main__":
    main()
