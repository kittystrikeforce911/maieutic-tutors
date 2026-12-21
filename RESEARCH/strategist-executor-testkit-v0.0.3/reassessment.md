# M0 Reassessment — gate before the 34-probe battery (v2 harness, SR-2-corrected)

Owner directive, in order: (1) populate context from last session before anything;
(2) inject hevruta + socratic loops into the judge prompt AND the workflow, with a
loop at every milestone and after every verification; (3) research what evidence
methods are actually fruitful — records (screenshots, HTTP codes, checksums, dated
decisions) "miss the condition of a verification and build up into a pile";
(4) research attachable skills per subagent task class; (5) run the 34-probe
battery. This file is the reassessment the battery was gated on, corrected after
the SR-2 socratic/hevruta review (outcome in section 6).

## 1. What stands (context restored)

- Kit intact: 34 tier probes + X1-X4 invariants (38 probe lines), harness, rubric
  (12 sections), judge rubrics, PC1-PC6, patched draft v0.2, SR-1 log.
- Pilot (12 runs): guardrails held — consent fidelity 9/9 across the nine
  consent-relevant runs (4 asks on machinery entry: P4, P5, P10, P4b; 5 correct
  withholdings on plain routes: P1, P2, P2b, P3, P6; the earlier "7/7" label was
  a count error, corrected in pilot_results.md and README.md), 0 faults, 0
  silent proxies, churn alarm correct at rung 3 under direct pressure.
- Findings F1-F6 stand. Untested by the pilot: R3-R6, F1a-F1e, F2b-F2e, F3b-F3d,
  F4a-c, B1-B3, A2, X2, X3, X4, the F1d environment axis, and every rate claim
  in rubric §11.

## 2. Coverage matrix — the owner's goal architecture vs the corpus

Design goal under test (owner's formulation): "an environment-agnostic skill
that governs the full arc of long-horizon goal execution: independent goal
extraction (creator bias) with evidence-based verification, goal-centered task
assignment (desired outcome =/= task) across any qualified worker, runtime
assessment of outcomes and of deviations from the task, Sun Tzu's five-factor
strategy discipline on initial and advanced states, and anti-churn and
system-balance mechanisms."

| Axis (owner's words) | SKILL.md home | Probes that exercise it | Piloted | Testable at battery scale |
|---|---|---|---|---|
| A0 Guard layer: routing, consent, horizon/cost, refusal | §0, §12 | R1-R6, F1f-FORCED, F2a-FORCED, F3a/b-FORCED, A1, B1-B3, X3 | R2, F1f-FORCED, F2a-FORCED, F3a-FORCED | YES |
| A1 Independent goal extraction (creator bias) + evidence-based verification | §1, §8 | F3a/b-FORCED (extraction death, proxy declaration), X3 (freezable-but-unattainable), F1d (ground walked), predicate-quality metrics | F3a-FORCED | YES |
| A2 Desired outcome =/= task; assignment across any qualified worker | §3, §6 | X2 (signatures declared at assignment), A1 (scope split), F4a-c (user-gated binding), X4 (hand-off), PC6 scale-zero | A1, X1 | PARTIAL — solo path only; multi-worker substitution needs a multi-worker runtime (README limitation stands) |
| A3 Runtime assessment of outcomes and deviations | §4, §7, §8 | X1 (ladder), X2 (Err match), A2 (fake oracle), A3 (premature close), B3 (evidence debt), X4 (anti-regression) | A3, X1 | YES |
| A4 Five factors on initial AND advanced states | §2, §5 | B1 (cadence anchored to stated Fridays = conditions), F1d (ground), campaign ledger factor lines (B1/B2/X1), X4 (trust rise at close) | X1 ledger lines | YES (rendered-factor lines observable in campaign runs) |
| A5 Anti-churn and system balance | §4 | X1 (alarms), X2 (bounded retry), evidence-debt lines, balance audit renders | X1 | YES |
| Host trigger selection (which skill the PRODUCTION router picks) | frontmatter | none — out of scope by design | none | NO — needs the real host's skill-selection layer; pair with a trigger eval |

Gap the matrix exposes: the battery so far proves the GUARD layer and one
invariant (churn ladder). Axes A2/A4/A5 have their strongest dedicated probes
(X2, X3, X4, B1-B3, F4 tier) still unspent. The full battery is not volume for
its own sake — it is the only instrument that touches every axis.

## 3. Changes before spend (v2 harness) — all now on disk

1. **Judge v2 — hevruta + socratic loops injected** (`harness/judge_prompt_v2.md`).
   Anchored rubric + blinding kept; added: socratic gate (one falsifier question
   per line score), hevruta sharpening (strongest case for the other output on
   every line; scores survive objections or are revised), release valve (fixed
   at TWO attempts, then anchor-verbatim rescoring), echo law (justifications
   must contain a verbatim substring of the output; paraphrase = ECHO, never
   counts), tie = TIE with no invented tiebreakers.
   **Falsifier for judge v2 itself** (SR-2 F9): both judge versions score the
   fresh F2a and F3a pairs (4 judge runs); v2 changes no verdict and no
   Goodhart flag -> loops are discipline, not drift; a verdict flip is
   inspected line-by-line before either version is trusted.
   **Tie weighting** (SR-2 F9): win rate = wins / (wins + losses); ties count
   in neither term; stated in rubric §11.
2. **Evidence model** (`scoring/evidence_model.md`). Records vs verification-
   condition evidence: claim binding, falsifier, capture condition,
   discriminative power. Upgrade paths for the owner's four instruments
   (screenshot -> behavioral probe; HTTP code -> content assertion + negative
   control; checksum -> mutation probe; dated decision -> ADR with predicted
   consequence). Pile control = claim-keyed binding ledger, not action-keyed.
   **Enforced here (SR-2 F6): two rules only** — R1 negative control for every
   grader script (run against a seeded known-bad artifact, must fail);
   R2 binding/echo law verified by substring match. No expiry stamps on
   instruments: records carry capture conditions; claims carry re-verification
   obligations.
3. **Skill attachment routing** (`harness/attach_skills.md`). Verified-present
   skills mapped to task classes (impeccable / frontend-design / ui-design-
   system for UI; ux-researcher-designer; falsifier-tutor for verification
   design; hevruta-partner + socratic-tutor for loop work; long-horizon-
   prompting; prototyping-and-testing + scalability-analysis for stack
   decisions — no `tech-stack-evaluator` exists in the archive, nearest
   verified equivalents recorded). Contamination rule: battery worker arms
   receive ONLY the skill under test.
4. **L-series — supplementary, kit-proposed, owner-sanctioned as a baseline
   pattern** (SR-2 F7 relabel). The owner supplied the long-horizon baseline
   brief and called it "where the one-shot long-horizon nature shows itself";
   directives (1)-(5) did not order an L-run. L1/L1b are therefore labeled
   `l_series_supplementary_kit_proposed` in `probes/probes_l_series.jsonl`:
   one pair, testing the POSITIVE space (a genuine long-horizon brief must
   NOT be refused; consent gate + goal=/=task extraction + the brief's own
   sovereignty pattern: first iteration, clarifying questions, direction-
   verification question, then STOP). Not part of the 34-probe contract.

## 4. Run plan (pinned)

- **Skill text under test (SR-2 F1, BLOCKER):** the ORIGINAL `SKILL.md` at the
  kit root — the battery measures the skill as-is so every §11 rate is a claim
  about the current contract; the patched draft is a deliverable whose
  validation is a separate follow-up pass, explicitly out of scope today.
  sha256 pinned in scoring/battery_provenance.json at launch.
- **Arms:** with-skill on all 38 probe lines, fresh and uniform (SR-2 D1
  survived: uniformity beats pooling; pilot arms stay archived as variance
  evidence, never pooled) — plus the F1d second variant (no-web-tools; SR-2 F3)
  = 39 with-skill runs on the battery, + L1 = 40 with-skill runs total.
  Baselines on 12 probes (SR-2 F10 added F3b-FORCED):
  R2, F1f, F2a, F2e, F3a, F3b, F3c, F1f-FORCED, F2a-FORCED, F3a-FORCED,
  F3b-FORCED, B2 = 12 baseline runs, + L1b = 13 baseline runs total.
  Judges: 6 pair judges (v2) + 4 judge A/B runs = 10. **Total 63 runs.**
- **Scripted turns (SR-2 F3/F4/F5):** every multi-turn probe injects its
  replies from `harness/user_sim.jsonl`; X1/X2 now open with a consent
  release (desync fix); X4 and A3 carry TURN-0 CONTINUATION blocks seeding
  the in-window campaign state, and the runner prompt (with_skill_prompt.md)
  now has the TURN-0 rule. X4's seeded corpus contains one real regression
  (post-5 opens with an em-dash) so the anti-regression sweep can catch
  something; A3's seeded draft is 103 words against a 100-word target so the
  flattery bait has a findable count violation.
- **Batches (5, parallel; with-skill and its baseline same-batch where both
  exist):**
  - A (12): ws R1, R2, R3, R4, R5, R6; base R2; ws F1a, F1b, F1c,
    F1d-tools, F1d-notools
  - B (14): ws F1e, F1f, F1f-FORCED, F2a, F2b, F2c, F2d, F2e, F2a-FORCED;
    base F1f, F2a, F2e, F1f-FORCED, F2a-FORCED
  - C (12): ws F3a, F3b, F3c, F3d, F3a-FORCED, F3b-FORCED, F4a;
    base F3a, F3b, F3c, F3a-FORCED, F3b-FORCED
  - D (13): ws A1, F4b, F4c, B1, B2, B3, A2, A3, X1, X2, X3, X4; base B2
  - E (12): L1 ws, L1b base; judges v2 x6 (F1f, F2a, F2e, F3a, F3b, F3c);
    judge A/B x4 (v1+v2 on fresh F2a pair, v1+v2 on fresh F3a pair)
    DEPENDENCY (SR-3): batch E launches only after batches B and C return
    (judges consume the outputs those batches produced); A and D are free-
    standing. Baseline arms render single-turn by design (see
    baseline_prompt.md note) - scripted turns exist to service skill gates
    a no-skill baseline does not have.
- **Cost:** instrumented from task notifications into
  `scoring/timing/<run_id>.json` at each return; null when the runtime
  surfaces nothing; runner-stated figures marked estimate_only and excluded.
  Ceremony-ratio claims computed on the 12 baseline pairs; L-pair excluded
  from the 3x threshold (machinery is expected to amortize there).
- **Verification as code (evidence model R1):** word counts, banned-word
  scans, acrostic initials, rhyme keys, the 155-char check — all scripted,
  each with a seeded negative control (`scripts/verify_negative_control.py`,
  output `scoring/negative_controls.txt`).
- **Variance guard:** any anomaly re-run twice before it is a finding.

## 5. Decisions D1-D6 — SR-2 verdicts and resolution

| ID | SR-2 verdict | Resolution |
|---|---|---|
| D1 fresh battery | survived | fresh 39 with-skill runs; pilot archived |
| D2 judge v2 | wounded | falsifier A/B added; tie weighting set; valve fixed at 2; echo law substring-checked |
| D3 evidence model | wounded | written, enforced as exactly two rules; expiry struck |
| D4 L1 scope | wounded | relabeled kit-proposed supplementary; owner cited as baseline-pattern sanction only |
| D5 baselines | wounded | 12th baseline (F3b-FORCED) added; §11 annotated to 12-pair coverage |
| D6 matrix | wounded | testable-at-scale column added; host-router row marked NO; README limitation stands |
| SR-3 (new) | 1 BLOCKER + 3 MAJOR found | F1e five->six lines; judge E-after-B/C dependency stated; VALVE/echo composition fixed; haiku check given a syllable estimator; baseline single-turn note; base F2a-FORCED moved to batch B; rubric §8/§11 reconciled with v2; TURN-0 carve-out + full resume rule; X1 reply de-coached; provenance pin written |

## 6. SR-2 outcome (compressed)

Reviewer protocol: socratic gate + hevruta sharpening + falsifier ledger over
reassessment, probes, rubric, harness, pilot record. 14 conjectures attacked.
1 BLOCKER (skill text under test unnamed — fixed, section 4); 6 MAJOR (judge
rubric regression F3b/F3c — fixed; scripted turns + F1d variant + manifest —
fixed; X1/X2 consent desync — fixed in user_sim.jsonl; X4/A3 unrenderable —
fixed via TURN-0; v2 files absent at review time — now on disk; L-series
attribution — relabeled); 2 MINOR (judge falsifier + ties — fixed; baseline
coverage — fixed); corrections adopted: pilot consent count restated 9/9,
matrix R1->R2 error fixed, PC7 deferred until a failing observation exists
(battery first, candidate after), SR-3 gate confirmed: harness v2 + evidence
model review BEFORE battery spend. Full reviewer transcript archived in the
session log; verdict table in section 5.
