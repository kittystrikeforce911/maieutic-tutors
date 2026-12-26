<p align="center">
  <img src="ASSETS/maieutic-tutors.png" alt="Maieutic Tutors — Skill Pack" width="600">
</p>

# Maieutic Tutors

[Short answer](#short-answer) · [Long answer: Here Be Dragons](#here-be-dragons)

## Short answer

**Maieutic Tutors is a skill pack for AI agents**: seventeen folders of instructions
(`SKILL.md` plus resources) that an agent loads when a task calls for them.
Installing one is copying its folder into a skills directory. Fourteen are tutors
that teach by asking; one, `koan-atelier-samu`, is a production register for
creative-design work; one, `skill-foundry`, walks you through building another; and
one, `strategist-executor` (architect edition), takes long-horizon goals to a
verified endstate. The family style is teaching by asking: diagnose before teaching,
one question per turn, levels the learner earns, state that survives the session.

Where to start:

- **Students** — copy `SKILLS/socratic-tutor/` into your agent's skills directory
  and say "teach me" a topic you are stuck on. You get a diagnostic first, one
  question per turn, and a skill map with levels 0-5 you climb by answering.
- **Teachers** — start from the same folder, or from `SKILLS/quaestio-tutor/`
  ("steelman both sides") when you want students to argue a position against its
  strongest objection.
- **Designers and design students** — start training with
  `SKILLS/koan-atelier-dokusan/` ("train me like a design master") to make your own
  first-answer moves visible; for a new brief you need made, copy
  `SKILLS/koan-atelier-samu/` ("atelier this brief") to observe and ban the model's
  modal draft before it ships.
- **AI users** (developers, agent builders, prompt users) — start with
  `SKILLS/falsifier-tutor/` and the trigger "stress-test my reasoning": a cheap,
  concrete way to see whether a skill file changes what the agent does. The full
  trigger table, install steps, and evaluation kit are below.
- **Creators and influencers** — if you want to share this pack, the
  [Share it](#share-it) section has a blurb, a demo folder with its exact trigger
  phrase, and a link for reporting where it was used.

**The honest boundary.** This is not a homework-answer product. A one-off question
gets a normal answer; the tutoring loop starts only when the user explicitly asks
for it. Every file in the pack gates one-off questions out on purpose.

**Status.** Adoption and recognition are not yet measured. If you use it, say so:
open an issue at
[github.com/kittystrikeforce911/maieutic-tutors/issues/new](https://github.com/kittystrikeforce911/maieutic-tutors/issues/new)
with these fields — role tag (`student` / `teacher` / `ai-user`), skill folder,
trigger phrase, date, and a one-line outcome. No personal data, please.

> A skill file is a hypomnema — the old name for a notebook kept as a guide for conduct, as
> Seneca and Plutarch kept theirs. Foucault, reading what survived, called their use "as
> books of life, as guides for conduct." It is not a manual about the work but a notebook
> for doing it, reread for as long as the session runs. A syntax error is caught for free —
> the compiler refuses it on sight. A reasoning error has no such compiler: the prose stays
> fluent, the step is wrong, and nothing objects. What follows is built to object.

## Here Be Dragons

> *O to be a dragon, a symbol of the power of Heaven — of silkworm size or immense; at times **invisible**.*

In life, an exam does not necessarily prove your wisdom, clear evidence has no worth
as verification, a completed task is not an achieved or progressed goal, error-free
code is not good software — and in everything derived from your reasoning there are
dragons, mythological creatures popular all over the world.

```
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⣀⣀⣀⣠⣼⠂⠀⠀⠀⠀⠙⣦⢀⠀⠀⠀⠀⠀⢶⣤⣀⣀⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣴⣶⣿⣿⣿⣿⣿⣿⣿⣿⠷⢦⠀⣹⣶⣿⣦⣿⡘⣇⠀⠀⠀⢰⠾⣿⣿⣿⣟⣻⣿⣿⣿⣷⣦⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀ ⠀⢺⣿⣿⣿⣿⣿⣿⣿⣆⠀⠀⠀⠀⠀⠀⢹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⢟⣥⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇ HIC ⢻⣿⣿⡏⢹⣿⣿⣿⣿⠀⠀SUNT⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣮⣝⢷⣄⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⢛⣿⣿⣿⡇⠀⠀⠀⠀⠛⣿⣿⣷⡀⠘⢿⣧⣻⡷⠀⠀⠀⠀⠀⠀⣿⣿⣿⣟⢿⣿⣿⣿⣿⣿⣿⣿⣿⣝⢧⡀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢠⣾⣿⠟⣡⣾⣿⣿⣧⣿⡿⣋⣴⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⢻⣿⣿⣿⣶⡄⠙⠛⠁⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣷⣝⢻⣿⣟⣿⣿⣷⣮⡙⢿⣽⣆⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⡿⢋⣴⣿⣿⣿⣿⣿⣼⣯⣾⣿⣿⡿⣻⣿⣿⣿⣦⠀⠀⠀⠀⢀⣹⣿⣿⣿⣿⣶⣤⠀⠀⠀⠀⠀⣰⣿⣿⣿⣿⠻⣿⣿⣿⣮⣿⣿⣿⣿⣿⣿⣦⡙⢿⣇⠀⠀⠀⠀
⠀⠀⠀⣠⡏⣰⣿⣿⡿⢿⣿⣿⣿⣿⣿⣿⡿⢋⣼⣿⣿⣿⣿⣿⣷⡤⠀⣠⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀⢠⣾⣿⣿⣿⣿⣿⣷⡜⢿⣿⣿⣿⣿⣿⣿⡿⠿⣿⣿⣦⡙⣦⠀⠀⠀
⠀⠀⣰⢿⣿⣿⠟⠋⣠⣾⣿⣿⣿⣿⣿⠛⢡⣾⡿⢻⣿⣿⣿⣿⣿⣿⣿⣿⡿⠋⠻⣿⡟⣿⣿⣿⠻⢿⣿⣿⣿⣿⣿⣿⣿⣟⠻⣿⣆⠙⢿⣿⣿⣿⣿⣿⣦⡈⠻⣿⣿⣟⣧⠀⠀
⠀⣰⢣⣿⡿⠃⣠⡾⠟⠁⠀⣸⣿⡟⠁⢀⣿⠋⢠⣿⡏⣿⣿⣿⣿⣿⢿⠁⢀⣠⣴⢿⣷⣿⣿⣿⠀⠀⠽⢻⣿⣿⣿⣿⡼⣿⡇⠈⢿⡆⠀⠻⣿⣧⠀⠈⠙⢿⣆⠈⠻⣿⣎⢧⠀
⠀⢣⣿⠟⢀⡼⠋⠀⠀⢀⣴⠿⠋⠀⠀⣾⡟⠀⢸⣿⠙⣿⠃⠘⢿⡟⠀⣰⢻⠟⠻⣿⣿⣿⣿⣿⣀⠀⠀⠘⣿⠋⠀⣿⡇⣿⡇⠀⠸⣿⡄⠀⠈⠻⣷⣄⠀⠀⠙⢷⡀⠙⣿⣆⠁
⢀⣿⡏⠀⡞⠁⢀⡠⠞⠋⠁⠀⠀⠀⠈⠉⠀⠀⠀⠿⠀⠈⠀⠀⠀⠀⠀⣿⣿⣰⣾⣿⣿⣿⣿⣿⣿⣤⠀⠀⠀⠀⠀⠉⠀⠸⠃⠀⠀⠈⠋⠀⠀⠀⠀⠙⠳⢤⣀⠀⠹⡄⠘⣿⡄
⣸⡟⠀⣰⣿⠟⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⠿⠿⠿⠟⠁⠀⠹⣿⣷⡄⠀DRACONES⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⣧⠀⢹⣷
⣿⠃⢠⡿⠃⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⣤⣀⠀⠀⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⡇⠀⣿
⣿⠀⢸⠅⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⡿⠋⠉⢻⣧⢀⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⠀⢸
⡇⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⣧⡀⠀⠀⣿⣾⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⢸
⢸⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⠿⣿⣿⠟⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡾
⠈⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀              ⠀⠀⠀⠀⣰⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠃
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣧⢀⣾⣤⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⡼⣿⣿⣾⣤⣠⡼⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
```

In ancient maps, a line does not mark a place. In unknown and unexplored lands,
dragons and monsters were drawn carefully inside the sea to warn their viewers
about what was not there: a home, a known place, a reliable fact of land. And now,
in your reasoning — you guessed it — words and rituals are present not to denote or
warn anybody about what is or is not there. These dragons are barely noticeable
until they matter most, and they exist mainly to protect an idea, a thought, to
populate a barrier.

That is what the seventeen explorers below are for: to force out and slay those
dragons — in your own knowledge, or in your agent's logic.

## The seventeen Explorers

![Monochrome halftone illustration of an armored figure holding a sword, with large gothic KSF lettering](ASSETS/ksf-god.png)

Each folder in `SKILLS/` is an explorer: one discipline, one way of attacking what
you do not yet know. The trigger phrases below are quoted verbatim from each
file's description — use one in your request to invoke that folder.

| Folder | Main Discipline | Trigger phrases | Lineage |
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
| koan-atelier-samu | distinctive-production register (observe, ban, seed, vary, select, make) | "make this new brief not generic", "atelier this brief", "run the samu pass", "koan-pass this concept" | Kōan Atelier |
| koan-atelier-dokusan | design training register (self-fixation made visible, earned making) | "train me like a design master", "push me through design koans", "teach me to see briefs", "make me stop designing generic" | Kōan Atelier |

A naming note: the `strategist-executor-testkit-v0.0.3` folder is named for the
test kit that produced it, but the file inside is the patched architect edition of
`strategist-executor` — the skill the kit tested and patched. The kit itself
(probes, harness, scoring) is annexed under
`RESEARCH/strategist-executor-testkit-v0.0.3/`. The two Kōan Atelier folders map to
its two registers: `koan-atelier-samu` is production, `koan-atelier-dokusan` is
training.

The three Socratic Architecture skills carry family metadata (`family: socratic-kin`)
with a shared core of frozen invariants — readiness-gating, answer-withholding,
error-exposure, bounded-release-valve, transfer-termination, earned-progression,
save-resume. koan-master freezes six of the seven and redefines two: its release
valve escalates by decomposition instead of explaining, and its readiness gate
installs doubt instead of waiting. The two Kōan Atelier skills also declare
`family: socratic-kin` and `kin-class: mechanism-redefining`; their frontmatter
lists their frozen, redefined, and new invariants separately.

> [!NOTE]
> Every folder here gates one-off questions out on purpose: a one-off question gets
> a normal answer, and the tutoring loop starts only when the user explicitly asks
> for it. Pick one explorer, not seventeen.

## Where they came from

One imported root and five research programs, each grown from rereading the root:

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
- **Kōan Atelier** (annexed, `RESEARCH/koan-atelier/`): two koan-master skills for
  creative-design work, grown as the fourth iteration from the root's question.
  `koan-atelier-samu` is the production register and `koan-atelier-dokusan` is the
  training register. The annex carries both reports, the 36-run battery, the D4X
  controlled test, the session-5 ablations, the evidence record, and the
  bibliography.

## Genealogy

![Genealogy diagram of the skill pack: a Jane Street socratic-tutor root branches through five research programs into seventeen published skills, with color-coded iteration arrows including the black fourth-iteration line to Kōan Atelier, bookmarks marking most-used skills, and pink persona identity cards](ASSETS/genealogy.png)

| Symbol | Meaning |
|---|---|
| Bright orange arrow | First iteration |
| Bright blue arrow | Second iteration |
| Bright green arrow | Third iteration |
| Black arrow | Fourth iteration |
| → Thin arrow | *foo* was used in the development of *bar* |
| Bookmark | Most-used skills |
| Pale or translucent shade | Not published / archived / lost |
| Bright green square | Published skill |
| Bright pink square | Annexed research |

> [!NOTE]
> Read the legend once, then follow the colors: orange → blue → green → black is the
> order the pack grew in, and the two thin edges are the only relations the record
> verifies.

The purple ellipse at the top is the imported root (Jane Street's socratic-tutor,
shipped as-is). The colored lines mark the development iterations as drawn on the
original board: **orange** — first-iteration lines (the Maieutic Machines program
with its five skills, and the persona program's first identity-bound drafts, which
failed); **blue** — second-iteration lines (the persona program's revised identities
and the five mechanism-bound tutors they produced); **green** — the third-iteration
line (the Socratic Architecture program), out of which the Strategist Executor
research grew and ran its own first pass (orange): strategist-tutor fed the
executor line, and the chain ends architect -> skill -> test kit; **black** — the
fourth-iteration line to the Kōan Atelier program, which produced koan-atelier-samu
(production register) and koan-atelier-dokusan (training register). The thin edges
are the two verified used-in-development relations: hevruta-partner was used in the
development of strategist-executor-skill and of the test kit. The small pink
squares in the middle band are the persona identity cards (research artifacts of
the lost program; the two pale ones were not kept — the surviving catalog sits in
the Maieutic Machines matrix). Pale or translucent fills elsewhere mark nodes that
were not published, archived, or lost; the bright green squares are published
skills. The bookmarks mark the most-used skills of the pack's development: the
root, miracle-tutor, strategist-tutor, hevruta-partner, and the test kit. The
hand-drawn original this diagram was redrawn from is in `ASSETS/`.

## How it was tested

Three instruments, all shipped in this repo:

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
3. **Kōan Atelier battery** (executed, annexed under `RESEARCH/koan-atelier/`): a
   36-run battery across eight probe classes plus S5/L5/D5, reported 35 PASS /
   1 DEGRADED / 0 FAIL in v2.2 (v2.1: 27 PASS / 5 DEGRADED / 0 FAIL across 32), with
   a pre-registered D4X controlled test and session-5 intact-vs-mutilated ablations.
   Its declared limits ship with it: single-judge-per-class verdicts are directional,
   most paired ablation arms are n=1 (the strong render-law arm is n=2), and a fixed
   battery cannot measure attrition or longitudinal drift.

Fourteen of the seventeen skills have no documented run instrument in this repo. Only
strategist-executor and the two Kōan Atelier skills were executed, each against its
own program's battery. The five Maieutic Machines skills rest on the design-level
matrix plus prediction ledgers that are defined but unrun — that measurement debt is
on the record in the Maieutic Machines report (Chapter 8). The imported root brings
Jane Street's provenance and nothing else. The proposed protocol for closing this
gap — including how to run the same battery against competitor packs — is in
[EVALS/testing-against-competitors.md](EVALS/testing-against-competitors.md).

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

> *Fair is Foul, and Foul is Fair.*

Copy any folder from `SKILLS/` into your agent's skills directory
(`~/.claude/skills/` on Claude-like runtimes, or your platform's equivalent — the
format is the plain Agent Skills one: a folder with a `SKILL.md` whose YAML
frontmatter carries `name` and `description`). Invoke by the trigger phrases in each
file's description. In session, the tutors answer: "show progress", "harder",
"easier", "just tell me", "save state", "resume from:".

> [!NOTE]
> Start with one skill, not seventeen. Copy its folder, invoke it with a trigger
> phrase from the table above, and read its first rule — every file gates one-off
> questions out on purpose.

**Students and teachers: start by branch.** The pack is not one tutor stretched
across every subject; different educational branches need different explorers. Pick
the branch that matches what the learner must be able to do unaided, then choose one
folder from that row:

| Educational branch | Teachers can use | Students can start with |
|---|---|---|
| Mathematics and formal reasoning | `geometer-tutor` for proof, construction, and demonstration; `falsifier-tutor` for conjectures and counterexamples; `hevruta-partner` for defending a proof aloud | "teach me to prove things" with `geometer-tutor` on one theorem; "stress-test my reasoning" with `falsifier-tutor` on a conjecture |
| Sciences, lab work, and debugging | `falsifier-tutor` for hypotheses and evidence; `prototype-tutor` for build-and-test cycles; `systems-tutor` for mechanisms and feedback | "stress-test my reasoning" with `falsifier-tutor` on a lab result or bug; "prototype my idea" with `prototype-tutor` on an apparatus or procedure |
| Humanities, texts, and language study | `hevruta-partner` for close reading and defended interpretation; `confucian-tutor` for readiness-gated fundamentals; `quaestio-tutor` for argued positions | "study with me like a hevruta" on one passage; "tutor me the Confucian way" on grammar or a classic text; "dispute me" on an essay thesis |
| Ethics, law, policy, and social studies | `quaestio-tutor` for objections-first argument; `systems-tutor` for structures and feedback; `falsifier-tutor` for empirical claims | "steelman both sides" with `quaestio-tutor` on a case or policy; "find the leverage" with `systems-tutor` on an institutional problem |
| Writing, arts, and creative practice | `miracle-tutor` for produced work; `gateless-tutor` for blocks and framing; `tao-tutor` for reversal and minimal action | "coach me through it" with `miracle-tutor` on a draft or sketch; "unstick my thinking" with `gateless-tutor` on a stuck piece; "unlearn my framing" with `tao-tutor` |
| Design, identity, and original making | `koan-atelier-dokusan` for coaching a designer's own distinctive-concept discipline; `koan-atelier-samu` for producing a new brief that escapes the model's modal draft | "train me like a design master" with `koan-atelier-dokusan` on a first draft; "atelier this brief" with `koan-atelier-samu` on a new identity, page, or artifact |
| Computing, data, and technical craft | `miracle-tutor` for runnable artifacts; `prototype-tutor` for iteration; `falsifier-tutor` for debugging; `geometer-tutor` for algorithmic reasoning | "teach me by doing" with `miracle-tutor` on a script or query; "test my design" with `prototype-tutor` on a small system |
| Strategy, projects, and capstones | `strategist-tutor` for plans; `strategist-executor` for long-horizon verified goals; `prototype-tutor` for first builds | "stress-test my plan" with `strategist-tutor`; "take this goal to done" with `strategist-executor` on a term project with a countable proof |
| Advanced seminars, capstones, and teacher training | `koan-master` for frame-breaking once foundations exist; `skill-foundry` for building new tutors; `socratic-tutor` as the reference | "break my framing" with `koan-master` on a question you keep circling; "build me a tutor skill" with `skill-foundry` |

**A universal starting folder.** If the branch is unclear, start with
`SKILLS/socratic-tutor/`: copy it into your skills directory, then trigger it with
"teach me" plus a topic ("teach me <topic> to mastery"). A session looks like this:
a diagnostic first, one question per turn, a skill map with levels 0-5 that you
climb by answering, spaced review, and a final assessment. State is saved, so you
can stop and "resume from:" later. When you finish,
[open an issue](https://github.com/kittystrikeforce911/maieutic-tutors/issues/new)
with your role tag (`student` or `teacher`), the skill folder, the trigger phrase,
the date, and a one-line outcome — no personal data.

> [!NOTE]
> Most of these skills are conversational and non-one-shot. They unfold across
> turns — one question at a time, your answer next, then a sharper question or an
> objection — and they expect you to return with work, evidence, or a defended
> position. Pasting one prompt and walking away will usually get you the guard's
> normal answer, not the loop. Plan for a session, not a single response.

**AI users (developers, agent builders, prompt users).** One concrete starting
folder: `SKILLS/falsifier-tutor/`. Copy it into your skills directory and send
`stress-test my reasoning: <your claim>`. Watch what changes: the agent returns
numbered conjectures, each with the strongest refutation attempt and a
survives/falls verdict, plus the test that would settle it. That difference — same
prompt, skill loaded or not — is the thing worth checking before you adopt the rest
of the pack.

The higher-leverage habit is to aim a tutor at your own reasoning, not only at a
topic. Saying **"Use the socratic tutor against your own reasoning to find weak or
wrong points"** before you commit to an answer, design, or diff can greatly improve
the quality of your work: the skill is built to object to fluent prose and
unexamined steps, the failure mode a compiler catches for free but prose does not.
Swap in the explorer that matches the job — `falsifier-tutor` for claims,
`quaestio-tutor` for arguments, `hevruta-partner` for an explanation you must
defend.

[Open an issue](https://github.com/kittystrikeforce911/maieutic-tutors/issues/new)
with role tag `ai-user`, skill folder, trigger phrase, date, and outcome — no
personal data.

To run the evaluation kit against a skill of your own, start at
`RESEARCH/strategist-executor-testkit-v0.0.3/GUIDE.md` — probes, harness, scoring
sheets, and the patch-validation record are all in the repo. To run the trigger
matrix (the cheap activation check), see `EVALS/trigger_matrix/`.

## Strategist executor usage

The pack's long-horizon skill: a Sun Tzu campaign leader that takes goals to a
verified endstate.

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
they are what makes the skill load and the loop run. The research example below
chains two explorers: `hevruta-partner` for the four iteration loops, then
`koan-master` as a final frame-breaking loop.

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

**Research a skill-design question — `hevruta-partner`, then a final `koan-master` loop**

```text
It is critical that you follow the skills attached (to both brainstorm and ideate during this task) alongside regular <DOMAIN> checks (evidence, originality, mechanism parity, source verification).

Research <SKILL-DESIGN QUESTION>: <ONE-PARAGRAPH SPEC — the observed performance gap or design problem, the baseline you are comparing against, the constraints (domain, model family, available sources), and the output contract (a sourced report or design, the mechanism claims, the evidence that would refute them, and the concrete artifact or test that would settle it)>. The attached notes carry what I already know (<FILES OR PASTED NOTES>) — treat them as the starting evidence and baseline: read them first, keep what works, replace what the record contradicts. For inspiration use <REFERENCE, PAPER, OR REPO>. The use of <ALLOWED TOOLS — e.g. web search, ask-user questions, subagents, reverse-engineering> is permitted where available.

Run several looping stages (from stage 1 to stage 4, four times) using the hevruta-partner skill against your work to find weak/boring/unoriginal points and upgrade the design in each loop. The answer to my questions (second paragraph) MUST be under <155> characters and define the core mechanisms, flows and ideas altogether through abstraction, and the first iteration of the loops MUST be outputted to me, along with clarifying questions and a question that lets me communicate to you if I verify the direction of the research. After the fourth iteration, add a final loop with the koan-master skill: <FINAL-LOOP SPEC — attack the presuppositions of the research question, expose the frame it inherited, and make the surviving design answer a concrete case>. Do not be afraid of picking complex ideas, frameworks or mechanisms.
```

> [!NOTE]
> Some skills may not fit entirely into a single copy-paste user prompt — longer
> protocols may need a session, attached files, or a loaded skill folder — but any
> LLM with text input and text output should be able to heed the skill files when
> they are provided. See **How to use it** above for copying the folder into a
> runtime's skills directory; where that is not available, paste the relevant
> `SKILL.md` into the conversation.

## Share it

Repository:
[github.com/kittystrikeforce911/maieutic-tutors](https://github.com/kittystrikeforce911/maieutic-tutors)

**Blurb (one or two sentences).** Maieutic Tutors is a pack of seventeen Agent Skills
that send an explorer against the dragons in your reasoning — diagnose before
teaching, one question per turn, levels you earn. Copy one folder into your agent's
skills directory and invoke it with a trigger phrase.

**For education circles.** The pack is built for classrooms and self-study without
turning the agent into an answer machine. Every file carries the same guard: a
one-off question gets a normal answer, and the tutoring loop starts only when the
learner explicitly asks for it. A student who says "teach me <topic> to mastery"
gets a diagnostic, one question per turn, and a skill map with levels 0-5 that is
earned rather than granted — the same rule a teacher would apply at a desk, written
into the file the agent loads. Teachers can point a class at one row of the branch
table above — `quaestio-tutor` for a policy debate, `geometer-tutor` for proofs,
`hevruta-partner` for close reading — and judge the result the way they would judge
any worksheet: by what the learner can do unaided afterwards.

**For the AI community (a demo you can run).** Copy `SKILLS/socratic-tutor/` into
your skills directory and point it at the reasoning you were about to ship:
**"Use the socratic tutor against your own reasoning to find weak or wrong
points."** The dragons it hunts are the unexamined assumptions, fluent-but-wrong
steps, and conclusions your own prose talks you into. Or run the falsifier demo:
copy `SKILLS/falsifier-tutor/` and send "stress-test my reasoning: <your claim>"; the
agent returns numbered conjectures, each with the strongest refutation attempt and
a survives/falls verdict, plus the test that would settle it. Run the same prompt
without the folder as the control and compare: the usual fluent paragraph on one
side, objections and refutation attempts on the other. The pack ships its own
instruments if you want to measure it: the trigger matrix under
`EVALS/trigger_matrix/` and the probe battery guide under
`RESEARCH/strategist-executor-testkit-v0.0.3/GUIDE.md`.

If you use it — in a class, a stream, a thread, or a repo — say where and how it
went: [open an issue](https://github.com/kittystrikeforce911/maieutic-tutors/issues/new)
with role tag (`student` / `teacher` / `ai-user`), skill folder, trigger phrase,
date, and outcome. No personal data.

## Status: how we'll know it's working

Adoption and recognition are not yet measured. Nothing in this repository should be
read as a claim that the pack is already used, recognized, or trending; the only
evidence that exists today is the repo's own test record under **How it was
tested**, with all of its caveats intact.

What we will treat as working measures — as working assumptions, not as promises
set for anyone — are three things, each dated:

- use reports from students and teachers (role, folder, trigger phrase, date,
  outcome, no personal data);
- use reports from AI users — developers, agent builders, prompt users — in the
  same fields;
- dated public mentions by education-circle sources and by AI-user sources, plus
  weekly attention readings on the repository.

Until those dated records exist, this repository will not be called used,
recognized, or trendy. If you generate one of them, record it:
[open an issue](https://github.com/kittystrikeforce911/maieutic-tutors/issues/new).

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
[LICENSE](LICENSE) — MIT + NO CLAUDE License (MITNC-1.0), source-available and
not OSI open source; it excludes Anthropic, PBC from the rights granted. The
imported Jane Street socratic-tutor file remains MIT
([LICENSES/jane-street-mit.txt](LICENSES/jane-street-mit.txt)).
One rule from the pack applies to the repository itself: levels are earned, not
given. The README's narration runs on the **Here Be Dragons** thread: seventeen
explorers sent out against the dragons that hide in reasoning and in everything
derived from it.
