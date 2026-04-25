#!/usr/bin/env python3
"""
fill_mock_data.py — Remplit data_collection/saisie_questionnaires.xlsx avec
200 lignes de donnees fictives realistes pour tester le pipeline statistique.

Les donnees respectent :
- Distribution acteurs/etablissements proche du tableau 14 de la these
- Correlations internes par echelle (alpha cible ~0.75)
- Moyennes par section coherentes avec le narratif (infrastructure faible,
  gouvernance faible, appropriation moderee-positive, IA generative hybride)
- Profils differencies par categorie A3 (etudiants jeunes et IA+, PAT age
  varie, enseignants plus age et niveau eleve)
- Taux de missing ~3%
"""
import numpy as np
from openpyxl import load_workbook

SEED = 42
N = 200
XLSX_PATH = "data_collection/saisie_questionnaires.xlsx"
DATA_START_ROW = 5

rng = np.random.default_rng(SEED)


def likert(latent, noise_sd=0.8, thresholds=(-1.0, -0.3, 0.3, 1.0)):
    """Convertit un score latent continu en Likert 1-5."""
    x = latent + rng.normal(0, noise_sd)
    t1, t2, t3, t4 = thresholds
    if x < t1:
        return 1
    if x < t2:
        return 2
    if x < t3:
        return 3
    if x < t4:
        return 4
    return 5


def likert_scale(latent_trait, n_items, item_means, noise_sd=0.8):
    """Genere n_items corrrelles autour d'un latent trait + moyennes par item."""
    return [likert(latent_trait + m, noise_sd=noise_sd) for m in item_means]


# ---------------------------------------------------------------------------
# Distribution des acteurs (base 200, proche du tableau 14 adapte)
# A3 : 1=Ens / 2=PAT / 3=Resp pedago / 4=Resp TIC / 5=Etudiant / 6=Autre
# ---------------------------------------------------------------------------
ACTOR_COUNTS = {1: 60, 2: 45, 3: 10, 4: 7, 5: 70, 6: 8}
assert sum(ACTOR_COUNTS.values()) == N

# ETAB repartition (UMG ~85%, COMP ~15%)
N_UMG = 170
N_COMP = 30

# Etablissements UMG ponderes (proche tab. 14)
UMG_ETABS = [
    ("FM", 27), ("FSTE", 20), ("IUGM", 15), ("IUTAM", 14),
    ("ISSTM", 13), ("IOSTM", 6), ("ESCD", 5), ("EDSP", 10),
    ("ET", 8), ("ELCI", 6), ("EV", 5), ("EP", 5),
    ("ILCSS", 7), ("UFRSS", 6), ("SC", 15), ("AUT", 8),
]
ETAB_POOL = []
for e, w in UMG_ETABS:
    ETAB_POOL.extend([e] * w)
# AUT represente les universites comparatives (COMP) dans A4

# ---------------------------------------------------------------------------
# Generation ligne par ligne
# ---------------------------------------------------------------------------
rows = []

# Liste des A3 melangee (pour ordre aleatoire)
a3_list = []
for cat, n in ACTOR_COUNTS.items():
    a3_list.extend([cat] * n)
rng.shuffle(a3_list)

# Allouer ETAB : UMG/COMP
etab_type_list = ["UMG"] * N_UMG + ["COMP"] * N_COMP
rng.shuffle(etab_type_list)

OBSTACLES_POOL = [
    "Connexion internet instable et coupures electriques frequentes.",
    "Manque de formation du personnel aux outils numeriques.",
    "Budget insuffisant pour renouveler les equipements.",
    "Absence de strategie numerique institutionnelle claire.",
    "Resistance au changement chez certains responsables.",
    "Logiciels obsoletes et non integres entre services.",
    "Support technique de proximite insuffisant.",
    "Inegalites d'acces aux equipements entre etablissements.",
    "Manque de coordination entre services centraux et facultes.",
    "Pas de charte sur l'usage de l'IA generative.",
    "",  # quelques reponses vides
    "",
]
AMELIORATIONS_POOL = [
    "Renforcer la formation continue des agents aux outils bureautiques.",
    "Mettre en place un systeme integre de gestion universitaire.",
    "Ameliorer la connexion internet sur tous les sites.",
    "Recruter des techniciens informatiques dedies par etablissement.",
    "Formaliser une strategie numerique pluriannuelle.",
    "Creer une cellule TIC centralisee avec relais dans chaque etablissement.",
    "Dematerialiser les procedures administratives prioritaires.",
    "Elaborer une charte d'usage de l'IA generative pour etudiants et enseignants.",
    "Allouer un budget annuel dedie aux activites numeriques.",
    "Organiser des sessions de sensibilisation a la cybersecurite.",
    "",
    "",
]

for i in range(N):
    ID = i + 1
    ETAB = etab_type_list[i]
    A3 = a3_list[i]

    # A1 Sexe : 55% F / 45% M (sauf responsables ou on reequilibre)
    A1 = int(rng.choice([1, 2], p=[0.45, 0.55]))

    # A2 age, A5 anc/niveau, A6 niveau : fortement conditionnes par A3
    if A3 == 5:  # Etudiant : jeune
        A2 = int(rng.choice([1, 2, 3], p=[0.55, 0.30, 0.15]))
        A5 = int(rng.choice([1, 2, 3, 4], p=[0.35, 0.30, 0.25, 0.10]))
        A6 = int(rng.choice([1, 2, 3], p=[0.60, 0.30, 0.10]))
    elif A3 == 1:  # Enseignant-chercheur : age eleve, niveau eleve
        A2 = int(rng.choice([2, 3, 4, 5], p=[0.15, 0.40, 0.30, 0.15]))
        A5 = int(rng.choice([2, 3, 4, 5], p=[0.20, 0.35, 0.30, 0.15]))
        A6 = int(rng.choice([2, 3, 4], p=[0.15, 0.55, 0.30]))
    elif A3 == 2:  # PAT
        A2 = int(rng.choice([2, 3, 4, 5], p=[0.20, 0.35, 0.30, 0.15]))
        A5 = int(rng.choice([1, 2, 3, 4, 5], p=[0.10, 0.25, 0.30, 0.25, 0.10]))
        A6 = int(rng.choice([1, 2, 3, 5], p=[0.35, 0.35, 0.10, 0.20]))
    elif A3 == 3:  # Resp pedago
        A2 = int(rng.choice([3, 4, 5], p=[0.30, 0.45, 0.25]))
        A5 = int(rng.choice([3, 4, 5], p=[0.30, 0.45, 0.25]))
        A6 = int(rng.choice([3, 4], p=[0.50, 0.50]))
    elif A3 == 4:  # Resp TIC
        A2 = int(rng.choice([2, 3, 4], p=[0.30, 0.45, 0.25]))
        A5 = int(rng.choice([2, 3, 4, 5], p=[0.20, 0.35, 0.30, 0.15]))
        A6 = int(rng.choice([2, 3, 4], p=[0.30, 0.55, 0.15]))
    else:  # Autre
        A2 = int(rng.choice([1, 2, 3, 4, 5]))
        A5 = int(rng.choice([1, 2, 3, 4, 5]))
        A6 = int(rng.choice([1, 2, 3, 4, 5]))

    # A4 Etablissement
    if ETAB == "UMG":
        A4 = rng.choice(ETAB_POOL)
        if A3 == 5 and A4 == "SC":
            A4 = "FM"  # Les etudiants ne sont pas affectes aux services centraux
        if A3 == 1 and A4 == "SC":
            A4 = rng.choice(["FM", "FSTE", "IUGM"])
    else:
        A4 = "AUT"

    # -------- Latent trait du repondant (digital_savviness) ------------
    # Influencee par A3 (etudiants et resp TIC plus a l'aise)
    base_saviness = {1: 0.0, 2: -0.3, 3: 0.1, 4: 0.8, 5: 0.4, 6: 0.0}[A3]
    sav = base_saviness + rng.normal(0, 0.6)

    # Bonus pour services centraux (admin digitalise) et penalite FSTE/FM etc
    etab_bonus = {"SC": 0.3, "IUGM": 0.2, "FSTE": 0.1}.get(A4, 0.0)

    # -------- Section B Infrastructure (mean cible ~2.5, faible) --------
    B_base = -0.4 + 0.5 * sav
    item_means_B = [0.1, -0.2, 0.0, -0.3, -0.5, 0.2]  # B5 electricite faible
    B = likert_scale(B_base, 6, item_means_B)

    # -------- Section C Gestion pedagogique (mean ~2.8) -----------------
    C_base = -0.1 + 0.5 * sav
    item_means_C = [0.3, 0.5, 0.2, -0.2, -0.1, 0.1, -0.4]
    C = likert_scale(C_base, 7, item_means_C)
    if A3 == 5:  # etudiants : percoivent un peu mieux la gestion pedago
        C = [min(5, c + int(rng.random() < 0.3)) for c in C]

    # -------- Section D Gestion admin (mean ~2.3, tres faible) ----------
    D_base = -0.6 + 0.4 * sav + etab_bonus
    item_means_D = [0.0, -0.2, 0.1, 0.2, -0.4, -0.3]
    D = likert_scale(D_base, 6, item_means_D)
    if A3 == 5:  # etudiants peu concernes : reponses plus centrees sur 3
        D = [3 if rng.random() < 0.4 else d for d in D]

    # -------- Section E Competences (mean ~3.2) -------------------------
    E_base = 0.2 + 0.7 * sav
    item_means_E = [0.4, -0.3, 0.0, 0.1, 0.6]  # E5 ouverture : tres positif
    E = likert_scale(E_base, 5, item_means_E)

    # -------- Section F Organisationnels (mean ~2.6) --------------------
    F_base = -0.3 + 0.3 * sav + etab_bonus
    item_means_F = [-0.1, 0.2, -0.2, -0.4, -0.3]
    F = likert_scale(F_base, 5, item_means_F)

    # -------- Section G Appropriation (mean ~3.5, positif) --------------
    G_base = 0.5 + 0.6 * sav
    item_means_G = [0.3, 0.4, 0.2, -0.1, -0.2, 0.1, 0.0, -0.1, -0.2,
                    -0.3, 0.1, 0.0, 0.2]
    G = likert_scale(G_base, 13, item_means_G)

    # -------- Section H Besoins prioritaires (rang 1-6) -----------------
    H = list(rng.permutation([1, 2, 3, 4, 5, 6]))

    # -------- Section I Gouvernance (mean ~2.7) -------------------------
    I_base = -0.2 + 0.3 * sav + etab_bonus
    item_means_I = [-0.2, -0.3, -0.4, -0.1, 0.4]  # I5 securite mieux percu
    I = likert_scale(I_base, 5, item_means_I)

    # -------- Section K IA generative ------------------------------------
    # K1 connaissance : tres eleve chez etudiants et jeunes, moyen chez PAT
    # K2 usage hebdo : eleve chez etudiants
    # K3 usage pro/etudes
    # K4 risques percus : eleve chez enseignants et responsables
    # K5 plagiat : eleve chez enseignants, moyen chez etudiants
    # K6 charte institutionnelle : faible partout
    # K7 formation IA : tres faible
    is_student = (A3 == 5)
    is_young = (A2 <= 2)
    ia_saviness = sav + (0.7 if is_student else 0.0) + (0.3 if is_young else 0.0)

    K1 = likert(ia_saviness + 1.0)
    K2 = likert(ia_saviness + (0.5 if is_student else -0.3))
    K3 = likert(ia_saviness + (0.3 if is_student else -0.2))
    K4 = likert(0.7 + (0.3 if A3 in (1, 3) else 0.0))  # enseignants/resp pedago
    K5 = likert(0.8 + (0.2 if A3 == 1 else 0.0))
    K6 = likert(-0.8)  # peu de chartes
    K7 = likert(-0.9)  # peu de formation

    # -------- J1, J2 texte --------
    J1 = str(rng.choice(OBSTACLES_POOL))
    J2 = str(rng.choice(AMELIORATIONS_POOL))

    row = {
        "ID": ID, "ETAB": ETAB,
        "A1": A1, "A2": A2, "A3": A3, "A4": A4, "A5": A5, "A6": A6,
        "B1": B[0], "B2": B[1], "B3": B[2], "B4": B[3], "B5": B[4], "B6": B[5],
        "C1": C[0], "C2": C[1], "C3": C[2], "C4": C[3], "C5": C[4], "C6": C[5], "C7": C[6],
        "D1": D[0], "D2": D[1], "D3": D[2], "D4": D[3], "D5": D[4], "D6": D[5],
        "E1": E[0], "E2": E[1], "E3": E[2], "E4": E[3], "E5": E[4],
        "F1": F[0], "F2": F[1], "F3": F[2], "F4": F[3], "F5": F[4],
        "G1": G[0], "G2": G[1], "G3": G[2], "G4": G[3], "G5": G[4],
        "G6": G[5], "G7": G[6], "G8": G[7], "G9": G[8], "G10": G[9],
        "G11": G[10], "G12": G[11], "G13": G[12],
        "H1": int(H[0]), "H2": int(H[1]), "H3": int(H[2]),
        "H4": int(H[3]), "H5": int(H[4]), "H6": int(H[5]),
        "I1": I[0], "I2": I[1], "I3": I[2], "I4": I[3], "I5": I[4],
        "J1": J1, "J2": J2,
        "K1": K1, "K2": K2, "K3": K3, "K4": K4, "K5": K5, "K6": K6, "K7": K7,
    }

    # Missing values aleatoires (3%) sur les items Likert uniquement
    likert_keys = [k for k in row if k[0] in "BCDEFGI" and k[0].isupper() and len(k) <= 3]
    likert_keys += [f"K{i}" for i in range(1, 8)]
    for k in likert_keys:
        if rng.random() < 0.03:
            row[k] = None

    rows.append(row)

# ---------------------------------------------------------------------------
# Ecriture dans le classeur
# ---------------------------------------------------------------------------
wb = load_workbook(XLSX_PATH)
ws = wb["Saisie"]

codes = [ws.cell(row=2, column=c).value for c in range(1, 71)]
code_to_col = {code: idx + 1 for idx, code in enumerate(codes)}

for i, row in enumerate(rows):
    excel_row = DATA_START_ROW + i
    for code, value in row.items():
        col = code_to_col[code]
        ws.cell(row=excel_row, column=col, value=value)

wb.save(XLSX_PATH)
print(f"OK : {N} lignes fictives ecrites dans {XLSX_PATH}")
print(f"Lignes {DATA_START_ROW} a {DATA_START_ROW + N - 1}")
print(f"Lignes {DATA_START_ROW + N} a 404 laissees vides (sauf colonne ID pre-remplie)")
