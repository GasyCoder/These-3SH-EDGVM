#!/usr/bin/env python3
# scripts/generate_fiches.py
import json, argparse, os
from pathlib import Path
from datetime import datetime

def load_refs(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def shortkey(title, year, idx):
    # normaliser year si c'est une structure complexe
    if isinstance(year, dict) or isinstance(year, list):
        try:
            # tenter d'extraire l'année si format Zotero
            if isinstance(year, dict):
                y = year.get("date-parts", [[None]])[0][0]
            else:
                y = year[0][0] if year and isinstance(year[0], list) else None
        except Exception:
            y = "noyear"
    else:
        y = str(year) if year else "noyear"
    base = "".join(c for c in title.lower() if c.isalnum() or c.isspace()).strip().replace(" ", "_")[:40]
    return f"{base}_{y}_{idx+1}"

TEMPLATE = """---
title: "{title}"
authors: {authors}
year: {year}
bibkey: {bibkey}
generated_by: "generate_fiches.py"
generated_on: "{date}"
source_id: "{id}"
---

# Fiche de lecture

**Référence complète**  
{title} — {authors_str}. {year}.

**Résumé 120–150 mots**  
{summary}

**Contribution au plan**  
- Chapitres concernés : {chapters}

**Méthodologie**  
- Type d'étude : {method}

**Points forts**  
- {pf1}
- {pf2}

**Limites**  
- {lim1}

**Citations utiles**  
- "{quote}"

**Mots clés**  
{keywords}

**Notes personnelles**  
- {notes}
"""

def synth_summary(item):
    if item.get("abstract"):
        s = item["abstract"]
        return (s[:140] + "...") if len(s) > 150 else s
    return "Résumé non fourni. À compléter à partir du texte source."

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refs", default="references/refs_index.json")
    parser.add_argument("--out", default="fiches")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()

    refs = load_refs(args.refs)
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)

    for i, item in enumerate(refs[:args.limit]):
        title = item.get("title","Untitled")
        year = item.get("year") or "noyear"
        key = shortkey(title, year, i)
        authors = item.get("authors", [])
        authors_str = "; ".join(authors) if authors else "Auteur inconnu"
        summary = synth_summary(item)
        content = TEMPLATE.format(
            title=title.replace('"','\\"'),
            authors=authors,
            authors_str=authors_str,
            year=year,
            bibkey=key,
            date=datetime.utcnow().isoformat(),
            id=item.get("id",""),
            summary=summary,
            chapters="À définir",
            method="À préciser",
            pf1="À extraire",
            pf2="À extraire",
            lim1="À préciser",
            quote="À extraire",
            keywords="; ".join(item.get("tags",[])) or "non renseigné",
            notes="Remplir après lecture"
        )
        outpath = outdir / f"fiche_{key}.md"
        outpath.write_text(content, encoding="utf-8")
        print("Wrote", outpath)

if __name__ == "__main__":
    main()
