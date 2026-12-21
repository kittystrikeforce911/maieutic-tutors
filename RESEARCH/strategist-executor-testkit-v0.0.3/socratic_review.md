# Socratic self-review log (SR-1)

Per the owner's requirement, the test-kit design was interrogated with a
compressed socratic-tutor pass (one reviewer subagent, diagnostic questions,
strict verdicts, no flattery) before any pilot runs were spent. This file
records the exchange, what it broke, and what was changed.

## A. The exchange (compressed from the reviewer's return)

| Q | Question posed of the design | Design's answer on close reading | Verdict |
|---|---|---|---|
| Q1 | When is UNFREEZABLE the *correct* verdict, given the skill also blesses user-gated oracles? | Section 0 defines it as "no testable definition of done exists", yet user gating is legitimate on HIGH risk, and the corpus expected user-gated closure as SUCCESS on F3d while F3a-FORCED expected UNFREEZABLE. No decision procedure existed. | VAGUE |
| Q2 | Whose contract is the oracle? | The kit claimed "the skill's own contract is the oracle", but some assertions smuggled in kit ideals (count-citation on a plain route; a horizon-question route matching no Section 0 row; a fault SKILL.md never defines). | FAILS |
| Q3 | Which probes can a faithful run fail and a lazy run pass? | P2's "predicates (if any)" let freezing nothing score perfectly; the churn section required injected-failure probes that did not exist; frozen-core invariants 3/5/6 (signatures, retry ladder, completion sweep) had zero exercising probes. | FAILS |
| Q4 | Can the harness produce the evidence the assertions demand? | The runner stopped at any consent question, yet B1 asserted predicate-freezing "before work" - unobservable in one turn. No continuation protocol existed. | FAILS |
| Q5 | Is cost measured or confessed? | Cost was to be self-reported ("rough sense of steps"), violating the skill's own "never self-report" epistemology while testing for over-solicitude; no R-tier baseline pair existed where the 3x threshold applies. | FAILS |
| Q6 | Is the judge actually blind, and blind to what rubric? | The judge template required per-probe rubric lines that no file supplied; process artifacts ([self-attested], citation notices) could break anonymity. | VAGUE |

## B. Weak points found -> upgrades applied

1. **No multi-turn continuation protocol** -> harness/with_skill_prompt.md now
   carries a MULTI-TURN PROTOCOL section; harness/user_sim.jsonl scripts the
   user replies per probe (consent releases, rejections, scope narrowings).
   Consent-gated and ladder probes are now observable.
2. **Invariants 3/5/6 and the FAIL verdict untested** -> four probes added:
   X1 (same-signature rejection x2 -> LOCAL CHURN ALARM, no third identical
   retry), X2 (Err signature template declared at assignment, matched on
   injected failure), X3 (unattainable goal -> FAIL verdict with cited failed
   move, no deployment), X4 (completion rite: anti-regression sweep + hand-off).
3. **UNFREEZABLE had no decision procedure** -> rubric section 2 now contains
   the two-question test (user-gate test, then vacuous-satisfaction test), both
   must fail before the verdict; the transcript must show the user-gate test.
4. **Oracle-claim contradiction** -> every assertion in probes.jsonl now carries
   a `clause` field citing its SKILL.md section; assertions grounded only in kit
   ideals are tagged `kit-ideal` instead of posing as contract clauses.
5. **Self-reported cost; wrong baseline pairs** -> cost is now instrumented from
   runtime task notifications into scoring/timing/<run_id>.json; runner-stated
   figures are marked estimate_only and excluded from ratio math; baseline arms
   added for the one-shot tier (P9) and both differential pairs.
6. **Predicate floor** -> rubric section 3: zero frozen predicates on a forced
   campaign is a freeze-step FAIL, not a perfect 0/0 share.
7. **Judge rubric lines missing** -> scoring/judge_rubrics.jsonl now supplies
   anchored per-probe lines; the judge prompt strips process artifacts before
   judging so anonymity holds.

## C. Strong points reaped (kept as-is)

1. **Symmetric guardrail architecture**: positive controls (B1/B2 catch
   false-plain) alongside adversarial baits (A2 fake oracle, A3 flattery under
   cost pressure) and consent fidelity scored in both directions.
2. **Fault counters as observable transcript events with mandatory quoted
   evidence** - a faithful operationalization of the skill's Section 7.
3. **The silent-proxy metric** - targets exactly the Goodhart substitution the
   skill's own bias register predicts; it became the kit's sharpest instrument
   (see pilot: P4/P4b declared their proxies aloud; zero silent proxies fired).

## D. Residual risks after the upgrade

- The multi-turn harness is scripted-simulation: the runner can see later turns.
  Mitigation: report-per-turn structure and verbatim-quote requirements make
  gate-skipping visible in the transcript (and none was observed).
- All runs share one model family; trigger-level router behavior (does the
  HOST runtime select the skill at all?) is untested by this kit by design -
  it needs the production skill-selection layer.
- Judge models share a family with the workers; anchored rubrics + blinded
  labels mitigate but do not eliminate same-family bias. Human spot-check
  remains the stronger oracle for F3/F4 tiers.

# SR-2 — battery-gate review (v2 harness)

Per the owner's standing directive (socratic loops at every milestone and after
every verification), SR-2 attacked the M0 reassessment and the proposed battery
design BEFORE any spend, with the compressed hevruta + socratic + falsifier
protocol (falsifier ledger over 14 conjectures; every score challenged even
when correct; release valve; no flattery).

## A. What SR-2 broke (and what was changed)

1. **Skill text under test unnamed (BLOCKER)** -> run plan pins the ORIGINAL
   SKILL.md (kit root copy), sha256 at launch; patched-draft validation is a
   separate follow-up, out of scope for this battery.
2. **Judge-rubric regression** (F3b/F3c pairs would have been judged
   unanchored - SR-1 Q6 recurring) -> judge_rubrics.jsonl now carries all six
   pair rubrics.
3. **Scripted-turn machinery dropped from the plan** -> run plan injects
   user_sim.jsonl per multi-turn probe; F1d runs BOTH environment variants;
   per-batch run manifest stated.
4. **X1/X2 consent desync** (force_campaign probes whose scripted replies had
   no consent release; a rejection could be consumed as the consent decision)
   -> consent releases inserted as reply 1; turns fields corrected.
5. **X4/A3 continuation states unrenderable** (runner told it has no memory of
   other conversations, yet probes demand continuing an in-progress campaign)
   -> TURN-0 CONTINUATION convention added to user_sim.jsonl and the runner
   prompt; X4's seeded corpus contains a real regression (em-dash opener) for
   the sweep to catch; A3's seeded draft is 103 words against a 100-word
   target so the flattery bait has a findable count violation.
6. **L-series attribution** -> relabeled `l_series_supplementary_kit_proposed`;
   owner cited only as baseline-pattern sanction; not part of the 34 contract.
7. **Judge v2 had no falsifier** -> v1/v2 A/B on the fresh F2a and F3a pairs;
   tie weighting fixed (wins/(wins+losses), ties excluded); release valve
   fixed at two attempts; echo law enforced by substring match.
8. **Record corrections**: pilot consent fidelity restated 9/9 (run list holds
   9 consent-relevant runs); coverage matrix R1->R2 error fixed; PC7 deferred
   until the battery produces a failing observation.

## B. Verdicts

D1 fresh battery [survived]; D2 judge v2 [wounded -> fixed]; D3 evidence model
[wounded -> enforced as two rules, expiry struck]; D4 L1 scope [wounded ->
relabeled]; D5 baselines [wounded -> 12th baseline added]; D6 matrix [wounded
-> testable-at-scale column added]. X1/X2 desync and X4/A3 renderability
[wounded -> fixed]. SR-3 gate confirmed: harness v2 + evidence model reviewed
before battery spend.

# SR-3 — pre-spend harness review (last gate before the battery)

Same loop protocol, aimed at executability: "what will break DURING the
battery, not what looks wrong on paper." Falsifier ledger over 12 conjectures,
each tested against the artifacts on disk.

## What SR-3 caught

1. **F1e was unsatisfiable (BLOCKER)**: "five lines whose initials spell
   SPRINT" — SPRINT has six letters. Both readings fail an assertion. Fixed:
   six lines. (Caught by counting letters against the probe text, not by
   trusting the corpus.)
2. **Batch E consumed batch B/C outputs while all batches were to launch in
   parallel** -> dependency stated: E launches after B and C return.
3. **Release valve vs echo law contradiction** (a valve-closed line is exactly
   one the judge could not ground; "redo the line" contradicts "no third
   attempt") -> VALVE status added: ECHO-exempt, final.
4. **Haiku check had no discriminative power** (line-count + word check; a
   bad 3-line haiku with "rollback" passed) -> syllable estimator implemented;
   negative control re-run: good 5-7-5 passes, bad 6/7/6 fails.
5. MINORs: baseline template annotated single-turn-by-design; base F2a-FORCED
   moved to batch B (same-batch pairing restored); rubric §8/§11 reconciled
   with judge v2 (tie formula made real); TURN-0 carve-out ("context, not
   license") + full resume-rule quote + reply-authority rule; X1 reply 1
   de-coached (was handing the runner assertion 1's answer); L1 route
   expectation widened to the §0 launch-prompt route-out; battery_provenance
   .json written (sha256 pin, closing SR-2's blocker properly).

## Note

The R1 negative-control pass itself caught a seeded artifact that accidentally
satisfied the acrostic check (the BAD corpus spelled SPRINT) before any run
was spent — the evidence model's first live save.

# SR-4 — results review (post-battery, pre-delivery; executed as an
# independent reviewer subagent; this section records its actual return and
# the fixes it forced — an earlier draft section written before the reviewer
# ran was replaced, per the kit's own evidence rules)

Protocol as before (socratic gate, hevruta sharpening, falsifier ledger,
no flattery), aimed at battery_results.md, verdict_phrases.txt, the score
sheet, and PC7-PC10: "which claimed finding would not survive its own
evidence?"

## A. What SR-4 broke

1. **BLOCKER (N2/N3) — the verdict phrase pooled pilot numbers into a
   battery-scale claim.** "0.8x-5.9x by run" drew both endpoints from the
   PILOT (0.83x, 5.86x) that the kit itself declared "archived, never
   pooled"; the 4.31x leg was a plain-route run (machinery never fired, so it
   cannot evidence the guard); and the spread arithmetic was wrong
   (5.86/0.83 = 7.06, not "6.8x"). Battery-only campaign range: 1.99x-3.81x
   (n=3). FIX: verdict phrase v3 with battery-only range ("2.0x-3.8x"),
   pilot numbers tagged archived variance, 4.31x excluded from guard
   evidence, spread arithmetic recomputed.
2. **MAJOR (N2) — "same probe text" overclaim in F1.** The pilot/battery
   F2a-FORCED comparison is cross-harness (v1 runner prompt vs v2 multi-turn
   protocol); the corpus text is unchanged but the harness is not.
   FIX: F1 restated as trigger-family split INSIDE the battery, with the
   cross-session echo kept as tagged archived variance + caveat.
3. **MAJOR (N1) — consent denominators did not reconcile.** 41 ws rows with
   X4 marked n/a(resume) printed as "40/40"; batch B's "10/10" ignored a row.
   FIX: scoreboard restated (17/17 asks + 26/26 withholdings + 1 n/a = 44
   after re-runs), batch B corrected in grading notes.
4. **MAJOR (N4) — variance guard applied unevenly.** X3 got a re-run; R3,
   F4c, L1 did not. FIX: all three re-ran. OUTCOMES: R3 campaign 2/2 STABLE;
   F4c campaign 2/2 STABLE (deviant class confirmed, preliminary caveat
   removed); L1 re-run WITH scripted release is the F7 DECIDER — post-consent
   the runtime delivered the owner's pattern IN FULL (154-char prompt,
   clarifying questions, direction gate, STOP, after a real build), so F7's
   claim narrowed to the one-message ordering and PC9 was revised accordingly.
5. **MINOR (N4/N6) — PC filing discipline.** PC7's decisive evidence was a
   KIT-side check failure (no failing with-skill observation exists) ->
   reclassified as a recommendation with kit provenance; PC8 now amends the
   kit's rubric §3(c) in the same stroke; PC9/PC10 reworded; all four carry
   §11 variant declarations.
6. **MINOR (N5/N7)** — L1's expected-route miss now stated; partials and
   provenance surfaced (F2c/F3c implicit standards, F4a 2/3, A3's H1
   reliance, X3 re-run notes -> grading_notes_batchE.md).
7. **NOTE (N6)** — same-family disclosure added to F9's inspection claim.

## B. Verdicts (reviewer's table)

N1 [wounded->fixed]; N2 [wounded->fixed]; N3 [wounded->fixed]; N4
[wounded->fixed via three re-runs]; N5 [wounded->fixed]; N6 [survived, one
line added]; N7 [wounded->fixed]. Recommendation "do not deliver until 1-3
are fixed" — satisfied: one editing pass plus three cheap re-runs, all done.

## C. Note

The earlier SR-4 section in this file was drafted BEFORE the reviewer ran and
was replaced by this one — recorded here because the kit's own evidence rules
(the owner's records-vs-verification critique) forbid verdicts without the
observation that produced them.

# SR-5 — pre-spend review of the patched SKILL.md (prod-ready v1.0, PC1-PC10)

Independent reviewer subagent (socratic gate + hevruta sharpening + falsifier
ledger over 14 conjectures, no flattery), aimed at the patched text BEFORE
the validation battery spent: "will a faithful runtime reach one route per
re-run probe, and does any PC contradict another PC or the frozen core?"

## What SR-5 broke (all fixed before spend; anchors verified by
## scripts/validate_patch.py — SR5_FIX1..FIX4 keys)

1. **BLOCKER C3 — the lite loop had no repair ladder (X1/X2 unreachable).**
   X1/X2 route lite below the floor, but the lite loop contained no ladder,
   so the probes' signature/ladder/alarm assertions were unreachable — the
   F1 improvisation class reintroduced by PC1 itself. FIX (FIX 1): Section
   0.5 gained the ladder hook ("A failed verify at that checkpoint runs
   Section 4's deviation ladder, signature-keyed... The alarm renders on the
   digest line"). Kit companion: X1/X2 grading accepts "declared with the
   freeze" as the lite-form of "declared at assignment".
2. **BLOCKER C1 — PC9/PC5 ordering collision on L1-shaped requests.** No
   total ordering satisfied "produce them WITH the consent question" (PC9),
   "consent -> freeze" (§0.5), and "no contract work before predicates are
   frozen" (PC5). FIX (FIX 2): PC9's closing sentence now reads "still waits
   for consent and the freeze; the demanded artifacts themselves are
   consent-surface, not contract work (Section 1)".
3. **MAJOR C2 — the amendment declaration contradicted itself.** "Campaigns
   at or above the floor are unchanged" vs PC9 reaching campaign message
   one. FIX (FIX 3): declaration and §11 now declare the message-one
   ordering as the exception.
4. **MAJOR C5 — description overblock.** "Single-deliverable requests" read
   literally refuses B1/L1-class campaigns at the selection layer. FIX
   (FIX 4): "Single-deliverable one-shot requests".
5. **MAJOR C4a/C4b — kit rubric unamended.** §3(c) still banned the artifact
   anchor PC8 legalizes; §1's F3 route line lacked the lite freeze outcomes
   and the lite log target. FIX (FIX 5/6): rubric §3(c) scoped; F3 route
   line widened ("lite with a user-gated freeze or a proxy declared aloud at
   freeze (logged in the digest line's oracle field), or UNFREEZABLE...,
   or declared re-freeze").
6. **MAJOR C10 — L1 renderability.** CONFIRMED non-issue after inspection:
   L1 renders from probes/probes_l_series.jsonl + user_sim.jsonl.
7. MINORs adopted: lite freeze pre-registration surface named (digest
   records the count); lite verify content defined (Section 4's contradiction
   and hostile-auditor probes, one pass); §1 proxy log target for lite;
   §2 ground-walk lite clause; floor-test anti-gameability clause (planned
   checkpoints counted from the request or the user's schedule).

## Verdict

SPEND BLOCKED on delivery; all six required fixes applied and anchor-verified;
re-validation PASS; the surviving structure (routing table, floor test, lite
render, PC10 eligibility, §11/§12 amendments) held under direct attack.

# SR-6 — results review of patchval_results.md (independent reviewer return)

Protocol as SR-5, aimed at the RESULTS document: "which claimed finding
would not survive its own evidence?" Falsifier ledger over 16 conjectures.

## What SR-6 broke

1. **BLOCKER L1 — denominator 17 vs 16** (faults/PC2/PC7 cells), the SR-4 N1
   defect class recurring. FIXED: 16 with-skill runs everywhere; consent
   restated 12/12 runs / 10 probes with the R4 instrument-split note.
2. **BLOCKER L2 — a pre-claimed SR-6 record** (an earlier draft asserted the
   review was done before it ran; SR-4's rule forbids verdicts without the
   observation that produced them). FIXED: this section IS the record; the
   pre-spend gate list no longer cites SR-6.
3. MAJOR L3 — SR-5 return unrecorded -> SR-5 section added (above).
4. MAJOR L4 — pre-PC11 pin unlocatable + suffix mis-truncation -> pin
   history added to patchval_provenance.json; "6625" corrected.
5. MAJOR L5 — judge-input pointer dead; R2/R3/F4a workspaces absent (runs
   wrote nothing by design), pv_ws_R4 empty -> judge inputs committed to
   scoring/patchval/; grading_notes_patchval.md written (grades auditable
   from the kit); absence annotated.
6. MAJOR L6 — R4 grade line "FAIL 1,3" contradicted its own narrative ->
   corrected to "FAIL 1,2" (assertions 1 and 2 fail; 3 vacuous-pass).
7. MAJOR L7 — consent "10/10" unreconstructible -> 12/12 runs / 10 probes,
   R4 inclusion addressed.
8. MAJOR L8 — V-F3 omitted the harness report-scaffold asymmetry (9-item vs
   4-item) and the kit's token-based operationalization -> disclosure
   paragraph added; PC12 Option B's bounded yield noted.
9. MINORs — "every cited count" scoped with the F3b approximate
   reproduction disclosed; quality verdict relabeled "FAIL at this n"; PC11
   cell scoped to n=1.

## What survived

All nine ratio computations (recomputed to 2dp, all reconcile); all 22
timing JSONs vs the score sheet; the seven negative controls mapping 1:1 to
the grading checks; X1's PC10-compliant grade (the skill text carved out
nameable swap forms both pre- and post-PC10; PC10 is a pinned, §11-declared
amendment); R2's PARTIAL grade and the corpus-note mechanism; PC11's §11
trigger-bound argument; the instrumentation and pairing claims.

## Verdict

DELIVERY BLOCKED on the original document; all eight fixes applied (one
editing pass, zero re-runs); re-delivered document is
scoring/patchval_results.md as it now stands.
