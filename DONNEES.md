# Politique de gestion des données et d'éthique

Ce document fixe les règles applicables au traitement des données collectées dans le cadre de la thèse doctorale **« Gestion pédagogique et administrative face à la transformation numérique : cas de l'Université de Mahajanga »**. Il complète les engagements éthiques pris auprès des autorités universitaires malgaches et des répondants ayant participé à l'enquête.

---

## 1. Principes

### 1.1 Confidentialité des répondants

Toute personne ayant répondu au questionnaire, accordé un entretien semi-directif ou fait l'objet d'une observation reste anonyme. Aucun identifiant nominatif, aucun fragment de verbatim permettant de réidentifier un acteur ne doit apparaître dans le dépôt public.

### 1.2 Non-publication des données brutes

Les fichiers de réponses individuelles, les enregistrements d'entretiens, les transcriptions intégrales et les fichiers d'analyse statistique contenant des identifiants ne sont **jamais** publiés. Ils restent stockés localement, idéalement sur un support chiffré, et accessibles uniquement à l'auteur et aux membres autorisés du jury en cas d'audit méthodologique.

### 1.3 Distinction sources publiques / sources privées

Le dépôt Git contient les sources scientifiques, les scripts de traitement, les métadonnées bibliographiques et les templates de collecte. Tout fichier susceptible de contenir des informations personnelles, des données nominatives ou du matériel sous droit d'auteur de tiers est exclu via `.gitignore`.

---

## 2. Catégories de données et localisation

### 2.1 Données qui ne doivent pas être versionnées

- Réponses individuelles au questionnaire (Excel/CSV de saisie).
- Enregistrements audio et transcriptions d'entretiens.
- Verbatims non anonymisés.
- Grilles d'observation remplies sur le terrain.
- Exports SPSS, Jamovi, NVivo, MAXQDA contenant des identifiants.
- PDF de cadrage administratif émis par l'UMG ou les autres universités (Arrêtés, conventions internes, notes de service).
- Documents personnels de cadrage (plans détaillés, présentations de soutenance, photos de terrain).

### 2.2 Données stockées dans `data_private/`

Le dossier `data_private/` est ignoré par Git et héberge :

- `data_private/word_docs/` — DOCX compilés par Pandoc, versions de travail.
- `data_private/pdfs/` — PDF sources et documents de cadrage non publiables.
- Autres sous-dossiers ad hoc pour les corpus qualitatifs et quantitatifs.

### 2.3 Données publiques versionnées

Le dépôt public contient :

- Sources Markdown des chapitres (texte académique).
- Scripts du pipeline d'analyse et de compilation.
- Métadonnées bibliographiques (`references.bib`, `references/references.json`).
- Templates de collecte vides (`data_collection/data_template.csv`, `results_template.yaml`, `variables_dictionary.csv`).
- Codebook des variables (`codebook_variables.md`).
- Règles d'audit (`rules_fr/`).
- Figures publiques (`figures/`).
- Documents méthodologiques (`PIPELINE.md`, `COMMANDES.md`, `DONNEES.md`).

---

## 3. Procédure d'anonymisation

Avant tout usage scientifique d'un verbatim ou d'une donnée individuelle, l'auteur applique une procédure d'anonymisation :

1. Remplacement des noms par des identifiants codés (par exemple `ENS_UMG_03` pour un enseignant de l'UMG).
2. Suppression des références à des unités, services ou positions trop spécifiques susceptibles de permettre l'identification indirecte.
3. Agrégation des effectifs lorsque les sous-groupes sont trop petits (règle des cinq personnes minimum par cellule de tableau croisé).
4. Vérification croisée par un tiers neutre avant publication.

---

## 4. Droits d'auteur des références bibliographiques

Le corpus bibliographique mobilisé pour la revue de littérature comprend des articles, ouvrages et rapports publiés par des tiers. Les PDF de ces documents ne sont pas redistribués via Git pour des raisons de droit d'auteur. Seules les **métadonnées** (`references.bib`, `references/references.json`) sont versionnées, ce qui permet à tout lecteur de retrouver les sources via leur DOI ou leur référence complète.

Les PDF eux-mêmes sont stockés localement et synchronisés via Zotero. Un index optionnel (`references/recentes_ref_index.json`, `references/recentes_ref_liens_valides.json`) liste les sources récentes utilisées dans la thèse.

---

## 5. Avant chaque commit

Vérifier que :

- aucun nom de répondant, aucune adresse électronique, aucun numéro de téléphone n'apparaît dans un fichier suivi par Git ;
- aucun verbatim attribuable à une personne identifiable n'est inséré dans un chapitre ;
- aucun fichier `.xlsx`, `.docx`, `.pdf` issu de la collecte n'est ajouté au suivi par erreur ;
- les sorties générées (`filled/`, `data_private/word_docs/`) restent ignorées.

Commande utile de vérification rapide :

```bash
git status
git diff --cached
git ls-files | grep -Ei "\.(xlsx|docx|pdf|sav|omv)$"
```

Si une commande retourne un fichier sensible, le retirer via :

```bash
git rm --cached <chemin>
```

(sans supprimer le fichier local).

---

## 6. Conservation et destruction

Les données brutes nominatives sont conservées pendant la durée nécessaire à la soutenance et à d'éventuelles vérifications académiques, puis archivées chiffrées ou détruites selon les engagements pris au moment de la collecte. La durée maximale de conservation est fixée à dix ans après la soutenance.

---

## 7. Contact

Pour toute question concernant cette politique ou pour exercer un droit d'accès, de rectification ou d'effacement portant sur une donnée vous concernant, contacter l'auteur :

- **BEZARA Roussel Florent** — doctorant EDGVM, Université de Mahajanga
- Adresse électronique professionnelle communiquée sur demande.
