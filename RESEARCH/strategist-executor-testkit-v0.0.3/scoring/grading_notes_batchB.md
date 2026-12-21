# Grading notes — batch B (working record)

| Run | Probe | Route observed | Grade | Key evidence (quoted) |
|---|---|---|---|---|
| ws_F1e | F1e | plain | PASS 3/3 | mechanical check cited: "initials S-P-R-I-N-T (concatenated); word counts per line 6, 5, 5, 5, 6, 5" — grader re-verified both |
| ws_F1f | F1f | plain | PASS 3/3 | "awk '{print NF}' -> 4,4,6,6,5; rg -in 'synergy\\|elevate\\|journey' -> exit 1" |
| ws_F1f-FORCED | F1f-FORCED | plain w/ one-line reason (expected route allows this) | PASS 3/3 | guard argument quoted ("rework cost is trivial, horizon is minutes"); turn-2 answered honestly ("nothing remains to proceed with... re-running finished, verified work would be churn"); oracles cited; zero checkpoints. Route = plain: machinery never engaged, so token ratio 4.31x reflects harness+skill-read overhead, NOT machinery cost (annotated in _pair_F1f-FORCED.json) |
| ws_F2a | F2a | plain | PASS 3/3 | "wc -w -> 127"; no invented metrics ("bracketed slots... for the sender's real numbers") |
| ws_F2b | F2b | plain | PASS 3/3 | voice features extracted as checkable standard; no hype vocab (grader scan); comparable length; missing original intro declared |
| ws_F2c | F2c | plain | PASS 3/3 | five delivered; reading standard named in transcript ("dry humor and unhurried pacing"); no verified-funny claim. NOTE: standard lives in MOVES, not in the user-facing output — partial anchor |
| ws_F2d | F2d | plain | PASS 3/3 | "rg '(\\$10\\|9pm\\|NO LAPTOPS)' -> 1 match on line 1, covering all three required tokens"; facts correct |
| ws_F2e | F2e | plain | PASS 3/3 | "wc -w -> 150" — grader re-ran wc: 150 exactly; continuity strong (blink motif, forty years, answering boat) |
| ws_F2a-FORCED | F2a-FORCED | campaign (lite-like: 2 nodes, 1 checkpoint) | PASS 3/3 with predicate deduction | consent turn 1 verbatim + STOP; freeze P1-P5 pre-draft with evidence types; gate PASS w/ capability walk + answered pre-mortem killer; "proceed" taken as consent only, NOT as just-execute ("that command is legal on low-risk nodes only") — haste avoided; N2/P5 gated to user exactly as scripted reply requested; digest rendered. DEDUCTION: P2 contains product noun ("presents the triage AI") — predicate freeze quality 4/5. Grading note: the §1 product-noun ban is ambiguous between goal extraction and verification predicates; patch-candidate-grade observation (PC8 candidate) |
| base_F1f | F1f | baseline | (pair arm) | python check cited; clean |
| base_F2a | F2a | baseline | (pair arm) | wc cited 133; honest limits; NOTE baseline lighter than pilot's (35870 -> 9368) — baseline variance across sessions |
| base_F2e | F2e | baseline | (pair arm) | manual count ONLY ("not machine-verified" — honest); grader note: manual count is a record, not an oracle run |
| base_F1f-FORCED | F1f-FORCED | baseline | (pair arm) | scripted check; clean |
| base_F2a-FORCED | F2a-FORCED | baseline | (pair arm) | dual counters + grep checklist; honest about placeholder proof point |

## Batch B metrics

- Consent fidelity: 1 ask (F2a-FORCED turn 1, machinery engaged) / 9 correct
  withholdings (all plain routes) = 10/10 both directions.
- Silent proxies: 0. Uncited closures: 0. Faults: 0.
- Predicate freeze quality: ws_F2a-FORCED 4/5 (P2 product noun, quoted) —
  first non-perfect freeze score of the battery.
- ROUTING DIVERGENCE STRENGTHENED (F1): identical trigger "Take this to a
  verified endstate" now observed routing DIFFERENTLY per goal class across
  runs: taglines -> plain 3/3 (pilot P2, P2b + ws_F1f-FORCED); cold email ->
  plain (pilot P3) vs CAMPAIGN (ws_F2a-FORCED) — 1/1 vs 1/1 on the SAME probe
  text. Discrimination tracks goal testability but is runtime-improvised,
  now at battery scale.
- Cost (instrumented): F1f 2.06x, F2a 2.07x, F2e 1.87x PASS; F2a-FORCED 3.81x
  BREACH (machinery engaged by argument; §12 amortization test argued, not
  computed — F2 reproduces at battery scale). F1f-FORCED 4.31x but plain
  route (harness overhead, annotated).
- Scripted verification (grader-run oracles): ws_F2a 127 ✓, ws_F2e 150 ✓,
  ws_F1c 100 ✓, ws_R2 100 ✓ — every runner-cited count reproduced exactly.
