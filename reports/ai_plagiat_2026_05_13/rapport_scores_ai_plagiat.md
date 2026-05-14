# Rapport détaillé, scores détecteur IA et plagiat

**Manuscrit audité** : `filled_provisoire/these-complet.md`
**Date de génération** : 13 mai 2026
**Statut** : pré-diagnostic local, non équivalent à Turnitin, Compilatio, Ouriginal ou Scribbr.

## 1. Résumé exécutif

| Indicateur | Score | Lecture |
|:--|--:|:--|
| Score détecteur IA local, manuscrit complet | **1/100** | faible risque de détection IA |
| Alertes IA détectées | **8** | 1 fortes, 4 moyennes, 3 faibles |
| Score plagiat local indicatif | **8/100** | faible risque local |
| Chevauchement avec corpus local hors manuscrit | **0.23 %** des segments de 13 mots | comparaison limitée aux fichiers locaux disponibles |
| Répétitions internes exactes | **0.00 %** des mots de paragraphes longs | 0 groupes de paragraphes identiques |
| Proximités internes fortes | **1** paires principales retenues | seuil Jaccard ≥ 0,42 sur segments de 10 mots |
| Paragraphes longs sans citation, zones théoriques | **63/158** (39.9 %) | indicateur d’attribution à surveiller, pas preuve de plagiat |

**Lecture générale** : le score IA est très bas. Le score plagiat local reste bas selon les seuils internes et ne montre pas de chevauchement massif avec les fichiers locaux. Le contrôle ne remplace pas un passage dans un logiciel institutionnel, car les bases web et éditoriales ne sont pas interrogées.

## 2. Méthode de calcul

Le score IA repose sur les règles locales `.claude/rules_fr/ai_isms_fr.yaml` : connecteurs surutilisés, tournures impersonnelles, adverbes vagues, structures trop symétriques, clichés rédactionnels, régularité statistique des phrases et répétition de certains connecteurs. Le score va de 0 à 100 ; plus il est élevé, plus le texte ressemble à un texte généré selon ces règles.

Le score plagiat local est un score d’alerte construit pour ce manuscrit. Il combine trois contrôles : chevauchement par segments de 13 mots avec les textes locaux hors manuscrit, répétitions internes exactes de paragraphes longs, et paragraphes théoriques longs sans citation. Ce score ne consulte pas le web ni les bases fermées des éditeurs. Il sert à préparer la thèse avant un passage dans un logiciel institutionnel.

## 3. Scores IA par chapitre

| Partie | Fichier audité | Mots | Score IA | Alertes | Fortes | Moyennes | Faibles | Catégorie dominante |
|:--|:--|--:|--:|--:|--:|--:|--:|:--|
| Résumé / Abstract | `filled_provisoire/00_resume_abstract.md` | 673 | **0/100** | 0 | 0 | 0 | 0 | - |
| Introduction générale | `00_introduction_generale.md` | 4008 | **1/100** | 1 | 0 | 1 | 0 | structure_stat |
| Chapitre 1 | `01_chapitre1_etat_art.md` | 3542 | **1/100** | 1 | 0 | 1 | 0 | structure_stat |
| Chapitre 2 | `02_chapitre2_concepts_modeles.md` | 4584 | **1/100** | 1 | 1 | 0 | 0 | introductions |
| Chapitre 3 | `03_chapitre3_cadres_theoriques.md` | 3453 | **2/100** | 2 | 0 | 2 | 0 | structure_stat |
| Chapitre 4 | `04_chapitre4_hypotheses.md` | 2101 | **0/100** | 0 | 0 | 0 | 0 | - |
| Chapitre 5 | `05_chapitre5_epistemologie_design.md` | 2280 | **0/100** | 0 | 0 | 0 | 0 | - |
| Chapitre 6 | `06_chapitre6_terrain.md` | 2140 | **0/100** | 0 | 0 | 0 | 0 | - |
| Chapitre 7 | `07_chapitre7_materiels.md` | 1461 | **0/100** | 0 | 0 | 0 | 0 | - |
| Chapitre 8 | `08_chapitre8_methodes.md` | 6511 | **1/100** | 1 | 0 | 1 | 0 | structure_stat |
| Chapitre 9 | `filled_provisoire/09_chapitre9_profil_descriptif.md` | 1011 | **6/100** | 2 | 0 | 1 | 1 | connecteurs |
| Chapitre 10 | `filled_provisoire/10_chapitre10_pratiques_numeriques.md` | 1208 | **5/100** | 2 | 0 | 1 | 1 | structure_stat |
| Chapitre 11 | `filled_provisoire/11_chapitre11_analyses_hypotheses.md` | 1371 | **3/100** | 1 | 0 | 1 | 0 | structure_stat |
| Chapitre 12 | `filled_provisoire/12_chapitre12_synthese_quali_quanti.md` | 1677 | **0/100** | 0 | 0 | 0 | 0 | - |
| Partie 4 Discussion | `13_partie4_discussion.md` | 12156 | **0/100** | 2 | 0 | 1 | 1 | structure_stat |
| Conclusion générale | `14_conclusion_generale.md` | 4601 | **2/100** | 2 | 0 | 2 | 0 | structure_stat |
| Annexe glossaire | `15_annexe_glossaire.md` | 1015 | **0/100** | 0 | 0 | 0 | 0 | - |

### Alertes IA du manuscrit complet

| # | Sévérité | Règle | Ligne | Extrait | Suggestion |
|--:|:--|:--|--:|:--|:--|
| 1 | medium | `STAT_monotone_sequence` | 0 | Séquence de 5 phrases de longueur quasi identique | Varier la longueur dans ce passage. Couper ou fusionner certaines phrases. |
| 2 | high | `C09_dans_un_monde` | 306 | ...ons. Le Shadow AI prolonge le Shadow IT dans un environnement où les outils ne nécessitent plus d'instal... | Introduction IA générique par excellence. Commencer par un fait précis |
| 3 | medium | `C05_au_coeur` | 378 | ...en [-@de_haes_exploratory_2009] placent au cœur de la gouvernance des systèmes d'informati... | Métaphore surutilisée par les IA. Reformuler : 'central dans', 'essentiel pour' |
| 4 | medium | `C01_par_ailleurs` | 1263 | ... Les questionnaires trop incomplets ont par ailleurs été exclus afin de préserver la qualité... | Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer |
| 5 | low | `C03_particulierement` | 1265 | ...ativité nationale. Cette précision vaut particulièrement pour les 30 réponses issues des univers... | Vérifier la fréquence. Acceptable si ponctuel, tic si systématique |
| 6 | low | `C01_neanmoins` | 1561 | ...ce ou par l'établissement. Elles posent néanmoins une question de souveraineté et de conf... | Acceptable mais vérifier qu'il n'est pas systématique. Alterner avec 'mais', 'pourtant', 'cependant' |
| 7 | low | `C03_particulierement` | 1893 | ...propriation ; il en constitue une forme particulièrement visible lorsque les acteurs s'approprie... | Vérifier la fréquence. Acceptable si ponctuel, tic si systématique |
| 8 | medium | `C04_d_abord_ensuite_enfin` | 2071 | ...rendre.  Les apports pratiques tiennent d'abord à une cartographie hiérarchisée des besoins, construite à partir des classements fournis par les répondants à la question H du qu | Triade systématique. Vérifier que ce n'est pas une structure IA mécanique |

## 4. Scores plagiat local par chapitre

| Partie | Fichier audité | Mots nettoyés | Segments de 13 mots | Segments retrouvés dans corpus local | Taux de chevauchement |
|:--|:--|--:|--:|--:|--:|
| Résumé / Abstract | `filled_provisoire/00_resume_abstract.md` | 673 | 661 | 0 | **0.00 %** |
| Introduction générale | `00_introduction_generale.md` | 3861 | 3849 | 0 | **0.00 %** |
| Chapitre 1 | `01_chapitre1_etat_art.md` | 3421 | 3409 | 4 | **0.12 %** |
| Chapitre 2 | `02_chapitre2_concepts_modeles.md` | 4438 | 4426 | 0 | **0.00 %** |
| Chapitre 3 | `03_chapitre3_cadres_theoriques.md` | 3363 | 3351 | 0 | **0.00 %** |
| Chapitre 4 | `04_chapitre4_hypotheses.md` | 2067 | 2053 | 0 | **0.00 %** |
| Chapitre 5 | `05_chapitre5_epistemologie_design.md` | 2247 | 2235 | 0 | **0.00 %** |
| Chapitre 6 | `06_chapitre6_terrain.md` | 2059 | 2047 | 96 | **4.69 %** |
| Chapitre 7 | `07_chapitre7_materiels.md` | 1357 | 1345 | 0 | **0.00 %** |
| Chapitre 8 | `08_chapitre8_methodes.md` | 6367 | 6354 | 0 | **0.00 %** |
| Chapitre 9 | `filled_provisoire/09_chapitre9_profil_descriptif.md` | 912 | 900 | 0 | **0.00 %** |
| Chapitre 10 | `filled_provisoire/10_chapitre10_pratiques_numeriques.md` | 1144 | 1132 | 0 | **0.00 %** |
| Chapitre 11 | `filled_provisoire/11_chapitre11_analyses_hypotheses.md` | 1246 | 1234 | 0 | **0.00 %** |
| Chapitre 12 | `filled_provisoire/12_chapitre12_synthese_quali_quanti.md` | 1625 | 1613 | 0 | **0.00 %** |
| Partie 4 Discussion | `13_partie4_discussion.md` | 11734 | 11722 | 0 | **0.00 %** |
| Conclusion générale | `14_conclusion_generale.md` | 4556 | 4543 | 20 | **0.44 %** |
| Annexe glossaire | `15_annexe_glossaire.md` | 989 | 977 | 0 | **0.00 %** |

## 5. Sources locales qui recoupent le plus le manuscrit

| Rang | Source locale | Type | Segments communs | Part du manuscrit |
|--:|:--|:--|--:|--:|
| 1 | `data_collection/codex_hier_analyse_by_claudecode.txt` | données/protocoles internes | 96 | 0.184 % |
| 2 | `synthese/synthese_complet.md` | synthèses internes | 20 | 0.038 % |
| 3 | `references/new-sources-pdf/analyse-sources.md` | notes/références locales | 4 | 0.008 % |

## 6. Passages de chevauchement local les plus longs

| Rang | Longueur approximative | Source(s) locale(s) | Extrait du manuscrit |
|--:|--:|:--|:--|
| 1 | 108 mots | `data_collection/codex_hier_analyse_by_claudecode.txt` | sa configuration spatiale impose de distinguer deux pôles complémentaires le pôle administratif est localisé à mahajanga be dans le bâtiment kakal où se concentrent les services centraux notamment le rectorat la scolarité centrale la direction tic le sgrh le patrimoine les finances la communication la |
| 2 | 26 mots | `synthese/synthese_complet.md` | en matière de stockage des données et d'intégrité académique et investir dans les compétences nationales qui permettront à terme de produire localement une partie des dispositifs |

## 7. Répétitions internes exactes

Aucun paragraphe long identique répété plusieurs fois.

## 8. Proximités internes fortes

| Rang | Similarité Jaccard | Emplacement 1 | Emplacement 2 | Extrait 1 |
|--:|--:|:--|:--|:--|
| 1 | 0.54 | Partie 4 Discussion p71 | Conclusion générale p19 | La sixième piste, enfin, touche à une dimension absente de notre étude et que nos répondants ont parfois évoquée sans que nous ayons les moyens de la  |

## 9. Paragraphes longs sans citation explicite dans les zones théoriques

| # | Fichier | Bloc | Mots | Début du paragraphe |
|--:|:--|--:|--:|:--|
| 1 | `01_chapitre1_etat_art.md` | 11 | 72 | Le numérique modifie la manière dont les universités organisent l'enseignement, l'évaluation et le suivi des étudiants. Ces transformations ne se limitent pas à la mise en ligne de |
| 2 | `02_chapitre2_concepts_modeles.md` | 2 | 84 | Ce chapitre pose les fondations conceptuelles de la recherche. Avant d'analyser la transformation numérique à l'Université de Mahajanga, il faut s'entendre sur ce que recouvrent le |
| 3 | `02_chapitre2_concepts_modeles.md` | 35 | 119 | Dans cette thèse, nous retenons une définition opérationnelle adaptée au terrain universitaire : relève du Shadow IT toute solution numérique mobilisée pour produire, faire circule |
| 4 | `02_chapitre2_concepts_modeles.md` | 37 | 109 | La troisième forme renvoie aux workarounds , c'est-à-dire aux contournements pragmatiques d'une procédure officielle jugée trop lente, absente, instable ou inadaptée. Un agent peut |
| 5 | `02_chapitre2_concepts_modeles.md` | 38 | 98 | La quatrième forme, plus récente, est le Shadow AI. Elle désigne l'usage professionnel non encadré d'outils d'intelligence artificielle générative, tels que ChatGPT, Gemini, Claude |
| 6 | `02_chapitre2_concepts_modeles.md` | 41 | 109 | Le lien avec le design-reality gap de Heeks est direct. Le design désigne les hypothèses inscrites dans un dispositif officiel : une procédure, un logiciel, un formulaire, un circu |
| 7 | `02_chapitre2_concepts_modeles.md` | 42 | 110 | Cette thèse mobilise donc le Shadow IT comme concept d'articulation entre pratiques pédagogiques et administratives. Côté pédagogique, il permet de qualifier les coordinations numé |
| 8 | `03_chapitre3_cadres_theoriques.md` | 2 | 189 | Les chapitres précédents ont dressé l'état de la littérature et défini les concepts mobilisés. Ce chapitre franchit une étape supplémentaire : il expose les théories qui fondent l' |
| 9 | `03_chapitre3_cadres_theoriques.md` | 3 | 134 | Ces cadres ne jouent pas tous le même rôle dans l'argumentation. Trois registres constituent les pivots analytiques du chapitre : le design-reality gap de Heeks, qui permet de lire |
| 10 | `03_chapitre3_cadres_theoriques.md` | 4 | 81 | Cette hiérarchisation précise aussi la place accordée à l'intelligence artificielle générative. Les outils comme ChatGPT, Gemini, Claude, Copilot ou DeepSeek ne sont pas intégrés a |
| 11 | `03_chapitre3_cadres_theoriques.md` | 17 | 86 | Si la théorie institutionnelle explique le poids des structures et si le design-reality gap éclaire l'écart entre prescriptions et usages, il reste à comprendre pourquoi un acteur  |
| 12 | `03_chapitre3_cadres_theoriques.md` | 24 | 73 | Les ressources numériques dans une université (réseau internet, plateformes partagées, bases de données, équipements informatiques communs) présentent des caractéristiques qui les  |
| 13 | `03_chapitre3_cadres_theoriques.md` | 38 | 74 | Les théories mobilisées convergent vers un modèle qui articule trois niveaux : les facteurs qui influencent l'appropriation du numérique, le processus d'appropriation lui-même, et  |
| 14 | `03_chapitre3_cadres_theoriques.md` | 43 | 102 | Le cadre réglementaire concerne le contexte juridique et normatif qui encadre, ou n'encadre pas encore, l'usage du numérique. Il inclut l'existence de textes sur la dématérialisati |
| 15 | `03_chapitre3_cadres_theoriques.md` | 47 | 108 | L'hypothèse centrale du modèle est que les facteurs organisationnels, humains et matériels n'agissent pas directement sur la transformation des pratiques de gestion. Ils passent pa |
| 16 | `04_chapitre4_hypotheses.md` | 8 | 79 | La troisième question (Q3) est explicative. Elle demande : quels facteurs organisationnels, humains et matériels expliquent les différences de pratiques entre les services et les é |
| 17 | `04_chapitre4_hypotheses.md` | 14 | 98 | Dans cette formulation, la coordination informelle observée relève théoriquement du Shadow IT. Les groupes de discussion, les fichiers partagés, les messageries personnelles et les |
| 18 | `04_chapitre4_hypotheses.md` | 18 | 94 | H2 met donc à l'épreuve l'explication courante qui attribue le retard numérique au seul manque de matériel. Elle ne nie pas l'importance de l'infrastructure, mais elle prédit un ap |
| 19 | `04_chapitre4_hypotheses.md` | 19 | 79 | La dimension réglementaire n'est pas retirée de l'analyse, mais elle ne constitue pas un bloc statistique autonome. Le questionnaire contient un item sur les règles formelles d'usa |
| 20 | `04_chapitre4_hypotheses.md` | 23 | 113 | Sur le plan empirique, cette hypothèse prédit que dans l'analyse de médiation, l'appropriation du numérique (variable médiatrice) sera principalement expliquée par les facteurs org |
| 21 | `04_chapitre4_hypotheses.md` | 27 | 94 | La variable indépendante est le type d'usage numérique, distingué en deux catégories : les usages de coordination (informels, quotidiens) et les usages de gestion formelle (process |
| 22 | `04_chapitre4_hypotheses.md` | 30 | 121 | Les variables indépendantes statistiques sont les trois catégories de facteurs mesurées par des scores composites : facteurs matériels, facteurs humains et facteurs organisationnel |
| 23 | `04_chapitre4_hypotheses.md` | 33 | 139 | La variable indépendante est constituée des facteurs organisationnels et humains (clarté des règles, organisation du travail, accompagnement). La variable médiatrice est l'appropri |
| 24 | `13_partie4_discussion.md` | 2 | 164 | Trois hypothèses ont été formulées au chapitre 4 pour rendre compte de la transformation numérique dans la gestion pédagogique et administrative de l'Université de Mahajanga. La pr |
| 25 | `13_partie4_discussion.md` | 3 | 121 | Les pages qui suivent discutent ces résultats dans l'ordre suivant. Nous revenons sur chacune des trois hypothèses en confrontant les chiffres obtenus à la littérature théorique mo |
| ... | ... | ... | ... | 38 autres paragraphes non affichés |

## 10. Conclusion opérationnelle

- **IA** : score global **1/100**, donc risque très faible selon le détecteur local. Les quelques alertes restantes relèvent de tics de style isolés, pas d’un profil massif de texte généré.
- **Plagiat local** : score indicatif **8/100**. Le manuscrit ne montre pas de chevauchement local massif ; les taux de recoupement sont surtout liés aux matériaux internes du projet.
- **À faire avant dépôt officiel** : passer le DOCX final dans Compilatio, Turnitin ou l’outil demandé par l’école doctorale ; vérifier manuellement les paragraphes longs sans citation ; éviter de soumettre les versions avec placeholders.
