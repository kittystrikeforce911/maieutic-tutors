# Attribution

This file tracks down the possible authors of everything in the repository and fixes
the attribution for author-less works. Method: byte-level comparison against upstream
repositories where a source was suspected; frontmatter and bibliography scans; and web
checks on the two public sources named inside the pack.

## Attributed to Jane Street (upstream)

| Work | Attribution | Evidence |
|---|---|---|
| `SKILLS/socratic-tutor/SKILL.md` | Jane Street, `janestreet/agent_skills` (MIT) | Byte-identical to the published file at `raw.githubusercontent.com/janestreet/agent_skills/master/socratic-tutor/SKILL.md` (5,243 bytes, verified on the packaging date). Shipped unchanged, per that repository's MIT license; full text preserved at [`LICENSES/jane-street-mit.txt`](LICENSES/jane-street-mit.txt). |

This one file is the imported root; every other skill in the pack was derived from it
by the research programs annexed under `RESEARCH/`.

## The format, not the content

The `SKILL.md` convention used here (a folder with a markdown file whose YAML
frontmatter carries `name` and `description`) is the public Agent Skills format,
documented in the `anthropics/skills` repository and at agentskills.io. The convention
is used, not copied: no text is taken from those sources.

## Designated to kittystrikeforce911 (author-less works)

Nothing else in this repository carries a named author. Per the pack's own rules, the
following are designated to **kittystrikeforce911** as author and publisher:

- The sixteen derived skills under `SKILLS/` (falsifier-tutor, quaestio-tutor,
  gateless-tutor, miracle-tutor, skill-foundry, geometer-tutor, systems-tutor,
  prototype-tutor, tao-tutor, strategist-tutor, confucian-tutor, hevruta-partner,
  koan-master, koan-atelier-samu, koan-atelier-dokusan, and the architect edition of
  strategist-executor).
- The research programs under `RESEARCH/` (maieutic-machines,
  socratic-architecture-research, strategist-executor-skill-v0.0.3,
  strategist-executor-testkit-v0.0.3, koan-atelier), including their reports,
  matrices, ledgers, harnesses, probes, batteries, and scoring records. The Kōan
  Atelier reports carry the byline "Kōan Atelier Research Project"; two of the
  earlier reports carry the institutional byline "Z.ai Research, December 2026" —
  the environment the research was generated in. All are published here under the
  pack author's designation.
- The whiteboard and other images under `ASSETS/`.
- The repository scaffolding: README, this file, CONTRIBUTING, CODE_OF_CONDUCT,
  the EVALS/ harness and testing protocol.

The pack's own works are published under the MIT + NO CLAUDE License (MITNC-1.0),
published by The Shop at `github.com/the-shop/mitnc`; see `LICENSE`. The imported
Jane Street root file remains under its upstream MIT license, preserved at
[`LICENSES/jane-street-mit.txt`](LICENSES/jane-street-mit.txt).

## Quoted material inside the skills

The skills quote and adapt source material across the copyright range: public-domain
classics (Plato's dialogues, Aquinas's Summa, the Mumonkan, the Confucian Analects
in Legge's translation, Keller's 1903 account of Anne Sullivan's method) and modern
works used under citation — Donella Meadows' leverage-points essay, Popper's
method as summarized in the Stanford Encyclopedia of Philosophy, and Michel
Foucault's "Self Writing" (1983), whose phrase "as books of life, as guides for
conduct" the README quotes, are copyrighted, not public domain; the skills
paraphrase and quote them under citation. The Kōan Atelier skills name and adapt
moves from the Rinzai/Zen koan tradition (Dahui, the Mumonkan), Zhuangzi,
Nasruddin, Ono/LeWitt, and Oulipo. Each research program carries its full
bibliography on disk, and those files govern the citations:
`RESEARCH/maieutic-machines/BIBLIOGRAPHY.md`,
`RESEARCH/socratic-architecture-research/socratic-architecture-research/apa_bibliography.md`,
and `RESEARCH/koan-atelier/bibliography/bibliography.docx` (with the session-5
source ledger in `RESEARCH/koan-atelier/research/session5-research-digest.md`).

## The lost program

The Socratic Persona research program is not in the repository and is not attributed:
it survives only as persona lines quoted inside five published skills (Hipatia in
geometer-tutor, Lao Tzu in tao-tutor, Sun Tzu in strategist-tutor and the architect
edition's five-factor gate, Donella Meadows in systems-tutor, Edison in
prototype-tutor). Those five skills are authored works that quote it; the program
itself has no text to attribute.
