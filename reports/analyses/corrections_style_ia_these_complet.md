# Corrections de style typé IA dans `these-complet.md`

_Rapport rédigé le 2026-05-14. Périmètre : `these-complet.md`, `filled/these-complet.md`, `filled_provisoire/these-complet.md`, et accessoirement `08_chapitre8_methodes.md`._

Cette passe corrige spécifiquement les formulations stylistiques typiques de l'écriture par modèle de langage qui subsistaient après les passes précédentes (citations et TODO). Aucun résultat, tableau, figure, hypothèse ou valeur statistique n'a été modifié. Les citations existantes sont toutes préservées. Aucune citation n'a été ajoutée pour cette passe.

---

## 1. Audit avant correction

L'exécution de `python3 scripts/audit_ai_fr.py --input these-complet.md` produit un audit silencieux car le script filtre les fichiers dont le nom ne commence pas par un chiffre. Un contournement par chargement direct des règles YAML (`.claude/rules_fr/ai_isms_fr.yaml`) sur `these-complet.md` a permis de mesurer la fréquence réelle de chaque motif. Le manuscrit était déjà très propre, mais sept catégories restaient à corriger.

| Motif | Catégorie | Sévérité | Avant | Après | Delta |
|:------|:----------|:--------:|------:|------:|------:|
| `désormais` | adverbe sur-utilisé (interdit explicite) | high | 6 | **0** | −6 |
| `joue un rôle` (hors énoncé H3) | verbe dramatique | medium | 1 | **0** | −1 |
| `insiste sur` | mention narrative déguisée (interdit explicite) | high | 7 | **0** | −7 |
| `révèle` (hors « se révèle » au sens d'« s'avérer ») | verbe dramatique | medium | 6 | **0** | −6 |
| `au cœur de` | métaphore cliché | medium | 1 | **0** | −1 |
| `levier` (acception métaphorique) | métaphore cliché | medium | 1 | **0** | −1 |
| `Par ailleurs` | connecteur sur-utilisé | medium | 1 | **0** | −1 |
| « décrire d'abord, comprendre ensuite, expliquer enfin » | triade structurelle symétrique | medium | 1 | **0** | −1 |
| **Total corrections appliquées** | | | **24** | | |

---

## 2. Nature des corrections appliquées

**24 substitutions** appliquées et synchronisées dans les trois fichiers globaux.

### 2.1 Suppression directe ou minimale (« désormais »)

Le mot `désormais` est interdit par la consigne d'écriture (cf. `feedback_writing_rules`). Il est éliminé sans réécriture du reste de la phrase quand le contexte le permet.

**Exemple ligne 60.**

- _Avant_ : « Cette transformation s'étend désormais à l'ensemble du fonctionnement institutionnel ».
- _Après_ : « Cette transformation s'étend à l'ensemble du fonctionnement institutionnel ».

### 2.2 Reformulation des mentions narratives déguisées (« insiste sur »)

Le tour « Auteur insiste sur X » est une mention narrative déguisée qui contourne la règle de citation parenthétique. Reformulé en énoncé direct + citation parenthétique.

**Exemple ligne 199.**

- _Avant_ : « Avgerou [-@avgerou_information_2008] insiste sur la nécessité de contextualiser la recherche en systèmes d'information dans les pays en développement. »
- _Après_ : « La recherche en systèmes d'information dans les pays en développement appelle une contextualisation systématique [@avgerou_information_2008]. »

**Exemple ligne 1943.**

- _Avant_ : « Au Nigeria, Ajani [-@ajani_exploring_2024] insiste sur les asymétries internes aux établissements, entre les départements qui bénéficient de projets internationaux et ceux qui n'en bénéficient pas. »
- _Après_ : « Les asymétries internes aux établissements nigérians, entre les départements qui bénéficient de projets internationaux et ceux qui n'en bénéficient pas, sont documentées [@ajani_exploring_2024]. »

### 2.3 Remplacement des verbes dramatiques (« révèle »)

Le verbe `révèle` comme verbe d'action (par opposition à `se révèle` au sens d'« s'avérer ») est remplacé par un verbe descriptif plus sobre (« fait apparaître », « indique »).

**Exemple ligne 78.**

- _Avant_ : « L'enseignement hybride dans les universités malgaches révèle un écart entre ce que les institutions disent faire et ce qui se déroule sur le terrain. »
- _Après_ : « L'enseignement hybride dans les universités malgaches fait apparaître un écart entre ce que les institutions disent faire et ce qui se déroule sur le terrain. »

**Préservation des deux occurrences de « se révèle ».** Les occurrences `se révèle souvent trop large` (l. 86) et `se révèle plus nuancé` (l. 151) emploient `se révéler` au sens d'« s'avérer » et restent inchangées car elles ne relèvent pas du tic stylistique.

### 2.4 Reformulation des métaphores cliché (« au cœur de », « levier »)

- _Avant_ (l. 378) : « ... placent au cœur de la gouvernance des systèmes d'information ».
- _Après_ : « ... placent au centre de la gouvernance des systèmes d'information ».

- _Avant_ (l. 62) : « un levier plus qu'une finalité ».
- _Après_ : « un moyen plus qu'une finalité ».

### 2.5 Connecteur sur-utilisé et triade symétrique

- _Avant_ (l. 1263) : « Les questionnaires trop incomplets ont par ailleurs été exclus ».
- _Après_ : « Les questionnaires trop incomplets ont également été exclus ».

- _Avant_ (l. 96) : « La progression est volontaire : décrire d'abord, comprendre ensuite, expliquer enfin. »
- _Après_ : « La progression est volontaire. La phase descriptive précède l'effort de compréhension, lui-même prolongé par l'explication. »

### 2.6 Préservation de l'énoncé formel de H3

Les cinq occurrences de « joue un rôle médiateur » (l. 34, 114, 502, 1685, 1875) constituent **l'énoncé formel de l'hypothèse H3** et sont **conservées telles quelles**. Seule la sixième occurrence isolée (l. 372 « le numérique joue un rôle croissant ») est reformulée en « le numérique occupe une place croissante ».

---

## 3. Fichiers synchronisés

| Fichier | Substitutions appliquées | Substitutions pertinentes |
|:--------|------------------------:|--------------------------:|
| `these-complet.md` | 24 / 24 | 24 |
| `filled/these-complet.md` | 24 / 24 | 24 |
| `filled_provisoire/these-complet.md` | 24 / 24 | 24 |
| `08_chapitre8_methodes.md` | 3 / 24 | 3 (seules les 3 occurrences propres au chapitre 8 sont concernées) |

Le chapitre 8 individuel n'inclut que trois des passages corrigés (« on insiste sur les points qui surprennent », « Si le questionnaire révèle », « Si cette vérification révèle ») car les autres se trouvent dans les chapitres 1, 2, 3, 5, 7, 9, 11, 13 et 14, hors du périmètre du fichier individuel `08_chapitre8_methodes.md`.

---

## 4. DOCX régénérés

| Fichier | Taille |
|:--------|-------:|
| `data_private/word_docs/these-complet.docx` | 3.4 Mo |
| `data_private/word_docs/these-complet-provisoire.docx` | 3.5 Mo |

Aucun DOCX n'est suivi par Git (`git ls-files "*.docx"` retourne vide).

---

## 5. Limites de la correction

- Les passages reformulés sont sobres et ne reproduisent pas le style original par symétrie inversée. Une relecture humaine est néanmoins recommandée pour vérifier la fluidité de chaque passage modifié, en particulier sur les phrases qui passaient d'une forme narrative à une forme parenthétique (lignes 199, 348, 1943).
- La triade « décrire-comprendre-expliquer » de la ligne 96 est l'une des deux triades symétriques détectables ; la seconde, ligne 60 (« on numérise d'abord les documents, on retravaille ensuite les processus, et l'on parle seulement après de transformation organisationnelle au sens fort »), n'est pas reformulée car elle décrit une séquence factuelle attribuée à Mergel.
- Le verbe « souligne » et l'expression « met en évidence » apparaissent dans le manuscrit et ne sont pas modifiés ici. Ils seront examinés dans une passe ultérieure le cas échéant.
- Aucune nouvelle citation n'a été ajoutée et aucune citation existante n'a été supprimée.

---

## 6. Points à vérifier manuellement

1. **Ligne 348** : la formulation « L'importance du contexte et de l'action dans la transformation des organisations est établie [@pettigrew_context_1987] » remplace une mention narrative ; vérifier que le rattachement à Pettigrew (1987) reste lisible dans le contexte de l'enchaînement Kotter → Autissier → Lewin → Pettigrew → Armenakis & Bedeian.
2. **Ligne 1925** : « fournit une lecture complémentaire centrée sur la dimension temporelle. Une transformation organisationnelle ne tient que si elle construit, dans la durée… ». Vérifier que la mention « Kotter rappelle qu'une transformation organisationnelle ne tient que… » qui était attribuée explicitement reste défendable sans nouveau rattachement, sachant que la citation `[@kotter_leading_1996]` apparaît juste avant.
3. **Ligne 96** : la triade reformulée « phase descriptive → effort de compréhension → explication » doit rester cohérente avec l'enchaînement des questions de recherche Q1 → Q2 → Q3 décrit dans le chapitre 5.

---

## 7. Comment relancer la vérification

```bash
python3 - <<'PY'
import re
from pathlib import Path
text = Path("these-complet.md").read_text(encoding="utf-8")
if text.startswith("---"):
    m = re.search(r"\n---\s*\n", text[3:])
    if m: text = text[m.end() + 3:]
patterns = [
    ("désormais",       r"\b[Dd]ésormais\b"),
    ("joue un rôle",    r"\bjoue un rôle\b(?! médiateur)"),
    ("insiste sur",     r"\binsiste sur\b"),
    ("révèle",          r"(?<!se )\brévèle\b"),
    ("au cœur de",      r"\bau cœur de\b"),
    ("levier",          r"\blevier\b"),
    ("Par ailleurs",    r"\b[Pp]ar ailleurs\b"),
]
for label, pat in patterns:
    print(f"  {len(re.findall(pat, text)):>3}  {label}")
PY
```

Chaque ligne doit afficher 0 pour confirmer que les cibles restent neutralisées.
