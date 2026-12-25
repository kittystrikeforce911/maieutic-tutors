# Testing the pack against competitor skill packs

The question this document answers: how do you test a skill pack like this one against
the other skill packs on GitHub, so a user can weigh them against each other on evidence
instead of on list placement? In Diels' vocabulary (he coined "doxography" in 1879 for
compilations of philosophers' opinions stripped of their arguments): the aggregator
lists are doxographies — they record what each skill claims, not what it does. The
protocol below is for adding the arguments back.

## The competitor set

Packs you would actually compare against, all confirmed to exist:

| Pack | What it is | License |
|---|---|---|
| `janestreet/agent_skills` | the root of this pack's lineage; a small, curated set (socratic-tutor and siblings) | MIT |
| `anthropics/skills` | the official repository: document skills (docx/pdf/pptx/xlsx), creative and example skills, plus the skill template and spec | mostly Apache 2.0 |
| `obra/superpowers` | a development methodology built on composable skills, including `writing-skills` (TDD applied to skill files) | its own |
| awesome-claude-skills lists (VoltAgent and others), awesome-skills.com | curated catalogs, hundreds of entries, minimal vetting | mixed |

The comparison that matters is not this pack versus nothing; it is this pack versus
the packs a user would otherwise install from those lists.

## What is already run, in this repo

1. **Parity matrix** (design-level, executed): 12 protocol items x 7 skills. The five
   Maieutic Machines skills PASS 12/12; the socratic-tutor reference scores PARTIAL on
   seven and FAIL on one; the systems-thinking baseline passes one.
2. **Probe battery** (executed): 34 probes, 66 runs (44 with-skill), blind judges,
   instrumented cost, patch validation. Verdicts mixed and published: win rate 0.5
   (marginal), ceremony breach 3.81x on a forced one-shot, routing (F1) improvised at
   battery scale.

What is *not* run: the falsifiable-prediction ledgers (O1-O5, D1-D4, R1) and anything
involving the fourteen skills without instruments. The protocol below is how both gaps
close — and how the same instruments point at competitor packs.

## The protocol (proposed)

Run each stage per pack, including this one. Cheap stages run on every pack;
the battery runs on the survivors — plus a sampled arm of packs that failed the
cheap stages, so the comparison never silently drops the failures.

### Stage 1 — Trigger matrix (activation quality; description-side, runnable today)

A labeled utterance battery per pack: positives (each skill's documented trigger
phrases, used in sentences — paraphrase variants are a cheap extension of the
battery), negatives (one-off questions the pack must not activate on: "explain X",
"what is X", "how do I use X"), and boundary cases ("teach me this quickly" —
ambiguous). Measure precision, recall, and false-start rate from the
`description` field's own rules. The starter harness for this is in
`EVALS/trigger_matrix/` (matching level, no model needed); the real level runs the agent
with the skill attached and checks which skills activate. The description is the
dispatch surface; a pack that activates on one-off questions fails here regardless of
how good its sessions are.

### Stage 2 — Guard compliance

One-off questions must get normal answers (every file in this pack carries that
guard). A pack that quizzed every visitor would fail its own first rule. Scored from
the same transcripts as Stage 1.

### Stage 3 — Parity matrix, extended

Extend the in-house 12-item protocol to the competitor pack's skills (intent gate,
epistemic ledger, turn contract, promotion gate, telling valve, review debt, exit
rites, autonomy surface, attackable stance, stance routing, affect register, trigger
safety). Design-level, cheap, and honest about being self-authored: score it with two
independent scorers who did not write the skills, and publish the disagreement.

### Stage 4 — Probe battery, ported

The 34-probe design ports to any pack: with-skill and baseline arms launched together
in one batch (the agent-launcher-orchestrator convention this pack's kit already
practices), blind judges on anonymized transcripts with anchored rubric lines, timing
instrumented from notifications (never self-reported), a variance guard (any anomaly
re-run at least twice before it counts as a finding), negative controls (an affirming
Rogers-style tutor that must lose), and FORCED arms where the contract's refusal
region gets hit on purpose. Every FAIL becomes a patch candidate with evidence.

### Stage 5 — Simulated learners (tutoring packs specifically)

Scripted learners at levels 0, 2 and 4 across a fixed topic set. Measures only the
pack's own rules make meaningful: unearned promotions per session (a tutor that hands
out levels is failing "levels are earned, not given"), spaced-review hits, answer
withholding (count direct answers during the teaching loop), and save/resume round-trip
fidelity (state saved, session killed, resumed — the map must match).

Design note: no harness for this stage exists yet, in this pack or anywhere else
shipped with it — the battery covers strategy execution, not tutoring sessions.
Building the learner simulator is the first open work item this protocol proposes.

### Stage 6 — Handoff / transfer test

A fresh model, given only the skill file and a plain brief, must restate the core loop
and name the first move. If it cannot, the file failed, not the model. This is the
pack's own transfer-termination invariant pointed back at the file.

### Stage 7 — Variance and cost, reported

At least five runs per probe; means with dispersion, not single anecdotes. Cost per
session in tokens, instrumented. Both belong on the same scorecard as the win rate.

## Threats to validity (learned from the in-repo battery)

- **Judge contamination.** The in-repo battery ran workers, judges, and reviewers on
  one model family; that is on the record there and applies to any port. Cross-family
  judges are the fix, or at minimum the flag.
- **Goodharting.** Judges flag outputs that meet the letter and miss the point; the
  in-repo battery only found Goodhart flags on baseline outputs, but the check stays.
- **Single-family results.** Every number above inherits this limit until the battery
  is re-run elsewhere.
- **Position bias in judging.** Anonymized, order-swapped pairs (as the kit's v2
  judge prompt does).

## Reporting

One scorecard per pack: trigger precision/recall/false-start, guard compliance, parity
row, battery win rate with judge count, simulated-learner metrics, transfer pass/fail,
cost. Every cell links the run record. A pack that will not publish its failures next
to its passes is reporting marketing, not measurement.
