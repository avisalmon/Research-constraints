# Project status / סטטוס הפרויקט

_Last updated: 2026-12-13 (Claude Code session). Earlier status entries are preserved in Git history._

## Active deliverables / תוצרים פעילים

| Deliverable | Files | State |
|---|---|---|
| A. Blog / בלוג | `blog/blog-he.md`, `blog/blog-en.md` | **Complete draft for author approval.** Based on the verified original (2026-12-11): nine original foundations + AI competence (10th), five constraints, ten recommendations (10th open to teachers), evolutionary strategy section, 7 sources. Not published externally. |
| B. Paper / מאמר | `manuscript/paper-en.md` (~8,000 words body), `manuscript/paper-he.md` | **Complete first draft (EN + HE)**, conceptual-framework paper, APA 7, Journal of Educational Change style. 5 references still marked `[verify]` (17 more checked against accessible texts on 2026-12-21, see research/source-verification.md; 22 bibliographic marks resolved against Crossref metadata on 2026-12-19 and 3 more — Deng 2013, Goodhart pp. 91–121, Huang 2017 — on 2026-12-20; Compass authors added from its title page, date still unstated; the rest need full-text reading or a primary source). Claim IDs in brackets are for traceability and will be removed before submission. |
| C. Book / ספר | `book/00-outline-*`, chapters 01–06 (HE+EN), `book/graduate-profile-comparison-*` | **Outline + nine drafted chapters (1–7, 9, 10) + comparative chapter 8 (HE+EN)**, ~3,500–7,500 words each. Preface and appendices A–C drafted (Appendix A generated from `research/evidence_matrix.csv` by `scripts/build_appendix_a.py`). |
| D. Website / אתר | `index.html`, `site/`, `scripts/build_site.py` | **New bilingual generator** (RTL/LTR, per-page HTML, search, evidence table, bibliography, archive). Built by GitHub Action on push. |

## Evidence base / בסיס הראיות
- `research/evidence_matrix.csv` — single master matrix, 122 records (A, T, PD, IM, OR, AI, S, C IDs) with verification level per record. Stream CSVs were merged into it.
- `research/comparison-evidence.md` — GP01–GP35 graduate-profile sources (13 jurisdictions/frameworks).
- `BIBLIOGRAPHY.md` — generated from the matrix.
- `research/source-verification.md` — primary sources S01–S03 read directly.
- Syntheses: `research/synthesis-assessment-teachers.md`, `research/synthesis-ai.md`, `research/originality-analysis.md`; `research/journal-options.md`.

## Key findings / ממצאים מרכזיים
1. **Originality:** no single component is new; the integration is partly new. Defensible contribution: (a) a non-compensatory initiative gate tied to the graduate profile and named constraints; (b) isomorphic teacher development as the scaling mechanism; (c) a periphery-to-core hypothesis under high-stakes exams. Closest precedents: OECD Teaching Compass 2025, NPDL (Fullan et al. 2018), Battelle Portrait of a Graduate, Israel MoE Experiments & Initiatives unit.
2. **AI Compass (author decision 2026-12-13):** the graduate target is Compass Level 1 (User level) only, with the Compass's Level-1 emphases; this matches the Compass, which addresses Level 1 to the whole population. Level 2 is assigned to professionals and is not part of the graduate profile. Universal Level 1 is well supported by international frameworks; the open issues are cognitive offloading, teacher capacity and valid assessment of critical use.
3. **Constraints:** C2 (assessing human qualities) has the strongest support. C5 needs nuance: high stakes also produced real gains in some studies (Dee & Jacob 2011; Deming et al. 2016). C3 and C4 rest on indirect or older evidence.
4. **Armony & Hazzan (pp. 62–68) verified:** the system leaves the technical-vs-symbolic contradiction to teachers ("double talk"). They expect radical change; the project proposes evolutionary change. The tension is addressed in the paper and in book chapter 2.
5. **Retracted source:** Wang & Fan (2025) ChatGPT meta-analysis was retracted (May 2026). Do not cite as support.
6. **Journals:** top candidates are Journal of Educational Change, The Curriculum Journal, Policy Futures in Education. Taylor & Francis AI policy (Nov 2026) is high-risk for AI-assisted drafting. Nothing submitted.

## Blockers and decisions for the author / חסמים והחלטות
- Approve or edit the blog before external publication.
- Confirm the Compass author list and date from its title page; confirm the Hebrew ISBN of Armony & Hazzan (2026).
- Decide on the AI-assistance disclosure wording and choose a target journal.
- Verify the `[verify]` references against full text before submission.

## Archived / בארכיון
`learning/` and `presentation/` are discontinued (preserved, not developed).

## Next / הבא
Author review of the book preface and appendices; author review of blog and chapters; full-text verification of `[verify]` references; manual check of comparison quotations.
