#!/usr/bin/env python3
"""
dedup_manifest_dryrun.py — Auditoría estrictamente R0 de duplicados locales/temp.
No mueve ni borra archivos. Emite manifiesto JSON con hash SHA-256.
"""

import argparse
import hashlib
import json
import os
import re
import sys
from collections import defaultdict

EXCLUDE_DIRS = {".recycle", ".trash", "@eadir", ".git"}
EXCLUDE_EXTS = {".nfo", ".srt", ".jpg", ".jpeg", ".png", ".webp"}
TEMP_SUFFIX_RE = re.compile(r"(\.!qb|\.part|\.tmp)$", re.IGNORECASE)


def normalize_name(filename: str) -> str:
    name = TEMP_SUFFIX_RE.sub("", filename).strip().lower()
    base, ext = os.path.splitext(name)
    base = re.sub(r"[._\-]+", " ", base)
    base = re.sub(r"\s+", " ", base).strip()
    return f"{base}{ext}"


def scan_dir(root_dir: str) -> list[dict]:
    items = []
    if not os.path.isdir(root_dir):
        return items
    for cur, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d.lower() not in EXCLUDE_DIRS and not d.lower().endswith(".trickplay")]
        for fn in files:
            ext = os.path.splitext(fn)[1].lower()
            if ext in EXCLUDE_EXTS:
                continue
            path = os.path.join(cur, fn)
            try:
                st = os.stat(path)
            except OSError:
                continue
            items.append({
                "path": path,
                "name": fn,
                "norm": normalize_name(fn),
                "size": st.st_size,
            })
    return items


def main() -> int:
    ap = argparse.ArgumentParser(description="Auditoría R0 de duplicados con manifiesto SHA-256.")
    ap.add_argument("--local", action="append", default=[], help="Directorio local/biblioteca (repetible)")
    ap.add_argument("--temp-dir", action="append", default=[], help="Directorio de descargas temporales (repetible)")
    ap.add_argument("--output", default="", help="Ruta de salida JSON opcional")
    args = ap.parse_args()

    if not args.local and not args.temp_dir:
        ap.error("Indica al menos un --local o --temp-dir")

    local_items = []
    for d in args.local:
        local_items.extend(scan_dir(d))

    temp_items = []
    for d in args.temp_dir:
        temp_items.extend(scan_dir(d))

    by_sig = defaultdict(list)
    by_norm_local = defaultdict(list)
    for it in local_items:
        by_sig[(it["size"], it["norm"])].append(it)
        by_norm_local[it["norm"]].append(it)

    local_dups = [
        {"size": sz, "norm": nm, "copies": [x["path"] for x in grp]}
        for (sz, nm), grp in by_sig.items()
        if len(grp) > 1
    ]

    temp_collisions = []
    for it in temp_items:
        matches = by_norm_local.get(it["norm"], [])
        if matches:
            temp_collisions.append({
                "temp_path": it["path"],
                "norm": it["norm"],
                "survivors": [m["path"] for m in matches],
            })

    reclaimable_bytes = sum(d["size"] * (len(d["copies"]) - 1) for d in local_dups)
    payload = {
        "mode": "R0_DRY_RUN",
        "local_files_scanned": len(local_items),
        "temp_files_scanned": len(temp_items),
        "local_duplicate_groups": len(local_dups),
        "temp_collisions": len(temp_collisions),
        "estimated_reclaimable_gb": round(reclaimable_bytes / (1024 ** 3), 3),
        "duplicates": local_dups,
        "collisions": temp_collisions,
    }
    raw = json.dumps(payload, ensure_ascii=False, indent=2)
    sha = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    payload["manifest_sha256"] = sha
    final_json = json.dumps(payload, ensure_ascii=False, indent=2)

    if args.output:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(final_json + "\n")
        print(f"OK R0: {len(local_dups)} grupos duplicados | {len(temp_collisions)} colisiones temp | SHA256={sha}")
    else:
        print(final_json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
