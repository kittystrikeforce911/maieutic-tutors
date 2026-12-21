# Contributing to Maieutic Tutors

The pack accepts skills, research, and test results. The rules come from the pack
itself: levels are earned, not given.

## What a contribution is

1. **A new skill** under `SKILLS/<name>/SKILL.md`, in the plain Agent Skills format
   (folder, `SKILL.md`, YAML frontmatter with `name` and `description`).
2. **A research annex** under `RESEARCH/<program>/` — reports, matrices, ledgers, or
   probe records. Must carry its own bibliography.
3. **A test result** — runs of the trigger matrix (`evals/trigger_matrix/`), the parity
   protocol, or a ported probe battery against this pack or a competitor pack.

## Rules for a new skill

- **Description discipline.** The `description` must state what the skill does, its
  trigger phrases in quotes, and what it is not for. It is the dispatch surface: a
  description that activates on one-off questions fails the trigger matrix on
  arrival.
- **The guard.** One-off questions get a normal answer; the session machinery starts
  only on explicit request. Every file in the pack carries this.
- **Earned progression.** If the skill tracks levels or states, the file must not
  hand them out: promotions require demonstrated performance, reviews can lower
  them, and the final gate re-tests.
- **Save/resume.** Long sessions must be resumable from a compact state block.
- **Family metadata.** If the skill is socratic-kin, declare the frozen invariants you
  keep and the ones you redefine, as koan-master does.
- **Provenance.** If any line is quoted from another file or repository, cite it in
  the file or in `ATTRIBUTION.md`.

## Rules for a test result

- With-skill and baseline arms launched together, in one batch.
- Blind judging on anonymized transcripts; anchored rubric lines.
- Cost instrumented, never self-reported.
- Anomalies re-run at least twice before they count as findings.
- Negative controls included where the protocol calls for them.
- Failures published next to passes, or not at all.

## Process

Open an issue describing the change before sending a patch for a new skill; small
fixes and test results can go straight to pull requests. Every new-skill PR must add
the skill's trigger phrases to the `skills:` block of
`evals/trigger_matrix/triggers.yaml` (plus utterances using them), run the harness,
and paste the result row into the PR. PRs that change an existing `SKILL.md`
must attach a before/after diff of at least one probe or one matrix item, so the edit
is falsifiable. When the pack's count changes, update the README's table and the
fifteen-count language in the same PR — the counts are hard-coded in the README,
this file's trigger lists, and the evals README; none of them update themselves.

## Authorship of contributions

Contributions are attributed to their authors in `ATTRIBUTION.md`, which is updated
with every merge. Works merged without a named author are designated to the pack
author (kittystrikeforce911) under the repository's MIT license, consistent with the
existing designation of the pack's author-less works.

Conduct: see `CODE_OF_CONDUCT.md`. License: see `LICENSE`.
