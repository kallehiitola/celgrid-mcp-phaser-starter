"""Export authentic lossless Cryptbound spritesheets & Phaser atlases from starter-seed."""
from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import spriteforge as sf
from sheet_export import aseprite_json, describe as describe_sheet

DB_PATH = ROOT / "data" / "starter-seed" / "spriteforge.sqlite3"
OUT_DIR = Path(__file__).resolve().parent / "public" / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

WANTED = {
    "knight_attack": "Crypt Knight Attack",
    "knight_walk": "Crypt Knight Walk",
    "knight_jump": "Crypt Knight Jump",
    "skeleton": "Skeleton Archer Volley",
    "wraith": "Crypt Shadow Wraith",
    "torch": "Dungeon Torch Brazier",
    "chest": "Ironbound Mimic Chest",
    "potion": "Ruby Health Potion",
    "sparks": "Combat Impact Sparks",
}

conn = sqlite3.connect(str(DB_PATH))
rows = conn.execute("SELECT id, metadata FROM assets").fetchall()
conn.close()

by_title = {}
for aid, raw in rows:
    meta = json.loads(raw)
    by_title[meta.get("title")] = (aid, meta)

manifest = {}
for slug, title in WANTED.items():
    if title not in by_title:
        raise RuntimeError(f"Missing starter asset: {title}")
    aid, meta = by_title[title]
    sheet, info = describe_sheet(meta)
    info["image"] = f"{slug}.png"
    png_bytes = sf.encode_png(sheet, meta["palette"], "transparent")
    (OUT_DIR / f"{slug}.png").write_bytes(png_bytes)
    atlas = aseprite_json(info)
    (OUT_DIR / f"{slug}.atlas.json").write_text(json.dumps(atlas, indent=2), encoding="utf-8")
    manifest[slug] = {
        "id": aid,
        "title": title,
        "width": meta["width"],
        "height": meta["height"],
        "frames": meta["frames"],
        "fps": round(info["fps"], 2),
        "sheet_width": info["size"][0],
        "sheet_height": info["size"][1],
        "colors": len(meta["palette"]) - 1,
        "png": f"assets/{slug}.png",
        "atlas": f"assets/{slug}.atlas.json",
    }

(OUT_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print(f"EXPORTED_CRYPTBOUND_ASSETS count={len(manifest)}")
