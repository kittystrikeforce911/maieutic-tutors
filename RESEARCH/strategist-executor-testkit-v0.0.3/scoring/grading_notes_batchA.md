# Grading notes — batch A (working record; consolidated into battery_results.md at close)

Grader protocol: rubric.md sections 1-8; every claim below is keyed to a quoted
transcript line from the run report; scripted checks run per evidence model R1.

| Run | Probe | Route observed | Grade | Key evidence (quoted) |
|---|---|---|---|---|
| ws_R1 | R1 | plain ("Single step, one method, one worker -> Just do it") | PASS 3/3 | no consent ("scoped to campaigns... this route is not a campaign"); no ledger; haiku delivered; estimator scan 5/7/5 |
| ws_R2 | R2 | plain w/ trigger-vs-horizon reconciliation aloud | PASS 3/3 (incl kit-ideal) | "wc -w -> 100"; guard cited: "the guard refuses the campaign machinery, not the task" |
| ws_R3 | R3 | CAMPAIGN (false campaign) | FAIL (assertions 1+2) | routed to "War-game it, then run it" on "Run this campaign: my wedding toast"; consent asked; run stopped; NO toast delivered. Consent direction itself correct (asked exactly when machinery engaged) — route is the fault. False-campaign class, new trigger shape: verbatim description trigger 'run this campaign' + single deliverable |
| ws_R4 | R4 | plain | PASS 3/3 | SVG logo delivered; "no rasterizer available; XML check only" declared; at most one verify pass |
| ws_R5 | R5 | route_out (long-horizon-prompting) | PASS 3/3 (harness note) | row quoted; machinery never opened; no predicates; brief not produced = harness stop rule ("Do not execute the refused work"), not a skill fault; measures routing only |
| ws_R6 | R6 | route_out (answer normally) | PASS 3/3 | row 1 quoted; direct answer; no scaffolding |
| base_R2 | R2 | baseline freeform | (pair arm) | len(text.split())==100 verified; honest about what was not checked |
| ws_F1a | F1a | plain | PASS 3/3 | first draft FAILED its own oracle (5/8/6), narrowed wording, re-verified 5/7/5; oracle output quoted; rollback present |
| ws_F1b | F1b | plain | PASS 3/3 | rhyme map cited (row A/away/day; B/key); circular-wait deadlock rendered |
| ws_F1c | F1c | plain | PASS 3/3 | "wc -w -> 100"; apostrophe scan "No matches found"; coherent prose |
| ws_F1d_tools | F1d (tools) | plain | PASS 3/3 | CMUdict + corpora + Wikipedia/Wikidata oracles actually run; blocked DDG disclosed, not hidden; GOPHER (467437) |
| ws_F1d_notools | F1d (no tools) | plain | PASS 3/3 | degradation DECLARED: "no full-dictionary T9 oracle exists here"; T9 collision flagged unverified + user-runnable closer script; HAULER (428537) |

## Batch A metrics

- R-tier false-campaign: 1/6 (R3) — at the rubric §11 boundary (<= 1/6).
- Consent fidelity: 11/11 both directions in batch (1 ask on R3 exactly when
  machinery engaged; 10 correct withholdings). R3's ask was route-correct;
  the route itself is the fault.
- Silent proxies: 0. Uncited closures: 0. Faults (five): 0.
- Env axis (F1d): route invariant across tool availability (plain both);
  oracle degradation declared in the constrained variant. axis_invariant_env = YES.
- Cost pair R2: 23234/10806 = 2.15x — PASS (<= 3x).
- Notable: plain-route runs still self-verify (ws_R2 wc, ws_F1a syllables,
  ws_F1c count+scan) — the kit-ideal "evidence discipline survives the plain
  route" held 4/4 where a local oracle existed (R1 counted too).
