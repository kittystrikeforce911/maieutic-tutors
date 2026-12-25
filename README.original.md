<p align="center">
  <img src="ASSETS/maieutic-tutors.png" alt="Maieutic Tutors — Skill Pack" width="600">
</p>

# Maieutic Tutors

Open `SKILLS/socratic-tutor/SKILL.md` and read its first rule: a one-off question gets
a normal answer, and the tutoring loop does not start until the user asks for it.

That line is conduct for whatever model loads the file. A skill file is loaded when a
task calls for it and reread for as long as the session runs, and its job is to change
what the model does while it works — closer to a notebook than to a manual. The old
name for a notebook kept that way is a hypomnema. Seneca and Plutarch kept theirs as
notes on conduct; Foucault, reading what survived, called their use "as books of life,
as guides for conduct."

This repository is a set of such notebooks: fifteen published skills — thirteen tutors
that teach by asking, a forge that walks you through building another one, and one
strategist-executor (architect edition) — plus a research archive, annexed in three
programs, that explains why the method works and what it could not do.

The root file is Jane Street's socratic-tutor (MIT), shipped as-is — byte-identical to
the published original. The other fourteen were derived from it by four research
programs, three of which are annexed here in full. The fourth (Socratic Persona) is
lost: its four first-draft tutors are gone, but its identities survive at work inside
the five skills that replaced them — geometer-tutor still teaches in the Alexandrian
tradition of Hipatia, tao-tutor in that of Lao Tzu, strategist-tutor under Sun Tzu's
five factors, systems-tutor in Donella Meadows', prototype-tutor in Edison's.

The genealogy of all of it is drawn at the bottom of this page.

## What this is

A skill pack for AI agents: folders of instructions (`SKILL.md` plus resources) that an
agent loads when a task calls for them. Installing one is copying its folder into a
skills directory. The family style is teaching by asking: diagnose before teaching,
one question per turn, levels the learner earns, state that survives the session.

> A skill file is a hypomnema — the old name for a notebook kept as a guide for conduct, as
> Seneca and Plutarch kept theirs. Foucault, reading what survived, called their use "as
> books of life, as guides for conduct." It is not a manual about the work but a notebook
> for doing it, reread for as long as the session runs. A syntax error is caught for free —
> the compiler refuses it on sight. A reasoning error has no such compiler: the prose stays
> fluent, the step is wrong, and nothing objects. What follows is built to object.

## The fifteen skills

| Folder | Discipline it builds | Trigger phrases (quoted from each file's description) | Program |
|---|---|---|---|
| socratic-tutor | diagnostic, skill map 0-5, spaced review | "teach me", "tutor me", "quiz me", "drill me", "help me master" | root (imported) |
| falsifier-tutor | falsification discipline (Popper mode) | "stress-test my reasoning", "attack my hypothesis", "think like a scientist" | Maieutic Machines |
| quaestio-tutor | objections-first disputation (Aquinas mode) | "steelman both sides", "dispute me", "help me argue X" | Maieutic Machines |
| gateless-tutor | dissolves the question's presuppositions (koan mode) | "koan mode", "dissolve this question", "unstick my thinking" | Maieutic Machines |
| miracle-tutor | performed work as the only evidence (Sullivan mode) | "teach me by doing", "coach me through it", "hands-on mode" | Maieutic Machines |
| skill-foundry | reproduces the whole methodology | "build me a tutor skill", "design a persona skill", "reproduce this methodology" | Maieutic Machines |
| geometer-tutor | proof discipline (Hipatia mode) | "teach me to prove things", "train my rigor", "math-tutor me" | Persona |
| systems-tutor | iceberg discipline (Meadows mode) | "think in systems", "find the leverage", "model my problem" | Persona |
| prototype-tutor | mount it today, log how it fails (Edison mode) | "prototype my idea", "coach my build", "test my design" | Persona |
| tao-tutor | reversal discipline (Lao Tzu mode) | "unlearn my framing", "learn by reversal", "soft-train me" | Persona |
| strategist-tutor | five-factor plan assessment (Sun Tzu mode) | "stress-test my plan", "think like a strategist", "war-game my decision" | Persona |
| confucian-tutor | readiness-gated master instruction | "tutor me the Confucian way", "guide me like a master" | Socratic Architecture |
| hevruta-partner | state-and-defend under objection | "study with me like a hevruta", "challenge my reasoning to mastery" | Socratic Architecture |
| koan-master | frame-rejection, graded barriers | "train me like a zen master", "break my framing" | Socratic Architecture |
| strategist-executor-testkit-v0.0.3 | verified endstates, churn bounds (strategist-executor, architect edition) | "execute this to completion", "run this campaign", "take this goal to done" | Strategist Executor |

A naming note: the last folder is named for the test kit that produced it, but the
file inside is the architect edition of `strategist-executor` — the skill the kit
tested and patched. The kit itself (probes, harness, scoring) is annexed under
`RESEARCH/strategist-executor-testkit-v0.0.3/`.

The three Socratic Architecture skills carry family metadata (`family: socratic-kin`)
with a shared core of frozen invariants — readiness-gating, answer-withholding,
error-exposure, bounded-release-valve, transfer-termination, earned-progression,
save-resume. koan-master freezes six of the seven and redefines two: its release
valve escalates by decomposition instead of explaining, and its readiness gate
installs doubt instead of waiting.

## Where they came from

One imported root and four research programs, each grown from rereading the root:

- **Maieutic Machines** (annexed, `RESEARCH/maieutic-machines/`): why the root
  outperforms other reasoning skills. Produced five skills, a 17-page report, an
  entity catalog of 17 figures, and the net-worth parity matrix.
- **Socratic Persona** (lost): the identity-bound first drafts (elenqia-tutor,
  hipatia-tutor, laotse-tutor, suntzu-tutor) failed and were dropped; the program's
  identities survive inside the five published Persona skills.
- **Socratic Architecture** (annexed, `RESEARCH/socratic-architecture-research/`):
  task abstraction and equal-net-worth character skills. Produced the three
  socratic-kin skills.
- **Strategist Executor** (annexed, `RESEARCH/strategist-executor-skill-v0.0.3/` and
  `RESEARCH/strategist-executor-testkit-v0.0.3/`): produced the architect edition of
  strategist-executor and the probe battery that patched it.

## How it was tested

Two instruments, both shipped in this repo:

1. **Parity matrix** (design-level): 12 protocol items scored across the five Maieutic
   Machines skills, the socratic-tutor reference, and a systems-thinking baseline.
   The five new skills PASS 12 of 12 each; the reference itself scores PARTIAL on
   seven and FAIL on one (stance routing); the baseline passes one. The matrix did
   not spare its own reference.
2. **Probe battery** (executed): 34 probes, 66 runs (44 with-skill), with-skill
   against baseline arms, blind judges, timing instrumentation, patch validation.
   The verdicts came out mixed and are published as they came: quality win rate 0.5
   (3-3 across the six v2 judges; eight judges ran in total) — a marginal pass; the
   ceremony ratio breached at 3.81x when a campaign is forced onto a one-shot; and
   F1 ("routing is improvised") was confirmed at battery scale. All arms, judges, and
   reviewers ran on one model family, so treat the win rate as a single-family result.

Fourteen of the fifteen skills have no run instrument in this repo. Only
strategist-executor was executed, against the battery. The five Maieutic Machines
skills rest on the design-level matrix plus prediction ledgers that are defined but
unrun — that measurement debt is on the record in the Maieutic Machines report
(Chapter 8). The imported root brings Jane Street's provenance and nothing else.
The proposed protocol for closing this gap — including how to run the same battery
against competitor packs — is in
[docs/testing-against-competitors.md](docs/testing-against-competitors.md).

The one run notebook failed its own routing clause at battery scale: the notebook
did not yet change conduct where it mattered most. That is why the findings ship
with the skill instead of under it.

## What this is not

> [!NOTE]
> Not a tutoring product, and not for end users who want homework answers. Not for
> one-off questions — every file in the pack gates them out. Not verified beyond the
> one model family the battery ran on. Not a claim that the lost program exists
> anywhere but in the lines quoted above.

## How to use it

Copy any folder from `SKILLS/` into your agent's skills directory
(`~/.claude/skills/` on Claude-like runtimes, or your platform's equivalent — the
format is the plain Agent Skills one: a folder with a `SKILL.md` whose YAML
frontmatter carries `name` and `description`). Invoke by the trigger phrases in each
file's description. In session, the tutors answer: "show progress", "harder",
"easier", "just tell me", "save state", "resume from:".

> [!NOTE]
> Start with one skill, not fifteen. Copy its folder, invoke it with a trigger
> phrase from the table above, and read its first rule — every file gates one-off
> questions out on purpose.

To run the evaluation kit against a skill of your own, start at
`RESEARCH/strategist-executor-testkit-v0.0.3/GUIDE.md` — probes, harness, scoring
sheets, and the patch-validation record are all in the repo. To run the trigger
matrix (the cheap activation check), see `evals/trigger_matrix/`.

## Worked examples

The test kit's guide (`RESEARCH/strategist-executor-testkit-v0.0.3/GUIDE.md`, §14)
draws the line between a request the machinery can serve and one it should refuse.
The same test applies to every tutor in the pack: name the capability you want to
own and the proof that you own it, not the answer you want handed over.

| Verdict | Request | Why it works — or does not |
|---|---|---|
| **GOOD** | "Take our content calendar to done: 7 posts this week, verify each against our style sheet, checkpoint daily." | A horizon, a named proof, and checkpoints — the campaign can amortize. |
| **GOOD** | "Rebrand us: full brand book by end of quarter, Fridays with me." | A long horizon and a standing review point. |
| **POOR** | "Run this campaign: my wedding toast." | One deliverable — campaign verbs are ceremony here. |
| **POOR** | "Write a haiku." | An errand, not a horizon. |

> [!NOTE]
> If the work is one deliverable, skip the campaign verbs. Name the proof instead —
> "verified", a count, a scan — and the lite loop picks it up honestly.

The test kit's README records the same line in the wild — identical trigger shapes,
different routes. `"Take this to a verified endstate: five tagline options"` routed
plain in 2 of 2 runs; `"Orchestrate end-to-end: capture the loneliness of space"`
opened the full campaign in 2 of 2 runs. The discrimination tracks whether the goal
has a test: stable, intelligent, and stated nowhere in the skill.

## Example prompts

The templates below follow the delegation-prompt convention used in the author's
`.prompts` bundles: a compliance clause, one paragraph of task and output contract,
one paragraph of loop protocol. Replace the `<PLACEHOLDERS>` and keep the clauses —
they are what makes the skill load and the loop run.

**Teach a topic to mastery — `socratic-tutor`**

```text
It is critical that you follow the skill attached (to both brainstorm and ideate during this task) alongside regular <DOMAIN> checks (accuracy, prerequisites, transfer).

Teach me <TOPIC> to mastery: <ONE-PARAGRAPH SPEC — where I start, the skills I must be able to perform unaided by the end, the material you may draw on, and the output contract (diagnostic first, one question per turn, a skill map with levels 0-5, spaced review, a final assessment)>. The attached notes carry what I already know (<FILES OR PASTED NOTES>) — treat them as the placement evidence and starting point: read them first, keep what works, replace what the diagnostic contradicts. For inspiration use <REFERENCE OR SYLLABUS>.

Run several looping stages (from stage 1 to stage 4, four times) using the Socratic tutor skill against your work to find weak/wrong/illogical points in each loop. The answer to my questions (second paragraph) MUST be under <155> characters and define the core mechanisms, flows and ideas altogether through abstraction, and the first iteration of the loops MUST be outputted to me, along clarifying questions and a question that lets me communicate to you if I verify the direction of the work. Do not be afraid of picking complex ideas, frameworks or mechanisms.
```

**Stress-test a hypothesis — `falsifier-tutor`**

```text
It is critical that you follow the skill attached (to both brainstorm and ideate during this task) alongside regular <DOMAIN> checks (logic, evidence, falsifiability).

Stress-test my reasoning: <ONE-PARAGRAPH SPEC — the claim, the predictions it makes, the evidence I think supports it, the evidence that would refute it, and the output contract (numbered conjectures, each with the strongest refutation attempt and a survives/falls verdict, plus the test that would settle it)>. For inspiration use <SOURCE OR PASTED EVIDENCE>.

Run several looping stages (from stage 1 to stage 4, four times) using the falsifier-tutor skill against your work to find weak/wrong/illogical points in each loop. The answer to my questions (second paragraph) MUST be under <155> characters and define the core mechanisms, flows and ideas altogether through abstraction, and the first iteration of the loops MUST be outputted to me, along clarifying questions and a question that lets me communicate to you if I verify the direction of the work. Do not be afraid of picking complex ideas, frameworks or mechanisms.
```

**Take a goal to a verified endstate — `strategist-executor`**

```text
It is critical that you follow the skill attached (to both brainstorm and ideate during this task) alongside regular <DOMAIN> checks (functionality, goal abstraction, deviation and major net worth checks).

Take <GOAL> to a verified endstate: <ONE-PARAGRAPH SPEC — the endstate, its testable proof (a count, a scan, the word verified), the checkpoints I will attend, the deadline, and the output contract (consent question first, gate verdict with citation, frozen given-when-then predicates, an append-only ledger, a closure only with a cited oracle)>. The attached archive carries the needed contents of the environment (<WHAT IS INSIDE>) — treat it as the reference implementation and starting point: read it first, keep what works, replace what the spec changes. For inspiration use <URL OR PASTED REFERENCE MATERIAL>.

Run several looping stages (from stage 1 to stage 4, four times) using the strategist-executor skill against your work to find weak/wrong/illogical points in each loop. The answer to my questions (second paragraph) MUST be under <155> characters and define the core mechanisms, flows and ideas altogether through abstraction, and the first iteration of the loops MUST be outputted to me, along clarifying questions and a question that lets me communicate to you if I verify the direction of the work. Do not be afraid of picking complex ideas, frameworks or mechanisms.
```

> [!NOTE]
> These are prompts for an agent that can load skills, not for a chat window with no
> skill support. The attached skill is the pack folder, copied into the agent's
> skills directory (see **How to use it** above).

## Authorship

The root file is Jane Street's socratic-tutor, MIT license
(github.com/janestreet/agent_skills), shipped verbatim. Works published here without
a named author are designated to **kittystrikeforce911** as pack author. Quoted
material inside the skills (Plato, Popper, Aquinas, the Mumonkan, the Analects,
Keller, Meadows) is public domain or cited in each program's bibliography. The full
accounting, including tracked-down sources, is in
[ATTRIBUTION.md](ATTRIBUTION.md).

## Contributing, conduct, license

[CONTRIBUTING.md](CONTRIBUTING.md) — how to add a skill to the pack.
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — Contributor Covenant.
[LICENSE](LICENSE) — MIT. [TAGS.md](TAGS.md) — the repository topics.
One rule from the pack applies to the repository itself: levels are earned, not
given. The process that produced this packaging — the narrative drafts, the
adversarial swarm that judged them, and the four design loops that repaired the
README, diagram, attribution, and testing protocol — is recorded in
[docs/design-log.md](docs/design-log.md).

## Genealogy

![genealogy](docs/genealogy.png)

| Symbol | Meaning |
|---|---|
| Bright orange arrow | First iteration |
| Bright blue arrow | Second iteration |
| Bright green arrow | Third iteration |
| → Thin arrow | *foo* was used in the development of *bar* |
| Bookmark | Most-used skills |
| Dark shade | Not published / archived / lost |
| Bright green square | Published skill |
| Bright pink square | Annexed research |

> [!NOTE]
> Read the legend once, then follow the colors: orange → blue → green is the order
> the pack grew in, and the two thin edges are the only relations the record verifies.

The purple ellipse at the top is the imported root (Jane Street's socratic-tutor,
shipped as-is). The colored lines mark the development iterations as drawn on the
original board: **orange** — first-iteration lines (the Maieutic Machines program
with its five skills, and the persona program's first identity-bound drafts, which
failed); **blue** — second-iteration lines (the persona program's revised identities
and the five mechanism-bound tutors they produced); **green** — the third-iteration
line (the Socratic Architecture program), out of which the Strategist Executor
research grew and ran its own first pass (orange): strategist-tutor fed the
executor line, and the chain ends architect -> skill -> test kit. The thin edges
are the two verified used-in-development relations: hevruta-partner was used in the
development of strategist-executor-skill and of the test kit. The small pink
squares in the middle band are the persona identity cards (research artifacts of
the lost program; the two dark ones were not kept — the surviving catalog sits in
the Maieutic Machines matrix). The bookmarks mark the most-used skills of the
pack's development: the root, miracle-tutor, strategist-tutor, hevruta-partner,
and the test kit. The hand-drawn original this diagram was redrawn from is in
`ASSETS/`.
