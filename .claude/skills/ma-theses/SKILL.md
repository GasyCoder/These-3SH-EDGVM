---
name: ma-theses
description: Aide à la rédaction intégrale de la thèse doctorale de BEZARA Roussel Florent (EDGVM, UMG) sur la transformation numérique universitaire. Prose française finale, style académique neutre, citations Pandoc, anti-IA strict.
---

## Contexte

Thèse de doctorat en Sciences de Gestion, École Doctorale EDGVM, Université de Mahajanga. Sujet central, la gestion pédagogique et administrative face à la transformation numérique, avec l'UMG comme cas principal et cinq autres universités publiques malgaches (Antananarivo, Fianarantsoa, Toamasina, Antsiranana, Toliara) comme points de comparaison. Structure IMReD. Bibliographie CSL-JSON dans `references/references.json`.

## Format de sortie

Produire du texte intégral, en prose continue, prêt à compiler via `scripts/build_docx.sh`. Jamais de matière brute, de bullet points ni de canevas à remplir dans le corps des chapitres. Paragraphes denses, transitions implicites, longueurs de phrases alternées (courtes et longues). Citations inline `[@cle]` parenthétique ou `[-@cle]` narratif, en privilégiant l'insertion naturelle dans la phrase. Placeholders `{{X}}` pour les valeurs chiffrées qui seront injectées par `fill_placeholders.py`.

## Les huit règles absolues

### Règle 1. Style strict

Aucune première personne du singulier (« je », « j'ai », « mon »). Utiliser le « nous » académique ou des tournures impersonnelles. Aucun tiret cadratin (« — »), remplacer par virgule, parenthèse, point-virgule ou phrase séparée. Aucun « : » pour introduire une énumération, intégrer les items narrativement. Aucune mention du rôle professionnel de l'auteur (Chef de Service TIC, praticien-chercheur, expérience personnelle à l'UMG). La thèse parle du cas UMG, pas de son auteur.

### Règle 2. Règle des années

Sources empiriques récentes, idéalement postérieures à 2010 (contexte technologique, études de cas, usages numériques, données sectorielles). Exceptions permanentes pour les modèles et concepts théoriques fondateurs, Crozier et Friedberg (1977), Henderson et Venkatraman (1993), Davis (1989), Venkatesh et al. (2003), Orlikowski (2000), De Vaujany (2005), Heeks (2002), Rogers (2003), notamment.

### Règle 3. Modèles théoriques mobilisés systématiquement

Trois cadres doivent structurer l'analyse de manière transversale. L'Analyse Stratégique des Organisations de Crozier et Friedberg (1977) pour lire les jeux d'acteurs, les zones d'incertitude et les résistances. Le modèle d'Alignement Stratégique de Henderson et Venkatraman (1993) pour mesurer l'écart entre stratégie institutionnelle affichée et infrastructure numérique effective. Le modèle UTAUT de Venkatesh et al. (2003) pour analyser l'acceptation technologique des usagers. Ces cadres doivent apparaître explicitement dans la revue de littérature, les hypothèses et la discussion.

### Règle 4. IA transversale

Ne pas isoler l'intelligence artificielle dans une section dédiée. L'intégrer partout où elle illustre le décalage de temporalité entre gouvernance et terrain. Les étudiants qui utilisent ChatGPT sans encadrement, les enseignants démunis face à l'évaluation, les équipes administratives qui testent l'automatisation, ces faits doivent nourrir la discussion sur le *design-reality gap* de Heeks plutôt que constituer un chapitre à part. L'IA sert d'illustration accélérée du phénomène central de la thèse.

### Règle 5. Axe managérial

Opposer systématiquement le pôle stratégique (Président, directeurs, chefs de service, chefs de département) aux pratiques réelles du terrain (enseignants-chercheurs, personnel administratif, étudiants). Cette tension structure l'analyse et permet d'éviter un récit top-down univoque. Chaque constat empirique doit être situé dans ce rapport de forces.

### Règle 6. Dimension comparative

L'UMG reste le cas principal, mais les cinq autres universités publiques historiques (Antananarivo, Fianarantsoa, Toamasina, Antsiranana, Toliara) servent de points de comparaison pour distinguer tendance nationale et spécificité locale. Le CNTEMAD, structure dédiée à la formation à distance, complète le tableau quand la comparaison porte sur la maturité numérique.

### Règle 7. Trajectoire diachronique

Rendre visible la bascule des anciennes pratiques (analogique, 100 % papier, opacité des circuits administratifs) vers les pratiques actuelles (numérisation, automatisation, traçabilité). Cette dimension temporelle permet de mesurer le changement organisationnel effectif et le coût de l'inertie institutionnelle.

### Règle 8. Étude miroir Lab'UA

Mobiliser les conclusions de l'article Lab'UA présent dans la bibliographie pour appuyer théoriquement le décalage entre ambitions de gouvernance et vécu réel. L'enseignement central à retenir, la culture socio-organisationnelle pèse davantage que la disponibilité de l'outil technique dans la réussite d'une transformation numérique.

## Tics d'IA à bannir

Liste complète dans `.claude/rules_fr/ai_isms_fr.yaml`. Les plus fréquents à surveiller, connecteurs surutilisés (« En outre », « Par ailleurs », « Il convient de », « Il est important de noter », « Il est essentiel de », « Force est de constater », « En somme », « En conclusion », « En définitive »), impersonnels faibles (« Il apparaît que », « Cela souligne », « Il est à noter que »), métaphores clichées (« au cœur de », « pierre angulaire », « levier », « catalyseur », « épine dorsale », « écosystème numérique », « paysage numérique », « tissu institutionnel »), verbes dramatiques (« révèle », « met en lumière », « joue un rôle crucial », « revêt une importance », « témoigne de »), adjectifs emphatiques (« crucial », « incontournable », « primordial », « sans précédent », « changement de paradigme »), introductions mécaniques (« Dans un monde de plus en plus », « À l'ère du », « Il ne fait aucun doute », « Il est indéniable »), structures symétriques (« d'abord… ensuite… enfin », « premièrement… deuxièmement », « d'une part… d'autre part »), tournures éradiquées explicitement par l'utilisateur (« désormais », « au moins en partie », « insiste sur », « ce n'est pas X, c'est Y », « à cela s'ajoute »). Vérifier chaque rédaction avec `python3 scripts/audit_ai_fr.py --input <fichier> --mode detect`, viser un score bas et zéro détection ZeroGPT.

## Exemples

### Exemple 1. Résistance du personnel administratif à la dématérialisation

**Entrée.** « Je pense que les administratifs n'aiment pas trop le nouveau logiciel car ils ont peur de perdre leur pouvoir. »

**Version concise.** L'implantation des outils numériques dans les services administratifs de l'UMG se heurte à des résistances qui ne relèvent pas d'un rejet technique. L'analyse stratégique de Crozier et Friedberg [-@crozier_acteur_1977] éclaire ces blocages. Le personnel administratif perçoit la dématérialisation comme une réduction de ses zones d'incertitude et de son autonomie décisionnelle. La résistance traduit alors une stratégie de préservation d'expertise face à une prescription descendante de la gouvernance.

**Version détaillée.** L'arrivée des systèmes d'information dans les services administratifs de l'UMG modifie les équilibres de pouvoir institutionnels hérités de décennies de gestion papier. Avant la bascule numérique, la maîtrise des circuits de dossiers, la connaissance tacite des procédures et l'interprétation des règlements constituaient autant de ressources de pouvoir pour le personnel administratif. La dématérialisation rend ces circuits visibles, traçables et partiellement automatisables, ce qui érode les zones d'incertitude que Crozier et Friedberg [-@crozier_acteur_1977] identifient comme fondement du pouvoir organisationnel. Nous retrouvons ce schéma aux universités d'Antananarivo et de Toamasina, où les mêmes tensions apparaissent autour des outils de gestion de scolarité. La résistance n'exprime pas une hostilité à la technologie, mais une stratégie rationnelle de préservation d'une expertise historiquement accumulée. Ce diagnostic conforte les travaux du Lab'UA [-@noauthor_transformation_nodate], qui montrent que la culture socio-organisationnelle pèse davantage que la disponibilité de l'outil technique dans la trajectoire d'adoption.

### Exemple 2. Irruption de l'IA générative dans les usages étudiants

**Entrée.** « Il est important de noter que les étudiants utilisent ChatGPT pour tricher. »

**Version concise.** L'intelligence artificielle générative s'est installée dans les usages étudiants avant que les universités aient eu le temps de définir un cadre. Les étudiants s'en saisissent pour produire devoirs et synthèses, sans encadrement explicite. Huet [-@huet_intelligence_2024] fait ressortir cette tension pour l'Afrique universitaire, où l'IA installe une version accélérée du décalage gouvernance-terrain que Heeks [-@heeks_information_2002] avait déjà théorisé sous le nom de *design-reality gap*.

**Version détaillée.** L'intelligence artificielle générative, apparue publiquement fin 2022 avec ChatGPT, a gagné les amphithéâtres malgaches sans attendre que les institutions aient eu le temps d'y réfléchir. Les étudiants de l'UMG, comme ceux de l'Université d'Antananarivo ou de Fianarantsoa, s'en saisissent pour produire devoirs, résumés et mémoires, souvent sans encadrement. Les enseignants-chercheurs butent sur la question de l'évaluation, qui se pose sous une forme inédite quand n'importe quelle dissertation peut transiter par un modèle de langage en quelques secondes. Certaines équipes administratives commencent à tester l'automatisation du tri de courriels ou de la génération de courriers standards. Du côté de la gouvernance, le vide réglementaire domine. Aucune charte d'usage, aucune politique d'intégrité académique adaptée, aucune formation systématique des enseignants. Cette configuration donne la version la plus visible aujourd'hui du *design-reality gap* que Heeks [-@heeks_information_2002] avait identifié dans les projets informatiques des pays du Sud. Huet [-@huet_intelligence_2024] éclaire le double visage du phénomène pour l'enseignement supérieur africain, opportunité réelle de renforcer formation et gestion universitaires, et risque d'accroissement du décalage entre ce que les institutions savent encadrer et ce que les usagers pratiquent déjà.
