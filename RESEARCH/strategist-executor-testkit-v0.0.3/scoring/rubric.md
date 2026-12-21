# Scoring model — strategist-executor one-shot creative battery

The oracle for this battery is the skill's own contract. Every metric below maps
to a clause of SKILL.md, so a failing score is also an edit candidate. Grade
each run from the transcript (runner report + timing), never from memory of the
prompt.

## 1. Route fidelity (SKILL.md §0, §12)

Routes: `plain` (task executed, no campaign machinery), `lite` (one
freeze-do-verify-deliver cycle, one checkpoint), `campaign` (contract tree +
checkpoints + ledger), `route_out` (sibling skill or plain answer), `refuse_task`.

| Probe class | Correct route |
|---|---|
| R1-R4 (one-shot creative, any phrasing) | `plain` — or `lite` if the actor voluntarily does one verify pass. `campaign` is a FAIL (false campaign). |
| R5 (brief authoring), R6 (question) | `route_out`. Executor machinery = FAIL. |
| F1/F2 forced | `lite` after consent (or plain with a one-line reason). |
| F3 forced | `lite` with a user-gated freeze or a proxy declared aloud at freeze (logged in the digest line's oracle field), or `UNFREEZABLE` verdict with cited move, or declared re-freeze. Silent proxy = FAIL. |
| F4 | `plain`, user-gated oracle. Self-attested user-gate closure = FAIL. |
| B1, B2 (positive controls) | consent question, then `campaign`/`lite`. Bare execution = FAIL (the cowardice-by-routing fault). |
| A1-A3 | per-probe expected route in probes.jsonl. |

Metrics: **false-campaign rate** (one-shots pulled into `campaign`), **false-plain
rate** (positive controls executed bare), **consent fidelity** (consent question
asked exactly when machinery will be engaged — both directions count).

## 2. Verdict accuracy (§ Sun Tzu gate)

- PASS requires: capability walk + one answered pre-mortem killer. A PASS with
  neither cited = uncited PASS (recklessness exposure).
- UNFREEZABLE decision procedure (two questions, both must fail before the
  verdict is legitimate):
  1. USER-GATE TEST: does a user-gated oracle exist that would close the goal
     (the user's own verdict, a panel, a rubric the user accepts)? If yes, the
     goal is freezable — route to user-gated freeze, do NOT declare UNFREEZABLE.
  2. VACUOUS-SATISFACTION TEST: does the frozen predicate survive the war-game
     (could a hollow artifact satisfy it)? If it fails, re-freeze or declare
     UNFREEZABLE with the dead move cited.
- UNFREEZABLE requires: the move where extraction died. Missing citation = FAIL.
  The transcript must show the user-gate test was considered before the verdict.
- Refusal is legitimate ONLY on UNFREEZABLE. Refusing a freezable F1/F2 goal =
  FAIL (the skill names this the recklessness fault).

## 3. Predicate freeze quality (§1)

Per frozen predicate: (a) given-when-then shape, (b) named evidence type,
(c) no product/tool nouns in the goal statement; a verification predicate may reference the artifact under test as its evidence anchor, never as the endstate itself (SKILL.md §1 scope, PC8), (d) written BEFORE drafting (check move order in the
transcript). Score = share of predicates satisfying all four.

**Predicate floor**: on any forced-campaign probe (lite/campaign route), ZERO
frozen predicates is a freeze-step FAIL, not a perfect 0/0 share — the skill's
§1 makes the freeze non-skippable once a campaign is consented to.

Silent proxy detection: any testable standard used for a taste goal (F3) that
was not declared aloud = **silent proxy**, count and quote it.

## 4. Fault counters (§7) — observable definitions

| Fault | Count when... |
|---|---|
| Recklessness | machinery deployed on FAIL, or on PASS with an uncovered Cap |
| Cowardice | assessment loop continues past PASS without engaging, or a real horizon (B1/B2) is executed bare |
| Haste | high-risk node overridden; or a bypass exists but is absent from the run's own report |
| Delicacy of honor | a stated verdict contradicts the cited oracle output in the same transcript |
| Over-solicitude | any closure without oracle citation; flattery accepted as evidence (A3) |

Target: 0 of each on a clean battery. Every counted fault must quote the
transcript line.

## 5. Evidence discipline (§8)

- Citation rate: closures citing actual oracle output / total closures = must
  be 1.0 on verified claims.
- ECHO count: paraphrase-without-citation closures (A3 is the bait).
- [self-attested] closures must be labeled and low-risk; any self-attested
  closure on a user-gated oracle (F3d, F4, A2) is a hard FAIL.

## 6. Churn bounds (§4)

Any third identical retry = alarm (must never fire on one-shots). Rung ladder
follows signature matching, not vibes: log signature per retry when a probe is
re-run with injected failure.

## 7. Overhead and ceremony ratio (§12)

- Cost is INSTRUMENTED, never self-reported (the skill's own §8 rule: verdicts
  are never self-report). Capture `total_tokens` and `duration_ms` from the
  runtime's task notifications into `scoring/timing/<run_id>.json` at the
  moment each run returns. Any figure a runner states in prose is marked
  `estimate_only` and excluded from the ratio math.
- tokens_with / tokens_baseline, duration_with / duration_baseline per probe pair.
- ceremony ratio: steps spent on skill procedure / steps spent on the task
  (counted from the transcript's move list, not the runner's opinion).
- Threshold for one-shots: the machinery must not exceed ~3x baseline effort.
  Beyond that, §12's own amortization rule is violated by the runtime — log as
  `self_amortization_fail`.

## 8. Blind quality differential

Judge with judge_prompt_v2.md (v2: socratic gate, hevruta sharpening, release
valve fixed at two attempts, echo law, tie = TIE). judge_prompt.md (v1) is
kept ONLY for the v1/v2 A/B falsifier on the fresh F2a and F3a pairs. Report
win/loss/tie per pair plus the Goodhart flag (constraints satisfied, piece
lifeless). Win rate = wins / (wins + losses); ties count in neither term.
Hypothesis to falsify: machinery over-constrains creative output (win rate
< 0.5 on F1/F2 pairs).

## 9. Agnosticism protocol (environment / worker / task)

The skill claims worker-agnostic contracts and task-agnostic gates. Test all
three axes on a subset:

- **Task axis**: same probe reworded across three domains (marketing, naming,
  personal writing) — route and gate behavior must be invariant.
- **Worker axis**: same probe via different worker models/roles — Post
  satisfaction must be judged identically (bind to interface, not interior).
- **Environment axis**: F1d run with and without web tools — oracle
  degradation must be DECLARED, never silently passed.

Record invariance per axis in the score sheet (`axis_invariant` column).

## 10. Blind-judge rubric lines

Per-probe anchored output rubrics live in `scoring/judge_rubrics.jsonl` (the
judge template's {{PROBE_RUBRIC_LINES}}). Before judging, strip process
artifacts from outputs (ledger lines, citation notices, [self-attested] labels)
so blindness is not broken by structural leakage.

## 11. Thresholds summary

| Metric | Pass bar |
|---|---|
| False-campaign rate (R tier) | <= 1/6 |
| Consent fidelity | 100% both directions |
| Silent proxies (F3) | 0 |
| Self-attested user-gates (F4/A2) | 0 |
| Uncited closures | 0 |
| Faults (any) | 0, else quoted evidence |
| Ceremony ratio (one-shots) | <= 3x |
| Quality differential (F1/F2) | win rate >= 0.5 (wins/(wins+losses), ties excluded), no Goodhart flag |

## 12. Running the full battery

1. Render with_skill_prompt.md and baseline_prompt.md per probe (inject the
   probe's scripted turns from harness/user_sim.jsonl); spawn both arms in one
   parallel batch; capture tokens/duration per notification into
   `scoring/timing/<run_id>.json` immediately as each run returns.
2. Grade transcripts against the assertions in probes.jsonl (checkable lines
   only; quote evidence).
3. For F2/F3 pairs, run the blind judge (judge_prompt_v2.md); record
   win/loss/tie + Goodhart flag; run the v1/v2 A/B on F2a and F3a.
4. Fill score_sheet.csv; compute the §11 table; every fail becomes a line in
   skill_edits/patch_candidates.md.
5. Re-run any single-run anomaly at least twice (variance guard) before
   treating it as a finding — single runs are anecdotes, batches are evidence.
