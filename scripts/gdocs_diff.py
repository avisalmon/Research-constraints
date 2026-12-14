"""Find every change the author made in a Google Docs editing copy, down to a single comma.

Input: a saved Google Docs `documents.get` JSON (read_doc result, with or without the
{"content": ...} wrapper) and the repo Markdown file the Doc was made from.

Both sides are reduced to the same plain text (no Markdown markup, no link targets, one
paragraph per line), then compared paragraph by paragraph and, inside changed paragraphs,
token by token, where punctuation marks are tokens of their own. So an added or removed
comma, dash, quote or space-separated word is reported with its context. Pending
suggestions (suggested insertions/deletions) in the Doc are listed separately.

Usage: python3 scripts/gdocs_diff.py DOC.json repo/path.md [--git-rev REV]
  --git-rev compares against the Markdown as it was at REV (e.g. the commit the Doc was made from).
Exit code 0 = no differences, 1 = differences found.
"""
from __future__ import annotations

import difflib
import json
import re
import subprocess
import sys
from pathlib import Path


def load_doc(path: str) -> dict:
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    while True:
        if isinstance(d, list) and d and isinstance(d[0], dict) and "text" in d[0]:
            d = d[0]["text"]
        if isinstance(d, str):
            d = json.loads(d)
            continue
        if isinstance(d, dict) and "content" in d and "tabs" not in d:
            d = d["content"]
            continue
        return d


def doc_paragraphs(doc: dict) -> tuple[list[str], list[str]]:
    paras, sugg = [], []

    def walk(content):
        for el in content:
            if "paragraph" in el:
                text = ""
                for e in el["paragraph"]["elements"]:
                    tr = e.get("textRun")
                    if not tr:
                        continue
                    if tr.get("suggestedInsertionIds"):
                        sugg.append("suggested insert: " + tr["content"].strip())
                    if tr.get("suggestedDeletionIds"):
                        sugg.append("suggested delete: " + tr["content"].strip())
                        continue  # the accepted text does not contain it yet
                    text += tr["content"]
                for line in text.replace("\x0b", "\n").split("\n"):
                    if line.strip():
                        paras.append(line)
            if "table" in el:
                for row in el["table"]["tableRows"]:
                    for cell in row["tableCells"]:
                        walk(cell["content"])

    for tab in doc["tabs"]:
        walk(tab["documentTab"]["body"]["content"])
    return paras, sugg


def md_paragraphs(md: str, hebrew: bool) -> list[str]:
    """The paragraphs of the .docx that scripts/export_docx.py makes from this Markdown,
    i.e. exactly the text the Google Doc started with (tables cell by cell, link text only)."""
    import tempfile
    import xml.etree.ElementTree as ET
    import zipfile
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from citations import build_map, build_refs, linkify_all
    root = Path(__file__).resolve().parent.parent
    idmap = build_map(root)
    text = linkify_all(md, idmap, build_refs(root, idmap))
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = Path(tmp) / "in.md", Path(tmp) / "out.docx"
        src.write_text(text, encoding="utf-8")
        meta = ["-M", "dir=rtl", "-M", "lang=he"] if hebrew else ["-M", "lang=en"]
        subprocess.run(["pandoc", str(src), "-f", "gfm", "-t", "docx", *meta, "-o", str(dst)],
                       check=True, capture_output=True)
        xml = zipfile.ZipFile(dst).read("word/document.xml")
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    out = []
    for para in ET.fromstring(xml).iter(w + "p"):
        t = "".join(x.text or "" if x.tag == w + "t" else ("\t" if x.tag == w + "tab" else "")
                    for x in para.iter() if x.tag in (w + "t", w + "tab"))
        if t.strip():
            out.append(t)
    return out


def norm(s: str) -> str:
    s = s.replace(" ", " ").replace("‏", "").replace("‎", "")
    return re.sub(r"\s+", " ", s).strip()


TOKEN = re.compile(r"\w+|[^\w\s]", re.U)


def word_diff(a: str, b: str) -> list[str]:
    ta, tb = TOKEN.findall(a), TOKEN.findall(b)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        ctx = " ".join(ta[max(0, i1 - 5):i1])
        after = " ".join(ta[i2:i2 + 5])
        out.append(f"  …{ctx} [{' '.join(ta[i1:i2]) or '∅'} → {' '.join(tb[j1:j2]) or '∅'}] {after}…")
    return out


def main() -> int:
    args = sys.argv[1:]
    rev = None
    if "--git-rev" in args:
        k = args.index("--git-rev")
        rev = args[k + 1]
        del args[k:k + 2]
    doc_json, md_path = args
    md = (subprocess.run(["git", "show", f"{rev}:{md_path}"], capture_output=True, text=True, check=True).stdout
          if rev else Path(md_path).read_text(encoding="utf-8"))
    dp, sugg = doc_paragraphs(load_doc(doc_json))
    a, b = [norm(p) for p in md_paragraphs(md, md_path.endswith("-he.md"))], [norm(p) for p in dp]
    changes = 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        if op == "replace" and i2 - i1 == j2 - j1:
            for x, y in zip(a[i1:i2], b[j1:j2]):
                if x.replace(" ", "") == y.replace(" ", ""):
                    print(f"¶ spacing only: {y[:80]}…")
                else:
                    print(f"¶ changed paragraph: {y[:80]}…")
                    print("\n".join(word_diff(x, y)))
                changes += 1
            continue
        for x in a[i1:i2]:
            print(f"¶ removed: {x}")
            changes += 1
        for y in b[j1:j2]:
            print(f"¶ added: {y}")
            changes += 1
    for s in sugg:
        print(s)
    print(f"== {changes} changed paragraph(s), {len(sugg)} pending suggestion(s)")
    return 1 if changes or sugg else 0


if __name__ == "__main__":
    sys.exit(main())
