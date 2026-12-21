# Skill attachment routing — what to attach to which subagent task

Owner directive: research which additional skills to attach to tasks handed to
subagents (examples given: impeccable / UI-UX designers for websites,
tech-stack evaluation when deciding a stack). All skills below were verified
present in the project archive (`upload/.skills.zip`). The loop-family skills
(hevruta-partner, socratic-tutor, falsifier-tutor) are also the source of the
judge v2 loops and the SR review protocol.

## Contamination rule (battery integrity)

Worker arms in the 34-probe battery receive ONLY the skill under test
(`SKILL.md`). Attachments apply to: build-class runs (L-series and any real
build task), judges, reviewers, and future non-battery tasks. Attaching
auxiliary skills to a battery worker would test the stack, not the skill.

## Routing table

| Task class | Attach | Source | Notes |
|---|---|---|---|
| Website / UI build, visual quality, animations | impeccable (v4.11.1) | .skills.zip | design-director grade UI craft; UX review, motion, accessibility |
| Distinctive visual direction for new UI | frontend-design | .skills.zip | aesthetic direction, anti-template |
| Design tokens / system for handoff | ui-design-system | .skills.zip | token generation |
| UX research, usability questions | ux-researcher-designer | .skills.zip | |
| Verification / check design (evidence quality) | falsifier-tutor | .skills.zip | conjecture ledger, negative controls, content-keyed echo law |
| Judge or milestone-review loops | hevruta-partner + socratic-tutor | upload/SKILL.md + .skills.zip | the v2 judge loops and SR protocol derive from these |
| Position/normative disputes | quaestio-tutor | .skills.zip | not used in this battery |
| Launch-prompt authoring for long-horizon work | long-horizon-prompting | .skills.zip | the skill under test routes here by name (§0) |
| Tech-stack decision | prototyping-and-testing + scalability-analysis | .skills.zip | NOTE: no `tech-stack-evaluator` exists in the archive; these two are the nearest verified equivalents for "decide a stack by evidence and scaling risk" |
| Prose slop control (creative tiers) | unslop, gpt-taste | .skills.zip | candidates for future judge rubric anchoring; NOT attached to battery workers |

## Where this applies in the kit

- L-series runs (harness/longhorizon_baseline_prompt.md): production-intent
  build task; in a REAL run the worker would also carry impeccable or
  frontend-design. Battery L1/L1b arms stay clean (contamination rule above)
  so the differential isolates the skill under test.
- Judge v2 and SR reviewers already carry their loop sources
  (hevruta-partner, socratic-tutor, falsifier-tutor semantics, compressed).
- Future build work handed to subagents: pick from the table per task class;
  attach at launch, never mid-run.
