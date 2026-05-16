#!/usr/bin/env python3
"""
audit_ai_fr.py - Détecteur de tics d'IA en français académique
===============================================================
Deux modes :
  --mode detect   : signale les passages suspects (défaut)
  --mode rewrite  : signale ET applique des reformulations automatiques
                    Produit un fichier .rewrite.md et un rapport .diff

Usage :
  python scripts/audit_ai_fr.py --input manuscript/01_chapitre1_etat_art.md
  python scripts/audit_ai_fr.py --input manuscript/01_chapitre1_etat_art.md --mode rewrite
  python scripts/audit_ai_fr.py --input manuscript/these-complet.md --mode detect --severity high
  python scripts/audit_ai_fr.py --all   # audite tous les chapitres
  python scripts/audit_ai_fr.py --all --mode rewrite --apply  # applique les corrections in-place
"""
import argparse
import difflib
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
# Réécriture automatique
# ---------------------------------------------------------------------------
def apply_rewrites(text, rules):
    """Applique les rewrites définis dans les règles YAML.
    Retourne (texte_corrigé, liste_des_substitutions).
    """
    substitutions = []
    result = text

    for r in rules:
        if "rewrites" not in r:
            continue
        for rw in r["rewrites"]:
            pat = rw["pattern"]
            repl = rw["replace"]
            flags = re.IGNORECASE
            if "\n" in pat:
                flags |= re.DOTALL
            try:
                regex = re.compile(pat, flags=flags)
            except re.error:
                continue

            for m in regex.finditer(result):
                # Calculer la ligne avant remplacement
                line_num = result[:m.start()].count("\n") + 1
                original = m.group(0)
                replaced = regex.sub(repl, original, count=1)
                # Fixer la casse : si le original commençait par majuscule
                # et que le remplacement est vide (suppression), mettre
                # la première lettre suivante en majuscule
                if replaced == "" or replaced.isspace():
                    # On note la substitution mais on la fera en bloc
                    pass
                substitutions.append({
                    "rule_id": r["id"],
                    "line": line_num,
                    "original": original.strip(),
                    "replacement": replaced.strip(),
                })

            # Appliquer toutes les substitutions pour cette règle
            new_result = regex.sub(repl, result)
            if new_result != result:
                result = new_result

    # Nettoyer : recapitaliser après suppression en début de phrase
    # Pattern: ". lettre_minuscule" -> ". Lettre_majuscule"
    result = re.sub(
        r'([.!?]\s+)([a-zéèêàâùûôïî])',
        lambda m: m.group(1) + m.group(2).upper(),
        result
    )
    # Début de ligne après un saut (début de paragraphe)
    result = re.sub(
        r'(\n\n)([a-zéèêàâùûôïî])',
        lambda m: m.group(1) + m.group(2).upper(),
        result
    )
    # Doubles espaces -> simple
    result = re.sub(r'  +', ' ', result)

    return result, substitutions


def generate_diff(original, rewritten, filename):
    """Génère un diff unifié entre l'original et la réécriture."""
    orig_lines = original.splitlines(keepends=True)
    new_lines = rewritten.splitlines(keepends=True)
    diff = difflib.unified_diff(
        orig_lines, new_lines,
        fromfile=f"a/{filename}",
        tofile=f"b/{filename}",
        lineterm=""
    )
    return "".join(diff)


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
def generate_report(input_path, findings, score, word_count,
                    mode="detect", substitutions=None):
    lines = []
    lines.append(f"# Audit anti-IA : {input_path}")
    lines.append(f"**Mode** : {mode}")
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
    if substitutions:
        lines.append(f"**Corrections appliquées** : {len(substitutions)}")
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

    # Substitutions (mode rewrite)
    if substitutions:
        lines.append("## Corrections appliquées")
        lines.append("")
        lines.append("| # | Règle | Ligne | Avant | Après |")
        lines.append("|:-:|:------|:-----:|:------|:------|")
        for i, s in enumerate(substitutions, 1):
            before = s["original"][:50].replace("|", "\\|")
            after = s["replacement"][:50].replace("|", "\\|") if s["replacement"] else "*(supprimé)*"
            lines.append(f"| {i} | {s['rule_id']} | {s['line']} | `{before}` | `{after}` |")
        lines.append("")

    # Détails
    if findings:
        lines.append("## Détails des détections")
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
def audit_file(input_path, rules_path, out_dir, mode="detect",
               severity_filter=None, apply_inplace=False):
    text = Path(input_path).read_text(encoding="utf-8")
    rules = load_rules(rules_path)

    # Word count (hors YAML, tableaux, etc.)
    clean = re.sub(r"^---\n.*?---\n", "", text, flags=re.DOTALL)
    clean = re.sub(r"^\|.*\|$", "", clean, flags=re.MULTILINE)
    word_count = len(clean.split())

    # Analyses (détection)
    findings = scan_regex(text, rules, severity_filter)
    findings += analyze_sentence_regularity(text)
    findings += analyze_vocabulary(text)

    # Trier par ligne
    findings.sort(key=lambda f: (f["line"], f["severity"] != "high"))

    # Score
    score = compute_score(findings, word_count)

    # Mode rewrite : appliquer les substitutions
    substitutions = []
    rewritten = None
    if mode == "rewrite" and findings:
        rewritten, substitutions = apply_rewrites(text, rules)

    # Rapport
    report = generate_report(input_path, findings, score, word_count,
                             mode, substitutions)
    outdir = Path(out_dir)
    outdir.mkdir(parents=True, exist_ok=True)
    base = Path(input_path).stem

    md_path = outdir / f"audit_ai_{base}.md"
    json_path = outdir / f"audit_ai_{base}.json"

    md_path.write_text(report, encoding="utf-8")

    json_data = {
        "score": score, "word_count": word_count,
        "findings_count": len(findings), "findings": findings,
    }

    # Mode rewrite : sauvegarder le fichier corrigé + diff
    if mode == "rewrite" and rewritten and rewritten != text:
        if apply_inplace:
            # Écrire directement dans le fichier source
            Path(input_path).write_text(rewritten, encoding="utf-8")
            json_data["applied"] = True
            json_data["substitutions_count"] = len(substitutions)
        else:
            # Sauvegarder à côté
            rewrite_path = outdir / f"{base}.rewrite.md"
            rewrite_path.write_text(rewritten, encoding="utf-8")
            json_data["rewrite_path"] = str(rewrite_path)

        # Générer le diff
        diff_text = generate_diff(text, rewritten, Path(input_path).name)
        diff_path = outdir / f"audit_ai_{base}.diff"
        diff_path.write_text(diff_text, encoding="utf-8")
        json_data["diff_path"] = str(diff_path)
        json_data["substitutions_count"] = len(substitutions)

    json_path.write_text(
        json.dumps(json_data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return score, len(findings), md_path, len(substitutions)


def main():
    parser = argparse.ArgumentParser(
        description="Audit anti-IA pour textes académiques français"
    )
    parser.add_argument("--input", help="Fichier .md à auditer")
    parser.add_argument("--all", action="store_true",
                        help="Auditer tous les chapitres (0*.md)")
    parser.add_argument("--rules", default=".claude/rules_fr/ai_isms_fr.yaml")
    parser.add_argument("--out", default="reports/audits")
    parser.add_argument("--mode", choices=["detect", "rewrite"], default="detect")
    parser.add_argument("--severity", choices=["high", "medium", "low"],
                        help="Filtrer par sévérité")
    parser.add_argument("--apply", action="store_true",
                        help="En mode rewrite, appliquer les corrections in-place")
    parser.add_argument("--threshold", type=int, default=None,
                        help="Score seuil (exit 1 si dépassé, pour pre-commit)")
    args = parser.parse_args()

    if args.all:
        manuscript_dir = Path("manuscript")
        files = sorted(manuscript_dir.glob("0*.md"))
        files += sorted(manuscript_dir.glob("1*.md"))
        # En mode --all, ne garder que les chapitres numérotés (00 à 15)
        files = [f for f in files if f.suffix == ".md" and f.name[0].isdigit()]
    elif args.input:
        files = [Path(args.input)]
    else:
        parser.error("Spécifier --input ou --all")
        return

    print("=" * 60)
    print(f"  AUDIT ANTI-IA - FRANÇAIS ACADÉMIQUE  [{args.mode.upper()}]")
    print("=" * 60)
    print()

    total_score = 0
    results = []
    total_fixes = 0

    for f in files:
        score, count, report_path, fixes = audit_file(
            str(f), args.rules, args.out, args.mode,
            args.severity, args.apply
        )
        total_score += score
        total_fixes += fixes
        results.append((f.name, score, count, fixes))
        level = "OK" if score < 20 else "ATTENTION" if score < 40 else "ALERTE"
        fix_info = f"  {fixes} corrections" if args.mode == "rewrite" and fixes else ""
        print(f"  [{level:>9}] {f.name:45} Score: {score:3}/100  ({count} problèmes){fix_info}")

    print()
    print("-" * 60)
    if results:
        avg = total_score / len(results)
        print(f"  Score moyen : {avg:.0f}/100")
        if args.mode == "rewrite" and total_fixes:
            applied = "appliquées in-place" if args.apply else "proposées (voir reports/)"
            print(f"  Corrections : {total_fixes} {applied}")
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

    # Exit code pour pre-commit hook
    if args.threshold is not None and results:
        avg = total_score / len(results)
        if avg > args.threshold:
            print(f"  BLOQUÉ : score moyen {avg:.0f} > seuil {args.threshold}")
            sys.exit(1)


if __name__ == "__main__":
    main()
