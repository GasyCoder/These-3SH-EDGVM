# Commandes utiles — classées par usage

Référentiel des commandes les plus fréquentes pour ce dépôt. Les commandes destructives sont signalées **explicitement**. À utiliser comme aide-mémoire, pas comme script automatique.

---

## 1. Vérifier l'état de Git

```bash
# Branche active et état de la copie de travail
git status

# Toutes les branches locales et distantes
git branch -a

# Historique condensé avec graphique
git log --oneline --decorate --graph --all --max-count=30

# Différences entre branches
git diff master..feature/setup-pipeline --stat

# Lister les fichiers suivis par catégorie
git ls-files | wc -l
git ls-files "*.docx"
git ls-files "*.pdf" | head -20
git ls-files data_private/
```

---

## 2. Générer le fichier Excel de saisie

```bash
python3 scripts/build_saisie_xlsx.py
```

Sortie : `data_collection/saisie_questionnaires.xlsx` (**privé**, ignoré par Git).

---

## 3. Lancer l'analyse Python

```bash
# Afficher les résultats sans modifier les chapitres
python3 scripts/analyse_from_xlsx.py --show

# Analyser et alimenter results.yaml
python3 scripts/analyse_from_xlsx.py

# Analyser et remplir directement les chapitres 9-12
python3 scripts/analyse_from_xlsx.py --fill
```

---

## 4. Remplir les chapitres avec results.yaml

```bash
# Vérifier la couverture des placeholders sans rien écrire
python3 scripts/fill_placeholders.py data_collection/results.yaml --check

# Remplir et écrire dans build/filled/
python3 scripts/fill_placeholders.py data_collection/results.yaml --output-dir build/filled
```

---

## 5. Compiler les chapitres en Word

```bash
# Tout (chapitres + these-complet)
bash scripts/build_docx.sh all

# Le document fusionné seulement
bash scripts/build_docx.sh these

# Les chapitres individuels seulement
bash scripts/build_docx.sh chapters

# Un chapitre précis avec Pandoc en direct
pandoc manuscript/09_chapitre9_profil_descriptif.md \
  -o data_private/word_docs/09_chapitre9_profil_descriptif.docx \
  --citeproc \
  --bibliography=bibliography/references.bib \
  --csl=bibliography/apa.csl \
  --reference-doc=reference-template.docx \
  -V lang=fr
```

Les DOCX sont écrits dans `data_private/word_docs/` (hors Git).

---

## 6. Auditer le style IA

```bash
# Tous les chapitres, détection seule
python3 scripts/audit_ai_fr.py --all --mode detect

# Un chapitre précis
python3 scripts/audit_ai_fr.py --input 13_partie4_discussion.md --mode detect

# Mode réécriture suggérée (relire avant d'accepter)
python3 scripts/audit_ai_fr.py --all --mode rewrite

# Audit du document fusionné
python3 scripts/audit_ai_fr.py --input manuscript/these-complet.md --mode detect
```

Rapports déposés dans `reports/`.

---

## 7. Nettoyer les fichiers suivis par Git

> **Attention.** `git rm --cached` retire un fichier du suivi sans le supprimer localement. `rm` ou `git rm` (sans `--cached`) supprime le fichier sur le disque.

```bash
# Vérifier d'abord ce qui est suivi
git ls-files | grep -Ei "\.(xlsx|docx|pdf|sav|omv)$"

# Retirer un fichier précis du suivi
git rm --cached data_collection/saisie_questionnaires.xlsx

# Retirer un dossier complet du suivi (récursivement)
git rm --cached -r references/recentes_ref/

# Voir l'effet d'une règle de .gitignore sur un fichier
git check-ignore -v --no-index <chemin>
```

Après nettoyage :

```bash
git status
git add .gitignore <fichiers supprimés du suivi>
git commit -m "Cleanup: retirer du suivi les fichiers privés et générés"
```

---

## 8. Fusion propre vers `master`

> **À exécuter après vérification et commit complet sur `feature/setup-pipeline`.**

### 8.1 Cas standard : fusion sans réécriture d'historique

```bash
# 1. Position de départ : feature/setup-pipeline à jour
git checkout feature/setup-pipeline
git status   # doit être propre
git push origin feature/setup-pipeline

# 2. Bascule sur master
git checkout master
git pull origin master

# 3. Fusion (un commit de merge si divergence)
git merge feature/setup-pipeline

# 4. Vérification
git status
git log --oneline --decorate --graph --max-count=10

# 5. Publication
git push origin master
```

### 8.2 Cas où `origin/master` a divergé de `feature/setup-pipeline`

Si `origin/master` contient des commits non inclus dans `feature/setup-pipeline` (par exemple un ancien PR mergé), trois options :

**Option A — Fusion classique** (préserve l'historique des deux côtés) :

```bash
git checkout master
git pull origin master
git merge feature/setup-pipeline
# Résoudre les conflits éventuels, surtout sur .gitignore et README.md
git push origin master
```

**Option B — Réécrire `master` sur `feature/setup-pipeline`** (destructif, requiert confirmation) :

```bash
# DESTRUCTIF : remplace l'historique de master par celui de feature
git checkout master
git reset --hard feature/setup-pipeline
git push origin master --force-with-lease   # ATTENTION : confirmer avant
```

**Option C — Squash merge** (un seul commit propre sur master) :

```bash
git checkout master
git pull origin master
git merge --squash feature/setup-pipeline
git commit -m "Organize thesis repository pipeline and public documentation"
git push origin master
```

### 8.3 Supprimer la branche de feature après fusion

```bash
# Suppression locale (sûr si déjà fusionnée)
git branch -d feature/setup-pipeline

# Suppression distante (DESTRUCTIF, à confirmer)
git push origin --delete feature/setup-pipeline
```

---

## 9. Récupération et inspection rapide

```bash
# Annuler une modification locale non commitée sur un fichier
git checkout -- <fichier>

# Voir l'historique d'un fichier
git log --follow -p -- <fichier>

# Voir les changements à venir avant de pull
git fetch origin
git log HEAD..origin/master --oneline

# Retrouver un fichier supprimé
git log --all --full-history -- <chemin>
git checkout <commit>^ -- <chemin>
```

---

## 10. Notes de sécurité

- Ne **jamais** lancer `git rm` (sans `--cached`) sur un fichier non commité ou ignoré : il est supprimé du disque.
- Ne **jamais** faire `git reset --hard` sans avoir vérifié `git status` et `git stash` au préalable.
- Ne **jamais** faire `git push --force` sur `master` sans communiquer avec les collaborateurs.
- Avant tout commit qui touche `data_private/`, `data_collection/saisie_*.xlsx` ou `references/*.pdf`, vérifier que `.gitignore` couvre bien le chemin.
- Pour un fichier sensible déjà commité dans l'historique distant, le `git rm --cached` n'efface que le suivi actuel ; pour l'effacer du passé il faut réécrire l'historique (`git filter-repo`), opération destructive à discuter explicitement.
