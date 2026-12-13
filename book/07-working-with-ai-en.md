# Chapter 7. Working with AI: The Graduate and the Compass

*Draft chapter, December 2026. Labels: **evidence** (empirical findings, with design and limits stated), **theory** (an argument or model), **policy** (a framework or official document, which states intentions rather than effects), **proposal** (the author's normative recommendation, to be piloted), **hypothesis** (a testable claim). Claim IDs in square brackets point to the project's evidence files. **Disclosure:** Avi Salmon is a co-author of the AI Education Compass discussed in this chapter.*

## Three confident explanations

Return to the scene that opened Chapter 4. Students are building a weather station with sensors, a microcontroller and an AI assistant that helps them write code. The humidity readings drift every evening. Asked why, the assistant offers three confident explanations that contradict one another.

The scene is hypothetical, but it holds the argument of this chapter. One student copies the first explanation into the project log. A second asks again, gets a fourth explanation and gives up. A third notices that the explanations cannot all be true. She remembers from physics that relative humidity depends on temperature, and checks whether the sensor sits near something that warms up in the evening. She asks the assistant for a short script that plots humidity against temperature, reads it before running it, finds that it uses the wrong time zone, fixes it, and only then looks at the graph. Then she tells her teammates what she found and what she still does not know.

All three "used AI." Only the third showed what this book means by competence in working with AI: directing the tool, supervising it, evaluating its output against knowledge she already had, correcting it, working with people as well as with a machine, and keeping judgment and responsibility for herself. None of it would have been possible without the physics.

## Why a tenth foundation, and why it is not the first

The original essay listed nine foundations; competence in working with AI was added as the tenth by the author's decision while preparing this book [S01]. But AI already ran through the essay. Under independent learning, it says that advanced use of AI tools is now a significant part of learning on one's own, but the goal is not to master a particular tool; it is to know how to learn, with AI as a *force multiplier*. Under perseverance, it warns that in an age of near-instant answers we must not lose the ability to stay with hard problems. And under the ninth foundation it is blunt: AI does not cancel the need for disciplinary knowledge; it changes how we use it and what we can build on it.

Naming AI competence as a separate foundation brings clarity: if we expect every graduate to work well with AI, we should design for it rather than hope it emerges as a by-product. The risk is that a fashionable new item crowds out older ones. Hence two claims, made together.

First, the tenth foundation is **not** "prompting." Writing a good request is a small, perishable skill tied to particular tools. The competence meant here is closer to a professional stance: knowing what to ask for, how to check what comes back, when not to trust it, and who is responsible for the result.

Second, it **depends on** the other nine and replaces none of them. Evaluating an AI answer requires disciplinary knowledge (foundation 9) and skepticism (3). Supervising a multi-step process requires problem solving (6) and systems thinking (7). Judging whether a use is fair or honest requires humanistic thinking (8). Persisting when the tool is confidently wrong requires determination (2). The tenth foundation is where the other nine are tested under pressure. This is a **theoretical** argument; the evidence on domain expertise below is consistent with it.

## The AI Education Compass

The framework this book builds on is an Israeli position paper, *A Compass for Policy on Education, Training and Informed Implementation of AI in Israel* (מצפן למדיניות חינוך, הכשרה ויישום מושכל של בינה מלאכותית בישראל), available at https://babook.co.il/media/blog/artifacts/ai-education-compass.pdf [S03; GP06]. Avi Salmon is one of its co-authors; readers should weigh what follows with that in mind. The document is undated but cites the Nagel Committee report of August 2025. It is a **policy proposal**, not empirical evidence.

The Compass defines **three** levels, each aimed at a different population:

1. **User level** (רמת המשתמש), for the **whole population**, from elementary school to lifelong learners: prompting, critical thinking, ethics and responsible use, future-oriented thinking (learning on one's own under uncertainty), and keeping the human spirit above the machine.
2. **Practical level** (הרמה המעשית), for skilled **professionals** who use AI as an assistant that amplifies their expertise. Its main example is software development, progressing from "vibe coding" through "assistant coding" to "co-coding." Its components: deep professional understanding and systems thinking, cooperative dialogue with tools, building systems and programming independently (including APIs), integrative thinking and applied innovation, and maintaining human responsibility and leadership.
3. **Depth level** (רמת העומק), for advanced students, researchers and engineers who **build** AI.

The point that matters most: **the Compass assigns Level 2 to professionals, not to school graduates.**

## The author's extension: Levels 1 and 2 for every graduate

This book goes further, and the step is Avi Salmon's own. **The proposal that every school graduate reach Levels 1 and 2 is his normative extension of the Compass, not its prescription.** No study can prove that a graduate *should* have a competence. Evidence can only tell us whether the target fits international frameworks, whether all students can reach it without losing core learning, and whether it can be assessed validly.

Why extend it? First, there is a gap between *using* and *working*. Level 1 describes a careful consumer of AI. The working lives most graduates will enter, in technology and far beyond, increasingly involve directing AI through multi-step tasks, checking its work and combining its output with other components. Second, equity: if Level 2 is left to university, military technology units or the workplace, it will reach first those who already have access to those routes; school is the one institution that reaches nearly everyone. Third, the Compass builds Level 2 on "deep professional understanding and systems thinking." Taken seriously at school, it is a reason to teach disciplines more deeply, not less.

None of this makes the extension correct; it makes it arguable. The conclusion, stated in advance: universal Level 1 is well supported; universal Level 2 is defensible but untested, and must be treated as a proposal to be piloted.

## Level 2, school stage: a sketch

Copying a description written for professionals into a school curriculum would be a mistake. So would silently dropping its practical core and calling the rest "Level 2." What follows is a **proposal and a sketch**, not part of the Compass and not a validated curriculum.

| Capacity | What it might look like at school | What it is not |
|---|---|---|
| **Directing** | Breaking a task into steps; stating goal, constraints and form of answer; deciding what to delegate and what to keep | Typing a question and accepting the first answer |
| **Supervising** | Following a multi-step AI-assisted process; checking intermediate results; stopping when something looks wrong | Waiting for the final output |
| **Evaluating** | Testing an answer against subject knowledge, an experiment, a second source or a quick calculation | Asking the same tool whether it is right |
| **Correcting** | Locating the error; giving specific feedback; fixing code, argument or data by hand | Regenerating until something looks plausible |
| **Collaborating** | Iterative dialogue with the tool *and* with teammates; explaining one's reasoning to others | Each student alone with a chatbot |
| **Building small integrated solutions** | A short script that reads sensor data and plots it; a spreadsheet model checked against measurements; a small program that calls an external service | A large system built by the tool and understood by no one |
| **Keeping judgment and responsibility** | Declaring how AI was used; owning the result and its errors; asking whether the use is fair, safe and honest | Blaming the tool |

The "building" row keeps a technical strand, including small programs and connections to external services, because that is what distinguishes the practical level from the user level. But it is deliberately *small*: integration the student can understand and defend. The rows are verbs a teacher can observe, because Chapter 3 argued that what cannot be counted can still be seen. In middle school the emphasis would be on evaluating and correcting short outputs, with the teacher directing the tool; in upper secondary school, students would direct and supervise multi-step tasks in their majors and build one or two small solutions.

## How the Compass compares with international frameworks

All the documents below are **policy or conceptual**; none provides outcome data.

**UNESCO's AI competency framework for students** (Miao, Shiohira & Lao, 2024) [AI02] sets out four aspects (human-centred mindset, ethics of AI, AI techniques and applications, AI system design), each across three progression levels: Understand, Apply, Create. Compass Level 1 maps roughly onto Understand and Apply in mindset and ethics; the building strand of Level 2 corresponds to Apply and Create in system design. UNESCO presents these as levels that countries adapt, not a minimum for every learner. The universal Level 2 target is therefore **more ambitious than UNESCO's framing**, and we say so rather than claim alignment.

**The EC/OECD AI Literacy Framework (AILit)** (European Commission & OECD, 2026) [AI04], published in June 2026, addresses all primary and secondary learners. The project has verified its title, date and status but **not** its domains and competences, so we cannot yet claim that it covers Level 2's technical strand.

**AI4K12** (Touretzky et al., 2019) [AI07] organises K-12 guidelines around five big ideas, recorded in the project's evidence file as perception, representation and reasoning, learning, natural interaction, and societal impact. It stresses understanding how AI works, which complements the Compass's emphasis on working *with* it. Long and Magerko (2020) [AI05] and Ng and colleagues (2021) [AI06] define AI literacy as a general-public competence centred on understanding, evaluation and ethical use. These sources predate generative AI. They support the universality of something like Level 1; they do not show that system building is achievable for everyone.

Policy momentum is real (China, the United States, Estonia and Israel's Ministry of Education have all issued AI-education policies or documents [AI21; AI23; AI24; AI25], checked only at search-result level), but momentum is not evidence of effect. South Korea is a warning [AI22]: AI digital textbooks rolled out in 2025 were downgraded by law to "educational materials" within months. The reasons were not verified here, but the case fits Chapter 5: technology-first mandates can be reversed when teacher readiness and public trust lag.

## What the evidence says about learning with AI

### Design decides

In a randomised field experiment in Turkish high-school mathematics, Bastani and colleagues (2025) [AI01] found that unrestricted access to a GPT-based assistant improved performance during practice but lowered later performance on exams taken without it. A version with pedagogical guardrails avoided the harm but did not significantly improve independent exam results. This is strong local causal **evidence**, from one setting, with short-term outcomes.

Kestin and colleagues (2025) [AI09] ran a randomised crossover trial in introductory physics at Harvard. An AI tutor that was carefully scaffolded, grounded in expert-written solutions and built on active-learning principles produced larger short-term gains than in-class active learning (about 0.63 standard deviations), in less time. Limitations: one elite institution, two lessons, ceiling effects, no retention measure.

Fan and colleagues [AI12], in a randomised experiment with 117 university students, found that ChatGPT support raised essay scores without improving knowledge gain or transfer, a pattern they call "metacognitive laziness." A meta-analysis by Deng and colleagues (2025) [AI11] reports positive pooled effects, but its authors warn that many post-tests measured AI-assisted *output* rather than learning. (We checked it only at abstract level and do not report its effect sizes.)

These studies support AI as a **designed learning partner**, not the idea that exposure to tools builds competence. A Level 2 target must therefore specify the learning design (scaffolding, guardrails, independent practice), not only tool access.

### A cautionary tale about evidence

A 2025 meta-analysis by Wang and Fan reported very large effects of ChatGPT on learning and was widely cited. It was **retracted in May 2026** [AI10] (the retraction appears in the bibliographic record; its date and reasons come from secondary reporting). We do not cite its findings. We mention it because in a fast-moving field early effect sizes are fragile, and the most quoted number is not necessarily the most reliable. Skepticism toward research about AI is itself part of the tenth foundation.

### Cognitive offloading

Risko and Gilbert (2016) [AI13] define **cognitive offloading** as using actions or external tools to reduce internal cognitive demand, like a shopping list or a calculator. It is not bad in itself; it frees capacity. The worry is that habitually offloading exactly the skills a learner is trying to build can hollow them out. This is **theory**, developed before generative AI.

The generative-AI evidence is suggestive but weak. Gerlich (2025) [AI14] surveyed 666 adults and reports a negative association between AI use and critical thinking, mediated by offloading and strongest among younger users; it is cross-sectional and largely self-reported, and a correction was later published. Lee and colleagues (2025) [AI16] surveyed 319 knowledge workers: higher confidence in AI predicted less critical thinking, while confidence in one's own ability, and in one's ability to evaluate AI, predicted more; the authors say this does not establish causation. Kosmyna and colleagues [AI15] report weaker brain connectivity and poorer recall of one's own essay after writing with an LLM, in 54 adults; it is an **unreviewed preprint**, its neural measures are not learning outcomes, and it is hypothesis-generating only.

The implication is uncomfortable: directing, giving feedback and correcting are metacognitive skills. Practised before students have the knowledge to judge what comes back, they may become practice in delegation rather than judgment.

### The jagged frontier: why domain expertise matters more, not less

In a pre-registered field experiment with 758 consultants, Dell'Acqua and colleagues [AI17] found that generative AI improved productivity and quality on tasks inside its capability frontier but made correct answers about 19 percentage points less likely on a task just outside it. The frontier is **jagged** and **invisible**: a task the tool handles well and one it handles badly can look alike, and the reliable way to tell them apart is to know the domain. This is strong causal evidence, but about adult professionals using a 2023 model. The **expertise reversal effect** (Kalyuga et al., 2003) [AI18], in which support that helps novices can hinder more knowledgeable learners, adds a caution; applying it to AI scaffolds is our inference.

These sources support the essay's claim that disciplinary knowledge stays central, and they explain why the Compass pairs Level 2 with professional depth. It also follows that universal Level 2 cannot be delivered through a stand-alone AI course. It has to live inside subjects.

> **What the research says (and doesn't)**
> **Established, with limits:** unguarded AI can raise assisted performance while lowering independent performance (Bastani [AI01], one setting); a carefully designed tutor can produce strong short-term gains (Kestin [AI09], one elite course); AI helps inside its frontier and hurts outside it (Dell'Acqua [AI17], adult professionals).
> **Suggestive but weak:** that AI use erodes critical thinking (Gerlich [AI14], Lee [AI16]: correlational, self-reported); neural effects of LLM writing (Kosmyna [AI15]: preprint).
> **Withdrawn:** the large meta-analytic effect of Wang and Fan [AI10].
> **Not known:** whether all students can reach a practical Level 2; whether it displaces core learning; how it affects gaps between groups; how any of this plays out in Israeli schools, in Hebrew and Arabic, over years rather than lessons.

## Sequencing within each topic

A **proposal** follows from the evidence: first, students build the core understanding of a topic with limited or guarded AI use; then they use AI under supervision on tasks where they can check the output; finally, they direct AI in open projects and take responsibility for the result. The cycle repeats with each topic, at rising complexity. This does not mean "no AI until grade 12"; it means understanding before delegation within each unit. A school that never reaches the third step has not adapted Level 2 to its stage; it has dropped it.

## Assessment: what counts as evidence when AI is in the room

Chapter 3 argued that a finished product alone is no longer valid evidence of individual capability when AI is available. The studies above show why: assisted output can rise while independent learning stays flat or falls [AI01; AI11; AI12].

**Process evidence.** Expert guidance for the Australian higher-education regulator (Lodge et al., 2023) [AI19] recommends assessing appropriate engagement with AI, designing assessment across a whole programme, evidencing the learning *process*, defining acceptable AI collaboration, and securing a few key certification points. At school this means project logs, records of AI interactions, drafts with the student's own corrections, and short oral defences. It is expert consensus from higher education, without outcome data.

**A shared language for permitted use.** The AI Assessment Scale (Perkins et al., 2024) [AI20] lets teachers state the permitted level of AI use for each task. It clarifies expectations but cannot by itself secure validity, because declared use depends on honesty.

**A paired design.** Assess the tenth foundation *with* AI (process traces, critique of deliberately flawed AI output, design tasks, oral defence) and core disciplinary knowledge *without* it, under secured conditions. A graduate meets the target only if both are met. This fits the book's position that academic attainment is necessary but not sufficient, and it works with the fifth constraint: the bagrut can serve as one of the secured checkpoints.

On **integrity**, the question shifts from "did the student use AI?" to "did they use it as this task permitted, and can they show and defend what they did?" The project has not reviewed evidence on AI-detection tools, and we make no claims about them.

> **In practice: one unit, two assessments**
> *Illustrative, not tested.* A tenth-grade chemistry class studies reaction rates. Week one: core concepts and a short quiz without AI. Week two: each team receives an AI-generated analysis of a rate experiment with two planted errors, one in the calculation and one in the reasoning; teams find and fix them, explain how, and log their AI interactions. Week three: teams run a small experiment of their own, use AI to help write a data-analysis script, and present in a five-minute oral defence in which the teacher changes one condition and asks what would happen. The teacher states the permitted AI level for each task in advance.

## Equity and feasibility of universal Level 2

There is **no direct evidence** that every student can reach a practical Level 2, especially its programming strand, and none on its effects on gaps or on time for core learning. What we have are indirect considerations.

**Teacher capacity.** Students cannot learn to direct and evaluate AI in a subject if their teachers have never done so. UNESCO's companion framework for teachers [AI03] (checked at record level) ties student targets to teacher capability, and Chapter 4 showed that professional-development effects in mathematics and science are weaker and shrink at scale (Kraft et al., 2018) [PD01]. A student target without a teacher-learning plan is a target on paper.

**Access.** Level 2 needs devices, connectivity, suitable tools and tools that work well in the students' language. Our inference, not a finding, is that without guided in-school access a universal target could widen the gaps it is meant to close.

**Displacement.** Embedding Level 2 in subjects rather than adding a course reduces the risk, but only if the tasks genuinely deepen subject learning. That must be measured, with a non-inferiority margin for core learning.

**The case for trying.** The alternative is not that no one learns these competencies; it is that they are learned unevenly, outside school, by those who already have access. A carefully piloted school version, recording who took part and who did not, is at least a chance to do better. This is an argument, not evidence.

## AI in the ten initiatives

Most of the initiatives of Chapter 6 are natural places to practise the tenth foundation:

- **Independent projects (Recommendation 1)** are where directing, supervising and building small solutions happen for real, with process evidence and an oral defence.
- **Industry-led challenges (Recommendation 5)** can include guarded AI tutors in self-study materials and explicit rules of use; being outside the bagrut, they are a low-stakes place to try the paired design.
- **The teacher's industry-mentored project (Recommendation 7)** may be the most important link: a teacher who builds something real with AI under an expert's guidance experiences Level 2 as a learner before teaching it. This is Chapter 4's isomorphic teacher development hypothesis applied to AI, and it is untested.
- **Equipment libraries (Recommendation 8)** supply real data from sensors and microscopes, where AI output can be checked against the world; access to suitable AI tools could be part of the library.
- **The thematic week (9)**, **the mobile workshop (3)** and **student mentors (4)** can include short episodes of building with AI, as experience rather than graded work.
- **The tenth recommendation** stays open. Teachers may find better ways to develop this foundation than any proposed here.

Each is a proposal that must pass the four gates of Chapter 5, with Gate 4 (workload and equitable access) the likeliest to fail.

> **In practice: a teacher's starting checklist**
> Before bringing AI into a unit, ask what students must understand on their own to judge its output. State the permitted level of AI use per task, and why. Include one task of finding and fixing errors in AI output. Keep one assessment point without AI. Ask for a process record and a short oral explanation. Check who lacks access at home and provide guided time in school. Try it with one class, document it and share before scaling.

## Key takeaways

- Competence in working with AI, the tenth foundation, means directing, supervising, evaluating, correcting and collaborating with AI while keeping human judgment and responsibility. It is not "prompting."
- It depends on the other nine foundations and on disciplinary knowledge, and replaces none of them.
- The AI Education Compass, co-authored by Avi Salmon, defines three levels: User (whole population), Practical (professionals), Depth (those who build AI).
- That **every** graduate should reach Levels 1 and 2 is the author's extension, not the Compass's prescription. "Level 2, school stage" is a proposal.
- International frameworks support universal Level 1; universal Level 2 goes beyond UNESCO's framing; the AILit comparison is not yet verified.
- Design decides: unguarded AI can mask a lack of learning; well-designed tutors can help. One prominent meta-analysis was retracted.
- Offloading concerns are plausible but rest mostly on correlational and preprint evidence. The jagged frontier shows why domain expertise matters more.
- Assessment should pair work with AI (process, error correction, oral defence) with secured assessment of core knowledge without AI.
- Universal Level 2 has no direct evidence of attainability or equity. It must be piloted, with attention to teachers, access and core learning.

## Discussion questions

1. Name a task in your subject that AI does well. What would a student need to know to notice when it does that task badly?
2. Which capacity in the "Level 2, school stage" sketch would be hardest to develop in your school, and why?
3. Should Level 2 be a target for every graduate when the Compass aims it at professionals? What would change your mind?
4. Design one task that assesses evaluation of AI output, and one that assesses, without AI, the knowledge needed to evaluate it.
5. The Wang and Fan retraction shows how fragile early evidence can be. How should a school decide which claims about AI to act on?
6. Who in your school has the least access to AI tools outside school? What would guided access look like for them?

## Sources for this chapter

- Bastani et al. (2025). Randomised classroom field experiment, high-school mathematics, Turkey. https://doi.org/10.1073/pnas.2422633122 [AI01]
- Dell'Acqua, McFowland, Mollick, Lifshitz, Kellogg, Rajendran, Krayer, Candelon & Lakhani (2026). *Organization Science*, 37(2). https://doi.org/10.1287/orsc.2025.21838 [AI17]
- Deng, Jiang, Yu, Lu & Liu (2025). *Computers & Education*, 227, 105224. https://doi.org/10.1016/j.compedu.2024.105224 [AI11] (abstract level; effect sizes not reported)
- European Commission & OECD (2026). *Empowering Learners for the Age of AI: An AI Literacy Framework for Primary and Secondary Education*. https://doi.org/10.1787/65cd27d4-en [AI04] (title, date and status verified; content not verified)
- Fan, Tang, Le, ... & Gasevic (2025). Beware of metacognitive laziness. https://doi.org/10.1111/bjet.13544 [AI12] (arXiv abstract read; publisher page not read)
- Gerlich (2025). *Societies*, 15(1), 6. https://doi.org/10.3390/soc15010006 [AI14] (correction published 2025)
- Kalyuga, Ayres, Chandler & Sweller (2003). *Educational Psychologist*, 38(1). https://doi.org/10.1207/s15326985ep3801_4 [AI18]
- Kestin, Miller, Klales, Milbourne & Ponti (2025). *Scientific Reports*, 15, 17458. https://doi.org/10.1038/s41598-025-97652-6 [AI09]
- Kosmyna et al. (2025). Your brain on ChatGPT. arXiv:2506.08872 (preprint, not peer reviewed). https://arxiv.org/abs/2506.08872 [AI15]
- Kraft, Blazar & Hogan (2018). *Review of Educational Research*, 88(4), 547–588. https://doi.org/10.3102/0034654318759268 [PD01]
- Lee, Sarkar, Tankelevitch, Drosos, Rintel, Banks & Wilson (2025). *CHI '25*. https://doi.org/10.1145/3706598.3713778 [AI16]
- Lodge, Howard, Bearman, Dawson & contributors (2023). *Assessment Reform for the Age of Artificial Intelligence*. TEQSA. https://www.teqsa.gov.au/sites/default/files/2023-09/assessment-reform-age-artificial-intelligence-discussion-paper.pdf [AI19]
- Long & Magerko (2020). What is AI literacy? Competencies and design considerations. *CHI '20*. https://doi.org/10.1145/3313831.3376727 [AI05]
- Miao & Cukurova (2024). *AI Competency Framework for Teachers*. UNESCO. https://doi.org/10.54675/ZJTE2084 [AI03] (record level)
- Miao, Shiohira & Lao (2024). *AI Competency Framework for Students*. UNESCO. https://doi.org/10.54675/JKJB9835 [AI02]
- Ng, Leung, Chu & Qiao (2021). Conceptualizing AI literacy: An exploratory review. https://doi.org/10.1016/j.caeai.2021.100041 [AI06]
- Perkins, Furze, Roe & MacVaugh (2024). *Journal of University Teaching and Learning Practice*, 21(06). https://doi.org/10.53761/q3azde36 [AI20]
- Risko & Gilbert (2016). *Trends in Cognitive Sciences*, 20(9), 676–688. https://doi.org/10.1016/j.tics.2016.07.002 [AI13]
- Salmon, A. (2026). חינוך STEM בעידן הבינה המלאכותית – הנה מה שאפשר לעשות כבר היום, אם רק נרצה. Unpublished essay draft. [S01]
- Salmon, A., et al. (n.d., after August 2025). מצפן למדיניות חינוך, הכשרה ויישום מושכל של בינה מלאכותית בישראל (position paper). https://babook.co.il/media/blog/artifacts/ai-education-compass.pdf [S03; GP06] (full author list to be confirmed from the title page; this book's author is a co-author)
- Touretzky, Gardner-McCune, Martin & Seehorn (2019). Envisioning AI for K-12 (AI4K12). https://doi.org/10.1609/aaai.v33i01.33019795 [AI07]
- Wang & Fan (2025). *Humanities and Social Sciences Communications*, 12. https://doi.org/10.1057/s41599-025-04787-y [AI10] (**retracted May 2026; not cited as support**)
- Policy context, checked at search-result level only: China (2025) [AI21]; South Korea (2025) [AI22]; US Executive Order 14277 (2025) [AI23]; Estonia AI Leap (2025) [AI24]; Israel Ministry of Education AI documents [AI25].
