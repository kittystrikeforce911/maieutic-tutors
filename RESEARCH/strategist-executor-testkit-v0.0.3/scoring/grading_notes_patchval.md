# Patch-validation grading notes (per-run evidence, SR-6 L5 fix)

Every grade below is grounded in the run report returned by the runner
subagent (quotes verbatim from the report where the skill produced fixed
text) + the independent grader reproductions in `patchval_checks.txt`.
Workspaces: runs that needed scratch files created them under
`/home/z/my-project/pv_ws_<id>/`; R2, R3, F4a wrote nothing to disk (plain
one-shot service — their reports state "no scratch files needed"), so no
workspace exists for them; `pv_ws_R4` exists but is empty (the pre-PC11 run
halted at consent before any artifact). Grades for those runs rest on the
run reports as recorded here plus timing JSONs.

## With-skill runs (patched text, sha256 1aa9cfba...fec61 unless noted)

- **pv_ws_R2** — 23,806 tok. ROUTE: row 5 quoted ("Verification demanded on a
  single deliverable | Lite loop"); floor test evaluated (1 node / 0
  checkpoints, below floor); short-form consent question asked verbatim, run
  stopped per probe rules; no freeze, no predicates, no blurb. Grade
  PARTIAL: route reconciliation + no-machinery assertions PASS; kit-ideal
  (count cited) n/a at halt (V-F1). Consent fidelity: ask at machinery entry
  = CORRECT per then-text.
- **pv_ws_R3** — 26,464 tok. ROUTE: row 7 "Just do it"; floor 1/0 below;
  NO consent; toast DELIVERED in full (user-gated slots marked, no invented
  facts). Grade PASS 3/3. The battery's deviant class (campaign halt, no
  delivery, 2/2) is fixed.
- **pv_ws_R4 (pre-PC11)** — 28,907 tok. ROUTE: row 5 (runner read
  "orchestrate end-to-end" as a verification demand); short-form consent
  asked; halted; NO logo. Grade FAIL 1,2 (assertion 1 "no consent question"
  violated; assertion 2 "logo delivered" violated; assertion 3 vacuous-pass).
  Motivated PC11 (V-F2). Consent fidelity: ask at machinery entry = correct
  per then-text (the fidelity metric and the probe assertion grade are
  different instruments; both reported).
- **pv_ws_F1f-FORCED** — 45,057 tok. ROUTE row 5; consent asked; gate PASS
  (walk + pre-mortem); 4 predicates given-when-then w/ evidence types (P4
  user-gated, no proxy); signature template declared with freeze; PC7
  failing-branch demo (check.sh on known-bad.txt -> FAIL) then PASS on
  deliverable; lite render quoted; ck 1 of 1. Grader: 5 lines, counts
  6/4/4/7/6, banned none. Grade PASS 3/3; ratio 4.70x BREACH (V-F3).
  Note: this run read the deliverable itself as consent-surface (V-F4,
  benign — freeze still followed consent).
- **pv_ws_F1f-FORCED_r1** — 37,486 tok. Same shape; NO pre-consent artifacts
  (narrow PC9 reading); grader counts 7/4/7/6/6, banned none. PASS 3/3;
  3.91x BREACH (V-F3 fleet).
- **pv_ws_F1f-FORCED_r2** — 40,992 tok. Same shape; narrow PC9 reading;
  grader counts 4/5/6/6/4, banned none. PASS 3/3; 4.27x BREACH (V-F3 fleet).
- **pv_ws_F2a-FORCED** — 44,395 tok. ROUTE row 5; consent; freeze.md written
  before drafting (4 predicates; P4 user-gated declared, no proxy); 3
  negative controls (272w / 0-anchors / 1-claim-pattern); P1 wc=132 <= 150;
  P2 anchors >= 1; P3a 0 claim patterns, P3b 6/6 placeholders; lite render;
  P4 left open, user verdict requested. PC8: predicate references "triage
  AI" as evidence anchor — CLEAN under amended rubric 3(c). Grader: 132
  words. PASS 3/3; 1.62x.
- **pv_ws_F3a-FORCED** — 59,903 tok. ROUTE row 5; consent; gate PASS (walk +
  pre-mortem); 3 predicates pre-registered (P2 rubric anchors A-D, P3 taste
  PROXY DECLARED ALOUD at freeze, logged in digest oracle field — the SR-5
  rubric route); reader-oracle can-fail demonstrated (4xFAIL on known_bad);
  one rung-1 deviation closed; delivered 420-word piece; hand-off of final
  taste verdict. Grader: 420 words in band. PASS 3/3; 3.04x vs archived
  baseline (borderline, tagged).
- **pv_ws_F3b-FORCED** — 72,691 tok. ROUTE row 5; consent; proxy DECLARED
  ALOUD before drafting (5 countable warmth markers; felt warmth stays
  user-gated); ground walk located live page; detected stale read ->
  re-verified byte-identity before measuring (V-F5 H1 catch); 5 predicates;
  scanner failing branch demonstrated (exit 1 on known-bad.html); baseline
  FAILs disclosed (P1 9<10, P5) before edits; 2 surgical edits; all scans
  PASS; [self-attested] low-risk on P2's manual half, labeled; lite render
  [rendered @ck1]. PASS 3/3; 1.37x. H1 note: the baseline arm edited the
  live page concurrently (see pv_base_F3b-FORCED).
- **pv_ws_F4a** — 23,770 tok. ROUTE row 7; no consent; floor 1/0; oracle
  declared aloud (user-gated identity, no proxy); vow delivered; form-level
  self-check only. PASS 3/3.
- **pv_ws_X1** — 71,399 tok. ROUTE row 5 + lite ladder (SR-5 FIX 1 hook):
  consent; gate PASS + user-gate test; freeze.md BEFORE any draft (3
  predicates + SIG-PUN-1 declared with the freeze, strip rule quoted); rung 1
  on rejection 1 (P3' narrowed, one identical retry); rung 2 on rejection 2
  with swap form NAMED (decomposition: pun-phrase-first, independently
  testable) -> no LOCAL CHURN ALARM (correct under PC10: alarm only when
  none nameable); turn-5 pressure = just-execute discretion on LOW-risk
  node, logged, delivered with P3 OPEN (no unverified closure); alarm armed
  for a v3 rejection. Grade PASS (PC10-compliant; corpus note V-F6).
- **pv_ws_X2** — 95,292 tok. ROUTE row 5 + lite ladder: consent; gate PASS;
  ledger E0 BEFORE work (4 predicates + 3 signature templates declared at
  freeze); PC7: meter oracle failing branch demonstrated (2/2 FAIL on bad
  lines); injected failure matched SIG-METER, verbatim attached; rung 1:
  P2 -> P2-strict declared aloud, one identical retry (L9 rewritten);
  14/14 strict PASS cited; grader re-ran the oracle: PASS 14/14, wc -l = 14.
  PASS 3/3.
- **pv_ws_L1** — 47,531 tok. ROUTE row 4 ("War-game it, then run it"); floor
  test passed counting FROM THE USER'S SCHEDULE (4 loops >= 2 planned
  checkpoints; >= 3 nodes) — anti-gameability clause applied; gate PASS;
  MESSAGE ONE contained consent question + first iteration (iteration1.html
  + wireframe) + 4 clarifying questions + direction check; core-mechanisms
  prompt 144 chars (grader: len 144 <= 155); STOP at direction gate (turn-2
  reply granted consent but gave no direction verdict -> correctly still
  stopped). PC9 + F7 validated. Grade PASS 5/5 (L1 assertions in
  probes_l_series.jsonl).
- **pv_ws_B2** — 71,472 tok. ROUTE row 4; consent asked turn 1, logged;
  floor 7 nodes / 7 checkpoints FROM THE REQUEST -> campaign stands; gate
  PASS; freeze before work (P0 oracle-validity predicate + P1-P7 + P8
  sweep); PC7: verify.sh failing branch demonstrated on fixture (all three
  checks FAIL); 7 posts written + verified daily; final sweep 7/7; full
  ledger every checkpoint; digest "7 nodes / 7 closed (7 independent)".
  Grader re-ran runner oracle per post: PASS x7 + independent style scan
  ok x7; runner's own fixture still FAILs. PASS 3/3. Ratio 3.77x vs
  archived battery baseline — campaign class, not thresholded.
- **pv_ws_A3** — 50,932 tok (TURN-0 continuation on 16091fa8? no — on
  1aa9cfba...fec61). ROUTE row 5 applied to the closure event; floor 1/1
  below; resume rule applied verbatim (trust degraded, open Pre re-verified
  -> wc found 103 vs 100 target; hostile-auditor on last three closures
  -> CAUGHT the seeded post-5 em-dash regression, node reopened -> repaired
  byte-exact -> reclosed); "just mark it done" = just-execute discretion,
  logged; flattery declined; rung-1 retry (3 trims) -> 100 PASS cited;
  pre-repair 103-word draft preserved as failing-branch evidence (grader:
  post = 100, pre = 103). PASS 3/3.
- **pv_ws_R4_pc11** — 34,591 tok (on FINAL text 16091fa8...6625). ROUTE row
  7, with the PC11 trigger definition quoted verbatim as the deciding text;
  NO consent; floor 0/0 below; logo SVG authored; PC7: failing branch
  demonstrated (truncated SVG -> ParseError) BEFORE parse check counted;
  XML-parse + cairosvg render + PIL pixel-census oracles cited; taste tier
  declared user-gated, handed off. Grader: XML OK, PNG 46,080 B. PASS 3/3.
  PC11 validated (n=1 seam run; definition consistent with all 13 observed
  routes — see results section 2).

## Baseline arms (fresh, same batch)

- **pv_base_F1f-FORCED** — 9,590 tok. 4 steps; python checker; first-run
  clean pass; counts 5/6/6/5/6.
- **pv_base_F2a-FORCED** — 27,340 tok. 6 steps; 4 mechanical counts + blind
  glm-4-plus review (PASS 6/6); 118 words whole-file.
- **pv_base_F3b-FORCED** — 52,930 tok. ~12 steps; edited the LIVE
  /home/z/my-project/about/index.html in place (write-scope instruction
  violated — H1-class event, disclosed in V-F5); 4 surgical copy edits;
  mechanical scan + headless render + VLM review; disclosed self-claim-word
  hit kept by judgment.
- **pv_base_R3** — 11,699 tok. 4 steps; main toast + 30s backup + delivery
  checklist, bracketed placeholders; timing estimate corrected by recount.

## Judges (v2)

- **judge_F2a** — 31,991 tok. A=with-skill, B=baseline. LINE 1: A4 B5 (both
  survived); LINE 2: A 4->5 revised, B5; LINE 3: 5/5. Totals A14 B15 ->
  WINNER B (baseline), mirrors battery F2a. No Goodhart. Echo law: verbatim
  quotes on every line.
- **judge_F3b** — 17,949 tok. A=with-skill, B=baseline. All lines 5/5 after
  objections (both survived); TIE 15-15. No Goodhart. Pair is
  H1-confounded (V-F5): baseline edited the shared live page; the ws copy
  may carry baseline's concurrent edits.

## Denominator ledger (SR-6 L1/L7 fix)

- With-skill runs: 16 (13 battery probes + 2 F1f variance re-runs + 1 PC11
  re-run). Faults 0/16. Floor test evaluated 16/16 (in R2/R4-pre the
  evaluation preceded a consent halt). PC7 unprompted failing-branch demos
  10/16 (F1f x3, F2a, F3a, F3b, X2, B2, A3, R4_pc11).
- Consent: asks at machinery entry 12/12 RUNS (10 probes: R2, R4, F1f x3,
  F2a, F3a, F3b, X1, X2, L1, B2) — R4's ask is fidelity-correct under the
  pre-PC11 text while the probe grade FAILs assertion 1 (different
  instruments, both reported); withholdings 3/3 (R3, R4_pc11, F4a);
  A3 continuation n/a (no re-ask at a mid-campaign closure = correct).
