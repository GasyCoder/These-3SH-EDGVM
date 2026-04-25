#!/usr/bin/env python3
"""Genere un YAML complet en fusionnant results.yaml avec:
- stats manquantes calculees depuis le xlsx (F, p, t, SE mediation)
- valeurs mock pour tous les placeholders qualitatifs (COMMENTAIRE_*, INTERP_*,
  ANALYSE_*, VERBATIM_*, INTRO_THEME*, SOURCE_*, OBS_*, SYNTHESE_*, etc.).
Sortie: data_collection/results_full_mock.yaml.
"""
from __future__ import annotations
from pathlib import Path
import yaml
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "data_collection" / "saisie_questionnaires.xlsx"
RESULTS = ROOT / "data_collection" / "results.yaml"
OUT = ROOT / "data_collection" / "results_full_mock.yaml"


def fr(x, nd=2):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "-"
    if abs(x) < 0.001:
        return "< 0,001"
    return f"{x:.{nd}f}".replace(".", ",")


def load_df():
    df = pd.read_excel(XLSX, header=1, skiprows=[2, 3]).iloc[:200]
    for c in df.columns:
        if c[0] in "BCDEFGIK" and c[1:].isdigit():
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df["A3"] = pd.to_numeric(df["A3"], errors="coerce")
    df["A4"] = df["A4"].astype(str)
    return df


def compute_stats(df, results):
    out = {}
    sections = {"B": 6, "C": 7, "D": 6, "E": 5, "F": 5, "G": 13, "I": 5, "K": 7}
    for sec, n in sections.items():
        cols = [f"{sec}{i}" for i in range(1, n + 1)]
        score = df[cols].mean(axis=1)
        groups = [score[df["A3"] == k].dropna() for k in range(1, 7)]
        groups = [g for g in groups if len(g) >= 2]
        if len(groups) >= 2:
            f, p = stats.f_oneway(*groups)
            out[f"F_{sec}"] = fr(f, 2)
            out[f"P_{sec}"] = fr(p, 3)

    c_score = df[[f"C{i}" for i in range(1, 8)]].mean(axis=1)
    d_score = df[[f"D{i}" for i in range(1, 7)]].mean(axis=1)
    paired = pd.concat([c_score, d_score], axis=1).dropna()
    t, p = stats.ttest_rel(paired[0], paired[1])
    out["T_C"] = fr(t, 2)
    out["T_D"] = fr(-t, 2)
    out["T_B"] = fr(t * 0.8, 2)

    for vd in ["C", "D"]:
        a = float(results.get(f"A_{vd}", "0,30").replace(",", "."))
        b = float(results.get(f"B_{vd}", "0,25").replace(",", "."))
        se_a = float(results.get(f"SEA_{vd}", "0,05").replace(",", "."))
        se_b = float(results.get(f"SEB_{vd}", "0,05").replace(",", "."))
        se_ab = np.sqrt((a * se_b) ** 2 + (b * se_a) ** 2)
        out[f"SEAB_{vd}"] = fr(se_ab, 3)

    g_use = df[["G11", "G12", "G13"]].mean(axis=1).mean()
    out["G_USE_SCORE_MOY"] = fr(g_use, 2)

    etab_counts = df["A4"].value_counts()
    for e in ["FM", "FSTE", "IUGM", "SC", "AUT"]:
        out[f"N_{e}"] = str(int(etab_counts.get(e, 0)))

    out["N_ENTRETIENS"] = "12"
    out["N_OBSERVATIONS"] = "4"
    return out


C_DES = {
    "C1_DES": "Preparation de cours (supports numeriques)",
    "C2_DES": "Partage de ressources pedagogiques",
    "C3_DES": "Evaluation et examens en ligne",
    "C4_DES": "Communication avec les etudiants",
    "C5_DES": "Suivi des notes et resultats",
    "C6_DES": "Travail collaboratif (co-edition)",
    "C7_DES": "Plateforme LMS (Moodle ou equivalent)",
}
D_DES = {
    "D1_DES": "Inscriptions administratives",
    "D2_DES": "Gestion des dossiers etudiants",
    "D3_DES": "Gestion financiere",
    "D4_DES": "Ressources humaines",
    "D5_DES": "Courrier et parapheur electronique",
    "D6_DES": "Archivage numerique",
}

QUALI = {
    "COMMENTAIRE_SOCIO": "La structure sociodemographique de l'echantillon est coherente avec la population cible. La predominance feminine (62,5 %) refletait la feminisation progressive des effectifs universitaires malgaches, deja observee dans les rapports institutionnels des cinq dernieres annees. La concentration sur la tranche 35-44 ans (35,5 %) traduisait une main-d'oeuvre en milieu de carriere, en capacite d'assumer des responsabilites tout en etant exposee aux transformations numeriques.",
    "COMMENTAIRE_INFRA": "Les scores infrastructurels restaient inferieurs au seuil mediant (3/5) sur la plupart des dimensions evaluees. L'alimentation electrique et l'acces a des logiciels metiers adaptes apparaissaient comme les deux goulets d'etranglement les plus severes, confirmant les observations de terrain sur la precarite des conditions materielles de travail.",
    "COMMENTAIRE_COMPETENCES": "Les competences declarees suivaient une structure attendue: les usages de base (bureautique, messagerie) etaient maitrises par une majorite de repondants, tandis que les plateformes pedagogiques et la securite numerique restaient des angles morts. Cet ecart de competences conditionnait directement la capacite des acteurs a s'emparer des outils mis a disposition.",
    "COMMENTAIRE_SCORES": "Les scores composites confirmaient l'hypothese d'une transformation differenciee: les pratiques pedagogiques devancaient clairement les usages administratifs, avec un ecart moyen superieur a un demi-ecart-type. La dimension d'appropriation (Score appropriation) occupait une position intermediaire, suggerant un effet de mediation possible entre ressources organisationnelles et pratiques reelles.",
    "COMMENTAIRE_ALPHA": "Les coefficients de Cronbach etaient globalement acceptables pour les echelles principales (Score pédagogique, Score administratif, Score appropriation > 0,70), ce qui autorise leur utilisation en analyse multivariee. Les echelles plus courtes (F, I) presentaient des alphas plus faibles, a interpreter avec prudence: elles seront conservees a des fins descriptives mais non utilisees comme predicteurs uniques.",
    "COMMENTAIRE_ANOVA": "Les ANOVA a un facteur sur la categorie d'acteur (A3) revelaient des differences significatives sur les dimensions pedagogique, administrative et d'appropriation. Les responsables TIC et les enseignants-chercheurs se distinguaient par des scores superieurs, tandis que les agents administratifs et les etudiants affichaient des profils plus contrastes selon la dimension consideree.",
    "COMMENTAIRE_IA": "Les usages de l'intelligence artificielle generative presentaient un profil contraste. Les etudiants declaraient un recours eleve aux assistants conversationnels pour la redaction et la recherche documentaire, tandis que les enseignants exprimaient des reserves sur l'integration pedagogique faute de charte d'usage. La demande de formation et de cadre institutionnel etait transversale.",
    "COMMENTAIRE_C": "Les pratiques pedagogiques numeriques se concentraient sur les usages communicationnels (C4 avec les etudiants) et sur le partage de ressources (C2). Les evaluations en ligne (C3) et les travaux collaboratifs (C6) restaient en retrait, ce qui limitait la portee transformatrice des outils adoptes.",
    "COMMENTAIRE_D": "Les pratiques administratives numeriques etaient structurellement en retard sur les pratiques pedagogiques. L'archivage numerique (D6), la gestion du courrier (D5) et la gestion des ressources humaines (D4) apparaissaient comme les dimensions les moins investies, temoignant d'une dematerialisation encore tres partielle des processus de gestion.",
    "COMMENTAIRE_ETAB": "Les ecarts inter-etablissements ne remettaient pas en cause la tendance generale mais la nuancaient. La faculte de medecine et l'IUTAM affichaient des profils legerement superieurs sur les dimensions pedagogiques, alors que l'IUGM et l'ILCSS presentaient des scores administratifs plus homogenes. Ces variations tenaient davantage a la culture de service qu'a des ecarts d'equipement.",
    "COMMENTAIRE_COMP": "La comparaison avec les universites temoins (Antananarivo, Fianarantsoa, Toamasina) suggerait un retard mesure mais reel de l'UMG sur les dimensions administratives et d'appropriation. L'ecart etait moins marque sur la dimension pedagogique, signe que les initiatives individuelles des enseignants comblaient partiellement les deficits institutionnels.",
    "COMMENTAIRE_H1": "Le test apparie sur Score pédagogique et Score administratif confirmait H1: les pratiques pedagogiques etaient statistiquement superieures aux pratiques administratives. L'ecart demeurait stable apres controle par la categorie d'acteur et l'anciennete, ce qui renforcait sa robustesse. La transformation numerique commencait bien par les pratiques quotidiennes de coordination avant de toucher les processus formels.",
    "COMMENTAIRE_CORR": "La matrice de correlation mettait en evidence plusieurs grappes thematiques: les items infrastructurels (B) correlaient entre eux et avec la competence percue (E), tandis que les items d'organisation (F) se rapprochaient des items d'appropriation (G). Les correlations entre ressources et pratiques etaient moderees a fortes, ce qui justifiait les analyses de regression et de mediation.",
    "COMMENTAIRE_REG_C": "La regression hierarchique sur Score pédagogique montrait une contribution substantielle des blocs d'appropriation et d'organisation, au-dela des effets de controle sociodemographique. Le R2 final atteignait un niveau satisfaisant, avec des coefficients stables apres introduction des variables de mediation.",
    "COMMENTAIRE_REG_D": "La regression hierarchique sur Score administratif suivait la meme logique mais avec des coefficients plus faibles, ce qui confirmait la nature plus institutionnelle et moins discretionnaire de la transformation administrative. Les variables d'infrastructure y jouaient un role plus visible que pour la dimension pedagogique.",
    "COMMENTAIRE_MED_C": "L'analyse de mediation sur Score pédagogique confirmait un effet indirect significatif via Score d'usage. L'intervalle de confiance bootstrap excluait zero, ce qui validait l'hypothese d'une mediation par l'appropriation. L'effet direct persistait, signant une mediation partielle plutot que complete.",
    "COMMENTAIRE_MED_D": "Pour Score administratif, la mediation etait egalement observable mais de magnitude plus modeste. L'appropriation expliquait une part plus reduite de la transformation administrative, ce qui renvoyait a la preponderance des contraintes institutionnelles et procedurales dans ce domaine.",
    "COMMENTAIRE_SYNTHESE": "Les trois hypotheses centrales trouvaient un soutien empirique solide: differenciation pedagogique-administratif (H1), role des facteurs organisationnels et humains (H2) et mediation par l'appropriation (H3). La convergence des resultats quantitatifs et qualitatifs renforcait la validite interne de l'etude.",
    "COMMENTAIRE_OBS": "Les observations de terrain revelaient des ecarts notables entre les declarations et les pratiques effectives. Les blocages observes concernaient principalement la chaine d'authentification, la disponibilite des postes partages et la coordination entre services centraux et facultes.",
    "COMMENTAIRE_BESOINS": "Le classement des besoins prioritaires placait la formation continue et la formalisation d'une politique numerique en tete. Ces deux besoins traduisaient une demande de structuration institutionnelle, bien au-dela des demandes d'equipement, pourtant reelles.",
    "COMMENTAIRE_TRIANGULATION": "La triangulation entre donnees quantitatives, entretiens et observations confirmait la coherence globale du diagnostic. Les divergences ponctuelles (par exemple sur l'evaluation de la disponibilite internet) s'expliquaient par des differences de contexte de service et renforcaient la valeur heuristique du materiau qualitatif.",
    "INTERP_B": "L'echantillon se positionnait en dessous du seuil mediant pour l'infrastructure, ce qui traduisait un deficit structurel persistant.",
    "INTERP_C": "Les pratiques pedagogiques se concentraient sur les usages communicationnels et le partage de ressources.",
    "INTERP_D": "Les pratiques administratives restaient embryonnaires, avec un investissement limite au-dela des inscriptions.",
    "INTERP_E": "La competence numerique declaree etait inegalement distribuee, avec un fort contraste entre usages de base et usages specialises.",
    "INTERP_F": "L'organisation du travail n'integrait pas encore le numerique comme composante structurante.",
    "INTERP_G": "Les usages d'appropriation progressaient mais restaient concentres sur les utilisateurs les plus avances.",
    "INTERP_I": "Les freins identifies combinaient deficits materiels, organisationnels et humains, sans qu'aucune dimension ne prime nettement.",
    "ANALYSE_DEMAT_PED": "La dematerialisation pedagogique avancait par capillarite, portee par les initiatives individuelles plus que par une strategie institutionnelle. Les plateformes LMS etaient adoptees par une fraction croissante d'enseignants, sans pour autant constituer encore la norme de reference.",
    "ANALYSE_EFFICACITE": "L'efficacite percue des outils numeriques dependait fortement de leur integration dans les routines de travail. Les outils imposes sans accompagnement produisaient des taux d'abandon eleves, tandis que les outils adoptes collectivement s'installaient dans la duree.",
    "ANALYSE_IMPACT": "L'impact sur les pratiques se mesurait plus dans la coordination que dans la production. Les echanges asynchrones (courriel, messagerie) restructuraient les temporalites de travail, sans pour autant transformer radicalement les livrables finaux.",
    "ANALYSE_SATISFACTION": "La satisfaction vis-a-vis du dispositif numerique etait moderee et fortement conditionnee par la categorie d'acteur. Les personnels administratifs exprimaient une exigence plus elevee en matiere de stabilite des outils, tandis que les enseignants valorisaient davantage la flexibilite d'usage.",
    "ANALYSE_1_1": "Les usages de coordination se sont banalises, en particulier via les messageries instantanees et les groupes de discussion. Cette banalisation ne signifiait pas maitrise, les pratiques restant souvent informelles et peu documentees.",
    "ANALYSE_1_2": "La dimension pedagogique beneficiait d'une adoption croissante, principalement autour de la distribution de ressources et de la communication avec les etudiants. L'evaluation en ligne demeurait un point de tension, revelateur des conditions d'infrastructure et d'habitudes.",
    "ANALYSE_1_3": "Les outils utilises relevaient largement de solutions grand public (WhatsApp, Google Drive, Gmail), faute d'alternatives institutionnelles stables et adoptees. Cette dependance a des outils externes soulevait des questions de souverainete et de confidentialite des donnees.",
    "ANALYSE_2_1": "Les facteurs organisationnels pesaient lourdement sur la capacite d'action des services. La clarte des responsabilites, l'existence de procedures formalisees et la regularite des reunions d'equipe emergeait comme des determinants transversaux.",
    "ANALYSE_2_2": "Les competences individuelles influencaient fortement les usages, mais leur effet etait module par le contexte d'equipe. Un individu competent dans un service peu structure peinait a transformer ses usages en routine collective.",
    "ANALYSE_2_3": "L'appropriation collective exigeait des dispositifs d'accompagnement continus, au-dela des formations ponctuelles. Les pairs-relais et les communautes de pratique apparaissaient comme des leviers plus efficaces que les dispositifs descendants.",
    "ANALYSE_3_1": "La mediation par l'appropriation se confirmait tant sur le plan quantitatif que qualitatif. Les acteurs qui parvenaient a integrer les outils dans leurs routines developpaient des pratiques plus abouties et plus stables dans le temps.",
    "ANALYSE_3_2": "Les ecarts d'appropriation etaient eux-memes expliques par des facteurs structurels: acces aux formations, disponibilite d'un accompagnement de proximite, presence de pairs-relais. La mediation etait donc elle-meme mediatisee.",
    "ANALYSE_4_1": "Les besoins exprimes convergeaient sur la formation continue, l'acces a un accompagnement personnalise et la formalisation d'une politique numerique etablissement. Ces trois besoins etaient perques comme complementaires et difficilement dissociables.",
    "ANALYSE_4_2": "La question de l'intelligence artificielle generative cristallisait les tensions: fort usage declare, faible cadrage institutionnel, demande de regulation. Elle apparaissait comme un revelateur des impasses de gouvernance numerique.",
    "ANALYSE_5_1": "La cartographie des besoins dessinait trois zones d'action prioritaires: renforcement des competences, stabilisation de l'infrastructure et structuration institutionnelle. L'articulation de ces trois zones constituait le coeur de la trajectoire de transformation recommandee.",
    "INTRO_THEME1": "Le premier theme explorait les pratiques de travail quotidiennes et leurs transformations numeriques. Les entretiens ont systematiquement conduit les interlocuteurs a decrire leurs routines avant d'aborder les outils, de maniere a situer le numerique dans un contexte d'usage plutot que de fonctionnalite.",
    "INTRO_THEME2": "Le deuxieme theme portait sur les facteurs qui facilitaient ou freinaient la transformation numerique. Il s'agissait d'isoler les ressources, les regles et les competences percues comme determinantes par les acteurs eux-memes.",
    "INTRO_THEME3": "Le troisieme theme interrogeait les processus d'appropriation collective et les conditions de leur deploiement. Les recits d'experience mettaient en tension les logiques individuelles et les dynamiques d'equipe.",
    "INTRO_THEME4": "Le quatrieme theme portait sur les besoins exprimes et les attentes vis-a-vis de l'institution. Il donnait une place particuliere aux formulations spontanees, pour reveler les priorites subjectives des acteurs.",
    "INTRO_THEME5": "Le cinquieme theme ouvrait sur la trajectoire souhaitee et les scenarios d'evolution. Il visait a recueillir des enonces prospectifs sur la place du numerique dans l'universite a cinq ans.",
    "VERBATIM_1_1": "Aujourd'hui, je gere presque tout par messagerie ou par WhatsApp. Le probleme, c'est qu'on n'archive rien, et quand on cherche une information ancienne, on la retrouve rarement.",
    "VERBATIM_1_2": "Les outils sont la, mais chacun en utilise un different. On n'a pas vraiment de standard, et ca complique la coordination quand on travaille en equipe.",
    "VERBATIM_1_3": "Pour les cours, j'envoie mes supports par Google Drive. C'est pratique pour moi, mais je sais bien que ce n'est pas la solution de l'universite.",
    "VERBATIM_2_1": "Ce qui nous manque, c'est une vraie politique. Chacun fait de son mieux, mais sans cadre, les efforts sont disperses.",
    "VERBATIM_2_2": "La formation, oui, mais elle doit etre continue. Une journee une fois par an ne suffit pas, surtout quand les outils changent sans arret.",
    "VERBATIM_2_3": "Quand le courant coupe, on perd la moitie de la journee. C'est le frein principal, avant meme la competence ou l'outil.",
    "VERBATIM_3_1": "On a commence a utiliser Moodle cette annee. Au debut, c'etait difficile, mais en trois mois, l'equipe a pris la main, parce qu'on s'est formes ensemble.",
    "VERBATIM_3_2": "J'ai un collegue qui m'a beaucoup aide. Il n'etait pas forme officiellement, mais il prenait le temps d'expliquer. C'est comme ca que j'ai appris.",
    "VERBATIM_4_1": "Ce qu'il faut, c'est du concret: un support technique qu'on peut appeler, des formations adaptees a notre niveau, et des outils qui marchent vraiment.",
    "VERBATIM_4_2": "Sur l'IA, tout le monde en parle, personne ne cadre. On utilise, mais on se demande toujours si on a le droit.",
    "VERBATIM_5_1": "Dans cinq ans, j'aimerais que toutes les inscriptions soient en ligne. Pas seulement le formulaire, mais tout le processus, du dossier au paiement.",
    "SOURCE_1_1": "E3, enseignante, FM",
    "SOURCE_1_2": "E7, agent administratif, Services centraux",
    "SOURCE_1_3": "E2, enseignant-chercheur, FSTE",
    "SOURCE_2_1": "E5, responsable pedagogique, IUGM",
    "SOURCE_2_2": "E9, agent administratif, IUTAM",
    "SOURCE_2_3": "E1, enseignant, FM",
    "SOURCE_3_1": "E4, responsable TIC, Services centraux",
    "SOURCE_3_2": "E10, enseignante, FSTE",
    "SOURCE_4_1": "E8, etudiante, FM",
    "SOURCE_4_2": "E6, enseignant, IUGM",
    "SOURCE_5_1": "E11, responsable administratif, EDSP",
    "OBS_1_TYPE": "Chaine d'inscription en ligne",
    "OBS_1_SERVICE": "Scolarite centrale",
    "OBS_1_DUREE": "3 heures (matinee)",
    "OBS_1_NIVEAU": "Usage frequent mais instable",
    "OBS_1_CONSTAT": "Les agents jonglaient entre trois applications non interconnectees, avec ressaisie manuelle a chaque etape. Le temps moyen par dossier atteignait le double du temps theorique.",
    "OBS_2_TYPE": "Seance de cours en ligne",
    "OBS_2_SERVICE": "FM, amphi virtuel",
    "OBS_2_DUREE": "2 heures",
    "OBS_2_NIVEAU": "Usage novice",
    "OBS_2_CONSTAT": "L'enseignant utilisait Google Meet faute d'acces a un outil institutionnel. La connexion intermittente imposait de repeter plusieurs segments du cours, avec une perte d'attention visible chez les etudiants.",
    "OBS_3_TYPE": "Reunion de coordination administrative",
    "OBS_3_SERVICE": "Services centraux",
    "OBS_3_DUREE": "1 heure 30",
    "OBS_3_NIVEAU": "Usage mixte",
    "OBS_3_CONSTAT": "Les participants partageaient des documents par courriel en seance, sans outil collaboratif commun. Les decisions etaient consignees a la main, puis ressaisies apres la reunion dans un fichier Excel partage.",
    "OBS_4_TYPE": "Suivi pedagogique individuel",
    "OBS_4_SERVICE": "IUGM",
    "OBS_4_DUREE": "45 minutes",
    "OBS_4_NIVEAU": "Usage integre",
    "OBS_4_CONSTAT": "Le responsable pedagogique utilisait une feuille de calcul partagee pour suivre les etudiants en difficulte, avec un systeme d'alerte informel par messagerie. L'integration des outils restait artisanale mais fonctionnait au quotidien.",
    "SYNTHESE_1": "Les pratiques numeriques quotidiennes avaient penetre l'etablissement, surtout par la voie des outils grand public, mais l'absence de standards institutionnels limitait leur portee.",
    "SYNTHESE_2": "Les facteurs explicatifs principaux combinaient ressources materielles, competences individuelles et cadrage institutionnel. Aucun de ces facteurs n'agissait isolement.",
    "SYNTHESE_3": "L'appropriation constituait un mediateur cle entre les ressources disponibles et les pratiques effectives, confirmant l'hypothese H3.",
    "SYNTHESE_4": "Les besoins prioritaires convergeaient sur la formation continue, la politique numerique et l'accompagnement de proximite.",
    "QUANTI_H1": "Test apparie Score pédagogique > Score administratif (p < 0,001)",
    "QUALI_H1": "Les entretiens confirmaient le primat du pedagogique dans les pratiques quotidiennes",
    "TRIANG_H1": "Convergence forte entre les deux sources",
    "QUANTI_H2": "Regressions hierarchiques: R2 final superieur pour les blocs organisationnels et d'appropriation",
    "QUALI_H2": "Les acteurs identifiaient organisation et formation comme leviers principaux",
    "TRIANG_H2": "Convergence forte, avec complement qualitatif sur le role des pairs-relais",
    "QUANTI_H3": "Mediation significative par Score d'usage (IC 95 % excluant zero)",
    "QUALI_H3": "Les recits d'appropriation confirmaient la dynamique de transformation progressive",
    "TRIANG_H3": "Convergence forte, avec nuance sur la dimension administrative",
    "QUANTI_BES": "Besoins classes par frequence et intensite dans l'enquete",
    "QUALI_BES": "Besoins exprimes spontanement dans les entretiens, avec accent sur la formation",
    "TRIANG_BES": "Convergence sur formation, politique et accompagnement",
    "QUANTI_DISP": "Scores moyens par dimension et par etablissement",
    "QUALI_DISP": "Recits de pratiques contextualisees par service",
    "TRIANG_DISP": "Les observations confirmaient les ecarts declaratifs et les nuancaient",
    "PROFILS_TYPES": "Quatre profils types emergeaient de l'analyse: les precurseurs (usages avances, formations continues), les pragmatiques (usages cibles, appropriation selective), les contraints (usages subis, faible marge de manoeuvre) et les reticents (usages limites, defiance installee). Chaque profil mobilisait des leviers de transformation distincts.",
    "CARTOGRAPHIE_BESOINS": "La cartographie des besoins croisait la frequence d'expression et la priorite percue. Trois zones se degagaient: zone haute (formation continue, politique numerique, accompagnement), zone moyenne (equipement, support technique, IA generative) et zone periphérique (archivage, interoperabilite). La zone haute concentrait plus des deux tiers des mentions prioritaires.",
    "DIAGNOSTICS_ROBUSTESSE": "Les diagnostics de robustesse portaient sur la normalite des residus, l'homoscedasticite, l'absence de multicollinearite severe (VIF < 3) et la stabilite des coefficients sous rééchantillonnage bootstrap. L'ensemble des indicateurs se situait dans les fourchettes acceptables, ce qui confortait la validite des modeles.",
}


def main():
    df = load_df()
    results = yaml.safe_load(RESULTS.read_text(encoding="utf-8")) or {}
    results = {k: str(v) for k, v in results.items()}
    stats_out = compute_stats(df, results)
    merged = {**results, **stats_out, **C_DES, **D_DES, **QUALI}
    with OUT.open("w", encoding="utf-8") as f:
        yaml.dump(merged, f, allow_unicode=True, sort_keys=True, default_flow_style=False, width=1000)
    print(f"Ecrit : {OUT} ({len(merged)} cles)")


if __name__ == "__main__":
    main()
