#!/usr/bin/env bash
# =============================================================================
# build_docx.sh - Compile les .md en .docx avec pandoc
# =============================================================================
# Usage :
#   bash scripts/build_docx.sh           # compile tout
#   bash scripts/build_docx.sh these     # compile uniquement these-complet
#   bash scripts/build_docx.sh chapters  # compile uniquement les chapitres
# =============================================================================
set -euo pipefail

cd "$(dirname "$0")/.."

TEMPLATE="reference-template.docx"
BIB="references.bib"
CSL="apa.csl"
OUT_DIR="data_private/word_docs"

# Régénérer le template si nécessaire
if [ ! -f "$TEMPLATE" ] || [ "scripts/build_reference_template.py" -nt "$TEMPLATE" ]; then
    echo "→ Régénération du template..."
    python3 scripts/build_reference_template.py
fi

mkdir -p "$OUT_DIR"

# Options pandoc communes
# IMPORTANT : --number-sections DÉSACTIVÉ (sinon pandoc ajoute 12, 13.1, etc.)
PANDOC_OPTS=(
    --from=markdown+smart+pipe_tables+table_captions+implicit_figures
    --to=docx
    --reference-doc="$TEMPLATE"
    --citeproc
    --bibliography="$BIB"
    --csl="$CSL"
    --toc
    --toc-depth=3
    --highlight-style=tango
)

compile_file() {
    local src="$1"
    local base
    base=$(basename "$src" .md)
    local out="$OUT_DIR/${base}.docx"
    echo "  → $src → $out"
    pandoc "${PANDOC_OPTS[@]}" "$src" -o "$out"
}

TARGET="${1:-all}"

case "$TARGET" in
    these)
        echo "Compilation de these-complet.md..."
        compile_file "these-complet.md"
        ;;
    chapters)
        echo "Compilation des chapitres individuels..."
        for f in 0*.md 1*.md; do
            [ -f "$f" ] && compile_file "$f"
        done
        ;;
    all)
        echo "Compilation complète..."
        compile_file "these-complet.md"
        for f in 0*.md 1*.md; do
            [ -f "$f" ] && compile_file "$f"
        done
        ;;
    *)
        # Compiler un fichier spécifique
        if [ -f "$TARGET" ]; then
            compile_file "$TARGET"
        else
            echo "Usage: $0 [these|chapters|all|<fichier.md>]"
            exit 1
        fi
        ;;
esac

echo ""
echo "Fichiers générés dans : $OUT_DIR/"
