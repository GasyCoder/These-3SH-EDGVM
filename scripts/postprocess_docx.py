#!/usr/bin/env python3
"""Post-traitement Word pour la version DOCX générée par Pandoc."""

from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt
from docx.text.paragraph import Paragraph


FONT = "Times New Roman"


def set_cell_text_format(cell, taille: float = 11) -> None:
    for paragraph in cell.paragraphs:
        paragraph.paragraph_format.space_after = Pt(0)
        paragraph.paragraph_format.line_spacing = 1.0
        for run in paragraph.runs:
            run.font.name = FONT
            run.font.size = Pt(taille)
            run.font.color.rgb = None
            run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:ascii"), FONT)
            run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:hAnsi"), FONT)
            run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:cs"), FONT)


def taille_texte(table) -> float:
    """Onze points, dix pour six colonnes, neuf au-delà : les mots ne sont plus coupés."""
    colonnes = len(table.columns)
    return 11 if colonnes <= 5 else 10 if colonnes == 6 else 9


def garder_ensemble(table, note: bool) -> None:
    """Évite une ligne isolée en bas ou en haut de page, et une note séparée du tableau."""
    lignes = table.rows
    if len(lignes) < 5:
        return
    a_garder = [lignes[1], lignes[-2]] + ([lignes[-1]] if note else [])
    for row in a_garder:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.keep_with_next = True


def resserrer_marges(table) -> None:
    """À partir de six colonnes, des marges de case plus petites laissent place aux mots."""
    if len(table.columns) < 6:
        return
    tbl_pr = table._tbl.tblPr
    marges = tbl_pr.find(qn("w:tblCellMar"))
    if marges is None:
        marges = OxmlElement("w:tblCellMar")
        tbl_pr.insert_element_before(marges, "w:tblLook", "w:tblCaption", "w:tblDescription")
    for cote in ("left", "right"):
        node = marges.find(qn(f"w:{cote}"))
        if node is None:
            node = OxmlElement(f"w:{cote}")
            marges.append(node)
        node.set(qn("w:w"), "57")
        node.set(qn("w:type"), "dxa")


def ne_pas_couper(row) -> None:
    """Une ligne de tableau ne se partage pas entre deux pages."""
    tr_pr = row._tr.get_or_add_trPr()
    if tr_pr.find(qn("w:cantSplit")) is None:
        # Word attend w:cantSplit avant w:tblHeader
        tr_pr.insert(0, OxmlElement("w:cantSplit"))


def fusionner_sous_titre(row) -> bool:
    """Étend sur toute la largeur un sous-titre en gras suivi de cases vides."""
    cases = row._tr.tc_lst
    if len(cases) < 4 or est_ligne_de_titre(row):
        return False
    textes = ["".join(t.text or "" for t in tc.iter(qn("w:t"))).strip() for tc in cases]
    if not textes[0] or any(textes[1:]):
        return False
    runs = [r for r in cases[0].iter(qn("w:r")) if "".join(t.text or "" for t in r.iter(qn("w:t"))).strip()]
    if not all(r.find(f"{qn('w:rPr')}/{qn('w:b')}") is not None for r in runs):
        return False
    row.cells[0].merge(row.cells[-1])
    # La fusion conserve les paragraphes vides des autres cases
    tc = row._tr.tc_lst[0]
    for p in tc.p_lst[1:]:
        if not "".join(t.text or "" for t in p.iter(qn("w:t"))).strip():
            tc.remove(p)
    return True


def set_table_borders(table) -> None:
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    if tbl_pr is None:
        tbl_pr = OxmlElement("w:tblPr")
        tbl.insert(0, tbl_pr)

    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        # Word attend les éléments de w:tblPr dans un ordre fixe
        tbl_pr.insert_element_before(
            borders, "w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook", "w:tblCaption", "w:tblDescription"
        )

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


def est_ligne_de_titre(row) -> bool:
    """Vrai pour la ligne d'en-tête marquée par Pandoc (w:tblHeader)."""
    tr_pr = row._tr.trPr
    return tr_pr is not None and tr_pr.find(qn("w:tblHeader")) is not None


def titres(corps) -> list:
    """Titres de niveau 1 à 3 du document : (niveau, texte, signet posé par Pandoc)."""
    liste = []
    for p in corps.iter(qn("w:p")):
        style = p.find(f"{qn('w:pPr')}/{qn('w:pStyle')}")
        nom = style.get(qn("w:val")) if style is not None else ""
        if nom not in ("Heading1", "Heading2", "Heading3"):
            continue
        texte = "".join(t.text or "" for t in p.iter(qn("w:t"))).strip()
        signet = p.getprevious()
        ancre = signet.get(qn("w:name")) if signet is not None and signet.tag == qn("w:bookmarkStart") else None
        if texte:
            liste.append((int(nom[-1]), texte, ancre))
    return liste


def remplir_sommaire(doc) -> None:
    """Écrit les titres dans la table des matières.

    Pandoc ne pose qu'un champ vide : la table reste blanche tant que le lecteur
    ne l'actualise pas (Word le propose à l'ouverture, ONLYOFFICE non). Les
    numéros de page dépendent du logiciel : ils apparaissent en actualisant la
    table dans Word ou ONLYOFFICE.
    """
    corps = doc.element.body
    champ = next(
        (p for p in corps.iter(qn("w:p")) if any("TOC " in (i.text or "") for i in p.iter(qn("w:instrText")))),
        None,
    )
    liste = titres(corps)
    if champ is None or not liste:
        return

    def run(parent, texte=None, champ_type=None, instruction=None):
        r = OxmlElement("w:r")
        if champ_type:
            e = OxmlElement("w:fldChar")
            e.set(qn("w:fldCharType"), champ_type)
            if champ_type == "begin":
                e.set(qn("w:dirty"), "true")
            r.append(e)
        if instruction:
            e = OxmlElement("w:instrText")
            e.set(qn("xml:space"), "preserve")
            e.text = instruction
            r.append(e)
        if texte is not None:
            e = OxmlElement("w:t")
            e.set(qn("xml:space"), "preserve")
            e.text = texte
            r.append(e)
        parent.append(r)

    instruction = next(i.text for i in champ.iter(qn("w:instrText")))
    for rang, (niveau, texte, ancre) in enumerate(liste):
        p = OxmlElement("w:p")
        p_pr = OxmlElement("w:pPr")
        style = OxmlElement("w:pStyle")
        style.set(qn("w:val"), f"TOC{niveau}")
        p_pr.append(style)
        p.append(p_pr)
        if rang == 0:
            run(p, champ_type="begin")
            run(p, instruction=instruction)
            run(p, champ_type="separate")
        cible = p
        if ancre:
            cible = OxmlElement("w:hyperlink")
            cible.set(qn("w:anchor"), ancre)
            cible.set(qn("w:history"), "1")
            p.append(cible)
        run(cible, texte=texte)
        champ.addprevious(p)
    fin = OxmlElement("w:p")
    run(fin, champ_type="end")
    champ.addprevious(fin)
    champ.getparent().remove(champ)


def sauts_de_page(doc) -> None:
    """Porte le saut de page par le titre qui suit : pas de page blanche si la page est pleine."""
    for br in list(doc.element.body.iter(qn("w:br"))):
        if br.get(qn("w:type")) != "page":
            continue
        p = next(a for a in br.iterancestors(qn("w:p")))
        if "".join(t.text or "" for t in p.iter(qn("w:t"))).strip():
            continue
        suivant = p.getnext()
        while suivant is not None and suivant.tag in (qn("w:bookmarkStart"), qn("w:bookmarkEnd")):
            suivant = suivant.getnext()
        if suivant is None or suivant.tag != qn("w:p"):
            continue
        titre = Paragraph(suivant, doc)
        if titre.style.name.lower().startswith("heading"):
            titre.paragraph_format.page_break_before = True
            p.getparent().remove(p)


def process(path: Path) -> None:
    doc = Document(path)
    sauts_de_page(doc)
    remplir_sommaire(doc)
    # Une ligne terminée par un retour forcé serait étirée par la justification
    for br in doc.element.body.iter(qn("w:br")):
        if br.get(qn("w:type")) is None:
            p = next(a for a in br.iterancestors(qn("w:p")))
            p_pr = p.get_or_add_pPr()
            if p_pr.find(qn("w:jc")) is None and p_pr.pStyle is not None and p_pr.pStyle.val != "Centre":
                p_pr.get_or_add_jc().set(qn("w:val"), "left")
    for table in doc.tables:
        try:
            table.style = "Table Grid"
        except Exception:
            pass
        table.autofit = True
        set_table_borders(table)
        resserrer_marges(table)
        taille = taille_texte(table)
        for row in table.rows:
            en_tete = est_ligne_de_titre(row)
            sous_titre = fusionner_sous_titre(row)
            ne_pas_couper(row)
            for cell in row.cells:
                set_cell_text_format(cell, taille)
                if en_tete or sous_titre:
                    for paragraph in cell.paragraphs:
                        # L'en-tête et les sous-titres ne restent pas seuls en bas de page
                        paragraph.paragraph_format.keep_with_next = True
                        for run in paragraph.runs:
                            run.font.bold = True
        # La note ou le texte qui suit ne touche pas le bord du tableau
        suivant = table._tbl.getnext()
        note = False
        if suivant is not None and suivant.tag == qn("w:p"):
            paragraphe = Paragraph(suivant, doc)
            paragraphe.paragraph_format.space_before = Pt(6)
            note = paragraphe.text.startswith(("Note", "Source"))
        garder_ensemble(table, note)
    doc.save(path)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: postprocess_docx.py <fichier.docx>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    if not path.exists():
        print(f"Fichier introuvable : {path}", file=sys.stderr)
        return 1
    process(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
