#!/usr/bin/env python3
"""
audit_ai_fr.py - Détecteur de tics d'IA en français académique
===============================================================
Deux modes :
  --mode detect   : signale les passages suspects (défaut)
  --mode rewrite  : signale ET propose des corrections contextuelles

Usage :
  python scripts/audit_ai_fr.py --input 01_chapitre1_etat_art.md
  python scripts/audit_ai_fr.py --input 01_chapitre1_etat_art.md --mode detect
  python scripts/audit_ai_fr.py --input these-complet.md --mode detect --severity high
  python scripts/audit_ai_fr.py --all   # audite tous les chapitres
"""
import argparse
import json
import re
import statistics
import sys
from pathlib import Path

import yaml


# ---------------------------------------------------------------------------
# Chargement des règles
# ---------------------------------------------------------------------------
def load_rules(path):
    with open(path, encoding="utf-8") as f:
        rules = yaml.safe_load(f)
    return [r for r in rules if r.get("pattern") != "__STAT_CHECK__"]


def load_stat_rules(path):
    with open(path, encoding="utf-8") as f:
        rules = yaml.safe_load(f)
    return [r for r in rules if r.get("pattern") == "__STAT_CHECK__"]


# ---------------------------------------------------------------------------
# Analyse par regex
# ---------------------------------------------------------------------------
def scan_regex(text, rules, severity_filter=None):
    findings = []
    for r in rules:
        if severity_filter and r.get("severity") != severity_filter:
            continue
        pat = r.get("pattern")
        if not pat:
            continue
        flags = re.IGNORECASE
        if "\n" in pat or "\\s\\S" in pat:
            flags |= re.DOTALL
        try:
            regex = re.compile(pat, flags=flags)
        except re.error:
            regex = re.compile(re.escape(pat), flags=flags)

        for m in regex.finditer(text):
            # Trouver le numéro de ligne
            line_num = text[:m.start()].count("\n") + 1
            # Extraire le contexte (40 chars avant/après)
            ctx_start = max(0, m.start() - 40)
            ctx_end = min(len(text), m.end() + 40)
            context = text[ctx_start:ctx_end].replace("\n", " ")

            findings.append({
                "rule_id": r["id"],
                "category": r.get("category", ""),
                "severity": r.get("severity", "medium"),
                "match": m.group(0),
                "line": line_num,
                "context": f"...{context}...",
                "suggestion": r.get("suggestion", ""),
            })
    return findings


# ---------------------------------------------------------------------------
# Analyse statistique des phrases
# ---------------------------------------------------------------------------
def analyze_sentence_regularity(text):
    """Détecte si les phrases ont une longueur trop régulière (signe IA)."""
    # Supprimer le YAML frontmatter
    text = re.sub(r"^---\n.*?---\n", "", text, flags=re.DOTALL)
    # Supprimer les titres markdown, tableaux, images, références
    text = re.sub(r"^#+\s.*$", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\|.*\|$", "", text, flags=re.MULTILINE)
    text = re.sub(r"^:.*$", "", text, flags=re.MULTILINE)
    text = re.sub(r"!\[.*?\]\(.*?\)", "", text)
    text = re.sub(r"\*.*?\*", "", text)

    # Découper en phrases
    sentences = re.split(r"[.!?]+", text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]

    if len(sentences) < 10:
        return []

    lengths = [len(s.split()) for s in sentences]
    mean_len = statistics.mean(lengths)
    stdev_len = statistics.stdev(lengths) if len(lengths) > 1 else 0
    cv = stdev_len / mean_len if mean_len > 0 else 0

    findings = []

    # CV < 0.25 = phrases trop régulières (humain naturel > 0.35)
    if cv < 0.25:
        findings.append({
            "rule_id": "STAT_phrase_regularity",
            "category": "structure_stat",
            "severity": "high",
            "match": f"CV={cv:.2f} (moy={mean_len:.0f} mots, σ={stdev_len:.1f})",
            "line": 0,
            "context": f"Sur {len(sentences)} phrases analysées",
            "suggestion": f"Coefficient de variation={cv:.2f} < 0.25 : phrases trop régulières. "
                          f"Un texte humain a typiquement CV > 0.35. "
                          f"Varier la longueur : mélanger phrases courtes (5-10 mots) et longues (25-40 mots).",
        })

    # Détecter les séquences de phrases de longueur similaire
    window = 5
    for i in range(len(lengths) - window):
        chunk = lengths[i:i + window]
        chunk_cv = statistics.stdev(chunk) / statistics.mean(chunk) if statistics.mean(chunk) > 0 else 0
        if chunk_cv < 0.15:
            findings.append({
                "rule_id": "STAT_monotone_sequence",
                "category": "structure_stat",
                "severity": "medium",
                "match": f"Phrases {i+1}-{i+window}: longueurs {chunk}",
                "line": 0,
                "context": f"Séquence de {window} phrases de longueur quasi identique",
                "suggestion": "Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.",
            })
            break  # Une seule alerte par document pour ce type

    return findings


# ---------------------------------------------------------------------------
# Analyse de la diversité du vocabulaire
# ---------------------------------------------------------------------------
def analyze_vocabulary(text):
    """Détecte un vocabulaire trop répétitif (signe IA)."""
    text_clean = re.sub(r"^---\n.*?---\n", "", text, flags=re.DOTALL)
    text_clean = re.sub(r"^#+\s.*$", "", text_clean, flags=re.MULTILINE)
    text_clean = re.sub(r"^\|.*\|$", "", text_clean, flags=re.MULTILINE)
    text_clean = re.sub(r"[@\[\]{}()|#*_`~>]", "", text_clean)

    words = re.findall(r"\b[a-zéèêëàâäùûüôöïîç]{4,}\b", text_clean.lower())
    if len(words) < 100:
        return []

    # Mots de transition suspects
    transition_words = [
        "notamment", "également", "ainsi", "toutefois", "néanmoins",
        "cependant", "effectivement", "parallèlement", "simultanément",
    ]
    findings = []
    for tw in transition_words:
        count = words.count(tw)
        freq = count / len(words) * 1000  # pour mille
        if freq > 3.0:  # plus de 3 occurrences pour 1000 mots
            findings.append({
                "rule_id": f"VOCAB_{tw}",
                "category": "vocabulaire",
                "severity": "medium",
                "match": f"'{tw}' : {count}x ({freq:.1f}‰)",
                "line": 0,
                "context": f"Sur {len(words)} mots analysés",
                "suggestion": f"Le mot '{tw}' apparaît {count} fois ({freq:.1f} pour mille). "
                              f"Un humain varie davantage ses connecteurs.",
            })

    return findings


# ---------------------------------------------------------------------------
# Score global
# ---------------------------------------------------------------------------
SEVERITY_WEIGHTS = {"high": 3, "medium": 2, "low": 1}


def compute_score(findings, word_count):
    """Score de 0 (humain) à 100 (très IA)."""
    if word_count == 0:
        return 0
    raw = sum(SEVERITY_WEIGHTS.get(f["severity"], 1) for f in findings)
    # Normaliser par 1000 mots
    normalized = (raw / word_count) * 1000
    # Plafonner à 100
    return min(100, round(normalized * 2))


# ---------------------------------------------------------------------------
# Rapport
# ---------------------------------------------------------------------------
def generate_report(input_path, findings, score, word_count, mode="detect"):
    lines = []
    lines.append(f"# Audit anti-IA : {input_path}")
    lines.append("")
    lines.append(f"**Score IA** : {score}/100 ", )
    if score < 20:
        lines.append("(Faible risque de détection IA)")
    elif score < 40:
        lines.append("(Risque modéré)")
    elif score < 60:
        lines.append("(Risque élevé, réécriture recommandée)")
    else:
        lines.append("(Risque très élevé, réécriture nécessaire)")
    lines.append("")
    lines.append(f"**Mots analysés** : {word_count}")
    lines.append(f"**Problèmes détectés** : {len(findings)}")
    lines.append("")

    # Résumé par catégorie
    categories = {}
    for f in findings:
        cat = f.get("category", "autre")
        categories[cat] = categories.get(cat, 0) + 1
    if categories:
        lines.append("## Résumé par catégorie")
        lines.append("")
        lines.append("| Catégorie | Occurrences |")
        lines.append("|:----------|:----------:|")
        for cat, count in sorted(categories.items(), key=lambda x: -x[1]):
            lines.append(f"| {cat} | {count} |")
        lines.append("")

    # Résumé par sévérité
    severities = {}
    for f in findings:
        sev = f.get("severity", "medium")
        severities[sev] = severities.get(sev, 0) + 1
    if severities:
        lines.append("## Résumé par sévérité")
        lines.append("")
        for sev in ["high", "medium", "low"]:
            emoji = {"high": "!!!", "medium": "!!", "low": "!"}[sev]
            lines.append(f"- **{sev}** {emoji} : {severities.get(sev, 0)}")
        lines.append("")

    # Détails
    if findings:
        lines.append("## Détails")
        lines.append("")
        for i, f in enumerate(findings, 1):
            sev_mark = {"high": "[HIGH]", "medium": "[MED]", "low": "[LOW]"}
            lines.append(f"### {i}. {sev_mark.get(f['severity'], '')} {f['rule_id']}")
            if f["line"] > 0:
                lines.append(f"- **Ligne** : {f['line']}")
            lines.append(f"- **Match** : `{f['match']}`")
            lines.append(f"- **Contexte** : {f['context']}")
            lines.append(f"- **Suggestion** : {f['suggestion']}")
            lines.append("")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def audit_file(input_path, rules_path, out_dir, mode="detect", severity_filter=None):
    text = Path(input_path).read_text(encoding="utf-8")
    rules = load_rules(rules_path)

    # Word count (hors YAML, tableaux, etc.)
    clean = re.sub(r"^---\n.*?---\n", "", text, flags=re.DOTALL)
    clean = re.sub(r"^\|.*\|$", "", clean, flags=re.MULTILINE)
    word_count = len(clean.split())

    # Analyses
    findings = scan_regex(text, rules, severity_filter)
    findings += analyze_sentence_regularity(text)
    findings += analyze_vocabulary(text)

    # Trier par ligne
    findings.sort(key=lambda f: (f["line"], f["severity"] != "high"))

    # Score
    score = compute_score(findings, word_count)

    # Rapport
    report = generate_report(input_path, findings, score, word_count, mode)
    outdir = Path(out_dir)
    outdir.mkdir(parents=True, exist_ok=True)
    base = Path(input_path).stem

    md_path = outdir / f"audit_ai_{base}.md"
    json_path = outdir / f"audit_ai_{base}.json"

    md_path.write_text(report, encoding="utf-8")
    json_path.write_text(
        json.dumps({"score": score, "word_count": word_count,
                     "findings_count": len(findings), "findings": findings},
                    ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return score, len(findings), md_path


def main():
    parser = argparse.ArgumentParser(
        description="Audit anti-IA pour textes académiques français"
    )
    parser.add_argument("--input", help="Fichier .md à auditer")
    parser.add_argument("--all", action="store_true",
                        help="Auditer tous les chapitres (0*.md)")
    parser.add_argument("--rules", default="rules_fr/ai_isms_fr.yaml")
    parser.add_argument("--out", default="reports")
    parser.add_argument("--mode", choices=["detect", "rewrite"], default="detect")
    parser.add_argument("--severity", choices=["high", "medium", "low"],
                        help="Filtrer par sévérité")
    args = parser.parse_args()

    if args.all:
        files = sorted(Path(".").glob("0*.md"))
    elif args.input:
        files = [Path(args.input)]
    else:
        parser.error("Spécifier --input ou --all")
        return

    print("=" * 60)
    print("  AUDIT ANTI-IA - FRANÇAIS ACADÉMIQUE")
    print("=" * 60)
    print()

    total_score = 0
    results = []

    for f in files:
        score, count, report_path = audit_file(
            str(f), args.rules, args.out, args.mode, args.severity
        )
        total_score += score
        results.append((f.name, score, count))
        level = "OK" if score < 20 else "ATTENTION" if score < 40 else "ALERTE"
        print(f"  [{level:>9}] {f.name:45} Score: {score:3}/100  ({count} problèmes)")

    print()
    print("-" * 60)
    if results:
        avg = total_score / len(results)
        print(f"  Score moyen : {avg:.0f}/100")
        if avg < 20:
            print("  Verdict : Faible risque de détection IA")
        elif avg < 40:
            print("  Verdict : Risque modéré, quelques passages a retravailler")
        elif avg < 60:
            print("  Verdict : Risque élevé, réécriture recommandée")
        else:
            print("  Verdict : Risque très élevé, réécriture nécessaire")
    print(f"\n  Rapports générés dans : {args.out}/")
    print()


if __name__ == "__main__":
    main()
