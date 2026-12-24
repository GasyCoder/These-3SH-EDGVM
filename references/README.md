# Bibliographie — gestion et conventions

Ce dossier rassemble les **métadonnées bibliographiques** mobilisées dans la thèse. Les PDF des articles, ouvrages et rapports ne sont pas versionnés dans Git pour des raisons de droit d'auteur. Seules les références au format BibTeX et CSL-JSON sont publiques.

---

## 1. Source principale : Zotero

La bibliographie est gérée dans Zotero. Le groupe Zotero personnel sert de source unique de vérité. À chaque ajout ou modification dans Zotero, un export est régénéré et placé à la racine du projet.

- **Export BibTeX** → `references.bib` (à la racine).
- **Export CSL-JSON** → `references/references.json`.

Les deux exports doivent rester synchronisés. En cas de divergence, le fichier BibTeX fait foi car c'est celui que Pandoc utilise lors de la compilation.

---

## 2. Fichiers versionnés dans ce dossier

| Fichier | Rôle |
|:--------|:-----|
| `references.json` | Bibliographie complète au format CSL-JSON |
| `recentes_ref_index.json` | Index des références récentes utilisées dans la thèse |
| `recentes_ref_liens_valides.json` | Liens vérifiés des sources récentes |
| `new-sources-pdf/analyse-sources.md` | Notes d'analyse des sources les plus récentes |
| `new-sources-pdf/citation-400482633.bib` | Fragment BibTeX isolé |
| `new-sources-pdf/lien-book-google` | Lien vers un livre Google Books |
| `new-sources-pdf/TransfoNum.png` | Illustration libre utilisée dans les schémas |
| `references_with_files_bib/references.bib` | Export Zotero alternatif (avec chemins de PJ locaux) |
| `lien-google-drive` | Pointeur vers le dossier Drive privé des PDF |

Le fichier principal `references.bib` se trouve à la **racine** du dépôt, pas dans ce dossier, pour rester proche de Pandoc.

---

## 3. Fichiers **non** versionnés (locaux uniquement)

Depuis le 24/12/2026, les PDF d'articles et de livres sont rangés à un seul endroit : la bibliothèque thématique `Biblio-These_ORGANISEE/`, dossiers `00_` à `11_`, qui contient ce dépôt. Les champs `file` des deux fichiers `references.bib` pointent vers elle.

Les sous-dossiers suivants, exclus par `.gitignore`, ne contiennent plus que des pages web enregistrées et des documents de contexte :

- `references/recentes_ref/`
- `references/references_with_files_bib/files/`

Ces fichiers restent disponibles localement pour le travail de l'auteur, mais ne sont pas redistribués via Git pour respecter les droits d'auteur des éditeurs.

---

## 4. Ajouter une nouvelle référence

1. **Dans Zotero** : ajouter la référence avec toutes ses métadonnées (auteur, titre, année, DOI, ISBN).
2. **Exporter** :
   - `Fichier > Exporter la bibliothèque… > Format BibTeX` → écraser `references.bib` à la racine.
   - `Fichier > Exporter la bibliothèque… > Format CSL JSON` → écraser `references/references.json`.
3. **Vérifier le clé de citation** dans `references.bib` (par défaut : `@auteur_motcle_annee`).
4. **Utiliser dans un chapitre** :
   ```markdown
   La transformation numérique modifie les jeux d'acteurs [@crozier_acteur_1977].
   Heeks [-@heeks_information_2002] avait théorisé ce décalage.
   ```
5. **Recompiler** pour vérifier que Pandoc résout correctement la citation :
   ```bash
   bash scripts/build_docx.sh chapters
   ```

---

## 5. Style de citation

Le style appliqué est **APA 7e édition**, défini par le fichier `apa.csl` à la racine. Conventions adoptées dans la rédaction :

- Citation parenthétique en fin de phrase : `[@cle]`.
- Citation narrative (le nom apparaît dans le texte) : `[-@cle]`.
- Plusieurs sources groupées : `[@cle1; @cle2; @cle3]`.

Conformément aux règles de style de la thèse, **jamais** de formulation type « X (année) montre que… » dans le corps du texte ; la mention narrative doit rester sobre et factuelle.

---

## 6. Vérification d'intégrité

Pour vérifier qu'une clé de citation utilisée dans les chapitres existe bien dans `references.bib` :

```bash
# Lister les clés de citation utilisées
grep -rhoE "@[a-zA-Z0-9_-]+" --include="*.md" | sort -u > /tmp/used_keys.txt

# Lister les clés présentes dans references.bib
grep -oE "^@[a-zA-Z]+\{[a-zA-Z0-9_-]+," references.bib \
  | sed 's/.*{//;s/,$//' | sort -u > /tmp/bib_keys.txt

# Différence (clés citées mais absentes de la bib)
comm -23 /tmp/used_keys.txt /tmp/bib_keys.txt
```

---

## 7. Sauvegarde des PDF

Les PDF correspondants aux références sont sauvegardés dans :

1. **Zotero** (bibliothèque locale + WebDAV/Zotero Storage).
2. **Drive privé** (pointeur dans `references/lien-google-drive`).
3. **Sauvegarde locale chiffrée** sur poste de travail.

Aucune copie publique n'est mise à disposition via ce dépôt Git.
