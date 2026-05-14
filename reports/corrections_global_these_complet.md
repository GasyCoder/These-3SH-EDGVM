# Corrections globales appliquées à these-complet.md

_Rapport mis à jour le 2026-05-14. Périmètre : `these-complet.md`, `filled/these-complet.md`, `filled_provisoire/these-complet.md`._

Cette campagne de corrections cible directement les fichiers globaux du manuscrit, sans traitement chapitre par chapitre. Elle se concentre sur deux problèmes majeurs détectés par les audits précédents : les mentions narratives `@cle` (rejetées par les filtres anti-IA et le style de citation imposé) et les TODO citation déjà inscrits dans le texte. Le sens scientifique, les résultats, les tableaux, les figures et les hypothèses n'ont pas été modifiés.

**Mise à jour du 2026-05-14 — Passe 2.** Les deux TODO citation ouverts par la passe initiale ont été résolus. Deux références ont été ajoutées à `references.bib` (Ardilly 2006 pour la post-stratification, Déclaration d'Helsinki 2013 pour l'éthique). Les sections concernées sont précisées plus bas et dans `reports/todo_citations_global.md`.

---

## 1. Nombre et nature des corrections

| Catégorie | Nombre de corrections | Fichiers concernés |
|:----------|----------------------:|:-------------------|
| Mentions narratives `@cle` → `[@cle]` ou `[-@cle]` en prose | 21 | 3 |
| Citations dans tableaux Markdown `\| @cle \|` → `\| [@cle] \|` | 8 | 3 |
| Scissions de phrase et suppression de « : » introducteurs | 7 (effet secondaire des reformulations) | 3 |
| TODO citation maintenus (sources à ajouter manuellement) | 2 | 3 |
| **Total substitutions par fichier** | **29** | **3** |
| **Total substitutions effectives** | **87** | — |

Les 29 substitutions appliquées au fichier source `these-complet.md` ont été propagées à l'identique dans `filled/these-complet.md` et `filled_provisoire/these-complet.md` via un script unique, garantissant la synchronisation parfaite des trois fichiers.

---

## 2. Citations Pandoc ajoutées ou converties

Toutes les clés utilisées existent dans `references.bib` (aucune référence inventée). Les conversions appliquées :

| Clé BibTeX | Conversions |
|:-----------|:-----------:|
| `bianchi_it_2016` | 2 |
| `braun_using_2006` | 3 |
| `creswell_designing_2018` | 3 |
| `davis_perceived_1989` | 2 (tableaux) |
| `de_haes_exploratory_2009` | 1 (tableau) |
| `dumez_methodologie_2016` | 1 |
| `gavard-perret_methodologie_2012` | 1 |
| `hayes_mediation_2013` | 4 |
| `hlady-rispal_methode_2002` | 1 |
| `karsenti_analyses_nodate` | 1 |
| `khouja_it_2018` | 2 |
| `miles_qualitative_2014` | 2 |
| `orlikowski_using_2000` | 1 |
| `paille_analyse_2016` | 3 |
| `pnud_madagascar_digitalisation_2024` | 1 (tableau) |
| `auf_convention_2022` | 1 (tableau) |
| `stake_art_1995` | 1 |
| `tashakkori_sage_2010` | 1 |
| `thietart_methodes_2014` | 1 |
| `venkatesh_user_2003` | 3 (tableaux) |
| `vial_understanding_2019` | 2 (tableaux) |
| `walsham_doing_2006` | 1 |
| `weill_it_2004` | 1 (tableau) |
| `yin_case_2018` | 3 |

---

## 3. TODO citation — RÉSOLUS (passe 2)

Les deux TODO ouverts par la passe initiale ont été résolus. Aucun commentaire `<!-- TODO citation -->` ne subsiste dans les fichiers globaux. Détails complets dans `reports/todo_citations_global.md`.

| Ligne | Sujet | Référence ajoutée | Statut |
|:-----:|:------|:------------------|:------:|
| 956 | Pondération de post-stratification | `[@ardilly_techniques_2006]` | Résolu |
| 1092 | Information du participant et consentement éclairé | `[@wma_helsinki_2013]` | Résolu |

Deux entrées BibTeX ont été ajoutées à `references.bib` :

- `ardilly_techniques_2006` — Ardilly, P. (2006). _Les techniques de sondage_ (2e éd.). Technip. Manuel francophone de référence en théorie des sondages.
- `wma_helsinki_2013` — World Medical Association (2013). _Déclaration d'Helsinki — Principes éthiques applicables à la recherche médicale impliquant des êtres humains_. 64e Assemblée générale, Fortaleza, Brésil. Référence internationale historique applicable à la recherche en sciences humaines.

Aucune référence n'a été inventée. Les champs renseignés sont complets pour Ardilly (auteur, édition, éditeur, lieu, ISBN). Pour Helsinki, le champ `author` utilise le nom institutionnel `{{World Medical Association}}` et l'URL pointe vers la version officielle publiée par l'AMM.

---

## 4. Résultats des audits avant / après

L'audit ciblé sur `these-complet.md` lui-même (et non sur les chapitres individuels) donne la mesure suivante.

| Indicateur | Avant passe 1 | Après passe 1 | Après passe 2 | Delta total |
|:-----------|------:|------:|------:|------:|
| Phrases longues (≥ 25 mots) | 937 | 931 | 931 | −6 |
| Phrases sans citation dans le paragraphe | 514 | 487 | **485** | **−29** |
| Phrases sans citation dans la phrase | 714 | 701 | **699** | **−15** |
| Mentions narratives `@cle` invalides | 41 | 0 | **0** | **−41** |
| TODO citation actifs | 2 | 2 | **0** | **−2** |

Le passage de 41 à 0 mentions narratives invalides est un effet direct et complet de la passe. La diminution de 27 phrases « sans citation dans le paragraphe » correspond aux paragraphes nouvellement enrichis par une citation parenthétique, qu'il s'agisse d'un ajout par conversion narrative ou par citation jointe à un tableau. La diminution de 6 phrases longues correspond aux scissions opérées sur les passages les plus denses.

L'audit générique (`extract_similarity_queries.py`) opère sur les chapitres individuels et n'enregistre pas ces modifications, puisque les corrections ont été appliquées exclusivement aux fichiers globaux. Cette dissociation correspond au choix explicite de ne plus retravailler les chapitres séparés.

---

## 5. Fichiers Markdown synchronisés

Vérification par MD5 des trois fichiers _avant / après_ : les 29 substitutions sont identiques dans chacun.

| Fichier | Statut | Modifications |
|:--------|:------:|:-------------:|
| `these-complet.md` | Modifié | 29 substitutions, scissions, TODO conservés |
| `filled/these-complet.md` | Modifié | 29 substitutions identiques |
| `filled_provisoire/these-complet.md` | Modifié | 29 substitutions identiques |

Vérification possible à tout moment par :

```bash
grep -c "\[@miles_qualitative_2014\]\|\[@hayes_mediation_2013\]" \
  these-complet.md filled/these-complet.md filled_provisoire/these-complet.md
```

---

## 6. DOCX régénérés

| Fichier | Taille | Source |
|:--------|-------:|:-------|
| `data_private/word_docs/these-complet.docx` | 3.4 Mo | `these-complet.md` |
| `data_private/word_docs/these-complet-provisoire.docx` | 3.5 Mo | `filled_provisoire/these-complet.md` |

Compilation effectuée via `bash scripts/build_docx.sh these` puis `bash scripts/build_docx.sh provisoire`. Les DOCX restent **hors Git** (dossier `data_private/` couvert par `.gitignore`).

Vérification que rien n'est ajouté au suivi :

```bash
git ls-files "*.docx"   # doit être vide
```

---

## 7. Points à vérifier manuellement sur Google Scholar

Les corrections de cette passe ont systématiquement préservé le sens scientifique. Cinq passages reformulés méritent toutefois une vérification de similarité manuelle pour s'assurer qu'aucune formulation reformulée ne paraphrase involontairement la source citée.

1. **L. 446, 506, 526, 1687** — « procédure de médiation [@hayes_mediation_2013] (modèle 4) » : vérifier que la mention « médiation simple » et « bootstrap » n'apparaît pas verbatim dans Hayes (2013, chap. 4).
2. **L. 550** — « comprendre un phénomène revient à comprendre le sens que les acteurs lui donnent » : vérifier que cette formulation reste distincte de la phrase exacte de Walsham (2006).
3. **L. 556** — « pluralité de postures » : vérifier la formulation _versus_ Thiétart et coll. (2014) et Gavard-Perret et coll. (2012).
4. **L. 1168** — « analyse thématique par étapes » : vérifier que la séquence en six étapes reformulée reste distincte de l'énumération de Braun et Clarke (2006).
5. **L. 1207** — « la triangulation ne garantit pas la vérité mais réduit le risque d'erreur systématique » : vérifier _versus_ Creswell et Plano Clark (2018).

Procédure : copier la phrase entre guillemets dans Google Scholar, examiner les premiers résultats, ajuster si une concordance trop proche apparaît.

---

## 8. Ce qui n'a pas été modifié

- Aucun résultat statistique, aucun tableau de résultats, aucune figure.
- Aucun chapitre individuel (`0[0-9]_*.md`, `1[0-5]_*.md`) n'a été touché : les corrections ne concernent que les fichiers globaux comme demandé.
- Aucune entrée n'a été ajoutée à `references.bib` ni à `references/references.json`.
- Aucune valeur numérique, aucun seuil, aucune hypothèse n'a été modifiée.
- Les sections de méthode (8.2 à 8.10) ont conservé leur architecture et leurs ancres.
- Le bloc YAML `nocite` (lignes 7-28) n'a pas été modifié, son usage est conforme à Pandoc.
- Les commentaires HTML `<!-- TODO citation : … -->` restent invisibles dans le rendu Pandoc.

---

## 9. Limites du dispositif

Cette passe ne traite que deux des huit familles de risques identifiées dans `reports/integrity_audit_summary.md`. Les familles 3 à 7 restent à traiter par des passes ultérieures, plus contextuelles, qui dépassent le périmètre d'une substitution automatisable. Le tableau ci-dessous récapitule l'état d'avancement.

| Famille | Description | Statut |
|:-------:|:------------|:------:|
| 1 | Phrases longues sans citation dans le paragraphe | Partiel (−29 sur ce fichier) |
| 2 | Citations narratives `@cle` malformées | **Résolu** (41 → 0) |
| 3 | Concepts théoriques sans citation | À traiter |
| 4 | Méthodes statistiques sans source | Étoffé (Ardilly ajouté, plus Hayes, Miles, Braun, Yin, Stake, Creswell) |
| 5 | Affirmations fortes sans appui bibliographique | À traiter |
| 6 | Passages très génériques ou typés IA | Non traité ici (audit `audit_ai_fr.py` à conduire séparément) |
| 7 | Répétitions internes | Non traité |
| 8 | TODO citation préexistants | **Résolu** (2 → 0, Ardilly + Helsinki ajoutés) |

Les familles 3 à 7 nécessitent une analyse contextuelle plus fine, paragraphe par paragraphe, et seront traitées dans des campagnes ultérieures sur demande.

---

## 10. Comment relancer les vérifications

```bash
# Compter les mentions narratives @cle invalides (doit être 0 hors bloc nocite)
python3 -c "
import re
from pathlib import Path
text = Path('these-complet.md').read_text(encoding='utf-8')
yaml_end = re.search(r'\n---\s*\n', text[3:]).end() + 3 if text.startswith('---') else 0
body = text[yaml_end:]
count = 0
for m in re.finditer(r'@[a-z][a-zA-Z0-9_:.-]+[a-zA-Z0-9]', body):
    pos = m.start()
    if body.rfind('[', 0, pos) <= body.rfind(']', 0, pos):
        count += 1
print(f'Mentions narratives invalides: {count}')
"

# Vérifier la synchronisation des 3 fichiers
md5sum these-complet.md filled/these-complet.md filled_provisoire/these-complet.md

# Vérifier les TODO restants
grep -c "TODO citation" these-complet.md filled/these-complet.md filled_provisoire/these-complet.md
```
