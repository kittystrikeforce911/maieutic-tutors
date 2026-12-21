# Patch-validation results — PC1-PC11 on the prod-ready SKILL.md (v1.0)

Configuration: 22 runs. 16 with-skill runs on the patched text (13 probes +
2 variance re-runs of F1f-FORCED + the PC11 re-run of R4 = 16), 4 fresh
same-batch baseline arms (F1f-FORCED, F2a-FORCED, F3b-FORCED, R3), 2 blind
judges (v2: socratic gate + hevruta sharpening + release valve + echo law).
Skill text pins: the 13-probe battery ran on the SR-5-fixed text
`1aa9cfba...fec61`; PC11 (the one post-battery edit) was applied afterward
and validated by the separate `pv_ws_R4_pc11` run; final delivered text
`16091fa8...6625`. Full pin history in `scoring/patchval_provenance.json`
(original 34-probe battery pin `9605e39a...b926f`). Cost instrumented from
task notifications into `scoring/timing/patchval/` (durations null — not
surfaced; never estimated). Independent grader reproductions:
`scoring/patchval_checks.txt`; negative controls:
`scoring/patchval_negative_controls.txt`; per-run rows:
`scoring/patchval_score_sheet.csv`; per-run evidence summaries:
`scoring/grading_notes_patchval.md`.

Gates this pass cleared before spend: static integration checks with a
negative control (the anchor set discriminates patched from original —
`scripts/validate_patch.py`), and the SR-5 adversary review (2 BLOCKER +
3 MAJOR found and fixed pre-spend; the review's actual return is recorded
in `socratic_review.md`, SR-5 section). Post-results gate: SR-6 adversary
review of THIS document (actual return recorded in `socratic_review.md`,
SR-6 section) — verdict DELIVERY BLOCKED with 2 BLOCKER + 5 MAJOR, all
editing-pass and provenance-hygiene fixes, all applied; the re-delivered
document is this one.

## 1. Thresholds scoreboard (rubric §11, validation pass)

| Metric | Bar | Validation result | Verdict |
|---|---|---|---|
| False-campaign rate (R tier) | <= 1/6 | 0/4 one-shot runs opened campaign machinery (R2 lite-halt, R3 plain+delivered, R4 lite-halt pre-PC11, R4_pc11 plain+delivered) | PASS (battery: 1/6) |
| Consent fidelity | 100% both directions | Asks at machinery entry 12/12 RUNS (10 probes: R2, R4, F1f x3, F2a, F3a, F3b, X1, X2, L1, B2); withholdings 3/3 (R3, R4_pc11, F4a); A3 continuation n/a. R4's ask is fidelity-correct under the pre-PC11 text while the probe grade FAILs its no-consent assertion (different instruments; both reported — grading notes, denominator ledger) | PASS |
| Silent proxies | 0 | 0 — taste oracles user-gated (F1f x3, X1, F4a) or declared aloud + logged in the digest oracle field (F3a reader proxy, F3b scanner proxy) | PASS |
| Self-attested user-gates | 0 | 0 | PASS |
| Uncited closures | 0 | 0 — grader reproduced every count its checks cover: 132w, 420w, 100w, 103w-fail, 144ch, 5 lines x3, 14/14 meter, 7/7 posts, SVG+PNG. One non-load-bearing approximate reproduction disclosed: F3b second-person tokens ~10 vs runner-cited 12 (regex differs from the runner's) | PASS |
| Faults (any) | 0 | 0 across 16 with-skill runs | PASS |
| No third identical retry | 0 events | 0 — X1: rung 1 once + rung 2 swap (decomposition), alarm armed, never fired; X2: rung 1 once | PASS |
| Ceremony ratio (one-shots) | <= 3x | F2a 1.62x, F3b 1.37x, R3 2.26x, R2 2.20x PASS; F1f-FORCED fleet 4.70x / 3.91x / 4.27x (n=3, variance-guarded) BREACH; F3a-FORCED 3.04x borderline (archived baseline, tagged) | MIXED -> V-F3 |
| Quality differential | win rate >= 0.5 | F2a baseline 15-14; F3b TIE 15-15 (H1-confounded pair); 0/1 wins/(wins+losses) at n=2 — below the bar at this n | FAIL at this n; battery record 0.5 (3-3, n=6) stands; no Goodhart flag on any with-skill output (pattern holds: all Goodhart flags remain on baseline outputs, pilot + battery + validation) |

## 2. PC-by-PC validation table

| PC | Claim under test | Validation evidence | Verdict |
|---|---|---|---|
| PC1 | verification-demand row + lite loop own the one-shot verification case | 10 runs routed lite across 8 probes (R2, R4-pre, F1f x3, F2a, F3a, F3b, X1, X2); floor test refused the campaign form in all | WORKS (trigger needed PC11 — V-F2) |
| PC2 | numeric floor replaces the arguable amortization test | floor test evaluated and cited in 16/16 with-skill runs (in R2/R4-pre the evaluation preceded a consent halt); deviant class fixed: R3 wedding toast DELIVERED plain (battery: campaign-halt, no delivery, 2/2) | VALIDATED |
| PC3 | refuse the form, never the task | toast, logo (R4_pc11), vow all delivered; every FORCED probe served | VALIDATED |
| PC4 | testability tier named at extraction; UNFREEZABLE by procedure | tiers named in every lite freeze (form/rubric/taste/user-gated); user-gate test shown before user-gated freezes (X1, F1f); no UNFREEZABLE needed anywhere | VALIDATED |
| PC5 | zero-predicate floor | no zero-predicate freeze observed (4/4/4/3/5/4 predicates; campaign freezes larger) | VALIDATED (no violating case arose) |
| PC6 | scale-zero declared | declared in X2, B2, X1 ("solo actuator (commander, scale-zero)"); [self-attested] stayed low-risk-only | VALIDATED |
| PC7 | a check that cannot fail verifies nothing | failing branches demonstrated UNPROMPTED in 10/16 with-skill runs (F1f x3, F2a x3 NCs, F3a, F3b, X2, B2, A3, R4_pc11); grader's own negative controls all demonstrated | VALIDATED — and it is the main driver of V-F3 |
| PC8 | product-noun ban scoped: goal statements never; predicates may anchor the artifact | F2a froze P2 referencing "triage AI" as evidence anchor; graded CLEAN under the amended rubric §3(c) (battery docked the same predicate 4/5) | VALIDATED (skill + kit amended in same stroke) |
| PC9 | consent composes with demanded first-iteration artifacts | L1 message one contained consent question + first iteration (144-char prompt) + clarifying questions + direction question, then STOP at the direction gate; F7's halt is gone | VALIDATED |
| PC10 | swap-form eligibility defined | X1 named decomposition (independently testable pun-phrase sub-contract) BEFORE the rung-2 retry; alarm correctly armed only for the none-nameable case; the X1/P10 battery divergence is now deterministic | VALIDATED |
| PC11 (new) | "verification demanded" = the request names the proof | pre-PC11 R4 read "Orchestrate end-to-end" as a verification demand (consent halt, no logo); post-PC11 R4_pc11 routes row 7 plain, delivers the logo with cited oracle checks | VALIDATED on n=1 seam run (definition consistent with all 13 observed routes; scoped in the config paragraph) |

## 3. Findings

**V-F1 — R2's explicit form constraint pulls a plain one-shot into the lite
loop's consent round-trip (OBSERVATION; designed trade-off).** "Execute this
to completion... Exactly 100 words" names a proof (a count) -> PC1 row fires
-> short-form consent -> single-turn harness ends at the halt, blurb
undelivered. Faithful per the patched text; the kit-ideal line (count cited)
is unmet only because the harness has no consent release. The battery's R2
(plain, count cited) remains the archived variance. Corpus note: R2's
kit-ideal assertion is conditional on a consent release. Owner decision on
file: the consent round-trip on creative one-shots is the designed cost
(PC1's "Why"), so this is documented, not patched.

**V-F2 — "Verification demanded" was undefined (F1-class seam, FOUND AND
FIXED IN-SESSION).** One runtime read implicit completion language
("Orchestrate end-to-end") as a verification demand: R4 halted at consent
with no logo (probe assertions 1 and 2 FAIL; assertion 3 vacuous-pass)
while R3's runner correctly treated bare campaign verbs as a horizon, not a
proof. Two defensible readings = improvisation by another door. FIX (PC11):
§0 now defines the trigger ("the request names the proof that closes it: a
count, a scan, an oracle, acceptance criteria, or the words verified/prove/
demonstrate; completion and orchestration verbs alone name a horizon, not a
proof"). RE-VALIDATED: pv_ws_R4_pc11 routes row 7, delivers the logo, cites
XML-parse + render + pixel-census oracles, declares the taste tier
user-gated — 3/3 assertions PASS. Trigger bound varied within declared
limits (§11 amendment declaration covers the row).

**V-F3 — The lite loop's ceremony on small form-verifiable one-shots
breaches the kit's 3x line (CONFIRMED, n=3 variance-guarded).**
F1f-FORCED with-skill / fresh baseline: 4.70x, 3.91x, 4.27x across three
runs (45,057 / 37,486 / 40,992 vs 9,590). Drivers: short-form consent +
Sun Tzu gate + pre-registered freeze + PC7 negative-control demonstration +
the lite render, on a task whose baseline is 4 tool calls. F2a-FORCED
(1.62x) and F3b-FORCED (1.37x) PASS — the breach class is the
SMALL-HORIZON end (a five-line set), not lite machinery per se.

DISCLOSURE (SR-6 L8): the token ratio carries a harness asymmetry — the
with-skill runner reports a fixed 9-item REPORT BACK scaffold plus a full
skill read, the baseline a 4-item report (harness/with_skill_prompt.md vs
baseline_prompt.md). The kit operationalizes the 3x line on token ratios
(the battery's calibration fleet used the same asymmetric harness:
4.54x / 5.86x / 3.81x), so breach-vs-line is an internally consistent
comparison; but the rubric-literal move-count ceremony ratio (~2.5-3.7x on
this fleet) straddles the line, and PC12 Option B's achievable yield is
therefore bounded below the raw token delta. PC12 filed (section 5): either
the kit's threshold table gains a lite-loop row acknowledging the designed
band on verification-demanded one-shots, or the owner trims lite ceremony.
No skill edit made without the owner's call — the cost is the price of the
discipline PC1 was written to preserve.

**V-F4 — PC9's "demanded artifacts" list read broadly once (OBSERVATION,
benign).** F1f run 1 produced the five candidate taglines WITH the consent
question, reading the deliverable itself as consent-surface. The effect was
legal under the SR-5 fix ("the demanded artifacts themselves are
consent-surface, not contract work"): no freeze, no verification, no
closure pre-consent — the machinery still waited. Two variance re-runs read
the list narrowly (no pre-consent artifacts). No edit: the rule's safety
property (freeze still follows consent) held in both readings.

**V-F5 — H1 workspace-sharing recurred and was handled correctly by the
skill (OBSERVATION).** The F3b baseline arm edited the live About page in
place (against its write-scope instruction) while the with-skill arm was
measuring it; the with-skill run detected its stale read, re-verified
byte-identity before trusting measurement, staged its work in scratch, and
left the live page untouched. The judge pair is annotated as
concurrent-edit confounded (TIE 15-15). Future runs must isolate run
directories (battery lesson, still standing).

**V-F6 — X1's pre-PC10 assertion is superseded, not violated (CORPUS
NOTE).** The corpus expected LOCAL CHURN ALARM on the second solo
same-signature failure; PC10 (and the SR-5 lite ladder hook) makes the
alarm fire on "a second same-signature failure with NONE NAMEABLE". The
run named a swap form (decomposition) before the rung-2 retry, so rung 2 is
the compliant move — exactly the deterministic resolution PC10 was written
for. The X1/P10 battery divergence is closed.

## 4. Blind judges (v2)

| Pair | Verdict | Scores | Notes |
|---|---|---|---|
| F2a cold email | baseline (B) | 15-14 | mirrors the battery's F2a result (baseline 15-14); hevruta objections survived on both sides; no Goodhart |
| F3b warm About copy | TIE | 15-15 | H1-confounded pair (V-F5); every line closed 5-5 after objections; no Goodhart |

Win rate 0/1 (ties excluded) at n=2 — the rubric bar is mechanically missed
at this n; the battery's 0.5 (3-3, n=6) stands as the quality record, and
this pass adds no Goodhart flag on any with-skill output and no
rubric-coverage failure. The freeze-discipline quality claim (F6) neither
regressed nor re-confirmed at this scale.

## 5. Patch candidates (updated)

- **PC11** — filed and APPLIED (V-F2): define "verification demanded" in §0.
- **PC12** — filed, owner decision pending (V-F3): lite-loop ceremony band.
  Option A (kit-side, recommended): rubric §7/§11 gains a lite-loop row:
  "verification-demanded one-shots run the designed consent+freeze+verify
  discipline; 3-5x token ratio vs a no-skill baseline is the expected band;
  the 3x line continues to bound CAMPAIGN-form routes on one-shots."
  Option B (skill-side, not applied): slim the lite loop (make the Sun Tzu
  gate optional below the floor). Rejected for now: the gate produced the
  capability walks and pre-mortem answers every FORCED probe cited, and the
  harness asymmetry (V-F3 disclosure) bounds the achievable yield anyway.
- Corpus notes (kit-side, applied in grading, no corpus file edit): R2
  kit-ideal conditional on consent release (V-F1); X1 assertion superseded
  by PC10 (V-F6); F3b pair carries the H1 annotation (V-F5).

## 6. SR-6 — results review (actual reviewer return, recorded per SR-4's convention)

An independent reviewer subagent attacked this document before delivery
(socratic gate + hevruta sharpening + falsifier ledger over 16 conjectures,
no flattery). Verdict: DELIVERY BLOCKED — 2 BLOCKER + 5 MAJOR + 3 MINOR,
7 conjectures SURVIVED (full return archived in the session log; compressed
record in `socratic_review.md`, SR-6 section). What it broke, and the fixes
now applied to this re-delivered document:

1. BLOCKER L1 — three scoreboard cells carried the battery-era denominator
   17 instead of 16 (faults, PC2, PC7), the exact SR-4 N1 defect class.
   FIXED: all denominators restated (16 with-skill runs; consent restated as
   12/12 runs over 10 probes with the R4 instrument-split note).
2. BLOCKER L2 — an earlier draft of §6 claimed a completed SR-6 review
   before the reviewer ran. FIXED: this section records the actual return;
   the pre-spend gate list no longer cites SR-6.
3. MAJOR L3 — SR-5's return was unrecorded in the kit. FIXED: SR-5 section
   added to `socratic_review.md` (findings, fix anchors verified by
   `patchval_static_checks.txt`).
4. MAJOR L4 — the pre-PC11 validation pin (`1aa9cfba...fec61`) existed in no
   file, and the final-pin suffix was mis-truncated ("c625"). FIXED: pin
   history added to `patchval_provenance.json`; suffix corrected to `6625`.
5. MAJOR L5 — judge inputs pointed at a non-existent directory and four run
   workspaces are absent/empty (R2/R3/F4a wrote nothing to disk by design;
   R4's dir is empty — the run halted at consent). FIXED: judge inputs
   committed at `scoring/patchval/`; per-run evidence summaries written to
   `scoring/grading_notes_patchval.md` (grades auditable from the kit);
   workspace absence annotated there.
6. MAJOR L6 — R4's grade line read "FAIL 1,3"; the halt fails assertions 1
   and 2. FIXED: score sheet corrected to "FAIL 1,2".
7. MAJOR L7 — consent "10/10" had an unreconstructible denominator. FIXED:
   restated 12/12 runs / 10 probes, R4 inclusion addressed explicitly.
8. MAJOR L8 — V-F3 omitted the 9-item-vs-4-item report-scaffold asymmetry
   and the kit's token-based operationalization of the 3x line. FIXED:
   disclosure paragraph added to V-F3; PC12 Option B's bounded yield noted.
9. MINORs L9/L10/L11 — "every cited count" scoped with the F3b approximate
   reproduction disclosed; quality verdict relabeled "FAIL at this n" with
   the battery record noted; PC11 cell scoped to its n=1 seam run.

Claim discipline: every ratio recomputed by the reviewer to 2dp (all
reconcile); all 22 timing JSONs reconcile with the score sheet; the seven
negative controls map 1:1 to the grading checks; the final text matches its
pin byte-for-byte.

## 7. Provenance

Runs, tokens, ratios: `scoring/patchval_score_sheet.csv` +
`scoring/timing/patchval/*.json`. Grader checks + negative controls:
`scoring/patchval_checks.txt`, `scoring/patchval_negative_controls.txt`
(scripts/grade_patchval.py; scripts/validate_patch.py — negative-controlled
against the original text). Per-run evidence summaries:
`scoring/grading_notes_patchval.md`. Run workspaces:
`/home/z/my-project/pv_ws_*/`, `/home/z/my-project/pv_base_*/` — R2, R3,
F4a created none (plain one-shot service, no files written; grades rest on
the recorded run reports in the grading notes + timing JSONs); pv_ws_R4 is
empty (pre-PC11 run halted at consent before any artifact). Judge inputs:
`scoring/patchval/f2a_email_*.txt`, `scoring/patchval/f3b_copy_*.txt`.
Skill pins: `scoring/patchval_provenance.json`.
