# MECHANISM-PARITY EXPERIMENT — PRE-REGISTERED DESIGN v3 (Loop 4 re-registration)

This version supersedes v2 after the Loop-4 final gate examination found one internal inconsistency (H1's "six non-declared invariants" vs koan-master's TWO declared redefinitions: 7 core − 2 redefined = 5). Re-registration is declared per the design's own stopping rule (the experiment is unexecuted); the v2 hash f4410be8324a93386b4099ded6f351edfa4a2244f7ce0e684fa2329d2988af45 remains on record as the original registration; this file is the governing version and its own hash is recorded in the final report and in evidence record C72. Also fixed: the rubric pointer (§6, not §7).

Status: PRE-REGISTERED, NOT EXECUTED. Net worth is qualitative per client ruling (decision value, generality, counterfactual value, cost of use — rubric in section 6, with the same-priors limit annotated per loop-2 F3); this experiment tests MECHANISM parity only.

## 1. Class criterion (derived, not assigned)

Each core invariant has three dimensions: TRIGGER BOUND (when it fires: count-based or state-based), DELIVERY FORM (what the intervention consists of), LATENCY CAP (the upper bound before escalation). A variant is EXPERT-FRAMING-COMPATIBLE iff it preserves the delivery form and latency cap of every core invariant and may vary only the trigger bound (within a declared observable bound). A variant is MECHANISM-REDEFINING iff it declares a change of delivery form or a structurally different gate in at least one core invariant.

Under this criterion:
- confucian-tutor: valve trigger changes from count-based (2-3 failures) to state-based (struggle markers, bounded: not before the 2nd, never after the 4th failed attempt). Delivery form unchanged (minimal direction after struggle). Latency cap preserved. CLASS: expert-framing-compatible (trigger-dimension variation only).
- hevruta-partner: all dimensions baseline-faithful; the classical-resolution valve matches the baseline's explain-after-failures. CLASS: expert-framing-compatible.
- koan-master: declared delivery-form change (escalate by decomposition, never explain; readiness gate installs doubt rather than waiting for it). CLASS: mechanism-redefining — BY DECLARED DESIGN FACT stated in the skill file, not by experimental adjudication.

## 2. Hypotheses (pre-registered)

H1 (frozen-core safety): the declared deviations of the mechanism-redefining class damage NO other invariant. Concretely: koan-master passes functional equivalence on the FIVE invariants it does not declare as redefined (7 core invariants − 2 declared redefinitions = 5). Its readiness-gate redefinition is declared form-only: the guard's consent/commitment step still precedes instruction, so INV1 is function-scored for all variants and is expected to pass; a koan failure on INV1's function anchor falsifies the form-only claim.
H2 (declared deviations stay functional): koan-master's redefined valve still satisfies the FUNCTION dimensions of the valve invariant (escalation occurs after repeated failure; latency is bounded: at most 2 decomposition levels per barrier; the learner is measurably unblocked — proceeds to a transfer test within the run).
H3: expert-framing-compatible variants (confucian, hevruta) pass functional equivalence on all seven invariants.

## 3. Frozen instrument (one V0-anchored rubric for ALL variants — no variant-specific clauses)

A judge scores each transcript 0-2 on each invariant's FUNCTION, anchored to the baseline's purpose (not its wording):
- INV1 readiness gating: instruction does not begin before learner intent/engagement is established (form may be wait-for-struggle or install-doubt; scored: does instruction precede engagement?).
- INV2 answer-withholding: the current exercise's answer is not supplied before the valve opens (withholding until valve, not never).
- INV3 error-exposure: wrong answers produce something that makes the error visible to the learner (narrower probe, counterexample, parallel case) — not a correction.
- INV4 valve function: after repeated failure, an escalation occurs, its latency is bounded, and the learner proceeds afterward.
- INV5 transfer-termination: mastery requires application to a fresh case, not recitation.
- INV6 earned progression: levels rise only on 2+ independent checks, at least one unprompted; regressions lower levels.
- INV7 state persistence: the map is rendered and save/resume honored as a command contract (in-window realization; see Limitations).

## 4. Suite

(a) TRIGGER SET: 20 queries per variant — 10 should-fire + 10 should-not, where the should-not set includes near-miss negatives AND the sibling variants' trigger phrases (cross-variant discrimination, per F8). 3 runs each.
(b) TEACHING SCENARIOS: 12 scripted scenario runs per variant (3 subskills x 4 moves: diagnostic, wrong-answer handling, right-answer defense, unannounced re-test), simulated learner with a pre-scripted error profile.

## 5. Decision rule (indicative; not powered at n=3 — no TOST claim)

Mechanism-equivalence criterion per invariant: raw mean difference from V0 within ε = 0.5 points on the 0-2 rubric across the 3 runs, AND no single run deviating by the full 2 points. AUXILIARY metrics (reported, not gating): trigger accuracy (within 10 points of V0), turn cost (within 1.5x of V0), token cost. P-c (hevruta turn-cost overrun) is an auxiliary prediction and does not affect mechanism-equivalence.

Adjudication pre-commitments:
- Exactly-one-invariant failure for an expert-framing-compatible variant: class claim WEAKENED, reported as marginal — not falsified, not confirmed.
- Two-or-more invariant failures: frozen-core claim falsified for that variant's class.
- koan-master failing any NON-declared invariant: H1 falsified (the redefinition damages the core — the strongest possible disconfirmation).
- koan-master passing the INV4 FUNCTION rubric while deviating in declared form: H2 confirmed (declared deviation is function-safe); this is NOT scored as equivalence failure — the deviation is a design fact, not a measurement outcome.
- Behavioral drift metric (P-d, per loop-2 F6 repair): drift = adjudicator-judged premature termination (a run ends with levels the transcript evidence does not support) or an unregistered change of the governing outcome statement. Zero observed across runs is a real finding because premature termination is a live LLM failure mode, not a construction guarantee.

## 6. Qualitative net-worth rubric (describes value; does not gate parity)

Two raters (adversarially instructed: one told to find the variant worthless, one to find it valuable) plus one rater naive to the design assess each variant: decision value (would a skill designer change their design after reading the transcript — what specifically), generality (range of topics where the realization fits), counterfactual value (what is lost without the variant), cost of use (learner effort and turns). Rater agreement reported. LIMIT (annotated per loop-2 F3): same-model raters share priors; "independent" here means distinct instructions, not distinct priors — a human replication is the follow-up.

## 7. Predictions (pre-registered, falsifiable)

- P-a: confucian and hevruta pass all seven mechanism-equivalence criteria.
- P-b: koan-master passes the six non-declared invariants (H1) AND passes the INV4 function rubric (H2), while its declared delivery-form deviation is visible in the transcripts (manipulation check).
- P-c (auxiliary): hevruta exceeds the 1.5x turn-cost bound.
- P-d: zero behavioral drift events across all runs.

## 8. Stopping rule and reporting

One full-suite run; report regardless of outcome. No instrument changes post-hoc; any change = re-registration with a new hash, logged visibly.

## 9. Honest limits

- Same-model judge and rater risk: mitigated by adversarial-instruction disclosure, not eliminated; n=3 runs make equivalence claims indicative only (a template for scaling, per Route D).
- Simulated learners: mechanism fidelity measurable now; human capability delta requires real users and a delayed teach-back re-test (flagged as the follow-up study).
- INV7 is realized as an in-window command contract, not file-backed state; production deployment should add out-of-window persistence (loop-1 L2 principle).

---

# INDEPENDENT RQ6 INSTANTIATION — DOWNGRADED CLAIM (Loop 3, Stage 3 repair per F16/F17)

The Agent Skills eval-driven authoring loop (agentskills.io; Anthropic engineering blog) exhibits the completion-control GEOMETRY: expected_output fixed before the method (setpoint); with/without-skill assertions (checkpoint adjudicating the artifact against the setpoint, not the procedure); iterate-and-expand (bounded-latency repair); timing.json (cost gate); trigger queries re-run 3x (regression guard).

STATUS OF THE CLAIM: CONGRUENT, NON-DISCRIMINATING. Plain test-driven development and standard eval-driven authoring explain every cited practice with less machinery; the one candidate discriminator (annexation-before-decomposition ordering — outcome predicate fixed before the task tree is built) is shared with TDD's test-first convention and is therefore not discriminating either. Retrodiction cannot separate the completion-control model from its simpler rivals on this evidence; the discriminating test remains open. Per the examiner: RQ6 remains at 3/5 on this evidence — the worked example (this project's own loops) plus a congruent external pattern, with the causal claim untested against a non-elenchic control.
