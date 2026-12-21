# -*- coding: utf-8 -*-
"""
Construye el catálogo final:
1. Recorta cada lata/botellín desde _work_heic/raw/ a images/cans/lata-XXX.jpg (alto 640px, JPEG q=85).
2. Calcula CanFingerprint v1 (356 floats L2-normalizados en espacio OKLab cilíndrico).
3. Escribe data/catalog.json.
4. Genera sw.js con la lista precache actualizada (100% offline en iPhone).
5. Genera _work_heic/qa_bed_map.jpg y _work_heic/qa_sheet_*.jpg para inspección visual 1:1.
6. Con --verify valida integridad, pesos y test de autorrecuperación (top-1 >= 95%).
"""

from __future__ import annotations

import json
import math
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

PROJECT_DIR = Path(__file__).resolve().parent.parent
WORK_DIR = PROJECT_DIR / "_work_heic"
RAW_DIR = WORK_DIR / "raw"
CANS_DIR = PROJECT_DIR / "images" / "cans"
REAL_DIR = PROJECT_DIR / "images" / "cans_real"
QA_RESULTS_PATH = WORK_DIR / "qa_official" / "results.json"
DATA_DIR = PROJECT_DIR / "data"
CATALOG_PATH = DATA_DIR / "catalog.json"
SW_PATH = PROJECT_DIR / "sw.js"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalog_manifest import ITEMS  # noqa: E402

TARGET_CAN_H = 640
FP_W, FP_H = 64, 128
FP_LEN = 356  # 180 + 48 + 128


def _srgb_to_linear(c: np.ndarray) -> np.ndarray:
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _rgb_to_oklab(rgb01: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    lin = _srgb_to_linear(rgb01)
    r, g, b = lin[..., 0], lin[..., 1], lin[..., 2]
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_ = np.cbrt(np.maximum(l, 0.0))
    m_ = np.cbrt(np.maximum(m, 0.0))
    s_ = np.cbrt(np.maximum(s, 0.0))
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    bb = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    return L, a, bb


def compute_fingerprint(im: Image.Image) -> list[float]:
    """CanFingerprint v1 — exactamente idéntico a js/visual-match.js."""
    small = im.convert("RGB").resize((FP_W, FP_H), Image.Resampling.BILINEAR)
    arr = np.asarray(small, dtype=np.float32) / 255.0
    L, a, b = _rgb_to_oklab(arr)

    # Región central para normalización robusta de iluminación
    L_c = L[8:120, 6:58]
    a_c = a[8:120, 6:58]
    b_c = b[8:120, 6:58]
    p10 = float(np.percentile(L_c, 10))
    p90 = float(np.percentile(L_c, 90))
    span = max(p90 - p10, 0.15)
    L_norm = np.clip((L - p10) / span * 0.70 + 0.15, 0.0, 1.0)
    a_med = float(np.median(a_c))
    b_med = float(np.median(b_c))
    a_norm = a - 0.5 * a_med
    b_norm = b - 0.5 * b_med

    # Máscara cilíndrica horizontal
    xs = np.arange(FP_W, dtype=np.float32)
    wx = np.sqrt(np.sin(math.pi * (xs + 0.5) / FP_W))  # (64,)

    feats: list[float] = []

    # 1) Rejilla espacial OKLab 6 cols x 10 rows sobre x in [4..59], y in [6..121] -> 180
    x0, x1 = 4, 60
    y0, y1 = 6, 122
    gw, gh = 6, 10
    for ry in range(gh):
        sy0 = y0 + (ry * (y1 - y0)) // gh
        sy1 = y0 + ((ry + 1) * (y1 - y0)) // gh
        for rx in range(gw):
            sx0 = x0 + (rx * (x1 - x0)) // gw
            sx1 = x0 + ((rx + 1) * (x1 - x0)) // gw
            w_patch = wx[sx0:sx1][None, :]
            w_sum = float(np.sum(w_patch) * (sy1 - sy0))
            if w_sum <= 1e-6:
                feats.extend([0.0, 0.0, 0.0])
            else:
                ml = float(np.sum(L_norm[sy0:sy1, sx0:sx1] * w_patch)) / w_sum
                ma = float(np.sum(a_norm[sy0:sy1, sx0:sx1] * w_patch)) / w_sum
                mb = float(np.sum(b_norm[sy0:sy1, sx0:sx1] * w_patch)) / w_sum
                feats.extend([ml * 0.75, ma * 2.3, mb * 2.3])

    # 2) Histograma cromático zonal 4 bandas x 12 bins -> 48
    bands = 4
    for bi in range(bands):
        by0 = 6 + (bi * 116) // bands
        by1 = 6 + ((bi + 1) * 116) // bands
        hist = np.zeros(12, dtype=np.float32)
        Lp = L_norm[by0:by1, 4:60]
        ap = a_norm[by0:by1, 4:60]
        bp = b_norm[by0:by1, 4:60]
        wp = wx[4:60][None, :]
        chroma = np.hypot(ap, bp)

        ach = chroma < 0.035
        if np.any(ach):
            La = Lp[ach]
            wa = np.broadcast_to(wp, Lp.shape)[ach]
            hist[0] += float(np.sum(wa[La < 0.32]))
            hist[1] += float(np.sum(wa[(La >= 0.32) & (La <= 0.68)]))
            hist[2] += float(np.sum(wa[La > 0.68]))
        chr_mask = ~ach
        if np.any(chr_mask):
            wc = np.broadcast_to(wp, Lp.shape)[chr_mask]
            cc = chroma[chr_mask]
            ang = np.arctan2(bp[chr_mask], ap[chr_mask])  # [-pi, pi]
            norm_ang = (ang + math.pi) / (2.0 * math.pi)  # [0, 1)
            bins = np.clip((norm_ang * 9.0).astype(np.int32), 0, 8) + 3
            wts = wc * (0.5 + 4.0 * cc)
            for k in range(3, 12):
                hist[k] += float(np.sum(wts[bins == k]))

        h_sum = float(np.sum(hist))
        if h_sum > 1e-6:
            hist = (hist / h_sum) * 1.35
        feats.extend(hist.tolist())

    # 3) Gradientes orientados Sobel 4 cols x 8 rows x 4 orientaciones -> 128
    gx = np.zeros_like(L_norm)
    gy = np.zeros_like(L_norm)
    gx[1:-1, 1:-1] = (
        -L_norm[:-2, :-2] + L_norm[:-2, 2:]
        - 2.0 * L_norm[1:-1, :-2] + 2.0 * L_norm[1:-1, 2:]
        - L_norm[2:, :-2] + L_norm[2:, 2:]
    )
    gy[1:-1, 1:-1] = (
        -L_norm[:-2, :-2] - 2.0 * L_norm[:-2, 1:-1] - L_norm[:-2, 2:]
        + L_norm[2:, :-2] + 2.0 * L_norm[2:, 1:-1] + L_norm[2:, 2:]
    )
    mag = np.hypot(gx, gy)
    ang = np.mod(np.arctan2(gy, gx), math.pi)  # [0, pi)
    obins = np.clip((ang / math.pi * 4.0).astype(np.int32), 0, 3)

    hog = np.zeros(128, dtype=np.float32)
    idx = 0
    for ry in range(8):
        sy0 = 6 + (ry * 116) // 8
        sy1 = 6 + ((ry + 1) * 116) // 8
        for rx in range(4):
            sx0 = 4 + (rx * 56) // 4
            sx1 = 4 + ((rx + 1) * 56) // 4
            mp = mag[sy0:sy1, sx0:sx1]
            op = obins[sy0:sy1, sx0:sx1]
            for o in range(4):
                hog[idx + o] = float(np.sum(mp[op == o]))
            idx += 4
    hog_norm = float(np.linalg.norm(hog))
    if hog_norm > 1e-6:
        hog = (hog / hog_norm) * 0.85
    feats.extend(hog.tolist())

    vec = np.asarray(feats, dtype=np.float32)
    assert vec.shape == (FP_LEN,), f"Longitud inesperada: {vec.shape}"
    norm = float(np.linalg.norm(vec))
    if norm > 1e-8:
        vec = vec / norm
    return [round(float(x), 4) for x in vec]


def get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in (r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\arial.ttf"):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def build_sw(version_tag: str, can_files: list[str]) -> None:
    core_assets = [
        "./",
        "./index.html",
        "./manifest.webmanifest",
        "./css/styles.css",
        "./js/visual-match.js",
        "./js/db.js",
        "./js/sync.js",
        "./js/gemini.js",
        "./js/app.js",
        "./data/catalog.json",
        "./icons/icon-192.png",
        "./icons/icon-512.png",
        "./icons/apple-touch-icon.png",
    ]
    all_assets = core_assets + [f"./{p}" for p in sorted(can_files)]
    assets_json = json.dumps(all_assets, ensure_ascii=False, indent=2)

    sw_code = f"""/* Service Worker offline-first — generado automáticamente por scripts/build_catalog.py */
const CACHE_NAME = 'mis-latas-{version_tag}';
const PRECACHE_URLS = {assets_json};

self.addEventListener('install', (event) => {{
  event.waitUntil((async () => {{
    const cache = await caches.open(CACHE_NAME);
    const batchSize = 20;
    for (let i = 0; i < PRECACHE_URLS.length; i += batchSize) {{
      const slice = PRECACHE_URLS.slice(i, i + batchSize);
      await Promise.allSettled(slice.map((u) => cache.add(u)));
    }}
    self.skipWaiting();
  }})());
}});

self.addEventListener('activate', (event) => {{
  event.waitUntil((async () => {{
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k !== CACHE_NAME && k.startsWith('mis-latas-')).map((k) => caches.delete(k)));
    await self.clients.claim();
  }})());
}});

self.addEventListener('message', (event) => {{
  if (event.data && event.data.type === 'SKIP_WAITING') {{
    self.skipWaiting();
  }}
}});

self.addEventListener('fetch', (event) => {{
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Nunca interceptar APIs externas (GitHub Sync, Gemini API, CDNs)
  if (url.origin !== self.location.origin) return;

  // Para catalog.json e index.html: network-first rápido con fallback inmediato a caché offline
  const isDynamicMeta = url.pathname.endsWith('/data/catalog.json') || url.pathname.endsWith('/index.html') || url.pathname.endsWith('/');
  if (isDynamicMeta) {{
    event.respondWith((async () => {{
      const cache = await caches.open(CACHE_NAME);
      try {{
        const fresh = await fetch(req);
        if (fresh && fresh.ok) cache.put(req, fresh.clone());
        return fresh;
      }} catch {{
        return (await cache.match(req)) || (await cache.match('./index.html'));
      }}
    }})());
    return;
  }}

  // Para imágenes, JS, CSS e iconos: cache-first ultrarrápido
  event.respondWith((async () => {{
    const cache = await caches.open(CACHE_NAME);
    const hit = await cache.match(req);
    if (hit) return hit;
    try {{
      const resp = await fetch(req);
      if (resp && resp.ok) cache.put(req, resp.clone());
      return resp;
    }} catch {{
      return new Response('', {{ status: 503, statusText: 'Offline' }});
    }}
  }})());
}});
"""
    SW_PATH.write_text(sw_code, encoding="utf-8")


def generate_qa_bed_map(items: list[dict]) -> None:
    bed_path = RAW_DIR / "IMG_4934.jpg"
    if not bed_path.exists():
        return
    im = Image.open(bed_path).convert("RGB")
    im.thumbnail((2000, 1500), Image.Resampling.LANCZOS)
    # Recortar la zona de la cama (y: 38%..88%) para verlo grande
    w, h = im.size
    y_off_pct = 38.0
    y_end_pct = 86.0
    crop_box = (int(w * 0.08), int(h * y_off_pct / 100), int(w * 0.90), int(h * y_end_pct / 100))
    crop = im.crop(crop_box)
    cw, ch = crop.size
    draw = ImageDraw.Draw(crop)
    font = get_font(13)

    x_off_pct, x_end_pct = 8.0, 90.0
    for it in items:
        num = it["id"].replace("lata-", "")
        for idx, (bx, by) in enumerate(it.get("bed_pts", [])):
            px = int((bx - x_off_pct) / (x_end_pct - x_off_pct) * cw)
            py = int((by - y_off_pct) / (y_end_pct - y_off_pct) * ch)
            color = (0, 255, 140) if idx == 0 else (255, 220, 0)
            r = 10
            draw.ellipse([px - r, py - r, px + r, py + r], fill=color, outline=(0, 0, 0), width=2)
            txt = f"{int(num)}" if idx == 0 else f"{int(num)}b"
            tw = len(txt) * 7
            draw.text((px - tw // 2, py - 7), txt, fill=(0, 0, 0), font=font)

    crop.save(WORK_DIR / "qa_bed_map.jpg", "JPEG", quality=88)


def generate_qa_sheets(items: list[dict]) -> None:
    per_sheet = 36
    cols = 6
    tw, th = 280, 390
    font_b = get_font(14)
    font_s = get_font(12)

    for s_idx in range(0, len(items), per_sheet):
        chunk = items[s_idx : s_idx + per_sheet]
        rows = (len(chunk) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * th), (18, 20, 26))
        draw = ImageDraw.Draw(sheet)
        for i, it in enumerate(chunk):
            cx = (i % cols) * tw
            cy = (i // cols) * th
            img_p = PROJECT_DIR / it["image"]
            if img_p.exists():
                cim = Image.open(img_p).convert("RGB")
                cim.thumbnail((tw - 20, th - 84), Image.Resampling.LANCZOS)
                sheet.paste(cim, (cx + (tw - cim.width) // 2, cy + 8))
            qty = f" x{it['quantity']}" if it.get("quantity", 1) > 1 else ""
            draw.text((cx + 8, cy + th - 68), f"{it['id']} · {it['grid_pos']}{qty}", fill=(255, 220, 80), font=font_b)
            name = it["name"]
            if len(name) > 33:
                name = name[:32] + "…"
            draw.text((cx + 8, cy + th - 48), name, fill=(240, 244, 248), font=font_s)
            cl = it["country_lang"]
            if len(cl) > 33:
                cl = cl[:32] + "…"
            draw.text((cx + 8, cy + th - 28), f"{cl} · {it['volume_ml']}ml", fill=(150, 195, 255), font=font_s)
            draw.rectangle([cx, cy, cx + tw - 1, cy + th - 1], outline=(55, 62, 78), width=1)
        out = WORK_DIR / f"qa_sheet_{s_idx // per_sheet + 1}.jpg"
        sheet.save(out, "JPEG", quality=86)


def run_verify(catalog: dict[str, Any]) -> None:
    items = catalog["items"]
    print(f"Verificando {len(items)} entradas...")
    errors: list[str] = []
    total_bytes = 0
    exif_hits = 0
    fps = []

    for it in items:
        img_p = PROJECT_DIR / it["image"]
        if not img_p.exists():
            errors.append(f"Falta imagen: {it['image']}")
            continue
        sz = img_p.stat().st_size
        total_bytes += sz
        if sz > 160 * 1024:
            errors.append(f"Imagen muy pesada ({sz // 1024} KB): {it['image']}")
        im_chk = Image.open(img_p)
        if im_chk.getexif() and len(im_chk.getexif()) > 0:
            exif_hits += 1
        fp = it.get("fingerprint", [])
        if len(fp) != FP_LEN:
            errors.append(f"Fingerprint longitud {len(fp)} != {FP_LEN}: {it['id']}")
            continue
        arr = np.asarray(fp, dtype=np.float32)
        if not np.all(np.isfinite(arr)):
            errors.append(f"NaN/Inf en fingerprint: {it['id']}")
            continue
        norm = float(np.linalg.norm(arr))
        if abs(norm - 1.0) > 0.02:
            errors.append(f"Norma L2 fuera de rango ({norm:.4f}): {it['id']}")
        fps.append(arr)

    mat = np.vstack(fps)  # (N, 356)
    rng = np.random.default_rng(42)
    hits_top1 = 0
    hits_top3 = 0
    for idx, it in enumerate(items):
        src_rel = it.get("real_image") or it["image"]
        src_p = PROJECT_DIR / src_rel
        im = Image.open(src_p if src_p.exists() else (PROJECT_DIR / it["image"])).convert("RGB")
        w, h = im.size
        # Perturbación realista: ±5% crop + brillo/color ±15%
        dx = int(w * rng.uniform(0.0, 0.055))
        dy = int(h * rng.uniform(0.0, 0.055))
        rx = int(w * rng.uniform(0.0, 0.055))
        ry = int(h * rng.uniform(0.0, 0.055))
        p_im = im.crop((dx, dy, w - rx, h - ry))
        p_im = ImageEnhance.Brightness(p_im).enhance(float(rng.uniform(0.82, 1.18)))
        p_im = ImageEnhance.Contrast(p_im).enhance(float(rng.uniform(0.88, 1.14)))
        p_im = ImageEnhance.Color(p_im).enhance(float(rng.uniform(0.85, 1.15)))
        q = np.asarray(compute_fingerprint(p_im), dtype=np.float32)
        sims = mat @ q
        order = np.argsort(-sims)
        if int(order[0]) == idx:
            hits_top1 += 1
        if idx in order[:3]:
            hits_top3 += 1

    # Revisar fugas de usuario/secretos y referencias a fingerprint.js
    tracked = []
    try:
        tracked = subprocess.check_output(["git", "-C", str(PROJECT_DIR), "ls-files"], text=True).splitlines()
    except Exception:
        pass
    all_chk = set(tracked) | {"index.html", "sw.js", "js/app.js", "js/visual-match.js", "css/styles.css", "scripts/step1_render_grids.py"}
    leaks = []
    fp_refs = []
    for f in sorted(all_chk):
        pf = PROJECT_DIR / f
        if not pf.exists() or f.lower().endswith((".jpg", ".png", ".jpeg", ".json")):
            continue
        if f == "scripts/build_catalog.py":
            continue
        txt = pf.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"(AIza[0-9A-Za-z\-_]{20,}|ghp_[0-9A-Za-z]{20,}|github_pat_[0-9A-Za-z_]{20,}|gmmvk|@gmail\.com)", txt, re.I):
            leaks.append(f)
        if "fingerprint.js" in txt:
            fp_refs.append(f)

    t1 = hits_top1 / len(items) * 100.0
    t3 = hits_top3 / len(items) * 100.0
    total_units = sum(int(i.get("quantity", 1)) for i in items)
    off_cnt = sum(1 for i in items if i.get("image_source") == "official")
    print(f"Entradas únicas: {len(items)} | Unidades físicas totales: {total_units} | Oficiales: {off_cnt} | Personales: {len(items) - off_cnt}")
    print(f"Peso total imágenes (display): {total_bytes / (1024 * 1024):.2f} MB (media {total_bytes / len(items) / 1024:.1f} KB/lata)")
    print(f"Self-retrieval perturbado (real_image): Top-1 = {hits_top1}/{len(items)} ({t1:.1f}%) | Top-3 = {hits_top3}/{len(items)} ({t3:.1f}%)")
    print(f"Imágenes con EXIF: {exif_hits} | Fugas/secretos: {leaks} | Refs fingerprint.js: {fp_refs}")
    if total_bytes > 18 * 1024 * 1024:
        errors.append(f"Peso total supera 18 MB: {total_bytes / (1024 * 1024):.2f} MB")
    if errors or exif_hits or leaks or fp_refs:
        print("ERRORES:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)
    if t1 < 95.0:
        print(f"AVISO: Top-1 ({t1:.1f}%) por debajo del 95% objetivo.")
        raise SystemExit(2)
    print("VERIFICACIÓN OK.")


def main() -> None:
    verify_only = "--verify" in sys.argv
    if verify_only and CATALOG_PATH.exists():
        cat = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
        run_verify(cat)
        return

    CANS_DIR.mkdir(parents=True, exist_ok=True)
    REAL_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    qa_map: dict[str, dict[str, Any]] = {}
    if QA_RESULTS_PATH.exists():
        for rec in json.loads(QA_RESULTS_PATH.read_text(encoding="utf-8")):
            qa_map[rec["id"]] = rec

    src_cache: dict[str, Image.Image] = {}
    out_items: list[dict[str, Any]] = []
    can_rel_files: list[str] = []
    off_cnt = 0

    for it in ITEMS:
        cid = it["id"]
        rel_img = f"images/cans/{cid}.jpg"
        rel_real = f"images/cans_real/{cid}.jpg"
        out_path = PROJECT_DIR / rel_img
        real_path = PROJECT_DIR / rel_real

        # Generar recorte real desde raw si aún no existe respaldo
        if not real_path.exists():
            src_name = it["src"]
            if src_name not in src_cache:
                src_cache[src_name] = Image.open(RAW_DIR / src_name).convert("RGB")
            src_im = src_cache[src_name]
            w, h = src_im.size
            x1, y1, x2, y2 = it["box"]
            crop_box = (
                max(0, int(round(w * x1 / 100.0))),
                max(0, int(round(h * y1 / 100.0))),
                min(w, int(round(w * x2 / 100.0))),
                min(h, int(round(h * y2 / 100.0))),
            )
            crop = src_im.crop(crop_box)
            rot = float(it.get("rotate_deg", 0.0))
            if abs(rot) > 0.1:
                crop = crop.rotate(rot, resample=Image.Resampling.BICUBIC, expand=True)
            cw, ch = crop.size
            scale = TARGET_CAN_H / max(ch, 1)
            nw = max(120, int(round(cw * scale)))
            crop = crop.resize((nw, TARGET_CAN_H), Image.Resampling.LANCZOS)
            crop.save(real_path, "JPEG", quality=84, optimize=True)

        qa_rec = qa_map.get(cid, {})
        if qa_rec.get("status") == "official" and out_path.exists():
            img_source = "official"
            off_cnt += 1
        else:
            img_source = "personal"
            out_path.write_bytes(real_path.read_bytes())

        can_rel_files.append(rel_img)
        fp_im = Image.open(real_path).convert("RGB")
        fp = compute_fingerprint(fp_im)

        entry = {
            "id": cid,
            "grid_pos": it["grid_pos"],
            "brand": it["brand"],
            "name": it["name"],
            "variant": it["variant"],
            "edition": it["edition"],
            "format_type": it["format_type"],
            "container": it["container"],
            "volume_ml": it["volume_ml"],
            "country_lang": it["country_lang"],
            "colors": it["colors"],
            "quantity": int(it.get("quantity", 1)),
            "distinguishing_details": it["distinguishing_details"],
            "image": rel_img,
            "real_image": rel_real,
            "image_source": img_source,
            "fingerprint": fp,
        }
        out_items.append(entry)

    # Limpiar posibles imágenes sobrantes
    valid_names = {Path(p).name for p in can_rel_files}
    for old_f in CANS_DIR.glob("*.jpg"):
        if old_f.name not in valid_names:
            old_f.unlink()

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    version_tag = datetime.now(timezone.utc).strftime("v%Y%m%d%H%M")
    catalog = {
        "schema": "mis-latas-v1",
        "fingerprint_version": "oklab-cyl-356-v1",
        "generated_at": now_iso,
        "version": version_tag,
        "total_unique": len(out_items),
        "total_units": sum(i["quantity"] for i in out_items),
        "items": out_items,
    }
    CATALOG_PATH.write_text(json.dumps(catalog, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    build_sw(version_tag, can_rel_files)
    print(f"LISTO LATAS: {len(out_items)} modelos | oficiales={off_cnt} | personal={len(out_items)-off_cnt} | SW={version_tag}")
    if "--verify" in sys.argv:
        run_verify(catalog)


if __name__ == "__main__":
    main()
