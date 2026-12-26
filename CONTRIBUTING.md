# Contributing to Maieutic Tutors

The pack accepts skills, research, and test results. The rules come from the pack
itself: levels are earned, not given.

## Current priority: sanitize existing research

The most useful contribution right now is retroactive format sanitization of the
research already under `RESEARCH/`. Those annexes predate the standard below, and
several still make a reader open a binary first, guess at unindexed folders, follow
stale paths, or mistake an archived skill snapshot for a published skill. A
program-scoped cleanup that fixes those gaps helps the pack more than another raw
archive or another new skill.

The rules below apply to current and future research. New research must be born in
standard form; existing research must be brought to it without rewriting results,
raw evidence, or published caveats.

## What a contribution is

1. **A retroactive research sanitization (current priority)** — a program-scoped
   pass under `RESEARCH/<program>/` that closes gaps in the retrofit queue below:
   a missing or nonstandard README, broken or stale links, flattened evidence, and
   unlabeled historical skill copies.
2. **A new skill** under `SKILLS/<name>/SKILL.md`, in the plain Agent Skills format
   (folder, `SKILL.md`, YAML frontmatter with `name` and `description`).
3. **A new research annex** under `RESEARCH/<program>/` — reports, matrices,
   ledgers, or probe records. Must carry its own bibliography and start in the
   standardized format defined below.
4. **A test result** — runs of the trigger matrix (`EVALS/trigger_matrix/`), the
   parity protocol, or a ported probe battery against this pack or a competitor
   pack.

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

### Current retrofit queue

This is the working audit of existing programs. Close the listed gaps without
changing their findings or raw records, and update the affected row in the same
pull request.

| Program | Current state | Retrofit needed |
|---|---|---|
| `koan-atelier/` | README with known limits, reading order, and install path; iterations, battery/D4X records, evidence workbook, and bibliography present; reports and bibliography are DOCX/PDF only | Closest structural model; add canonical Markdown copies for reports, bibliography, and evidence record or record that conversion debt explicitly in the README; keep every path verified |
| `maieutic-machines/` | Short README, APA bibliography, report PDF, matrix workbook, HTML cover source, and five archived `skills/` copies | Add standard status, claim/evidence map, limits, and live `SKILLS/` pointers; declare or add a canonical Markdown report; label `skills/` as archived snapshots and link the evidence-bearing matrix |
| `socratic-architecture-research/` | No top-level README; only a duplicate nested `socratic-architecture-research/` folder containing the report Markdown/PDF, bibliography, evidence CSV, preregistration, and three archived skill copies | Flatten the duplicate directory, add the standardized README, normalize the report from plain-uppercase layout to Markdown headings, and label snapshots with pointers to live skills |
| `strategist-executor-skill-v0.0.3/` | No top-level README; report Markdown/PDF, evidence CSV, loop records, live-pilot records, and two skill snapshot directories | Add the standardized README and claim/evidence map, normalize the report heading hierarchy, label both skill copies as historical editions, and link the delivered live folder |
| `strategist-executor-testkit-v0.0.3/` | README, guide, probes, harness, scoring records, and evidence model present; README points to a nonexistent `download/SKILL.md` and uses short filenames that do not resolve from the README | Repair dangling and ambiguous paths (the delivered patched text is `skill_edits/SKILL.patched-v1.0.md`), qualify file pointers to their real folders, label the root `SKILL.md` as the original under test, and add the missing evidence/citation pointers |

The queue is not permission to rewrite history. When a row is fixed, name what
changed, give the path map, and state what remains open.

### Definition of done for a retrofit

1. **Entry point.** The program has a `README.md` in the required shape, and its
   first screen states the question, short result, evidence state, and canonical
   report.
2. **Contents map.** Every top-level file and folder that matters has an entry with
   a relative link or path that resolves from the program folder. Accidental nested
   duplicate folders are flattened into one clear program root.
3. **Evidence register.** Each main claim maps to a report section, evidence row,
   raw-data folder, or explicit `unrun` status. Known limits and caveats stay as
   written; formatting must not soften or upgrade them.
4. **Readable canonical form.** Reports, bibliography pointers, and evidence records
   are UTF-8 Markdown where they exist, or the README records the conversion debt.
   Raw JSON, CSV, transcripts, and logs sit in named folders with a human-readable
   index next to them.
5. **Skill provenance.** Archived or draft `SKILL.md` copies are labeled as
   snapshots. Published skills point to `SKILLS/<name>/`, which is the single source
   of truth.
6. **Clean repository state.** Host artifacts and temporary files are removed, new or
   renamed paths are lowercase, descriptive, and sortable, and the pull request lists
   the old-to-new path map when files move.
7. **Verification.** All relative links resolve, the README has one H1 and a clean
   heading hierarchy, and the diff does not alter raw evidence, result numbers, or
   published caveats. State what remains unverified rather than smoothing it over.

### Rules for new research

New annexes must start in the standardized format below; do not add new retrofit
debt. Published skills live under `SKILLS/` and are the single source of truth. A
research folder may keep a provenance copy only when the README says which snapshot
it is and points to the live `SKILLS/<skill>/` folder.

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
- Use one H1 title, a clean heading hierarchy, relative repository paths, and
  lowercase, descriptive, sortable filenames. When a historical filename is quoted
  in evidence, record the rename in the path map instead of rewriting the quote.
- READMEs, indexes, and active links must not contain absolute machine paths, `~`,
  `shared-storage` paths, or secrets. Raw transcripts may retain historical
  workspace paths verbatim; label them as historical workspace output rather than
  scrubbing the evidence.
- Put raw machine data (JSON, CSV, transcripts, logs) in a named subfolder with a
  human-readable summary or index next to it. A raw dump is evidence, not a report.
- Every claim carries its evidence status and links to an evidence row, report
  section, or bibliography entry. Do not let a formatting pass soften a caveat or
  promote an `unrun`/`executed` claim into a stronger one.
- Tables and short text carry the argument; images need alt text, a caption, and a
  source. No screenshots of tables, terminals, or equations as the only copy.
- Strip host artifacts (`.DS_Store`, editor caches, temp files, credentials, and
  private paths) before committing.

### Boundaries of a sanitization pull request

- Formatting and path sanitization must not rewrite results, raw evidence, or
  published caveats. Do not re-grade, regenerate findings, delete anomalies, or
  merge records to make an archive look tidier.
- Do not delete a binary report or workbook unless a readable replacement is
  committed or the README records why it is unavailable.
- Keep sanitization separate from new experiments or skill-behavior changes when
  possible. If a cleanup uncovers a substantive error, record it openly and split
  the fix into its own pull request.
- Do not copy a research folder into `SKILLS/` or treat a research draft as a
  published skill.

## Rules for a test result

- With-skill and baseline arms launched together, in one batch.
- Blind judging on anonymized transcripts; anchored rubric lines.
- Cost instrumented, never self-reported.
- Anomalies re-run at least twice before they count as findings.
- Negative controls included where the protocol calls for them.
- Failures published next to passes, or not at all.

## Process

Open an issue describing the change before sending a patch for a new skill; small
fixes and test results can go straight to pull requests. A format-only research
sanitization can also go straight to a PR when it is program-scoped; open an issue
first if it moves many files or changes program structure.

Every new-skill PR must add the skill's trigger phrases to the `skills:` block of
`EVALS/trigger_matrix/triggers.yaml` (plus utterances using them), run the harness,
and paste the result row into the PR. PRs that change an existing `SKILL.md`
must attach a before/after diff of at least one probe or one matrix item, so the edit
is falsifiable. When the pack's count changes, update the README's table and the
current skill count (seventeen today) in the same PR — the counts are hard-coded in
the README, this file, the trigger matrix, and the EVALS README; none of them update
themselves.

Research-sanitization PRs must name the program, the checklist items closed, the
old-to-new path map for moved files, and confirmation that results, raw evidence,
and caveats were not rewritten. One program per PR is preferred so review stays
legible.

## Authorship of contributions

Contributions are attributed to their authors in `ATTRIBUTION.md`, which is updated
with every merge. Works merged without a named author are designated to the pack
author (kittystrikeforce911) under the repository's MIT + NO CLAUDE License
(MITNC-1.0), consistent with the existing designation of the pack's author-less
works. Contributions that quote or copy third-party MIT or other work keep that
work's original license.

Conduct: see `CODE_OF_CONDUCT.md`. License: see `LICENSE` (MITNC-1.0 for this
pack; the imported `SKILLS/socratic-tutor/SKILL.md` remains MIT under
`LICENSES/jane-street-mit.txt`).
