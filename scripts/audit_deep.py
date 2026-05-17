#!/usr/bin/env python3
"""audit_deep.py — Détection IA approfondie via HuggingFace transformers.

Complément à audit_ai_fr.py (qui utilise des règles regex + stats).
Ce script charge un modèle de classification texte humain/IA, tokenise
le document Markdown par chunks d'environ 350 mots, et produit :
  - un score global (% des chunks classés comme générés par IA)
  - un classement des chunks les plus suspects
  - un rapport JSON + Markdown dans reports/audits/deep/

Usage :
    python3 scripts/audit_deep.py
    python3 scripts/audit_deep.py --input manuscript/these-complet.md
    python3 scripts/audit_deep.py --model andreas122001/roberta-mixed-detector

Dépendances :
    pip install -r requirements-deep.txt
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

try:
    from transformers import pipeline
    import torch  # noqa: F401  (vérif présence)
except ImportError:
    sys.stderr.write(
        "Erreur : transformers et torch requis.\n"
        "Installation : pip install -r requirements-deep.txt\n"
        "ou directement : pip install transformers torch\n"
    )
    sys.exit(1)

# Modèle par défaut : multi-domaine, multi-langue (incluant français)
DEFAULT_MODEL = "andreas122001/roberta-mixed-detector"
DEFAULT_INPUT = "manuscript/these-complet.md"
DEFAULT_OUT = "reports/audits/deep"
DEFAULT_CHUNK_WORDS = 350


# ---------------------------------------------------------------------------
# Nettoyage du Markdown pour la classification
# ---------------------------------------------------------------------------

def clean_markdown(text: str) -> str:
    """Retire le balisage Markdown pour ne garder que la prose."""
    # YAML frontmatter
    text = re.sub(r"^---\n.*?---\n", "", text, flags=re.DOTALL)
    # Titres
    text = re.sub(r"^#+\s.*$", "", text, flags=re.MULTILINE)
    # Tableaux
    text = re.sub(r"^\|.*\|$", "", text, flags=re.MULTILINE)
    # Images
    text = re.sub(r"!\[.*?\]\(.*?\)", "", text)
    # Liens
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # Citations Pandoc [@key] ou [-@key]
    text = re.sub(r"\[\s*-?@[^\]]+\]", "", text)
    # Placeholders {{...}}
    text = re.sub(r"\{\{[^}]+\}\}", "", text)
    # Emphases markdown
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = re.sub(r"_([^_]+)_", r"\1", text)
    # Inline code
    text = re.sub(r"`[^`]+`", "", text)
    # Lignes vides multiples
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def chunk_text(text: str, words_per_chunk: int = DEFAULT_CHUNK_WORDS) -> list[str]:
    """Découpe le texte en chunks d'environ N mots, en respectant les frontières de phrases."""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks: list[str] = []
    current: list[str] = []
    current_words = 0
    for sent in sentences:
        sw = len(sent.split())
        if current_words + sw > words_per_chunk and current:
            chunks.append(" ".join(current))
            current = [sent]
            current_words = sw
        else:
            current.append(sent)
            current_words += sw
    if current:
        chunks.append(" ".join(current))
    return [c for c in chunks if len(c.split()) > 20]


# ---------------------------------------------------------------------------
# Interprétation des labels de classification
# ---------------------------------------------------------------------------

# Labels indiquant "généré par IA" selon les modèles
AI_LABEL_HINTS = {"1", "ai", "machine", "fake", "generated", "gpt", "llm"}


def is_ai_label(label: str) -> bool:
    """Détermine si un label indique une prédiction 'IA'."""
    norm = label.lower().replace("_", "").replace("-", "")
    return any(hint in norm for hint in AI_LABEL_HINTS)


def extract_ai_score(prediction) -> tuple[float, str]:
    """À partir d'une prédiction du pipeline transformers, retourne (score IA, label retenu).

    Le pipeline peut retourner :
    - un dict unique : {label, score}
    - une liste de dicts : [{label, score}, ...]
    - une liste imbriquée (top_k=None sur batch) : [[{label, score}, ...]]
    """
    # Aplatir si imbriqué
    if isinstance(prediction, list) and prediction and isinstance(prediction[0], list):
        prediction = prediction[0]
    if not isinstance(prediction, list):
        prediction = [prediction]
    for d in prediction:
        if is_ai_label(d.get("label", "")):
            return float(d["score"]), d["label"]
    top = max(prediction, key=lambda d: d.get("score", 0))
    return float(top["score"]), top["label"]


# ---------------------------------------------------------------------------
# Pipeline
# ---------------------------------------------------------------------------

def run_audit(input_path: Path, model_name: str, words_per_chunk: int) -> dict:
    print(f"Chargement du modèle : {model_name}")
    print("(premier appel : téléchargement ~500 Mo, mis en cache pour les suivants)")
    t0 = time.time()
    classifier = pipeline(
        "text-classification",
        model=model_name,
        truncation=True,
        max_length=512,
        top_k=None,  # retourne tous les scores
    )
    print(f"Modèle prêt en {time.time() - t0:.1f}s.\n")

    print(f"Lecture du document : {input_path}")
    raw = input_path.read_text(encoding="utf-8")
    cleaned = clean_markdown(raw)
    chunks = chunk_text(cleaned, words_per_chunk)
    print(f"Document découpé en {len(chunks)} chunks de ~{words_per_chunk} mots.\n")

    results = []
    print("Analyse en cours...")
    for i, chunk in enumerate(chunks, 1):
        pred = classifier(chunk)
        ai_score, label = extract_ai_score(pred)
        is_ai = ai_score > 0.5
        results.append({
            "chunk": i,
            "preview": chunk[:140] + ("..." if len(chunk) > 140 else ""),
            "label": label,
            "ai_probability": ai_score,
            "is_ai": is_ai,
            "n_words": len(chunk.split()),
        })
        marker = "IA" if is_ai else "OK"
        if i % 5 == 0 or i == len(chunks):
            print(f"  [{i:3}/{len(chunks)}] {marker} (p={ai_score:.2f})")

    # Agrégation
    n_ai = sum(1 for r in results if r["is_ai"])
    ai_pct = (n_ai / len(results) * 100) if results else 0
    mean_ai_prob = sum(r["ai_probability"] for r in results if r["is_ai"]) / max(n_ai, 1)

    return {
        "input": str(input_path),
        "model": model_name,
        "n_chunks": len(results),
        "n_ai_predicted": n_ai,
        "ai_chunks_pct": round(ai_pct, 1),
        "mean_ai_probability": round(mean_ai_prob, 3),
        "chunks": results,
    }


def write_reports(result: dict, out_dir: Path, stem: str) -> tuple[Path, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / f"audit_deep_{stem}.json"
    md_path = out_dir / f"audit_deep_{stem}.md"

    json_path.write_text(json.dumps(result, indent=2, ensure_ascii=False))

    # Rapport Markdown
    # Tri par probabilité IA décroissante : les chunks les plus suspects en tête
    sorted_chunks = sorted(result["chunks"], key=lambda r: -r["ai_probability"])
    lines = [
        f"# Audit IA approfondi — {Path(result['input']).name}",
        "",
        f"- **Modèle** : `{result['model']}`",
        f"- **Chunks analysés** : {result['n_chunks']}",
        f"- **Chunks classés IA** : {result['n_ai_predicted']} ({result['ai_chunks_pct']}%)",
        f"- **Probabilité IA moyenne sur les chunks IA** : {result['mean_ai_probability']}",
        "",
        "## Verdict",
        "",
    ]
    if result["ai_chunks_pct"] < 10:
        verdict = "**Très faible risque** — le texte présente un profil humain dominant."
    elif result["ai_chunks_pct"] < 30:
        verdict = "**Risque modéré** — quelques passages méritent une relecture."
    elif result["ai_chunks_pct"] < 60:
        verdict = "**Risque élevé** — beaucoup de passages flaggés, reformulation conseillée."
    else:
        verdict = "**Risque très élevé** — réviser substantiellement."
    lines.extend([verdict, "", "## 10 chunks les plus suspects", ""])
    for r in sorted_chunks[:10]:
        flag = "IA" if r["is_ai"] else "humain"
        lines.append(
            f"- **Chunk {r['chunk']}** ({r['n_words']} mots, {flag}, p={r['ai_probability']:.2f}) : "
            f"{r['preview']}"
        )
    lines.extend(["", "## Méthode", "",
        f"Le document a été nettoyé du balisage Markdown puis découpé en {result['n_chunks']} chunks. "
        f"Chaque chunk a été classé indépendamment par le modèle `{result['model']}`. "
        "Les chunks contenant moins de 20 mots sont exclus de l'analyse.",
    ])
    md_path.write_text("\n".join(lines))
    return json_path, md_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--input", default=DEFAULT_INPUT, help="Fichier Markdown à analyser")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Modèle HuggingFace")
    parser.add_argument("--out", default=DEFAULT_OUT, help="Répertoire de sortie")
    parser.add_argument("--chunk-words", type=int, default=DEFAULT_CHUNK_WORDS,
                        help=f"Taille de chunk en mots (défaut: {DEFAULT_CHUNK_WORDS})")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Erreur : fichier introuvable : {input_path}", file=sys.stderr)
        return 1

    result = run_audit(input_path, args.model, args.chunk_words)
    json_path, md_path = write_reports(result, Path(args.out), input_path.stem)

    print()
    print("═" * 60)
    print(f"  Chunks classés IA : {result['n_ai_predicted']}/{result['n_chunks']} "
          f"({result['ai_chunks_pct']}%)")
    print(f"  Rapports :")
    print(f"    {md_path}")
    print(f"    {json_path}")
    print("═" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
