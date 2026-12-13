# Project status / סטטוס הפרויקט

_Last updated: 2026-12-13 (Claude Code session). Earlier status entries are preserved in Git history._

## Active deliverables / תוצרים פעילים

| Deliverable | Files | State |
|---|---|---|
| A. Blog / בלוג | `blog/blog-he.md`, `blog/blog-en.md` | **Complete draft for author approval.** Based on the verified original (2026-12-11): nine original foundations + AI competence (10th), five constraints, ten recommendations (10th open to teachers), evolutionary strategy section, 7 sources. Not published externally. |
| B. Paper / מאמר | `manuscript/paper-en.md` (~8,000 words body) | **Complete first draft (EN)**, conceptual-framework paper, APA 7, Journal of Educational Change style. 49 references marked `[verify]`. Hebrew version: pending. Claim IDs in brackets are for traceability and will be removed before submission. |
| C. Book / ספר | `book/00-outline-*`, chapters 01–06 (HE+EN), `book/graduate-profile-comparison-*` | **Outline + six drafted chapters + comparative chapter (HE+EN)**, ~3,500–7,500 words each. Chapters 7, 9, 10 planned. |
| D. Website / אתר | `index.html`, `site/`, `scripts/build_site.py` | **New bilingual generator** (RTL/LTR, per-page HTML, search, evidence table, bibliography, archive). Built by GitHub Action on push. |

## Evidence base / בסיס הראיות
- `research/evidence_matrix.csv` — single master matrix, 122 records (A, T, PD, IM, OR, AI, S, C IDs) with verification level per record. Stream CSVs were merged into it.
- `research/comparison-evidence.md` — GP01–GP35 graduate-profile sources (13 jurisdictions/frameworks).
- `BIBLIOGRAPHY.md` — generated from the matrix.
- `research/source-verification.md` — primary sources S01–S03 read directly.
- Syntheses: `research/synthesis-assessment-teachers.md`, `research/synthesis-ai.md`, `research/originality-analysis.md`; `research/journal-options.md`.

## Key findings / ממצאים מרכזיים
1. **Originality:** no single component is new; the integration is partly new. Defensible contribution: (a) a non-compensatory initiative gate tied to the graduate profile and named constraints; (b) isomorphic teacher development as the scaling mechanism; (c) a periphery-to-core hypothesis under high-stakes exams. Closest precedents: OECD Teaching Compass 2025, NPDL (Fullan et al. 2018), Battelle Portrait of a Graduate, Israel MoE Experiments & Initiatives unit.
2. **AI Compass:** the Compass assigns Level 2 to professionals; universal Levels 1–2 for every graduate is the author's extension. Level 1 universality is well supported; universal Level 2 is normatively defensible but has no direct evidence.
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
Hebrew paper; book chapters 7 (AI and the Compass), 9 (from pilot to system), 10 (risks and research agenda); full-text verification of `[verify]` references; manual check of comparison quotations.
