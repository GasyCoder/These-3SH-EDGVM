#!/usr/bin/env python3
"""
fill_placeholders.py
====================
Remplace les {{PLACEHOLDER}} dans les chapitres .md par les valeurs
definies dans un fichier YAML de resultats.

Workflow :
  1. Collecter les donnees (questionnaires)
  2. Saisir dans data_template.csv puis importer dans SPSS
  3. Executer analyse_spss.sps dans SPSS
  4. Reporter chaque resultat dans data_collection/results.yaml
  5. Lancer ce script :
       python3 scripts/fill_placeholders.py data_collection/results.yaml

Options :
  --input         fichier YAML de resultats (requis)
  --target        fichier .md a remplir (defaut : tous les chapitres 9-12)
  --output-dir    dossier de sortie (defaut : build/filled/)
  --in-place      ecrire directement dans le fichier source
  --check         ne rien ecrire, juste lister les placeholders non remplis
"""
import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Erreur : PyYAML requis. Installer avec : pip install pyyaml")
    sys.exit(1)


PLACEHOLDER_RE = re.compile(r"\{\{([A-Z0-9_]+)\}\}")


def load_values(yaml_path):
    """Charge le dictionnaire de valeurs depuis le YAML."""
    data = yaml.safe_load(Path(yaml_path).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Le YAML doit etre un dictionnaire cle: valeur")
    # Convertir toutes les valeurs en str et nettoyer
    return {k: str(v) if v is not None else "" for k, v in data.items()}


def find_placeholders(text):
    """Retourne la liste des placeholders presents dans un texte."""
    return set(PLACEHOLDER_RE.findall(text))


def fill(text, values, stats):
    """Remplace les {{X}} par values[X]. Met a jour les stats."""
    def repl(m):
        key = m.group(1)
        if key in values and values[key].strip():
            stats["filled"] += 1
            return values[key]
        else:
            stats["missing"].add(key)
            return m.group(0)  # Laisser tel quel

    return PLACEHOLDER_RE.sub(repl, text)


def process_file(md_path, values, output_dir, in_place, check_only):
    """Traite un seul fichier .md."""
    text = Path(md_path).read_text(encoding="utf-8")
    placeholders_before = find_placeholders(text)

    stats = {"filled": 0, "missing": set()}
    new_text = fill(text, values, stats)

    # Afficher le resume
    total = len(placeholders_before)
    filled = stats["filled"]
    missing = stats["missing"]

    print(f"\n[{md_path}]")
    print(f"  Placeholders trouves  : {total}")
    print(f"  Remplaces             : {filled}")
    print(f"  Non remplis           : {len(missing)}")

    if check_only:
        if missing:
            print("  Manquants :")
            for m in sorted(missing)[:20]:
                print(f"    - {m}")
            if len(missing) > 20:
                print(f"    ... et {len(missing) - 20} autres")
        return total, filled, len(missing)

    # Ecriture
    if in_place:
        Path(md_path).write_text(new_text, encoding="utf-8")
        print(f"  Ecrit in-place : {md_path}")
    else:
        out_dir = Path(output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / Path(md_path).name
        out_path.write_text(new_text, encoding="utf-8")
        print(f"  Ecrit : {out_path}")

    return total, filled, len(missing)


def main():
    parser = argparse.ArgumentParser(description="Remplir les placeholders YAML -> MD")
    parser.add_argument("yaml_file", nargs="?", default="data_collection/results.yaml",
                        help="Fichier YAML des resultats")
    parser.add_argument("--target", nargs="+",
                        help="Fichiers .md a remplir (defaut : chapitres 9-12)")
    parser.add_argument("--output-dir", default="build/filled",
                        help="Dossier de sortie (defaut : filled/)")
    parser.add_argument("--in-place", action="store_true",
                        help="Ecrire dans le fichier source (ATTENTION: irreversible)")
    parser.add_argument("--check", action="store_true",
                        help="Ne rien ecrire, juste verifier")
    args = parser.parse_args()

    yaml_path = Path(args.yaml_file)
    if not yaml_path.exists():
        print(f"Erreur : {yaml_path} introuvable.")
        print(f"Copier d abord data_collection/results_template.yaml vers {yaml_path}")
        sys.exit(1)

    values = load_values(yaml_path)
    print(f"Valeurs chargees : {len(values)} entrees")
    non_empty = sum(1 for v in values.values() if v.strip())
    print(f"Valeurs renseignees : {non_empty}/{len(values)}")

    # Determiner les fichiers cibles
    if args.target:
        targets = [Path(t) for t in args.target]
    else:
        manuscript_dir = Path("manuscript")
        targets = sorted(manuscript_dir.glob("09_*.md")) \
                + sorted(manuscript_dir.glob("1[012]_*.md"))
        # Inclure aussi these-complet.md s'il existe
        these_complet = manuscript_dir / "these-complet.md"
        if these_complet.exists():
            targets.append(these_complet)

    if not targets:
        print("Aucun fichier cible trouve.")
        sys.exit(1)

    print(f"\nFichiers a traiter : {len(targets)}")

    total_all = filled_all = missing_all = 0
    for t in targets:
        if not t.exists():
            print(f"  SKIP : {t} introuvable")
            continue
        t_total, t_filled, t_missing = process_file(
            t, values, args.output_dir, args.in_place, args.check
        )
        total_all += t_total
        filled_all += t_filled
        missing_all += t_missing

    print("\n" + "=" * 60)
    print(f"TOTAL : {filled_all}/{total_all} placeholders remplis "
          f"({missing_all} manquants)")
    print("=" * 60)

    if args.check and missing_all > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
