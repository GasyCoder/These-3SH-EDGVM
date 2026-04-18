#!/usr/bin/env python3
"""
build_saisie_xlsx.py
====================
Genere data_collection/saisie_questionnaires.xlsx : un fichier Excel
pret pour la saisie manuelle des questionnaires, avec :
  - Sections colorees (A-J)
  - Code SPSS + question complete visibles en en-tete
  - Listes deroulantes (validation) pour Likert et variables nominales
  - Lignes figees (freeze panes) pour voir l en-tete en defilant
  - Export CSV automatique vers data_template.csv pour import SPSS
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

# =============================================================================
# DEFINITION DES QUESTIONS
# =============================================================================
# Format : (code, question, section, validation_type)
#   validation_type : "likert5" | "sex" | "age" | "cat" | "etab" | "anc"
#                     | "niveau" | "rang" | "text" | "id" | "etab_type"

QUESTIONS = [
    # --- Meta ---
    ("ID", "Identifiant unique du questionnaire", "META", "id"),
    ("ETAB", "Type (UMG ou COMP)", "META", "etab_type"),

    # --- A. Sociodemographie ---
    ("A1", "Sexe", "A", "sex"),
    ("A2", "Tranche d'age", "A", "age"),
    ("A3", "Categorie professionnelle", "A", "cat"),
    ("A4", "Etablissement de rattachement", "A", "etab"),
    ("A5", "Anciennete dans le poste actuel", "A", "anc"),
    ("A6", "Niveau d'etude le plus eleve", "A", "niveau"),

    # --- B. Infrastructure (Likert 1-5) ---
    ("B1", "Mon poste de travail dispose d'un ordinateur fonctionnel", "B", "likert5"),
    ("B2", "La connexion internet dans mon service est fiable et suffisante", "B", "likert5"),
    ("B3", "Les logiciels necessaires a mon travail sont disponibles et a jour", "B", "likert5"),
    ("B4", "Le support technique est accessible en cas de panne ou de difficulte", "B", "likert5"),
    ("B5", "L'alimentation electrique est stable et permet de travailler sans interruption", "B", "likert5"),
    ("B6", "Les salles de cours disposent d'equipements numeriques fonctionnels", "B", "likert5"),

    # --- C. Gestion pedagogique (Likert 1-5) ---
    ("C1", "Les inscriptions et reinscriptions des etudiants sont gerees numeriquement", "C", "likert5"),
    ("C2", "Les notes et resultats d'examen sont saisis et diffuses par voie numerique", "C", "likert5"),
    ("C3", "Les emplois du temps sont elabores et communiques via des outils numeriques", "C", "likert5"),
    ("C4", "Le suivi des parcours etudiants est assure par un systeme d'information", "C", "likert5"),
    ("C5", "Des plateformes pedagogiques en ligne sont utilisees pour l'enseignement", "C", "likert5"),
    ("C6", "Les supports de cours sont partages numeriquement avec les etudiants", "C", "likert5"),
    ("C7", "Les deliberations et proces-verbaux pedagogiques sont dematerialises", "C", "likert5"),

    # --- D. Gestion administrative (Likert 1-5) ---
    ("D1", "Les procedures administratives courantes sont dematerialisees dans mon service", "D", "likert5"),
    ("D2", "La gestion des ressources humaines utilise des outils numeriques", "D", "likert5"),
    ("D3", "Le suivi budgetaire et financier est informatise", "D", "likert5"),
    ("D4", "Les courriers et documents officiels circulent par voie numerique", "D", "likert5"),
    ("D5", "Les archives administratives sont numerisees et accessibles", "D", "likert5"),
    ("D6", "La tracabilite des procedures administratives est assuree par le numerique", "D", "likert5"),

    # --- E. Competences (Likert 1-5) ---
    ("E1", "Je maitrise les logiciels de bureautique necessaires a mon travail", "E", "likert5"),
    ("E2", "J'ai beneficie d'une formation specifique aux outils numeriques de gestion", "E", "likert5"),
    ("E3", "Je suis capable de resoudre des problemes techniques courants", "E", "likert5"),
    ("E4", "Je me sens a l'aise avec les plateformes numeriques universitaires", "E", "likert5"),
    ("E5", "Je suis ouvert(e) a l'apprentissage de nouveaux outils numeriques", "E", "likert5"),

    # --- F. Facteurs organisationnels (Likert 1-5) ---
    ("F1", "Les roles et responsabilites lies au numerique sont clairement definis dans mon service", "F", "likert5"),
    ("F2", "Ma hierarchie soutient activement l'utilisation du numerique", "F", "likert5"),
    ("F3", "Des regles formelles encadrent l'usage des outils numeriques", "F", "likert5"),
    ("F4", "Un budget est specifiquement alloue aux activites numeriques", "F", "likert5"),
    ("F5", "Il existe une strategie numerique formalisee dans mon etablissement", "F", "likert5"),

    # --- G. Appropriation TAM/UTAUT (Likert 1-5) ---
    ("G1", "Le numerique ameliore l'efficacite de mon travail quotidien", "G", "likert5"),
    ("G2", "Le numerique me permet de gagner du temps dans mes taches", "G", "likert5"),
    ("G3", "Le numerique ameliore la qualite de la gestion pedagogique/administrative", "G", "likert5"),
    ("G4", "Les outils numeriques mis a disposition sont faciles a utiliser", "G", "likert5"),
    ("G5", "L'apprentissage des outils numeriques ne demande pas un effort excessif", "G", "likert5"),
    ("G6", "Mes collegues m'encouragent a utiliser le numerique", "G", "likert5"),
    ("G7", "L'institution valorise l'usage du numerique dans la gestion", "G", "likert5"),
    ("G8", "Je dispose des ressources necessaires pour utiliser le numerique", "G", "likert5"),
    ("G9", "Une assistance technique est disponible en cas de besoin", "G", "likert5"),
    ("G10", "J'ai recu une formation adaptee aux outils que je dois utiliser", "G", "likert5"),
    ("G11", "J'utilise quotidiennement des outils numeriques dans mon travail", "G", "likert5"),
    ("G12", "J'ai adapte mes methodes de travail pour integrer le numerique", "G", "likert5"),
    ("G13", "Je considere le numerique comme indispensable a mon activite", "G", "likert5"),

    # --- H. Besoins prioritaires (rang 1-6) ---
    ("H1", "Rang : Formation approfondie aux outils numeriques", "H", "rang"),
    ("H2", "Rang : Amelioration de la connexion internet", "H", "rang"),
    ("H3", "Rang : Mise en place d'un systeme integre de gestion", "H", "rang"),
    ("H4", "Rang : Accompagnement technique de proximite", "H", "rang"),
    ("H5", "Rang : Strategie numerique institutionnelle claire", "H", "rang"),
    ("H6", "Rang : Renouvellement des equipements informatiques", "H", "rang"),

    # --- I. Gouvernance (Likert 1-5) ---
    ("I1", "La coordination des activites numeriques entre services est efficace", "I", "likert5"),
    ("I2", "Les decisions relatives au numerique sont prises de maniere transparente", "I", "likert5"),
    ("I3", "Il existe des mecanismes de suivi et d'evaluation des projets numeriques", "I", "likert5"),
    ("I4", "Les acteurs sont impliques dans les decisions relatives au numerique", "I", "likert5"),
    ("I5", "La gestion des donnees numeriques respecte les regles de securite et de confidentialite", "I", "likert5"),

    # --- J. Commentaires ---
    ("J1", "Principaux obstacles a l'utilisation du numerique", "J", "text"),
    ("J2", "Ameliorations concretes proposees", "J", "text"),

    # --- K. Usages de l'IA generative (Likert 1-5) ---
    ("K1", "Je connais au moins un outil d'IA generative (ChatGPT, Gemini, Copilot, Claude, etc.)", "K", "likert5"),
    ("K2", "J'utilise personnellement un outil d'IA generative au moins une fois par semaine", "K", "likert5"),
    ("K3", "J'utilise l'IA generative dans le cadre de mon travail professionnel ou de mes etudes", "K", "likert5"),
    ("K4", "Je considere que l'IA generative presente des risques pour la fiabilite des informations produites", "K", "likert5"),
    ("K5", "La question du plagiat lie a l'IA generative me preoccupe dans le contexte universitaire", "K", "likert5"),
    ("K6", "Mon etablissement dispose d'une charte ou d'un cadre institutionnel encadrant l'usage de l'IA generative", "K", "likert5"),
    ("K7", "J'ai beneficie d'une formation ou d'une sensibilisation a l'usage de l'IA generative", "K", "likert5"),
]

# =============================================================================
# COULEURS PAR SECTION
# =============================================================================
SECTION_COLORS = {
    "META": "D9D9D9",  # Gris clair
    "A": "FFE699",     # Jaune clair
    "B": "BDD7EE",     # Bleu clair
    "C": "C6E0B4",     # Vert clair
    "D": "F8CBAD",     # Orange clair
    "E": "FFD966",     # Jaune
    "F": "B4C7E7",     # Bleu
    "G": "A9D08E",     # Vert
    "H": "F4B084",     # Orange
    "I": "B4A7D6",     # Violet
    "J": "D9D9D9",     # Gris
    "K": "E6B8E6",     # Rose (IA generative)
}

SECTION_NAMES = {
    "META": "Meta",
    "A": "A. Sociodemographie",
    "B": "B. Infrastructure",
    "C": "C. Gestion pedagogique",
    "D": "D. Gestion administrative",
    "E": "E. Competences numeriques",
    "F": "F. Facteurs organisationnels",
    "G": "G. Appropriation (TAM/UTAUT)",
    "H": "H. Besoins prioritaires (rang)",
    "I": "I. Gouvernance",
    "J": "J. Commentaires libres",
    "K": "K. IA generative",
}

# =============================================================================
# VALIDATIONS (listes deroulantes)
# =============================================================================
VALIDATIONS = {
    "likert5": '"1,2,3,4,5"',  # 1=Pas du tout d accord a 5=Tout a fait d accord
    "sex":     '"1,2"',          # 1=M, 2=F
    "age":     '"1,2,3,4,5"',    # 5 tranches
    "cat":     '"1,2,3,4,5,6"',  # 6 categories
    "anc":     '"1,2,3,4,5"',    # 5 tranches
    "niveau":  '"1,2,3,4,5"',    # 5 niveaux
    "rang":    '"1,2,3,4,5,6"',  # 6 rangs
    "etab":    '"FM,FSTE,IUGM,IUTAM,ISSTM,IOSTM,ESCD,EDSP,ET,ELCI,EV,EP,ILCSS,UFRSS,SC,AUT"',
    "etab_type": '"UMG,COMP"',
}

VALIDATION_HELP = {
    "likert5": "1=Pas du tout / 2=Pas d'accord / 3=Neutre / 4=D'accord / 5=Tout a fait",
    "sex": "1=Masculin / 2=Feminin",
    "age": "1=<25 / 2=25-29 / 3=30-39 / 4=40-49 / 5=50+",
    "cat": "1=Enseignant-chercheur / 2=Personnel administratif / 3=Responsable pedagogique / 4=Responsable TIC / 5=Etudiant / 6=Autre",
    "anc": "1=<2 ans (L1-L2) / 2=2-5 ans (L3) / 3=5-10 ans (Master) / 4=11-20 ans (Doctorat) / 5=20+",
    "niveau": "1=Licence / 2=Master / 3=Doctorat / 4=Professorat / 5=Autre",
    "rang": "1=prioritaire a 6=moins prioritaire",
    "etab": "FM/FSTE/IUGM/IUTAM/ISSTM/IOSTM/ESCD/EDSP/ET/ELCI/EV/EP/ILCSS/UFRSS/SC/AUT",
    "etab_type": "UMG=Universite de Mahajanga / COMP=universite comparative",
    "id": "Numero unique (1, 2, 3...)",
    "text": "Texte libre (facultatif)",
}


def build_workbook(n_rows=300):
    """Genere le classeur Excel de saisie."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Saisie"

    # Styles
    bold = Font(bold=True, size=11, color="000000")
    header_font = Font(bold=True, size=12, color="FFFFFF")
    question_font = Font(size=9, color="333333")
    help_font = Font(size=8, italic=True, color="666666")
    thin = Side(border_style="thin", color="808080")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    left = Alignment(horizontal="left", vertical="center", wrap_text=True)

    # Lignes : 1=section, 2=code, 3=question, 4=aide, 5+=donnees
    ROW_SECTION = 1
    ROW_CODE = 2
    ROW_QUESTION = 3
    ROW_HELP = 4
    ROW_DATA_START = 5

    # Ligne 1 : sections fusionnees
    current_section = None
    section_start_col = 1
    for col_idx, (code, question, section, vtype) in enumerate(QUESTIONS, start=1):
        if current_section is None:
            current_section = section
            section_start_col = col_idx
        elif section != current_section:
            # Fusionner la section precedente
            ws.merge_cells(
                start_row=ROW_SECTION, start_column=section_start_col,
                end_row=ROW_SECTION, end_column=col_idx - 1,
            )
            cell = ws.cell(row=ROW_SECTION, column=section_start_col)
            cell.value = SECTION_NAMES[current_section]
            cell.font = header_font
            cell.fill = PatternFill("solid",
                                    fgColor=SECTION_COLORS[current_section])
            cell.alignment = center
            cell.border = border
            current_section = section
            section_start_col = col_idx
    # Derniere section
    last_col = len(QUESTIONS)
    if section_start_col <= last_col:
        ws.merge_cells(
            start_row=ROW_SECTION, start_column=section_start_col,
            end_row=ROW_SECTION, end_column=last_col,
        )
        cell = ws.cell(row=ROW_SECTION, column=section_start_col)
        cell.value = SECTION_NAMES[current_section]
        cell.font = header_font
        cell.fill = PatternFill("solid", fgColor=SECTION_COLORS[current_section])
        cell.alignment = center
        cell.border = border

    # Lignes 2, 3, 4 : codes, questions, aide
    for col_idx, (code, question, section, vtype) in enumerate(QUESTIONS, start=1):
        fill = PatternFill("solid", fgColor=SECTION_COLORS[section])

        # Ligne 2 : code
        c = ws.cell(row=ROW_CODE, column=col_idx, value=code)
        c.font = bold
        c.fill = fill
        c.alignment = center
        c.border = border

        # Ligne 3 : question complete
        c = ws.cell(row=ROW_QUESTION, column=col_idx, value=question)
        c.font = question_font
        c.fill = fill
        c.alignment = left
        c.border = border

        # Ligne 4 : aide / codage
        help_text = VALIDATION_HELP.get(vtype, "")
        c = ws.cell(row=ROW_HELP, column=col_idx, value=help_text)
        c.font = help_font
        c.fill = fill
        c.alignment = left
        c.border = border

    # Hauteurs de lignes
    ws.row_dimensions[ROW_SECTION].height = 22
    ws.row_dimensions[ROW_CODE].height = 18
    ws.row_dimensions[ROW_QUESTION].height = 60
    ws.row_dimensions[ROW_HELP].height = 28

    # Largeurs de colonnes
    for col_idx, (code, _, section, vtype) in enumerate(QUESTIONS, start=1):
        letter = get_column_letter(col_idx)
        if vtype == "text":
            ws.column_dimensions[letter].width = 30
        elif code in ("ID", "ETAB", "A4"):
            ws.column_dimensions[letter].width = 8
        else:
            ws.column_dimensions[letter].width = 6

    # Figer les 4 premieres lignes et la colonne ID
    ws.freeze_panes = "B5"

    # Lignes de saisie vides + validations
    for col_idx, (code, _, section, vtype) in enumerate(QUESTIONS, start=1):
        if vtype in VALIDATIONS:
            dv = DataValidation(
                type="list",
                formula1=VALIDATIONS[vtype],
                allow_blank=True,
                showDropDown=False,  # Montre la fleche
            )
            dv.error = f"Valeur invalide pour {code}"
            dv.errorTitle = "Erreur de saisie"
            dv.prompt = VALIDATION_HELP.get(vtype, "")
            dv.promptTitle = code
            ws.add_data_validation(dv)

            letter = get_column_letter(col_idx)
            dv.add(f"{letter}{ROW_DATA_START}:"
                   f"{letter}{ROW_DATA_START + n_rows - 1}")

    # Pre-remplir la colonne ID (1, 2, 3, ...)
    id_col = 1  # ID est la premiere colonne
    for i in range(n_rows):
        ws.cell(row=ROW_DATA_START + i, column=id_col, value=i + 1)

    # Bordures sur les cellules de saisie
    for r in range(ROW_DATA_START, ROW_DATA_START + min(n_rows, 50)):
        for c in range(1, len(QUESTIONS) + 1):
            ws.cell(row=r, column=c).border = border

    # =============================================================================
    # FEUILLE 2 : Codebook de reference
    # =============================================================================
    ws2 = wb.create_sheet("Codebook")
    headers = ["Section", "Code", "Question", "Codage"]
    for i, h in enumerate(headers, start=1):
        c = ws2.cell(row=1, column=i, value=h)
        c.font = bold
        c.fill = PatternFill("solid", fgColor="4472C4")
        c.font = Font(bold=True, color="FFFFFF")
        c.alignment = center
    for row_idx, (code, question, section, vtype) in enumerate(QUESTIONS, start=2):
        ws2.cell(row=row_idx, column=1, value=SECTION_NAMES[section])
        ws2.cell(row=row_idx, column=2, value=code).font = bold
        ws2.cell(row=row_idx, column=3, value=question)
        ws2.cell(row=row_idx, column=4, value=VALIDATION_HELP.get(vtype, ""))

    ws2.column_dimensions["A"].width = 28
    ws2.column_dimensions["B"].width = 6
    ws2.column_dimensions["C"].width = 60
    ws2.column_dimensions["D"].width = 50
    ws2.freeze_panes = "A2"

    # =============================================================================
    # FEUILLE 3 : Instructions
    # =============================================================================
    ws3 = wb.create_sheet("Instructions")
    instructions = [
        ("INSTRUCTIONS DE SAISIE", True, 14),
        ("", False, 11),
        ("1. Feuille 'Saisie' :", True, 11),
        ("   - Chaque ligne = 1 questionnaire", False, 11),
        ("   - Les 4 premieres lignes sont figees (en-tete)", False, 11),
        ("   - La colonne ID est pre-remplie (1, 2, 3...)", False, 11),
        ("   - Utiliser les listes deroulantes pour les reponses", False, 11),
        ("", False, 11),
        ("2. Conventions :", True, 11),
        ("   - Likert 1-5 : 1=Pas du tout d'accord a 5=Tout a fait d'accord", False, 11),
        ("   - Valeur manquante : laisser la cellule vide OU saisir 9", False, 11),
        ("   - ETAB : UMG (Mahajanga) ou COMP (universite comparative)", False, 11),
        ("   - A4 (etablissement) : FM, FSTE, IUGM, IUTAM...", False, 11),
        ("", False, 11),
        ("3. Avant l'analyse SPSS :", True, 11),
        ("   - Fichier > Enregistrer sous > CSV (separateur virgule)", False, 11),
        ("   - Nommer : data_template.csv", False, 11),
        ("   - Ecraser le fichier dans data_collection/", False, 11),
        ("", False, 11),
        ("4. Questionnaires a exclure :", True, 11),
        ("   - Plus de 20% de reponses manquantes", False, 11),
        ("   - Reponses incoherentes (meme chiffre partout)", False, 11),
        ("", False, 11),
        ("5. Aide contextuelle :", True, 11),
        ("   - Cliquer sur une cellule pour voir l'infobulle avec les options", False, 11),
        ("   - Feuille 'Codebook' : toutes les questions et codages", False, 11),
    ]
    for row_idx, (text, is_bold, size) in enumerate(instructions, start=1):
        c = ws3.cell(row=row_idx, column=1, value=text)
        c.font = Font(bold=is_bold, size=size)
    ws3.column_dimensions["A"].width = 80

    # Enregistrer
    out = "data_collection/saisie_questionnaires.xlsx"
    wb.save(out)
    print(f"Genere : {out}")
    print(f"  - {len(QUESTIONS)} variables")
    print(f"  - {n_rows} lignes de saisie pretes")
    print(f"  - 3 feuilles : Saisie / Codebook / Instructions")


if __name__ == "__main__":
    build_workbook(n_rows=400)
