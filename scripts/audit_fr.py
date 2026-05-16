#!/usr/bin/env python3
# scripts/audit_fr.py
import argparse, re, yaml, json
from pathlib import Path

def load_rules(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)

def scan_text(text, rules):
    findings = []
    for r in rules:
        pat = r.get("pattern")
        if not pat: continue
        try:
            regex = re.compile(pat, flags=re.IGNORECASE)
        except re.error:
            regex = re.compile(re.escape(pat), flags=re.IGNORECASE)
        for m in regex.finditer(text):
            findings.append({
                "rule_id": r.get("id"),
                "match": m.group(0),
                "start": m.start(),
                "end": m.end(),
                "suggestion": r.get("suggestion")
            })
    return findings

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--rules", default=".claude/rules_fr/rules.yaml")
    parser.add_argument("--out", default="reports/audits")
    args = parser.parse_args()

    text = Path(args.input).read_text(encoding="utf-8")
    rules = load_rules(args.rules)
    findings = scan_text(text, rules)
    outdir = Path(args.out); outdir.mkdir(parents=True, exist_ok=True)
    base = Path(args.input).stem
    jsonp = outdir / f"audit_{base}_detect.json"
    mdp = outdir / f"audit_{base}_detect.md"

    jsonp.write_text(json.dumps(findings, ensure_ascii=False, indent=2), encoding="utf-8")
    with mdp.open("w", encoding="utf-8") as f:
        f.write(f"# Audit detect pour {args.input}\n\n")
        for i, it in enumerate(findings,1):
            f.write(f"{i}. **Rule**: {it['rule_id']} — **Match**: `{it['match']}` — **Suggestion**: {it['suggestion']}\n\n")
    print("Wrote", jsonp, mdp)

if __name__ == "__main__":
    main()
