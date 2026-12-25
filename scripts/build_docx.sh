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

TEMPLATE="bibliography/reference-template.docx"
BIB="bibliography/references.bib"
CSL="bibliography/apa.csl"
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
    --metadata=toc-title:"TABLE DES MATIÈRES"
    --metadata=lang:fr-FR
    --lua-filter=scripts/pagebreak.lua
    --highlight-style=tango
)

compile_file() {
    local src="$1"
    local base
    base=$(basename "$src" .md)
    compile_file_as "$src" "${base}.docx"
}

compile_file_as() {
    local src="$1"
    local out_name="$2"
    local out="$OUT_DIR/$out_name"
    echo "  → $src → $out"
    pandoc "${PANDOC_OPTS[@]}" "$src" -o "$out"
    python3 scripts/postprocess_docx.py "$out"
}

TARGET="${1:-all}"

case "$TARGET" in
    these)
        echo "Compilation de these-complet.md..."
        compile_file "manuscript/these-complet.md"
        ;;
    chapters)
        echo "Compilation des chapitres individuels..."
        for f in manuscript/0*.md manuscript/1*.md; do
            [ -f "$f" ] && compile_file "$f"
        done
        ;;
    provisoire)
        echo "Compilation de la version provisoire..."
        mkdir -p build/filled_provisoire
        cp manuscript/these-complet.md build/filled_provisoire/these-complet-provisoire.md
        tmp_dir=$(mktemp -d)
        trap 'rm -rf "$tmp_dir"' RETURN
        python3 scripts/fill_placeholders.py data_collection/results_full_mock.yaml \
            --target build/filled_provisoire/these-complet-provisoire.md \
            --output-dir "$tmp_dir"
        while IFS= read -r fig; do
            name=$(basename "$fig")
            perl -0pi -e "s#figures/\\Q$name\\E#figures/provisoire/$name#g" "$tmp_dir/these-complet-provisoire.md"
        done < <(find figures/provisoire -maxdepth 1 -type f -name '*.png' | sort)
        compile_file_as "$tmp_dir/these-complet-provisoire.md" "these-complet-provisoire.docx"
        ;;
    all)
        echo "Compilation complète..."
        compile_file "manuscript/these-complet.md"
        for f in manuscript/0*.md manuscript/1*.md; do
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
