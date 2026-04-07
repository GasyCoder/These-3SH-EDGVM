#!/usr/bin/env python3
"""
Squelette : lire references/references.json -> générer references/refs_index.json et references_clean.bib
Remplir selon besoins (bibtexparser, json).
"""
import json
from pathlib import Path

IN = Path("references/references.json")
OUT_INDEX = Path("references/refs_index.json")

def main():
    if not IN.exists():
        print("references/references.json introuvable.")
        return
    data = json.loads(IN.read_text(encoding="utf-8"))
    index = []
    for i, item in enumerate(data):
        index.append({
            "id": item.get("id"),
            "title": item.get("title"),
            "authors": [a.get("family") for a in item.get("author", [])],
            "year": item.get("issued", {})
        })
    OUT_INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {len(index)} refs to {OUT_INDEX}")

if __name__ == "__main__":
    main()
