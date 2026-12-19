#!/usr/bin/env python3
"""Fill Appendix A (book/11-appendices-*.md) with a reader's table from research/evidence_matrix.csv.

Usage: python3 scripts/build_appendix_a.py
Rewrites the text between the APPENDIX-A-TABLE markers in both language files.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- APPENDIX-A-TABLE:START -->", "<!-- APPENDIX-A-TABLE:END -->"
ORDER = ["S", "A", "T", "PD", "IM", "OR", "AI"]
HEAD = {
    "en": "| ID | Claim | Source | Strength of evidence | Verification |",
    "he": "| מזהה | טענה | מקור | חוזק הראיות | אימות |",
}


def cell(text: str) -> str:
    return " ".join((text or "").split()).replace("|", "\\|") or "—"


def table(lang: str) -> str:
    rows = list(csv.DictReader(open(ROOT / "research/evidence_matrix.csv", encoding="utf-8")))

    def key(r):
        m = re.match(r"([A-Z]+)(\d+)", r["claim_id"])
        pre, num = (m.group(1), int(m.group(2))) if m else (r["claim_id"], 0)
        return (ORDER.index(pre) if pre in ORDER else len(ORDER), pre, num)

    out = [HEAD[lang], "|---|---|---|---|---|"]
    for r in sorted(rows, key=key):
        out.append("| " + " | ".join(cell(r[k]) for k in
                   ("claim_id", "claim", "source", "evidence_strength", "verification_status")) + " |")
    return "\n".join(out)


for lang in ("en", "he"):
    p = ROOT / f"book/11-appendices-{lang}.md"
    if not p.is_file():
        continue
    s = p.read_text(encoding="utf-8")
    a, b = s.index(START) + len(START), s.index(END)
    p.write_text(s[:a] + "\n" + table(lang) + "\n" + s[b:], encoding="utf-8")
    print(f"{p.relative_to(ROOT)}: {s.count(chr(10))} lines before update")
