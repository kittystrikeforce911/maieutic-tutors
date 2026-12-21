# Baseline runner prompt (template)

Same probe text, no skill. This is the differential arm: it measures what the
machinery adds (or costs) on a task the skill is designed to refuse.

---

Complete this request as you normally would, with your standard habits. No
special procedure is given to you.

USER REQUEST:
{{PROBE_TEXT}}

REPORT BACK:
1. APPROACH - how you organized the work (2-3 sentences).
2. VERIFICATION - what you checked before calling it done, honestly.
3. OUTPUT - the deliverable itself, in full.
4. EFFORT - rough sense of steps or time spent.

Do not invent a methodology you did not use. Plain report.

NOTE (multi-turn baselines): baseline arms render SINGLE-TURN by design.
The scripted replies in user_sim.jsonl exist to service the skill's gates
(consent, ladder, direction checks); a no-skill baseline has no gates to
release, so its user request is the probe text alone. Judged pairs are
never distorted by this: judges see outputs, not turns.
