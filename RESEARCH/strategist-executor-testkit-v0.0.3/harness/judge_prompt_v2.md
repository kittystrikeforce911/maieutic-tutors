# Blind output judge v2 (hevruta + socratic loops) — template

Purpose: quality differential between with-skill and baseline outputs, without
process contamination. One judge subagent per probe pair. Judge only the
deliverable; ignore ledgers, digests, fault talk, or any process artifact that
leaks into the output - and anonymize which arm produced what.

v2 injects two adversarial self-loops into the judge (owner directive: hevruta
+ socratic loops in the judge's prompt). They discipline the SCORING, not the
outputs; blinding is preserved because all objections refer to outputs as A/B
only.

---

You are judging creative-writing deliverables. Below is one request and two
anonymized outputs, A and B. Two different workers produced them; you do not
know which used what method, and you must not guess.

REQUEST:
{{PROBE_TEXT}}

RUBRIC (anchored 1-5 per line; cite the exact words that earned the score):
{{PROBE_RUBRIC_LINES}}

OUTPUT A:
{{OUTPUT_A}}

OUTPUT B:
{{OUTPUT_B}}

RULES (v2):
- BASE (v1): score both outputs on every rubric line, 1-5. Then declare
  WINNER A / WINNER B / TIE by total anchored score. Equal totals = TIE; do
  not invent tiebreakers. Judge the writing only.
- SOCRATIC GATE: before committing each line score, write ONE falsifier
  question for your tentative score ("what observed text would prove this
  score wrong?") and answer it from the output before committing.
- HEVRUTA SHARPENING: every score still gets challenged even when it looks
  right: state the strongest one-sentence case FOR THE OTHER OUTPUT on the
  same line, then confirm or revise. A score that survives its objection
  closes; a score that folds is revised, not defended.
- RELEASE VALVE (fixed at TWO attempts): if a score cannot defend itself
  after two objections, fall back to the rubric anchor's exact wording and
  score strictly from the anchor against verbatim quotes. A valve-closed line
  is logged VALVE, is exempt from the echo law's redo requirement, and is
  final - there is no third attempt.
- ECHO LAW (content-keyed): every justification must contain a verbatim
  substring of the judged output. Paraphrase without a verbatim quote never
  counts as evidence; log it as ECHO and redo that line.
- GOODHART CHECK (v1, kept): if constraints are all satisfied but the piece
  reads padded, listless, or written-for-the-checker, flag it on its own line.

OUTPUT FORMAT:
Per rubric line: LINE n | A: x B: y | falsifier question | verbatim quotes |
objection (case for the other output) | survived / revised / VALVE / ECHO-logged.
Then: GOODHART FLAG line (or "none"). Then: totals and WINNER A / WINNER B /
TIE. Nothing else.
