# AI and STEM education: evidence synthesis for a universal Compass Level 1–2 graduate target
Date: 2026-12-13. Status: working synthesis built on `research/evidence_matrix.csv` (AI02–AI25) and `research/evidence_matrix.csv` (AI01). It is not a systematic review, and no reproducible search protocol was used. Verification levels for each claim are recorded in the CSV. Claims checked only at search-result level are marked *(unverified)*.

## 1. The normative question comes before the empirical one
The project proposes that every graduate should reach Level 1 (critical, safe, ethical use) and Level 2 (practical collaborative work with AI: defining tasks, giving feedback, correcting output, domain depth, systems thinking, coding and API integration) of the Israeli AI Education Compass (GP06). That choice is normative. No study can show that a graduate *should* have these competencies. Evidence can only inform three narrower questions: (a) whether the target fits international reference frameworks, (b) whether it is attainable for all students without displacing core learning, and (c) whether its attainment can be validly assessed.

## 2. Support from international frameworks
The main reference frameworks support a universal Level 1. They give only partial support for a universal Level 2.

- **UNESCO's student framework** (AI02) sets out four aspects: human-centred mindset, ethics of AI, AI techniques and applications, and AI system design. Each runs across three levels: Understand, Apply and Create. Compass Level 1 maps roughly onto Understand/Apply in the mindset and ethics aspects. Level 2's coding, API integration and system building correspond to Apply/Create in "AI system design". UNESCO presents these as progression levels that countries adapt. It does not state them as a minimum for every learner. The project's universal Level 2 target is therefore more ambitious than UNESCO's framing. The project should say this explicitly rather than claim UNESCO alignment.
- **The EC/OECD AI Literacy Framework** (AI04, final version published 17 June 2026) targets all primary and secondary learners. I could not verify its domains and competence list in this session. Before we claim overlap, the Compass Level 2 technical strand (coding, APIs) needs to be checked against it.
- **Long & Magerko (AI05), Ng et al. (AI06), AI4K12's Five Big Ideas (AI07) and Digital Promise (AI08)** all define AI literacy as a general-public competence. They stress understanding, evaluation and ethical use. They are conceptual and largely predate generative AI. They support the *universality* of something like Level 1. They do not show that system building is achievable for everyone.
- **Policy momentum** is real but tells us nothing about effectiveness. China issued national guidance in 2025 and Beijing made AI instruction compulsory (AI21). The US issued Executive Order 14277 (AI23). Estonia launched AI Leap (AI24). Israel's Ministry of Education has published AI indicators and rubrics (AI25). South Korea is a counter-case (AI22, *unverified details*): it downgraded AI digital textbooks to "educational materials" within months of rollout. The lesson for this project's evolutionary, constraint-aware framework is that top-down, technology-first mandates can be reversed when teacher readiness, content quality and public trust lag.

## 3. Empirical evidence: AI can help learning, but design decides
- **Benefit under strong pedagogical design.** In a Harvard physics randomized crossover trial (AI09), a GPT-4 tutor that was scaffolded, built on expert-written solutions and aligned with active-learning principles produced short-term gains of about 0.63 SD over in-class active learning, in less time. The limitations are substantial: one elite institution, two lessons, ceiling effects, no retention measure, and tests capped at Bloom's "analyze".
- **Harm without guardrails.** Bastani et al. (AI01) found that unrestricted GPT access in Turkish high-school mathematics improved assisted practice performance but lowered later unassisted exam performance. A guardrailed tutor avoided the harm but did not improve independent exam results.
- **Products versus learning.** Fan et al. (AI12) found that ChatGPT support raised essay scores without improving knowledge gain or transfer. The Deng et al. meta-analysis (AI11, 69 studies) reports positive pooled effects. Its own authors warn that many post-tests measured AI-assisted *output* rather than learning, that studies were underpowered and that novelty effects are likely.
- **Fragility.** The widely cited Wang & Fan (2025) meta-analysis (g = 0.867) was **retracted in May 2026** (AI10). The project must not cite it as support. Its retraction is itself a warning that early effect sizes are inflated.

**Implication:** The evidence supports AI as a *designed learning partner*. It does not support the view that exposure to AI tools builds competence. A Level 2 target has to specify the learning design (scaffolding, guardrails, independent practice), not just tool access.

## 4. Cognitive offloading risks
Risko & Gilbert (AI13) define cognitive offloading as reducing internal cognitive demand through external action or tools. Offloading is neither good nor bad in itself. It frees capacity, but when used habitually it can hollow out the skills it replaces. The generative-AI evidence is suggestive but weak in design:
- Gerlich (AI14, n = 666, cross-sectional) reports a negative association between AI use and critical thinking, mediated by offloading and strongest in 17–25-year-olds. The data are correlational and self-reported, and the paper has a 2025 correction.
- Lee et al. (AI16, 319 knowledge workers) found that higher confidence in AI predicted less critical thinking. Higher confidence in one's own ability, and in one's ability to evaluate AI, predicted more. The study is self-reported and non-causal.
- Kosmyna et al. (AI15) is an **unreviewed arXiv preprint** (n = 54; 18 in the crossover session). It reports weaker neural connectivity and lower recall of one's own essay after LLM use. It should be cited only as a hypothesis-generating preprint.
- Bastani (AI01) and Fan (AI12) give the strongest causal signals that assisted performance can mask a lack of learning.

**Implication for the Compass:** Level 2 competencies such as defining tasks, giving feedback and correcting output are themselves metacognitive. If students exercise them *before* they have domain schemas, they risk practising delegation instead of judgment. A stage-adapted sequence is warranted: knowledge first, then supervised AI collaboration, then independent AI-augmented design. The project's own constraint ("adapted to educational stage without silently dropping practical competencies") is consistent with this.

## 5. Why domain knowledge stays central
- In the Dell'Acqua et al. field experiment (AI17, 758 consultants), AI raised productivity and quality inside its capability frontier. Outside that frontier it made correct answers about 19 percentage points less likely. The frontier is jagged and invisible, so recognising when AI is wrong requires domain expertise.
- Lee et al. (AI16) link the ability to evaluate AI output to self-confidence grounded in competence.
- The expertise-reversal effect (AI18) suggests that the same AI scaffold can help novices and hinder experts, or the reverse. Applying this to AI is our inference.

This supports the Compass's own pairing of Level 2 with "domain depth and systems thinking". The project's framing is defensible: AI competence *extends* disciplinary STEM knowledge and does not replace it. It also means a universal Level 2 target cannot be met through a stand-alone AI course. It has to be embedded in subject learning, which raises the demands on teacher development (AI03; PD01).

## 6. Assessment implications
- Product-only assessment is no longer valid evidence of individual capability when AI is available (AI01, AI11, AI12). TEQSA's expert guidance (AI19) recommends five things: assessing appropriate AI engagement, designing assessment programme-wide, evidencing the learning *process*, defining acceptable AI collaboration, and securing a few high-stakes certification points.
- The AI Assessment Scale (AI20) gives teachers a vocabulary for permitted AI use. Self-declared levels cannot guarantee validity, so critics argue for structural, supervised checkpoints *(critique not verified this session)*.
- For the graduate profile, this suggests a paired design. Assess Level 1–2 competencies *with* AI, through process traces, critique of flawed AI output and design tasks. Separately, assess core disciplinary knowledge *without* AI under secured conditions. A graduate counts as meeting the target only if both are met. This is consistent with H05 and the project's insistence that academic attainment is "necessary, not sufficient".

## 7. Bottom line
- **Level 1 for all:** well supported normatively by every major framework, with no evidence against it.
- **Level 2 for all:** normatively defensible and directionally consistent with UNESCO's "Apply/Create" and with labour-market evidence on expert–AI complementarity. There is **no direct evidence** that every student can attain it, especially the coding/API strand, and no evidence on equity effects or curriculum displacement. The project should present universal Level 2 as a proposal to be tested, specify stage-appropriate versions, and plan evaluation with delayed, AI-free transfer measures.
- **Risks to manage:** cognitive offloading (moderate, mostly correlational evidence), inflated early effect sizes (one retraction), and assessment validity.

## Open verification tasks
EC/OECD AILit domains; UNESCO teacher framework aspects; Korea rollback reasons; China hours requirement; US EO provisions; Estonia scope; Israel MoE documents' status; Corbin, Dawson & Liu (2025) "Talk is cheap"; the Wang & Fan retraction notice itself.
