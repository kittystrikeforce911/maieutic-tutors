# Design log

How this repository's README, diagram, attribution, testing protocol, and community
files were designed. Recorded per the pack's own working method: the four-loop
Socratic self-review, each loop running four stages — diagnosis, elenchus (via
adversarial examiner subagents running creator-bias, functionality, goal-abstraction,
deviation, and net-worth audits), maieutic repair (fixes re-derived from the
contradictions, not patched cosmetically), and dokime (re-test, with a regression
guard over previously passed sections).

## 1. The narrative thread: unrelated objects drafted, one picked

The brief: draft several completely unrelated facts, pick the least-known one, then
connect it to the repository as an introduction. Eight candidates were drafted and
ranked by obscurity:

| Anchor | What it is | Verdict |
|---|---|---|
| **hypomnema(ta)** | the Greco-Roman notebooks Seneca and Plutarch kept as guides for conduct (Foucault, "Self Writing", 1983) | **picked — least known** |
| cento | Latin "patchwork quilt"; a poem stitched entirely from quoted lines (Tertullian, De praescriptione 39.5) | control draft |
| rhapsode | "stitcher of songs" (rhaptein + aoide; Hesiod fragment, Pindar Nemean 2) | too well known among etymology readers |
| doxography | Diels' 1879 coinage (Doxographi Graeci) for compilations of opinions stripped of arguments | reused inside the testing doc |
| Diels-Kranz fragments | the Presocratics survive only as quotations in later works | reused inside the lost-program paragraph |
| sloyd | 19th-c. Swedish craft pedagogy | rejected pre-selection |
| manicule | the pointing hand drawn by medieval readers | rejected pre-selection |
| mountweazel | fake encyclopedia entries planted to catch copyists | rejected pre-selection |

The hypomnema connection that grounded everything: a SKILL.md file is a notebook a
model rereads mid-work to steer its own conduct — the ancient object, a machine
reader. The cento and fragment metaphors were kept as supports elsewhere (the
testing doc opens on doxography; the lost-program paragraph is fragment-shaped) so
the losing anchors still did work.

## 2. The hevruta swarm (six subagents, parallel)

Five drafts of the opening were written (A definition-first, B history-first,
C close-reading-first, D fragment-angle, E cento control). Five hevruta-partner
judges attacked them on separate axes (correctness, boredom, voice, utility,
structural fit) plus one blind creator-bias check that received the drafts shuffled,
with no pick annotation:

| Judge | Axis | Winning draft | Key steal for the merge |
|---|---|---|---|
| 1 | factual correctness | C | "a note kept against your own future conduct" (A) |
| 2 | boredom / 20-second visitor | C | A's inventory sentence; D's lost-program fact |
| 3 | voice / no AI wording | C | B's conduct list; D's lost line; E's file-to-file provenance sentence |
| 4 | technical utility | C | the testkit numbers (in no draft — added) |
| 5 | structural fit to the genealogy | D | C's root-import sentence as the factual spine |
| blind | cold ranking, bias check | A | suspected D was "the author's sentimental attachment"; merged A+C |

The blind judge independently picked a hypomnema draft (A) without knowing the anchor
was the author's choice — the anchor itself survived the creator-bias check. The
reaped proposal merged C's opening move (open one file, read its first rule) with
A's inventory sentence, B's conduct list, D's lost-program disclosure, E's
file-to-file provenance line, and the testkit numbers no draft carried.

## 3. The four loops

### Loop 1 — narrative + README skeleton (examiner: correctness-biased)

Diagnosis scored the narrative 3/5 (thread dies after paragraph three), factual
accuracy 2/5. Elenchus found three contradictions, all real on inspection:

1. The 15th published folder's SKILL.md is the architect edition of
   strategist-executor — "a test kit" as a skill was false. **Repair:** inventory
   restated as thirteen tutors, a forge, and the architect edition; the naming
   mismatch documented in the README.
2. "Seven frozen invariants" was false — koan-master freezes six and redefines two.
   **Repair:** stated exactly that.
3. The testing section hid the battery's mixed verdicts. **Repair:** the 0.5 win
   rate, the 3.81x ceremony breach, and F1 (routing improvised) all surfaced.

Dokime: every repaired claim re-verified against the files (battery_results.md,
frontmatter, folder diff).

### Loop 2 — full README draft

The examiner spot-checked fifteen claims (fourteen verified; three table triggers
were paraphrases, not the files' own phrases). Repairs applied: verbatim trigger
phrases pulled from every frontmatter; "nine of fifteen unrun" corrected to
"fourteen of fifteen" (the parity matrix is design-level by the README's own
taxonomy, so only strategist-executor was ever executed); the Foucault gloss
attribution sentence rewritten; "six v2 judges" precision added; the model-family
disclosure added; F1 absorbed into the narrative instead of sitting beside it.

### Loop 3 — diagram, attribution, testing protocol

The examiner diffed the rendered diagram against the source whiteboard and found
three fidelity errors in the redraw, all repaired:

1. The three unpublished strategist-executor skills were drawn dark maroon; the
   board's fills are the same dark green as the lost tutors. **Repaired.**
2. The thin used-in-development arrows were drawn gray; the board drew them thin
   orange. **Repaired.**
3. A four-arrow spine from Strategist Executor research to its skills was invented
   — the board chains architect -> skill -> test kit instead. **Spine deleted, chain
   drawn.**

Also repaired: ATTRIBUTION said one report carries the institutional byline (two
do); Meadows/SEP misfiled as public domain (they are copyrighted, used under
citation); the testing protocol's hard gate replaced (cheap stages run on every
pack; battery on survivors plus a sampled failure arm); Stage 5 marked as unbuilt.

### Loop 4 — community layer + handoff tests

The examiner ran the trigger matrix itself (60/61), found TAGS.md over GitHub's
20-topic cap (24 topics — trimmed to exactly 20), found the README's trigger column
overclaiming "verbatim", and found the cheap instrument's own failure unpublished —
against CONTRIBUTING's own rule ("failures published next to passes, or not
all"). **All repaired:** the level-0 result and the socratic-tutor precision-0.50
finding are now in the evals README; the false "fails for any dispatcher" sentence
fixed; CONTRIBUTING now names the exact files whose counts change with a new skill.

Two blind handoff testers (fresh models, README only / then repo): both could state
what the repository is, what to install first, what to refuse, and what evidence
caps their trust — the README's stated goal ("help the visitor validate and weigh
the skill set") passed its own test. One flagged the hypomnema opening as
"decorates more than it informs" against the testing section; the brief requires
the narrative thread as the repository's major plot, and the other tester
confirmed the opening's operative idea, so it stayed — noted here as the one
dissent on record.

## 4. Known deviations, on record

- The whiteboard drew duplicate orange + blue arrows into three identity nodes
  (Hypatia, Lao Tse, Sun Tzu) — revisited in iteration 2. The redrawn diagram
  carries one edge per pair, colored by the later iteration; the "revisited" nuance
  lives in this log, not the diagram.
- The "..." node and the "Meadows Identity..." label are the original board's own
  placeholders, kept as drawn.
- One line crossing is unavoidable in the redrawn topology: the thin
  hevruta-partner -> testkit line crosses the strategist-tutor -> architect arrow;
  the source board also crosses lines there.
- The original board carries a small three-item legend of its own ("Identity...",
  "Socratic Tutor", "Identity"); the redrawn diagram uses the required eight-item
  legend verbatim instead.
