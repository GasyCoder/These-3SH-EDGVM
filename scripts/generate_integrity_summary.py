#!/usr/bin/env python3
"""generate_integrity_summary.py

Synthetise les sorties des scripts d'audit (similarite manuelle Google
Scholar + sources open access) et produit `reports/integrity_audit_summary.md`.

Aucune connexion reseau, aucun telechargement, repere manuel uniquement.

Usage:
    python3 scripts/generate_integrity_summary.py
"""

from __future__ import annotations

import importlib.util
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORTS_DIR = ROOT / "reports"
SCRIPTS_DIR = ROOT / "scripts"
SUMMARY = REPORTS_DIR / "analyses" / "integrity_audit_summary.md"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Impossible de charger {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # type: ignore[union-attr]
    return module


def analyse_chapters(min_words: int = 25) -> dict:
    mod = _load(
        "extract_similarity_queries",
        SCRIPTS_DIR / "extract_similarity_queries.py",
    )
    manuscript_dir = ROOT / "manuscript"
    chapters = sorted(
        list(manuscript_dir.glob("0[0-9]_*.md")) + list(manuscript_dir.glob("1[0-5]_*.md"))
    )
    chapters = [c for c in chapters if not c.name.endswith("_resume_abstract.md")]
    per_chapter: dict[str, dict] = {}
    all_items: list[dict] = []
    for ch in chapters:
        items = mod.analyse_chapter(ch, min_words)
        per_chapter[ch.name] = {
            "items": items,
            "total": len(items),
            "no_cit_paragraph": sum(1 for it in items if not it["has_cit_paragraph"]),
            "no_cit_sentence": sum(1 for it in items if not it["has_cit_sentence"]),
        }
        for it in items:
            it["chapter"] = ch.name
            all_items.append(it)
    return {
        "chapters": chapters,
        "per_chapter": per_chapter,
        "all_items": all_items,
        "module": mod,
    }


def analyse_bibliography() -> dict:
    mod = _load(
        "extract_open_access_refs",
        SCRIPTS_DIR / "extract_open_access_refs.py",
    )
    text = mod.BIB_PATH.read_text(encoding="utf-8")
    entries = mod.parse_bibtex(text)
    open_with_link = 0
    closed = 0
    label_counts: dict[str, int] = {}
    for e in entries:
        urls, labels = mod.detect_links(e)
        if urls or labels:
            open_with_link += 1
            for lab in labels:
                lab_key = lab.split(" (")[0]
                label_counts[lab_key] = label_counts.get(lab_key, 0) + 1
        else:
            closed += 1
    return {
        "total": len(entries),
        "open_with_link": open_with_link,
        "closed": closed,
        "label_counts": label_counts,
    }


def chapter_label(name: str) -> str:
    return name.replace("_", " ").replace(".md", "")


def priority_table(all_items: list[dict], top: int = 15) -> list[dict]:
    severity_key = lambda it: (
        0 if it["has_cit_paragraph"] else 1,
        0 if it["has_cit_sentence"] else 1,
        -it["n_words"],
    )
    sorted_items = sorted(
        all_items,
        key=lambda it: (
            -severity_key(it)[0],
            -severity_key(it)[1],
            severity_key(it)[2],
        ),
    )
    return sorted_items[:top]


def main() -> None:
    chapter_data = analyse_chapters(min_words=25)
    bib_data = analyse_bibliography()
    per_chapter = chapter_data["per_chapter"]
    all_items = chapter_data["all_items"]

    total_extracted = sum(v["total"] for v in per_chapter.values())
    total_no_para = sum(v["no_cit_paragraph"] for v in per_chapter.values())
    total_no_sent = sum(v["no_cit_sentence"] for v in per_chapter.values())

    ranked_chapters = sorted(
        per_chapter.items(),
        key=lambda kv: (kv[1]["no_cit_paragraph"], kv[1]["total"]),
        reverse=True,
    )
    top_chapters = ranked_chapters[:5]
    priority_sentences = priority_table(all_items, top=15)

    lines: list[str] = []
    lines.append("# Audit d'intégrité scientifique — synthèse")
    lines.append("")
    lines.append(
        f"_Rapport généré le {date.today().isoformat()} à partir des chapitres "
        "Markdown et de `bibliography/references.bib`._"
    )
    lines.append("")
    lines.append(
        "Cette synthèse réunit les résultats des audits **anti-IA** (style "
        "académique), de **similarité manuelle** (Google Scholar) et de **sources "
        "open access** disponibles. Elle vise à objectiver les zones à relire et "
        "à orienter les vérifications manuelles avant publication."
    )
    lines.append("")
    lines.append("## Vue d'ensemble")
    lines.append("")
    lines.append("| Indicateur | Valeur |")
    lines.append("|:-----------|-------:|")
    lines.append(f"| Chapitres analysés | {len(chapter_data['chapters'])} |")
    lines.append(f"| Phrases longues extraites (≥ 25 mots) | {total_extracted} |")
    lines.append(f"| Phrases sans citation dans le paragraphe | {total_no_para} |")
    lines.append(f"| Phrases sans citation dans la phrase | {total_no_sent} |")
    lines.append(f"| Références bibliographiques totales | {bib_data['total']} |")
    lines.append(f"| Avec DOI / URL / identifiant ouvert | {bib_data['open_with_link']} |")
    lines.append(f"| Sans lien direct | {bib_data['closed']} |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Vérification Google Scholar manuelle")
    lines.append("")
    lines.append(
        "Cette section rassemble les phrases longues ou très académiques "
        "extraites des chapitres et susceptibles d'avoir une formulation proche "
        "d'une source existante. Elle est destinée à guider une **vérification "
        "manuelle** dans Google Scholar : recopier la phrase entre guillemets et "
        "examiner si une source proche apparaît."
    )
    lines.append("")
    lines.append("### Volume")
    lines.append("")
    lines.append(f"- Phrases extraites : **{total_extracted}**")
    lines.append(f"- Phrases sans citation dans le paragraphe : **{total_no_para}**")
    lines.append(f"- Phrases sans citation dans la phrase même : **{total_no_sent}**")
    lines.append("")
    lines.append("### Chapitres les plus à risque")
    lines.append("")
    lines.append(
        "Les chapitres sont classés ici selon le nombre de phrases longues "
        "**sans citation dans le paragraphe**, indicateur le plus sensible "
        "pour le risque de similarité non attribuée."
    )
    lines.append("")
    lines.append("| Rang | Chapitre | Phrases extraites | Sans citation paragraphe | Sans citation phrase |")
    lines.append("|:----:|:---------|------------------:|------------------------:|----------------------:|")
    for rank, (name, data) in enumerate(top_chapters, 1):
        lines.append(
            f"| {rank} | `{name}` | {data['total']} | "
            f"{data['no_cit_paragraph']} | {data['no_cit_sentence']} |"
        )
    lines.append("")
    lines.append("### Phrases prioritaires à vérifier")
    lines.append("")
    lines.append(
        "Quinze phrases prioritaires, triées par absence de citation puis par "
        "longueur. La liste exhaustive par chapitre est dans "
        "`reports/analyses/google_scholar_queries.md`."
    )
    lines.append("")
    for idx, item in enumerate(priority_sentences, 1):
        if item["has_cit_sentence"]:
            cit = "Citation présente dans la phrase"
        elif item["has_cit_paragraph"]:
            cit = "Citation présente dans le paragraphe"
        else:
            cit = "Citation absente"
        chap = item["chapter"]
        sentence = item["sentence"]
        if len(sentence) > 220:
            sentence = sentence[:217].rstrip() + "…"
        lines.append(f"**{idx}. `{chap}`** — {item['n_words']} mots — {cit}.")
        lines.append("")
        lines.append(f'> "{sentence}"')
        lines.append("")
        lines.append(
            "Action recommandée : chercher dans Google Scholar entre guillemets ; "
            "si une source proche apparaît, ajouter la citation `[@cle]` "
            "correspondante depuis `bibliography/references.bib` ou reformuler honnêtement."
        )
        lines.append("")
    lines.append("### Statut des citations — récapitulatif")
    lines.append("")
    lines.append(
        "| Statut | Définition | Action |"
    )
    lines.append("|:-------|:-----------|:-------|")
    lines.append(
        "| Citation présente dans la phrase | `[@cle]` détecté dans la phrase | Vérifier que la citation correspond bien au contenu cité. |"
    )
    lines.append(
        "| Citation présente dans le paragraphe | `[@cle]` ailleurs dans le paragraphe | S'assurer que le rattachement est clair pour le lecteur. |"
    )
    lines.append(
        "| Citation absente | Aucun `[@cle]` dans la phrase ni le paragraphe | Ajouter une citation ou reformuler en propre. |"
    )
    lines.append("")
    lines.append(
        "> **Note** : Google Scholar est utilisé comme outil de **repérage "
        "manuel**. Il ne remplace pas Turnitin, Compilatio, iThenticate ou une "
        "expertise humaine (directeur de thèse, rapporteurs)."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Sources open access disponibles")
    lines.append("")
    lines.append(
        "Synthèse de l'inventaire des références bibliographiques disposant d'un "
        "DOI, d'une URL ou d'un identifiant ouvert. Le détail entrée par entrée "
        "se trouve dans `reports/analyses/open_access_sources_to_check.md`."
    )
    lines.append("")
    lines.append(f"- Références totales : **{bib_data['total']}**")
    lines.append(
        f"- Avec DOI/URL/identifiant : **{bib_data['open_with_link']}** "
        f"({bib_data['open_with_link'] * 100 // max(1, bib_data['total'])} %)"
    )
    lines.append(f"- Sans lien direct : **{bib_data['closed']}**")
    lines.append("")
    lines.append("### Répartition des dépôts détectés")
    lines.append("")
    label_items = sorted(
        bib_data["label_counts"].items(), key=lambda kv: kv[1], reverse=True
    )
    lines.append("| Source détectée | Nombre de références |")
    lines.append("|:----------------|---------------------:|")
    for label, count in label_items[:20]:
        lines.append(f"| {label} | {count} |")
    if len(label_items) > 20:
        lines.append("")
        lines.append(f"_(et {len(label_items) - 20} autres dépôts plus rares)_")
    lines.append("")
    lines.append("### Vérification recommandée")
    lines.append("")
    lines.append(
        "1. Ouvrir manuellement les liens listés dans "
        "`reports/analyses/open_access_sources_to_check.md` et confirmer l'accès libre."
    )
    lines.append(
        "2. Pour les références sans lien direct, interroger "
        "[Unpaywall](https://unpaywall.org), [OpenAlex](https://openalex.org) "
        "ou [CORE](https://core.ac.uk) avec le titre exact ou le DOI."
    )
    lines.append(
        "3. **Ne jamais** utiliser Sci-Hub, LibGen, Anna's Archive ou tout autre "
        "service qui contourne le droit d'auteur."
    )
    lines.append(
        "4. Documenter les sources nouvellement confirmées dans "
        "`references/new-sources-pdf/analyse-sources.md`."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Limites du dispositif")
    lines.append("")
    lines.append(
        "Ce dispositif d'audit manuel ne constitue ni un test de plagiat "
        "exhaustif ni un substitut aux services professionnels. Sa portée se "
        "limite à :"
    )
    lines.append("")
    lines.append(
        "- repérer les phrases longues sans citation explicite, pour incitation "
        "à vérification humaine ;"
    )
    lines.append(
        "- inventorier les références bibliographiques pour faciliter la "
        "consultation des sources en accès libre ;"
    )
    lines.append(
        "- documenter une démarche d'intégrité scientifique reproductible et "
        "vérifiable."
    )
    lines.append("")
    lines.append(
        "Pour une vérification complète, soumettre le manuscrit final à "
        "Turnitin, Compilatio ou iThenticate via l'établissement de "
        "rattachement, et solliciter la relecture du directeur de thèse et "
        "des rapporteurs."
    )
    lines.append("")
    lines.append("## Rapports détaillés")
    lines.append("")
    lines.append(
        "- [`reports/analyses/google_scholar_queries.md`](google_scholar_queries.md) — "
        "phrases candidates pour vérification manuelle Google Scholar."
    )
    lines.append(
        "- [`reports/analyses/open_access_sources_to_check.md`](open_access_sources_to_check.md) — "
        "références avec DOI/URL et procédure de vérification."
    )
    lines.append(
        "- [`reports/plagiat/2026_05_13/`](../plagiat/2026_05_13/) — "
        "audits anti-IA chapitre par chapitre (sortie de `audit_ai_fr.py`)."
    )
    lines.append("")
    lines.append("## Comment régénérer ces rapports")
    lines.append("")
    lines.append("```bash")
    lines.append("python3 scripts/extract_similarity_queries.py")
    lines.append("python3 scripts/extract_open_access_refs.py")
    lines.append("python3 scripts/generate_integrity_summary.py")
    lines.append("```")
    lines.append("")

    SUMMARY.write_text("\n".join(lines), encoding="utf-8")
    rel = SUMMARY.relative_to(ROOT)
    print(f"Rapport ecrit : {rel}")
    print(f"Total phrases : {total_extracted} (sans citation paragraphe : {total_no_para})")
    print(f"Bib : {bib_data['total']} entrees, {bib_data['open_with_link']} avec lien")


if __name__ == "__main__":
    main()
