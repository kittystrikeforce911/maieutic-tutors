# Contributing to Maieutic Tutors

The pack accepts skills, research, and test results. The rules come from the pack
itself: levels are earned, not given.

## What a contribution is

1. **A new skill** under `SKILLS/<name>/SKILL.md`, in the plain Agent Skills format
   (folder, `SKILL.md`, YAML frontmatter with `name` and `description`).
2. **A research annex** under `RESEARCH/<program>/` — reports, matrices, ledgers, or
   probe records. Must carry its own bibliography and follow the research
   standardization rules below.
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

## Research standardization and format sanitization

Research under `RESEARCH/` is part of the readable pack, not a raw dump. Every
current and future program must be legible to someone who did not run it: a reader
should be able to land in the folder, learn what question it answered, what was
claimed, what evidence exists, what failed, and what remains unverified without
opening a binary first.

### Required layout

Each program gets its own top-level folder, `RESEARCH/<program>/`, with a lowercase
kebab-case name and this skeleton. Create only the parts that apply; never invent
empty folders to satisfy the template.

| Path | Required? | Contains |
|---|---|---|
| `README.md` | yes | Human entry point: question, status, contents table, reading order, evidence state, known limits, bibliography pointer |
| `reports/` | when a report exists | Final report in Markdown and/or PDF/DOCX, with the canonical file named in the README |
| `bibliography/` or `BIBLIOGRAPHY.md` | yes | Full source list with stable links/identifiers; every in-text citation resolves here |
| `evidence/` | yes | Claim-to-evidence record (CSV, XLSX, or Markdown) mapping each claim to its source, verification state, and status |
| `iterations/` or loop records | when the work was iterative | Numbered chronological records (`iteration-1.md`, ...); no gaps left unexplained |
| `battery/`, `benchmarks/`, `scoring/` | when executed | Instrument definitions, raw results, scoring sheets, judge and provenance records |
| program-specific folders (e.g. `abstraction/`, `research/`, `live-pilot/`) | when applicable | Clearly explained in the README contents list |
| `skills/` | optional, provenance only | Historical draft or snapshot; the README must label it as an archived copy and point to the live `SKILLS/<skill>/` folder |

Published skills live under `SKILLS/` and are the single source of truth. A
research folder may keep a provenance copy only when the README says which snapshot
it is; the shipped `SKILL.md` belongs under `SKILLS/<skill-name>/`.

### Required README shape

Every program README opens with a title and a one-paragraph answer: the question
and the short result, with its evidence state (`design-level`, `executed`,
`tested`, `unrun`, `lost`, or as the program defines it) visible on the first
screen. After that it carries:

1. **Status block** — date or version, what is shipped, what is proposed, and what is
   not verified.
2. **Contents list or table** — every top-level path and what it is for, with
   relative links that resolve from the program folder.
3. **Reading order** — the shortest path from overview to evidence, then the
   long-form reports and ledgers.
4. **Claim and evidence map** — the main claims, each with its strongest evidence,
   its status, and its known weakness; link to the evidence record.
5. **Known limits and open debt** — what was not run, sample limits, single-model or
   single-judge caveats, and what would refute the result.
6. **Provenance and citations** — author designation, license, and a pointer to the
   bibliography.

### Format sanitization rules

- Use UTF-8 Markdown as the canonical human-readable form. PDF, DOCX, XLSX, and PDF
  exports may accompany it; name the canonical file in the README and keep exports
  consistent with it.
- Use one H1 title, a clean heading hierarchy, relative repository paths, and filenames
  that are lowercase, descriptive, and sortable. No spaces, absolute machine paths,
  `~`, `shared-storage` paths, or secrets in committed research files.
- Put raw machine data (JSON, CSV, transcripts, logs) in a named subfolder with a
  human-readable summary or index next to it. A raw dump is evidence, not a report.
- Every claim carries its evidence status and links to an evidence row, report
  section, or bibliography entry. Do not let a formatting pass soften a caveat or
  promote an `unrun`/`executed` claim into a stronger one.
- Tables and short text carry the argument; images need alt text, a caption, and a
  source. No screenshots of tables, terminals, or equations as the only copy.
- Strip host artifacts (`.DS_Store`, editor caches, temp files, credentials, and
  private paths) before committing.

### Sanitizing current research

These rules apply retroactively. A PR that touches an existing program must leave it
more legible than it found it: add or normalize the README to the shape above,
replace stale or machine-specific paths, confirm every path resolves, ensure the
evidence record is linked from the README, and record what remains unverified.
Formatting and path sanitization must not rewrite results, raw evidence, or
published caveats; when moving a file, update the index and state the new path map
in the PR. Do not copy a research folder into `SKILLS/` or treat a research draft as
a published skill.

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
current skill count (seventeen today) in the same PR — the counts are hard-coded in
the README, this file, the trigger matrix, and the evals README; none of them update
themselves.

## Authorship of contributions

Contributions are attributed to their authors in `ATTRIBUTION.md`, which is updated
with every merge. Works merged without a named author are designated to the pack
author (kittystrikeforce911) under the repository's MIT license, consistent with the
existing designation of the pack's author-less works.

Conduct: see `CODE_OF_CONDUCT.md`. License: see `LICENSE`.
