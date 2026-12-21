# -*- coding: utf-8 -*-
"""Convierte los 18 .HEIC de la colección a JPEG limpios y a versiones con rejilla 0-100%."""

from __future__ import annotations

import glob
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

SRC_DIR = Path(os.environ.get("LATAS_SRC_DIR", Path(__file__).resolve().parent.parent / "_work_heic" / "heic"))
PROJECT_DIR = Path(__file__).resolve().parent.parent
WORK_DIR = PROJECT_DIR / "_work_heic"
RAW_DIR = WORK_DIR / "raw"
GRID_DIR = WORK_DIR / "grid"

MAX_GRID_DIM = 1800


def get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in (
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\consolab.ttf",
        r"C:\Windows\Fonts\arial.ttf",
    ):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def draw_grid(im: Image.Image, label: str) -> Image.Image:
    w, h = im.size
    scale = min(1.0, MAX_GRID_DIM / max(w, h))
    gw, gh = int(round(w * scale)), int(round(h * scale))
    base = im.resize((gw, gh), Image.Resampling.LANCZOS).convert("RGBA")

    overlay = Image.new("RGBA", (gw, gh), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    font_edge = get_font(max(16, int(min(gw, gh) * 0.017)))
    font_inner = get_font(max(12, int(min(gw, gh) * 0.012)))
    font_title = get_font(max(22, int(min(gw, gh) * 0.025)))

    # Líneas finas cada 2.5%
    for step in range(25, 1000, 25):
        p = step / 10.0
        if step % 50 == 0:
            continue
        x = int(round(gw * p / 100.0))
        y = int(round(gh * p / 100.0))
        draw.line([(x, 0), (x, gh)], fill=(0, 255, 255, 55), width=1)
        draw.line([(0, y), (gw, y)], fill=(0, 255, 255, 55), width=1)

    # Líneas principales cada 5% (más fuertes cada 10%)
    for p in range(5, 100, 5):
        major = (p % 10 == 0)
        x = int(round(gw * p / 100.0))
        y = int(round(gh * p / 100.0))
        color = (255, 230, 0, 175) if major else (0, 255, 255, 115)
        width = 2 if major else 1
        draw.line([(x, 0), (x, gh)], fill=color, width=width)
        draw.line([(0, y), (gw, y)], fill=color, width=width)

    # Etiquetas en los 4 bordes cada 5%
    for p in range(0, 101, 5):
        x = int(round(gw * p / 100.0))
        y = int(round(gh * p / 100.0))
        txt = f"{p}"
        # Top / bottom X
        tx = min(max(x - 10, 2), gw - 34)
        for ty in (4, gh - 26):
            draw.rectangle([tx - 2, ty - 1, tx + 30, ty + 20], fill=(0, 0, 0, 175))
            draw.text((tx, ty), txt, fill=(255, 255, 0, 255) if p % 10 == 0 else (180, 255, 255, 255), font=font_edge)
        # Left / right Y
        ty = min(max(y - 10, 2), gh - 24)
        for tx_edge in (4, gw - 36):
            draw.rectangle([tx_edge - 2, ty - 1, tx_edge + 30, ty + 20], fill=(0, 0, 0, 175))
            draw.text((tx_edge, ty), txt, fill=(255, 255, 0, 255) if p % 10 == 0 else (180, 255, 255, 255), font=font_edge)

    # Etiquetas interiores cada 20%
    for px in (20, 40, 60, 80):
        for py in (20, 40, 60, 80):
            x = int(round(gw * px / 100.0))
            y = int(round(gh * py / 100.0))
            itxt = f"{px},{py}"
            draw.rectangle([x + 2, y + 2, x + 52, y + 20], fill=(0, 0, 0, 140))
            draw.text((x + 4, y + 3), itxt, fill=(255, 255, 160, 235), font=font_inner)

    # Título arriba centrado
    draw.rectangle([gw // 2 - 140, 28, gw // 2 + 140, 64], fill=(0, 0, 0, 195))
    draw.text((gw // 2 - 122, 33), f"{label} ({w}x{h})", fill=(255, 255, 255, 255), font=font_title)

    out = Image.alpha_composite(base, overlay).convert("RGB")
    return out


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    GRID_DIR.mkdir(parents=True, exist_ok=True)

    heic_files = sorted(glob.glob(str(SRC_DIR / "*.HEIC")))
    print(f"Encontrados {len(heic_files)} ficheros HEIC en {SRC_DIR}")
    if not heic_files:
        raise SystemExit("No se encontraron ficheros .HEIC")

    for f in heic_files:
        p = Path(f)
        stem = p.stem
        im = Image.open(p)
        im = ImageOps.exif_transpose(im).convert("RGB")
        raw_out = RAW_DIR / f"{stem}.jpg"
        grid_out = GRID_DIR / f"grid_{stem}.jpg"
        im.save(raw_out, "JPEG", quality=92, optimize=True)
        grid_im = draw_grid(im, stem)
        grid_im.save(grid_out, "JPEG", quality=85, optimize=True)
        print(f"OK {stem}: {im.size[0]}x{im.size[1]} -> {grid_out.name}")

    print("Listo.")


if __name__ == "__main__":
    main()
