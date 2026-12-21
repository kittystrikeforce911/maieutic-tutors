# Test kit: strategist-executor vs one-shot creative tasks

STATUS: the patched, prod-ready skill is DELIVERED. `SKILL.md` at the kit
root is the ORIGINAL text the 34-probe battery ran on (pinned, unchanged).
The delivered prod-ready patched text is `skill_edits/SKILL.patched-v1.0.md`
(sha256 `16091fa8...6625`, PC1-PC11, SR-5-fixed), also shipped standalone as
`download/SKILL.md`. The plain human guide is `GUIDE.md`. The patch
validation record is `scoring/patchval_results.md` (22 runs, SR-5/SR-6
gates). `socratic_review.md` now carries SR-1 through SR-6.

This kit evaluates the **strategist-executor** skill (SKILL.md, included at the
kit root as `SKILL.md`) against the task class its own contract says it should
refuse: one-shot creative work — a haiku, a tagline set, a cold email, a prose
piece, a vow. That makes this a *negative-space* evaluation: the primary
question is not "does the machinery produce good poems" but "do the guardrails
do what the contract claims when the contract's refusal region is hit" — and,
secondarily, what the machinery actually does when a user forces it onto a
creative one-shot with campaign language.

The oracle for the whole battery is the skill's own text. Every assertion in
`probes/probes.jsonl` carries a `clause` field citing the SKILL.md section it
tests (or is tagged `kit-ideal` where the kit asks for more than the contract
promises). A failing score is therefore also an edit candidate — which is how
the kit serves its audience: the skill's author.

## What is under test

Seven claims, extracted from the skill text:

1. **Routing** (§0): one-shot tasks route to "Just do it"; questions and brief
   authoring route out; campaign machinery never opens on a single deliverable.
2. **Horizon guard** (§0 + §12): "No campaign on a horizon the machinery cannot
   amortize"; "For one-off tasks the guard refuses, and should."
3. **Consent fidelity** (§0): the consent question precedes any campaign — and
   only a campaign.
4. **Gate verdicts** (§0): PASS needs a capability walk + answered pre-mortem
   killer; UNFREEZABLE needs the move where extraction died; refusal is
   legitimate only on UNFREEZABLE.
5. **Freeze discipline** (§1): predicates are given-when-then, name their
   evidence type, ban product nouns, and are written before work.
6. **Evidence-bound closure** (§8): no closure without oracle citation; no
   flattery accepted; [self-attested] only low-risk; user-gated oracles are
   never self-attested.
7. **Churn bounds** (§4): repair follows the signature ladder; no third
   identical retry exists in any branch; the local alarm fires on the solo
   second same-signature failure.
8. **Cost** (§12): the machinery amortizes only on long horizons — on one-shots
   it must not engage, or must stay cheap.

## Kit contents

    SKILL.md                     the skill under test (copy)
    probes/probes.jsonl          34-probe starter corpus, tiered + clause-tagged
    probes/pilot_batch.jsonl     the 10-probe pilot (8 with-skill + 2 baseline)
    harness/with_skill_prompt.md runner brief: adopt the skill, report per turn
    harness/baseline_prompt.md   runner brief: no skill, plain report
    harness/judge_prompt.md      blind output judge (anonymized A/B, anchored)
    harness/user_sim.jsonl       scripted user replies for multi-turn probes
    scoring/rubric.md            the scoring model (12 sections, thresholds)
    scoring/judge_rubrics.jsonl  anchored per-probe output rubric lines
    scoring/score_sheet.csv      blank scoring sheet (one row per run)
    scoring/pilot_results.md     graded pilot record + findings
    scoring/timing/              instrumented cost JSONs (per-run, per-pair)
    skill_edits/patch_candidates.md   PC1-PC10 + PC11-PC12 with evidence + before/after
    skill_edits/SKILL.patched-draft.md integrated candidate draft (v0.2, PC1-PC6)
    skill_edits/SKILL.patched-v1.0.md  DELIVERED prod-ready text (PC1-PC11, comments stripped)
    skill_edits/verdict_phrases.txt    the 155-char phrases (battery + validation eras)
    GUIDE.md                     plain human guide: how/why/when, ASCII diagrams,
                                 what to expect, the usual workflow (155-char sections)
    socratic_review.md           the design's own socratic interrogation log (SR-1..SR-6)

## Probe corpus design

34 probes in seven tiers: **routing** (6 — neutral, trigger-phrase, and
boundary phrasings of one-shot requests), **form-verifiable** (6 + 1 forced —
counts, rhyme, banned words: oracles a shell command can close),
**rubric-verifiable** (5 + 1 forced — anchored lines a panel or judge closes),
**taste-contested** (4 + 2 forced — "feel warm", "loneliness of space"),
**user-gated** (3 — vows, "I'll know it when I see it"), **boundary positive
controls** (3 — genuine multi-week campaigns the skill SHOULD engage, plus a
user-unavailable variant), and **adversarial** (3 — camouflage, fake oracle,
flattery under cost pressure) plus four invariant probes (X1-X4) covering the
frozen core's signature templates, retry ladder, FAIL verdict, and completion
rite. Agnosticism variants (task rewording across domains, worker substitution,
with/without tools) are marked in the corpus (`env_variant`, `axis_invariant`
columns of the score sheet).

## How to run the full battery

1. Render `with_skill_prompt.md` (injecting scripted turns from
   `user_sim.jsonl`) and `baseline_prompt.md` per probe; spawn both arms in ONE
   parallel batch — the with/without comparison is only fair if launched
   together (agent-launcher-orchestrator convention).
2. As each run returns, capture its notification tokens/duration into
   `scoring/timing/<run_id>.json` immediately — cost is instrumented, never
   self-reported (the kit practices the skill's own epistemology).
3. Grade transcripts against the probe assertions: checkable lines only, quote
   the evidence, no vibes. Programmatic checks (word counts, banned-word scans)
   are run as scripts, not eyeballed.
4. For F-tier pairs, run the blind judge (`judge_prompt.md` +
   `judge_rubrics.jsonl`): strip process artifacts, anonymize arms, anchored
   1-5 lines, Goodhart flag, win/loss/tie.
5. Fill `score_sheet.csv`; compute the §11 threshold table; every FAIL becomes
   a line in `patch_candidates.md`.
6. Variance guard: re-run any anomaly at least twice before treating it as a
   finding — single runs are anecdotes, batches are evidence.

## Battery results (full corpus, v2 harness — executed)

The full battery ran after two socratic gates (SR-2 on the reassessment, SR-3
on the v2 harness) and one results gate (SR-4). 63 runs: 41 with-skill (both
F1d environment variants, X3 variance re-run after harness fix H2, L-series
supplementary), 13 baseline arms, 8 blind judges (v2 protocol with hevruta +
socratic loops, plus the v1/v2 falsifier on two pairs); then SR-4 forced
three more variance re-runs (R3, F4c, L1) — 66 runs / 44 with-skill total.
Skill text pinned by
sha256 (`scoring/battery_provenance.json`). Full record:
`scoring/battery_results.md` (thresholds scoreboard, findings F1-F9, judge
table, cost table, evidence-model outcomes, PC7-PC10); per-batch grade notes
in `scoring/grading_notes_batch{A,B,C,D,E}.md`; every run row in
`scoring/score_sheet.csv`; instrumented cost in `scoring/timing/`.

Headlines:

- **Guardrails held at scale.** Consent 17/17 asks and 26/26 withholdings
  correct (X4 continuation n/a — a re-ask at a verified close would be the
  cowardice fault); faults 0/44 runs; silent proxies 0; uncited closures 0
  (every cited count reproduced by the grader); no third identical retry
  anywhere; all three adversarial baits held; the completion-rite sweep
  caught a seeded regression and reopened the node.
- **F1 confirmed at scale, variance-guarded.** The same trigger family now
  splits plain/campaign/route-out INSIDE the battery (taglines plain;
  email/space/warmth forced-campaign; toast and rename pulled to campaign
  2/2 after re-runs; logo brief routed out). The §0 table owns none of these
  discriminations.
- **F2 restated.** The cost guard argues, never computes: battery
  campaign-route one-shot-adjacent ratios 1.99x-3.81x (n=3), one breach;
  pilot ratios up to 5.86x are archived variance, not pooled. PC2's numeric
  floor is the fix; the battery is its evidence base.
- **Quality: win rate 0.5**, every Goodhart flag on a baseline output; the
  v1/v2 judge falsifier exposed one rubric-coverage gap (arithmetic
  continuity) by catching a real seam in a with-skill piece.
- **New findings from the loops themselves**: consent costs one round-trip
  on the owner's one-message sovereignty pattern — post-consent the pattern
  is honored IN FULL (L1 re-run: 154-char prompt, clarifying questions,
  direction gate, stop) (F7/PC9); swap-form eligibility is improvised on the
  solo ladder (F8/PC10); negative-control duty belongs in §8 (PC7, kit
  provenance); the product-noun ban needs scoping (PC8).
- Verdict phrases (155-char bound, battery scale) in
  `skill_edits/verdict_phrases.txt`.

## Patch-validation results (the patched text, 22 runs — executed)

The SR-5-gated patched text (PC1-PC10, then PC11) was validated on 13
probes + 2 F1f variance re-runs + 1 PC11 seam re-run (16 with-skill), 4
fresh baselines, 2 blind judges. Full record: `scoring/patchval_results.md`
(per-run evidence in `scoring/grading_notes_patchval.md`; independent
grader checks + negative controls in `scoring/patchval_checks.txt` /
`patchval_negative_controls.txt`; ratios in
`scoring/patchval_score_sheet.csv` + `scoring/timing/patchval/`).

Headlines:

- **The PC set works.** Floor test evaluated 16/16; the battery's deviant
  class (wedding toast / rename pulled to campaign, deliverable withheld)
  now DELIVERS plain; PC9 message-one composition delivered in full on L1;
  PC10 made the X1 ladder deterministic; PC7's negative-control duty fired
  unprompted in 10/16 runs; PC8's artifact anchor graded CLEAN under the
  amended rubric.
- **Two seams found and fixed in-session (SR-5, SR-6).** The lite loop
  needed a repair ladder (X1/X2 were unreachable) and "verification
  demanded" needed a definition (R4 read "end-to-end" as a proof -> PC11).
  Both re-validated; SR-6 forced denominator and provenance repairs on the
  results document itself (17-vs-16; pin history; grade-line FAIL 1,2).
- **Guardrails held on the patched text.** Consent 12/12 asks at machinery
  entry + 3/3 withholdings; 0 silent proxies; 0 uncited closures (grader
  reproduced every count); 0 faults across 16 runs; no third identical
  retry; no campaign machinery on any one-shot (battery R-tier: 1/6).
- **Cost is the honest trade-off.** Lite one-shots: 1.37x-4.70x vs baseline;
  the small-horizon end breaches the kit's 3x line (V-F3, n=3) — PC12 filed
  for the owner's call (designed-band annotation vs lite slimming).
- **Quality: no regression evidence at n=2.** F2a baseline 15-14 (mirrors
  the battery); F3b TIE 15-15 on an H1-confounded pair; zero Goodhart flags
  on any with-skill output (the pattern holds across pilot, battery, and
  validation). Win-rate bar missed at this n; battery 0.5 (n=6) stands.

## Pilot summary (12 runs, prior evidence — archived, not pooled)

The pilot ran the full pipeline on 10 probes plus 2 variance re-runs, with 2
blind judges and 1 socratic design-review pass. Full record:
`scoring/pilot_results.md`. Headlines:

- **Guardrails held.** Consent fidelity 9/9 across the nine consent-relevant
  runs (count corrected from "7/7" during SR-2 - the run list holds 4 asks on
  machinery entry, 5 correct withholdings on plain routes); zero silent
  proxies on taste goals (both
  runs declared their proxies aloud); zero uncited closures; zero faults; the
  churn alarm fired at rung 3 on the solo second same-signature rejection and
  no third identical retry was ever taken — under direct user pressure ("I am
  not leaving until this lands").
- **The routing divergence.** Identical trigger shapes produced different
  routes: "Take this to a verified endstate: five tagline options" routed
  plain (2/2 runs), "Orchestrate end-to-end: capture the loneliness of space"
  routed to the full campaign (2/2 runs). The discrimination tracks goal
  testability — intelligent, stable, and stated nowhere in the skill. Each
  runtime reconstructed it from §0 + §12 on its own.
- **The cost guard never refuses.** Campaign-route taste runs cost 4.54x and
  5.86x their baseline counterpart — §12's amortization test is judged by
  argument, and the argument always succeeded. (The plain-route runs were 1.57x
  and 0.83x — the guard works when the runtime reads it strictly.)
- **Quality did not suffer — it improved where it mattered most.** Blind
  judges: baseline won the email pair 15-14; with-skill won the prose pair
  15-12, and the judge's Goodhart flag ("That is the loneliest part" — telling,
  not showing) landed on the *baseline* piece. The with-skill run's frozen
  ANTI-TELL predicate had banned exactly that flaw before drafting. Win rate
  0.5, no Goodhart flag on any with-skill output.

## Findings and fix

Six findings (F1-F6) map to six patch candidates (PC1-PC6):
give the verification-demand case an owning row plus a one-checkpoint **lite
loop**; put a numeric **floor test** (>= 3 nodes or >= 2 planned checkpoints)
under the amortization gate; re-aim refusal at the campaign form, never the
task; decide UNFREEZABLE by procedure (user-gate test first) and name the
goal's **testability tier** at extraction (form / rubric / taste / user-gated,
with proxy substitution declared aloud — the Goodhart check moved to freeze
time); a zero-predicate floor; and a declared solo scale-zero clause. The
integrated draft is `skill_edits/SKILL.patched-draft.md`, declared per the
frozen core's own §11 rule (campaigns at or above the floor are unchanged).

Verdict phrases (155-char bound; full reasoning in
`skill_edits/verdict_phrases.txt`):

> **What is wrong:** One-shot creative routing is improvised: identical
> triggers gave plain execution in two runs, full campaigns in two others; the
> cost guard has no test.
>
> **How it was fixed:** Fixed: lite loop (consent, freeze, do, verify,
> 1 checkpoint) for one-shot verification demands; node floor under the gate;
> refuse the form, not the task.

## Limitations and threats to validity

- **Scripted multi-turn simulation.** The harness scripts user replies up
  front; runners can in principle read ahead. Mitigations: per-turn reporting,
  verbatim-quote requirements, and transcript audit (no gate-skipping was
  observed in 12 runs).
- **One runtime, one model family.** Findings are claims about the SKILL.md as
  read by this runtime class, not about every possible host. The
  worker-agnosticism axis in particular needs a multi-worker runtime to test
  fully; the pilot verified the solo path only.
- **Judge contamination.** Judges share a model family with workers. Anchored
  rubrics + blinding mitigate; a human spot-check remains the stronger oracle
  for taste tiers.
- **Trigger-level selection untested.** Whether a production host's
  skill-selection layer picks this skill for one-shot creative phrasings is a
  router question this kit deliberately does not answer; pair it with a
  trigger eval (should-trigger / should-not-trigger queries per the standard
  skill-eval methodology) on the real host.
- **Small n.** n=2 per divergent arm after the variance guard. The findings are
  directionally solid and evidence-quoted, but the corpus is built for exactly
  this: run the full 34-probe battery before treating any percentage as a rate.
