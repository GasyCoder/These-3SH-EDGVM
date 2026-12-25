#!/usr/bin/env python3
"""
build_reference_template.py
============================
Génère bibliography/reference-template.docx avec la mise en page exigée par la thèse :
  - Times New Roman partout
  - Corps de texte : 12pt, noir, justifié, interligne 1,5
  - Retrait de première ligne : 1 cm pour les paragraphes courants
  - First Paragraph (premier après un titre) : sans retrait
  - Titre niveau 1 : 14pt, noir, gras, centré
  - Titre niveau 2 : 12pt, noir, gras
  - Titre niveau 3 : 12pt, noir, gras italique
  - Page A4, marges de 2,5 cm, numéro de page centré en bas
Utilisé par pandoc comme --reference-doc.
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BLACK = RGBColor(0, 0, 0)
FONT = "Times New Roman"


def get_or_create_style(styles, name, style_type=WD_STYLE_TYPE.PARAGRAPH):
    """Retourne le style nommé, en le créant s'il n'existe pas."""
    existing = [s.name for s in styles]
    if name in existing:
        return styles[name]
    return styles.add_style(name, style_type)


def set_style_font(
    style,
    size_pt,
    bold=False,
    italic=False,
    justify=False,
    first_line_indent_cm=None,
    line_spacing=1.5,
    space_after_pt=6,
    space_before_pt=0,
    left_indent_cm=None,
):
    """Applique police, taille, couleur, alignement et mise en page à un style."""
    f = style.font
    f.name = FONT
    f.size = Pt(size_pt)
    f.color.rgb = BLACK
    f.bold = bold
    f.italic = italic

    # Forcer le nom de police pour les scripts Est-asiatiques / complexes
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), FONT)
    rfonts.set(qn("w:hAnsi"), FONT)
    rfonts.set(qn("w:cs"), FONT)
    rfonts.set(qn("w:eastAsia"), FONT)
    # Les polices de thème du modèle par défaut passent avant w:ascii : sans ce
    # nettoyage, les titres sortent en Calibri et non en Times New Roman.
    for attribut in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        rfonts.attrib.pop(qn(f"w:{attribut}"), None)

    pf = style.paragraph_format
    if justify:
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.space_after = Pt(space_after_pt)
    pf.space_before = Pt(space_before_pt)
    pf.line_spacing = line_spacing
    if first_line_indent_cm is not None:
        pf.first_line_indent = Cm(first_line_indent_cm)
    if left_indent_cm is not None:
        pf.left_indent = Cm(left_indent_cm)


def set_table_style_borders(style):
    """Force des bordures visibles sur un style de tableau Word.

    Word attend les éléments de w:tblPr dans un ordre fixe : chacun est donc
    inséré avant ceux qui doivent le suivre.
    """
    tbl_pr = style.element.find(qn("w:tblPr"))
    if tbl_pr is None:
        tbl_pr = OxmlElement("w:tblPr")
        style.element.append(tbl_pr)

    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.insert_element_before(borders, "w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook")

    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = qn(f"w:{edge}")
        node = borders.find(tag)
        if node is None:
            node = OxmlElement(f"w:{edge}")
            borders.append(node)
        node.set(qn("w:val"), "single")
        node.set(qn("w:sz"), "6")
        node.set(qn("w:space"), "0")
        node.set(qn("w:color"), "000000")

    cell_mar = tbl_pr.find(qn("w:tblCellMar"))
    if cell_mar is None:
        cell_mar = OxmlElement("w:tblCellMar")
        tbl_pr.insert_element_before(cell_mar, "w:tblLook")
    for side, width in (("top", "140"), ("left", "160"), ("bottom", "140"), ("right", "160")):
        tag = qn(f"w:{side}")
        node = cell_mar.find(tag)
        if node is None:
            node = OxmlElement(f"w:{side}")
            cell_mar.append(node)
        node.set(qn("w:w"), width)
        node.set(qn("w:type"), "dxa")

    # Largeur du tableau : 100 % de la zone de texte (évite le débord à droite)
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.insert_element_before(
            tbl_w, "w:jc", "w:tblInd", "w:tblBorders", "w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook"
        )
    tbl_w.set(qn("w:w"), "5000")
    tbl_w.set(qn("w:type"), "pct")

    # Disposition automatique : Word ajuste les colonnes au contenu réel
    tbl_layout = tbl_pr.find(qn("w:tblLayout"))
    if tbl_layout is None:
        tbl_layout = OxmlElement("w:tblLayout")
        tbl_pr.insert_element_before(tbl_layout, "w:tblCellMar", "w:tblLook")
    tbl_layout.set(qn("w:type"), "autofit")


def ajouter_numero_de_page(section):
    """Place un champ PAGE centré dans le pied de page."""
    paragraphe = section.footer.paragraphs[0]
    paragraphe.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraphe.paragraph_format.first_line_indent = Cm(0)
    for type_champ, texte in (("begin", None), (None, "PAGE"), ("separate", None), ("text", "1"), ("end", None)):
        run = paragraphe.add_run(texte if type_champ == "text" else None)
        run.font.name = FONT
        run.font.size = Pt(11)
        if type_champ in ("begin", "separate", "end"):
            champ = OxmlElement("w:fldChar")
            champ.set(qn("w:fldCharType"), type_champ)
            run._element.append(champ)
        elif type_champ is None:
            instruction = OxmlElement("w:instrText")
            instruction.set(qn("xml:space"), "preserve")
            instruction.text = f" {texte} "
            run._element.append(instruction)


def main():
    doc = Document()

    # Page A4, marges et numéro de page
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        ajouter_numero_de_page(section)
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    styles = doc.styles

    # Normal (corps de texte) : 12pt, noir, Times, justifié, retrait 1 cm, interligne 1,5
    set_style_font(
        styles["Normal"],
        12,
        justify=True,
        first_line_indent_cm=1.0,
        line_spacing=1.5,
        space_after_pt=6,
    )

    # First Paragraph : sans retrait (premier paragraphe après un titre).
    # Le modèle par défaut ne contient pas ce style de Pandoc : il faut le créer.
    set_style_font(
        get_or_create_style(styles, "First Paragraph"),
        12,
        justify=True,
        first_line_indent_cm=0,
        line_spacing=1.5,
        space_after_pt=6,
    )

    # Centre : blocs « ::: {.center} » du Markdown (voir scripts/pagebreak.lua)
    set_style_font(
        get_or_create_style(styles, "Centre"),
        12,
        first_line_indent_cm=0,
        line_spacing=1.5,
        space_after_pt=6,
    )
    styles["Centre"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Body Text : même mise en page que Normal
    if "Body Text" in [s.name for s in styles]:
        set_style_font(
            styles["Body Text"],
            12,
            justify=True,
            first_line_indent_cm=1.0,
            line_spacing=1.5,
            space_after_pt=6,
        )

    # Titre 1 : 14pt gras noir, centré, sans retrait
    h1 = styles["Heading 1"]
    set_style_font(
        h1,
        14,
        bold=True,
        first_line_indent_cm=0,
        line_spacing=1.15,
        space_after_pt=12,
        space_before_pt=18,
    )
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h1.paragraph_format.keep_with_next = True

    # Titre 2 : 12pt gras noir, sans retrait
    h2 = styles["Heading 2"]
    set_style_font(
        h2,
        12,
        bold=True,
        first_line_indent_cm=0,
        line_spacing=1.15,
        space_after_pt=6,
        space_before_pt=14,
    )
    h2.paragraph_format.keep_with_next = True

    # Titre 3 : 12pt gras italique noir, retrait gauche 1 cm
    h3 = styles["Heading 3"]
    set_style_font(
        h3,
        12,
        bold=True,
        italic=True,
        first_line_indent_cm=0,
        line_spacing=1.15,
        space_after_pt=6,
        space_before_pt=10,
        left_indent_cm=1.0,
    )
    h3.paragraph_format.keep_with_next = True

    # Titre 4, 5, 6 : 12pt italique noir, retrait gauche progressif
    h456_indents = {"Heading 4": 2.0, "Heading 5": 2.5, "Heading 6": 3.0}
    for name, indent in h456_indents.items():
        if name in [s.name for s in styles]:
            s = styles[name]
            set_style_font(
                s,
                12,
                italic=True,
                first_line_indent_cm=0,
                line_spacing=1.15,
                space_after_pt=4,
                space_before_pt=8,
                left_indent_cm=indent,
            )

    # Title (page de titre) : centré, sans retrait
    if "Title" in [s.name for s in styles]:
        set_style_font(
            styles["Title"],
            16,
            bold=True,
            first_line_indent_cm=0,
            line_spacing=1.15,
        )
        styles["Title"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # Le modèle par défaut trace un filet bleu sous le titre
        filet = styles["Title"].element.pPr.find(qn("w:pBdr"))
        if filet is not None:
            styles["Title"].element.pPr.remove(filet)

    for name in ("Author", "Date"):
        if name in [s.name for s in styles]:
            set_style_font(
                styles[name],
                12,
                first_line_indent_cm=0,
                line_spacing=1.15,
            )
            styles[name].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Compact : style appliqué par Pandoc aux paragraphes situés dans les cellules
    # de tableau. Sans configuration explicite, ils héritent du retrait de 1 cm
    # de Normal et le texte s'affiche tronqué ou décalé. On force ici :
    #   - sans retrait de première ligne ;
    #   - sans retrait gauche ;
    #   - interligne 1,15 ;
    #   - taille 11 pt pour faire respirer le contenu cellule.
    compact = get_or_create_style(styles, "Compact")
    set_style_font(
        compact,
        11,
        first_line_indent_cm=0,
        line_spacing=1.15,
        space_after_pt=2,
        space_before_pt=0,
        left_indent_cm=0,
    )

    # Tableaux : Pandoc applique souvent "Normal Table" (styleId="Table").
    # On renforce donc Normal Table et Table Grid pour obtenir des cadres visibles
    # et des marges internes suffisantes pour que le texte ne soit pas tronqué.
    for table_style in ("Normal Table", "Table Grid"):
        if table_style in [s.name for s in styles]:
            try:
                set_table_style_borders(styles[table_style])
            except Exception:
                pass

    # Bibliography : Pandoc applique ce style aux entrées générées par citeproc.
    # Sans configuration explicite, elles héritent du retrait de 1 cm de Normal
    # et chaque référence est décalée à droite comme un paragraphe de corps.
    # On force ici une mise en page classique de bibliographie :
    #   - sans retrait de première ligne ;
    #   - retrait suspendu (« hanging indent ») de 1 cm pour les lignes suivantes ;
    #   - pas de justification, qui étire les lignes placées avant une longue adresse web ;
    #   - espacement entre entrées pour les détacher.
    bib = get_or_create_style(styles, "Bibliography")
    set_style_font(
        bib,
        12,
        first_line_indent_cm=0,
        line_spacing=1.15,
        space_after_pt=6,
        space_before_pt=0,
        left_indent_cm=1.0,
    )
    # Retrait suspendu : première ligne ramenée au bord gauche.
    bib.paragraph_format.first_line_indent = Cm(-1.0)

    # Block quote (citations d'entretiens) : sans retrait, retrait gauche/droite 1 cm.
    # Pandoc utilise le style « Block Text » pour ces citations.
    for name in ("Quote", "Block Text"):
        q = get_or_create_style(styles, name)
        set_style_font(
            q,
            11,
            italic=True,
            justify=True,
            first_line_indent_cm=0,
            line_spacing=1.15,
            space_after_pt=8,
            space_before_pt=8,
        )
        q.paragraph_format.left_indent = Cm(1)
        q.paragraph_format.right_indent = Cm(1)

    # Caption (tableaux et figures) : sans retrait, italique optionnel.
    # Pandoc utilise « Table Caption » au-dessus des tableaux, « Captioned Figure »
    # pour l'image et « Image Caption » sous la figure.
    for name in ("Caption", "Table Caption", "Image Caption", "Captioned Figure"):
        c = get_or_create_style(styles, name)
        set_style_font(
            c,
            11,
            italic=False,
            first_line_indent_cm=0,
            line_spacing=1.15,
            space_after_pt=8,
            space_before_pt=4,
        )
        c.font.bold = False
        # Le titre reste avec son tableau, et l'image avec sa légende
        c.paragraph_format.keep_with_next = name in ("Table Caption", "Captioned Figure")
    styles["Captioned Figure"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # List Paragraph (listes à puces et numérotées) : sans retrait de 1ère ligne
    if "List Paragraph" in [s.name for s in styles]:
        set_style_font(
            styles["List Paragraph"],
            12,
            justify=True,
            first_line_indent_cm=0,
            line_spacing=1.15,
            space_after_pt=4,
        )

    # Table des matières (TOC 1, 2, 3) : reflète visuellement la hiérarchie,
    # avec des points de conduite jusqu'au numéro de page
    toc_indents = {1: 0.0, 2: 0.5, 3: 1.0, 4: 1.5}
    for niveau, indent in toc_indents.items():
        style = get_or_create_style(styles, f"toc {niveau}")
        style.element.set(qn("w:styleId"), f"TOC{niveau}")
        set_style_font(
            style,
            12,
            bold=niveau == 1,
            first_line_indent_cm=0,
            line_spacing=1.15,
            space_after_pt=2,
            left_indent_cm=indent,
        )
        style.paragraph_format.right_indent = Cm(1.0)
        style.paragraph_format.tab_stops.add_tab_stop(
            Cm(16.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS
        )

    # Supprimer tout contenu du document (on veut un template vide)
    for p in list(doc.paragraphs):
        p._element.getparent().remove(p._element)

    out = "bibliography/reference-template.docx"
    doc.save(out)
    print(f"Template généré : {out}")


if __name__ == "__main__":
    main()
