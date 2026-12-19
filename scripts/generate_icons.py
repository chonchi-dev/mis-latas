# -*- coding: utf-8 -*-
"""Genera iconos PWA nítidos (192, 512 y apple-touch-icon 180) para Mis Latas."""

from pathlib import Path
from PIL import Image, ImageDraw

ICONS_DIR = Path(__file__).resolve().parent.parent / "icons"


def render_icon(size: int) -> Image.Image:
    scale = 4
    s = size * scale
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Fondo degradado diagonal rojo carmesí -> granate oscuro
    for y in range(s):
        t = y / max(s - 1, 1)
        r = int(228 * (1 - t) + 128 * t)
        g = int(29 * (1 - t) + 16 * t)
        b = int(52 * (1 - t) + 38 * t)
        draw.line([(0, y), (s, y)], fill=(r, g, b, 255))

    # Silueta metálica de lata centrada
    cx = s // 2
    cw = int(s * 0.42)
    ch = int(s * 0.66)
    top = int(s * 0.17)
    left = cx - cw // 2
    right = cx + cw // 2
    bottom = top + ch

    # Sombra suave
    draw.rounded_rectangle(
        [left + int(s * 0.025), top + int(s * 0.03), right + int(s * 0.025), bottom + int(s * 0.03)],
        radius=int(cw * 0.16),
        fill=(25, 0, 8, 95),
    )

    # Cuerpo principal de la lata (blanco/plata)
    draw.rounded_rectangle([left, top, right, bottom], radius=int(cw * 0.14), fill=(248, 250, 252, 255))

    # Brillo vertical metálico izquierdo y sombra derecha
    draw.rectangle([left + int(cw * 0.10), top + int(ch * 0.08), left + int(cw * 0.23), bottom - int(ch * 0.08)], fill=(255, 255, 255, 255))
    draw.rectangle([right - int(cw * 0.18), top + int(ch * 0.08), right - int(cw * 0.05), bottom - int(ch * 0.08)], fill=(215, 222, 232, 255))

    # Borde superior e inferior metálicos
    rim_h = int(ch * 0.085)
    draw.rounded_rectangle([left + int(cw * 0.06), top - int(rim_h * 0.35), right - int(cw * 0.06), top + rim_h], radius=int(rim_h * 0.55), fill=(210, 218, 228, 255))
    draw.rounded_rectangle([left + int(cw * 0.06), bottom - rim_h, right - int(cw * 0.06), bottom + int(rim_h * 0.25)], radius=int(rim_h * 0.5), fill=(185, 194, 206, 255))

    # Anilla superior sugerida
    draw.ellipse([cx - int(cw * 0.14), top - int(rim_h * 0.55), cx + int(cw * 0.14), top - int(rim_h * 0.05)], fill=(148, 163, 184, 255))

    # Banda central roja + ola blanca estilizada
    band_top = top + int(ch * 0.24)
    band_bot = bottom - int(ch * 0.22)
    draw.rectangle([left, band_top, right, band_bot], fill=(225, 29, 72, 255))

    # Onda diagonal blanca dentro de la banda
    wave_pts = [
        (left, band_top + int((band_bot - band_top) * 0.62)),
        (cx - int(cw * 0.05), band_top + int((band_bot - band_top) * 0.35)),
        (right, band_top + int((band_bot - band_top) * 0.50)),
        (right, band_top + int((band_bot - band_top) * 0.68)),
        (cx - int(cw * 0.05), band_top + int((band_bot - band_top) * 0.52)),
        (left, band_top + int((band_bot - band_top) * 0.78)),
    ]
    draw.polygon(wave_pts, fill=(255, 255, 255, 245))

    # Detalle de lupa dorada en la esquina inferior derecha
    lr = int(s * 0.14)
    lx = right - int(s * 0.01)
    ly = bottom - int(s * 0.05)
    # Mango
    draw.line(
        [(lx + int(lr * 0.65), ly + int(lr * 0.65)), (lx + int(lr * 1.35), ly + int(lr * 1.35))],
        fill=(251, 191, 36, 255),
        width=max(8, int(s * 0.045)),
    )
    # Aro
    draw.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=(15, 23, 42, 235), outline=(251, 191, 36, 255), width=max(6, int(s * 0.032)))
    # Check verde dentro de la lupa
    draw.line(
        [
            (lx - int(lr * 0.42), ly + int(lr * 0.02)),
            (lx - int(lr * 0.10), ly + int(lr * 0.36)),
            (lx + int(lr * 0.46), ly - int(lr * 0.30)),
        ],
        fill=(52, 211, 153, 255),
        width=max(6, int(s * 0.032)),
    )

    return img.resize((size, size), Image.Resampling.LANCZOS).convert("RGB")


def main() -> None:
    ICONS_DIR.mkdir(parents=True, exist_ok=True)
    for name, sz in (("icon-192.png", 192), ("icon-512.png", 512), ("apple-touch-icon.png", 180)):
        im = render_icon(sz)
        im.save(ICONS_DIR / name, "PNG", optimize=True)
        print(f"OK {name} ({sz}x{sz})")


if __name__ == "__main__":
    main()
