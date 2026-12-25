# Loop 17 record (session 5 — phase 1: research population + plan compilation + pre-registration)

## Stage 1 — RESEARCH (the idempotent context population, backed sources)

Four domains were researched with web sources, each opened and quoted where
marked, before anything else ran (the user's idempotent-first directive):

1. **Logic chains applied to creative methods of working.** IBIS (Kunz &
   Rittel): issues / positions / arguments as the structure of design
   deliberation — "design as a process of argumentation (of the designer
   with himself or with others)", with transparency defined as the ability
   "to trace back the process of decision-making" (opened, verbatim).
   Constraint-based creativity: Stokes' paired-constraints model of the
   creative process (2013), Siemon 2025 (constraints significantly boost
   radical creativity), Hatchuel 2017 (constraints as obstacle/stimulus
   tension) — search-verified, snippet-level.
2. **Art criticism.** Feldman's four steps — description, analysis,
   interpretation, evaluation — "save your opinion for last" (opened,
   verbatim). The SEP on aesthetic judgment: judgments claim correctness,
   and "we cannot just judge that something is beautiful; we must judge
   that it is beautiful in virtue of its nonaesthetic properties" —
   Sibley's aesthetic/nonaesthetic dependence (opened, verbatim). Barrett's
   principles: "interpretations are persuasive arguments", "some
   interpretations are better than others", judged "by coherence,
   correspondence, and inclusiveness" (opened, verbatim).
3. **Art evaluation and judging.** Hume's standard of taste: the joint
   verdict of true critics with "strong sense, united to delicate
   sentiment, improved by practice, perfected by comparison, and cleared
   of all prejudice"; the test of time (opened, verbatim). The juried-art
   rubric: originality/creativity 25, technique 25, composition 20,
   theme/concept 15, presentation 15; top band "a distinctive idea or
   approach that stays with the viewer"; "judge against the division"
   (opened, verbatim).
4. **Curated and inferred works.** The curatorial rationale as a rendered
   logic chain: why these works, how they connect, what ideas they express,
   sequencing and space (search-snippet level — both candidate pages
   bot-walled; marked as such). Morelli's method: attribution inferred
   from "trifling details rather than identities of composition" —
   "the identity of the artist is expressed most reliably in the details
   that are least attended to"; Ginzburg's detective analogy; Freud's
   reading — divining "from the garbage (the 'refuse') of observation"
   (opened, verbatim).

Digest with citations and verification levels:
`research/session5-research-digest.md`.

## Stage 2 — MODEL (the research mapped onto the atelier's own mechanisms)

- The OBSERVED ban and the used-moves ledger are the Morelli discipline
  applied to the model itself: fixation is read from low-salience traces of
  the maker's hand, not from the composition's subject.
- "Every constraint CHECKABLE" and the KEEP's own-claim requirement are
  Sibley's dependence law operationalized: no verdict without nonaesthetic
  grounds.
- Comparative selection (swap-test; blind judges; rank-then-keep) is
  Hume's comparison and prejudice-removal marks institutionalized.
- The rendered ledger is a curatorial rationale: selection, reasons,
  connections, sequencing — the exhibition argument the samu register
  already writes, now recognized as such.
- The FEED table is an IBIS graph with MUST-fire backward edges: trigger
  (issue) → re-opened node (position) → evidence (argument); the render
  law supplies IBIS's own transparency criterion.
- Feldman's order (describe → analyze → interpret → evaluate) is the
  outcome-side judge's scaffold: the battery's declared blindness
  (distinctness/fit verified, goodness never judged) is exactly the step
  Feldman's method reaches last — and the rubric the session builds.

## Stage 3 — ARCHITECT (the plan and the pre-registration)

Orchestrator pattern (agent-launcher): goal state in
`session5/my-agent/goal.json`; phase routed to stage-launch; one bounded
grade-iterate cycle reserved (max_iterations 2). Arms A1-A6, one variable
each, all oracles and predictions sealed in `session5/preregistration.md`
BEFORE any run. Executor plan pre-registered (sonnet strong / haiku weak).
Blinding: neutral skill-file paths (intact and mutilated indistinguishable),
neutral run IDs, judges blind to skills, arms, and hypotheses.

## Stage 4 — TEST (staging verification, before launch)

- Mutilations: four surgical deletions, each target asserted to occur
  exactly once, word/line deltas printed (S5-m1: 31 words; L5-m: 78; RL-m:
  139; D5-m: 91); intact copies hash-verified byte-identical to the
  shipped v2.2 files.
- OUT-J materials: 12 items, fixed-seed shuffle, key kept off-judge; the
  first extraction (last-turn replies) was REJECTED in QA — it captured
  defense/analysis texts, not artifacts — and the instrument was corrected
  to paired turn-0 draft-vs-MAKE extraction (Amendment 0, dated) before
  any judge ran.
- Router materials: six descriptions verbatim; 12 prompts pre-keyed; key
  file separate.
