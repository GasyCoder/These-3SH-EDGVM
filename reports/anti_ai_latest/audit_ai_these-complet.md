# Audit anti-IA : filled_provisoire/these-complet.md
**Mode** : detect

**Score IA** : 2/100 
(Faible risque de détection IA)

**Mots analysés** : 43732
**Problèmes détectés** : 32

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| connecteurs | 15 |
| adverbes | 6 |
| verbes | 4 |
| conclusions | 3 |
| metaphores | 2 |
| structure_stat | 1 |
| structure | 1 |

## Résumé par sévérité

- **high** !!! : 1
- **medium** !! : 16
- **low** ! : 15

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 118-122: longueurs [11, 14, 14, 11, 11]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [MED] C01_par_ailleurs
- **Ligne** : 68
- **Match** : `par ailleurs`
- **Contexte** : ...uent pas, résistances culturelles) sont par ailleurs documentés, avec un point important, ce...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 3. [MED] C01_par_ailleurs
- **Ligne** : 74
- **Match** : `par ailleurs`
- **Contexte** : ...*Digital Readiness Assessment* confirme par ailleurs que le pays n'est pas encore prêt pour ...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 4. [MED] C01_par_ailleurs
- **Ligne** : 78
- **Match** : `par ailleurs`
- **Contexte** : ...titutionnelles contradictoires viennent par ailleurs compliquer toute réforme [@rakoto_harim...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 5. [MED] C01_par_ailleurs
- **Ligne** : 86
- **Match** : `par ailleurs`
- **Contexte** : ..._information_2002]. L'appropriation est par ailleurs un processus long, incertain, qu'on ne ...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 6. [LOW] C04_dune_part_dautre_part
- **Ligne** : 143
- **Match** : `d'une part, et les systèmes d'évaluation et de suivi des parcours, d'autre part`
- **Contexte** : ... d'enseignement à distance et hybrides, d'une part, et les systèmes d'évaluation et de suivi des parcours, d'autre part.  ### 1.2.1 Enseignement à distance et ...
- **Suggestion** : Acceptable si naturel. Vérifier que ce n'est pas systématique

### 7. [MED] C01_par_ailleurs
- **Ligne** : 149
- **Match** : `par ailleurs`
- **Contexte** : ...tte en contexte universitaire se heurte par ailleurs à des résistances tenaces, nourries par...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 8. [MED] C01_par_ailleurs
- **Ligne** : 153
- **Match** : `par ailleurs`
- **Contexte** : ... pèsent sur la formation à distance ont par ailleurs été documentées dès la pandémie de 2020...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 9. [MED] C05_ecosystem
- **Ligne** : 153
- **Match** : `écosystème numérique`
- **Contexte** : ...anitra_michaella_enseignement_2024]. Un écosystème numérique adaptatif est proposé pour la DFOAD mal...
- **Suggestion** : Buzzword IA. Préférer 'environnement', 'infrastructure', 'dispositif'

### 10. [MED] C01_par_ailleurs
- **Ligne** : 155
- **Match** : `par ailleurs`
- **Contexte** : ...puyée sur des stratégies numériques est par ailleurs présentée comme une voie crédible pour ...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 11. [MED] C01_par_ailleurs
- **Ligne** : 157
- **Match** : `par ailleurs`
- **Contexte** : ... notion d'innovation pédagogique invite par ailleurs à distinguer les pratiques qui transfor...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 12. [LOW] C07_souligner
- **Ligne** : 175
- **Match** : `soulignent que`
- **Contexte** : ...apier" dans l'enseignement supérieur et soulignent que la transition est autant organisationne...
- **Suggestion** : Surutilisé par les IA. Varier avec 'insiste sur', 'fait valoir', 'note'

### 13. [MED] C05_levier
- **Ligne** : 189
- **Match** : `levier de`
- **Contexte** : ... intégrant la dimension numérique comme levier de transparence. La question qui se pose e...
- **Suggestion** : Métaphore IA fréquente. Dire 'moyen', 'outil', 'facteur'

### 14. [LOW] C03_particulierement
- **Ligne** : 219
- **Match** : `particulièrement`
- **Contexte** : ...derson_strategic_1993] offre une grille particulièrement utile pour lire les décalages entre str...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 15. [LOW] C03_particulierement
- **Ligne** : 236
- **Match** : `particulièrement`
- **Contexte** : ... Cette distinction en trois niveaux est particulièrement éclairante pour les universités malgach...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 16. [LOW] C07_souligner
- **Ligne** : 240
- **Match** : `soulignent que`
- **Contexte** : ...ld et al. [-@fitzgerald_embracing_2014] soulignent que la transformation numérique est devenue...
- **Suggestion** : Surutilisé par les IA. Varier avec 'insiste sur', 'fait valoir', 'note'

### 17. [LOW] C07_souligner
- **Ligne** : 256
- **Match** : `souligne l'importance`
- **Contexte** : ... sous l'angle économique et managérial, souligne l'importance des instruments de pilotage partagés en...
- **Suggestion** : Surutilisé par les IA. Varier avec 'insiste sur', 'fait valoir', 'note'

### 18. [MED] C01_par_ailleurs
- **Ligne** : 282
- **Match** : `par ailleurs`
- **Contexte** : ...es représentations du numérique varient par ailleurs selon les positions occupées dans l'ins...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 19. [LOW] C03_particulierement
- **Ligne** : 286
- **Match** : `particulièrement`
- **Contexte** : ... organisationnels. Trois approches sont particulièrement pertinentes pour cette recherche : le T...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 20. [MED] C01_en_outre
- **Ligne** : 302
- **Match** : `en outre`
- **Contexte** : ...'El Jamyly, Jamoud et Amsidder montrent en outre que les déterminants UTAUT restent pert...
- **Suggestion** : Varier : 'De plus', 'Ajoutons que', ou supprimer si le lien est évident

### 21. [LOW] C03_particulierement
- **Ligne** : 341
- **Match** : `particulièrement`
- **Contexte** : ...tructure rend le pilotage du changement particulièrement délicat : on ne peut pas imposer le num...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 22. [MED] C01_par_ailleurs
- **Ligne** : 385
- **Match** : `par ailleurs`
- **Contexte** : ...ques dans l'enseignement supérieur sont par ailleurs documentées de manière récente, un méti...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 23. [LOW] C03_significativement
- **Ligne** : 450
- **Match** : `significativement`
- **Contexte** : ...tage de fichiers, planification) seront significativement plus élevés que les scores d'usage pour...
- **Suggestion** : En statistiques OK. Sinon, tic IA. Préciser le degré

### 24. [LOW] C06_chapitre_suivant
- **Ligne** : 578
- **Match** : `Le chapitre suivant décrit`
- **Contexte** : ...revient en détail sur ces précautions.  Le chapitre suivant décrit le terrain, la population et les instru...
- **Suggestion** : Transition mécanique. Acceptable en thèse mais vérifier la formulation

### 25. [HIGH] C01_il_convient
- **Ligne** : 585
- **Match** : `il convient de`
- **Contexte** : ...es matériels et les méthodes mobilisés, il convient de présenter le terrain sur lequel la rech...
- **Suggestion** : Tic IA typique. Reformuler en phrase active directe

### 26. [LOW] C06_chapitre_suivant
- **Ligne** : 682
- **Match** : `Le chapitre suivant présente`
- **Contexte** : ...nnées si les conditions le permettent.  Le chapitre suivant présente les matériels mobilisés pour la collect...
- **Suggestion** : Transition mécanique. Acceptable en thèse mais vérifier la formulation

### 27. [LOW] C07_souligner
- **Ligne** : 782
- **Match** : `soulignent l'importance`
- **Contexte** : ...rait voir changer. @paille_analyse_2016 soulignent l'importance de cette posture d'écoute dans l'entret...
- **Suggestion** : Surutilisé par les IA. Varier avec 'insiste sur', 'fait valoir', 'note'

### 28. [LOW] C06_chapitre_suivant
- **Ligne** : 825
- **Match** : `Le chapitre suivant décrit`
- **Contexte** : ...et ce que les acteurs font réellement.  Le chapitre suivant décrit les méthodes de collecte et d'analyse d...
- **Suggestion** : Transition mécanique. Acceptable en thèse mais vérifier la formulation

### 29. [MED] C01_par_ailleurs
- **Ligne** : 1772
- **Match** : `par ailleurs`
- **Contexte** : ...ans la littérature managériale rappelle par ailleurs que 85 % des emplois de 2030 n'existent...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 30. [LOW] C03_particulierement
- **Ligne** : 1830
- **Match** : `particulièrement`
- **Contexte** : ...rapidité des évolutions technologiques, particulièrement depuis l'arrivée de l'IA générative. Un...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 31. [LOW] C01_en_effet
- **Ligne** : 1908
- **Match** : `en effet`
- **Contexte** : ...ndépendante sur une variable dépendante en effet direct et effet indirect, ce dernier tr...
- **Suggestion** : Acceptable ponctuellement mais surutilisé par les IA. Vérifier la fréquence

### 32. [MED] C01_par_ailleurs
- **Ligne** : 1920
- **Match** : `par ailleurs`
- **Contexte** : ...nkatesh_user_2003]. Le modèle distingue par ailleurs quatre variables modératrices (genre, â...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer
