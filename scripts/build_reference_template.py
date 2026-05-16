#!/usr/bin/env python3
"""
build_reference_template.py
============================
Génère bibliography/reference-template.docx avec la mise en page exigée par la thèse :
  - Times New Roman partout
  - Corps de texte : 12pt, noir, justifié
  - Titre niveau 1 : 14pt, noir, gras
  - Titre niveau 2 : 12pt, noir, gras
  - Titre niveau 3 : 12pt, noir, gras italique
  - Marges : 2.5 cm
Utilisé par pandoc comme --reference-doc.
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BLACK = RGBColor(0, 0, 0)
FONT = "Times New Roman"


def set_style_font(style, size_pt, bold=False, italic=False, justify=False):
    """Applique police, taille, couleur, alignement à un style."""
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

    pf = style.paragraph_format
    if justify:
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.space_after = Pt(6)
    pf.space_before = Pt(0)
    pf.line_spacing = 1.15


def set_table_style_borders(style):
    """Force des bordures visibles sur un style de tableau Word."""
    tbl_pr = style.element.find(qn("w:tblPr"))
    if tbl_pr is None:
        tbl_pr = OxmlElement("w:tblPr")
        style.element.append(tbl_pr)

    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)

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
        tbl_pr.append(cell_mar)
    for side, width in (("top", "80"), ("bottom", "80"), ("left", "100"), ("right", "100")):
        tag = qn(f"w:{side}")
        node = cell_mar.find(tag)
        if node is None:
            node = OxmlElement(f"w:{side}")
            cell_mar.append(node)
        node.set(qn("w:w"), width)
        node.set(qn("w:type"), "dxa")


def main():
    doc = Document()

    # Marges
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    styles = doc.styles

    # Normal (corps de texte) : 12pt, noir, Times, justifié
    set_style_font(styles["Normal"], 12, justify=True)

    # First Paragraph (pandoc utilise parfois ce style)
    if "First Paragraph" in [s.name for s in styles]:
        set_style_font(styles["First Paragraph"], 12, justify=True)

    # Body Text
    if "Body Text" in [s.name for s in styles]:
        set_style_font(styles["Body Text"], 12, justify=True)

    # Titre 1 : 14pt gras noir
    h1 = styles["Heading 1"]
    set_style_font(h1, 14, bold=True)
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h1.paragraph_format.space_before = Pt(18)
    h1.paragraph_format.space_after = Pt(12)
    h1.paragraph_format.keep_with_next = True

    # Titre 2 : 12pt gras noir
    h2 = styles["Heading 2"]
    set_style_font(h2, 12, bold=True)
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(6)
    h2.paragraph_format.keep_with_next = True

    # Titre 3 : 12pt gras italique noir
    h3 = styles["Heading 3"]
    set_style_font(h3, 12, bold=True, italic=True)
    h3.paragraph_format.space_before = Pt(10)
    h3.paragraph_format.space_after = Pt(6)

    # Titre 4, 5, 6 : 12pt italique noir
    for name in ["Heading 4", "Heading 5", "Heading 6"]:
        if name in [s.name for s in styles]:
            s = styles[name]
            set_style_font(s, 12, italic=True)

    # Title (page de titre)
    if "Title" in [s.name for s in styles]:
        set_style_font(styles["Title"], 16, bold=True)
        styles["Title"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for name in ("Author", "Date"):
        if name in [s.name for s in styles]:
            set_style_font(styles[name], 12)
            styles[name].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Tableaux : Pandoc applique souvent "Normal Table" (styleId="Table").
    # On renforce donc Normal Table et Table Grid pour obtenir des cadres visibles.
    for table_style in ("Normal Table", "Table Grid"):
        if table_style in [s.name for s in styles]:
            try:
                set_table_style_borders(styles[table_style])
            except Exception:
                pass

    # Block quote (citations d'entretiens)
    if "Quote" in [s.name for s in styles]:
        q = styles["Quote"]
        set_style_font(q, 11, italic=True, justify=True)
        q.paragraph_format.left_indent = Cm(1)
        q.paragraph_format.right_indent = Cm(1)

    # Caption (tableaux et figures)
    if "Caption" in [s.name for s in styles]:
        c = styles["Caption"]
        set_style_font(c, 11, italic=False)
        c.font.bold = False

    # Supprimer tout contenu du document (on veut un template vide)
    for p in list(doc.paragraphs):
        p._element.getparent().remove(p._element)

    out = "bibliography/reference-template.docx"
    doc.save(out)
    print(f"Template généré : {out}")


if __name__ == "__main__":
    main()
