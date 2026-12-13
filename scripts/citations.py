"""Map stable claim/source IDs (e.g. PD01, GP12, S03) to clickable source URLs.

Used by scripts/build_site.py (website) and scripts/export_docx.py (Google Docs editing copies)
so that every in-text citation such as "[PD01]" or "[A05; T03]" links to its source.
Author-year citations such as "(Bastani et al., 2025)" or "Guskey (2002)" are linked too, via the
reference lists of the paper, the book chapters and the blog (DOI/URL, else the entry's claim ID,
else a Google Scholar search for the entry).
"""
from __future__ import annotations

import csv
import re
import urllib.parse
from pathlib import Path

ID_RE = r"(?:GP|PD|IM|OR|AI|[ACRSTH])\d{2}[a-z]?"
_BRACKET = re.compile(r"(?<![\[!\]])\[((?:" + ID_RE + r")(?:\s*[,;/–-]\s*(?:" + ID_RE + r"))*)\](?![\(\[:])")
_URL = re.compile(r"https?://[^\s>\]\"'|]+")
PRIVATE = {"S01"}  # unpublished author draft: no public link


def _clean(u: str) -> str:
    u = u.rstrip(".,;:*_")
    while u.endswith(")") and u.count(")") > u.count("("):
        u = u[:-1].rstrip(".,;:*_")
    return u


def build_map(root: Path) -> dict[str, str]:
    m: dict[str, str] = {}
    research = root / "research"
    # 1. master evidence matrix
    ev = research / "evidence_matrix.csv"
    if ev.is_file():
        for r in csv.DictReader(ev.open(encoding="utf-8")):
            cid, url, src = r.get("claim_id", "").strip(), (r.get("doi_or_url") or "").strip(), r.get("source", "")
            hit = _URL.search(url)
            if hit:
                m[cid] = _clean(hit.group(0))
            elif re.match(r"10\.\d{4,}/", url):
                m[cid] = "https://doi.org/" + url
            elif src:
                m[cid] = "https://scholar.google.com/scholar?q=" + urllib.parse.quote(src[:200])
    # 2. graduate-profile sources: "### GPnn — ..." sections, first URL in the section
    ce = research / "comparison-evidence.md"
    if ce.is_file():
        cur = None
        for line in ce.read_text(encoding="utf-8").splitlines():
            h = re.match(r"#+\s*(GP\d{2})\b", line)
            if h:
                cur = h.group(1)
                continue
            if cur and cur not in m:
                hit = _URL.search(line)
                if hit:
                    m[cur] = _clean(hit.group(0))
    # 3. older research notes: "R04 ... https://", "GP01 ...: https://", "C02: ... https://"
    for f in sorted(research.glob("*.md")):
        for line in f.read_text(encoding="utf-8").splitlines():
            ids = re.findall(r"\b(" + ID_RE + r")\b", line[:40])
            hit = _URL.search(line)
            if ids and hit and ids[0] not in m:
                m[ids[0]] = _clean(hit.group(0))
    if "S03" in m:
        m.setdefault("GP06", m["S03"])  # GP06 = the AI Education Compass
    for p in PRIVATE:
        m.pop(p, None)
    return m


def linkify(text: str, m: dict[str, str]) -> str:
    """Turn "[PD01]" / "[A05; T03]" into Markdown links, leaving code blocks alone."""
    out, in_code = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_code = not in_code
        if in_code:
            out.append(line)
            continue

        def rep(mt: re.Match) -> str:
            inner = re.sub(r"\b(" + ID_RE + r")\b",
                           lambda t: f"[{t.group(1)}](<{m[t.group(1)]}>)" if t.group(1) in m else t.group(1),
                           mt.group(1))
            return "\\[" + inner + "\\]"

        out.append(_BRACKET.sub(rep, line))
    return "\n".join(out)


# ---------------------------------------------------------------- author-year citations
REF_HEAD = re.compile(r"^#{1,6}\s*(?:\d+\.\s*)?(References|Sources|Bibliography|רשימת מקורות|מקורות|ביבליוגרפיה)", re.I)
_NAME = r"[^\W\d_][\w'’\-]*"
_CIT = re.compile(r"(?<![\w\[/])(?P<a>" + _NAME + r"(?: " + _NAME + r"){0,5})"
                  r"(?:,? et al\.|(?:, " + _NAME + r")*,? (?:&|and) " + _NAME + r"(?: et al\.)?)?"
                  r"(?:,? (?P<y>(?:19|20)\d{2}[a-z]?)(?![\d\w])| \((?P<y2>(?:19|20)\d{2}[a-z]?)\))")
_MDLINK = re.compile(r"!?\[[^\]]*\]\([^)]*\)|<https?://[^>]+>|https?://\S+|`[^`]*`")


def _key(author: str, year: str) -> tuple[str, str]:
    return re.match(r"[^\s,.]+", author.strip()).group(0).lower().strip("'’"), year


def build_refs(root: Path, idmap: dict[str, str]) -> dict[tuple[str, str], str]:
    """(first author word, year) -> URL, from every reference list in the deliverables."""
    refs: dict[tuple[str, str], str] = {}
    files = [root / "manuscript" / "paper-en.md", *sorted((root / "book").glob("*-en.md")),
             root / "blog" / "blog-en.md", *sorted((root / "book").glob("*-he.md")),
             root / "manuscript" / "paper-he.md", root / "blog" / "blog-he.md"]
    for f in files:
        if not f.is_file():
            continue
        inref = False
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.startswith("#"):
                inref = bool(REF_HEAD.match(line))
                continue
            if not inref:
                continue
            entry = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line).strip()
            mt = re.match(r"(?P<a>[^()]+?)[.,]?\s*\((?P<y>(?:19|20)\d{2}[a-z]?)", entry)
            if not mt or not re.match(_NAME, mt.group("a")):
                continue
            k = _key(mt.group("a"), mt.group("y"))
            hit = _URL.search(entry)
            ids = [i for i in re.findall(r"\b(" + ID_RE + r")\b", entry) if i in idmap]
            if hit:
                url = _clean(hit.group(0))
            elif ids:
                url = idmap[ids[0]]
            else:
                q = re.sub(r"[*_\[\]]", "", entry)[:200]
                url = "https://scholar.google.com/scholar?q=" + urllib.parse.quote(q)
            if k not in refs or ("scholar.google" in refs[k] and "scholar.google" not in url):
                refs[k] = url
    return refs


def cite_spans(text: str, refs: dict[tuple[str, str], str]) -> list[tuple[int, int, str]]:
    """Author-year citation spans (start, end, url) in plain text, skipping links, URLs and code."""
    masked = [(mt.start(), mt.end()) for mt in _MDLINK.finditer(text)]
    out = []
    for mt in _CIT.finditer(text):
        if any(a < mt.end() and mt.start() < b for a, b in masked):
            continue
        year, start = mt.group("y") or mt.group("y2"), mt.start()
        # the author group may swallow preceding prose ("see the Ministry of Education"):
        # try each word from the left and start the link at the first one that names a reference
        for w in re.finditer(r"\S+", mt.group("a")):
            url = refs.get(_key(w.group(0), year))
            if url:
                out.append((start + w.start(), mt.end(), url))
                break
    return out


def linkify_all(text: str, idmap: dict[str, str], refs: dict[tuple[str, str], str]) -> str:
    """linkify() plus author-year links, outside reference sections and code blocks."""
    text = linkify(text, idmap)
    out, in_code, inref = [], False, False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_code = not in_code
        if line.startswith("#"):
            inref = bool(REF_HEAD.match(line))
        if in_code or inref or line.startswith("#"):
            out.append(line)
            continue
        for a, b, url in reversed(cite_spans(line, refs)):
            line = line[:a] + "[" + line[a:b] + "](<" + url + ">)" + line[b:]
        out.append(line)
    return "\n".join(out)
