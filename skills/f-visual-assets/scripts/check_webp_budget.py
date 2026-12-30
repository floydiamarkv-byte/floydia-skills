#!/usr/bin/env python3
"""
check_webp_budget.py — Valida presupuestos de peso (KB) para activos visuales web.
Exit 0 si todos cumplen; Exit 1 si alguno excede el límite.
"""

import argparse
import json
import os
import sys

IMAGE_EXTS = {".webp", ".png", ".jpg", ".jpeg", ".avif"}


def classify(filename: str) -> str:
    low = filename.lower()
    if any(k in low for k in ("hero", "banner", "cover", "poster")):
        return "hero"
    return "card"


def main() -> int:
    ap = argparse.ArgumentParser(description="Audita presupuesto KB de imágenes (hero/cards).")
    ap.add_argument("directory", help="Carpeta de activos a inspeccionar")
    ap.add_argument("--hero-kb", type=float, default=130.0, help="Límite KB para hero/banner (default: 130)")
    ap.add_argument("--card-kb", type=float, default=100.0, help="Límite KB para cards (default: 100)")
    ap.add_argument("--json", action="store_true", help="Salida JSON")
    args = ap.parse_args()

    if not os.path.isdir(args.directory):
        print(f"ERROR: directorio no existe: {args.directory}", file=sys.stderr)
        return 1

    rows = []
    fails = 0
    for root, _, files in os.walk(args.directory):
        for fn in sorted(files):
            ext = os.path.splitext(fn)[1].lower()
            if ext not in IMAGE_EXTS:
                continue
            path = os.path.join(root, fn)
            rel = os.path.relpath(path, args.directory)
            size_kb = round(os.path.getsize(path) / 1024.0, 1)
            kind = classify(fn)
            limit = args.hero_kb if kind == "hero" else args.card_kb
            ok = size_kb <= limit
            if not ok:
                fails += 1
            rows.append({
                "file": rel,
                "kind": kind,
                "ext": ext,
                "size_kb": size_kb,
                "limit_kb": limit,
                "status": "PASS" if ok else "FAIL",
            })

    if args.json:
        print(json.dumps({"total": len(rows), "fails": fails, "items": rows}, ensure_ascii=False, indent=2))
    else:
        print(f"{'ESTADO':6s} {'TIPO':5s} {'PESO':>9s} {'LIMITE':>9s}  ARCHIVO")
        for r in rows:
            print(f"{r['status']:6s} {r['kind']:5s} {r['size_kb']:7.1f}KB {r['limit_kb']:7.1f}KB  {r['file']}")
        print(f"\nResumen: {len(rows)} archivos revisados | {fails} fuera de presupuesto")

    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
