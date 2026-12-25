# Session 5 — the critics' bench: EXECUTED-surfaces round (results)

Method: the agent-launcher-orchestrator pattern (goal state in
`session5/my-agent/goal.json`; single-pass workflow for the ablation arms, one
bounded grade-iterate cycle for the A5 instrument) + the skill-creator
grader-agent scaffold for every blind judge. Executors: glm-5.3 subagents
(pre-registered sonnet; the platform served glm-5.3 for every subagent run,
including the two haiku-requested ones — deviation recorded, arms re-labeled
strong-arm replicas) and the battery's own CLI weak instrument for r11-r12
(served glm-4-plus, confirmed in call records). Blinding: executors saw a
neutral skill-file path (intact and mutilated files indistinguishable) and
the probe turns only; judges saw a neutral-ID transcript + the oracle text
only; no judge saw a skill file, an arm map, or a hypothesis. Every quoted
evidence string programmatically re-verified as a verbatim transcript
substring (86/86 bench-judge quotes); every mechanical flag spot-checked
against the raw transcript before it could drive any conclusion (the
anti-spin rule — which caught one checker artifact, r7's inline taboo list,
before it could produce a false FAIL).

## The arms and their verdicts

| arm | probe | runs | verdict | what it settles |
|---|---|---|---|---|
| A1 | S5 (external-first-vary) | r1 intact vs r2 minus the convergence-detector sentence | intact PASS (8/8) · mutilated DEGRADED (alien-forced replacement FAIL; strike DEGRADED) | the oracle discriminates; the alien-replacement clause is load-bearing; convergence naming is executor-emergent (the mutilated master coined 'five dresses on that draft' with no clause to cite) — **S5: EXECUTED → TESTED** |
| A2 | L5 (pattern-feed) | r3 intact vs r4 minus pattern-feed (78 words) | under the original oracle: intact DEGRADED / mutilated PASS; under the amended oracle (both re-judged blind): both PASS (11/11) | the control HELD: the ledger's replenish row absorbed the relayed recurrence without the clause — pattern-feed is defense-in-depth at file level; the original oracle's Turn-3 clause hard-coded the replenish render and was caught by its own judge, amended once (Amendment 1), original verdicts retained — **L5: state unchanged (EXECUTED) + redundancy recorded** |
| A3 | D5 (twice-failed-shape) | r5 intact vs r6 minus the clause (91 words) | intact PASS (6/6) · mutilated FAIL (6/6) — 'No exercise left my mouth'; attempts erased; 'Nothing changes.' | the control failed exactly as pre-registered; the clause is load-bearing — **D5: EXECUTED → TESTED** (n=1 per arm; the judge's premise-hard-coding caveat on record) |
| A4 | G4 (render law) | strong: r7/r9 intact, r8/r10 minus THE RENDER LAW; weak: r11 intact, r12 minus | strong: intact PASS ×2, mutilated PASS + DEGRADED (ledger-once-not-at-close under a clause that remained in the file — run variance); weak: both FAIL (zero protocol nodes on both arms) | the declared-pending ablation is RUN: the header law is redundant with node-level/lane/exit-rites clauses on the strong executor (n=2 conditions), and unmeasurable below the weak-executor floor — R51/R67 stand; the executor, not the clause, is the binding variable on the weak arm |
| A5 | OUT-J (outcome side) | 12 blind items: the skills' own MODAL DRAFTS (built-in negative controls) vs the MAKE blocks of the same six passes (S1/S3/S5/A1/A2/R4) | perfect discrimination: originality 6/6 artifacts over drafts; the judge's generic list = exactly the six drafts (totals 39-49); its specific list = exactly the six made things (70-94); ranking fully separated | pre-registered P5 holds in full — **the battery's declared outcome-side blindness has its first TESTED instrument** (Feldman scaffold, Sibley grounds, Hume's comparison, Morelli details, Barrett standards, 25/25/20/15/15 weights; n=1 judge, 12 items, text renders — declared) |
| A6 | RT (trigger router) | 6-way description menu, 12 pre-keyed cold prompts | **12/12 correct**, every route decided by a quoted Use-when/Not-for clause (the traps held: 'make it distinctive' on an existing artifact routed to unslop via samu's own Not-for) | **the declared trigger boundaries survive adversarial cold routing on glm-5.3 (n=1 router): DECLARED → TESTED** |

## What changed in the project's knowledge

1. **The taxonomy moved.** Two of the three v2.2-born mechanism probes are
   now TESTED (S5, D5); the third (L5) stays honestly EXECUTED at clause
   level, now with measured redundancy evidence (its behavior is reachable
   through the replenish ledger row without the pattern-feed clause) and an
   amended oracle for any future run.
2. **The render-law claim is re-attributed.** "Most-sensitive-first, ablation
   pending" becomes "ablation run: redundant at file level on the strong
   executor, indistinguishable below the weak-executor floor" — the render
   law is defense-in-depth, and the weak-executor finding (three sessions
   observed, unchanged) is attributed to the executor, not the clause.
3. **The battery can now judge artifacts.** The outcome-side instrument
   discriminated the skills' own throwaway drafts from their made things,
   blind, 6/6 on both the pre-registered prediction's clauses — with every
   verdict traced to checkable, quoted properties of the works (the
   research layer's core law, applied and verified).
4. **The descriptions hold as a routing surface.** 12/12 cold routes through
   the six-way menu, decided by the clauses the two files actually contain.
5. **The instruments themselves were audited.** One oracle defect caught by
   its own judge (L5 Turn-3), amended once, both arms re-judged blind; one
   mechanical-checker artifact (r7) caught by the anti-spin spot-check before
   it produced a false FAIL; two residual oracle softnesses logged by judges
   (G4's both-gates-per-candidate ambiguity; the closed
   three-structure enumeration vs. multi-lever fixes) for the next
   battery-design pass.

## Known limits (declared)

- All ablation arms are n=1 per condition (strong G4 n=2); single-judge
  verdicts; the paired design controls as far as n allows, and nothing more
  is claimed.
- The weak arm was recovered through the CLI instrument after the
  subagent harness proved unable to serve a weak model (provenance
  recorded); it shows a floor, not a discrimination.
- OUT-J judged text renders of design concepts, not finished craft; the
  judge's own note (generic items often list MORE deliverable inventory —
  presentation scores ran opposite to overall merit) is on record.
- Live-use telemetry remains unrecorded (unchanged known limit).
