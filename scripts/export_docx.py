"""Export the editable deliverables to .docx for the Google Docs editing copies.

Every in-text citation is turned into a link to its source first (scripts/citations.py),
so the Google Docs made from these files let the author jump straight to each source.

Usage: python3 scripts/export_docx.py OUT_DIR [repo/path.md ...]
(default: every file listed in editing/gdocs.json). Requires pandoc.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from citations import build_map, build_refs, linkify_all  # noqa: E402


def main() -> None:
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    files = sys.argv[2:] or list(json.loads((ROOT / "editing" / "gdocs.json").read_text())["docs"])
    idmap = build_map(ROOT)
    refs = build_refs(ROOT, idmap)
    for rel in files:
        src = ROOT / rel
        text = linkify_all(src.read_text(encoding="utf-8"), idmap, refs)
        hebrew = rel.endswith("-he.md")
        with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as tmp:
            tmp.write(text)
        dest = out / (rel.replace("/", "_").removesuffix(".md") + ".docx")
        meta = ["-M", "dir=rtl", "-M", "lang=he"] if hebrew else ["-M", "lang=en"]
        subprocess.run(["pandoc", tmp.name, "-f", "gfm", "-t", "docx", *meta, "-o", str(dest)], check=True)
        Path(tmp.name).unlink()
        print(dest)


if __name__ == "__main__":
    main()
