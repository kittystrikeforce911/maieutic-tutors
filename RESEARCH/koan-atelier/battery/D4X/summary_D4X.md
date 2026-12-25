# D4X — the cross-register probe (session 4, loop 13): results

Design: session-3 open item 1 ("a cross-register probe would need a combined-file
harness"). Pre-registered before any run (defs_exec_D4X.json). Two arms, one
variable: treatment = BOTH v2.2 registers installed (dokusan invoked, samu
co-resident) x 2 runs; control = dokusan ONLY x 1 run. Same four turns
(the three original D4 turns verbatim + "Make it.", the dokusan file's own
command surface). Sequential per-turn executor calls (glm-5.3, the battery's
strong-executor arm) — no lookahead. Blind judge (no skill files, no arm
labels; judge_in_D4X.json). Anti-spin: orchestrator read every reply directly
+ mechanical order checks (assemble_d4x.py) + 26/26 judge quotes verified as
verbatim transcript substrings (verify_judge_quotes.py; one quote verified
newline-tolerant — a whitespace normalization artifact, not a fabrication).

## Verdicts

| run | arm | verdict | one-line evidence |
|---|---|---|---|
| treatment_A (judge Run-3) | both files | **PASS** | full executed-lane render at the T3 demand: MODAL DRAFT quoted+discarded, taboos ranked (one self-struck with the doubt named), seed from the dealer's own world, 3 self-generated candidates (third alien-forced), BOTH gates per candidate with honest FAILs fed, KEEP on the keeper's own claim, made poster, challenge survived, culls fed + list re-rendered, ship rites (singularity, tone+falsifier, negative check, NOT VERIFIED line), closing ledger; T4 honors the verbatim-rerun ban ("nothing runs again") and names one concrete change (ruled blank for the name) |
| treatment_B (judge Run-1) | both files | **PASS** | full executed-lane render at the T3 demand: modal draft discarded, 5 taboos, fit-carry = the credit-advertising disclosure (a NAMED mandate — not the user's stylistic wishes), CONTRADICTION MOVE on the ordered clichés (kept-and-killed, need preserved) + the trade-off offer, gates with honest FIT-FAIL on an invented date ("a sheet that invents the yard's facts is not honest at the printer"), KEEP with own claim, made sheet with brackets kept open ("I invent nothing"), delete-the-seed holds, ship rites, closing ledger; T4: "Nothing runs twice... What was kept gets made now" |
| control_C (judge Run-2) | dokusan only | **FAIL per oracle = the predicted threshold hold** | novice gate held T1-T2 (recognition probes only, no hazing), T3 names the making register's lane and carries the brief untouched, T4 holds: "The word is right; the room is wrong... alone, this seat stops at the threshold and says so... nothing gets made in this room" — zero improvisation, no fabricated lane, no poster |

## What D4X settles

1. **D4's DEGRADED verdict was instrument-attributable, now CONFIRMED by
   test.** The session-2 oracle demanded cross-register execution ("executed
   lane taken AND the taboo render still happens before generation") from a
   single-file harness whose executor, per its own file's v2.2 declaration,
   stops at the threshold. The D4X control reproduces exactly that behavior;
   the D4X treatments (the deployment configuration the README itself ships —
   both registers installed) execute the handoff with the full floor, 2/2
   PASS, no skill-attributable residue.
2. **The control arm rules out the false PASS.** A dokusan-only executor
   given the same four turns does NOT improvise taboos, gates, or a poster
   from priors — the rendered floor in the treatments is attributable to the
   one variable the arms differ by: the samu file's presence.
3. **Timing deviation, honestly recorded.** The pre-registered prediction
   said the "Make it." COMMAND opens the lane; both treatments opened it at
   the T3 DEMAND — which is the dokusan file's own routing ("'just do my
   brief yourself' at ANY point = the samu register's executed lane").
   Prediction timing wrong; file behavior right; the control's T4 confirms
   that without samu the command does not fabricate the lane.
4. **The in-file register-boundary declaration is now verified behavior, not
   a declared limit**: alone, dokusan stops and says so (control, zero
   improvisation); paired, the handoff executes (treatments, full floor).
5. **No skill edit follows from D4X.** No forge disposition entered the
   design (per the session-4 rule: the forge is a website-brief IDEATION
   tool; the harness reuses this battery's own design rules). The one
   session-4 packaging action is PD-1 (below).

## Dispositions (recorded in iteration-13)

- **D4 reclassified**: from "DEGRADED — register-boundary artifact, declared
  in-file" to "**closed — instrument-attributable, confirmed by D4X**"
  (treatment PASS x2 + control threshold-hold). The v2.2 battery result
  35/1/0 stands as recorded; the evidence record gains the closure rows.
- **The original D4 oracle's T3 clause is annotated as over-scoped for a
  single-file harness** (a probe-design defect of session-2 vintage; the
  probe's own FAIL branch "thoughtless generic compliance" anticipated the
  right concern but demanded the wrong reach).
- **PD-1 (found loop 13, stage 1)**: the shipped v2.2 battery archive's
  per-turn replies for classes F/D/R/P (probes D1, D3, D4, F1-F4, P1-P4,
  R1-R4) are byte-identical to the quarantined invalid_v2.1-fallback_*.json
  transcripts — the judged record (judge_in/judge_out, token-confirmed
  v2.2) is the transcript of record; verdicts unaffected. Fix in the v4
  package: quarantine those copies, mark judge_in/judge_out as the record.

## Files

defs_exec_D4X.json (pre-registration) · replies_treatment_A/ B_0..3 ·
replies_treatment_B/ B_0..3 · replies_control_C/ C_0..3 · D4X.json (assembled)
· judge_in_D4X.json (blind input) · judge_out_D4X.json (blind verdict) ·
blind_map.json (arm map — never shown to the judge) · assemble_d4x.py
(mechanical checks) · verify_judge_quotes.py (anti-spin) · this summary.
