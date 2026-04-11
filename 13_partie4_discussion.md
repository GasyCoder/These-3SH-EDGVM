---
title: "QUATRIÈME PARTIE : DISCUSSION"
---

# QUATRIÈME PARTIE : DISCUSSION

> **NOTE DE TRAVAIL — À SUPPRIMER AVANT COMPILATION FINALE**
>
> Ce fichier fournit la **matière brute** pour rédiger la partie 4 dans le style
> flowing de ricardo.pdf (paragraphes thématiques enchaînés, **sans titres ni
> sous-titres visibles** dans le rendu final). Les repères `BLOC 1`, `BLOC 2`,
> etc. ci-dessous ne sont **que des marqueurs de travail** : vous les supprimez
> au moment de la rédaction finale.
>
> Cible : **15 à 25 pages** (environ 7 500 à 12 500 mots).
>
> Chaque bloc propose :
> - les **idées maîtresses** à développer (arguments, pas de prose)
> - les **références .bib** à citer avec la syntaxe Pandoc `[@cle]`
> - les **données chiffrées** à mobiliser depuis les chapitres 9-12
> - une **phrase de transition** vers le bloc suivant
>
> Style ricardo à imiter : paragraphes longs, pas de puces, pas de tableaux,
> pas de titres numérotés. Un paragraphe ouvre un thème, le développe, le
> confronte à la littérature, puis introduit le suivant.

---

## Architecture d'ensemble de la partie 4 (10 blocs)

| Bloc | Thème | Pages approx. |
|:-:|:--|:-:|
| 1 | Chapeau : ce que la thèse a cherché, ce qu'elle a trouvé | 1-2 |
| 2 | Retour sur H1 : le numérique informel précède le numérique formel | 2-3 |
| 3 | Retour sur H2 : l'organisation pèse plus que l'équipement | 2-3 |
| 4 | Retour sur H3 : l'appropriation comme médiateur | 2 |
| 5 | Convergence quanti/quali : la triangulation | 1-2 |
| 6 | Spécificité malgache et ancrage africain | 2 |
| 7 | Apports théoriques | 1-2 |
| 8 | Apports méthodologiques et pratiques | 1-2 |
| 9 | Limites de l'étude | 1-2 |
| 10 | Ouvertures et questions résiduelles | 1 |

**Total visé** : 15-20 pages. Chaque bloc = 3 à 6 paragraphes denses.

---

## BLOC 1 — Chapeau de la discussion

**Ce que fait ce bloc** : rappeler en un seul mouvement la question de départ,
les hypothèses, les méthodes et les grands résultats, puis annoncer l'ordre
de la discussion. C'est l'équivalent de l'ouverture de ricardo (« Trois
espèces du groupe Baracoffea... La discussion portera sur (i)... (ii)... »).

**Idées maîtresses à développer :**

1. Rappeler l'objet : la transformation numérique dans la gestion
   pédagogique et administrative de l'UMG, étudiée sur un échantillon de
   {{N_UMG}} agents et enseignants de l'UMG et {{N_COMP}} répondants dans
   cinq universités comparatives, soit {{N_VALIDE}} questionnaires exploités.
2. Rappeler le positionnement conceptuel : articulation de quatre cadres
   théoriques (TAM, UTAUT, appropriation d'Orlikowski, gouvernance IT de
   Weill et Ross). C'est cette articulation qui rend la discussion possible
   à la fois sur le plan individuel (acceptation), organisationnel
   (structuration) et institutionnel (gouvernance).
3. Rappeler le dispositif empirique mixte : questionnaire structuré,
   entretiens semi-directifs, observation de terrain. La triangulation des
   trois sources est la condition même de la validité des interprétations
   qui suivent.
4. Annoncer que la discussion porte sur **(i)** le test des trois hypothèses
   et leur confrontation à la littérature, **(ii)** l'articulation entre
   résultats quantitatifs et témoignages qualitatifs, **(iii)** la
   spécificité malgache dans le paysage de la transformation numérique
   universitaire en Afrique, **(iv)** les apports théoriques, méthodologiques
   et pratiques de la thèse, et **(v)** les limites et ouvertures.

**Données chiffrées à mobiliser (depuis results.yaml) :**
- `{{N_TOTAL}}`, `{{N_UMG}}`, `{{N_COMP}}`, `{{N_VALIDE}}`, `{{TAUX_EXPLOIT}}`
- Le verdict global des hypothèses : `{{RES_H1}}`, `{{RES_H2}}`, `{{RES_H3}}`

**Transition vers BLOC 2** : « Nous commençons cette discussion par le retour
sur la première hypothèse, qui portait sur l'antériorité des pratiques
informelles de coordination sur les processus formels de gestion. »

---

## BLOC 2 — Retour sur H1 : le numérique informel précède le numérique formel

**Rappel H1** : « Le numérique transforme d'abord les modes de coordination
et les pratiques de travail quotidiennes, avant de modifier les processus
formels de gestion. »

**Test empirique** : t apparié C_SCORE (pédagogie/coordination) vs D_SCORE
(administration/processus formels).

**Chiffres à rappeler dans la prose :**
- `C_MOY = {{C_MOY}}` contre `D_MOY = {{D_MOY}}`
- Différence : `{{DIFF_H1}}`, test : `{{STAT_H1}}`, p = `{{P_H1}}`
- Taille d'effet de Cohen : `{{D_H1}}`
- Verdict : `{{RES_H1}}`

**Idées maîtresses à développer :**

1. **Constat central.** L'écart entre la coordination et la gestion formelle
   n'est pas anecdotique : il est statistiquement robuste et représente un
   effet de taille moyenne à forte. Autrement dit, les agents de l'UMG ont
   déjà intégré le numérique dans leurs pratiques quotidiennes, alors que
   l'institution n'a pas encore numérisé ses procédures officielles.

2. **Convergence avec Orlikowski [@orlikowski_using_2000].** C'est exactement
   ce que la perspective d'Orlikowski prédit : la technologie ne s'impose pas
   « de haut en bas » par les règlements ; elle est d'abord « enactée » dans
   les pratiques, c'est-à-dire ré-interprétée et ré-outillée par les acteurs
   selon leurs besoins concrets. À l'UMG, cela se traduit par l'usage massif
   de WhatsApp pour la coordination inter-services, des e-mails personnels
   pour transmettre des documents qui devraient circuler par parapheur, et de
   tableurs partagés là où un système d'information intégré n'existe pas.

3. **Convergence avec Ciborra [@ciborra_labyrinths_2002].** Ciborra parle de
   « bricolage » et d'« improvisation » comme modes normaux — et non
   pathologiques — de l'appropriation technologique dans les organisations.
   Nos résultats confirment cette lecture : les pratiques informelles ne sont
   pas des déviations mais bien le terreau sur lequel toute réforme
   institutionnelle devra s'appuyer.

4. **Convergence avec Alter [@alter_innovation_2000].** L'innovation
   ordinaire chez Alter est précisément celle qui précède et parfois
   contourne les dispositifs officiels. L'écart C/D observé à l'UMG est une
   manifestation quasi textuelle de ce que Alter décrit comme « l'innovation
   par les marges », qui finit par forcer l'institution à se reformer.

5. **Convergence avec De Vaujany [@de_vaujany_conception_2005].**
   L'appropriation ne suit jamais le chemin prévu par les concepteurs. Les
   données qualitatives (chapitre 12) montrent que même quand une procédure
   est officiellement numérisée, les acteurs la contournent quand elle ne
   répond pas à leur réalité.

6. **Prolongement avec Denouel [@denouel_question_2023].** Denouel insiste
   sur l'idée qu'appropriation et usage ne sont pas synonymes : on peut
   utiliser un outil sans se l'approprier, et on peut s'approprier un outil
   sans l'utiliser « conformément ». Le score `{{G_USE_SCORE_MOY}}` de
   comportement d'usage (sous-dimension de la section G de notre
   questionnaire) illustre ce hiatus chez nos répondants.

7. **Nuance importante.** Ne pas interpréter ce résultat comme « l'UMG fait
   déjà sa transformation numérique toute seule ». L'écart C/D indique plutôt
   que la transformation est réelle mais incomplète, et surtout qu'elle
   n'est pas capitalisée : les pratiques informelles ne laissent pas de
   traces réutilisables pour l'institution (pas d'archive, pas de
   traçabilité, pas de continuité en cas de départ d'un agent).

**Verbatim à mobiliser** : `{{VERBATIM_1_1}}`, `{{VERBATIM_1_2}}` (extraits
d'entretiens du chapitre 12 qui illustrent l'écart pratique/procédure).

**Transition vers BLOC 3** : « Ce constat soulève immédiatement une question :
si les pratiques informelles existent déjà, pourquoi l'institution ne
parvient-elle pas à les formaliser ? La deuxième hypothèse apporte un
élément de réponse en interrogeant le poids respectif des contraintes
matérielles et organisationnelles. »

---

## BLOC 3 — Retour sur H2 : l'organisation pèse plus que l'équipement

**Rappel H2** : « Les différences de pratiques entre services s'expliquent
davantage par les contraintes organisationnelles et les choix d'adaptation
des acteurs que par les écarts d'équipement technique. »

**Test empirique** : régression hiérarchique à 4 blocs sur C_SCORE puis
D_SCORE.
- Bloc 1 : contrôles sociodémographiques (A1, A2, A5)
- Bloc 2 : infrastructure matérielle (B_SCORE)
- Bloc 3 : compétences humaines (E_SCORE)
- Bloc 4 : facteurs organisationnels (F_SCORE)

**Chiffres à rappeler :**
- R² successifs : `{{R2_1C}}`, `{{R2_2C}}`, `{{R2_3C}}`, `{{R2_4C}}` pour C
- R² successifs : `{{R2_1D}}`, `{{R2_2D}}`, `{{R2_3D}}`, `{{R2_4D}}` pour D
- ΔR² des blocs : `{{DR2_1C}}` à `{{DR2_4C}}` (pour C) et `{{DR2_1D}}` à `{{DR2_4D}}`
- Coefficients standardisés finaux : `{{BETA_B_C}}`, `{{BETA_E_C}}`,
  `{{BETA_F_C}}` (modèle C), `{{BETA_B_D}}`, `{{BETA_E_D}}`, `{{BETA_F_D}}`
  (modèle D)
- Verdict : `{{RES_H2}}`

**Idées maîtresses à développer :**

1. **Lire l'incrément de variance comme une hiérarchie causale.** L'ordre
   d'entrée des blocs dans la régression hiérarchique n'est pas neutre : il
   teste une thèse. Ici, la thèse est que si l'on commence par l'équipement
   matériel (B), il explique une part modeste de la variance ; mais quand
   on ajoute ensuite les compétences humaines (E) et surtout les facteurs
   organisationnels (F), ces derniers captent l'essentiel de la variance
   additionnelle. C'est exactement ce que H2 prédisait.

2. **Convergence avec Heeks [@heeks_information_2002].** Heeks est la
   référence centrale pour ce résultat. Son analyse de l'échec des projets
   TIC dans les pays du Sud montre que l'écart n'est pas technologique mais
   « design-actuality gap » : le décalage entre ce que les systèmes
   supposent et ce que les organisations vivent réellement. Notre régression
   mesure empiriquement ce décalage : l'équipement seul n'explique rien, ce
   sont les conditions organisationnelles qui comptent.

3. **Convergence avec Hanna [@hanna_mastering_2016].** Hanna, dans son
   ouvrage sur la transformation numérique dans les économies en
   développement, insiste sur le fait que la transformation n'est pas un
   achat de matériel mais une refonte organisationnelle. Nos résultats
   illustrent cette thèse dans un contexte universitaire très peu étudié.

4. **Convergence avec Bayaga et du Plessis [@bayaga_ramifications_2024].**
   Leur étude sur les universités sud-africaines montre que les conditions
   facilitatrices organisationnelles (soutien hiérarchique, règles claires,
   coordination) pèsent davantage que les facteurs individuels classiques
   du TAM (utilité perçue, facilité perçue). Nos résultats confirment cette
   lecture dans un contexte malgache où les contraintes matérielles sont
   encore plus dures.

5. **Convergence avec Nfuka et Rusu [@nfuka_critical_2010].** Leur étude
   tanzanienne identifie sept facteurs critiques de succès pour la
   gouvernance IT dans le secteur public africain : l'implication du top
   management, l'alignement stratégique, l'allocation des ressources, la
   clarté des rôles, la gestion de projet, la communication, et la formation.
   Tous ces facteurs sont des variables organisationnelles — aucun n'est un
   facteur matériel. Le résultat est transposable à l'UMG.

6. **Tension avec le discours institutionnel dominant.** Le discours
   politique et administratif à Madagascar présente régulièrement la
   transformation numérique comme un problème d'investissement en
   infrastructure (bande passante, serveurs, postes). Notre résultat
   contredit frontalement ce discours : investir en infrastructure sans
   investir dans l'organisation revient à multiplier des équipements qui
   restent sous-utilisés. Le chapitre 6 (terrain) a documenté plusieurs
   exemples d'équipements livrés mais jamais intégrés aux processus de
   travail.

7. **Limite à reconnaître.** Cela ne veut pas dire que l'infrastructure est
   secondaire dans l'absolu. Dans un contexte où B_SCORE est très bas
   (ce qui est le cas à l'UMG, avec {{B_MOY}}), l'infrastructure reste un
   plancher nécessaire. Le message est : elle est nécessaire mais loin
   d'être suffisante.

**Données complémentaires :**
- Moyenne de B_SCORE : `{{B_MOY}}` (très bas = confirme le plancher bas)
- Moyenne de F_SCORE : `{{F_MOY}}` (organisationnel)
- Comparaison UMG vs COMP : `{{B_UMG}}` vs `{{B_COMP}}`, `{{C_UMG}}` vs `{{C_COMP}}`

**Verbatim à mobiliser** : `{{VERBATIM_2_1}}`, `{{VERBATIM_2_2}}`
(témoignages d'agents décrivant l'écart entre équipement et usage).

**Transition vers BLOC 4** : « Si les facteurs organisationnels dominent, il
reste à comprendre par quel mécanisme ils agissent sur la transformation
des pratiques. La troisième hypothèse avance que l'appropriation numérique
joue le rôle de courroie de transmission. »

---

## BLOC 4 — Retour sur H3 : l'appropriation comme médiateur

**Rappel H3** : « La réussite de la transformation numérique dépend
principalement de la clarté des règles, de l'organisation du travail et de
l'accompagnement humain. »

**Test empirique** : médiation PROCESS modèle 4 (Hayes) avec bootstrap 5000.
- X = F_SCORE (facteurs organisationnels)
- M = G_USE_SCORE (appropriation / comportement d'usage)
- Y = C_SCORE puis D_SCORE
- IC bootstrap sur l'effet indirect a × b

**Chiffres à rappeler :**
- Effet total c : `{{CT_C}}` (C) et `{{CT_D}}` (D)
- Effet direct c' : `{{CP_C}}` (C) et `{{CP_D}}` (D)
- Chemin a (F → G_USE) : `{{A_C}}` et `{{A_D}}`
- Chemin b (G_USE → Y) : `{{B_C}}` et `{{B_D}}`
- Effet indirect a × b : `{{AB_C}}` (C) et `{{AB_D}}` (D)
- IC 95 % bootstrap : `[{{ICAB_LO_C}} ; {{ICAB_HI_C}}]` et `[{{ICAB_LO_D}} ; {{ICAB_HI_D}}]`
- Verdict : `{{RES_H3}}`

**Idées maîtresses à développer :**

1. **Médiation partielle vs totale.** Si l'effet direct c' reste significatif
   après ajout du médiateur, la médiation est partielle : les facteurs
   organisationnels agissent en partie à travers l'appropriation, en partie
   directement. Si c' devient non significatif, la médiation est totale :
   l'appropriation est le seul canal de transmission. À interpréter selon
   `{{PCP_C}}` et `{{PCP_D}}` après analyse réelle.

2. **Convergence avec Weill et Ross [@weill_it_2004].** Leur modèle de
   gouvernance IT repose sur l'idée que la performance ne vient pas des
   technologies mais des droits décisionnels et des mécanismes de
   responsabilisation. Notre chemin a (F → G_USE) mesure exactement la
   capacité d'un environnement organisationnel clair à produire de
   l'appropriation.

3. **Convergence avec De Haes et Van Grembergen
   [@de_haes_exploratory_2009].** Ils montrent que l'appropriation des
   outils numériques suit une logique « top-down + bottom-up » : elle
   nécessite à la fois un cadre institutionnel et des marges
   d'interprétation locales. Notre résultat sur la médiation confirme cette
   dynamique à deux niveaux.

4. **Convergence avec Kotter [@kotter_leading_1996] et Autissier-Moutot
   [@autissier_methode_2016].** La conduite du changement dans leur lecture
   est exactement ce qui fait passer de F à G_USE : vision partagée,
   communication, formation, petites victoires, ancrage dans la culture.
   Leur huit étapes de Kotter sont un programme concret pour renforcer le
   chemin a.

5. **Convergence avec Venkatesh [@venkatesh_user_2003 ;
   @venkatesh_consumer_2012] et Davis [@davis_perceived_1989].** Les
   modèles TAM et UTAUT placent l'intention d'usage et l'usage effectif au
   centre. Notre G_USE_SCORE est l'opérationnalisation la plus proche qu'on
   puisse construire à partir d'un questionnaire de terrain. La médiation
   observée est une extension empirique de UTAUT dans un contexte à
   ressources limitées.

6. **Le rôle spécifique de l'accompagnement.** Décomposer le score F pour
   isoler la sous-dimension « accompagnement formation » et montrer (sur
   les données qualitatives) que c'est cette sous-dimension qui crée le
   mieux l'appropriation. Mobiliser ici `{{VERBATIM_3_1}}`,
   `{{VERBATIM_3_2}}`.

7. **Implication pratique.** Si l'appropriation est bien le médiateur, alors
   une politique de transformation numérique ne doit pas dépenser d'abord
   dans l'équipement ni dans les compétences individuelles isolées, mais
   d'abord dans la production de conditions organisationnelles qui rendent
   l'appropriation possible. Ce point prépare les recommandations de la
   cinquième partie.

**Transition vers BLOC 5** : « Ces trois tests statistiques ne suffisent
cependant pas à eux seuls : leur portée dépend de leur concordance avec les
données qualitatives recueillies auprès des acteurs et par observation
directe. »

---

## BLOC 5 — Convergence quanti/quali et triangulation

**Ce que fait ce bloc** : montrer que les trois sources de données
(questionnaire, entretiens, observations) racontent la même histoire, ce
qui constitue la garantie interne la plus forte du dispositif mixte.

**Idées maîtresses à développer :**

1. **Principe méthodologique.** La triangulation n'est pas une redondance,
   c'est un test mutuel : chaque source a ses biais, et leur convergence
   (ou leur divergence) est informative. Citer Fielding et Fielding
   [@fielding_linking_1986] ou Creswell et Plano Clark
   [@creswell_designing_2017] pour le principe.

2. **Convergence sur H1.** Quantitativement, C_SCORE > D_SCORE de
   `{{DIFF_H1}}`. Qualitativement, les entretiens convergent : les agents
   décrivent des pratiques informelles intenses (WhatsApp, e-mails
   personnels, tableurs partagés) là où les processus officiels sont encore
   manuels. L'observation directe en services confirme : les parapheurs
   circulent encore en papier, mais leur suivi se fait via un groupe
   WhatsApp. Mobiliser `{{QUALI_H1}}` et `{{OBS_1_CONSTAT}}`.

3. **Convergence sur H2.** Quantitativement, le bloc F ajoute un ΔR² plus
   important que le bloc B. Qualitativement, les verbatims insistent très
   peu sur le manque d'ordinateurs et énormément sur « on ne sait pas qui
   décide », « il n'y a pas de règle claire », « personne ne nous a formés ».
   Observation : dans les services bien équipés, l'usage effectif reste
   faible tant qu'il n'y a pas de leadership local. Mobiliser `{{QUALI_H2}}`
   et `{{OBS_2_CONSTAT}}`.

4. **Convergence sur H3.** Quantitativement, l'effet indirect via G_USE est
   significatif. Qualitativement, les trois services où l'appropriation est
   la plus forte sont ceux où un cadre moyen a pris sur lui de formaliser
   des routines numériques. Mobiliser `{{QUALI_H3}}` et `{{OBS_3_CONSTAT}}`.

5. **Divergences utiles.** Relever une ou deux divergences entre quanti et
   quali — par exemple, le questionnaire peut surestimer l'usage déclaré
   alors que l'observation montre un usage plus faible. C'est précisément
   cette divergence qui apporte la nuance et évite la lecture triomphaliste.
   Mobiliser `{{COMMENTAIRE_SYNTHESE}}`.

6. **Robustesse par la triangulation.** La concordance des trois sources
   est la réponse principale aux reproches de subjectivité qu'on pourrait
   faire à une étude de cas unique. Le dispositif mixte est ici une
   ressource épistémique, pas un compromis.

**Transition vers BLOC 6** : « Cette convergence interne étant acquise, il
reste à situer le cas de l'UMG dans le paysage plus large de la
transformation numérique des universités africaines. »

---

## BLOC 6 — Spécificité malgache et ancrage africain

**Ce que fait ce bloc** : comparer les résultats de l'UMG à ce qu'on sait
d'autres universités africaines et francophones. Cette comparaison est le
deuxième pilier de la validité externe.

**Idées maîtresses à développer :**

1. **Ce qui est commun aux universités africaines.** Beaucoup d'études
   récentes (Tahifa pour le Maghreb [@tahifa_transformation_2025], Ajani
   pour le Nigeria [@ajani_exploring_2024], Babalola [@babalola_managing_2024],
   Kayanja pour l'Afrique de l'Est [@kayanja_exploring_2025], Abdellah pour
   un contexte francophone [@abdellah_digitalisation_nodate]) convergent
   sur trois constats : l'écart infrastructure-usage, la faiblesse de la
   gouvernance IT, et le rôle central de la formation continue. L'UMG
   n'est pas une exception mais un cas typique, avec cependant des
   intensités différentes.

2. **Ce qui est spécifiquement malgache.** L'instabilité de l'alimentation
   électrique, la rareté du support technique, le coût d'accès internet par
   rapport au pouvoir d'achat local, la fragmentation institutionnelle
   entre ministère, présidence d'université et facultés. Ces contraintes
   sont documentées dans le chapitre 6 (terrain) et apparaissent dans les
   verbatims. Mobiliser `{{B5_MOY}}` (alimentation électrique),
   `{{B2_MOY}}` (connexion), `{{VERBATIM_2_3}}`.

3. **Comparaison avec l'étude algérienne de Derrar
   [@derrar_appropriation_2020].** Derrar met en évidence un paradoxe
   similaire dans les universités algériennes : les enseignants disposent
   d'outils mais ne se les approprient pas faute d'accompagnement. Le cas
   algérien est un miroir instructif parce que l'infrastructure y est
   meilleure qu'à l'UMG : on y voit que même avec de meilleurs équipements,
   les facteurs organisationnels restent déterminants. Cela renforce H2.

4. **Comparaison avec le cas tanzanien de Nfuka et Rusu
   [@nfuka_critical_2010].** Leur cadre de gouvernance IT est
   particulièrement pertinent parce qu'il a été construit pour des
   administrations publiques à ressources limitées. Les sept facteurs qu'ils
   identifient sont transposables à l'UMG avec quelques adaptations.

5. **Comparaison avec les travaux de Mocquet [@mocquet_gouvernance_2020 ;
   @mocquet_gouvernance_nodate].** Mocquet documente les tentatives de
   structuration de la gouvernance numérique dans les universités
   francophones. Son constat — la nécessité d'une instance de pilotage
   dédiée — est repris dans nos recommandations.

6. **Apport de l'AUF [@auf_gouvernance_2024].** Le rapport récent de l'AUF
   sur la gouvernance numérique dans les universités francophones fournit
   un benchmark utile. L'UMG s'y situe dans la catégorie des universités
   « en phase d'amorçage », ce qui est cohérent avec nos scores B_MOY très
   bas.

7. **Une question sensible : comparaison UMG vs comparatives.** Reprendre
   ici les chiffres `{{B_UMG}}` vs `{{B_COMP}}`, `{{C_UMG}}` vs `{{C_COMP}}`,
   `{{D_UMG}}` vs `{{D_COMP}}`. Si l'écart est significatif, montrer
   pourquoi. S'il ne l'est pas, c'est encore plus intéressant : cela
   signifie que le problème n'est pas propre à l'UMG mais structurel au
   système universitaire malgache.

**Transition vers BLOC 7** : « À partir de cette mise en perspective, il
devient possible d'expliciter ce que la thèse apporte sur le plan
théorique. »

---

## BLOC 7 — Apports théoriques

**Ce que fait ce bloc** : expliciter en quoi la thèse avance — ne serait-ce
qu'à la marge — la compréhension théorique de la transformation numérique
universitaire.

**Idées maîtresses à développer :**

1. **Articulation inédite de quatre cadres.** TAM, UTAUT, appropriation
   (Orlikowski, De Vaujany), gouvernance IT (Weill et Ross, De Haes).
   Chacun pris isolément décrit un niveau (individu, groupe, organisation,
   institution) ; leur articulation dans un modèle à médiation permet de
   tester comment ces niveaux interagissent empiriquement. Peu d'études
   africaines ont tenté cette articulation.

2. **Contribution à la littérature sur l'appropriation au Sud.** La plupart
   des travaux sur l'appropriation numérique portent sur des contextes où
   l'infrastructure est acquise. En déplaçant la question dans un contexte
   où B_MOY est très bas, la thèse montre que l'appropriation n'est pas
   réservée aux environnements riches : elle se joue ailleurs, sur le
   terrain organisationnel.

3. **Reformulation de la question du « retard numérique ».** Le discours
   dominant pose la transformation numérique comme un rattrapage (catching
   up). Nos résultats suggèrent une lecture différente : ce n'est pas un
   rattrapage, c'est une trajectoire alternative qui utilise les ressources
   disponibles (smartphones personnels, WhatsApp, tableurs) pour construire
   des pratiques qui n'existent dans aucun manuel de gestion.

4. **Apport à la théorie de l'innovation ordinaire
   [@alter_innovation_2000].** Nos résultats fournissent un cas empirique
   précis pour le concept d'innovation ordinaire : ici, l'innovation n'est
   pas portée par un entrepreneur schumpéterien mais par des agents
   ordinaires qui bricolent au quotidien. Cela invite à reconsidérer la
   figure de l'innovateur dans les études universitaires.

5. **Apport au débat sur le rôle de la gouvernance IT en contexte
   post-colonial.** Nfuka et Rusu ont ouvert ce débat pour la Tanzanie ;
   Tahifa pour le Maghreb ; notre thèse l'étend à Madagascar et confirme
   que les facteurs critiques sont moins technologiques qu'organisationnels.

6. **Nuancer TAM/UTAUT dans un contexte de rareté.** Venkatesh et ses
   collaborateurs ont bâti UTAUT dans des contextes d'entreprise américains
   avec infrastructure acquise. Notre application montre que l'utilité
   perçue et la facilité perçue restent des variables discriminantes, mais
   que leur poids relatif est dépassé par les « conditions facilitatrices »
   quand l'environnement est contraint. Cela rejoint les critiques de
   Bagozzi [@bagozzi_legacy_2007] sur la portée culturelle du modèle.

**Transition vers BLOC 8** : « Ces apports théoriques s'accompagnent
d'apports sur le plan méthodologique et sur le plan pratique. »

---

## BLOC 8 — Apports méthodologiques et pratiques

**Idées maîtresses à développer :**

1. **Apport méthodologique : triangulation systématique quanti/quali en
   contexte universitaire malgache.** La plupart des études locales sont
   soit purement qualitatives (récits d'expérience) soit purement
   descriptives (taux d'équipement). Notre dispositif articule les deux,
   avec un cadre statistique inférentiel (régression hiérarchique,
   médiation) adapté aux tailles d'échantillon modérées. La méthodologie
   elle-même est un produit réutilisable pour d'autres chercheurs malgaches.

2. **Apport méthodologique : un questionnaire testé.** Les alphas de
   Cronbach `{{ALPHA_B}}` à `{{ALPHA_I}}` documentent la fiabilité des
   échelles utilisées. Elles sont reproductibles dans d'autres universités
   malgaches et publiables en annexe.

3. **Apport pratique : une cartographie des besoins prioritaires.** Les
   rangs H1-H6 classent les besoins selon la perception des acteurs
   eux-mêmes : `{{H_R1}}` en tête, puis `{{H_R2}}`, `{{H_R3}}`. Cette
   cartographie est directement exploitable par la direction de l'UMG et
   par le ministère pour hiérarchiser les investissements.

4. **Apport pratique : une lecture organisationnelle de la fracture
   numérique.** Contre le discours qui réduit la fracture numérique à un
   manque d'équipement, nous proposons une lecture organisationnelle. Cette
   reformulation est directement utilisable dans les projets AUF, Banque
   Mondiale, Union européenne qui financent actuellement la transformation
   numérique des universités malgaches.

5. **Apport pratique : un diagnostic réutilisable.** Le questionnaire, la
   grille d'entretien, la grille d'observation et le protocole d'analyse
   constituent un kit de diagnostic que d'autres universités (Antananarivo,
   Toamasina, Fianarantsoa, Toliara, Antsiranana) peuvent appliquer pour
   construire leur propre cartographie.

**Transition vers BLOC 9** : « Ces apports doivent cependant être replacés
dans les limites du dispositif de recherche. »

---

## BLOC 9 — Limites de l'étude

**Ce que fait ce bloc** : lister honnêtement les limites. La crédibilité
d'une discussion se joue souvent ici : un chercheur qui liste ses limites
sincèrement gagne la confiance du lecteur. C'est exactement ce que fait
ricardo dans sa discussion.

**Idées maîtresses à développer :**

1. **Limite d'échantillonnage.** N = {{N_VALIDE}} questionnaires valides.
   Si le taux d'exploitation reste acceptable (`{{TAUX_EXPLOIT}} %`), la
   représentativité par catégorie reste inégale : certains services sont
   sur-représentés, d'autres sous-représentés. À discuter les implications
   sur la généralisation.

2. **Limite de périmètre.** Étude centrée sur l'UMG, avec seulement cinq
   universités comparatives. Le résultat vaut pour une université
   régionale malgache post-LMD à effectif moyen. Il ne vaut pas
   mécaniquement pour Antananarivo (beaucoup plus grande) ni pour les
   universités très rurales.

3. **Limite de design transversal.** Nous mesurons à un instant T ; nous
   ne suivons pas l'évolution des pratiques. Une étude longitudinale (par
   exemple sur deux ou trois années académiques) révélerait la dynamique
   d'appropriation, que notre design ne peut que suggérer.

4. **Limite sur la variable dépendante.** Les scores C et D reposent sur
   des déclarations. L'observation directe corrige partiellement ce biais,
   mais pas sur toute la population. Une mesure objective (logs
   informatiques, traces de connexion) serait complémentaire ; elle n'est
   pas faisable actuellement à l'UMG faute d'outils techniques.

5. **Limite sur les échelles Likert.** Les items sont perçus différemment
   selon le niveau de langue française et selon la familiarité avec le
   registre académique. Un biais de désirabilité sociale est possible.

6. **Limite sur la médiation.** La médiation est testée sur une seule
   variable médiatrice (G_USE). Une médiation multiple avec plusieurs
   médiateurs parallèles (compétences, culture de service, leadership
   local) affinerait l'analyse.

7. **Limite sur l'ancrage politique.** L'étude ne prend pas position sur
   les choix d'équipement du MESupReS, ni sur les programmes de
   coopération en cours. Cette retenue est volontaire mais elle limite la
   portée politique du propos.

8. **Limite du chercheur-acteur.** L'auteur est chef de service TIC à
   l'UMG. Cela donne un accès privilégié au terrain mais introduit un
   biais d'immersion. Ce biais a été contrôlé par la validation croisée
   avec deux collègues extérieurs (cf. chapitre 8).

**Transition vers BLOC 10** : « Loin de disqualifier les résultats, ces
limites ouvrent un agenda de recherche que les prochaines pages tentent de
tracer. »

---

## BLOC 10 — Ouvertures et questions résiduelles

**Idées maîtresses à développer :**

1. **Une étude longitudinale sur trois ans à l'UMG.** Suivre une cohorte de
   100 agents et mesurer l'évolution de l'appropriation avant et après la
   mise en place d'une instance de gouvernance IT (si elle a lieu). Cela
   répondrait à la limite 3 et testerait directement la causalité
   supposée par H3.

2. **Une extension à d'autres universités malgaches.** Appliquer le même
   questionnaire à Antananarivo, Fianarantsoa, Toamasina, Toliara et
   Antsiranana pour construire une cartographie nationale. Un financement
   AUF ou Banque Mondiale serait pertinent.

3. **Une comparaison systématique Madagascar / Comores / Maurice /
   Réunion.** Ces quatre contextes insulaires partagent des contraintes
   similaires mais ont des trajectoires politiques différentes. La
   comparaison éclairerait le poids respectif des facteurs nationaux et
   des facteurs locaux.

4. **Un prolongement sur l'intelligence artificielle.** La question n'a
   pas été traitée dans la thèse parce qu'à l'UMG l'IA n'est encore qu'un
   horizon. Mais dans les cinq prochaines années, elle va redéfinir les
   compétences numériques attendues. Une nouvelle vague d'enquêtes
   devrait intégrer cette dimension.

5. **Une question résiduelle : la soutenabilité.** Nous avons montré
   comment l'appropriation se construit. Nous n'avons pas montré comment
   elle se maintient dans le temps face aux départs de personnel et au
   vieillissement du matériel. La soutenabilité est l'angle mort du
   travail.

6. **Une question résiduelle : les effets sur les étudiants.** L'étude
   porte sur les agents et enseignants. Elle ne mesure pas l'effet des
   pratiques numériques sur l'apprentissage des étudiants. C'est une
   dimension qui manque et qu'une thèse ultérieure pourrait prendre en
   charge.

7. **Fermeture de la discussion.** Revenir à la question initiale (la
   transformation numérique de l'UMG comme défi de gestion) et dire, en
   une ou deux phrases, ce que la thèse permet désormais d'affirmer avec
   confiance : que la réussite de cette transformation dépend moins de ce
   qu'on achète que de comment on organise, accompagne et responsabilise
   les acteurs. C'est la transition directe vers la cinquième partie
   (recommandations).

---

## Liste complète des références à citer dans la partie 4

Toutes ces clés existent dans `references.bib`. Vous pouvez les citer
directement avec la syntaxe `[@cle]` ou `[-@cle]` selon le cas.

**Cadres théoriques centraux :**
- `@orlikowski_using_2000` — appropriation/enactment
- `@orlikowski_sociomaterial_2007` — matérialité et pratique
- `@ciborra_labyrinths_2002` — bricolage, improvisation
- `@alter_innovation_2000` — innovation ordinaire
- `@de_vaujany_conception_2005` — appropriation dans les organisations
- `@denouel_question_2023` — appropriation/usage, distinction
- `@davis_perceived_1989` — TAM originel
- `@venkatesh_user_2003` — UTAUT
- `@venkatesh_consumer_2012` — UTAUT2
- `@bagozzi_legacy_2007` — critique du TAM
- `@weill_it_2004` — gouvernance IT, décideurs et mécanismes
- `@de_haes_exploratory_2009` — gouvernance IT appliquée
- `@rogers_diffusion_1995` — diffusion des innovations
- `@kotter_leading_1996` — conduite du changement
- `@autissier_methode_2016` — méthode de conduite du changement

**Contexte africain et Sud :**
- `@heeks_information_2002` — design-actuality gap
- `@hanna_mastering_2016` — transformation numérique dans les économies en développement
- `@bayaga_ramifications_2024` — universités sud-africaines
- `@nfuka_critical_2010` — facteurs critiques gouvernance IT Tanzanie
- `@mwangi_systematic_2024` — revue systématique Afrique de l'Est
- `@ajani_exploring_2024` — Nigeria
- `@babalola_managing_2024` — management numérique
- `@kayanja_exploring_2025` — Afrique de l'Est
- `@tahifa_transformation_2025` — Maghreb
- `@abdellah_digitalisation_nodate` — digitalisation francophone
- `@derrar_appropriation_2020` — Algérie

**Francophone et gouvernance universitaire :**
- `@auf_gouvernance_2024` — rapport AUF
- `@mocquet_gouvernance_2020` — gouvernance numérique universitaire francophone
- `@mocquet_gouvernance_nodate`
- `@musselin_universites_2006` — universités françaises
- `@bouchet_luniversite_2016` — université et numérique

**Madagascar et contexte local :**
- `@rakotobe_madagascar_2023`
- `@atangana_madagascar_nodate`
- `@rakotomalala_article_nodate`
- `@rafanomezantsoa_article_nodate`
- `@bezara_transformation_nodate` (si auto-citation possible)

**Méthodologie mixte :**
- `@fielding_linking_1986` — triangulation
- `@creswell_designing_2017` — recherche mixte (à vérifier dans references.bib)

**Pédagogie et appropriation :**
- `@knauf_accompagnement_nodate`
- `@barbot_tic_2011`
- `@albero_petite_2009`

---

## Recommandations de style (à garder à l'esprit pendant la rédaction)

1. **Pas de titres numérotés dans le texte final.** Les 10 blocs ci-dessus
   servent uniquement à organiser votre rédaction. Une fois rédigés, ils
   s'enchaînent en prose continue, séparés au plus par une ligne blanche
   (comme dans ricardo.pdf p. 133 à 141).

2. **Paragraphes longs mais aérés.** Viser 5 à 10 lignes par paragraphe,
   parfois davantage pour les démonstrations denses. Éviter les
   micro-paragraphes d'une seule phrase.

3. **Aucune liste à puces.** Les idées se déroulent en prose. Les listes
   sont réservées aux chapitres de résultats.

4. **Citations en fil du texte.** Préférer « comme le montre Orlikowski
   [-@orlikowski_using_2000], la technologie est enactée... » plutôt que
   « selon plusieurs auteurs [@x ; @y ; @z]... ». Le fil d'auteurs rend
   la prose plus vivante.

5. **Transitions explicites entre blocs.** Chaque bloc se termine par une
   phrase qui annonce le suivant. C'est ce que fait ricardo systématiquement.

6. **Rappel des chiffres dans la prose.** Ne pas se contenter d'un
   tableau ; intégrer les valeurs clés dans le fil de la phrase :
   « l'écart observé, de {{DIFF_H1}} point sur l'échelle de Likert, est
   statistiquement significatif ({{STAT_H1}}, p {{P_H1}}) et représente
   une taille d'effet de {{D_H1}}, ce qui correspond à un effet de
   magnitude moyenne ».

7. **Ton sobre, direct, sans fioritures.** Pas de « il convient de
   souligner », pas de « crucial », pas de « au cœur de ». Style académique
   français classique, comme ricardo. Si une formulation sent l'IA, la
   réécrire.

8. **Première personne du pluriel.** « Nous avons montré », « nos
   résultats », comme dans ricardo. Évite à la fois le « je » trop
   personnel et le « on » impersonnel.

9. **Honnêteté sur les limites.** Le bloc 9 n'est pas une formalité : plus
   il est lucide, plus la discussion gagne en autorité. Ne pas
   hésiter à écrire « ce résultat ne vaut que sous les conditions
   suivantes... ».

10. **Ancrage à la thèse de ricardo.** Au moment de la rédaction, ouvrir
    `data_private/pdfs/ricardo.pdf` pages 133 à 141 et prendre la cadence
    de ses phrases. Pas pour copier, pour caler le rythme.

---

## Cible de volume par bloc (pour 20 pages)

| Bloc | Mots cibles | Paragraphes |
|:-:|:-:|:-:|
| 1 | 500-700 | 2-3 |
| 2 | 900-1 200 | 4-5 |
| 3 | 900-1 200 | 4-5 |
| 4 | 700-900 | 3-4 |
| 5 | 600-800 | 3-4 |
| 6 | 800-1 000 | 4 |
| 7 | 700-900 | 4 |
| 8 | 600-800 | 3-4 |
| 9 | 700-900 | 4-5 |
| 10 | 500-700 | 3 |
| **Total** | **6 900 - 9 100 mots** | **34 - 41 paragraphes** |

À 400-500 mots par page A4 (Times New Roman 12, justifié, interligne 1,15),
cela donne **15 à 22 pages**, ce qui correspond exactement à la cible
demandée (15-25 pages).
