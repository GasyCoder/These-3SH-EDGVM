#!/usr/bin/env python3
"""doctor.py — Diagnostic de santé du projet de thèse.

Vérifie que tout l'environnement (Python, paquets, Pandoc, fichiers
critiques, structure, hooks) est en place pour faire tourner le
pipeline sans surprise.

Sortie colorée. Codes de retour :
  0  tout OK (peut-être avec des warnings)
  1  au moins une vérification critique échoue

Usage :
    doctor                # via alias
    python3 scripts/doctor.py
    python3 scripts/doctor.py --strict   # warnings deviennent erreurs
"""
from __future__ import annotations

import argparse
import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# --- Couleurs ANSI ---
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"

# Désactiver les couleurs si pas un TTY
if not sys.stdout.isatty():
    GREEN = RED = YELLOW = BLUE = BOLD = DIM = RESET = ""

OK = f"{GREEN}✓{RESET}"
KO = f"{RED}✗{RESET}"
WARN = f"{YELLOW}⚠{RESET}"

errors: list[str] = []
warnings: list[str] = []


def section(title: str) -> None:
    print(f"\n{BOLD}{BLUE}── {title}{RESET}")


def check_ok(msg: str, detail: str = "") -> None:
    suffix = f" {DIM}({detail}){RESET}" if detail else ""
    print(f"  {OK} {msg}{suffix}")


def check_warn(msg: str, hint: str = "") -> None:
    print(f"  {WARN} {msg}")
    if hint:
        print(f"      {DIM}{hint}{RESET}")
    warnings.append(msg)


def check_fail(msg: str, hint: str = "") -> None:
    print(f"  {KO} {msg}")
    if hint:
        print(f"      {DIM}{hint}{RESET}")
    errors.append(msg)


# ---------------------------------------------------------------------------
# Vérifications
# ---------------------------------------------------------------------------

def check_python() -> None:
    section("Environnement Python")
    v = sys.version_info
    if v >= (3, 9):
        check_ok(f"Python {v.major}.{v.minor}.{v.micro}")
    elif v >= (3, 8):
        check_warn(
            f"Python {v.major}.{v.minor}.{v.micro}",
            "version 3.9+ recommandée pour les scripts du pipeline",
        )
    else:
        check_fail(
            f"Python {v.major}.{v.minor} trop ancien",
            "installer Python 3.9+",
        )


def check_packages() -> None:
    section("Paquets Python requis")
    required = {
        "yaml": "pyyaml",
        "pandas": "pandas",
        "openpyxl": "openpyxl",
        "docx": "python-docx",
        "matplotlib": "matplotlib",
    }
    optional = {
        "statsmodels": "statsmodels",
        "scipy": "scipy",
    }
    for mod, pip_name in required.items():
        if importlib.util.find_spec(mod):
            check_ok(f"{pip_name}")
        else:
            check_fail(
                f"{pip_name} manquant",
                f"pip install {pip_name}",
            )
    for mod, pip_name in optional.items():
        if importlib.util.find_spec(mod):
            check_ok(f"{pip_name}", "optionnel")
        else:
            check_warn(
                f"{pip_name} absent",
                f"optionnel, mais utile : pip install {pip_name}",
            )


def check_external_tools() -> None:
    section("Outils externes")
    pandoc = shutil.which("pandoc")
    if pandoc:
        try:
            out = subprocess.check_output(
                [pandoc, "--version"], text=True, timeout=5
            )
            version = out.splitlines()[0]
            check_ok("pandoc", version)
        except Exception:
            check_ok("pandoc", "version inconnue")
    else:
        check_fail("pandoc absent du PATH", "sudo apt install pandoc")

    perl = shutil.which("perl")
    if perl:
        check_ok("perl", "utilisé par build_docx.sh")
    else:
        check_warn("perl absent", "build_docx.sh provisoire en a besoin")

    git = shutil.which("git")
    if git:
        try:
            out = subprocess.check_output(
                [git, "--version"], text=True, timeout=5
            )
            check_ok("git", out.strip())
        except Exception:
            check_ok("git")
    else:
        check_fail("git absent du PATH")


def check_critical_files() -> None:
    section("Fichiers critiques")
    files = [
        ("bibliography/references.bib", True),
        ("bibliography/apa.csl", True),
        ("bibliography/reference-template.docx", True),
        (".claude/rules_fr/ai_isms_fr.yaml", True),
        (".claude/rules_fr/rules.yaml", False),
        ("references/references.json", True),
        ("scripts/build_docx.sh", True),
        ("scripts/audit_ai_fr.py", True),
        ("scripts/fill_placeholders.py", True),
        ("scripts/git-hooks/pre-commit", True),
    ]
    for rel, critical in files:
        p = ROOT / rel
        if p.exists():
            size = p.stat().st_size
            human = f"{size // 1024} Ko" if size >= 1024 else f"{size} o"
            check_ok(rel, human)
        elif critical:
            check_fail(f"{rel} manquant")
        else:
            check_warn(f"{rel} absent")


def check_manuscript() -> None:
    section("Manuscrit")
    manuscript = ROOT / "manuscript"
    if not manuscript.is_dir():
        check_fail("manuscript/ introuvable", "déplacer les chapitres .md ici")
        return
    chapters = sorted(manuscript.glob("0[0-9]_*.md")) + sorted(
        manuscript.glob("1[0-5]_*.md")
    )
    n = len(chapters)
    if n >= 16:
        check_ok(f"{n} chapitres détectés", "00 à 15")
    elif n > 0:
        check_warn(
            f"{n} chapitres seulement", "16 ou 17 attendus (00 à 15)"
        )
    else:
        check_fail("aucun chapitre trouvé dans manuscript/")
    these = manuscript / "these-complet.md"
    if these.exists():
        size_ko = these.stat().st_size // 1024
        check_ok("manuscript/these-complet.md", f"{size_ko} Ko")
    else:
        check_warn(
            "these-complet.md absent",
            "régénérable par fusion des chapitres",
        )


def check_directory_structure() -> None:
    section("Structure des dossiers")
    expected = [
        "manuscript",
        "bibliography",
        "docs",
        "scripts",
        "scripts/git-hooks",
        "figures",
        "figures/provisoire",
        "diagrams",
        "fiches",
        "references",
        "data_collection",
        "reports",
        "reports/audits",
        "reports/analyses",
        "reports/archive",
        "reports/rewrites",
        "reports/plagiat",
    ]
    for d in expected:
        if (ROOT / d).is_dir():
            check_ok(d + "/")
        else:
            check_fail(f"{d}/ manquant")


def check_git_hook() -> None:
    section("Hook pre-commit (audit anti-IA)")
    try:
        out = subprocess.check_output(
            ["git", "-C", str(ROOT), "config", "--get", "core.hooksPath"],
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=5,
        ).strip()
    except subprocess.CalledProcessError:
        out = ""

    if out == "scripts/git-hooks":
        check_ok("core.hooksPath = scripts/git-hooks")
    elif out:
        check_warn(
            f"core.hooksPath = {out}",
            "attendu : scripts/git-hooks",
        )
    else:
        check_warn(
            "core.hooksPath non configuré",
            "git config core.hooksPath scripts/git-hooks",
        )

    hook = ROOT / "scripts" / "git-hooks" / "pre-commit"
    if hook.exists():
        if os.access(hook, os.X_OK):
            check_ok("scripts/git-hooks/pre-commit", "exécutable")
        else:
            check_warn(
                "scripts/git-hooks/pre-commit non exécutable",
                "chmod +x scripts/git-hooks/pre-commit",
            )
    else:
        check_fail("scripts/git-hooks/pre-commit manquant")


def check_writable_dirs() -> None:
    section("Dossiers en écriture")
    write_dirs = ["build", "build/filled", "reports/audits", "reports/analyses"]
    for d in write_dirs:
        p = ROOT / d
        if not p.exists():
            try:
                p.mkdir(parents=True, exist_ok=True)
                check_ok(f"{d}/", "créé")
            except OSError as e:
                check_fail(f"{d}/ création impossible : {e}")
                continue
        if os.access(p, os.W_OK):
            check_ok(f"{d}/")
        else:
            check_fail(f"{d}/ non accessible en écriture")


def check_data_pipeline() -> None:
    section("Pipeline de données (optionnel)")
    xlsx = ROOT / "data_collection" / "saisie_questionnaires.xlsx"
    if xlsx.exists():
        check_ok("data_collection/saisie_questionnaires.xlsx")
    else:
        check_warn(
            "saisie_questionnaires.xlsx absent",
            "généré par build_saisie_xlsx.py, requis pour analyse_from_xlsx",
        )

    results = ROOT / "data_collection" / "results.yaml"
    results_mock = ROOT / "data_collection" / "results_full_mock.yaml"
    if results.exists():
        check_ok("data_collection/results.yaml")
    elif results_mock.exists():
        check_warn(
            "results.yaml absent",
            "results_full_mock.yaml présent — version mock seulement",
        )
    else:
        check_warn(
            "aucun results*.yaml",
            "lancer analyse_from_xlsx.py pour produire results.yaml",
        )


# ---------------------------------------------------------------------------
# Entrée
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Diagnostic de santé du projet de thèse"
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Traiter les warnings comme des erreurs",
    )
    args = parser.parse_args()

    print(f"{BOLD}Doctor — diagnostic du projet de thèse{RESET}")
    print(f"{DIM}Racine : {ROOT}{RESET}")

    check_python()
    check_packages()
    check_external_tools()
    check_critical_files()
    check_manuscript()
    check_directory_structure()
    check_git_hook()
    check_writable_dirs()
    check_data_pipeline()

    # Résumé
    print()
    print(f"{BOLD}── Résumé{RESET}")
    if not errors and not warnings:
        print(f"  {GREEN}{BOLD}Tout est sain. Bon travail.{RESET}")
        return 0
    if errors:
        print(f"  {RED}{len(errors)} erreur(s){RESET}")
    if warnings:
        print(f"  {YELLOW}{len(warnings)} avertissement(s){RESET}")
    print()

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
