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

.PHONY: help install install-deep doctor build build-chapters build-these build-provisoire generate generate-all generate-provisoire generate-all-provisoire audit audit-these audit-provisoire audit-all audit-deep analyse fill pipeline clean

# Cible par défaut
help:
	@echo "Cibles disponibles :"
	@echo "  make install         Installer toutes les dépendances et configurer le hook Git"
	@echo "  make install-deep    Installer transformers + torch (~2 Go) pour make audit-deep"
	@echo "  make doctor          Diagnostic complet de l'environnement"
	@echo "  make build           Compiler tous les chapitres + these-complet en DOCX"
	@echo "  make build-these     Compiler uniquement these-complet en DOCX"
	@echo "  make build-chapters  Compiler chaque chapitre individuellement"
	@echo "  make build-provisoire Compiler la version provisoire (mock data + figures de travail)"
	@echo "  make generate FILE=<path> Compiler un fichier .md arbitraire en .docx"
	@echo "  make generate-all    Compiler tous les .md du manuscrit en .docx (alias de build)"
	@echo "  make generate-provisoire Compiler these-complet-provisoire.docx (alias de build-provisoire)"
	@echo "  make generate-all-provisoire Compiler chapitres 9-12 + these-complet en versions provisoire"
	@echo "  make audit           Audit anti-IA sur les 17 chapitres (granulaire)"
	@echo "  make audit-these     Audit anti-IA sur le document fusionné these-complet.md (global)"
	@echo "  make audit-provisoire Audit anti-IA sur la version provisoire avec mock data injectées"
	@echo "  make audit-all       Lancer les 3 audits ci-dessus à la suite"
	@echo "  make audit-deep      Détection IA approfondie via HuggingFace (nécessite install-deep)"
	@echo "  make analyse         Analyser saisie_questionnaires.xlsx -> results.yaml"
	@echo "  make fill            Remplir les placeholders in-place (chapitres 9-12 + these-complet.md)"
	@echo "  make pipeline        Tout-en-un fin d'enquête : analyse + fill + audit + build"
	@echo "  make clean           Nettoyer les sorties build/ (chapitres remplis)"

install:
	@bash scripts/setup.sh

install-deep:
	@echo "Installation des dépendances pour audit-deep (~2 Go)..."
	@python3 -m pip install --user --upgrade -r requirements-deep.txt
	@echo "Done. Lancer : make audit-deep"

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

generate:
	@if [ -z "$(FILE)" ]; then \
		echo "Erreur : préciser le fichier avec FILE=<chemin>"; \
		echo "Exemple : make generate FILE=manuscript/01_chapitre1_etat_art.md"; \
		exit 1; \
	fi
	@if [ ! -f "$(FILE)" ]; then \
		echo "Erreur : fichier introuvable : $(FILE)"; \
		exit 1; \
	fi
	@bash scripts/build_docx.sh "$(FILE)"

generate-all: build

generate-provisoire: build-provisoire

generate-all-provisoire:
	@mkdir -p build/filled_provisoire
	@echo "Préparation des sources provisoires (chapitres 9-12)..."
	@for f in manuscript/09_*.md manuscript/1[012]_*.md; do \
		name=$$(basename $$f .md); \
		cp $$f build/filled_provisoire/$${name}-provisoire.md; \
	done
	@echo "Injection des mock data..."
	@for f in build/filled_provisoire/0[9]_*-provisoire.md build/filled_provisoire/1[012]_*-provisoire.md; do \
		python3 scripts/fill_placeholders.py data_collection/results_full_mock.yaml \
			--target $$f --in-place > /dev/null; \
	done
	@echo "Compilation des chapitres provisoires..."
	@for f in build/filled_provisoire/0[9]_*-provisoire.md build/filled_provisoire/1[012]_*-provisoire.md; do \
		bash scripts/build_docx.sh $$f; \
	done
	@echo "Compilation de these-complet-provisoire..."
	@$(MAKE) --no-print-directory build-provisoire

audit:
	@python3 scripts/audit_ai_fr.py --all --mode detect

audit-these:
	@python3 scripts/audit_ai_fr.py --input manuscript/these-complet.md --mode detect

audit-provisoire:
	@mkdir -p build/filled_provisoire reports/audits/provisoire
	@cp manuscript/these-complet.md build/filled_provisoire/these-complet-provisoire.md
	@python3 scripts/fill_placeholders.py data_collection/results_full_mock.yaml \
		--target build/filled_provisoire/these-complet-provisoire.md --in-place > /dev/null
	@python3 scripts/audit_ai_fr.py --input build/filled_provisoire/these-complet-provisoire.md \
		--mode detect --out reports/audits/provisoire

audit-deep:
	@python3 scripts/audit_deep.py

audit-all: audit audit-these audit-provisoire
	@echo ""
	@echo "═══════════════════════════════════════════════════════════"
	@echo "  Trois audits anti-IA terminés."
	@echo "    Chapitres : reports/audits/"
	@echo "    These     : reports/audits/audit_ai_these-complet.*"
	@echo "    Provisoire: reports/audits/provisoire/"
	@echo "═══════════════════════════════════════════════════════════"

analyse:
	@python3 scripts/analyse_from_xlsx.py --show

fill:
	@python3 scripts/fill_placeholders.py data_collection/results.yaml --in-place

pipeline: analyse fill audit build
	@echo ""
	@echo "═══════════════════════════════════════════════════════════"
	@echo "  Pipeline complet terminé."
	@echo "  DOCX prêts dans : data_private/word_docs/"
	@echo "═══════════════════════════════════════════════════════════"

clean:
	@echo "Nettoyage de build/ (chapitres remplis et synthèses)..."
	@rm -rf build/filled/* build/filled_provisoire/* build/synthese/*
	@echo "Done."
