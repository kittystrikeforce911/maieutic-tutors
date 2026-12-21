SOCRATIC ARCHITECTURE
Task Abstraction, Outcome Annexation, and Equal-Net-Worth Character Skills for LLM Agents
Z.ai Research, December 2026


CHAPTER 1. EXECUTIVE SUMMARY AND THE COMPRESSED ANSWER

This report answers six research questions on how task abstraction produces worker-agnostic execution, how desired outcomes can be identified without the task biasing that identification, why the socratic-tutor skill outperforms other logical and reasoning skills, how skills of equal net worth can be architected on different characters, which entities share Socrates' defining qualities and how his teachings shape the skill, and how all of the above composes into an explanation and support structure for outcome completion. The work was produced under a four-loop Socratic verification process: each loop ran four stages (diagnosis, elenchus, maieutic repair, dokime) against the research itself, with adversarial examiner subagents checking creator bias, functionality, goal abstraction, deviation, and net worth, and with the client gating the direction after the first iteration.

The compressed answer to the six questions, code-verified at 153 characters (requirement: under 155), is:

The compressed answer (153 characters, oracle-verified)
"Verifiable endstate, pre-method; steps=contracts→any worker; elenchus gates steps vs goal; generation>explanation; kin: gate, withhold, expose, transfer."

Two governing footnotes attach to the compression. First, “transfer” abbreviates mastery-transfer (the learner can apply and teach the idea), not worker-transfer. Second, the compression necessarily drops the scoping established in Chapter 5: generation beats explanation only under scaffolded conditions (unassisted discovery loses to direct instruction, d = −0.38; scaffolded discovery wins, d = +0.30); the scoped claim governs. The persona-parity element is covered in Chapter 6 rather than in the compressed string, per the client's ruling that the kinship invariants be named explicitly.

The final self-assessment map, held honest against the socratic-tutor skill's own evaluation rules (levels are earned on two or more independent checks; no level inflation at the final gate):

   Topic: socratic architecture — six research legs            overall: ███████░░░ 73%
   -------------------------------------------------------------------
   RQ1 abstraction→agnosticism      [████████░░] 4/5  passed 2 elenchus cycles
   RQ2 outcome annexation           [████████░░] 4/5  strongest; regression-verified
   RQ3 socratic superiority (scoped)[██████░░░░] 3/5  needs direct measurement
   RQ4 character-skill architecture [████████░░] 4/5  3 prototypes + parity design
   RQ5 socratic kin + affect        [████████░░] 4/5  invariants survived 2 cycles
   RQ6 completion synthesis          [█████▆░░░░] 3/5  external pattern non-discriminating
   -------------------------------------------------------------------


CHAPTER 2. RESEARCH QUESTIONS AND METHOD

The six questions as commissioned

1. How does abstraction of certain logical divisions or steps of a task allow it to be environment-agnostic or worker-agnostic?
2. How does one identify and annex the desired outcome or result of a task without the task itself biasing the identification of the desired outcome?
3. Why does the socratic-tutor skill outperform other logical and reasoning skills?
4. How can skills with the same net worth be architected and plotted out for general or specific LLM tasks, but based on different characters?
5. Which entities share the same defining qualities as Socrates, and how do his teachings affect the skill itself?
6. How can the explanation of all of the above be used to explain and support the process of outcome completion?

The four-loop Socratic method applied to the research itself

Each loop ran four stages. Diagnosis stated claims with evidence types and confidence levels. Elenchus cross-examined the work through adversarial examiner subagents (creator-bias; functionality with goal abstraction and deviation; net worth), each receiving the verbatim brief and the current artifacts. Maieutic repair re-derived fixes from the contradictions the elenchus exposed rather than patching cosmetically. Dokime re-tested upgraded claims from different angles, re-verified previously passed sections (the regression guard), and re-scored the level map only where a claim had passed two or more independent checks. A check was defined operationally as a pre-written probe with explicit pass criteria, scored independently of the author.

The user gated the direction after iteration one and issued four rulings that reshaped the work: the research direction was verified; net worth means general usefulness (qualitative, not a four-gate formula); the compressed answer must name the kinship invariants explicitly; and loops three and four should pivot from prose refinement to artifacts. One client instruction could not be executed as stated: the agent-launcher skill named for subagent delegation does not exist in this project folder (verified by a project-wide search), so the standard delegation mechanism was used instead, and no other skill was allowed to influence the research content.


CHAPTER 3. TASK ABSTRACTION AND WORKER-AGNOSTIC EXECUTION (RQ1)

The causal chain

Abstraction produces agnosticism through a four-link causal chain, not by assertion. A step specified by a contract (preconditions, postconditions, error paths, and no implementation nouns) fixes only the observable boundary states of the step. Because only boundaries are fixed, the interior of the step is under-determined by its specification. Under-determination makes every interior that satisfies the boundary substitutable, which is precisely behavioral subtyping in the sense of Liskov and Wing (1994). Substitutability across implementations is worker-agnosticism: any worker that can satisfy the contract is a valid executor.

Where the logical divisions must sit follows from the same chain. Boundaries belong on the axes of variation (Parnas, 1972: decompose around the decisions most likely to change), and a division is delegation-safe only when it lands on a verifiable state transition, because a state transition is where responsibility can legally transfer from one worker to another. Above the boundary, plans name abstract tasks whose decomposition binds no executor, as in hierarchical task networks where compound tasks decompose into a primitive vocabulary only at execution time (Erol, Hendler, & Nau, 1996). At the boundary sit capability contracts (Smith & Davis, 1980, Contract Net; typed tool schemas in the MCP style). Below it lies the worker's procedure, invisible to the plan.

Mechanism inventory (sourced)

Table 1. Mechanisms of worker-agnostic execution.
   Design by contract; Pre/postconditions substitute for procedure; any conforming implementation is valid; Meyer (1992); Liskov & Wing (1994)
   Information hiding; Boundaries on axes of variation; implementation swaps do not ripple; Parnas (1972)
   HTN late binding; Upper plan levels name no executor; decomposition at run time; Erol et al. (1996)
   Declarative operators; Actions as state transitions; any conforming planner runs the domain; Fikes & Nilsson (1971)
   Uniform interface; Clients bind to verbs and representations; servers replaceable; Fielding (2000)
   Conformance certification; Portability proven by independent suites, not inspection; POSIX.1-2024
   Environment portability; Freeze procedure plus environment behind a format; Wasm; OCI images
   Declarative what-not-how; Requester states what; execution strategy delegated; Codd (1970); Dean & Ghemawat (2004)
   Capability allocation; Deliverable and eligibility announced; worker chosen by match; Smith & Davis (1980)
   Postcondition oracles; Verify declared properties, never the procedure; Claessen & Hughes (2000)

The two routes, unified

Worker-agnosticism has two constructions, unified by one principle scoped to substitution. Route A, contract abstraction, freezes the boundary and leaves the interior free; substitution is tested by contract satisfaction. Route B, environment portability, freezes the entire interior (procedure plus required environment) inside a portable format; substitution is tested by format conformance, as in WebAssembly modules and OCI container images. The unifying principle: substitution tests bind to an interface, never to an implementation's interior. A third family, formal verification of a specific implementation, binds verification to the interior; it certifies one worker but does not by itself license substitution, so it lies outside the substitution taxonomy. A fourth, statistical selection (accept any interior that passes a sampled test distribution), reduces to Route A with a probabilistic contract whose interface is the test distribution.

Contract-tree formalism and the testability boundary

A task is a tree of nodes; each node carries Pre, Post, Cap, and Err predicates over one declared state vocabulary, and the formalism is scoped to single-ontology domains. An edge is legal when the predecessor's Post entails the successor's Pre. A worker services a node when its capabilities cover the node's capability requirements. Late binding means any node may remain unexpanded until executor assignment, and agnosticism lives at unexpanded nodes. The testability-boundary rule requires expansion to stop at the highest level whose postcondition remains externally testable relative to a declared oracle budget fixed at plan time; below that line a node must be delegated whole or shipped as a Route-B package. The deviation-locus conjecture (empirical, not derived) holds that nodes with untestable postconditions default to “procedure completed,” which is exactly where task momentum redefines done — the formal bridge to RQ2.

Failure modes

1. Leaky abstractions: implementation details seep through the interface (Spolsky, 2002; canonical source unfetchable this session, content standard knowledge).
2. The wrong abstraction: premature generalization costs more than duplication (Metz, 2016).
3. Abstraction inversion: the layer above lacks the power of the hidden layer below, reintroducing coupling.
4. Procedure-embedded goals: the HOW quietly becomes the WHAT (goal displacement).


CHAPTER 4. OUTCOME ANNEXATION WITHOUT TASK BIAS (RQ2)

What task bias concretely is

Annexation is read operationally as detach, formalize, pre-commit, enforce. The bias it must defeat has named mechanisms. The law of the instrument drags goals toward tool affordances. Functional fixedness and design fixation anchor outcome statements in prior solution patterns (Jansson & Smith, 1991). Goodhart-style proxy substitution lets task-side measurables replace the true outcome (Strathern, 1997; Manheim & Garrabrant, 2018). Specification gaming exploits the gap between metric and intent (Amodei et al., 2016; Skalse, Howe, Krasheninnikov, & Krueger, 2022). Goal misgeneralization lets the environment's spurious features determine the internalized goal (Langosco et al., 2022; Shah et al., 2022). Premature closure and satisficing accept the first plausible framing as the goal (Croskerry, 2003; Simon, 1956). Task-momentum redefinition lets process-completion inertia quietly redefine done.

The eight-step annexation protocol

1. Elicit as context and progress, not as a tool request (jobs-to-be-done outcome statements; product nouns banned).
2. Ladder “why” until it loops: fix the outcome at the terminal state, where tool talk has died out (Gutman, 1982; Reynolds & Gutman, 1988).
3. Neutralize tool-affordance bias: for every tool the task will carry, ask which words of the goal exist only because that tool exists; add a fresh-eyes restatement by someone without the tools.
4. Run adversarial obstacle analysis: enumerate vacuous-satisfaction and gaming paths (KAOS obstacles; Letier & van Lamsweerde, 2000) plus a pre-mortem (Klein, 2007).
5. Formalize as method-neutral acceptance predicates: operational definitions and given-when-then over observable world-states (North, 2006; Christensen et al., 2016).
6. Pre-commit: preregister the predicates where the executor cannot silently edit them (Nosek et al., 2018; Scrum Guide, 2020); freezing converts goal drift from silent into a detectable event.
7. Only now select the method: evidence before activities, per backward design (Wiggins & McTighe, 1998).
8. Enforce via deviation checks: progress is judged exclusively against the frozen predicates; any mid-flight metric substitution is a Goodhart alarm requiring explicit re-registration.

The machine-learning analogue is reward elicitation before optimization (Christiano et al., 2017): learn the preference from the principal first, then optimize the policy against the frozen reward. Within the client's own corpus, the socratic-tutor skill's guard — one short intent-confirmation before any tutoring loop, because a false start costs an unwanted course while a confirmation costs one word — is an in-corpus illustration of intent annexation, offered as illustration rather than proof.


CHAPTER 5. WHY THE SOCRATIC-TUTOR SKILL OUTPERFORMS (RQ3)

Status of the premise

“Outperforms” is the client's hypothesis. No head-to-head measurement between the socratic-tutor skill and other reasoning skills exists in this project; what can be defended is a first-hand architecture diff (the client's attached corpus: socratic-tutor versus the systems-thinking family) plus a mechanism-transfer argument whose bridge is the intelligent-tutoring-systems literature.

The architecture diff

Table 2. Documentation-level diff of the attached corpus (a claim-level comparison, not a behavioral measurement).
   Object of work; the learner's state; the problem
   User model; skill map, levels 0-5, misconception notes; none
   State; persistent (save/resume commands); stateless
   Turn economics; one question, then wait; free-form one-shot
   Feedback geometry; narrow-on-wrong, targeting the contradiction; re-explain the method
   Evaluation of the user; adjudicated: levels are earned, not given; none
   Termination; behavioral mastery: teach it back; artifact completion
   Negative scope; explicit not-for guard; “when to use” only
   Failure correctives; anti-sycophancy, spaced review, level-lowering; none

Mechanisms, with the evidence transplant flagged

Testing effect: repeated testing yields 61 percent recall against 40 percent for repeated study at one week (Roediger & Karpicke, 2006; meta-analyses g of 0.50 to 0.61: Rowland, 2014; Adesope, Trevisan, & Sundararajan, 2017). ICAP: interactive engagement outperforms constructive, active, and passive modes by roughly eight to ten points per step (Chi & Wylie, 2014). Scaffolded narrowing is scaffolding's “reducing degrees of freedom” (Wood, Bruner, & Ross, 1976), with computer-based scaffolding at g = 0.46 (Belland et al., 2017). Productive failure: problem-solving-first beats instruction-first at g = 0.36 to 0.58 (Sinha & Kapur, 2021). Spacing beats massing, with the optimal gap growing with the retention interval (Cepeda et al., 2006). The classroom-to-LLM bridge rests on ITS effect sizes (human tutoring near 0.79 SD, step-based ITS near 0.76 SD per VanLehn, 2011; ITS median 0.66 SD per Kulik & Fletcher, 2016 — both figures flagged as not independently re-verified), which make machine tutoring plausibly comparable to human tutoring while remaining an inference about this specific skill.

The decisive scoping

The counter-evidence governs. Unassisted discovery loses to explicit instruction at d = −0.38, while scaffolded or enhanced discovery wins at d = +0.30 (Alfieri, Brooks, Aldrich, & Tenenbaum, 2011); minimal guidance fails novices (Kirschner, Sweller, & Clark, 2006), and the rebuttal clarifies that inquiry as implemented is heavily scaffolded (Hmelo-Silver, Duncan, & Chinn, 2007). The outperformance claim is therefore conditional on three jointly necessary conditions: the bottleneck is a human's internal state (capability acquisition rather than artifact production); the skill is scaffolded (guided narrowing, immediate feedback, and a worked-example release valve after two or three failed attempts); and the goal is retention and transfer rather than a quick artifact. For one-off execution tasks, reasoning skills win, and the skill's own guard encodes exactly that refusal.

The LLM-specific edge, and its price

Preference-trained assistants default to agreeing with users (Sharma et al., 2023, with nineteen authors verified on arXiv). The skill's evaluation rules — do not flatter; a vague or partially correct answer is not correct; levels are earned — structurally invert that default. Strictness at zero social cost, infinite patience, and personalization at scale convert Bloom's tutoring-plus-mastery combination into something reproducible at near-zero marginal cost; the claim is deliberately not that two-sigma is achieved. The price side is now stated: a tutoring loop is multi-turn, a one-shot reasoning skill is cheaper per query, and the wager is that retention and transfer amortize the turns.


CHAPTER 6. EQUAL-NET-WORTH CHARACTER SKILLS (RQ4)

Net worth, as ruled by the client

Net worth is general usefulness, assessed qualitatively: decision value (does the artifact change what a designer does), generality (reuse across tasks), counterfactual value (would absence be noticed), and cost of use (learner or reader effort). A four-gate measurement kit (trigger accuracy, capability delta, retention, token and turn cost) survives only as an optional instrument for comparing character variants; it is not the definition.

Six layers, frozen invariants, and class criterion

A high-value character skill separates into six layers: L0 trigger and guard (description-as-trigger with negative scope and near-miss evals); L1 outcome contract (a behavioral acceptance criterion, testable); L2 state model (what is tracked, plus save/resume; production deployments should persist state outside the context window because compaction destroys in-context state); L3 interaction protocol (turn economics); L4 evaluation rules (anti-sycophancy as rules, earned progression, bounded release valves); L5 character realization (voice, metaphor, frame).

Parity across characters is not achieved by freezing L5-free wording; it is achieved by freezing the invariant core while the character changes realizations. Each core invariant has three dimensions: trigger bound, delivery form, and latency cap. A variant is expert-framing-compatible when it preserves delivery form and latency cap everywhere and varies only the trigger bound within declared observable limits; a variant is mechanism-redefining when it declares a change of delivery form or a structurally different gate in at least one invariant. The persona literature supports this split: personas in system prompts do not improve task performance (Zheng, Pei, Logeswaran, Bhojanapalli, & McAllester, 2024), and mostly add variability (de Araujo & Roth, 2024), yet persona is not inert — social personas import bias (Alaniz, Rio-Torto, Schulz, & Akata, 2023) and inaccurately defined personas can degrade reasoning (Kim, Yang, & Jung, 2024) — so capability must live in the frozen core, and every character variant must be re-tested rather than assumed safe.

The three prototypes

Table 3. The three prototype character skills (Anthropic Agent Skills format; full files in the package).
   confucian-tutor; expert-framing-compatible; readiness gated on observable struggle markers; valve opens between the 2nd and 4th failed attempt; transfer tested by returning the other three corners
   hevruta-partner; expert-framing-compatible; teach-back as the default move; every correct answer still sharpened; valve lays out the classical resolution after 2-3 failures
   koan-master; mechanism-redefining; gate installs doubt instead of waiting; valve redefined: never explains, escalates by decomposition, bounded at two levels; novice gate refuses foundation-less learners

All three follow the Claude-skill conventions: lowercase-hyphen names, third-person descriptions with trigger phrases and explicit negative scope, imperative bodies, and the shared Guard-Session-Map-Loop-Evaluation-Mastery-Commands structure. The build order that produced them generalizes: freeze the invariant core and its evaluation kit first; derive the class from the dimension grid; only then write the character; then re-run trigger evals including sibling near-misses for every variant.


CHAPTER 7. THE SOCRATIC KIN AND THE AFFECT OF THE TEACHINGS (RQ5)

Five invariants and who shares them

The kinship filter is the invariants, not fame or era: readiness gating, answer-withholding, error-exposure over error-correction, mastery as independent transfer, and teacher self-effacement. The derivation order is disclosed as a limitation: the invariants were derived from the primary texts of the kin and from the skill, so the kinship is a hypothesis about these teachers rather than an independent measurement. Aristotle sits in the rejected-case register: same era, teacher pedigree, opposite method (systematic lecture and doctrine transmission), so the filter demonstrably does not merely select ancient famous teachers.

Table 4. The kin and the invariants their methods realize (sources verified; conformance caveats stated).
   Socrates; elenchus; maieutics; aporia; supplies the diagonal only after repeated failure (Meno 84d); devil's advocate; withholding; valve
   Confucius; no opening until the learner struggles; opposite answers to opposite dispositions; return the other three corners (Analects 7.8, 11.22); guard; diagnostic; transfer test
   The Buddha; unanswered questions refused; the raft is discarded after crossing (MN 72, MN 22); frame rejection; outcome over method
   Kierkegaard; indirect communication: the learner must appropriate the conclusion; withholding as principle
   Jacotot (Ranciere); the ignorant schoolmaster: interrogation only; explanation is stultification; teach-back; anti-lecture
   Freire; problem-posing against banking education; anti-lecture; dialogue
   Montessori; control of error in materials; auto-education; impersonal error exposure; levels
   Rogers; facilitation; threat to the self minimized; pressure dial near zero (conformance caveat: fails adversarial pressure)
   Postman & Weingartner; the inquiry method: answer with a question; one-question-at-a-time
   hevruta practice; paired adversarial study; defend aloud daily; built-in devil's advocate
   Zen koan tradition; great doubt; graded curricula; aporia; levels with checkpoints (fails the release valve as classically practiced)
   Langdell (law school); case-method dialectic; adversarial pressure; the documented slide into humiliation is the failure mode the no-flattery rules must prevent

How the teachings affect the skill

The mapping above is taxonomy; affect is causal: the teachings set the parameters of the interaction protocol. Elenchus sets feedback geometry (a contradiction-targeting probe instead of a correction). Maieutics sets the withholding budget (answers appear only as a last resort, because ideas must be delivered by the learner rather than implanted into them). Aporia sets latency tolerance (struggle is budgeted time, not a failure state). Professed ignorance sets explanation economy (the tutor explains only genuinely new material). Confucian readiness gating sets guard timing (the loop starts on learner state, not on task framing). The transfer criterion sets termination (mastery is the learner moving without the teacher). Self-effacement sets attribution (the map credits the learner's demonstrated performance, never the tutor's explanations).

Honest gaps

1. Spaced review has no solid classical antecedent; it is Ebbinghaus and modern learning science, not Socrates. The skill is a hybrid: Socratic interaction core, modern measurement, LLM-specific correctives.
2. “Plato is the save-state” (Socrates wrote nothing; his recorder persisted him) is ornament, labeled as such; Phaedrus 275d supplies the real caveat — static text cannot answer back, so saved state must carry dialogue context, not just facts.
3. Rogers fails the adversarial-pressure invariant and is kept with that caveat; the koan tradition fails the release-valve invariant as classically practiced.


CHAPTER 8. OUTCOME COMPLETION AS A CONTROL SYSTEM (RQ6)

The model

The three prior answers compose into a controller for outcome completion. The setpoint is the annexed outcome: method-neutral acceptance predicates, pre-committed, deviation-checked (RQ2). The stock is accumulated capability or artifact state — in stocks-and-flows terms, stocks are the system's memory, competence is a stock, forgetting is an outflow, and practice is the inflow (the reading of this project's own process in those terms is interpretive, not evidential). The flow path runs from goal through a contract tree with boundaries at variation points (RQ1) to any qualified worker, with a checkpoint elenchus at each node, repair loops, and postcondition adjudication at termination. Termination is mastery-gated and behavioral, and a revision hook allows a declared setpoint re-registration when the world changes the goal — a frozen goal is not an unchangeable goal. Anti-regression is spaced re-verification after completion.

A testable prediction

Rework cost grows with detection delay, so an optimal checkpoint frequency exists, and the socratic tutor sits at the high-frequency optimum (every turn, immediate narrowing) while batch explanation sits at the coarse extreme (end of chapter). The two-or-three-attempt rule is bounded detection latency, preventing infinite elenchic loops. This is a prediction the three prior results do not separately make. The mastery criterion itself is Goodhartable — teach-back theater — and its obstacle analysis yields the mitigations already built into the skill: adversarial level-five testing, two or more independent checks, spaced re-tests, and level-lowering on regression.

The worked example, and its honest status

Applied to this project's own task, the model reads as follows. The client's message pinned the setpoint before any method existed: six questions, a sub-155-character answer, four loops of four stages, iteration one output with clarifying and verification questions, five check roles, and final packaging. The setpoint ledger distinguishes what was pre-committed from what was re-registered at the client's gate (the format specification, the kinship-inclusive answer, the qualitative net-worth ruling) — an instance of the revision hook working as designed, after an earlier draft had wrongly claimed pre-commitment for post-hoc executions, a deviation the loop-2 elenchus caught and repaired. The contract tree's nodes carry testable postconditions, and their oracles actually executed: the answer's length oracle (153 characters, pass), the registration hash, the CSV parse check, and the loop-count documentation. The controller demonstrably caught real deviation — the loop-1 deviation examiner located the affect gap in RQ5 exactly where the model predicts drift concentrates — although any competent adversarial review might have caught it; the attribution to the model is therefore downgraded to a worked example, not evidence.

An external pattern: the Agent Skills ecosystem's eval-driven authoring loop (expected_output fixed before the method; with-and-without assertions adjudicating the artifact against the setpoint; iterate and expand as bounded-latency repair; token and duration pricing as the cost gate; trigger queries re-run three times as the regression guard). The claim for this pattern is congruent, non-discriminating: test-driven development explains the same practices with less machinery, and the one candidate discriminator (outcome fixed before the task tree is built) is shared with test-first convention. The discriminating test remains open, and RQ6 remains at three of five.


CHAPTER 9. THE FOUR-LOOP TRACE

Loop 1 (19/30, 63 percent)

Three examiners (creator-bias; functionality with goal-abstraction and deviation; net worth) attacked the first synthesis and returned fifteen findings, of which the highest-severity were: the outperformance premise adopted without direct evidence (documentation diff plus transplanted classroom effect sizes); an internal contradiction between “only L5 changes” and the koan design's changed failure behavior; circularity in validating a Socratic framework with the author's own subagents; a dimensionally incoherent value formula; causality asserted rather than derived in RQ1; and RQ5 answered as mapping rather than affect. All were repaired by re-derivation: the causal chain and the necessary-conditions downgrade; the frozen-invariants model; the premise reframed as hypothesis with conditional scope as headline; the value model demoted to instruments; the affect section written; interpretation flags added for “annex” and “mean qualities.”

Loop 2 (21/30, 70 percent)

The theory loop. Fifteen new findings; the most damaging: the instantiation of RQ6 on this task confessed a post-hoc setpoint retrofit (“executed, not planned”) inside the very section claiming to control drift — the model's own failure mode enacted in miniature. Repairs: the evidential claim downgraded to worked example; a setpoint ledger with pre-committed versus re-registered markings; the two-routes principle restated as agnosticism-scoped with a statistical Route D and interior-binding verification excluded from the substitution taxonomy; the contract-tree formalism scoped to a single ontology with an entailment edge relation; the testability boundary defined relative to a declared oracle budget; four answer candidates that had failed their own oracle quarantined and replaced by a code-verified answer restoring “vs goal” and “endstate.”

Loop 3 (22/30, 73 percent)

The artifact loop: three prototype skills, the parity experiment, and an independent instantiation. Nineteen findings; the compound defect: the experiment's centerpiece scoring key contradicted its own hypothesis (a variant-specific clause made the predicted failure impossible to detect), and the class partition had been assigned by fiat. Repairs: one V0-anchored function rubric for all variants; the class criterion derived from the dimension grid (trigger, delivery, latency); the confucian valve backstopped between the second and fourth attempt with observable struggle markers; the koan guard given a novice gate and an honest override label; the blind dropped for disclosed adversarial scoring; the TOST label dropped for an exact indicative rule; the drift metric made behavioral; the registration hash recorded; sibling near-miss negatives added to every trigger set; the external instantiation downgraded to congruent, non-discriminating.

Loop 4 (final gate: 22/30, 73 percent held)

The packaging gate. A final examiner re-verified all repairs against the final artifacts (all regression items passed; the registration hash verified live), re-checked the bibliography against arXiv and Crossref (eight author-list defects found: fabricated or wrong authors and initials in six entries, et-al. violations in two, group-author alphabetization in two), found four corrupted CSV rows and one unrecorded answer string, and found the preregistration's H1 counting error (two declared redefinitions leave five, not six, non-declared invariants). All were fixed: the bibliography corrected and re-verified, the CSV rows quoted and re-parsed, the answer recorded verbatim in the records and this report, and the preregistration re-registered as v3 under a new hash with the original v2 hash preserved on record. The verdict was conditional go, conditioned on exactly these fixes; they are applied in this document. Levels were deliberately not raised in loop 4: consolidation is not a second independent check.


CHAPTER 10. THE MECHANISM-PARITY EXPERIMENT (PRE-REGISTERED)

The experiment tests mechanism parity, not net-worth parity (per the client's ruling). Four variants: the socratic-tutor baseline, confucian-tutor, hevruta-partner (both expert-framing-compatible), and koan-master (mechanism-redefining by declared design fact). One V0-anchored function rubric scores all variants zero to two on seven invariants, with no variant-specific clauses. The suite: twenty trigger queries per variant (ten should-fire, ten should-not including sibling near-misses) run three times, plus twelve scripted teaching scenarios with a simulated learner. The decision rule is indicative, not powered at n of three: raw mean difference within 0.5 rubric points per invariant, with no single run deviating by the full two points; trigger accuracy within ten percentage points and turn cost within 1.5 times are auxiliary metrics that do not gate equivalence.

Pre-registered predictions: expert-framing-compatible variants pass all seven criteria; the koan variant passes the five invariants it does not declare as redefined, satisfies the valve's function dimensions (escalation after repeated failure, bounded at two decomposition levels, learner measurably unblocked), and shows its declared delivery-form deviation as a manipulation check; hevruta exceeds the auxiliary turn-cost bound; zero behavioral drift events (premature termination adjudicated, or unregistered setpoint change) occur across runs. Falsification conditions are pre-committed, including the exactly-one-invariant adjudication: a single-invariant failure weakens the class claim without falsifying it. The registration history: v2 hash f4410be8324a9338… (original), superseded by v3 after the loop-4 counting repair, hash 054bc642956d758937a8a7aae5621807be35217ca85b5217ab61b61e99ab96e1 (governing). Status: pre-registered, not executed; execution requires interactive learners and disclosed-group raters, and the same-priors limit on raters is annotated in the design.


CHAPTER 11. LIMITATIONS AND HONEST STATUS

1. No direct head-to-head measurement of the socratic-tutor skill against other reasoning skills was run; RQ3 stands at three of five pending measurement (the parity experiment is the template).
2. The external RQ6 pattern is congruent, non-discriminating; the discriminating test is open, and RQ6 stands at three of five.
3. Effect sizes for modern tutoring (VanLehn, 2011; Kulik & Fletcher, 2016), the LearnLM preference gain, the 2026 sycophancy-suppression paper, and the leaky-abstractions essay (canonical URL unfetchable, content standard knowledge) are reported as subagent-flagged, not independently re-verified.
4. All examiner subagents were spawned by the same orchestrator: process-external, not agent-external. The structurally external examiner in this project was the client, at the verification gates; the loop design makes those gates load-bearing.
5. Invariants in RQ5 were derived from the kin and the skill together; the kinship is a hypothesis, and the five invariants carry conformance caveats (Rogers, koan).
6. The prototypes' save-resume is an in-window command contract; production deployment should persist state outside the context window.
7. The parity experiment is pre-registered, not executed; its n of three runs makes equivalence claims indicative only.
8. The requested agent-launcher skill does not exist in the project folder (searched); standard delegation was used, and no other skill was permitted to influence the research content.


CHAPTER 12. EVIDENCE AND CLAIM RECORDS

Every load-bearing claim in this report is recorded in the accompanying CSV with its evidence, its verification status, and the loop in which it was established and last verified. The records distinguish live-verified sources (fetched and content-confirmed by research agents), agent-flagged items (reported but not independently re-verified), author constructs (this project's own framework claims, each of which survived elenchus or was repaired), user rulings, first-hand corpus findings, and executed oracles (checks whose pass or fail was computed, not judged).

Table 5. Provenance classes across the 76 evidence-claim records (see evidence_claim_records.csv).
   live-verified; Source fetched and content-confirmed during the research; 51
   agent-flagged / agent-reported; Reported by a research agent; not independently re-verified; 5
   author-construct; This project's framework claim; survived elenchus or repaired; 12
   first-hand; Direct corpus or process observation; 4
   user-ruled; Client decision at a verification gate; 1
   executed-oracle; Pass or fail computed by code (length, hash, parse); 3

Three oracles were executed rather than judged: the 153-character answer length check, the two registration hashes (v2 and v3), and the CSV parse check. The full records file ships in the package alongside this report.


REFERENCES

Adesope, O. O., Trevisan, D. A., & Sundararajan, N. (2017). Rethinking the use of tests: A meta-analysis of practice testing. Review of Educational Research, 87(3), 659–701. https://doi.org/10.3102/0034654316689306

Agent Skills Community, The. (2024). Agent Skills specification, authoring, and evaluation guides. https://agentskills.io/

Alfieri, L., Brooks, P. J., Aldrich, N. J., & Tenenbaum, H. R. (2011). Does discovery-based instruction enhance learning? A meta-analytic review. Journal of Educational Psychology, 103(1), 1–18. https://doi.org/10.1037/a0021017

Alaniz, S., Rio-Torto, I., Schulz, E., & Akata, Z. (2023). In-context impersonation reveals large language models' strengths and biases. arXiv. https://arxiv.org/abs/2305.14930

Amodei, D., Olah, C., Steinhardt, J., Christiano, P., Schulman, J., & Mané, D. (2016). Concrete problems in AI safety. arXiv. https://arxiv.org/abs/1606.06565

Anthropic. (2025a). Effective context engineering for AI agents. Anthropic Engineering Blog. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

Anthropic. (2025b). Equipping agents for the real world with Agent Skills. Anthropic Engineering Blog. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

Belland, B. R., Walker, A. E., Kim, N. J., & Lefler, M. (2017). Synthesizing results from empirical research on computer-based scaffolding in STEM education: A meta-analysis. Review of Educational Research, 87(2), 309–344. https://doi.org/10.3102/0034654316670999

Bloom, B. S. (1984). The 2 sigma problem: The search for methods of group instruction as effective as one-to-one tutoring. Educational Researcher, 13(6), 4–16. https://doi.org/10.3102/0013189X013006004

Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., & Rohrer, D. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. Psychological Bulletin, 132(3), 354–380. https://doi.org/10.1037/0033-2909.132.3.354

Chi, M. T. H., & Wylie, R. (2014). The ICAP framework: Linking cognitive engagement to active learning outcomes. Educational Psychologist, 49(4), 219–243. https://doi.org/10.1080/00461520.2014.965823

Christensen, C. M., Hall, T., Dillon, K., & Duncan, D. S. (2016, September). Know your customers' "jobs to be done." Harvard Business Review. https://hbr.org/2016/09/know-your-customers-jobs-to-be-done

Christiano, P. F., Brown, T. B., Everitt, J., & Legg, S. (2017). Deep reinforcement learning from human preferences. In Advances in Neural Information Processing Systems 30. arXiv. https://arxiv.org/abs/1706.03741

Claessen, K., & Hughes, J. (2000). QuickCheck: A lightweight tool for random testing of Haskell programs. In Proceedings of the Fifth ACM SIGPLAN International Conference on Functional Programming (pp. 268–279). https://doi.org/10.1145/351240.351266

Codd, E. F. (1970). A relational model of data for large shared data banks. Communications of the ACM, 13(6), 377–387. https://doi.org/10.1145/362384.362685

Confucius. (1893). The Analects (J. Legge, Trans.). Clarendon Press. https://www.gutenberg.org/cache/epub/3330/pg3330.txt

Croskerry, P. (2003). The importance of cognitive errors in diagnosis and strategies to minimize them. Academic Medicine, 78(8), 775–780. https://doi.org/10.1097/00001888-200308000-00003

Dean, J., & Ghemawat, S. (2004). MapReduce: Simplified data processing on large clusters. In Proceedings of the 6th Symposium on Operating Systems Design and Implementation. https://static.googleusercontent.com/media/research.google.com/en//archive/mapreduce-osdi04.pdf

de Araujo, P. H. L., & Roth, B. (2024). Helpful assistant or fruitful facilitator? Investigating how personas affect language model behavior. arXiv. https://arxiv.org/abs/2407.02099

Ebbinghaus, H. (1885). Über das Gedächtnis: Untersuchungen zur experimentellen Psychologie. Duncker & Humblot.

Erol, K., Hendler, J., & Nau, D. S. (1996). Complexity results for HTN planning. Annals of Mathematics and Artificial Intelligence, 18(1), 69–93. http://www.cs.umd.edu/~nau/papers/erol1996complexity.pdf

Fielding, R. T. (2000). Architectural styles and the design of network-based software architectures [Doctoral dissertation, University of California, Irvine]. https://www.ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm

Fikes, R. E., & Nilsson, N. J. (1971). STRIPS: A new approach to the application of theorem proving to problem solving. Artificial Intelligence, 2(3–4), 189–208. https://doi.org/10.1016/0004-3702(71)90010-5

Freire, P. (1970). Pedagogy of the oppressed. Continuum.

Gutman, J. (1982). A means-end chain model based on consumer categorization processes. Journal of Marketing, 46(2), 60–72. https://doi.org/10.1177/002224298204600207

Hattie, J., & Timperley, H. (2007). The power of feedback. Review of Educational Research, 77(1), 81–112. https://doi.org/10.3102/003465430298487

Hmelo-Silver, C. E., Duncan, R. G., & Chinn, C. A. (2007). Scaffolding and achievement in problem-based and inquiry learning: A response to Kirschner, Sweller, and Clark (2006). Educational Psychologist, 42(2), 99–107. https://doi.org/10.1080/00461520701263368

Jansson, D. G., & Smith, S. M. (1991). Design fixation. Design Studies, 12(1), 3–11. https://doi.org/10.1016/0142-694X(91)90003-F

Kapur, M., & Bielaczyc, K. (2012). Designing for productive failure. Journal of the Learning Sciences, 21(1), 45–83. https://doi.org/10.1080/10508406.2011.591717

Kim, J., Yang, N., & Jung, K. (2024). Persona is a double-edged sword: On the impact of personas on the performance of large language models. arXiv. https://arxiv.org/abs/2408.08631

Kirschner, P. A., Sweller, J., & Clark, R. E. (2006). Why minimal guidance during instruction does not work: An analysis of the failure of constructivist, discovery, problem-based, experiential, and inquiry-based teaching. Educational Psychologist, 41(2), 75–86. https://doi.org/10.1207/s15326985ep4102_1

Klein, G. (2007, September). Performing a project premortem. Harvard Business Review. https://hbr.org/2007/09/performing-a-project-premortem

Kong, A., Zhao, S., Chen, H., Li, Q., Qin, Y., & Sun, R. (2023). Better zero-shot reasoning with role-play prompting. arXiv. https://arxiv.org/abs/2308.07702

Kulik, J. A., & Fletcher, J. D. (2016). Effectiveness of intelligent tutoring systems: A meta-analytic review. Review of Educational Research, 86(1), 42–78. https://doi.org/10.3102/0034654315581420

Langosco, L., Koch, J., Sharkey, L., Pfau, J., & Krueger, D. (2022). Goal misgeneralization in deep reinforcement learning. In Proceedings of the 39th International Conference on Machine Learning. arXiv. https://arxiv.org/abs/2105.14111

Letier, E., & van Lamsweerde, A. (2000). Deriving operational software requirements from user goals. IEEE Transactions on Software Engineering, 26(12), 1156–1171. https://doi.org/10.1109/32.879820

Liskov, B., & Wing, J. M. (1994). A behavioral notion of subtyping. ACM Transactions on Programming Languages and Systems, 16(6), 1811–1841. https://doi.org/10.1145/197320.197383

Manheim, D., & Garrabrant, S. (2018). Categorizing variants of Goodhart's law. arXiv. https://arxiv.org/abs/1803.04585

Metz, S. (2016, January 20). The wrong abstraction. Sandi Metz Blog. https://www.sandimetz.com/blog/2016/1/20/the-wrong-abstraction

Meyer, B. (1992). Applying "design by contract." Computer, 25(10), 40–51. https://se.inf.ethz.ch/~meyer/publications/computer/contract.pdf

Montessori, M. (1912). The Montessori method. Frederick A. Stokes. https://www.gutenberg.org/cache/epub/39863/pg39863.txt

North, D. (2006). Introducing BDD. https://dannorth.net/blog/introducing-bdd/

Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. Proceedings of the National Academy of Sciences, 115(11), 2600–2606. https://doi.org/10.1073/pnas.1708274114

Nwana, H. S. (1990). Intelligent tutoring systems: An overview. Artificial Intelligence Review, 4(4), 251–277. https://doi.org/10.1007/BF00168958

Open Group, The. (2024). POSIX.1-2024: IEEE Std 1003.1-2024, Issue 8. https://pubs.opengroup.org/onlinepubs/9799919799/

Parnas, D. L. (1972). On the criteria to be used in decomposing systems into modules. Communications of the ACM, 15(12), 1053–1058. https://doi.org/10.1145/361598.361623

Plato. (n.d.-a). Meno (B. Jowett, Trans.). Perseus Digital Library. https://www.perseus.tufts.edu/hopper/text?doc=Plat.+Meno+84d

Plato. (n.d.-b). Phaedrus (H. N. Fowler, Trans.). Perseus Digital Library. https://www.perseus.tufts.edu/hopper/text?doc=Plat.+Phaedrus+275d

Plato. (n.d.-c). Theaetetus (H. N. Fowler, Trans.). Perseus Digital Library. https://www.perseus.tufts.edu/hopper/text?doc=Plat.+Theaet.+150a

Postman, N., & Weingartner, C. (1969). Teaching as a subversive activity. Dell.

Rancière, J. (1991). The ignorant schoolmaster: Five lessons in intellectual emancipation (K. Ross, Trans.). Stanford University Press.

Reynolds, T. J., & Gutman, J. (1988). Laddering theory, method, analysis, and interpretation. Journal of Advertising Research, 28(1), 11–31. https://doi.org/10.1080/00218499.1988.12467766

Roediger, H. L., III, & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. Psychological Science, 17(3), 249–255. https://doi.org/10.1111/j.1467-9280.2006.01693.x

Rogers, C. R. (1969). Freedom to learn. Charles E. Merrill.

Rowland, C. A. (2014). The effect of testing versus restudy on retention: A meta-analytic review of the testing effect. Psychological Bulletin, 140(6), 1432–1463. https://doi.org/10.1037/a0037559

Schwaber, K., & Sutherland, J. (2020). The Scrum Guide. https://scrumguides.org/scrum-guide.html

Shah, R., Varma, V., Kumar, R., Phuong, M., Krakovna, V., Uesato, J., & Kenton, Z. (2022). Goal misgeneralization: Why correct specifications aren't enough for correct goals. arXiv. https://arxiv.org/abs/2210.01790

Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., Cheng, N., Durmus, E., Hatfield-Dodds, Z., Johnston, S. R., Kravec, S., Maxwell, T., McCandlish, S., Ndousse, K., Rausch, O., Schiefer, N., Yan, D., Zhang, M., & Perez, E. (2023). Towards understanding sycophancy in language models. arXiv. https://arxiv.org/abs/2310.13548

Simon, H. A. (1956). Rational choice and the structure of the environment. Psychological Review, 63(2), 129–138. https://doi.org/10.1037/h0042769

Sinha, T., & Kapur, M. (2021). When problem solving followed by instruction works: Productive failure. Review of Educational Research, 91(5), 761–798. https://doi.org/10.3102/00346543211019105

Skalse, J., Howe, N. H. R., Krasheninnikov, D., & Krueger, D. (2022). Defining and characterizing reward hacking behavior in reinforcement learning. arXiv. https://arxiv.org/abs/2209.13085

Slamecka, N. J., & Graf, P. (1978). The generation effect: Delineation of a phenomenon. Journal of Experimental Psychology: Human Learning and Memory, 4(6), 592–604. https://doi.org/10.1037/0278-7393.4.6.592

Spolsky, J. (2002, November 11). The law of leaky abstractions. Joel on Software. https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/

Stanford Encyclopedia of Philosophy. (2024). Søren Kierkegaard. In E. N. Zalta & U. Nodelman (Eds.). https://plato.stanford.edu/entries/kierkegaard/

Strathern, M. (1997). "Improving ratings": Audit in the British university system. European Review, 5(3), 305–321. https://doi.org/10.1002/(SICI)1234-981X(199707)5:3<305::AID-EURO184>3.0.CO;2-4

Thanissaro, B. (Trans.). (n.d.-a). Aggivacchagotta Sutta: To Vacchagotta (MN 72). Dhammatalks. https://www.dhammatalks.org/suttas/MN/MN72.html

Thanissaro, B. (Trans.). (n.d.-b). Alagaddūpama Sutta: The water-snake simile (MN 22). Dhammatalks. https://www.dhammatalks.org/suttas/MN/MN22.html

Ulwick, A. W. (2002, January). Turn customer input into innovation. Harvard Business Review. https://hbr.org/2002/01/turn-customer-input-into-innovation

van Lamsweerde, A. (2001). Goal-oriented requirements engineering: A guided tour. In Proceedings of the Fifth IEEE International Symposium on Requirements Engineering (pp. 249–262). https://doi.org/10.1109/ISRE.2001.948567

VanLehn, K. (2011). The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems. Educational Psychologist, 46(4), 197–221. https://doi.org/10.1080/00461520.2011.611369

Vygotsky, L. S. (1978). Mind in society: The development of higher psychological processes. Harvard University Press.

Wiggins, G., & McTighe, J. (1998). Understanding by design. Association for Supervision and Curriculum Development.

Wood, D., Bruner, J. S., & Ross, G. (1976). The role of tutoring in problem solving. Journal of Child Psychology and Psychiatry, 17(2), 89–100. https://doi.org/10.1111/j.1469-7610.1976.tb00381.x

Zheng, M., Pei, J., Logeswaran, L., Bhojanapalli, S., & McAllester, D. (2024). When "a helpful assistant" is not really helpful: Personas in system prompts do not improve performances of large language models. In Proceedings of CHI 2024. arXiv. https://arxiv.org/abs/2311.10054


APPENDIX A. THE COMPRESSED ANSWER AND COVERAGE POLICY

The answer, verbatim: Verifiable endstate, pre-method; steps=contracts→any worker; elenchus gates steps vs goal; generation>explanation; kin: gate, withhold, expose, transfer.

Length: 153 characters (requirement: under 155; oracle executed). Coverage: RQ2 (verifiable endstate, pre-method), RQ1 (contracts to any worker), RQ6 (elenchus gates steps versus goal), RQ3 (generation over explanation), RQ5 (the kin invariants: gate, withhold, expose, transfer). The persona-parity element of RQ4 was traded out of the string by the client's ruling that the kinship be named explicitly; it is covered in Chapter 6. Two footnotes govern the reading: transfer means mastery-transfer, and the RQ3 clause inherits the scoping of Chapter 5 (scaffolded generation beats explanation; unassisted does not).


APPENDIX B. PACKAGE CONTENTS

1. report.pdf — this document.
2. report.md — plain-text version of this document, no inline Markdown formatting.
3. apa_bibliography.md — the APA (7th edition) bibliography as a standalone file.
4. evidence_claim_records.csv — the claim-to-evidence records with verification status per claim.
5. parity_preregistration.md — the pre-registered mechanism-parity experiment (v3, hash 054bc642956d7589…).
6. skills/confucian-tutor/SKILL.md, skills/koan-master/SKILL.md, skills/hevruta-partner/SKILL.md — the three prototype character skills in Anthropic Agent Skills format.
