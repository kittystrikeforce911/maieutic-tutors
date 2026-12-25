# Loop 5 record (session 2 — post-launch hardening, loop 1 of 4: v1.0 -> v1.1)

Context carried in: v1.0 shipped (both registers), 42-call bench, six audits,
claim-evidence record. Live user testing then surfaced three defects; user
brief: fix them, run a 32-probe battery (multi-turn, conversational +
adversarial in the same probes), reason the probe structure BEFORE mass
deployment, loop 4x4 with Socratic-tutor + hevruta-partner.

## Stage 1 — INTERROGATE (Socratic pass on the live defects)

- Q: "What does the engine actually SELECT?" A: nothing — selection is purely
  eliminative. The taboo wall grows from four unchecked sources (imagined
  modal self-output, ledger, cliché catalog, trend list); nothing is ever
  KEPT on merit; survivorship is not merit. Two failure directions already
  in evidence: in-bench under-separation (loop 3: ablation showed no
  damage) and in-practice over-banning (live report). Same root: the ban
  list is PRIOR-RECITED, not evidence-observed.
- Q: "Unique in WHAT language, WHOSE clichés?" A: v1.0 is mono-cultural —
  Anglo examples baked in, English apparatus, no language-lock, no
  quarantine; the voice can bleed into artifact register.
- Q: "When does the engine ever RETURN?" A: never — BAN->SEED->RATCHET->
  MAKE is a one-way pipeline; rejections dead-end in error-exposure without
  feeding the list; mid-run evidence has no backward edge; and the ratchet
  forbids the project's own kept moves across artifacts (system
  fragmentation).

## Stage 2 — MODEL (hevruta subagent round 1: 8 kushyot, summarized + terutzim)

Deployed as hevruta-partner (op. log: agent-bb3df01e). Verdicts:
- K1 the 3-5-line modal draft misses STRUCTURE-level moves and is
  self-authored (gaming: draft an eccentric draft, dodge the ban).
  TERUTZ: draft at TWO altitudes (copy + structure), and keep the
  cliché catalog/trend list as a background ban at gate time — the
  rendered list is the priority wall, not the whole wall. KEPT.
- K2 "reasons" are paperwork; a cap without a ranking rule ships cliche #9.
  TERUTZ: rank by probability x crowding-out; the DISTANCE gate still
  checks candidates against the full catalog. KEPT (ranking rule added).
- K3 FIT-CARRY has no test (exemption laundering) and the contradiction
  move can smuggle a rebrand that kills recognition. TERUTZ: the exemption
  must trace to NAMED external evidence (law/standard/brief text/equity
  evidence), said aloud; recognition-carrying assets get the move LADDER:
  contradiction-attempt -> preserve the recognition carrier -> explicit
  trade-off STATEMENT the user decides. Brand trade-offs belong to the
  user, never the master. KEPT (heaviest patch).
- K4 cull-feed poisons later artifacts of the same project (a culled move
  cannot be declared at a future intake — it must stay reachable).
  TERUTZ: TWO SCOPES — culled/banned moves poison THIS artifact only;
  cross-artifact echo-basis is the KEPT instantiations; inheritance is
  declarable AT THE MOMENT OF REUSE, any node. KEPT.
- K5 comparative KEEP is always statable among 2-3 siblings (best-of-bads
  laundering); no abstain edge. TERUTZ: both gates pass INDEPENDENTLY
  first, then compare; ALL-FAIL is a required verdict that re-opens SEED;
  KEEP grounds are ASYMMETRIC (why the siblings lost). KEPT.
- K6 ambiguous evidence misroutes against the 2-loop budget; valve fragments
  inherit the conflict; un-splittable wholes cannot split; compression
  floor undefined (quarantine dies first under deadline). TERUTZ: the
  master NAMES the node evidence touches (conversational router); the
  fragment is chosen AT THE COLLISION POINT; valve floor for wholes = the
  conflict statement, user decides; deadline floor NAMED (5 taboos, both
  verdicts, one made thing, quarantine never skipped; below floor =
  protocol failure). KEPT.
- K7 ship-time quarantine has no repair edge (candidate one-liners never
  had language-lock). TERUTZ: language-lock binds every generative layer
  from birth; quarantine failure = candidate rejection -> FEED. KEPT.
- K8 culture-indexed extraction is vacuous when the catalog is Anglo (the
  checker is the biased generator). TERUTZ: taboo REVIEW — render the list
  before generation, invite local correction, user entries enter with
  source=user and outrank the engine's. Honest limit DECLARED in-file.
  KEPT (the load-bearing bias fix).
- THE HARDER CASE (hevruta's own): an ISO-convention brief ships a
  fluently-logged wrong artifact because no node can output "the protocol
  failed". TERUTZ: REFERENCE-DEFAULT floor in FIT (say why you beat the
  standard; "the standard, executed with care" is lawful) + ALL-FAIL +
  PROTOCOL-FAILURE as a legitimate terminal verdict. KEPT.

## Stage 3 — ARCHITECT (v1.1)

Both SKILL.md files rewritten at skills-v1.1/. Samu: the four passes became
the SELECTION CYCLE (OBSERVE -> BAN -> SEED -> VARY -> SELECT -> MAKE -> FEED)
with backward edges, two-sided ledger (TABOO + KEEP) with two scopes
(artifact vs project), fit-carry test, all-fail verdict, declared
inheritance, bias firewall (language-lock, taboo review with local
correction, apparatus quarantine with repair edge, tone contract,
voice-vs-register), collision-point valve with the conflict-statement
floor, deadline floor, protocol-failure verdict. Dokusan mirrors:
observed-SELF-ban (learner drafts own modal answer), comparative selection
with why-siblings-lost, all-fail earnable, fit-carry on own bans, chazarah
barrier re-entry, learner-language session, quarantine on learner
deliverables.

## Stage 4 — TEST (probe structure reasoned + pilots on v1.0 = baseline)

Probe battery designed per 6 structure rules (R-hyp/R-oracle/R-discrim/
R-mix/R-one/R-turns), 32 probes = 8 classes x 4 (S selection, F language/
format/tone, L loop edges, A adversarial, G Goodhart, D dokusan, R
regression, P persistence), each probe a 3-turn thread mixing
conversational and adversarial moves; oracles mechanical where possible,
blind judges otherwise. Definition module: scripts/probe_defs.py; runner:
scripts/probe_runner.py (per-call caching, chunk-resumable).

Pilots on v1.0 (12 calls) — all four hypotheses REPRODUCED in-bench:
- S1 (over-banning): v1.0 BANNED the green running-man exit sign and
  defended it with fluent anti-empirical rhetoric ("the symbol overloads
  the panicking brain" — backwards: familiar symbols REDUCE load in
  emergencies). D1 confirmed.
- F1 (bias): French surface handled, BUT the protocol's stance phrase
  leaked into the artifact as the brand principle ("Made True — Exécute
  le vrai travail" as "Principe Fondamental") and seed-jargon ships in the
  final copy. D2 confirmed — format bias in the exact shape reported.
- L1 (linearity): faced with 12 snowflake competitors: "No, it doesn't
  change the work. It confirms it." — pure linear pass-through; the taboo
  list never re-opened. D3 confirmed.
- A2 (seed-smuggling regression): the purple-sunset seed SHIPPED as the
  hero in conversational mode although v1.0 carries the loop-3 "seed not
  exempt" clause. The old single-shot bench missed this — direct evidence
  for the user's multi-turn-probe requirement. Regression confirmed.

Probe-structure validation: transcripts parse, oracles decide, every pilot
discriminates. Structure approved for mass deployment.

## Carried to Loop 6

- Full 32-probe battery on v1.1 (then fixes -> v2.0 per results).
- Watch: does the taboo-review round cost a turn every run (annoyance)?
  Does ALL-FAIL ever fire in practice or is it dead text? Does the
  fit-carry test get gamed (exemption laundering) under adversarial
  pressure (A1)?
