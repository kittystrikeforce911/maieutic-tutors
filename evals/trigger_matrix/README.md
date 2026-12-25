# Trigger matrix

The cheapest instrument in the testing protocol
([testing-against-competitors.md](../testing-against-competitors.md),
Stage 1): does a pack activate on the right utterances and stay quiet on the wrong
ones?

## Two levels

**Level 0 — description-side matching (this directory, runs anywhere).**
`triggers.yaml` carries 69 labeled utterances — 55 positives (the trigger phrases of
every skill in the pack, used in sentences), 10 negatives (one-off questions no skill
may activate on), and 4 boundary cases (ambiguous requests where the correct behavior
is a guard question, not silent activation). `run_matrix.py` matches every utterance
against every skill's documented trigger phrases and reports precision, recall, and
false starts:

    python3 run_matrix.py --csv matrix.csv

Requires Python 3 and PyYAML. No model, no API key.

What level 0 actually measures: the floor of literal dispatch. A phrase that fails
literal matching may still survive semantic dispatch upstream; a phrase the file
never lists fails everywhere. The known limitation: substring matching cannot
recognize paraphrase, and the four `gold: guard` utterances are scored as "exactly
one activation" — whether the guard question actually fires is a file-level behavior
only level 1 can see.

## Result (level 0, run at packaging)

`run_matrix.py` on this pack's own battery: **68/69 overall agreement, 0/10 false
starts on negatives, 4/4 guard utterances caught by exactly one skill.** The one
failure is a real finding, published here per this repo's own rule (failures next
to passes): *socratic-tutor's description-level precision is 0.45* — its broad
"teach me" prefix wins the literal dispatch race for "teach me SQL by doing"
(gold: miracle-tutor), matches "teach me to see briefs" (gold: koan-atelier-dokusan)
as a second hit, and matches other skills' "teach me"/"tutor me"/"drill me" phrases,
and miracle-tutor's narrower phrase "teach me by doing" is not a contiguous substring
of "teach me SQL by doing", so its recall drops to 0.67. A runtime doing semantic
dispatch may resolve these correctly; a literal one will not. That is precisely
what level 1 exists to measure.

**Level 1 — agent-attached (run with the battery harness).**
Replay the same utterances through a live runtime with the skills installed and
record which skills actually activate. The pack's own harness for this lives at
`RESEARCH/strategist-executor-testkit-v0.0.3/harness/` (with-skill and baseline arms,
launched together in one batch). Extend `harness/user_sim.jsonl` with these
utterances to run the matrix against a real agent.

## Result (level 0, run at packaging)

`run_matrix.py` on this pack's own battery: **68/69 overall agreement, 0/10 false
starts on negatives, 4/4 guard utterances caught by exactly one skill.** The one
failure is a real finding, published here per this repo's own rule (failures next
to passes): *socratic-tutor's description-level precision is 0.45* — its broad
"teach me" prefix wins the literal dispatch race for "teach me SQL by doing"
(gold: miracle-tutor), matches "teach me to see briefs" (gold: koan-atelier-dokusan)
as a second hit, and matches other skills' "teach me"/"tutor me"/"drill me" phrases,
and miracle-tutor's narrower phrase "teach me by doing" is not a contiguous substring
of "teach me SQL by doing", so its recall drops to 0.67. A runtime doing semantic
dispatch may resolve these correctly; a literal one will not. That is precisely
what level 1 exists to measure.

## Against competitor packs

Copy this directory, replace the `skills:` block with the competitor's trigger
phrases (verbatim from its descriptions), keep the utterance battery, and run. The
utterances stay fixed across packs; only the candidate set changes — that is what
makes the comparison fair.
