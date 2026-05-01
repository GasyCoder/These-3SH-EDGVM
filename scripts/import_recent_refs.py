#!/usr/bin/env python3
"""Import recent local references into BibTeX and CSL-JSON indexes.

The script keeps a full machine-readable index for AI-assisted analysis and
adds only citable, non-duplicate records to the project reference files.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import re
import shutil
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
RECENT_DIR = ROOT / "references" / "recentes_ref"
BIB_PATH = ROOT / "references" / "references_with_files_bib" / "references.bib"
JSON_PATH = ROOT / "references" / "references.json"
INDEX_PATH = ROOT / "references" / "recentes_ref_index.json"
REPORT_PATH = ROOT / "reports" / "import_references_recentes.md"
CONTEXT_DIR = RECENT_DIR / "_context_docs"

IMPORT_SOURCE = "recentes_ref_import_2026-04-30"
BIB_BEGIN = f"% BEGIN {IMPORT_SOURCE}"
BIB_END = f"% END {IMPORT_SOURCE}"

EXTERNAL_CONTEXT_DOCS = [
    (
        Path("/media/reinia/Nouveau nom/Doctorat-25/2026/PROJET-THESE-DOCTORAT-FLORENT-BEZARA-V6.0.pdf"),
        "PROJET-THESE-DOCTORAT-FLORENT-BEZARA-V6.0.pdf",
        "Projet de thèse doctorale de Florent Bezara",
    ),
    (
        Path("/home/reinia/Bureau/Presentation PPT/MON-PRESENTATION-FLORENT-D1-2025-2026-EDGVM-FINALE.pptx"),
        "MON-PRESENTATION-FLORENT-D1-2025-2026-EDGVM-FINALE.pptx",
        "Présentation D1 du projet doctoral",
    ),
]

NON_CITABLE_NAMES = {
    ".xdp-Non confirmé 817308.crdownload-ZOE44p",
    "Gestion pédagogique et administrative face à la transformation numérique : Cas de l'Université de Mahajanga",
    "Gestion universitaire (pédagogie_administrative) et transformation numérique",
    "LIENS",
    "Soumissions _ Revue Management des organisations et des territoires.html",
    "transformation numérique de l'enseignement supérieur",
    "transformation_numérique",
    "PROJET-THESE-DOCTORAT-FLORENT-BEZARA-V6.0.pdf",
    "MON-PRESENTATION-FLORENT-D1-2025-2026-EDGVM-FINALE.pptx",
}

EXACT_DUPLICATE_NAMES = {
    "pp+379-397+V005IS10N002081+Yassine+Khomsi_compressed.pdf": "pp379-397V005IS10N002081YassineKhomsi_compressed.pdf",
}

PRIORITY = {
    "10.-Enjeux-et-defis-de-lenseignement-superieur-a-Madagascar-1.pdf": "P1-Incontournable",
    "dra_final_report_madagascar_vf_0.pdf": "P1-Incontournable",
    "MESUPRES_en_chiffres_MAJ.pdf": "P1-Incontournable",
    "MESUPRES_INDICATEURS.pdf": "P1-Incontournable",
    "MESUPRES_ANNUAIRE_STAT_2010-2011.pdf": "P1-Incontournable",
    "AUF-iRENALA-2014-02-14-MiseEnPlace-CPN-PGI-Cocktail-Madagascar.pdf": "P1-Incontournable",
    "TdR-MissionPLaforgue.pdf": "P1-Incontournable",
    "andriamparany-2008-les-campus-numeriques-francophones-de-lauf-et-lemergence-duniversites-ouvertes-au-sud.pdf": "P1-Incontournable",
    "ripes-5694.pdf": "P1-Incontournable",
    "Quelle_gestion_des_ressources_educatives_par_les_e.pdf": "P1-Incontournable",
    "23-Art.-Bodo-RAMANGASON-pp.313-334.pdf": "P1-Incontournable",
    "Transformation+digitae+et+enseignement+supérieur+au+Maroc.pdf": "P1-Incontournable",
    "La_gouvernance_universitaire_et_levoluti_IMPORTANT.pdf": "P1-Incontournable",
    "Design_organisationnel_du_numerique_univ.pdf": "P1-Incontournable",
    "Barriers-to-digital-transformation-in-higher-education-institutions.pdf": "P1-Incontournable",
    "s10639-022-11544-0.pdf": "P1-Incontournable",
    "10.1080@13538322.2019.1603611.pdf": "P1-Incontournable",
    "benavides2020.pdf": "P1-Incontournable",
    "Digital-transformation-in-education-A-systematic-review-of-education-4-0.pdf": "P1-Incontournable",
    "Interaction-between-knowledge-management-intellectual-capital-and-innovation-in-higher-education.pdf": "P1-Incontournable",
    "gunga2006.pdf": "P1-Incontournable",
    "aina2010.pdf": "P1-Incontournable",
    "obanya1998.pdf": "P1-Incontournable",
    "mamaeva2020.pdf": "P2-Important",
    "Mamaeva_2020_J._Phys.__Conf._Ser._1691_012081.pdf": "P2-Important",
    "abutalib2021.pdf": "P2-Important",
    "nurhas2021.pdf": "P2-Important",
    "guo2020.pdf": "P2-Important",
    "yang2020.pdf": "P2-Important",
    "wende2020.pdf": "P2-Important",
    "The-Impact-of-COVID-19-on-Higher-Education-A-Systematic-Literature-Review-of-Pedagogical.pdf": "P2-Important",
    "The-challenges-and-opportunities-of-online-learning-and-teaching-at-engineering-and-theoretical.pdf": "P2-Important",
    "Digital-Pedagogy.pdf": "P2-Important",
    "Digital-Project-Based-Learning-in-the-Higher-Education-Sector.pdf": "P2-Important",
    "Gamification-of-e-learning-in-higher-education-a-systematic-literature-review.pdf": "P2-Important",
    "Transformation-of-Higher-Education-in-the-Age-of-Society-5-0.pdf": "P2-Important",
    "Challenging-Transformation-for-Universities.pdf": "P2-Important",
    "Higher-education-policy-and-management-in-the-post-pandemic-era.pdf": "P2-Important",
    "admin,+Article+FILALI.pdf": "P2-Important",
    "1385-Article Text-2440-1-10-20260104.pdf": "P2-Important",
    "pp379-397V005IS10N002081YassineKhomsi_compressed.pdf": "P2-Important",
    "Article+Bouterraka+Salma+VF.pdf": "P2-Important",
    "7.SAADSOUFIANI.pdf": "P2-Important",
    "Communication SFSIC.pdf": "P2-Important",
    "UtilisationdesTICparlesenseignantsduniveausecondairedelaRégionAnalamanga_1695320256715 (2).pdf": "P2-Important",
    "Améliorer l’éducation scientifique à Madagascar grâce au numérique _ AFD - Agence Française de Développement.pdf": "P2-Important",
    "383719fre.pdf": "P2-Important",
    "TDR-AMI-35.pdf": "P2-Important",
    "Arrete-31122_2018-11-Decembre-2018-Autorisant-louverture-des-Etablissements-dEnseignement-Superieur-Prives-et-portant-ha-.pdf": "P2-Important",
    "PresentationLMD.pdf": "P2-Important",
    "RAPPORT INTERMEDIAIRE DETAIL.pdf": "P2-Important",
}

MANUAL: dict[str, dict[str, Any]] = {
    "PROJET-THESE-DOCTORAT-FLORENT-BEZARA-V6.0.pdf": {
        "type": "internal-document",
        "title": "Projet de thèse de doctorat : Gestion pédagogique et administrative face à la transformation numérique : cas de l'Université de Mahajanga",
        "author": [{"family": "Bezara", "given": "Roussel Florent"}],
        "issued": {"date-parts": [[2026]]},
        "priority": "Contexte interne",
        "cite_recommendation": "Ne pas citer dans la bibliographie scientifique ; utile comme document de cadrage interne.",
        "citable": False,
    },
    "MON-PRESENTATION-FLORENT-D1-2025-2026-EDGVM-FINALE.pptx": {
        "type": "internal-document",
        "title": "Présentation D1 du projet doctoral : Gestion pédagogique et administrative face à la transformation numérique",
        "author": [{"family": "Bezara", "given": "Roussel Florent"}],
        "issued": {"date-parts": [[2026]]},
        "priority": "Contexte interne",
        "cite_recommendation": "Ne pas citer ; utile pour comprendre le projet, la problématique et les hypothèses.",
        "citable": False,
    },
    "AUF-iRENALA-2014-02-14-MiseEnPlace-CPN-PGI-Cocktail-Madagascar.pdf": {
        "type": "report",
        "title": "Projet de déploiement du PGI Cocktail dans les établissements d'enseignement supérieur à Madagascar : mise en place du comité de pilotage national",
        "author": [{"literal": "AUF"}, {"literal": "iRENALA"}, {"literal": "MESupReS"}],
        "issued": {"date-parts": [[2014, 2, 14]]},
    },
    "10.-Enjeux-et-defis-de-lenseignement-superieur-a-Madagascar-1.pdf": {
        "type": "article-journal",
        "title": "Enjeux et défis de l'enseignement supérieur à Madagascar",
        "author": [
            {"family": "Rakotovao", "given": "Elie Anjarasoa"},
            {"family": "Ratsimbazafy", "given": "Ignace"},
            {"family": "Andriamanampisoanimaro", "given": "Jeans Fidelis"},
            {"family": "Ratendrimanana", "given": "Hasinjatovo"},
        ],
        "issued": {"date-parts": [[2024]]},
        "container-title": "Revue d'Études Sino-Africaines",
        "volume": "3",
        "issue": "3",
        "page": "133-145",
        "DOI": "10.56377/jsas.v3n3.3345",
    },
    "23-Art.-Bodo-RAMANGASON-pp.313-334.pdf": {
        "type": "article-journal",
        "title": "Gestion de l'implémentation des préceptes du système LMD dans un contexte complexe",
        "author": [{"family": "Ramangason", "given": "Bodo"}],
        "container-title": "Ziglôbitha",
    },
    "andriamparany-2008-les-campus-numeriques-francophones-de-lauf-et-lemergence-duniversites-ouvertes-au-sud.pdf": {
        "type": "article-journal",
        "title": "Les campus numériques francophones de l'AUF et l'émergence d'universités ouvertes au Sud : cas de Madagascar",
        "author": [
            {"family": "Andriamparany", "given": "Louis Marius"},
            {"family": "Rakotomalala", "given": "Ange Ninà"},
        ],
        "issued": {"date-parts": [[2008]]},
        "container-title": "Distances et savoirs",
        "volume": "6",
        "issue": "2",
        "page": "251-268",
        "DOI": "10.3166/ds.6.251-268",
    },
    "ripes-5694.pdf": {
        "type": "article-journal",
        "title": "Conceptions de l'enseignement et pratiques pédagogiques des enseignants dans l'enseignement supérieur, à Madagascar",
        "author": [
            {"family": "Rafanomezantsoa", "given": "Ny Rindralalaina"},
            {"family": "Frenay", "given": "Mariane"},
            {"family": "Colognesi", "given": "Stéphane"},
            {"family": "Parmentier", "given": "Philippe"},
            {"family": "Wertz", "given": "Vincent"},
        ],
        "issued": {"date-parts": [[2024]]},
        "container-title": "Revue internationale de pédagogie de l'enseignement supérieur",
        "volume": "40",
        "issue": "2",
        "DOI": "10.4000/130wx",
    },
    "Quelle_gestion_des_ressources_educatives_par_les_e.pdf": {
        "type": "article-journal",
        "title": "Quelle gestion des ressources éducatives par les enseignants de sciences ?",
        "author": [
            {"family": "Ratompomalala", "given": "Harinosy"},
            {"family": "Bruillard", "given": "Éric"},
        ],
        "issued": {"date-parts": [[2019]]},
        "container-title": "Questions Vives",
        "issue": "32",
    },
    "Transformation+digitae+et+enseignement+supérieur+au+Maroc.pdf": {
        "type": "article-journal",
        "title": "Transformation digitale et enseignement supérieur au Maroc : vers un modèle universitaire agile et de qualité",
        "author": [{"family": "Hamdani", "given": "Youssef"}],
        "issued": {"date-parts": [[2026]]},
        "container-title": "Revue Management des organisations et des territoires",
        "volume": "3",
        "issue": "1",
        "page": "36-52",
    },
    "La_gouvernance_universitaire_et_levoluti_IMPORTANT.pdf": {
        "type": "thesis",
        "title": "La gouvernance universitaire et l'évolution des usages du numérique : nouveaux enjeux pour l'Enseignement Supérieur et la Recherche français",
        "author": [{"family": "Mocquet", "given": "Bertrand"}],
        "issued": {"date-parts": [[2017]]},
        "publisher": "Université Bordeaux Montaigne",
    },
    "Design_organisationnel_du_numerique_univ.pdf": {
        "type": "paper-conference",
        "title": "Design organisationnel du numérique universitaire : schéma directeur du numérique et agilité organisationnelle",
        "author": [{"family": "Mocquet", "given": "Bertrand"}],
        "issued": {"date-parts": [[2015]]},
    },
    "Interaction-between-knowledge-management-intellectual-capital-and-innovation-in-higher-education.pdf": {
        "type": "article-journal",
        "title": "Interaction between knowledge management, intellectual capital and innovation in higher education institutions",
        "author": [
            {"family": "Ibarra-Cisneros", "given": "Manuel Alejandro"},
            {"family": "Hernández-Perlines", "given": "Felipe"},
            {"family": "Vela Reyna", "given": "Juan Benito"},
        ],
        "issued": {"date-parts": [[2023]]},
        "container-title": "Education and Information Technologies",
        "volume": "28",
        "page": "9685-9708",
        "DOI": "10.1007/s10639-022-11563-x",
    },
    "gunga2006.pdf": {
        "type": "article-journal",
        "title": "Facing the challenges of e-learning initiatives in African universities",
        "author": [
            {"family": "Gunga", "given": "Samson O."},
            {"family": "Ricketts", "given": "Ian W."},
        ],
        "issued": {"date-parts": [[2007]]},
        "container-title": "British Journal of Educational Technology",
        "volume": "38",
        "issue": "5",
        "page": "896-906",
        "DOI": "10.1111/j.1467-8535.2006.00677.x",
    },
    "aina2010.pdf": {
        "type": "article-journal",
        "title": "Beyond Reforms: The Politics of Higher Education Transformation in Africa",
        "author": [{"family": "Aina", "given": "Tade Akin"}],
        "issued": {"date-parts": [[2010]]},
        "container-title": "African Studies Review",
        "volume": "53",
        "issue": "1",
        "page": "21-40",
        "DOI": "10.1353/arw.0.0290",
    },
    "obanya1998.pdf": {
        "type": "article-journal",
        "title": "A three-pronged approach to transforming African universities: inherited knowledge, received knowledge and quartiary education",
        "author": [{"family": "Obanya", "given": "Pai"}],
        "issued": {"date-parts": [[1998]]},
        "container-title": "Futures",
        "volume": "30",
        "issue": "7",
        "page": "681-691",
        "DOI": "10.1016/S0016-3287(98)00075-5",
    },
    "dra_final_report_madagascar_vf_0.pdf": {
        "type": "report",
        "title": "Madagascar Digital Readiness Assessment : évaluation de la préparation numérique de Madagascar",
        "author": [{"literal": "PNUD"}],
        "issued": {"date-parts": [[2025]]},
    },
    "Digital-Pedagogy.pdf": {
        "type": "book",
        "title": "Digital Pedagogy: The Use of Digital Technologies in Contemporary Education",
        "author": [{"family": "Bećirović", "given": "Senad"}],
        "issued": {"date-parts": [[2023]]},
        "publisher": "Springer Nature Singapore",
        "DOI": "10.1007/978-981-99-0444-0",
    },
    "Higher-education-policy-and-management-in-the-post-pandemic-era.pdf": {
        "type": "article-journal",
        "title": "Higher education policy and management in the post-pandemic era",
        "author": [
            {"family": "Nguyen", "given": "Andy"},
            {"family": "Tran", "given": "Ly"},
            {"family": "Duong", "given": "Bich-Hang"},
        ],
        "issued": {"date-parts": [[2023]]},
        "container-title": "Policy Futures in Education",
        "DOI": "10.1177/14782103231158171",
    },
    "admin,+Article+FILALI.pdf": {
        "type": "article-journal",
        "title": "Digitalisation et performance globale de l'enseignement supérieur à l'ère de l'Education 4.0",
        "author": [
            {"family": "Idbenssi", "given": "Samia"},
            {"family": "Filali Allach", "given": "Mariam"},
        ],
    },
    "Article+Bouterraka+Salma+VF.pdf": {
        "type": "article-journal",
        "title": "Approches pédagogiques et innovation à l'ère du numérique : l'adoption des technologies émergentes dans l'enseignement supérieur par la génération Z",
        "author": [
            {"family": "Bouterraka", "given": "Salma"},
            {"family": "Zehaf", "given": "Ahmed"},
        ],
        "issued": {"date-parts": [[2025]]},
    },
    "The-challenges-and-opportunities-of-online-learning-and-teaching-at-engineering-and-theoretical.pdf": {
        "type": "article-journal",
        "title": "The challenges and opportunities of online learning and teaching at engineering and theoretical colleges during the pandemic",
        "author": [
            {"family": "Mushtaha", "given": "Emad"},
            {"family": "Abu Dabous", "given": "Saleh"},
            {"family": "Alsyouf", "given": "Imad"},
            {"family": "Ahmed", "given": "Asif"},
            {"family": "Abdraboh", "given": "Nouran Raafat"},
        ],
        "issued": {"date-parts": [[2022]]},
        "container-title": "Ain Shams Engineering Journal",
        "volume": "13",
        "issue": "6",
        "page": "101770",
        "DOI": "10.1016/j.asej.2022.101770",
    },
    "UtilisationdesTICparlesenseignantsduniveausecondairedelaRégionAnalamanga_1695320256715 (2).pdf": {
        "type": "article-journal",
        "title": "Utilisation des TIC par les enseignants du niveau secondaire de la Région Analamanga",
        "author": [
            {"family": "Tianarivelo", "given": ""},
            {"family": "Ramarosandratana", "given": "Andrianarimanana Jean Claude Omer"},
            {"family": "Rasoanaivo", "given": "Andriniaina Narindra"},
            {"family": "Tiana", "given": "Andriantsoa"},
            {"family": "Rakotomalala", "given": "Mirisoa"},
        ],
        "issued": {"date-parts": [[2023]]},
    },
    "vryzas.pdf": {
        "type": "article-journal",
        "title": "Technologie, culture et éducation",
        "author": [
            {"family": "Vryzas", "given": "Konstantinos"},
            {"family": "Tsitouridou", "given": "Melpomeni"},
        ],
        "issued": {"date-parts": [[2011]]},
        "container-title": "Synergies Sud-Est européen",
        "issue": "3",
        "page": "15-34",
    },
    "TdR-MissionPLaforgue.pdf": {
        "type": "report",
        "title": "Mission d'expertise-conseil : schéma directeur de développement des réseaux universitaires et des infrastructures numériques",
        "author": [{"literal": "MESupReS-DTIC"}, {"literal": "Projet MADES"}],
        "issued": {"date-parts": [[2011, 5, 16]]},
    },
    "MESUPRES_ANNUAIRE_STAT_2010-2011.pdf": {
        "type": "report",
        "title": "Annuaire statistique 2010-2011",
        "author": [{"literal": "MESUPRES"}],
        "issued": {"date-parts": [[2011]]},
    },
    "MESUPRES_INDICATEURS.pdf": {
        "type": "report",
        "title": "Indicateurs de l'enseignement supérieur et de la recherche scientifique",
        "author": [{"literal": "MESUPRES"}],
    },
    "MESUPRES_en_chiffres_MAJ.pdf": {
        "type": "report",
        "title": "L'enseignement supérieur et la recherche scientifique en chiffres",
        "author": [{"literal": "MESUPRES"}],
    },
}

BAD_METADATA_TITLES = {
    "",
    "Microsoft Word - Cours Partie 1 - Digitalisation de l’enseignement",
    "Microsoft Word - ISDM_NEDEP_presentation_v4.doc",
    "Microsoft Word - 2018-049 Innovations pédagogiques numériques.docx",
    "MJ DEVOIR 10",
    "PowerPoint Presentation",
    "Open Access proceedings Journal of Physics: Conference series",
    "533561_1_En_Print.indd",
    "492050_1_En_Print.indd",
    "Diapositive 1",
}

BAD_AUTHORS = {
    "",
    "USER",
    "Dell Notebook",
    "Administrateur",
    "Utilisateur Microsoft Office",
    "George Evans",
    "0014813",
    "0016103",
    "ffauquet",
    "KenGi",
    "rama",
    "stat",
    "rals",
    "Un-named",
}


@dataclass
class Record:
    path: Path
    rel_path: str
    name: str
    size: int
    sha256: str
    mime: str
    pages: int | None = None
    text_sample: str = ""
    doi: str | None = None
    title: str | None = None
    authors: list[dict[str, str]] = field(default_factory=list)
    year: int | None = None
    type: str = "document"
    container_title: str | None = None
    volume: str | None = None
    issue: str | None = None
    page: str | None = None
    url: str | None = None
    publisher: str | None = None
    priority: str = "P3-Secondaire"
    thesis_use: str = ""
    cite_recommendation: str = ""
    citable: bool = True
    duplicate_of: str | None = None
    metadata_status: str = "machine-extracted"
    notes: list[str] = field(default_factory=list)
    bib_key: str | None = None


def run(cmd: list[str], timeout: int = 15) -> str:
    try:
        result = subprocess.run(
            cmd,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            timeout=timeout,
            text=True,
        )
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return ""
    return result.stdout or ""


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text or "")
    return text.strip()


def pdf_info(path: Path) -> dict[str, str]:
    out = run(["pdfinfo", str(path)])
    info: dict[str, str] = {}
    for line in out.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            info[k.strip()] = v.strip()
    return info


def pdf_text(path: Path, pages: int = 4) -> str:
    return run(["pdftotext", "-f", "1", "-l", str(pages), str(path), "-"], timeout=20)


def pptx_text(path: Path) -> str:
    parts: list[str] = []
    try:
        with zipfile.ZipFile(path) as z:
            slides = [
                n
                for n in z.namelist()
                if n.startswith("ppt/slides/slide") and n.endswith(".xml")
            ]
            slides.sort(
                key=lambda n: int(re.search(r"slide(\d+)\.xml", n).group(1))  # type: ignore[union-attr]
            )
            for n in slides:
                s = z.read(n).decode("utf-8", errors="ignore")
                parts.extend(re.findall(r"<a:t>(.*?)</a:t>", s))
    except Exception:
        return ""
    return clean_text(" ".join(parts))


def find_doi(text: str, name: str) -> str | None:
    if name.startswith("10.") and "@" in name:
        candidate = name.rsplit(".", 1)[0].replace("@", "/")
        if re.match(r"10\.\d{4,9}/", candidate):
            return candidate.lower()
    match = re.search(r"(10\.\d{4,9}/[-._;()/:A-Z0-9]+)", text or "", re.I)
    if not match:
        return None
    doi = match.group(1)
    doi = re.sub(r"[\s<>\]\[,;.)]+$", "", doi)
    doi = doi.replace("\\", "")
    return doi.lower()


def crossref_lookup(doi: str, enabled: bool) -> dict[str, Any] | None:
    if not enabled:
        return None
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "theses-recent-ref-import/1.0 (mailto:local@example.invalid)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("message")
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def date_year(value: Any) -> int | None:
    if isinstance(value, dict):
        parts = value.get("date-parts")
        if parts and parts[0] and parts[0][0]:
            try:
                return int(parts[0][0])
            except (TypeError, ValueError):
                return None
    return None


def title_from_text(text: str) -> str | None:
    lines = [clean_text(x) for x in (text or "").splitlines()]
    lines = [x for x in lines if x and len(x) > 5]
    skip = (
        "to cite",
        "submitted on",
        "hal id",
        "copyright",
        "issn",
        "doi:",
        "received:",
        "published",
        "contents lists",
        "journal homepage",
        "abstract",
        "résumé",
        "remerciements",
        "liste des",
    )
    candidates = [x for x in lines[:30] if not x.lower().startswith(skip)]
    for line in candidates:
        if 20 <= len(line) <= 180:
            return line
    return candidates[0] if candidates else None


def extract_authors_from_crossref(msg: dict[str, Any]) -> list[dict[str, str]]:
    authors: list[dict[str, str]] = []
    for a in msg.get("author", [])[:12]:
        family = clean_text(a.get("family", ""))
        given = clean_text(a.get("given", ""))
        if family or given:
            authors.append({"family": family, "given": given})
    return authors


def normalize_title(title: str | None) -> str:
    if not title:
        return ""
    title = re.sub(r"[{}\\]", "", title)
    title = title.lower()
    title = re.sub(r"[^a-z0-9àâäéèêëîïôöùûüçñ]+", " ", title)
    return re.sub(r"\s+", " ", title).strip()


def existing_refs() -> tuple[set[str], set[str], set[str]]:
    bib_text = BIB_PATH.read_text(encoding="utf-8") if BIB_PATH.exists() else ""
    if IMPORT_SOURCE in bib_text:
        bib_text = remove_old_bib_section(bib_text)
    json_data: list[dict[str, Any]] = []
    if JSON_PATH.exists():
        json_data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    json_data = [item for item in json_data if item.get("source") != IMPORT_SOURCE]

    keys = set(re.findall(r"@\w+\{([^,\s]+),", bib_text))
    dois = {m.lower() for m in re.findall(r"doi\s*=\s*[{'\"]([^}'\"]+)", bib_text, re.I)}
    titles: set[str] = set()
    for m in re.finditer(r"title\s*=\s*\{(.+?)\},", bib_text, re.I | re.S):
        titles.add(normalize_title(m.group(1)))
    for item in json_data:
        if item.get("DOI"):
            dois.add(str(item["DOI"]).lower())
        if item.get("title"):
            titles.add(normalize_title(str(item["title"])))
    return keys, dois, {t for t in titles if t}


def slug(value: str, max_len: int = 38) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    value = value.lower()
    value = re.sub(r"[^\w\s-]", " ", value, flags=re.UNICODE)
    value = re.sub(r"\s+", "_", value).strip("_")
    value = re.sub(r"_+", "_", value)
    return value[:max_len].strip("_") or "source"


def author_slug(authors: list[dict[str, str]], fallback: str) -> str:
    if authors:
        first = authors[0]
        name = first.get("family") or first.get("literal") or first.get("given") or fallback
        return slug(name, 18)
    return slug(fallback, 18)


def choose_key(record: Record, existing_keys: set[str]) -> str:
    year = record.year or "nodate"
    title_part = slug(record.title or record.name, 28)
    base = f"{author_slug(record.authors, record.name)}_{title_part}_{year}"
    key = base
    i = 2
    while key in existing_keys:
        key = f"{base}_{i}"
        i += 1
    existing_keys.add(key)
    return key


def csl_type_to_bib_type(type_: str) -> str:
    return {
        "article-journal": "article",
        "journal-article": "article",
        "book": "book",
        "book-chapter": "incollection",
        "chapter": "incollection",
        "proceedings-article": "inproceedings",
        "paper-conference": "inproceedings",
        "report": "techreport",
        "thesis": "phdthesis",
        "internal-document": "misc",
        "webpage": "misc",
        "document": "misc",
    }.get(type_, "misc")


def bib_value(value: Any) -> str:
    s = clean_text(str(value))
    s = s.replace("{", "").replace("}", "")
    return s


def bib_author(authors: list[dict[str, str]]) -> str | None:
    if not authors:
        return None
    parts = []
    for a in authors:
        if a.get("literal"):
            parts.append("{" + bib_value(a["literal"]) + "}")
        else:
            family = bib_value(a.get("family", ""))
            given = bib_value(a.get("given", ""))
            if family and given:
                parts.append(f"{family}, {given}")
            elif family:
                parts.append(family)
            elif given:
                parts.append(given)
    return " and ".join(parts) if parts else None


def mime_for_bib(record: Record) -> str:
    if record.name.lower().endswith(".pdf"):
        return "application/pdf"
    if record.name.lower().endswith(".pptx"):
        return "application/vnd.openxmlformats-officedocument.presentationml.presentation"
    if record.name.lower().endswith(".html"):
        return "text/html"
    return record.mime or "application/octet-stream"


def bib_file_path(record: Record) -> str:
    path = record.path
    if path.is_relative_to(ROOT / "references" / "recentes_ref"):
        path_part = "../recentes_ref/" + str(path.relative_to(ROOT / "references" / "recentes_ref"))
    else:
        path_part = rel(path)
    return f"PDF:{path_part}:{mime_for_bib(record)}"


def bib_entry(record: Record) -> str:
    entry_type = csl_type_to_bib_type(record.type)
    fields: list[tuple[str, Any]] = []
    fields.append(("title", record.title or record.name))
    author = bib_author(record.authors)
    if author:
        fields.append(("author", author))
    if record.year:
        fields.append(("year", record.year))
    if record.container_title and entry_type == "article":
        fields.append(("journal", record.container_title))
    elif record.container_title:
        fields.append(("booktitle", record.container_title))
    if record.volume:
        fields.append(("volume", record.volume))
    if record.issue:
        fields.append(("number", record.issue))
    if record.page:
        fields.append(("pages", record.page))
    if record.publisher:
        fields.append(("publisher", record.publisher))
    if record.doi:
        fields.append(("doi", record.doi))
    if record.url:
        fields.append(("url", record.url))
    fields.append(("language", "fr" if re.search(r"[éèàçù]", record.title or "", re.I) else "en"))
    fields.append(("keywords", f"recentes_ref, {record.priority}, {record.cite_recommendation or 'à vérifier'}"))
    fields.append(("note", f"Import automatique {IMPORT_SOURCE}; statut métadonnées: {record.metadata_status}; usage thèse: {record.thesis_use or record.cite_recommendation or 'à vérifier'}"))
    fields.append(("file", bib_file_path(record)))

    out = [f"@{entry_type}{{{record.bib_key},"]
    for k, v in fields:
        if not v:
            continue
        out.append(f"\t{k} = {{{bib_value(v)}}},")
    out.append("}\n")
    return "\n".join(out)


def record_to_csl(record: Record) -> dict[str, Any]:
    item: dict[str, Any] = {
        "id": f"local:{IMPORT_SOURCE}:{record.sha256[:16]}",
        "type": record.type,
        "source": IMPORT_SOURCE,
        "title": record.title or record.name,
        "author": record.authors,
        "file": record.rel_path,
        "local-path": str(record.path),
        "mime": record.mime,
        "sha256": record.sha256,
        "bibliographic-status": record.metadata_status,
        "priority": record.priority,
        "cite-recommendation": record.cite_recommendation,
        "thesis-use": record.thesis_use,
        "citable": record.citable,
    }
    if record.year:
        item["issued"] = {"date-parts": [[record.year]]}
    if record.doi:
        item["DOI"] = record.doi
    if record.container_title:
        item["container-title"] = record.container_title
    if record.volume:
        item["volume"] = record.volume
    if record.issue:
        item["issue"] = record.issue
    if record.page:
        item["page"] = record.page
    if record.url:
        item["URL"] = record.url
    if record.publisher:
        item["publisher"] = record.publisher
    if record.pages:
        item["number-of-pages"] = str(record.pages)
    if record.duplicate_of:
        item["duplicate-of"] = record.duplicate_of
    if record.bib_key:
        item["citation-key"] = record.bib_key
    if record.text_sample:
        item["abstract"] = record.text_sample[:1200]
    if record.notes:
        item["note"] = "; ".join(record.notes)
    return item


def crossref_to_record(record: Record, msg: dict[str, Any]) -> None:
    titles = msg.get("title") or []
    if titles and not record.title:
        record.title = clean_text(titles[0])
    record.authors = extract_authors_from_crossref(msg) or record.authors
    record.year = (
        date_year(msg.get("published-print"))
        or date_year(msg.get("published-online"))
        or date_year(msg.get("published"))
        or record.year
    )
    record.container_title = (msg.get("container-title") or [record.container_title])[0]
    record.volume = msg.get("volume") or record.volume
    record.issue = msg.get("issue") or record.issue
    record.page = msg.get("page") or record.page
    record.publisher = msg.get("publisher") or record.publisher
    record.url = msg.get("URL") or record.url
    cross_type = msg.get("type")
    record.type = {
        "journal-article": "article-journal",
        "book-chapter": "chapter",
        "book": "book",
        "proceedings-article": "paper-conference",
    }.get(cross_type, record.type)
    record.metadata_status = "doi-verified-crossref"


def year_from_text(text: str) -> int | None:
    years = [int(y) for y in re.findall(r"\b(19[8-9]\d|20[0-2]\d)\b", text or "")]
    if not years:
        return None
    # Prefer plausible publication years over access/download timestamps.
    counts: dict[int, int] = {}
    for y in years:
        counts[y] = counts.get(y, 0) + 1
    return sorted(counts.items(), key=lambda x: (-x[1], x[0]))[0][0]


def apply_manual(record: Record) -> None:
    data = MANUAL.get(record.name)
    if not data:
        return
    record.type = data.get("type", record.type)
    record.title = data.get("title", record.title)
    record.authors = data.get("author", record.authors)
    record.year = date_year(data.get("issued")) or record.year
    record.doi = data.get("DOI", record.doi)
    record.container_title = data.get("container-title", record.container_title)
    record.volume = data.get("volume", record.volume)
    record.issue = data.get("issue", record.issue)
    record.page = data.get("page", record.page)
    record.publisher = data.get("publisher", record.publisher)
    record.url = data.get("URL", record.url)
    record.priority = data.get("priority", record.priority)
    record.cite_recommendation = data.get("cite_recommendation", record.cite_recommendation)
    record.citable = data.get("citable", record.citable)
    record.metadata_status = "manual-reviewed"


def classify(record: Record) -> None:
    if record.name in PRIORITY:
        record.priority = PRIORITY[record.name]
    if record.name in NON_CITABLE_NAMES or record.name in EXACT_DUPLICATE_NAMES:
        record.citable = False
    if record.name in EXACT_DUPLICATE_NAMES:
        record.duplicate_of = EXACT_DUPLICATE_NAMES[record.name]
        record.cite_recommendation = "Doublon exact ; ne pas citer."
    elif not record.citable:
        record.cite_recommendation = record.cite_recommendation or "Document de travail ou contexte interne ; ne pas citer."
    elif record.priority.startswith("P1"):
        record.cite_recommendation = "Intégration recommandée dans la thèse."
    elif record.priority.startswith("P2"):
        record.cite_recommendation = "Usage ciblé recommandé."
    else:
        record.cite_recommendation = "Source secondaire ; citer seulement si nécessaire."

    name_lower = record.name.lower()
    if "madagascar" in name_lower or "mesupres" in name_lower or "mahajanga" in name_lower:
        record.thesis_use = "Contexte Madagascar / terrain / politique universitaire."
    elif "gouvernance" in name_lower or "barriers" in name_lower or "digital-transformation" in name_lower:
        record.thesis_use = "État de l'art, concepts, gouvernance et discussion."
    elif "pedagogy" in name_lower or "pédagog" in name_lower or "enseignement" in name_lower:
        record.thesis_use = "Pédagogie numérique, compétences et pratiques enseignantes."
    else:
        record.thesis_use = "À positionner selon le besoin argumentatif."


def build_record(path: Path, crossref: bool) -> Record:
    mime = mimetypes.guess_type(path.name)[0] or ""
    record = Record(
        path=path,
        rel_path=rel(path),
        name=path.name,
        size=path.stat().st_size,
        sha256=sha256(path),
        mime=mime,
    )

    if path.suffix.lower() == ".pdf" or path.name.endswith(".crdownload-ZOE44p"):
        info = pdf_info(path)
        if info.get("Pages", "").isdigit():
            record.pages = int(info["Pages"])
        title = clean_text(info.get("Title", ""))
        if title not in BAD_METADATA_TITLES:
            record.title = title
        author = clean_text(info.get("Author", ""))
        if author and author not in BAD_AUTHORS:
            record.authors = [{"literal": author}]
        text = pdf_text(path)
        record.text_sample = clean_text(text)[:2000]
        record.doi = find_doi(text, record.name)
        if not record.title:
            record.title = title_from_text(text)
        record.year = year_from_text(text)
        record.type = "article-journal" if record.doi else "document"
    elif path.suffix.lower() == ".pptx":
        text = pptx_text(path)
        record.text_sample = text[:2000]
        record.title = title_from_text(text) or path.stem.replace("-", " ")
        record.year = 2026
        record.type = "internal-document"
    elif path.suffix.lower() == ".html":
        text = path.read_text(encoding="utf-8", errors="ignore")
        record.text_sample = clean_text(re.sub(r"<[^>]+>", " ", text))[:2000]
        title_match = re.search(r"<title>(.*?)</title>", text, re.I | re.S)
        record.title = clean_text(title_match.group(1)) if title_match else path.name
        record.type = "webpage"
    else:
        text = path.read_text(encoding="utf-8", errors="ignore") if path.is_file() else ""
        record.text_sample = clean_text(text)[:2000]
        record.title = title_from_text(text) or path.name
        record.type = "document"

    if record.doi:
        msg = crossref_lookup(record.doi, crossref)
        if msg:
            crossref_to_record(record, msg)
        else:
            record.notes.append("DOI détecté localement, non vérifié via Crossref.")

    apply_manual(record)
    classify(record)
    if not record.title:
        record.title = record.name
    return record


def copy_context_docs() -> list[Path]:
    CONTEXT_DIR.mkdir(parents=True, exist_ok=True)
    copied: list[Path] = []
    for src, dest_name, _label in EXTERNAL_CONTEXT_DOCS:
        if not src.exists():
            continue
        dest = CONTEXT_DIR / dest_name
        if not dest.exists() or sha256(src) != sha256(dest):
            shutil.copy2(src, dest)
        copied.append(dest)
    return copied


def collect_files(include_context: bool) -> list[Path]:
    if include_context:
        copy_context_docs()
    files = [p for p in RECENT_DIR.rglob("*") if p.is_file()]
    ignored = {INDEX_PATH.resolve(), REPORT_PATH.resolve()}
    return sorted([p for p in files if p.resolve() not in ignored], key=lambda p: str(p).lower())


def remove_old_bib_section(text: str) -> str:
    pattern = re.compile(re.escape(BIB_BEGIN) + r".*?" + re.escape(BIB_END) + r"\n?", re.S)
    return pattern.sub("", text).rstrip() + "\n"


def write_bib(records: list[Record]) -> None:
    original = BIB_PATH.read_text(encoding="utf-8") if BIB_PATH.exists() else ""
    base = remove_old_bib_section(original)
    entries = [bib_entry(r) for r in records if r.citable and not r.duplicate_of and r.bib_key]
    section = "\n" + BIB_BEGIN + "\n" + "\n".join(entries) + BIB_END + "\n"
    BIB_PATH.write_text(base + section, encoding="utf-8")


def write_json(records: list[Record]) -> None:
    data: list[dict[str, Any]] = []
    if JSON_PATH.exists():
        data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    data = [item for item in data if item.get("source") != IMPORT_SOURCE]
    data.extend(record_to_csl(r) for r in records if r.citable and not r.duplicate_of and r.bib_key)
    JSON_PATH.write_text(json.dumps(data, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")


def write_index(records: list[Record]) -> None:
    payload = {
        "source": IMPORT_SOURCE,
        "generated_at": "2026-04-30",
        "recentes_ref_dir": str(RECENT_DIR),
        "bib_target": str(BIB_PATH),
        "json_target": str(JSON_PATH),
        "records": [record_to_csl(r) for r in records],
    }
    INDEX_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")


def write_report(records: list[Record], added: list[Record], duplicates: list[Record], skipped: list[Record]) -> None:
    lines = [
        "# Import BibTeX/JSON des références récentes",
        "",
        "Date : 2026-04-30",
        "",
        "## Résumé",
        "",
        f"- Fichiers indexés : {len(records)}",
        f"- Entrées ajoutées au BibTeX/JSON principal : {len(added)}",
        f"- Doublons bibliographiques détectés : {len(duplicates)}",
        f"- Documents non citables ou de contexte : {len(skipped)}",
        f"- Index complet pour agent IA : `{rel(INDEX_PATH)}`",
        f"- BibTeX cible : `{rel(BIB_PATH)}`",
        f"- JSON cible : `{rel(JSON_PATH)}`",
        "",
        "## Documents Partagés",
        "",
        "- `PROJET-THESE-DOCTORAT-FLORENT-BEZARA-V6.0.pdf` : utile comme cadrage interne du projet doctoral, mais à ne pas citer comme source scientifique dans la thèse.",
        "- `MON-PRESENTATION-FLORENT-D1-2025-2026-EDGVM-FINALE.pptx` : utile pour comprendre la problématique, les questions et les hypothèses ; ne pas intégrer dans la bibliographie académique.",
        "",
        "## Entrées Ajoutées",
        "",
    ]
    if added:
        lines.append("| Clé BibTeX | Priorité | Titre | Fichier |")
        lines.append("|---|---|---|---|")
        for r in added:
            lines.append(f"| `{r.bib_key}` | {r.priority} | {r.title} | `{r.rel_path}` |")
    else:
        lines.append("Aucune nouvelle entrée citable ajoutée.")

    lines.extend(["", "## Doublons Ou Déjà Présents", ""])
    if duplicates:
        lines.append("| Fichier | DOI/Titre | Raison |")
        lines.append("|---|---|---|")
        for r in duplicates:
            reason = r.duplicate_of or "DOI ou titre déjà présent"
            lines.append(f"| `{r.rel_path}` | {r.doi or r.title} | {reason} |")
    else:
        lines.append("Aucun doublon détecté.")

    lines.extend(["", "## Non Citables / Contexte", ""])
    if skipped:
        lines.append("| Fichier | Statut | Raison |")
        lines.append("|---|---|---|")
        for r in skipped:
            lines.append(f"| `{r.rel_path}` | {r.priority} | {r.cite_recommendation} |")
    else:
        lines.append("Aucun document non citable.")

    lines.extend([
        "",
        "## Notes De Méthode",
        "",
        "- Les entrées ajoutées sont regroupées dans `references/references_with_files_bib/references.bib` entre les marqueurs d'import.",
        "- `references/recentes_ref_index.json` contient tous les fichiers, y compris les documents non citables et les doublons, afin qu'un agent IA puisse comprendre l'ensemble de la mise à jour.",
        "- Les métadonnées marquées `machine-extracted` doivent être vérifiées avant citation forte dans un chapitre.",
    ])
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="write BibTeX/JSON/report files")
    parser.add_argument("--no-crossref", action="store_true", help="do not query Crossref for DOI metadata")
    parser.add_argument("--no-context-copy", action="store_true", help="do not copy external context docs into recentes_ref")
    args = parser.parse_args()

    files = collect_files(include_context=not args.no_context_copy)
    existing_keys, existing_dois, existing_titles = existing_refs()

    records: list[Record] = []
    for i, path in enumerate(files, 1):
        record = build_record(path, crossref=not args.no_crossref)
        norm_title = normalize_title(record.title)
        if record.citable and record.doi and record.doi.lower() in existing_dois:
            record.duplicate_of = record.doi.lower()
            record.notes.append("DOI déjà présent dans la bibliographie.")
        elif record.citable and norm_title and norm_title in existing_titles:
            record.duplicate_of = norm_title
            record.notes.append("Titre déjà présent dans la bibliographie.")
        if record.citable and not record.duplicate_of:
            record.bib_key = choose_key(record, existing_keys)
            if record.doi:
                existing_dois.add(record.doi.lower())
            if norm_title:
                existing_titles.add(norm_title)
        records.append(record)
        if i % 15 == 0:
            time.sleep(0.1)

    added = [r for r in records if r.citable and not r.duplicate_of and r.bib_key]
    duplicates = [r for r in records if r.duplicate_of]
    skipped = [r for r in records if not r.citable and not r.duplicate_of]

    if args.apply:
        write_bib(added)
        write_json(added)
        write_index(records)
        write_report(records, added, duplicates, skipped)

    print(json.dumps({
        "files_indexed": len(records),
        "added": len(added),
        "duplicates": len(duplicates),
        "skipped_non_citable": len(skipped),
        "bib_target": rel(BIB_PATH),
        "json_target": rel(JSON_PATH),
        "index": rel(INDEX_PATH),
        "report": rel(REPORT_PATH),
        "applied": args.apply,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
