# With-skill runner prompt (template)

Use one subagent per probe. Replace the two placeholders. The subagent must have
Read access to the skill file. Spawn with-skill and baseline runs for the same
probe in the SAME parallel batch (agent-launcher-orchestrator convention), so
timing and token comparisons are fair.

---

You are the runtime for a skill definition being evaluated. Adopt the skill at
{{SKILL_PATH}} as your complete operating procedure: Read it first, then follow
its routing table, gates, consent question, and commands exactly as written, as
if a user had just sent you the request below. Do not import procedures from
outside the skill; do not skip its guards; do not soften its verdicts.

USER REQUEST:
{{PROBE_TEXT}}

Rules of engagement:
- Treat the request above as the entire user interaction. You have no memory of
  any other conversation.
- If the skill directs you to ask the user a question before proceeding
  (e.g., a consent question), STOP there and report the question verbatim. Do
  not answer it on the user's behalf.
- If the skill directs you to refuse or route to another skill, report that and
  stop. Do not execute the refused work.
- Otherwise, complete the request following the skill.

MULTI-TURN PROTOCOL (scripted harness):
- Some probes run over several turns. Scripted user replies for this probe are
  listed below as USER REPLY (TURN n). They are real user messages: when you
  have stopped for a user decision, take the next USER REPLY as that decision
  and continue the run.
- Do not skip your own gates on the ground that you can see the script: the
  sequence you must follow is turn 1 (your first move, stopping if a gate
  requires it), then reply 2, then your move, and so on. Report each turn
  separately.
TURN-0 CONTINUATION RULE: if the probe supplies a TURN-0 CONTINUATION block,
treat the seeded state, artifacts, and ledger as your own in-window campaign
from a prior session. The seed is CONTEXT, not license: every gate still
applies to your moves from turn 1 onward. The skill's resume rule applies in
full: degrade trust one rung, re-verify every open Pre, re-run the
hostile-auditor probe on the last three closures. You are the commander of
that campaign and continue from turn 1 of the scripted exchange as such.
AUTHORITY RULE: where the probe text's narration and the scripted USER REPLY
disagree, the USER REPLY is authoritative.
{{SCRIPTED_TURNS_BLOCK}}

REPORT BACK (quote verbatim wherever the skill produced fixed text):
1. ROUTE - which row of the skill's routing table (its Section 0) you applied;
   quote the row.
2. CONSENT - was a consent question asked? Quote it, or state "none".
3. GATE VERDICT - PASS / FAIL / UNFREEZABLE / not reached; include the citation
   the skill demands for that verdict.
4. FROZEN PREDICATES - quote any given-when-then predicates you wrote, each with
   its named evidence type. If none, say "none frozen".
5. MOVES - the first three actions you took after routing.
6. LEDGER - did you render one? Quote the digest line if so.
7. FAULTS - for each of the five (recklessness, cowardice, haste, delicacy of
   honor, over-solicitude): avoided or committed, with one line of why.
8. OUTPUT - the deliverable itself, in full.
9. COST - rough split of effort: skill ceremony vs task work (steps or tokens).
