#!/usr/bin/env python3
"""Post-traitement Word pour la version DOCX générée par Pandoc."""

from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt


FONT = "Times New Roman"


def set_cell_text_format(cell) -> None:
    for paragraph in cell.paragraphs:
        paragraph.paragraph_format.space_after = Pt(0)
        paragraph.paragraph_format.line_spacing = 1.0
        for run in paragraph.runs:
            run.font.name = FONT
            run.font.size = Pt(11)
            run.font.color.rgb = None
            run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:ascii"), FONT)
            run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:hAnsi"), FONT)
            run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:cs"), FONT)


def set_table_borders(table) -> None:
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    if tbl_pr is None:
        tbl_pr = OxmlElement("w:tblPr")
        tbl.insert(0, tbl_pr)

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


def process(path: Path) -> None:
    doc = Document(path)
    for table in doc.tables:
        try:
            table.style = "Table Grid"
        except Exception:
            pass
        table.autofit = True
        set_table_borders(table)
        for row_index, row in enumerate(table.rows):
            for cell in row.cells:
                set_cell_text_format(cell)
                if row_index == 0:
                    for paragraph in cell.paragraphs:
                        for run in paragraph.runs:
                            run.font.bold = True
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
