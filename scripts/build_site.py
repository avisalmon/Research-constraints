#!/usr/bin/env python3
"""Static site generator for "Innovation Within Constraints" (GitHub Pages, repo root).

Outputs (relative to the repository root):
  index.html                 bilingual landing page
  site/style.css             the single stylesheet
  site/<path>.html           one page per Markdown file (e.g. site/blog/blog-he.html)
  site/<section>/index.html  section listings (blog, manuscript, book, research)
  site/archive.html          archived material (learning/, presentation/)
  site/evidence.html         sortable / filterable evidence matrix
  site/search.html + site/search-index.json
  site/downloads.html        links to raw source files on GitHub
  .nojekyll

Usage:  python3 scripts/build_site.py [--root PATH]
Requires: Python 3 + the `markdown` package (pip install markdown).
Missing content never breaks the build; sections show "בהכנה / In preparation".
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import os
import posixpath
import re
import shutil
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from citations import build_map, build_refs, linkify_all  # noqa: E402

CITE_DIRS = {"blog", "manuscript", "paper", "book", "research"}

import markdown
from markdown.extensions.toc import slugify_unicode

REPO_URL = "https://github.com/avisalmon/Research-constraints"
BLOB_URL = REPO_URL + "/blob/main/"
SITE_URL = "https://avisalmon.github.io/Research-constraints/"

ROOT_FILES = ["README.md", "STATUS.md", "PROJECT_PLAN.md", "DECISIONS.md", "BIBLIOGRAPHY.md"]
CONTENT_DIRS = ["blog", "manuscript", "paper", "book", "research", "sources", "bibliography"]
ARCHIVE_DIRS = ["learning", "presentation"]

SECTIONS = {  # folder -> (Hebrew label, English label)
    "blog": ("בלוג", "Blog"),
    "manuscript": ("מאמר אקדמי", "Academic paper"),
    "paper": ("מאמר אקדמי", "Academic paper"),
    "book": ("ספר", "Book"),
    "research": ("מחקר וראיות", "Research"),
    "sources": ("מקורות", "Sources"),
    "bibliography": ("ביבליוגרפיה", "Bibliography"),
    "learning": ("חומרי לימוד (ארכיון)", "Learning (archive)"),
    "presentation": ("מצגת (ארכיון)", "Presentation (archive)"),
    "": ("ניהול הפרויקט", "Project"),
}

T = {  # UI strings
    "he": {
        "home": "בית", "blog": "בלוג", "paper": "מאמר", "book": "ספר", "comparison": "השוואה",
        "evidence": "ראיות", "status": "סטטוס", "search": "חיפוש",
        "skip": "דילוג לתוכן", "disclaimer": "עבודה בתהליך; ההשערות טרם תוקפו.",
        "source": "קובץ המקור ב-GitHub", "toc": "תוכן העניינים", "switch": "English version",
        "downloads": "קבצי מקור", "prep": "בהכנה", "archive": "ארכיון", "menu": "תפריט",
    },
    "en": {
        "home": "Home", "blog": "Blog", "paper": "Paper", "book": "Book", "comparison": "Comparison",
        "evidence": "Evidence", "status": "Status", "search": "Search",
        "skip": "Skip to content", "disclaimer": "Work in progress; hypotheses not validated.",
        "source": "Source file on GitHub", "toc": "Contents", "switch": "גרסה עברית",
        "downloads": "Source files", "prep": "In preparation", "archive": "Archive", "menu": "Menu",
    },
}

BOOK_ORDER = [  # reading order of book chapters (pair keys without -he/-en)
    "book/00-outline", "book/00-preface", "book/01-graduate-profile-anchor", "book/02-five-constraints",
    "book/03-assessing-what-matters", "book/04-teachers-learn", "book/05-evolution-not-revolution",
    "book/06-ten-initiatives", "book/07-working-with-ai", "book/graduate-profile-comparison",
    "book/08-graduate-profile-comparison", "book/09-pilot-to-system", "book/10-risks-and-research-agenda", "book/11-appendices",
]

THESIS_HE = ("דמות הבוגר קובעת את הכיוון. האילוצים המוסדיים מעצבים את הדרך. "
             "יוזמות מעשיות מאפשרות תנועה. מורים ותלמידים מתפתחים יחד.")
THESIS_EN = ("The graduate profile defines the direction. Institutional constraints shape the path. "
             "Practical initiatives enable movement. Teachers and students develop together.")

FOUNDATIONS = [
    ("סקרנות", "Curiosity"),
    ("נחישות והתמדה", "Determination & perseverance"),
    ("ענווה אינטלקטואלית וספקנות", "Intellectual humility & skepticism"),
    ("למידה עצמאית", "Independent learning"),
    ("עבודת צוות אנושית", "Human teamwork"),
    ("פתרון בעיות", "Problem-solving"),
    ("חשיבה מערכתית ושילוב רב-תחומי", "Systems thinking & multidisciplinary integration"),
    ("חשיבה הומניסטית", "Humanistic thinking"),
    ("יסודות חזקים במדעים ובמתמטיקה, ואנגלית", "Strong scientific & mathematical foundations, and English"),
    ("מסוגלות בעבודה עם בינה מלאכותית — רמת המשתמש (רמה 1) במצפן", "Competence in working with AI — Compass User level (Level 1)"),
]

FRAMEWORK = [
    ("עוגן: דמות הבוגר", "Anchor: graduate profile"),
    ("אילוצים מוסדיים", "Institutional constraints"),
    ("יוזמות מעשיות", "Practical initiatives"),
    ("התפתחות משותפת של מורים ותלמידים", "Teacher–student co-development"),
    ("לולאת ראיות ולמידה", "Evidence loop"),
]


# --------------------------------------------------------------------------- helpers
def lang_of(path: str) -> tuple[str, str]:
    """Return (lang, dir) for a content path. lang '' means unknown (dir=auto)."""
    if path.endswith("-he.md"):
        return "he", "rtl"
    if path.endswith("-en.md"):
        return "en", "ltr"
    return "", "auto"


def pair_key(path: str) -> str:
    return re.sub(r"-(he|en)\.md$", "", path)


def out_path(src: str) -> str:
    """Repo-relative source path -> repo-relative output path."""
    return "site/" + re.sub(r"\.(md|csv)$", ".html", src)


def rel(from_page: str, to_path: str) -> str:
    """Relative URL from one repo-relative output file to another repo-relative path."""
    r = posixpath.relpath(to_path, posixpath.dirname(from_page) or ".")
    return r


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def bi(he: str, en: str) -> str:
    """Bilingual inline text: Hebrew followed by English span."""
    return f'{esc(he)} <span lang="en" dir="ltr" class="en-sub">/ {esc(en)}</span>'


def first_heading(text: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+?)\s*#*\s*$", text, re.M)
    if m:
        return re.sub(r"[*_`]", "", m.group(1)).strip()
    return fallback


def strip_tags(s: str) -> str:
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


# --------------------------------------------------------------------------- model
class Doc:
    def __init__(self, root: Path, path: str):
        self.path = path  # repo-relative, posix
        self.text = (root / path).read_text(encoding="utf-8", errors="replace")
        self.lang, self.dir = lang_of(path)
        self.title = first_heading(self.text, Path(path).stem)
        self.out = out_path(path)
        self.folder = path.split("/")[0] if "/" in path else ""
        self.archived = self.folder in ARCHIVE_DIRS
        self.alt: Doc | None = None  # other-language counterpart
        self.html = ""
        self.toc_tokens: list = []


class Site:
    def __init__(self, root: Path):
        self.root = root
        self.docs: dict[str, Doc] = {}
        self.csvs: list[str] = []
        self.written: list[str] = []
        gd = root / "editing" / "gdocs.json"
        self.citemap = build_map(root)
        self.refs = build_refs(root, self.citemap)
        self.gdocs = json.loads(gd.read_text(encoding="utf-8")).get("docs", {}) if gd.is_file() else {}
        self._collect()

    # -- discovery
    def _collect(self):
        paths = [f for f in ROOT_FILES if (self.root / f).is_file()]
        for d in CONTENT_DIRS + ARCHIVE_DIRS:
            base = self.root / d
            if base.is_dir():
                for p in sorted(base.rglob("*")):
                    if not p.is_file() or any(part.startswith(".") for part in p.relative_to(self.root).parts):
                        continue
                    r = p.relative_to(self.root).as_posix()
                    if p.suffix.lower() == ".md":
                        paths.append(r)
                    elif p.suffix.lower() == ".csv" and d not in ARCHIVE_DIRS:
                        self.csvs.append(r)
        for p in paths:
            self.docs[p] = Doc(self.root, p)
        keys: dict[str, dict[str, Doc]] = {}
        for d in self.docs.values():
            if d.lang:
                keys.setdefault(pair_key(d.path), {})[d.lang] = d
        for pair in keys.values():
            if "he" in pair and "en" in pair:
                pair["he"].alt, pair["en"].alt = pair["en"], pair["he"]

    def get(self, *candidates: str) -> Doc | None:
        for c in candidates:
            if c in self.docs:
                return self.docs[c]
        return None

    def find(self, *patterns: str) -> Doc | None:
        for pat in patterns:
            hits = sorted(p for p in self.docs if re.search(pat, p) and not self.docs[p].archived)
            if hits:
                he = [h for h in hits if h.endswith("-he.md")]
                return self.docs[(he or hits)[0]]
        return None

    # -- key destinations (repo-relative output paths)
    def blog(self):
        return self.get("blog/blog-he.md", "blog/blog-en.md")

    def paper(self):
        return self.get("manuscript/paper-he.md", "manuscript/paper-en.md", "paper/paper-he.md", "paper/paper-en.md")

    def comparison(self):
        return self.get("book/graduate-profile-comparison-he.md", "book/graduate-profile-comparison-en.md") \
            or self.find(r"comparison")

    def recommendations(self):
        return self.get("book/06-ten-initiatives-he.md", "book/06-ten-initiatives-en.md") or self.find(r"recommendation", r"המלצות")

    def bibliography(self):
        return self.get("BIBLIOGRAPHY.md") or self.find(r"bibliograph", r"references")

    def status(self):
        return self.get("STATUS.md")

    def target(self, doc: Doc | None, fallback: str, lang: str = "he") -> str:
        if doc is None:
            return fallback
        if doc.lang and doc.lang != lang and doc.alt:
            doc = doc.alt
        return doc.out

    def nav_items(self, lang: str):
        t = T[lang]
        return [
            ("home", "index.html"),
            ("blog", self.target(self.blog(), "site/blog/index.html", lang)),
            ("paper", self.target(self.paper(), "site/manuscript/index.html", lang)),
            ("book", "site/book/index.html"),
            ("comparison", self.target(self.comparison(), "site/book/index.html", lang)),
            ("evidence", "site/evidence.html"),
            ("status", self.target(self.status(), "site/pending.html", lang)),
            ("search", "site/search.html"),
        ], t

    # -- rendering
    def rewrite_links(self, html_text: str, doc: Doc) -> str:
        src_dir = posixpath.dirname(doc.path)

        def fix(m):
            attr, url = m.group(1), html.unescape(m.group(2))
            if re.match(r"^([a-z][a-z0-9+.-]*:|#|//|/)", url, re.I):
                return m.group(0)
            path, _, frag = url.partition("#")
            path = path.split("?")[0]
            if not path:
                return m.group(0)
            target = posixpath.normpath(posixpath.join(src_dir, path))
            if target.startswith(".."):
                return m.group(0)
            anchor = ("#" + frag) if frag else ""
            if target.endswith(".md"):
                if target in self.docs:
                    new = rel(doc.out, out_path(target)) + anchor
                else:
                    new = BLOB_URL + target + anchor
            elif target == "research/evidence_matrix.csv":
                new = rel(doc.out, "site/evidence.html")
            elif target.endswith(".csv") and target in self.csvs:
                new = rel(doc.out, out_path(target))
            elif (self.root / target).exists():
                new = rel(doc.out, target)  # repo files are served as-is by Pages
            else:
                new = BLOB_URL + target
            return f'{attr}="{esc(new)}"'

        return re.sub(r'\b(href|src)="([^"]*)"', fix, html_text)

    def render_doc(self, doc: Doc):
        md = markdown.Markdown(
            extensions=["tables", "fenced_code", "toc", "footnotes"],
            extension_configs={"toc": {"slugify": slugify_unicode, "toc_depth": "2-3"}},
            output_format="html",
        )
        body = md.convert(linkify_all(doc.text, self.citemap, self.refs) if doc.folder in CITE_DIRS else doc.text)
        doc.toc_tokens = getattr(md, "toc_tokens", [])
        doc.html = self.rewrite_links(body, doc)

    # -- page chrome
    def page(self, out: str, title: str, body: str, lang: str = "he", direction: str = "rtl",
             alt: tuple[str, str] | None = None, extra_head: str = "", scripts: str = "",
             page_class: str = "") -> str:
        ui_lang = "en" if lang == "en" else "he"
        items, t = self.nav_items(ui_lang)
        css = rel(out, "site/style.css")
        cur = ' aria-current="page"'
        nav = "".join(
            f'<li><a href="{esc(rel(out, href))}"{cur if href == out else ""}>{esc(t[key])}</a></li>'
            for key, href in items
        )
        switch = ""
        if alt:
            href, label = alt
            other = "en" if ui_lang == "he" else "he"
            odir = "ltr" if other == "en" else "rtl"
            switch = (f'<a class="lang-switch" href="{esc(rel(out, href))}" hreflang="{other}" '
                      f'lang="{other}" dir="{odir}">{esc(label)}</a>')
        html_lang = lang or "he"
        html_dir = direction if direction != "auto" else "rtl"
        home = rel(out, "index.html")
        return f"""<!doctype html>
<html lang="{html_lang}" dir="{html_dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | חדשנות בתוך אילוצים / Innovation Within Constraints</title>
<link rel="stylesheet" href="{esc(css)}">
{extra_head}</head>
<body class="{page_class}">
<a class="skip" href="#main">{esc(t['skip'])}</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{esc(home)}"><span lang="he" dir="rtl">חדשנות בתוך אילוצים</span> <span lang="en" dir="ltr" class="brand-en">Innovation Within Constraints</span></a>
    {switch}
  </div>
  <nav class="site-nav" aria-label="{esc(t['menu'])}"><ul class="wrap">{nav}</ul></nav>
</header>
<main id="main" class="wrap">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p class="disclaimer"><strong>עבודה בתהליך; ההשערות טרם תוקפו.</strong> <span lang="en" dir="ltr">Work in progress; hypotheses not validated.</span></p>
    <p><a href="{REPO_URL}">GitHub: avisalmon/Research-constraints</a> · <a href="{esc(rel(out, 'site/downloads.html'))}">קבצי מקור / Source files</a> · <a href="{esc(rel(out, 'site/archive.html'))}">ארכיון / Archive</a></p>
  </div>
</footer>
{scripts}</body>
</html>
"""

    def write(self, out: str, content: str):
        p = self.root / out
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        self.written.append(out)

    # -- document pages
    def doc_page(self, doc: Doc):
        t = T["en" if doc.lang == "en" else "he"]
        toc = ""
        flat = []

        def walk(tokens, level=0):
            for tok in tokens:
                flat.append((level, tok))
                walk(tok.get("children", []), level + 1)

        walk(doc.toc_tokens)
        if len(flat) >= 4:
            items = "".join(
                f'<li class="lvl{lvl}"><a href="#{esc(tok["id"])}">{esc(strip_tags(tok["name"]))}</a></li>'
                for lvl, tok in flat if lvl < 2)
            toc = f'<details class="toc"><summary>{esc(t["toc"])}</summary><ul>{items}</ul></details>'
        sec_he, sec_en = SECTIONS.get(doc.folder, SECTIONS[""])
        sec_index = {"blog": "site/blog/index.html", "manuscript": "site/manuscript/index.html",
                     "paper": "site/manuscript/index.html", "book": "site/book/index.html",
                     "research": "site/research/index.html", "learning": "site/archive.html",
                     "presentation": "site/archive.html"}.get(doc.folder, "index.html")
        crumbs = (f'<nav class="crumbs" aria-label="breadcrumb"><a href="{esc(rel(doc.out, sec_index))}">'
                  f'{esc(sec_he)} / <span lang="en" dir="ltr">{esc(sec_en)}</span></a></nav>')
        archived = ""
        if doc.archived:
            archived = ('<p class="note">חומר בארכיון — המסלול הופסק ונשמר לתיעוד. '
                        '<span lang="en" dir="ltr">Archived material — this track was discontinued.</span></p>')
        lang_attr = f' lang="{doc.lang}"' if doc.lang else ""
        chapnav = self.chapter_nav(doc)
        body = f"""{crumbs}{archived}
<article class="doc"{lang_attr} dir="{doc.dir}">
{toc}
{doc.html}
</article>
{chapnav}
<p class="source-link"><a href="{BLOB_URL}{esc(doc.path)}">{esc(t['source'])}: <code dir="ltr">{esc(doc.path)}</code></a>{self.edit_link(doc)}</p>"""
        alt = (doc.alt.out, t["switch"]) if doc.alt else None
        self.write(doc.out, self.page(doc.out, doc.title, body, doc.lang or "he", doc.dir, alt))

    def edit_link(self, doc: Doc) -> str:
        gid = self.gdocs.get(doc.path)
        if not gid:
            return ""
        label = "עריכה והערות ב-Google Docs (למחבר)" if doc.lang != "en" else "Edit and comment in Google Docs (author)"
        return (f' · <a class="edit-link" href="https://docs.google.com/document/d/{esc(gid)}/edit" '
                f'rel="nofollow">✏️ {label}</a>')

    # -- book reading flow (one language at a time)
    def book_chapters(self, lang: str) -> list[Doc]:
        out = []
        for key in BOOK_ORDER:
            d = self.docs.get(f"{key}-{lang}.md")
            if d:
                out.append(d)
        return out

    def chapter_nav(self, doc: Doc) -> str:
        if doc.folder != "book" or doc.lang not in ("he", "en"):
            return ""
        chs = self.book_chapters(doc.lang)
        if doc not in chs:
            return ""
        i = chs.index(doc)
        he = doc.lang == "he"
        lab_prev, lab_next = ("הפרק הקודם", "הפרק הבא") if he else ("Previous chapter", "Next chapter")
        full = "site/book/book-he.html" if he else "site/book/book-en.html"
        parts = []
        if i > 0:
            p = chs[i - 1]
            parts.append(f'<a rel="prev" href="{esc(rel(doc.out, p.out))}"><small>{lab_prev}</small>{esc(p.title)}</a>')
        else:
            parts.append("<span></span>")
        if i + 1 < len(chs):
            n = chs[i + 1]
            parts.append(f'<a rel="next" href="{esc(rel(doc.out, n.out))}"><small>{lab_next}</small>{esc(n.title)}</a>')
        whole = ("הספר כולו בעמוד אחד" if he else "Whole book on one page")
        idx = ("תוכן הספר" if he else "Book contents")
        return (f'<nav class="chapter-nav" dir="{doc.dir}" lang="{doc.lang}" aria-label="{idx}">{"".join(parts)}</nav>'
                f'<p dir="{doc.dir}" lang="{doc.lang}"><a href="{esc(rel(doc.out, "site/book/index.html"))}">{idx}</a> · '
                f'<a href="{esc(rel(doc.out, full))}">{whole}</a></p>')

    def book_pages(self):
        out = "site/book/index.html"
        cols = []
        for lang, head, sub, full_lab in (("he", "הספר בעברית", "קריאה רציפה בעברית", "הספר כולו בעמוד אחד"),
                                          ("en", "The book in English", "Continuous reading in English", "Whole book on one page")):
            chs = self.book_chapters(lang)
            d = "rtl" if lang == "he" else "ltr"
            items = "".join(f'<li><a href="{esc(rel(out, c.out))}">{esc(c.title)}</a></li>' for c in chs)
            full = f"site/book/book-{lang}.html"
            cols.append(f'<section lang="{lang}" dir="{d}"><h2>{head}</h2><p>{sub} · '
                        f'<a href="{esc(rel(out, full))}">{full_lab}</a></p><ol start="0">{items}</ol></section>')
            # whole-book page per language
            body = "\n<hr class=\"chapter-break\">\n".join(
                f'<section id="ch-{Path(c.path).stem}">{c.html}</section>' for c in chs)
            title = "חדשנות בתוך אילוצים — הספר" if lang == "he" else "Innovation Within Constraints — the book"
            toc = "".join(f'<li><a href="#ch-{Path(c.path).stem}">{esc(c.title)}</a></li>' for c in chs)
            page_body = (f'<article class="doc" lang="{lang}" dir="{d}"><h1>{esc(title)}</h1>'
                         f'<details class="toc" open><summary>{"תוכן העניינים" if lang == "he" else "Contents"}</summary><ol start="0">{toc}</ol></details>'
                         f'{body}</article>')
            other = "en" if lang == "he" else "he"
            self.write(full, self.page(full, title, page_body, lang, d,
                                       (f"site/book/book-{other}.html", T[lang]["switch"])))
        notes = [d for d in self.docs.values() if d.folder == "book"
                 and d not in self.book_chapters("he") and d not in self.book_chapters("en")]
        extra = (f'<h2>{bi("טיוטות עבודה", "Working notes")}</h2>{self.doc_list(out, notes)}' if notes else "")
        body = f'<h1>{bi("ספר", "Book")}</h1><div class="book-toc">{"".join(cols)}</div>{extra}'
        self.write(out, self.page(out, "ספר / Book", body))

    # -- listings
    def doc_list(self, out: str, docs: list[Doc]) -> str:
        if not docs:
            return prep_html()
        groups: dict[str, list[Doc]] = {}
        for d in docs:
            groups.setdefault(pair_key(d.path) if d.lang else d.path, []).append(d)
        rows = []
        for key in sorted(groups):
            g = sorted(groups[key], key=lambda d: {"he": 0, "": 1, "en": 2}[d.lang])
            main = g[0]
            links = " · ".join(
                f'<a href="{esc(rel(out, d.out))}"{lang_attr(d.lang)}>'
                f'{"עברית" if d.lang == "he" else "English" if d.lang == "en" else "פתיחה / Open"}</a>'
                for d in g)
            titles = " / ".join(dict.fromkeys(d.title for d in g))
            rows.append(f'<li><span class="item-title" dir="auto">{esc(titles)}</span> '
                        f'<span class="item-links">{links}</span> <code dir="ltr">{esc(key)}</code></li>')
        return f'<ul class="doc-list">{"".join(rows)}</ul>'

    def section_pages(self):
        specs = [
            ("site/blog/index.html", ["blog"], "בלוג", "Blog"),
            ("site/manuscript/index.html", ["manuscript", "paper"], "מאמר אקדמי", "Academic paper"),
            ("site/book/index.html", ["book"], "ספר", "Book"),
            ("site/research/index.html", ["research", "sources", "bibliography"], "מחקר וראיות", "Research"),
        ]
        for out, folders, he, en in specs:
            docs = [d for d in self.docs.values() if d.folder in folders]
            extra = ""
            if "research" in folders:
                links = [f'<li><a href="{esc(rel(out, "site/evidence.html"))}">מטריצת הראיות / Evidence matrix</a></li>']
                links += [f'<li><a href="{esc(rel(out, out_path(c)))}"><code dir="ltr">{esc(c)}</code></a></li>'
                          for c in self.csvs if c != "research/evidence_matrix.csv"]
                extra = f'<h2>טבלאות / Tables</h2><ul class="doc-list">{"".join(links)}</ul>'
            body = f'<h1>{bi(he, en)}</h1>{self.doc_list(out, docs)}{extra}'
            self.write(out, self.page(out, f"{he} / {en}", body))
        # project docs (root files) appear on the landing page; archive page:
        out = "site/archive.html"
        docs = [d for d in self.docs.values() if d.archived]
        body = ('<h1>ארכיון <span lang="en" dir="ltr" class="en-sub">/ Archive</span></h1>'
                '<p class="note">מסלולי הלמידה והמצגת הופסקו ב-13.12.2026; החומר נשמר לתיעוד בלבד. '
                '<span lang="en" dir="ltr">The learning and presentation tracks were discontinued; '
                'material is preserved for the record.</span></p>' + self.doc_list(out, docs))
        self.write(out, self.page(out, "ארכיון / Archive", body))
        out = "site/pending.html"
        self.write(out, self.page(out, "בהכנה / In preparation", "<h1>" + bi("בהכנה", "In preparation") + "</h1>" + prep_html()))

    def downloads_page(self):
        out = "site/downloads.html"
        files = sorted(list(self.docs) + self.csvs)
        rows = "".join(f'<li><a href="{BLOB_URL}{esc(f)}" dir="ltr"><code>{esc(f)}</code></a></li>' for f in files)
        body = ("<h1>" + bi("קבצי מקור", "Source files") + "</h1>"
                '<p>כל קובצי המקור (Markdown ו-CSV) זמינים להורדה ולצפייה ב-GitHub, כולל היסטוריית גרסאות. '
                '<span lang="en" dir="ltr">All source files are available on GitHub with full version history. '
                'Use “Raw” or “Download” on each file page; any page here can also be printed / saved as PDF.</span></p>'
                f'<ul class="doc-list files">{rows}</ul>')
        self.write(out, self.page(out, "קבצי מקור / Source files", body))

    # -- evidence matrix and other CSV tables
    def table_page(self, csv_path: str, out: str, title_he: str, title_en: str, intro: str = ""):
        p = self.root / csv_path
        if not p.is_file():
            body = "<h1>" + bi(title_he, title_en) + "</h1>" + prep_html()
            self.write(out, self.page(out, f"{title_he} / {title_en}", body))
            return
        with p.open(encoding="utf-8-sig", newline="") as f:
            rows = [r for r in csv.reader(f) if any(c.strip() for c in r)]
        if not rows:
            body = "<h1>" + bi(title_he, title_en) + "</h1>" + prep_html()
            self.write(out, self.page(out, f"{title_he} / {title_en}", body))
            return
        header, data = rows[0], rows[1:]
        width = max([len(header)] + [len(r) for r in data])
        if width > len(header) and header and header[-1] == "verification_status" and "relates_to" not in header:
            header = header + ["relates_to"]
        header = header + [f"col{i + 1}" for i in range(len(header), width)]
        data = [r + [""] * (width - len(r)) for r in data]
        filters = ""
        for col in ("relates_to",):  # short categorical columns get a dropdown
            if col in header:
                i = header.index(col)
                vals = sorted({v.strip() for r in data for v in re.split(r"[;|]", r[i]) if v.strip()})
                if vals:
                    opts = "".join(f'<option value="{esc(v)}">{esc(v)}</option>' for v in vals)
                    filters += (f'<label>{esc(col)} <select data-col="{i}"><option value="">הכול / All</option>'
                                f'{opts}</select></label>')
        ths = "".join(
            f'<th scope="col" aria-sort="none"><button type="button" data-col="{i}">{esc(h.replace("_", " "))}</button></th>'
            for i, h in enumerate(header))
        trs = []
        for r in data:
            cells = []
            for i, c in enumerate(r):
                c = c.strip()
                if re.match(r"^https?://\S+$", c):
                    cells.append(f'<td dir="ltr"><a href="{esc(c)}">{esc(c)}</a></td>')
                else:
                    cells.append(f'<td dir="auto">{esc(c)}</td>')
            trs.append("<tr>" + "".join(cells) + "</tr>")
        body = f"""<h1>{bi(title_he, title_en)}</h1>
{intro}
<div class="table-tools" role="search">
  <label>סינון / Filter <input type="search" id="tfilter" placeholder="טקסט חופשי / free text"></label>
  {filters}
  <span id="tcount" aria-live="polite"></span>
</div>
<div class="table-wrap" dir="ltr" tabindex="0" role="region" aria-label="{esc(title_en)}">
<table class="data" id="dtable" lang="en" dir="ltr"><thead><tr>{ths}</tr></thead><tbody>{''.join(trs)}</tbody></table>
</div>
<p class="source-link"><a href="{BLOB_URL}{esc(csv_path)}">CSV ב-GitHub / CSV on GitHub: <code dir="ltr">{esc(csv_path)}</code></a></p>"""
        self.write(out, self.page(out, f"{title_he} / {title_en}", body, scripts=f"<script>{TABLE_JS}</script>\n",
                                  page_class="wide"))

    # -- search
    def search(self):
        index = []
        for d in sorted(self.docs.values(), key=lambda d: d.path):
            index.append({
                "t": d.title, "u": d.out[len("site/"):], "p": d.path, "l": d.lang,
                "a": d.archived, "x": strip_tags(d.html),
            })
        ev = self.root / "research/evidence_matrix.csv"
        if ev.is_file():
            index.append({"t": "מטריצת הראיות / Evidence matrix", "u": "evidence.html",
                          "p": "research/evidence_matrix.csv", "l": "en", "a": False,
                          "x": re.sub(r"\s+", " ", ev.read_text(encoding="utf-8", errors="replace"))})
        self.write("site/search-index.json", json.dumps(index, ensure_ascii=False, separators=(",", ":")))
        out = "site/search.html"
        body = """<h1>חיפוש <span lang="en" dir="ltr" class="en-sub">/ Search</span></h1>
<form class="search-form" role="search" onsubmit="return false">
  <label for="q">חיפוש בכל החומרים / Search all materials</label>
  <input id="q" type="search" autocomplete="off" placeholder="מונח, מקור, חוקר… / term, source, author…">
  <label class="inline"><input type="checkbox" id="arch"> כולל ארכיון / include archive</label>
</form>
<p id="count" aria-live="polite"></p>
<ol id="results" class="results"></ol>
<noscript><p>החיפוש דורש JavaScript. <a href="downloads.html">רשימת כל הקבצים / All files</a></p></noscript>"""
        self.write(out, self.page(out, "חיפוש / Search", body, scripts=f"<script>{SEARCH_JS}</script>\n"))

    # -- landing
    def landing(self):
        out = "index.html"
        blog, paper, comp = self.blog(), self.paper(), self.comparison()
        book_docs = [d for d in self.docs.values() if d.folder == "book"]
        ev_exists = (self.root / "research/evidence_matrix.csv").is_file()

        def pair_links(doc: Doc | None) -> str:
            if doc is None:
                return ""
            ds = [doc] + ([doc.alt] if doc.alt else [])
            ds.sort(key=lambda d: {"he": 0, "": 1, "en": 2}[d.lang])
            return " · ".join(
                f'<a href="{esc(d.out)}">{"עברית" if d.lang == "he" else "English" if d.lang == "en" else "פתיחה / Open"}</a>'
                for d in ds)

        def card(he, en, desc_he, desc_en, links, primary=False):
            cls = "card primary" if primary else "card"
            if not links:
                links = '<span class="badge">בהכנה / In preparation</span>'
                cls += " pending"
            return (f'<li class="{cls}"><h3>{esc(he)} <span lang="en" dir="ltr" class="en-sub">{esc(en)}</span></h3>'
                    f'<p class="he-only">{esc(desc_he)}</p><p class="en-only" lang="en" dir="ltr">{esc(desc_en)}</p>'
                    f'<p class="card-links">{links}</p></li>')

        rec, bib, st = self.recommendations(), self.bibliography(), self.status()
        cards = [
            card("בלוג", "Blog", "המאמר הציבורי התמציתי, מוכן לפרסום.", "The concise, publication-ready blog post.",
                 pair_links(blog), primary=True),
            card("מאמר אקדמי", "Academic paper", "המאמר המדעי: מסגרת, ספרות, השערות ומגבלות.",
                 "The academic paper: framework, literature, hypotheses and limitations.", pair_links(paper)),
            card("ספר", "Book", "פרקי הספר בעברית ובאנגלית.", "Book chapters in Hebrew and English.",
                 f'<a href="site/book/index.html">כל הפרקים / All chapters ({len(book_docs)})</a>' if book_docs else ""),
            card("השוואה בינלאומית", "International comparison", "דמות הבוגר במדינות ובמסגרות שונות.",
                 "Graduate profiles across countries and frameworks.", pair_links(comp)),
            card("דמות הבוגר", "Graduate profile", "עשרת היסודות — העוגן של המודל כולו.",
                 "The ten foundations — the anchor of the whole framework.", '<a href="#profile">עשרת היסודות / Ten foundations</a>'),
            card("המלצות מעשיות", "Practical recommendations", "יוזמות שאפשר להתחיל בהן כבר היום.",
                 "Initiatives that can start today.", pair_links(rec)),
            card("ראיות מחקריות", "Research evidence", "מטריצת הראיות והערות המחקר.",
                 "The evidence matrix and research notes.",
                 ('<a href="site/evidence.html">מטריצת הראיות / Evidence matrix</a> · ' if ev_exists else "")
                 + '<a href="site/research/index.html">הערות מחקר / Notes</a>'),
            card("ביבליוגרפיה", "Bibliography", "רשימת המקורות.", "List of sources.", pair_links(bib)),
            card("סטטוס הפרויקט", "Project status", "מה הושלם ומה בהמשך.", "What is done and what is next.",
                 pair_links(st) + (' · <a href="site/PROJECT_PLAN.html">תוכנית / Plan</a>' if "PROJECT_PLAN.md" in self.docs else "")),
        ]
        found = "".join(
            f'<li><span class="he-only">{esc(he)}</span><span class="en-only" lang="en" dir="ltr">{esc(en)}</span></li>'
            for he, en in FOUNDATIONS)
        steps = "".join(
            f'<li><span class="he-only">{esc(he)}</span><span class="en-only" lang="en" dir="ltr">{esc(en)}</span></li>'
            for he, en in FRAMEWORK)
        archive = [d for d in self.docs.values() if d.archived]
        project = [self.docs[f] for f in ROOT_FILES if f in self.docs]
        project_links = " · ".join(f'<a href="{esc(d.out)}" dir="ltr">{esc(d.path)}</a>' for d in project)
        body = f"""
<section class="hero">
  <p class="eyebrow"><span class="he-only">מחקר בתהליך</span><span class="en-only" lang="en" dir="ltr">Research in progress</span></p>
  <h1><span lang="he" dir="rtl">חדשנות בתוך אילוצים</span><span class="title-en" lang="en" dir="ltr">Innovation Within Constraints</span></h1>
  <blockquote class="thesis">
    <p class="he-only" lang="he" dir="rtl">{esc(THESIS_HE)}</p>
    <p class="en-only" lang="en" dir="ltr">{esc(THESIS_EN)}</p>
  </blockquote>
  <div class="lang-toggle" role="group" aria-label="שפה / Language">
    <button type="button" data-show="he" aria-pressed="true">עברית</button>
    <button type="button" data-show="en" aria-pressed="false" lang="en">English</button>
    <button type="button" data-show="both" aria-pressed="false">שתיהן / Both</button>
  </div>
</section>

<section aria-labelledby="h-outputs">
  <h2 id="h-outputs"><span class="he-only">התוצרים</span><span class="en-only" lang="en" dir="ltr">Outputs</span></h2>
  <ul class="cards">{''.join(cards)}</ul>
</section>

<section id="profile" aria-labelledby="h-profile">
  <h2 id="h-profile"><span class="he-only">דמות הבוגר — עשרה יסודות</span><span class="en-only" lang="en" dir="ltr">Graduate profile — ten foundations</span></h2>
  <ol class="foundations">{found}</ol>
</section>

<section id="framework" aria-labelledby="h-framework">
  <h2 id="h-framework"><span class="he-only">המסגרת</span><span class="en-only" lang="en" dir="ltr">The framework</span></h2>
  <ol class="flow">{steps}</ol>
  <p class="loop-note"><span class="he-only">↺ הראיות מוזנות חזרה לבחינת ההתאמה לדמות הבוגר בכל איטרציה.</span><span class="en-only" lang="en" dir="ltr">↺ Evidence feeds back into checking alignment with the graduate profile at every iteration.</span></p>
</section>

<section aria-labelledby="h-more" class="more">
  <h2 id="h-more"><span class="he-only">עוד</span><span class="en-only" lang="en" dir="ltr">More</span></h2>
  <p><a href="site/search.html">חיפוש / Search</a> · <a href="site/downloads.html">קבצי מקור להורדה / Source files</a> · {project_links}</p>
  <details class="archive-box"><summary>ארכיון ({len(archive)}) <span lang="en" dir="ltr">/ Archive</span></summary>
    <p class="note">מסלולי הלמידה והמצגת הופסקו; נשמרו לתיעוד. <span lang="en" dir="ltr">Learning and presentation tracks are discontinued and kept for the record.</span></p>
    {self.doc_list(out, archive)}
  </details>
</section>"""
        noscript = '<noscript><style>.en-only{display:revert!important}.lang-toggle{display:none}</style></noscript>\n'
        self.write(out, self.page(out, "דף הבית / Home", body, extra_head=noscript,
                                  scripts=f"<script>{TOGGLE_JS}</script>\n", page_class="landing show-he"))

    # -- build
    def build(self):
        site = self.root / "site"
        if site.exists():
            shutil.rmtree(site)
        site.mkdir()
        for d in self.docs.values():
            self.render_doc(d)
        for d in self.docs.values():
            self.doc_page(d)
        self.section_pages()
        self.book_pages()
        self.downloads_page()
        self.table_page("research/evidence_matrix.csv", "site/evidence.html", "מטריצת הראיות", "Evidence matrix",
                        '<p>כל טענה עם מקור, סוג מחקר, חוזק ראיות, מגבלות וראיות נגד. לחצו על כותרת עמודה למיון. '
                        '<span lang="en" dir="ltr">Each claim with source, design, strength, limitations and '
                        'counterevidence. Click a column header to sort.</span></p>')
        for c in self.csvs:
            if c != "research/evidence_matrix.csv":
                self.table_page(c, out_path(c), Path(c).stem, Path(c).stem)
        self.search()
        self.landing()
        self.write("site/style.css", CSS)
        self.write(".nojekyll", "")
        return self.written


def lang_attr(lang: str) -> str:
    return f' lang="{lang}"' if lang else ""


def prep_html() -> str:
    return '<p class="badge pending-note">בהכנה <span lang="en" dir="ltr">/ In preparation</span></p>'


# --------------------------------------------------------------------------- assets
TOGGLE_JS = r"""
(function(){var b=document.body,btns=document.querySelectorAll('.lang-toggle button');
function set(v){b.classList.remove('show-he','show-en','show-both');b.classList.add('show-'+v);
btns.forEach(function(x){x.setAttribute('aria-pressed',x.dataset.show===v?'true':'false')});
try{localStorage.setItem('iwc-lang',v)}catch(e){}}
btns.forEach(function(x){x.addEventListener('click',function(){set(x.dataset.show)})});
try{var s=localStorage.getItem('iwc-lang');if(s)set(s)}catch(e){}})();
"""

TABLE_JS = r"""
(function(){var t=document.getElementById('dtable');if(!t)return;var tb=t.tBodies[0],rows=[].slice.call(tb.rows);
var q=document.getElementById('tfilter'),sel=[].slice.call(document.querySelectorAll('.table-tools select')),cnt=document.getElementById('tcount');
function apply(){var s=q.value.trim().toLowerCase(),n=0;rows.forEach(function(r){var ok=!s||r.textContent.toLowerCase().indexOf(s)>-1;
sel.forEach(function(x){if(x.value&&r.cells[x.dataset.col].textContent.split(/[;|]/).map(function(v){return v.trim()}).indexOf(x.value)<0)ok=false});
r.hidden=!ok;if(ok)n++});cnt.textContent=n+' / '+rows.length}
q.addEventListener('input',apply);sel.forEach(function(x){x.addEventListener('change',apply)});
[].slice.call(t.tHead.querySelectorAll('button')).forEach(function(btn){btn.addEventListener('click',function(){
var c=+btn.dataset.col,th=btn.parentNode,asc=th.getAttribute('aria-sort')!=='ascending';
[].slice.call(t.tHead.rows[0].cells).forEach(function(h){h.setAttribute('aria-sort','none')});th.setAttribute('aria-sort',asc?'ascending':'descending');
rows.sort(function(a,b){var x=a.cells[c].textContent.trim(),y=b.cells[c].textContent.trim();return (asc?1:-1)*x.localeCompare(y,undefined,{numeric:true,sensitivity:'base'})});
rows.forEach(function(r){tb.appendChild(r)})})});apply()})();
"""

SEARCH_JS = r"""
(function(){var data=null,q=document.getElementById('q'),arch=document.getElementById('arch'),out=document.getElementById('results'),cnt=document.getElementById('count');
function norm(s){return (s||'').toLowerCase().replace(/[֑-ׇ]/g,'')}
function el(t,txt){var e=document.createElement(t);if(txt!=null)e.textContent=txt;return e}
function run(){if(!data)return;var s=norm(q.value.trim());out.replaceChildren();
try{history.replaceState(null,'',s?'?q='+encodeURIComponent(q.value.trim()):location.pathname)}catch(e){}
if(!s){cnt.textContent='';return}var n=0;data.forEach(function(d){if(d.a&&!arch.checked)return;var tt=norm(d.t),tx=norm(d.x),i=tx.indexOf(s);
if(tt.indexOf(s)<0&&i<0)return;n++;var li=el('li'),a=el('a',d.t);a.href=d.u;a.dir='auto';li.appendChild(a);
var meta=el('small',d.p+(d.a?' · ארכיון / archive':''));meta.dir='ltr';li.appendChild(meta);
if(i>-1){var st=Math.max(0,i-80),sn=el('p');sn.dir='auto';sn.className='snippet';sn.appendChild(document.createTextNode((st?'…':'')+d.x.slice(st,i)));
var m=el('mark',d.x.slice(i,i+s.length));sn.appendChild(m);sn.appendChild(document.createTextNode(d.x.slice(i+s.length,i+s.length+120)+'…'));li.appendChild(sn)}
out.appendChild(li)});cnt.textContent=n+' תוצאות / results'}
q.addEventListener('input',run);arch.addEventListener('change',run);
var p=new URLSearchParams(location.search).get('q');if(p)q.value=p;
fetch('search-index.json').then(function(r){return r.json()}).then(function(j){data=j;run()}).catch(function(){cnt.textContent='לא ניתן לטעון את אינדקס החיפוש / Could not load the search index'})})();
"""

CSS = r"""/* Innovation Within Constraints — site stylesheet (generated by scripts/build_site.py) */
:root{--ink:#1d2733;--muted:#5b6775;--bg:#fafbfc;--panel:#fff;--line:#dfe4ea;--accent:#0f6e74;--accent-ink:#fff;--accent-soft:#e6f2f2;--focus:#e0a100;
--font:"Segoe UI","Noto Sans Hebrew","Noto Sans",Arial,"Helvetica Neue",sans-serif;--mono:ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;overflow-x:clip;background:var(--bg);color:var(--ink);font:1rem/1.7 var(--font)}
.wrap{max-width:62rem;margin-inline:auto;padding-inline:1rem}
body.wide .wrap{max-width:96rem}
a{color:var(--accent);text-underline-offset:.15em}
a:hover{text-decoration-thickness:2px}
:focus-visible{outline:3px solid var(--focus);outline-offset:2px;border-radius:2px}
.skip{position:absolute;inset-inline-start:0;top:-10rem;background:var(--ink);color:#fff;padding:.5rem 1rem;z-index:10}
.skip:focus{top:0}
code{font-family:var(--mono);font-size:.88em;background:#eef1f4;padding:.05em .3em;border-radius:3px}
pre{background:#f1f3f5;border:1px solid var(--line);border-radius:6px;padding:1rem;overflow:auto;direction:ltr;text-align:left}
pre code{background:none;padding:0}
img{max-width:100%;height:auto}
/* header */
.site-header{background:var(--panel);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:100;box-shadow:0 1px 4px rgba(0,0,0,.06)}
html{scroll-padding-top:7.5rem}
@media (max-width:40rem){.header-inner{padding-block:.4rem}.brand-en{display:none}html{scroll-padding-top:6rem}}
.chapter-nav{display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;margin:2rem 0 1rem;padding-top:1rem;border-top:1px solid var(--line)}
.chapter-nav a{display:block;max-width:48%;text-decoration:none;border:1px solid var(--line);border-radius:8px;padding:.6rem .9rem;background:var(--panel)}
.chapter-nav small{display:block;color:var(--muted)}
.book-toc{display:grid;grid-template-columns:repeat(auto-fit,minmax(18rem,1fr));gap:1.5rem}
.book-toc section{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:1rem 1.25rem}
.book-toc ol{padding-inline-start:1.4rem}
.book-toc li{margin:.35rem 0}
.chapter-break{border:0;border-top:2px solid var(--line);margin:3rem 0}
.header-inner{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.5rem;padding-block:.75rem}
.brand{font-weight:700;color:var(--ink);text-decoration:none;font-size:1.05rem;line-height:1.3}
.brand-en{display:block;font-weight:400;color:var(--muted);font-size:.85rem}
.lang-switch{border:1px solid var(--accent);border-radius:999px;padding:.2rem .8rem;text-decoration:none;font-size:.9rem}
.site-nav ul{list-style:none;margin:0;display:flex;gap:.25rem;overflow-x:auto;padding-block:.25rem .5rem;scrollbar-width:thin}
.site-nav a{display:block;white-space:nowrap;padding:.3rem .65rem;border-radius:6px;text-decoration:none;color:var(--ink);font-size:.95rem}
.site-nav a:hover{background:var(--accent-soft)}
.site-nav a[aria-current=page]{background:var(--accent);color:var(--accent-ink)}
main{padding-block:1.5rem 3rem;min-height:60vh}
/* typography */
h1{font-size:clamp(1.6rem,4.5vw,2.3rem);line-height:1.25;margin:.5rem 0 1rem}
h2{font-size:1.4rem;line-height:1.3;margin:2rem 0 .75rem}
h3{font-size:1.15rem;margin:1.5rem 0 .5rem}
.en-sub{color:var(--muted);font-weight:400;font-size:.8em}
.doc{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:1.25rem}
.doc h1:first-of-type{margin-top:0}
.doc blockquote,blockquote{margin:1rem 0;padding:.25rem 1rem;border-inline-start:4px solid var(--accent);background:var(--accent-soft);border-radius:4px}
.doc table,table.data{border-collapse:collapse;width:100%;font-size:.92rem;margin:1rem 0}
.doc table{display:block;overflow-x:auto}
th,td{border:1px solid var(--line);padding:.4rem .55rem;vertical-align:top;text-align:start}
th{background:#f0f3f6}
.footnote{font-size:.9rem;color:var(--muted)}
.crumbs{font-size:.9rem;margin-bottom:.75rem}
.toc{margin-bottom:1rem;background:#f5f7f9;border:1px solid var(--line);border-radius:8px;padding:.5rem .9rem}
.toc summary{cursor:pointer;font-weight:600}
.toc ul{margin:.5rem 0;padding-inline-start:1.2rem}
.toc .lvl1{margin-inline-start:1rem;font-size:.95em}
.source-link{font-size:.9rem;color:var(--muted)}
.note{background:#fff8e6;border:1px solid #f0dca6;padding:.5rem .8rem;border-radius:6px}
.badge{display:inline-block;background:#eef1f4;color:var(--muted);border-radius:999px;padding:.1rem .7rem;font-size:.85rem}
/* lists */
.doc-list{list-style:none;padding:0;margin:0;display:grid;gap:.5rem}
.doc-list li{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:.6rem .9rem;display:flex;flex-wrap:wrap;gap:.25rem .75rem;align-items:baseline}
.item-title{font-weight:600;flex:1 1 16rem}
.doc-list code{font-size:.78rem;color:var(--muted);background:none}
.doc-list.files li{padding:.3rem .7rem}
/* landing */
.hero{padding:1.5rem 0 .5rem}
.eyebrow{color:var(--accent);font-weight:600;margin:0;text-transform:uppercase;letter-spacing:.04em;font-size:.85rem}
[dir=rtl] .title-en{text-align:right}
.hero h1{font-size:clamp(2rem,7vw,3.2rem);margin:.25rem 0 1rem}
.title-en{display:block;text-align:start;font-size:.55em;color:var(--muted);font-weight:500}
.thesis{font-size:1.15rem;background:var(--panel);border-inline-start-width:6px;padding:1rem 1.25rem}
.thesis p{margin:.25rem 0}
.lang-toggle{display:flex;gap:.4rem;flex-wrap:wrap;margin-top:1rem}
.lang-toggle button,button{font:inherit;cursor:pointer;border:1px solid var(--accent);background:var(--panel);color:var(--accent);border-radius:999px;padding:.25rem .9rem}
.lang-toggle button[aria-pressed=true]{background:var(--accent);color:var(--accent-ink)}
.show-he .en-only{display:none}
.show-en .he-only{display:none}
.show-en .en-only{display:block}
.show-both .en-only{display:block;color:var(--muted)}
span.en-only,span.he-only{display:inline}
.show-he span.en-only,.show-en span.he-only{display:none}
.show-en span.en-only,.show-both span.en-only{display:inline}
.show-both span.en-only::before{content:" / "}
.cards{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr;gap:.9rem}
.card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:1rem 1.1rem;display:flex;flex-direction:column}
.card h3{margin:0 0 .35rem}
.card h3 .en-sub{display:block;font-size:.8rem}
.card p{margin:.2rem 0}
.card-links{margin-top:auto!important;padding-top:.5rem}
.card.primary{border:2px solid var(--accent);background:linear-gradient(0deg,var(--panel),var(--accent-soft))}
.card.pending{opacity:.8}
.foundations{display:grid;grid-template-columns:1fr;gap:.4rem;padding-inline-start:1.6rem}
.foundations li{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:.4rem .75rem}
.flow{list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:1.6rem;counter-reset:s}
.flow li{position:relative;background:var(--panel);border:2px solid var(--accent);border-radius:10px;padding:.7rem 1rem;text-align:center;font-weight:600;counter-increment:s}
.flow li:first-child{background:var(--accent);color:var(--accent-ink)}
.flow li:not(:last-child)::after{content:"↓";position:absolute;inset-inline-start:50%;bottom:-1.55rem;transform:translateX(-50%);color:var(--accent);font-size:1.2rem;line-height:1.5rem}
[dir=rtl] .flow li:not(:last-child)::after{transform:translateX(50%)}
.loop-note{text-align:center;color:var(--accent);font-weight:600}
.archive-box{margin-top:1rem;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:.5rem .9rem;font-size:.92rem}
.archive-box summary{cursor:pointer}
/* tables & search */
.table-tools{display:flex;flex-wrap:wrap;gap:.75rem;align-items:end;margin-bottom:.75rem}
.table-tools label{display:flex;flex-direction:column;font-size:.9rem}
input[type=search],select{font:inherit;padding:.45rem .6rem;border:1px solid #a9b4bf;border-radius:6px;background:#fff;min-width:14rem;max-width:100%}
.table-wrap{overflow:auto;max-height:80vh;border:1px solid var(--line);border-radius:8px;background:var(--panel)}
table.data{margin:0;font-size:.85rem}
table.data thead th{position:sticky;top:0;z-index:1;padding:0}
table.data th button{all:unset;display:block;cursor:pointer;padding:.45rem .55rem;font-weight:700;white-space:nowrap}
table.data th button:focus-visible{outline:3px solid var(--focus)}
table.data th[aria-sort=ascending] button::after{content:" ▲"}
table.data th[aria-sort=descending] button::after{content:" ▼"}
table.data td{min-width:9rem}
.search-form{display:flex;flex-direction:column;gap:.4rem;max-width:40rem}
.search-form input[type=search]{width:100%}
.search-form .inline{font-size:.9rem}
.results{padding-inline-start:1.4rem}
.results li{margin-bottom:1rem}
.results small{display:block;color:var(--muted)}
.snippet{margin:.2rem 0;font-size:.92rem}
mark{background:#ffe58a}
/* footer */
.site-footer{border-top:1px solid var(--line);background:var(--panel);font-size:.9rem;color:var(--muted)}
.site-footer p{margin:.6rem 0}
/* larger screens */
@media (min-width:40rem){.wrap{padding-inline:1.5rem}.doc{padding:1.75rem 2rem}
.cards{grid-template-columns:repeat(2,1fr)}.foundations{grid-template-columns:repeat(2,1fr)}}
@media (min-width:60rem){.cards{grid-template-columns:repeat(3,1fr)}
.flow{flex-direction:row;gap:1.6rem;align-items:stretch}.flow li{flex:1;display:flex;align-items:center;justify-content:center}
.flow li:not(:last-child)::after{content:"→";bottom:auto;top:50%;inset-inline-start:auto;inset-inline-end:-1.5rem;transform:translateY(-50%)}
[dir=rtl] .flow li:not(:last-child)::after{content:"←";transform:translateY(-50%)}}
@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
/* print / save as PDF */
@media print{
  @page{margin:18mm}
  body{background:#fff;font-size:11pt;color:#000}
  .site-header .site-nav,.skip,.lang-switch,.lang-toggle,.toc,.table-tools,.search-form,.crumbs{display:none!important}
  .site-header{border:0}.wrap,body.wide .wrap{max-width:none;padding:0}
  .doc,.card,.foundations li,.flow li{border:0;padding:0;background:none;box-shadow:none}
  .doc a[href^="http"]::after{content:" (" attr(href) ")";font-size:.8em;color:#444;word-break:break-all}
  h1,h2,h3{break-after:avoid}table,pre,blockquote,li{break-inside:avoid}
  .table-wrap{max-height:none;overflow:visible;border:0}table.data thead th{position:static}
  .show-he .en-only{display:none}
}
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[1]), help="repository root")
    args = ap.parse_args()
    site = Site(Path(args.root).resolve())
    written = site.build()
    print(f"Built {len(written)} files from {len(site.docs)} Markdown + {len(site.csvs)} CSV sources in {args.root}")


if __name__ == "__main__":
    main()
