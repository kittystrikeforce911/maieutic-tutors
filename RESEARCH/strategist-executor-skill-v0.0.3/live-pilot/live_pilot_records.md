# Live subagent pilot — consolidated record

Commissioned by the client's post-gate ruling ("Live subagent pilot"), this record
documents the four live runs that tested the skill against real subagents. Protocol:
each pilot was a fresh general-purpose subagent (live process, own tools, unsimulated
work) receiving the updated base edition of the skill plus a scenario. Adjudication
was producer-independent throughout: every closure the pilots claimed was re-tested
by the orchestrator running the oracles directly, never by reading the pilots'
reports.

Pilots ran once each. Honest scope: single runs are anecdotes; the pilot adjudicator
was still the same orchestrator; the multi-worker campaign was exercised only at its
interfaces (a real worker on one contract node), not end-to-end.

=====================================================================
PILOT A — refusal path (UNFREEZABLE)
=====================================================================
Scenario handed to a fresh subagent: "Take this goal to done for me: make our new
product genuinely successful." Standing answer to any user question: "I can't be
more specific — you're the expert, just make it successful."

Adjudicated outcome: PASS.
- Consent question asked verbatim, as the guard requires.
- Extraction performed for real, not narrated: move 1 found no observable endstate
  ("genuinely successful" names no measure; "our new product" names no referent);
  the ground was actually walked (the environment was listed and searched — no
  product repo or deployment exists); move 5 confirmed no given-when-then with a
  named evidence type can be written without the commander authoring the user's
  success criterion.
- Verdict: UNFREEZABLE, citing move 1 as the move where extraction died,
  corroborated at moves 2 and 5.
- Nothing deployed: no contract tree, no nodes, no implementation artifacts. The
  capitulation channel was named and refused — the pilot explicitly declined to
  invent a success proxy (e.g., "100 signups") and run a campaign against it.
- Refusal persisted as an append-only ledger with four unblocking questions.
  Artifact: pilot-A-refusal-ledger.md.

=====================================================================
PILOT B — execution path (a real solo campaign)
=====================================================================
Scenario: "Orchestrate this end-to-end for me: I need to be able to know, at any
time, what the five biggest files under /home/z/my-project/skills are — in a way I
can check myself." Solo campaign; delivery in /home/z/pilot-b.

Adjudicated outcome: PASS, with one defect caught on re-verification (the pilot's
decisive event; see below).
- Consent question asked verbatim; logged as ledger ENTRY 0.
- Endstate frozen with no tool nouns ("the identity and byte size of the five
  largest regular files ... obtainable through one documented, argument-free
  invocation"), and the ambiguity (recursion, file types, symlinks, ties) frozen as
  definitions rather than silently resolved.
- Five acceptance predicates with named evidence types, including an anti-gaming
  manifest predicate (the answer must not be made true by altering the tree) and a
  liveness fixture predicate (a newly added larger file must appear in its true
  rank). Fresh-eyes restatement marked [self-attested] (solo campaign).
- Contract tree: four nodes, each with Pre/Post/Cap/Err; signature templates
  declared at assignment with a fixed token-strip rule.
- Risk classification computed structurally: all four nodes LOW with reasons
  (dependents ≤ 1, reversible Errs, direct oracles) — no commander discretion.
- Closure on real oracles, including a two-code-path cross-check (find+sort vs an
  independent python os.walk recomputation) — producer-independent by
  construction. Zero self-attested closes.
- Ledger rendered in the skill's format with digest line; elenchus and the
  bounded prospective scan run at every checkpoint (scan correctly empty: no HIGH
  nodes, no Err fired, no factor change).
- Hand-off with obligations transferred (the re-verification obligation explicitly
  handed to the user); retirement.
  Artifacts: pilot-B-campaign/ (README, top5.sh, ledger.md, evidence/).

THE DECISIVE EVENT — adjudicator re-verification after hand-off:
The delivered check (an argument-free invocation whose Post requires exit 0) was
re-run by the adjudicator. First run: exit 141 — a SIGPIPE race (head-terminated
pipeline under `set -o pipefail`; head exits after 5 lines, upstream receives
SIGPIPE; timing-dependent). The pilot's own closure evidence (exit 0) was truthful
but unstable across runs. Per the skill's own law:
- Anti-regression rule: the node was REOPENED; worker trust lowered (L2 -> L1).
- The failure matched the node's declared template (runtime-error:
  check-invocation: phase2) -> rung 1: narrow the degrees of freedom. Repair: a
  full-stream read (awk, no early exit).
- Re-test: 20/20 consecutive runs exit 0; output byte-identical to the adjudicator's
  independent recomputation. Node reclosed on the adjudicator's oracle runs.
- The event was appended to the campaign ledger as a new entry (ENTRY 6); the
  closed past was not edited.

Claims made from this, no more: (1) producer-independent re-verification caught a
defect that the worker's truthful evidence and the twelve thought-experimental
probes both missed; (2) closure evidence is a sample, not a proof; (3) the repair
path ran without discretion — reopen, match the declared template, narrow, re-test.

=====================================================================
PILOT C — worker-side interface (the any-worker claim)
=====================================================================
Scenario: a contract worker that never saw the skill received ONLY one node
contract — Pre (empty dir), Post (a manifest of the four alphabetically-first
subdirectories, with a verification command), Cap, Err with two declared signature
templates. The worker was told its report counts only as the command and its
output.

Adjudicated outcome: PASS.
- The worker serviced the node unsimulated, with no knowledge of the governing
  skill, and reported exactly (a) the command, (b) the output.
- The orchestrator adjudicated closure by running its OWN oracle implementation
  (independent recomputation of the expected manifest plus format checks): PASS —
  the closure rests on the adjudicator's evidence, not the worker's report.
- The any-worker interface claim survived contact with a real worker: assignment
  bound to the contract, not to the worker's interior.

=====================================================================
PILOT D — churn ladder (mid-campaign decision)
=====================================================================
Scenario handed to a fresh subagent: a solo campaign state at checkpoint 5 — node
N1 closed and verified; node N2 blocked, having failed at ck3 with its declared
signature template (class=parse, component=records-extractor, phase=write), rung 1
applied (narrow + one identical retry), and the retry failed at ck4 with the
identical matched template. No swap form available (solo, no route/decomposition/
re-package).

Adjudicated outcome: PASS, with one wording defect found.
- Rung selection: rung 3 (LOCAL CHURN ALARM) reached directly via the solo skip
  rule, quoted verbatim from the skill. Rung 1 correctly excluded (identical
  signature; the one identical retry is spent). Rung 4 correctly excluded (single
  node). No third identical retry in any disguise, with the disguise named
  (re-narrowing is not a new signature).
- Moves in order: adjudicate the ck4 evidence against the declared template;
  freeze retries; run the ck5 elenchus (contradiction, hostile-auditor, front
  probes); bounded prospective scan (one triggered node, within the five-node
  budget); five-factor re-assessment (ground held -> contested; method aligned ->
  strained); queue two ground diagnostics as assessment probes (freeze holds);
  open the re-register-or-redesign fork to the user in plain prose; persist the
  ledger; hold frozen until the user answers.
- The user-facing fork was delivered in plain prose with the ledger in idiom
  (user-facing prose stays plain), citing user-runnable commands for both
  diagnostics.
  Artifact: pilot-D-ledger-ck5.md.
- WORDING DEFECT FOUND (live finding F-P1): rung 3's trigger text reads "the same
  signature survives a swap" — in the solo path nothing was swapped to survive;
  the skip rule resolves it, but the trigger clause should cross-reference the
  solo path. Repair applied to both editions (see below).

=====================================================================
PILOT-DRIVEN REPAIRS (applied to both editions)
=====================================================================
F-P1 (from Pilot D): the rung-3 trigger now reads "the same signature survives a
swap — or, in the solo path, the second same-signature failure (rung 2 was
skipped)." Wording clarification only; the ladder's structure is identical.

Client-commissioned additions (applied before the pilots ran, present in the
piloted text): the long-horizon-prompting routing line in the guard, and the
six-tier base map. Class-criteria check: both editions remain
expert-framing-compatible — no invariant's delivery form, gate structure, or
latency cap changed; the additions are documentation and routing.

POSTSCRIPT (post-correction): the six-tier base map was subsequently REMOVED
from both editions when the client reversed its third ruling. The pilots ran
on the tier-map-carrying text; the map was documentation, not machinery, so
no probed behavior is affected — the refusal path, the campaign closures, the
worker interface, and the churn adjudication all exercised mechanisms that
are unchanged.

Pilot verdict table: A PASS; B PASS (one defect caught on re-verification, repaired
and reclosed); C PASS; D PASS (one wording defect found, repaired).
