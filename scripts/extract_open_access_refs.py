#!/usr/bin/env python3
"""extract_open_access_refs.py

Parcourt `bibliography/references.bib` et liste les references qui declarent un DOI, une
URL, un identifiant HAL ou arXiv, ou pointent vers un domaine connu d'acces
ouvert (OpenEdition, DOAJ, theses.fr, Erudit, etc.). Produit le rapport
`reports/analyses/open_access_sources_to_check.md`.

Aucun telechargement automatique. Toute verification de statut open access
doit etre faite manuellement (Unpaywall, OpenAlex, CORE).

Usage:
    python3 scripts/extract_open_access_refs.py
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIB_PATH = ROOT / "bibliography" / "references.bib"
OUTPUT = ROOT / "reports" / "analyses" / "open_access_sources_to_check.md"

OPEN_ACCESS_DOMAINS = {
    "hal.science": "HAL",
    "hal.archives-ouvertes.fr": "HAL",
    "halshs.archives-ouvertes.fr": "HAL SHS",
    "shs.hal.science": "HAL SHS",
    "hal.inria.fr": "HAL (Inria)",
    "arxiv.org": "arXiv",
    "openedition.org": "OpenEdition",
    "journals.openedition.org": "OpenEdition Journals",
    "books.openedition.org": "OpenEdition Books",
    "doaj.org": "DOAJ",
    "erudit.org": "Érudit (libre accès)",
    "isidore.science": "Isidore (Huma-Num)",
    "theses.fr": "theses.fr",
    "tel.archives-ouvertes.fr": "TEL (thèses en ligne)",
    "core.ac.uk": "CORE",
    "ssrn.com": "SSRN",
    "researchgate.net": "ResearchGate (vérifier droits)",
    "academia.edu": "Academia (vérifier droits)",
    "auf.org": "AUF",
    "unesco.org": "UNESCO",
    "europa.eu": "Documents européens",
    "gouv.fr": "Document gouvernemental français",
    "univ-mahajanga.mg": "UMG (institutionnel)",
    "univ-antananarivo.mg": "UA (institutionnel)",
    "cairn.info": "Cairn (vérifier accès institutionnel)",
    "doi.org": "DOI (vérifier accès)",
    "persee.fr": "Persée",
    "openaccess": "Open Access (explicite)",
}


def parse_bibtex(text: str) -> list[dict]:
    """Parse simple de fichiers BibTeX (suffisant pour notre besoin)."""
    entries: list[dict] = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] != "@":
            j = text.find("@", i + 1)
            if j == -1:
                break
            i = j
            continue
        m = re.match(r"@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,", text[i:])
        if not m:
            i += 1
            continue
        kind = m.group(1).lower()
        key = m.group(2)
        i += m.end()
        depth = 1
        start = i
        while i < n and depth > 0:
            c = text[i]
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            i += 1
        body = text[start: i - 1]
        fields = _parse_fields(body)
        fields["__type__"] = kind
        fields["__key__"] = key
        entries.append(fields)
    return entries


def _parse_fields(body: str) -> dict:
    fields: dict = {}
    i = 0
    n = len(body)
    while i < n:
        while i < n and body[i] in " \t\r\n,":
            i += 1
        if i >= n:
            break
        m = re.match(r"([A-Za-z][A-Za-z0-9_-]*)\s*=\s*", body[i:])
        if not m:
            break
        name = m.group(1).lower()
        i += m.end()
        if i >= n:
            break
        c = body[i]
        if c == "{":
            depth = 1
            start = i + 1
            i += 1
            while i < n and depth > 0:
                if body[i] == "{":
                    depth += 1
                elif body[i] == "}":
                    depth -= 1
                if depth > 0:
                    i += 1
            value = body[start:i]
            i += 1
        elif c == '"':
            start = i + 1
            i += 1
            while i < n and body[i] != '"':
                if body[i] == "\\" and i + 1 < n:
                    i += 2
                    continue
                i += 1
            value = body[start:i]
            i += 1
        else:
            m2 = re.match(r"[^\s,}]+", body[i:])
            value = m2.group(0) if m2 else ""
            i += len(value)
        value = re.sub(r"\s+", " ", value).strip()
        fields[name] = value
    return fields


def short_title(entry: dict) -> str:
    raw = entry.get("title", "") or entry.get("shorttitle", "")
    raw = re.sub(r"[{}]", "", raw)
    raw = re.sub(r"\s+", " ", raw).strip()
    return raw[:90] + ("…" if len(raw) > 90 else "")


def detect_links(entry: dict) -> tuple[list[str], list[str]]:
    """Retourne (liste_urls, labels)."""
    urls: list[str] = []
    labels: set[str] = set()
    for field in ("url", "howpublished", "note", "annote", "abstract"):
        val = entry.get(field, "")
        for u in re.findall(r"https?://[^\s\}\"',]+", val):
            urls.append(u.rstrip(".,;"))
    doi = entry.get("doi", "").strip()
    if doi:
        doi_clean = doi.replace("https://doi.org/", "").strip()
        if doi_clean and not doi_clean.startswith("http"):
            urls.append(f"https://doi.org/{doi_clean}")
            labels.add("DOI")
        else:
            urls.append(doi_clean)
            labels.add("DOI")
    hal_id = entry.get("hal_id", "") or entry.get("hal-id", "")
    if hal_id:
        labels.add(f"HAL ({hal_id.strip()})")
    eprint = entry.get("eprint", "")
    eprinttype = entry.get("eprinttype", "").lower()
    if eprint:
        if "arxiv" in eprinttype or re.match(r"\d{4}\.\d{4,5}", eprint):
            labels.add(f"arXiv ({eprint.strip()})")
            urls.append(f"https://arxiv.org/abs/{eprint.strip()}")
        else:
            labels.add(f"{eprinttype or 'eprint'} ({eprint.strip()})")
    seen = set()
    uniq_urls: list[str] = []
    for u in urls:
        if u not in seen:
            uniq_urls.append(u)
            seen.add(u)
    for u in uniq_urls:
        low = u.lower()
        for dom, lab in OPEN_ACCESS_DOMAINS.items():
            if dom in low:
                labels.add(lab)
                break
    return uniq_urls, sorted(labels)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-closed", type=int, default=200,
        help="Nombre max d'entrees fermees listees dans le rapport (defaut: 200).",
    )
    args = parser.parse_args()

    if not BIB_PATH.exists():
        print(f"Bibliographie introuvable : {BIB_PATH}")
        return
    text = BIB_PATH.read_text(encoding="utf-8")
    entries = parse_bibtex(text)
    print(f"Entrees BibTeX parsees : {len(entries)}")

    open_refs: list[tuple[dict, list[str], list[str]]] = []
    closed_refs: list[dict] = []
    for e in entries:
        urls, labels = detect_links(e)
        if urls or labels:
            open_refs.append((e, urls, labels))
        else:
            closed_refs.append(e)

    OUTPUT.parent.mkdir(exist_ok=True)
    lines: list[str] = []
    lines.append("# Sources open access ou ouvertes à vérifier manuellement")
    lines.append("")
    lines.append(
        "Liste des références de `bibliography/references.bib` déclarant un DOI, une URL, un "
        "identifiant HAL/arXiv, ou pointant vers un domaine d'accès ouvert connu "
        "(OpenEdition, DOAJ, theses.fr, Érudit, etc.). Le statut open access "
        "n'est pas garanti par la simple présence d'un lien et doit être confirmé "
        "manuellement avant tout téléchargement, par exemple via "
        "[Unpaywall](https://unpaywall.org), [OpenAlex](https://openalex.org), "
        "[CORE](https://core.ac.uk) ou [DOAJ](https://doaj.org)."
    )
    lines.append("")
    lines.append(
        "Aucun téléchargement automatique n'est effectué. **Ne pas utiliser "
        "Sci-Hub, LibGen ni aucun service contournant le droit d'auteur.**"
    )
    lines.append("")
    lines.append("## Synthèse")
    lines.append("")
    lines.append(f"- Références totales analysées : **{len(entries)}**")
    lines.append(f"- Avec DOI / URL / identifiant ouvert : **{len(open_refs)}**")
    lines.append(f"- Sans lien direct : **{len(closed_refs)}**")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Références avec lien vérifiable")
    lines.append("")
    lines.append("| Clé | Type | Année | Titre court | Sources détectées | Lien principal |")
    lines.append("|:----|:-----|:-----:|:------------|:------------------|:---------------|")
    for e, urls, labels in sorted(open_refs, key=lambda x: x[0]["__key__"]):
        key = e["__key__"]
        kind = e["__type__"]
        year = e.get("year", "").strip().strip("{}")
        title = short_title(e)
        labels_txt = "; ".join(labels) if labels else "URL"
        url = urls[0] if urls else ""
        link = f"[ouvrir]({url})" if url else "—"
        lines.append(
            f"| `{key}` | {kind} | {year} | {title} | {labels_txt} | {link} |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Procédure de vérification recommandée")
    lines.append("")
    lines.append(
        "Pour chaque référence listée :"
    )
    lines.append("")
    lines.append(
        "1. Ouvrir le lien dans un navigateur et confirmer que l'accès est libre "
        "et conforme au droit d'auteur."
    )
    lines.append(
        "2. Si le PDF est librement diffusé par l'auteur, l'éditeur ou un dépôt "
        "institutionnel, le télécharger manuellement dans `data_private/refs_pdf/` "
        "(hors Git) pour consultation locale."
    )
    lines.append(
        "3. Pour les références sans lien direct, interroger manuellement "
        "[Unpaywall](https://unpaywall.org), [OpenAlex](https://openalex.org) "
        "ou [CORE](https://core.ac.uk) avec le titre exact ou le DOI."
    )
    lines.append(
        "4. Documenter les sources confirmées en accès libre dans "
        "`references/new-sources-pdf/analyse-sources.md` si pertinent."
    )
    lines.append(
        "5. **Ne jamais** utiliser Sci-Hub, LibGen, Anna's Archive ou tout autre "
        "service qui contourne le droit d'auteur."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"## Références sans lien direct ({len(closed_refs)})")
    lines.append("")
    lines.append(
        "Ces entrées ne déclarent ni DOI ni URL exploitable. Procéder par "
        "recherche manuelle (titre exact entre guillemets) sur Google Scholar, "
        "OpenAlex, Unpaywall ou via la bibliothèque universitaire."
    )
    lines.append("")
    lines.append("| Clé | Type | Année | Titre court |")
    lines.append("|:----|:-----|:-----:|:------------|")
    shown = sorted(closed_refs, key=lambda x: x["__key__"])[: args.max_closed]
    for e in shown:
        key = e["__key__"]
        kind = e["__type__"]
        year = e.get("year", "").strip().strip("{}")
        title = short_title(e)
        lines.append(f"| `{key}` | {kind} | {year} | {title} |")
    if len(closed_refs) > args.max_closed:
        lines.append("")
        lines.append(
            f"_(et {len(closed_refs) - args.max_closed} autres références "
            "sans lien direct, voir `bibliography/references.bib`)_"
        )

    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    rel = OUTPUT.relative_to(ROOT)
    print(f"Rapport ecrit : {rel}")
    print(f"Open access / lien direct : {len(open_refs)}")
    print(f"Sans lien : {len(closed_refs)}")


if __name__ == "__main__":
    main()
