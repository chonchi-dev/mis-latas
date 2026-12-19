# -*- coding: utf-8 -*-
"""
Fusiona un fichero mis-latas-backup-YYYY-MM-DD.json exportado desde el iPhone
en el catálogo permanente del PC (data/catalog.json + images/cans/ + sw.js).

Uso:
    python scripts/importar_copia_pc.py ruta/a/mis-latas-backup.json
"""

from __future__ import annotations

import base64
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

PROJECT_DIR = Path(__file__).resolve().parent.parent
CATALOG_PATH = PROJECT_DIR / "data" / "catalog.json"
CANS_DIR = PROJECT_DIR / "images" / "cans"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_catalog import build_sw, compute_fingerprint  # noqa: E402


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Uso: python scripts/importar_copia_pc.py <archivo_backup.json>")
    backup_path = Path(sys.argv[1]).expanduser().resolve()
    if not backup_path.exists():
        raise SystemExit(f"No existe el archivo: {backup_path}")

    bundle = json.loads(backup_path.read_text(encoding="utf-8"))
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    by_id = {it["id"]: it for it in catalog["items"]}

    added = 0
    updated = 0
    deleted = 0

    # 1) Aplicar overrides sobre el catálogo base
    for ov in bundle.get("overrides", []):
        oid = ov.get("id")
        if not oid or oid not in by_id:
            continue
        if ov.get("deleted"):
            del by_id[oid]
            deleted += 1
            continue
        item = by_id[oid]
        if ov.get("photoDataUrl", "").startswith("data:image/"):
            b64 = ov["photoDataUrl"].split(",", 1)[1]
            out_img = PROJECT_DIR / item["image"]
            out_img.write_bytes(base64.b64decode(b64))
            item["fingerprint"] = compute_fingerprint(Image.open(out_img))
        for k in ("brand", "name", "variant", "edition", "format_type", "container", "volume_ml", "country_lang", "colors", "quantity", "distinguishing_details"):
            if k in ov:
                item[k] = ov[k]
        updated += 1

    # 2) Añadir latas nuevas creadas en el iPhone
    CANS_DIR.mkdir(parents=True, exist_ok=True)
    for c in bundle.get("custom_cans", []):
        cid = c.get("id")
        if not cid:
            continue
        rel_img = f"images/cans/{cid}.jpg"
        out_img = PROJECT_DIR / rel_img
        if c.get("photoDataUrl", "").startswith("data:image/"):
            b64 = c["photoDataUrl"].split(",", 1)[1]
            out_img.write_bytes(base64.b64decode(b64))
        fp = c.get("fingerprint")
        if (not fp or len(fp) != 356) and out_img.exists():
            fp = compute_fingerprint(Image.open(out_img))
        by_id[cid] = {
            "id": cid,
            "grid_pos": c.get("grid_pos", "iPhone"),
            "brand": c.get("brand", "Otras"),
            "name": c.get("name", cid),
            "variant": c.get("variant", ""),
            "edition": c.get("edition", "Estándar"),
            "format_type": c.get("format_type", "lata"),
            "container": c.get("container", "Lata estándar (330 ml)"),
            "volume_ml": c.get("volume_ml", 330),
            "country_lang": c.get("country_lang", "España (ES)"),
            "colors": c.get("colors", []),
            "quantity": int(c.get("quantity", 1)),
            "distinguishing_details": c.get("distinguishing_details", ""),
            "image": rel_img,
            "fingerprint": fp or [],
        }
        added += 1

    items_out = list(by_id.values())
    version_tag = datetime.now(timezone.utc).strftime("v%Y%m%d%H%M")
    catalog["generated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    catalog["version"] = version_tag
    catalog["total_unique"] = len(items_out)
    catalog["total_units"] = sum(int(i.get("quantity", 1)) for i in items_out)
    catalog["items"] = items_out

    CATALOG_PATH.write_text(json.dumps(catalog, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    build_sw(version_tag, [i["image"] for i in items_out if (PROJECT_DIR / i["image"]).exists()])

    print(f"Importación completada: +{added} nuevas, {updated} editadas, -{deleted} eliminadas.")
    print(f"Total actual: {catalog['total_unique']} modelos ({catalog['total_units']} unidades). SW={version_tag}")


if __name__ == "__main__":
    main()
