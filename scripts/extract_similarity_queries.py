#!/usr/bin/env python3
"""extract_similarity_queries.py

Extrait des phrases longues ou tres academiques des chapitres Markdown et
verifie la presence de citations Pandoc dans le paragraphe. Produit un
fichier de requetes pretes a copier dans Google Scholar pour verification
manuelle de similarite.

Aucune connexion reseau, aucun telechargement automatique, aucun acces a
des contenus proteges. L'outil sert uniquement de reperage manuel.

Usage:
    python3 scripts/extract_similarity_queries.py
    python3 scripts/extract_similarity_queries.py --min-words 25 --top 8
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORTS_DIR = ROOT / "reports"
OUTPUT = REPORTS_DIR / "analyses" / "google_scholar_queries.md"

CITATION_RE = re.compile(
    r"\[\s*-?@[A-Za-z0-9_:.+\-]+(?:\s*[,;]\s*-?@[A-Za-z0-9_:.+\-]+)*\s*\]"
)
PLACEHOLDER_RE = re.compile(r"\{\{[^}]+\}\}")
URL_RE = re.compile(r"https?://\S+")
INLINE_CODE_RE = re.compile(r"`[^`]+`")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")
EMPHASIS_RE = re.compile(r"[*_]{1,3}([^*_]+)[*_]{1,3}")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-ZÀ-ÝŒ\xab\"])")

ACADEMIC_KEYWORDS = [
    r"transformation\s+num[ée]rique",
    r"gouvernance",
    r"alignement\s+strat[ée]gique",
    r"design[-\s]reality\s+gap",
    r"adoption\s+technologique",
    r"acceptation\s+technologique",
    r"changement\s+organisationnel",
    r"strat[ée]gie\s+institutionnelle",
    r"acteurs\s+strat[ée]giques",
    r"zones?\s+d[’']?\s*incertitude",
    r"rapports?\s+de\s+forces?",
    r"jeux\s+d[’']?\s*acteurs",
    r"culture\s+(?:institutionnelle|organisationnelle|socio[-\s]organisationnelle)",
    r"maturit[ée]\s+num[ée]rique",
    r"[ée]cosyst[èe]me",
    r"paradigme",
    r"capabilit[ée]s?\s+dynamiques?",
    r"intelligence\s+artificielle",
    r"litt[ée]rature\s+scientifique",
    r"hypoth[èe]se",
    r"infrastructure\s+num[ée]rique",
    r"appropriation",
    r"r[ée]sistance",
    r"injonction\s+de\s+modernisation",
    r"institutionnalisation",
    r"UTAUT",
    r"Crozier\s+et\s+Friedberg",
    r"Henderson\s+et\s+Venkatraman",
    r"th[ée]orie\s+(?:de\s+)?l[’']?\s*acteur",
]
ACADEMIC_RE = re.compile("|".join(ACADEMIC_KEYWORDS), re.IGNORECASE)


def strip_blocks(text: str) -> list[str]:
    """Decoupe un Markdown en paragraphes en retirant titres, tables, code, citations."""
    out = []
    current: list[str] = []
    in_code = False
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        if line.lstrip().startswith("```"):
            in_code = not in_code
            if current:
                out.append("\n".join(current).strip())
                current = []
            continue
        if in_code:
            continue
        if not line.strip():
            if current:
                out.append("\n".join(current).strip())
                current = []
            continue
        if line.lstrip().startswith("#"):
            if current:
                out.append("\n".join(current).strip())
                current = []
            continue
        if line.lstrip().startswith("|"):
            if current:
                out.append("\n".join(current).strip())
                current = []
            continue
        if line.lstrip().startswith(">"):
            continue
        if re.match(r"^\s*[-*]\s+", line):
            continue
        if re.match(r"^\s*\d+\.\s+", line):
            continue
        current.append(line)
    if current:
        out.append("\n".join(current).strip())
    return [p for p in out if p]


def clean_for_query(sentence: str) -> str:
    """Retire les marqueurs Markdown pour produire une requete Scholar utilisable."""
    s = CITATION_RE.sub("", sentence)
    s = PLACEHOLDER_RE.sub("", s)
    s = URL_RE.sub("", s)
    s = INLINE_CODE_RE.sub("", s)
    s = MD_LINK_RE.sub(r"\1", s)
    s = EMPHASIS_RE.sub(r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.strip("\"'")
    return s


def split_sentences(paragraph: str) -> list[str]:
    flat = re.sub(r"\s+", " ", paragraph.replace("\n", " ")).strip()
    parts = SENTENCE_SPLIT_RE.split(flat)
    return [p.strip() for p in parts if p.strip()]


def is_risky(raw_sentence: str, has_cit_para: bool, min_words: int) -> tuple[bool, list[str]]:
    cleaned = clean_for_query(raw_sentence)
    words = re.findall(r"\b\w+\b", cleaned, flags=re.UNICODE)
    n_words = len(words)
    if n_words < min_words:
        return False, []
    reasons = [f"phrase longue ({n_words} mots)"]
    if ACADEMIC_RE.search(raw_sentence):
        reasons.append("formulation académique typée")
    if not has_cit_para:
        reasons.append("paragraphe sans citation Pandoc")
    return True, reasons


def analyse_chapter(path: Path, min_words: int) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    paragraphs = strip_blocks(text)
    findings: list[dict] = []
    for para in paragraphs:
        has_cit_para = bool(CITATION_RE.search(para))
        for raw_sentence in split_sentences(para):
            risky, reasons = is_risky(raw_sentence, has_cit_para, min_words)
            if not risky:
                continue
            cleaned = clean_for_query(raw_sentence)
            findings.append({
                "sentence": cleaned,
                "raw": raw_sentence,
                "has_cit_paragraph": has_cit_para,
                "has_cit_sentence": bool(CITATION_RE.search(raw_sentence)),
                "n_words": len(re.findall(r"\b\w+\b", cleaned)),
                "reasons": reasons,
            })
    return findings


def citation_status(item: dict) -> str:
    if item["has_cit_sentence"]:
        return "Citation présente dans la phrase"
    if item["has_cit_paragraph"]:
        return "Citation présente dans le paragraphe"
    return "Citation absente"


def severity_key(item: dict) -> tuple:
    no_cit_para = 0 if item["has_cit_paragraph"] else 1
    no_cit_sent = 0 if item["has_cit_sentence"] else 1
    return (-no_cit_para, -no_cit_sent, -item["n_words"])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--min-words", type=int, default=25,
        help="Seuil minimum de mots pour qu'une phrase soit retenue (defaut: 25).",
    )
    parser.add_argument(
        "--top", type=int, default=8,
        help="Nombre maximum de phrases listees par chapitre (defaut: 8).",
    )
    parser.add_argument(
        "--include-resume", action="store_true",
        help="Inclure 00_resume_abstract.md dans l'analyse.",
    )
    args = parser.parse_args()

    manuscript_dir = ROOT / "manuscript"
    chapters = sorted(
        list(manuscript_dir.glob("0[0-9]_*.md")) + list(manuscript_dir.glob("1[0-5]_*.md"))
    )
    if not args.include_resume:
        chapters = [c for c in chapters if not c.name.endswith("_resume_abstract.md")]
    if not chapters:
        print("Aucun chapitre trouve.")
        return

    REPORTS_DIR.mkdir(exist_ok=True)

    per_chapter: dict[str, list[dict]] = {}
    for ch in chapters:
        per_chapter[ch.name] = analyse_chapter(ch, args.min_words)

    total_extracted = sum(len(v) for v in per_chapter.values())
    total_no_cit = sum(
        1 for v in per_chapter.values() for it in v if not it["has_cit_paragraph"]
    )

    lines: list[str] = []
    lines.append("# Requêtes Google Scholar — vérification manuelle de similarité")
    lines.append("")
    lines.append(
        "Ce rapport liste des phrases longues ou très académiques extraites "
        "des chapitres. Chaque entrée est prête à être copiée dans Google "
        "Scholar **entre guillemets** pour repérer une formulation potentiellement "
        "proche d'une source existante. Si un résultat apparaît, vérifier la "
        "citation correspondante dans `bibliography/references.bib` ou reformuler honnêtement "
        "le passage."
    )
    lines.append("")
    lines.append(
        "Google Scholar est utilisé ici comme **outil de repérage manuel**. "
        "Il ne remplace ni Turnitin, ni Compilatio, ni iThenticate, ni l'expertise "
        "humaine d'un directeur de thèse ou d'un rapporteur."
    )
    lines.append("")
    lines.append("## Paramètres")
    lines.append("")
    lines.append(f"- Seuil minimum de mots par phrase : **{args.min_words}**")
    lines.append(f"- Maximum de phrases listées par chapitre : **{args.top}**")
    lines.append(f"- Chapitres analysés : **{len(chapters)}**")
    lines.append(f"- Phrases totales extraites : **{total_extracted}**")
    lines.append(f"- Dont sans citation dans le paragraphe : **{total_no_cit}**")
    lines.append("")
    lines.append("## Synthèse par chapitre")
    lines.append("")
    lines.append("| Chapitre | Phrases extraites | Sans citation paragraphe |")
    lines.append("|:---------|------------------:|------------------------:|")
    for ch in chapters:
        items = per_chapter[ch.name]
        n = len(items)
        n_no = sum(1 for it in items if not it["has_cit_paragraph"])
        lines.append(f"| `{ch.name}` | {n} | {n_no} |")
    lines.append("")
    lines.append("---")
    lines.append("")

    for ch in chapters:
        items = sorted(per_chapter[ch.name], key=severity_key)[: args.top]
        if not items:
            continue
        lines.append(f"## {ch.name}")
        lines.append("")
        for idx, item in enumerate(items, 1):
            status = citation_status(item)
            reason = ", ".join(item["reasons"]).capitalize()
            lines.append(f"### Phrase {idx}")
            lines.append("")
            lines.append("Phrase à vérifier :")
            lines.append("")
            lines.append(f'> "{item["sentence"]}"')
            lines.append("")
            lines.append("Pourquoi vérifier :")
            lines.append(f"{reason}.")
            lines.append("")
            lines.append(f"Statut citation : **{status}**.")
            lines.append("")
            lines.append("Action recommandée :")
            lines.append(
                "Chercher cette phrase dans Google Scholar entre guillemets. "
                "Si une source proche apparaît, vérifier la citation correspondante "
                "dans `bibliography/references.bib` ou reformuler honnêtement."
            )
            lines.append("")
            lines.append("---")
            lines.append("")

    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    rel = OUTPUT.relative_to(ROOT)
    print(f"Rapport écrit : {rel}")
    print(f"Phrases extraites : {total_extracted}")
    print(f"Phrases sans citation dans le paragraphe : {total_no_cit}")
    print(f"Chapitres analysés : {len(chapters)}")


if __name__ == "__main__":
    main()
