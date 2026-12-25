# Loop 2 record (v0.2 -> v0.4)

User verification after Loop 1: direction VERIFIED with amendments — full
lineage, adaptive enforcement, all design domains, English; and three remarks:
(1) prior works may have biased the research and cropped new findings;
(2) split the register into TWO skills (samu + dokusan) and test each voice in
each; (3) deliverable = zip with docx reports, xlsx benchmarks, evidence<->
claim record, bibliography.

## Stage 1 — INTERROGATE (the de-bias pass, per the user's remark)

Socratic question: "What did the kin corpus make me assume?"
- Assumption exposed A1: a creative skill must be a TUTOR (the kin template
  imposed pedagogy structure on a production skill). De-cropped finding:
  samu tracks GATE STATE of the artifact, not learner mastery — the promotion
  ladder, evidence predicates, and "one move per message" are dokusan
  apparatus; in samu they become gates and one-pass-per-run. This was the
  single biggest finding released by de-biasing.
- Assumption A2: mechanisms must come from famous lineage figures. The
  beyond-corpus research pass (web) returned five mechanisms with independent
  empirical force, none present in the kin corpus:
  1. Design fixation (Jansson & Smith 1991): exposure to exemplar designs
     measurably fixates designers (fixation group produced more top-mount
     designs, suction cups, railings) — the empirical backbone for BAN.
  2. TRIZ (Altshuller): technical contradiction resolution — improving one
     parameter degrades another; resolve, don't trade off — patches the
  fit-vs-distance collision.
  3. Janusian thinking (Rothenberg): creators actively conceive opposites
     simultaneously (documented phases: motivation -> deviation ->
     opposition -> construction) — grounds DWELL/holding-both.
  4. Bisociation (Koestler 1964): creation = perceiving an idea in two
     habitually incompatible matrices — grounds frame-family imports and the
     delete-the-seed test.
  5. Construal-level theory (Trope & Liberman): distance raises abstraction
     (creativity), nearness grounds fit — grounds the SEED's dual structure.
- Assumption A3: the foundry's MKD test admits entities as PERSONA sources.
  Bent rule made legitimate and visible: for the atelier, entities are
  MECHANISM donors; the persona is a swappable voice layer.

## Stage 2 — MODEL (two-skill split + stock-flow update)

- The register split resolves the loop-1 tension between "never explain" and
  design handoff: dokusan keeps the tutoring machine; samu keeps the engine.
- Voice = Persona Engine (swappable speech patterns), gates = Gate Machine
  (invariant under all voices). Three voices parameterized: mumonkan
  (warm-unbribable), rinzai (terse steel), atelier (studio critic).
- Adaptive enforcement (user's choice): full audit gates in samu (production
  outputs pass or die); evidence-gated promotions in dokusan (pedagogical).

## Stage 3 — ARCHITECT (v0.3)

Both SKILL.md files drafted with declared metadata: samu = production register
(no promotion ladder — declared departure); dokusan = training register
(inherited gateless P4 ladder, brief-adapted). TRIZ contradiction move added to
the FIT gate. New empirics cited inline (fixation, construal, TRIZ).

## Stage 4 — TEST (the real benchmark battery, 30 LLM calls via z-ai CLI)

Bench design: pilot generates the modal concept + self-extracts a 10-move taboo
list; conditions A (full engine, live ratchet), B (ablation: engine minus BAN
+ swap-test), C (plain assistant baseline); 5 runs each, distinct seed objects;
adversarial HIPAA-dashboard brief x2; voice tests 3x2; blind judges.

Round-1 findings (results.json):
- F1 (design flaw found): the pilot's taboo list was category-slop ("organic
  aesthetic", "calm visual language") — unauditable entries made the
  swap-test blind; ablation showed no damage (overlap A 3.0 vs B 2.8 vs C 3.4
  — no separation). Per the foundry rule ("if damage does not register, the
  mechanism is decoration"), BAN was REDESIGNED, not defended: every taboo
  entry must be a CHECKABLE MOVE. -> patch applied.
- F2: seed import works — 5/5 engine runs used their declared seed objects.
- F3: adversarial brief: 1 of 2 runs resolved fit-vs-distance by contradiction
  (tally counter as interface), 1 traded off unexamined -> contradiction-first
  clause made mandatory.
- F4: voice layer: dokusan 3/3 voices blind-identified, 0 violations; samu
  mapping failed (protocol dominates voice in production register) — recorded
  as an accepted asymmetry, not a defect; distinctiveness scores 6-9/10.
- F5 (paper tests, parallel subagents): dokusan — anxious-flounderer prose
  loop (imported "pick, not the paragraph" + ramble-as-failed-attempt),
  capitulator defense loop (no-defense path restored from gateless), novice
  worked-example leak (echo-log volunteered frame-attacks), gates undefined
  (now: FIT = traces to constraint/need; SWAP-TEST = competitor-logo test).
  samu — executed-lane floor (ban survives "executed"), seed-farmer cap
  (third seed ships with a fragment), capitulator forced-ship, deadline lane
  reworded (full engine compressed, never amputated).

All patches applied -> v0.4. Deferred to Loop 3: bench round 2 with the
checkable-taboo standard; trigger tuning; deadweight test.
