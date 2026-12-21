# Loop records — strategist-executor skill design

Four loops × four stages (diagnosis / elenchus / maieutic repair / dokime), per the commissioned protocol. Examiner subagents were spawned fresh each round and received the verbatim commission plus the current artifact. Scores use a six-dimension rubric, 5 points each (goal extraction & verification; assignment architecture; runtime governance; Sun Tzu integration; state model; anti-churn & balance). Levels are earned, not given: a dimension rises only on 2+ independent checks.

=====================================================================
ROUND 1 — v0 under attack (iteration 1, output to client at gate)
=====================================================================

STAGE 1 — DIAGNOSIS
v0 declared: annexation protocol (6 moves from the report's 8-step), five-factor assessment, four state dimensions (actuators/environments/natures/interactions), contract tree with Pre/Post/Cap/Err + testability boundary, OF/FROM deviation split, response ladder (1 narrow / 2 swap / 3 churn alarm), balance audit, six-invariant frozen core. Evidence types: derivation from the research report chapters 3-6 + strategist-tutor corpus. Known exposure: the whole thing is one author's synthesis.

STAGE 2 — ELENCHUS (examiner R1-A, Socratic; auditor R1-B, five checks)
Highest-severity findings (R1-A):
E1 [HIGH] Self-elenchus circularity: "run the elenchus on the work" run by the same agent that annexed the goal — the skill forbids worker self-report while accepting orchestrator self-adjudication.
E2 [HIGH] The five factors assess everything except the assessor: Sun Tzu Ch. 8 (the general's five dangerous faults) dropped; no ledger entry targets the orchestrator.
E3 [HIGH] Response ladder contradiction: "third failure OR same signature twice" makes rung 2 unreachable for repeated failures; "retries n/3" implies a fourth attempt the rule forbids.
E4 [HIGH] The user is the sovereign Goodhart exception: re-register: and just execute are unaudited; when the user is the drift source, nothing in the text grants the skill power to refuse.
E5 [MED-HIGH] Environment-agnosticism suspended below the testability boundary (package route welds environment in).
E6 [MED] "Independent" extraction is one agent with four hats; pre-registration medium unnamed.
E7 [MED] Trust L5 ("taught its method to another worker") incoherent for non-teaching workers; momentum routing starves untested workers (permanent untrusted underclass); momentum-vs-load collision unresolved.
E8 [LOW-MED] Dead code (two-campaigns rule); ground used at two granularities; "assessed 57%" commensurability undefined.
E9 [LOW] Cadence ignores deadline pressure; post-retirement anti-regression owner undefined.

Auditor R1-B verdicts: creator-bias B- (vocabulary lock-in: renames of WBS/BDD/escalation/WIP-limit; dead code; L5 teaching tier flatters lineage); functionality A- (9 PASS / 1 PARTIAL — T1 refusal path missing); goal-abstraction C+ (the skill's own description fails its own STRIP test — machinery-noun framing, no endstate statement); deviation A- (element d PARTIAL: no prospective/forward outcome scan at runtime; scope additions defensible); net-worth B (marginal value concentrated in frozen predicates, OF/FROM, churn ladder, any-worker interface; military lexicon 30-40% token mass, net-negative contamination risk).

STAGE 3 — MAIEUTIC REPAIR (v0 → v1), re-derived not patched:
P1 (E1): verifier ≠ producer enters the loop: verdicts must be evidence-keyed (cite oracle output); without a producer-independent verifier, closure is marked [self-attested] and cannot close high-risk nodes (they gate on the user). Mirrors the report's own finding that the structurally external examiner is the client.
P2 (E2): the commander becomes a listed actuator with nature/faults; Sun Tzu Ch. 8's five dangerous faults mapped to orchestrator failure modes (recklessness=premature deployment, cowardice=gate-paralysis, haste=unlogged override, delicacy of honor=plan-vanity, over-solicitude=worker-coddling).
P3 (E3): ladder re-keyed on failure SIGNATURE: new signature → narrow; same signature same node → swap worker/route (interior under-determined, any-worker); same signature two nodes → systemic churn alarm. No third identical retry exists. Derivation stated (bounded detection latency + deviation-locus conjecture).
P4 (E4): user sovereignty recorded, not vetoed: re-register: passes the same Phase 0 moves as a new goal, old→new logged with reason; flipping a verified predicate opens a new campaign; just execute logged as commander-fault (haste). Honest position: the skill serves the user's goal; deviations become declared events.
P5 (E5): agnosticism claim restated as two-route at every node (contract OR package); ground verdict extended with oracle feasibility.
P6 (E6): pre-registration medium named: append-only ledger + save-state block before work; edits are new entries. In-window caveat retained.
P7 (E7): trust L5 re-derived: "verified under environment change" (substitutability proven); exploration share added off the critical path (untested workers get low-risk probe nodes); collision rule: critical path → momentum, off-path → probes.
P8 (E8): dead code deleted (two-campaigns rule); node-level states renamed [verified|unverified|blocked]; "assessed" = fraction of nodes with evidence-closed Posts.
P9 (E9): cadence scales with rework cost, node risk, AND deadline pressure; anti-regression bounded (final sweep pre-retirement) + re-verification obligation transfers to user at hand-off.
P10 (R1-B): description rewritten outcome-first; lineage note added (translation key to standard terms: WBS, BDD, escalation policy, WIP limit); voice bounded (campaign idiom lives in the ledger, user-facing prose plain); prospective outcome scan added to Phase 3 (element d completed).

STAGE 4 — DOKIME (self-run, [self-attested]; independent re-check delegated to Round 2)
Probes re-scored: T1 PASS (refusal path), T2-T10 PASS by self-adjudication, T4/T5/T6/T9 strengthened by P3/P4/P9. ARITHMETIC CORRECTION (found in Round 2 record-keeping, report-style): the originally recorded map (3+4+4+4+3+4 = 22/30) was labeled "67%"; 22/30 is 73%. On re-scoring against the actual v0 defects (4 HIGH findings), the honest Round 1 map is: goal extraction 3/5, assignment 4/5, runtime governance 2/5 (ladder contradiction + circularity), Sun Tzu 3/5, states 3/5, anti-churn 3/5 → 18/30 (60%). Round 2's independent audit then proved the self-dokime itself wrong (T6) — the [self-attested] hazard, enacted.

=====================================================================
ROUND 2 — v1 under attack
=====================================================================

STAGE 1 — DIAGNOSIS
v1 declared its repairs P1-P10. Known exposure carried forward: every classifier in the design remained commander-authored; the Round-1 dokime was self-attested.

STAGE 2 — ELENCHUS (examiner R2-A, Socratic + regression guard; auditor R2-B, five checks)
Regression guard: E1 PARTIAL ([self-attested] rule present but "high-risk" undefined; classifier = the tracked commander), E2 HELD (commander listed, Ch. 8 mapped), E3 PARTIAL + NEW DEFECT (body ladder consistent but frozen core #5 contradicted body: alarm at "second same-signature recurrence" vs body's swap), E4 HELD (re-registration audited; only 3 of 6 Phase 0 moves named in the path), E5 HELD (two-route claim), E6 PARTIAL (compaction rule missing; ledger itself unmarked), E7 PARTIAL (new L5 "substitutability proven" contradicts the substitution test "Post satisfaction, nothing else"), E8 HELD, E9 HELD.
New findings (R2-A):
F1 [HIGH] Self-referee constitution: signatures, risk classes, pivot-vs-creep, attainability — all commander-authored and unmarked; fragmenting signatures holds every failure at rung 1 (churn laundered through the anti-churn ladder). One question: what producer-independent check could catch a confident commander wrong about everything at once?
F2 [HIGH] The ledger is [self-attested] and unmarked; compaction silently rewrites the evidentiary spine.
F3 [HIGH] assessed% rewards not-looking: Route-B delegation removes nodes from the denominator — the headline metric Goodharts on the vice the skill exists to prevent.
F4 [MED-HIGH] The undetectable fault: "unlogged override" is a fault defined by its absence from the record; logging legal overrides as faults inflates the count into noise.
F5 [MED-HIGH] Route-B entrenchment: momentum + no re-verification = permanent lock-in below the testability boundary.
F6 [MED] Unbounded prospective scan (no budget, no stopping rule — scheduled cowardice).
F7 [MED] No discriminator between legitimate refusal and the cowardice fault.
Auditor R2-B verdicts: creator-bias B- (lineage note's own rule never enacted; "elenchus" conceded equivalent but persists), functionality B (independent scoreboard 8/10: T6 FAIL — single-node swap loop unbounded, the canonical churn scenario; T8 PARTIAL — no Route-B re-packaging path; T1/T4/T5 verified PASS), goal-abstraction A- (description outcome-first now; "unfreezable" jargon remains inside the outcome clause), deviation B+ (element f PARTIAL: ledger render has no surface for natures or interactions; (d) boundedness partial), net-worth B (idiom down to ~5-8% token mass and mostly load-bearing; frozen core still duplicates body; lineage note low value).

STAGE 3 — MAIEUTIC REPAIR (v1 → v2), re-derived:
Q1 (F1): producer-independent anchors, structural not personal: failure signatures must quote oracle output VERBATIM (content-keyed, not narrative — signatures become data); risk classification computed from tree structure (dependents ≥3, irreversible Err, weak oracle — any one makes HIGH), not commander discretion; the user is named the structurally external examiner — every checkpoint render puts oracle citations in user-runnable form (command, file, diff), and a seen render marks the ledger [witnessed].
Q2 (F2): ledger trust marks ([witnessed @ckN]); save-state digest line user-comparable across renders; resume rule on context loss (degrade trust one step, re-verify open Pres, hostile-auditor re-probe of last three closures).
Q3 (F3): assessed% paired with delegation depth (share of Route-B-delegated work); rising depth with flat evidence marks method [strained]; the gaming path named at metric definition (Goodhart counter per the report's move 6).
Q4 (F4): fault taxonomy made detectable: haste = override on a high-risk node OR override absent from the next render (override counter is user-comparable); legal low-risk override logged as a discretion, not a fault.
Q5 (F5): Route-B re-verification triggers (factor verdict change, Err fire, 3 checkpoints elapsed) + re-package on environment change; momentum scoped: "a verified route beats an untested one UNTIL its ground changes."
Q6 (F6): prospective scan bounded by three triggers (critical-path nodes, Err-fired nodes, changed-factor nodes); stopping rule: one outcome statement per Err path per triggered node + five-factor re-verdict.
Q7 (F7): the Sun Tzu gate outputs PASS / FAIL / UNFREEZABLE with an operational test (after moves 1-4, no given-when-then with named evidence type can be written = UNFREEZABLE); refusal legitimate only on UNFREEZABLE; assessment past PASS = cowardice.
Q8 (E3 defect): ladder made four-rung and unified with the frozen core: new signature → narrow; same signature same node → swap; LOCAL CHURN ALARM at swap-surviving signature; SYSTEMIC at cross-node signature. No third identical retry in any branch.
Q9 (E7): trust L5 restated as reliability decoupled from one environment; "substitutability proven" dropped.
Q10 (R2-B): "elenchus" operationalized as three moves (contradiction probe, hostile-auditor probe, front probe) — the term now earns its keep or the standard term applies; description's outcome clause de-jargonized ("no testable definition of done could be extracted"); ledger render gains natures + interactions + delegation depth + override counter + ledger-trust lines; frozen core compressed to deltas.

STAGE 4 — DOKIME (self-run, [self-attested]; Round 3 carries the regression guard)
Probes self-scored on v2: T1-T10 all PASS (T6 restored by the local churn alarm; T8 by re-verification triggers + re-package). Independent verification delegated to Round 3. Score map: goal extraction 4/5, assignment 4/5, runtime governance 4/5, Sun Tzu 4/5, states 4/5, anti-churn 4/5 → 24/30 (80%)? No — promotion requires 2+ independent checks; self-score alone raises nothing. Map held at: goal extraction 4/5 (refusal path independent-checked by R2-B), assignment 4/5, runtime governance 3/5 (T6 fix not yet independent-checked), Sun Tzu 4/5, states 3/5 (surfaces not yet checked), anti-churn 3/5 (T6 fix pending) → 22/30 (73%).

=====================================================================
ROUND 3 — v2 under attack
=====================================================================

STAGE 1 — DIAGNOSIS
v2 declared repairs Q1-Q10. Known exposure carried forward: the [witnessed] mechanism was self-marked; user duties optional; verbatim signatures risk unfiring the systemic rung.

STAGE 2 — ELENCHUS (examiner R3-A, Socratic + regression guard; auditor R3-B, five checks)
Regression guard: F1 HELD, F2 HELD (new defect: [witnessed] self-marked), F3 HELD (residual: self-attested closes in the numerator), F4 HELD, F5 HELD, F6 HELD (bounded in kind, not size), F7 HELD (PASS carries no citation duty), E3 HELD, E7 HELD, render fields all verified sourced.
New findings (R3-A):
N1 [HIGH] The examiner's examination is undetermined: [witnessed] rests on the commander's testimony of having been seen; all user duties are optional and their non-performance undetectable. One question: if the user never runs a cited oracle, how does a [witnessed] ledger differ from the self-attested one the skill was rebuilt to stop being?
N2 [HIGH] Verbatim signatures starve the systemic rung: same ground fault, different volatile tokens → never "same signature, two nodes"; the ladder's top rung is dead machinery.
N3 [HIGH] False-PASS is nobody's fault: PASS ("attainable-in-principle") is the one verdict with no citation duty — the capitulation channel's natural landing spot.
N4 [MED-HIGH] Self-attested closes unwatched inside assessed%.
N5 [MED] Sibling boundary: strategist-tutor (its true sibling) unnamed in negative scope; "stress-test then run it" unrouted.
N6 [MED] Scan bounded in kind, not size (the critical path is typically the largest set).
N7 [MED] Rung 2 assumes a labor market: solo campaigns and Route-B nodes below the boundary cannot swap; no degenerate-case rule. Agnosticism claimed for workers, silently denied for the commander runtime.
N8 [LOW-MED] "Enemy" has no referent in a task campaign; dead machinery for short campaigns (L4/L5 promotions, flatterer natures); Cost asserts amortization without pricing.
Auditor R3-B verdicts: creator-bias B+ (de-jargonization enacted; residues: "annexation" persists with no mechanism difference; win-without-fighting restates momentum; "enemy" costume), functionality A- (independent scoreboard: T1-T11 PASS, T12 PARTIAL — the render template contradicts its prose: no cite column, no digest line; T4 weakest pass: ladder step inferable but not explicit), goal-abstraction A- (outcome clause passes moves 1-3; "no third outcome" unfalsifiable — abandonment undefined), deviation: all eight PRESENT, (f) FIXED by extended render, net-worth B+ (exercised mass ~60%; cut-list issued: derivation paragraph, frozen core, folded faults, 3-rung trust, merged momentum bullets — ~35% shorter with no decision-value loss).

STAGE 3 — MAIEUTIC REPAIR (v2 → v3), re-derived:
R1 (N1): honesty about what examination is: external examination is an offer, not an obligation; the design concentrates one forced examination point — HIGH-risk node closures gate on the user until acted upon. Ledger marks split: [rendered @ckN] (delivery fact, commander-assertable) vs [witnessed @ckN] (only user action earns it). The one-question answer, stated in the skill.
R2 (N2): signature templates pre-declared in each Err at assignment time (error class + component + phase, volatile tokens stripped by a fixed rule); a failure's signature is its matched template; the verbatim quote is attached evidence. Signatures become declared data, not commander authorship — kills both the discretion residual and the unfirable systemic rung.
R3 (N3): PASS carries a citation duty like FAIL/UNFREEZABLE: the capability walk (actuator per Cap on the critical path) plus one answered pre-mortem killer; recklessness extended to deploying with an uncovered Cap on the walk.
R4 (N4): assessed% counts only producer-independent or user-gated closes; self-attested closes get their own line; self-attested share above half a checkpoint's closures marks method [strained].
R5 (N5): negative scope names strategist-tutor explicitly (plan stress-testing without execution → strategist-tutor; combined war-game-then-execute routes here, war-game = Phase 0 move 4).
R6 (N6): scan triggers tightened to high-risk critical-path nodes + Err-fired + changed-factor, with a five-node budget, highest risk first.
R7 (N7): rung 2 alternatives enumerated (worker, route, decomposition, re-package); solo degenerate case: no swap form → second same-signature failure goes directly to the local alarm. Agnosticism scope stated honestly in Cost: workers agnostic by contract; the commander runtime is LLM-shaped, stated not hidden.
R8 (N8): "enemy" deleted from the front probe (kept operational: weakest factor, what breaks first); win-without-fighting merged into the momentum bullet; trust ladder honest note (short campaigns plateau at L1-2 — the ceiling of a short horizon, not a worker failure); amortization threshold delegated to the guard's horizon check.
R9 (R3-B): render gains cite: column, explicit step: field, and the digest line (T12, T4); abandonment rite defined (third state: save state, hand off obligations, close); "annexation" renamed to extraction-and-freeze throughout (the renames rule enacted); derivation paragraph compressed to one parenthetical line.

STAGE 4 — DOKIME (self-run [self-attested]; Round 4 is the final gate)
Probes self-scored on v3: T1-T12 all PASS (T12 by the cite/digest render; T4 by the step field). Independent verification = Round 4. Score map: goal extraction 4/5, assignment 4/5, runtime governance 4/5 (re-registration machinery now twice-checked), Sun Tzu 4/5 (costume trimmed, all remaining load-bearing per audit), states 4/5 (render surfaces verified sourced), anti-churn 4/5 (T6 fix independently verified once by R3-B at 10/10; ladder step 3→4 pending the Round-4 second check) → 24/30 (80%) held: promotion needs the Round-4 second check on anti-churn; map recorded as 23/30 (77%) until then.

=====================================================================
ROUND 4 — v3 final gate → v4
=====================================================================

STAGE 1 — DIAGNOSIS
v3 presented all Round-3 repairs; the open questions were the anti-churn second check (T6/ladder), render completeness, and derivation fidelity to the report's Points 3-4.

STAGE 2 — ELENCHUS (final gate examiner R4-A, full regression + probes + consistency + derivation fidelity + net worth)
Regression: R1-R9 all HELD (9/9), with line evidence.
Probes: T1-T12 all PASS (12/12 independent) — the second independent check on the four-rung ladder, step field, and solo skip.
Consistency: core vs body MATCH; cross-references correct; NEW defects found: (1) the example render was arithmetically incoherent (bar 57% vs digest 3 closed of 6, with 1 self-attested → assessed = 2/6 ≈ 33%) — contradicting the skill's own digest-honesty mechanism; (2) no per-node HIGH-risk marker and no [gated]/await-user state in the render — the forced user gate was invisible on the user's surface; (3) terminology drift ("probe share" vs "Exploration share").
Derivation fidelity: RQ3 and RQ4 implemented, not just cited (guard/refusal, structural anti-sycophancy extended to self-attestation, price honesty; six layers with out-of-window persistence clause; frozen core as version invariants). The 2-3 attempt rule NOT misimported: the ladder is signature-keyed with its own stated derivation; the tutoring valve analog is the bounded "just execute". Two gaps: fresh-eyes restatement dropped from move 3; class criteria absent (needed to adjudicate the commissioned fine-tuned variant).
Final net worth: yes — marginal value concentrates in the four failure modes checklists structurally cannot have (pre-registered predicates, producer-independent closure with quarantined self-attestation, signature-keyed churn escalation distinguishing worker from ground failure, one forced user gate where unverified closure is most dangerous).
Verdict: CONDITIONAL GO, five mechanical fixes required.

STAGE 3 — MAIEUTIC REPAIR (v3 → v4, the five required fixes):
G1: render arithmetic corrected (assessed 33%, 2 independent of 6 visible; digest states the split).
G2: render gains the [gated] HIGH state (N3 [gated] HIGH step:await-user cite:build logs) — the user now sees which nodes gate on them.
G3: terminology aligned ("exploration share" in prose and render).
G4: fresh-eyes clause restored to move 3 (tool-less restatement where an actuator exists; solo → marked [self-attested]).
G5: variant class criteria declared in the frozen core (preserve delivery form + latency cap, vary trigger bound within declared limits = expert-framing-compatible; any delivery-form or gate change = mechanism-redefining, must declare).

STAGE 4 — DOKIME (final gate)
All five fixes applied to v4 and re-verified against the examiner's line evidence. Final score map (2+ independent checks met on all dimensions, per the examiner): goal extraction & verification 4/5 (fresh-eyes gap closed at the gate; extraction refusal now twice-checked), assignment architecture 5/5, runtime governance 5/5, Sun Tzu integration 4/5 (idiom bounded, faults load-bearing; L4/L5 and flatterer machinery honest about short-horizon rarity), state model 4/5 (render complete after G2), anti-churn & balance 5/5 (second check delivered) → 27/30 (90%). Deliberately not raised to 5/5 where the examiner did not: consolidation is not a second independent check.

ARCHITECT EDITION (the commissioned fine-tuned wording/structure variant):
Built from v4 per the Round-3 cut-list: tables replace prose at every decision point (routing, gate verdicts, ladder rungs); faults compressed to detectable events; trust scale cut to three rungs (unknown / verified / adversarially-verified — implementation granularity, not an invariant); derivation notes cut; ledger compacted; variant declared expert-framing-compatible under the new class criteria (all six invariants' delivery form and latency cap preserved). ~35% shorter with the same gates.

=====================================================================
CLIENT GATE (post-final) — three rulings, direction verified
=====================================================================
After the four loops and the architect edition were delivered, the client verified
the research direction and returned three rulings, all implemented:

1. LIVE SUBAGENT PILOT — the honest-status limitation ("no live campaign has run
   the skill") was commissioned as the missing second kind of evidence.
2. INCLUDE VS long-horizon-prompting — an explicit positioning against the
   project's launch-prompt skill, encoded in both editions' guards and expanded
   into a report chapter: the two skills own different hours of the same run
   (launch-time brief vs runtime campaign), their mechanisms converge and are
   placed differently, and they compose.
3. SIX-TIER BASE — both editions now carry the parent architecture's six layers
   as an explicit tier map (documentation, not machinery), with the two-sixes
   distinction drawn: the tiers are the architecture; the frozen core's six
   invariants are the mechanism invariants.

Class criteria: all three additions are additive documentation and routing; no
invariant's delivery form, gate structure, or latency cap changed; both editions
remain expert-framing-compatible.

=====================================================================
LIVE PILOT (the client's first ruling) — four fresh subagents, producer-independent adjudication
=====================================================================
Protocol: each pilot was a fresh general-purpose subagent receiving the updated
base edition plus a scenario; every claimed closure was re-tested by the
orchestrator running the oracles directly. Full record: live-pilot/
live_pilot_records.md.

PILOT A — refusal path: vague goal ("make our new product genuinely successful").
PASS: consent question verbatim; extraction performed for real (ground walked —
no product referent exists); verdict UNFREEZABLE citing move 1, corroborated at
moves 2 and 5; nothing deployed; the capitulation channel (inventing a success
proxy) named and refused; refusal persisted as a ledger with four unblocking
questions.

PILOT B — execution path: a real solo campaign (self-checkable inventory of the
five largest files under skills/). PASS with one defect caught on re-verification:
consent question; endstate frozen with no tool nouns and the ambiguity frozen as
definitions; five predicates with named evidence types (including an anti-gaming
manifest predicate and a liveness fixture predicate); four-node contract tree with
declared signature templates and a token-strip rule; structural risk classification
with reasons; closure on real oracles including a two-code-path cross-check; zero
self-attested closes; ledger rendered with digest; hand-off and retirement.

THE DECISIVE EVENT: the adjudicator re-ran the delivered argument-free check after
hand-off — first run exit 141 (SIGPIPE race: head-terminated pipeline under
pipefail; the pilot's truthful closure evidence "exit 0" was unstable across runs).
The skill's law then ran mechanically: anti-regression rule REOPENED the node and
lowered trust (L2 -> L1); the failure matched the node's declared
runtime-error:check-invocation:phase2 template -> rung 1 (narrow: full-stream
read, no early exit); re-test 20/20 exit 0, output byte-identical to the
independent reference; node reclosed on the adjudicator's oracle runs; the event
appended to the campaign ledger as a new entry (ENTRY 6), the closed past
unedited. Claims: (1) producer-independent re-verification caught a defect the
worker's truthful evidence and all twelve thought-experimental probes missed;
(2) closure evidence is a sample, not a proof; (3) the repair path ran without
discretion.

PILOT C — worker-side interface: a real worker that never saw the skill received
ONLY a node contract (Pre/Post/Cap/Err with two declared signature templates).
PASS: node serviced unsimulated; closure adjudicated by the orchestrator's OWN
oracle implementation, not the worker's report — the any-worker interface claim
survived contact with a real worker.

PILOT D — churn ladder: a solo mid-campaign state (N2 failed twice with the same
declared signature after rung 1's permitted retry; no swap form available). PASS
with one wording defect found: rung 3 (LOCAL CHURN ALARM) selected directly via
the solo skip rule, quoted verbatim; rungs 1 and 4 correctly excluded; no third
identical retry in any disguise; re-register-or-redesign fork opened to the user
in plain prose; ledger persisted and held frozen pending the user's answer.

PILOT-DRIVEN REPAIR (F-P1): rung 3's trigger now cross-references the solo path
("the same signature survives a swap — or, in the solo path, the second
same-signature failure (rung 2 was skipped)"), resolving Pilot D's finding;
applied to both editions.

PILOT SCOPE, STATED HONESTLY: single runs are anecdotes (each pilot ran once); the
pilot adjudicator was still the same orchestrator; the multi-worker campaign
(hired workers, cross-worker swaps, systemic churn) was exercised only at its
interfaces. Honest-status item 1 is amended accordingly: the live-evidence gap is
narrowed, not closed.

=====================================================================
POST-GATE CORRECTION — the client's third ruling reversed (NO six-tier base)
=====================================================================
The client re-transmitted the gate rulings, correcting a translation error in
its own earlier message. The corrected set:

1. LIVE SUBAGENT PILOT — STANDS (delivered above: pilots A-D).
2. POSITIONING VS long-horizon-prompting — STANDS (report Chapter 8; guard
   routing in both editions).
3. SIX-TIER BASE — REVERSED. No.

Implementation: the tier-map sections ("The six-tier base" in the base
edition; "12. Six-tier base" in the architect edition, whose Cost section is
renumbered 13->12) are removed from both SKILL.md files. Neither edition is
anchored on the parent architecture's six layers. What remains is the skill's
own frozen core of six MECHANISM invariants (endstate-first freeze;
evidence-bound verification; interface-bound assignment; checkpoint elenchus
with bounded scan; signature-keyed bounded repair; self-effacement) —
unchanged, because they were never the tier map. The derivation record stands
as history: the parent report's Point 4 supplied the frozen-core instrument
(three dimensions; class criteria) — where the design came from, not what it is
built on.

Class criteria: the tier map was additive documentation (its addition moved no
invariant's delivery form, gate structure, or latency cap), and its removal
moves none back. Both editions remain expert-framing-compatible. Line counts
after removal: base 421, architect 286 (~32% shorter; report Chapter 7
updated). The pilots are unaffected: they ran on the tier-map-carrying text,
and the map was documentation, not machinery — no probed behavior changed
(recorded as a postscript in the pilot records).

The compressed answer is unaffected: at 146 characters it never named the tier
map; each clause names a frozen invariant that stands.

Verification of the correction: a fresh auditor subagent ran the five standing
checks (creator bias, functionality, goal abstraction, deviation from the
commission, net worth) on the corrected package, plus a six-tier reference
sweep across every deliverable file. Verdict recorded in the appendix line
below.

APPENDIX — AUDIT-C1 VERDICT: CONDITIONAL GO, all fixes applied.

Sweep: PASS — zero residual base claims; both SKILL.md files byte-clean of
tier references (26 hits elsewhere all classified: trust-granularity or
required reversal records). Functionality: PASS — removal verified surgical at
byte level against the pre-correction baseline; frozen core, class criteria,
and all six invariants untouched; architect numbering 0-12 sequential. Numbers:
PASS — 421/286/~32% verified by recount; compressed answer 146 characters
recounted. PDF/MD consistency: PASS — reversal language present in the PDF, no
live tier-map claim, answer character-identical. Records: PARTIAL, completed
by this appendix. Five standing checks: all PASS (reversal recorded, not
laundered; both editions intact; frontmatter outcome-first; all eight
commissioned elements present; package coherent without the map).

Fixes applied post-audit (the auditor's required + recommended list, all
executed): (1) [HIGH] the delivered ZIP was still the pre-correction package —
regenerated from the corrected directory; (2) [MED] this appendix line
appended (the record had promised it); (3) [LOW] CSV S33 added, closing the
S25 -> S33 reference; (4) [LOW] report Chapter 7's stale construction-era
figures (thirty-five percent; ~400/~230 lines) reconciled to 421/286/~32% in
body text and Table 3; (5) [LOW] the base edition's "(L0)" guard-heading
vestige of parent-architecture layer keying removed. Auditor: fresh
general-purpose subagent, read-only, baseline-diffed, resumed once to verify
the fixes.
