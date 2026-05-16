# =============================================================================
# Makefile — pipeline de la thèse BEZARA (EDGVM / UMG)
# =============================================================================
# Workflow standard :
#   make install   # setup complet sur un nouveau poste
#   make doctor    # diagnostic de santé
#   make build     # compile la thèse complète en DOCX
#   make audit     # audit anti-IA sur tous les chapitres
#
# Voir aussi : docs/PIPELINE.md, docs/COMMANDES.md
# =============================================================================

.PHONY: help install doctor build build-chapters build-these build-provisoire audit audit-these fill clean

# Cible par défaut
help:
	@echo "Cibles disponibles :"
	@echo "  make install         Installer toutes les dépendances et configurer le hook Git"
	@echo "  make doctor          Diagnostic complet de l'environnement"
	@echo "  make build           Compiler tous les chapitres + these-complet en DOCX"
	@echo "  make build-these     Compiler uniquement these-complet en DOCX"
	@echo "  make build-chapters  Compiler chaque chapitre individuellement"
	@echo "  make build-provisoire Compiler la version provisoire (mock data + figures de travail)"
	@echo "  make audit           Audit anti-IA sur les 17 chapitres (granulaire)"
	@echo "  make audit-these     Audit anti-IA sur le document fusionné these-complet.md (global)"
	@echo "  make fill            Injecter les résultats statistiques dans les chapitres 9-12"
	@echo "  make clean           Nettoyer les sorties build/ (chapitres remplis)"

install:
	@bash scripts/setup.sh

doctor:
	@python3 scripts/doctor.py

build:
	@bash scripts/build_docx.sh all

build-these:
	@bash scripts/build_docx.sh these

build-chapters:
	@bash scripts/build_docx.sh chapters

build-provisoire:
	@bash scripts/build_docx.sh provisoire

audit:
	@python3 scripts/audit_ai_fr.py --all --mode detect

audit-these:
	@python3 scripts/audit_ai_fr.py --input manuscript/these-complet.md --mode detect

fill:
	@python3 scripts/fill_placeholders.py data_collection/results.yaml

clean:
	@echo "Nettoyage de build/ (chapitres remplis et synthèses)..."
	@rm -rf build/filled/* build/filled_provisoire/* build/synthese/*
	@echo "Done."
