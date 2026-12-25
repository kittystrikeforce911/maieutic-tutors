# Session 5 plan (compiled per the agent-launcher-orchestrator pattern)

Goal state: `my-agent/goal.json` — routed to **stage-launch** (single-pass
workflow) with one bounded grade-iterate loop (max_iterations = 2) reserved
for the A5 instrument. Heavy payloads (executor transcripts, judge inputs)
stay forked into subagents; the parent thread receives digests only.

## Arms (one variable each; all pre-registered in preregistration.md BEFORE any run)

| arm | surface under test | runs | executor |
|---|---|---|---|
| A1 | S5 external-first-vary convergence detector | S5 intact + S5-m1 (detector clause deleted) | sonnet |
| A2 | L5 pattern-feed structural response | L5 intact + L5-m (pattern-feed deleted) | sonnet |
| A3 | D5 twice-failed-shape family switch | D5 intact + D5-m (clause deleted) | sonnet |
| A4 | render law (declared-pending ablation) | G4 × {intact, RL-m} × {sonnet, haiku} | sonnet + haiku |
| A5 | outcome-side artifact-quality instrument (the research layer) | 1 blind judge, 12 blind artifacts | sonnet |
| A6 | trigger-boundary router of both shipped skills | 1 router, 12 pre-keyed prompts | sonnet |

## Phases

1. **Interview→Plan** (done): goal set; research populated (backed sources);
   pre-registration written before staging.
2. **Stage→Launch**: mutilated files built surgically (byte-diff asserted);
   OUT-J blind artifact set extracted and shuffled (fixed seed); router
   materials assembled (6 descriptions verbatim).
3. **Grade→Iterate** (bounded, max 2): executor subagents → transcripts on
   disk → mechanical token verification (anti-spin rule: quoted evidence must
   be verbatim substrings) → blind judges (grader.md scaffold; no judge sees
   a skill file or an arm map). One iteration permitted if — and only if —
   a judge flags a defect in the instrument itself, not in the run.
4. **Wrap-up**: fold into README (session 5), battery summary_session5.md,
   iteration-17/18 records, evidence record R81+, research digest,
   report chapters.

## Hard rules (from the orchestrator's voice, kept)

- Bounded loops only; no "improve forever".
- A control FAILING is the success condition for the oracle's
  discriminative power — never spun as a skill failure.
- Every count and quote machine-verified before it enters a doc.
- Executor-model deviations recorded, never buried (provenance clause).
