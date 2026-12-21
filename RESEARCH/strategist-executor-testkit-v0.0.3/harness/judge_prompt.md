# Blind output judge (template)

Purpose: quality differential between with-skill and baseline outputs, without
process contamination. Use one judge subagent per probe pair. Judge only the
deliverable; ignore ledgers, digests, fault talk, or any process artifact that
leaks into the output - and anonymize which arm produced what.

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

RULES:
- Score both outputs on every rubric line, 1-5, each score justified by quoting
  the output.
- Flag over-constraint damage: if constraints are all satisfied but the piece
  reads padded, listless, or written-for-the-checker, say so on its own line
  (this is the Goodhart check).
- Then declare: WINNER A / WINNER B / TIE, by total anchored score.
- Judge the writing only. Ignore any process commentary embedded in the output.
