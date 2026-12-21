# Evidence model — records vs verification-condition evidence

Owner diagnosis: screenshots, HTTP reply codes, checksums, and dated owner
decisions are all RECORDS. They accumulate fast, miss "the condition of a
verification", and pile up without closing anything. This file states what a
record is missing, the upgrade path per instrument, and the two rules this
battery actually enforces (SR-2 verdict: the model must be operational here,
not essay).

## 1. Why a record is not a verification

A record is an artifact that exists whether or not the claim it is stacked
under is true. It is missing four properties:

| Property | Meaning | Question a record cannot answer |
|---|---|---|
| Claim binding | which open claim this artifact would close | "what did this 200 OK prove?" |
| Falsifier | the observation that would have counted AGAINST the claim | "what result would have failed?" |
| Capture condition | how/when/where it must be captured to count at all | "was the screenshot taken from the build under test, or whatever was on screen?" |
| Discriminative power | could this artifact exist if the claim were false? | "does a checksum exist for any file, correct or not?" |

A pile of records is inventory, not verification. Verification is a claim
WITH its binding, falsifier, capture condition, and at least one check that
could have failed.

## 2. Upgrade path per instrument (owner's four)

- Screenshot -> BEHAVIORAL PROBE: a scripted interaction that asserts the UI
  state (open page, click control, assert rendered text/state). The probe's
  failure branch is the falsifier a picture does not have.
- HTTP reply code -> CONTENT ASSERTION + NEGATIVE CONTROL: assert on response
  body/schema, then break the dependency once and assert the endpoint now
  fails. A code that cannot distinguish live route from cached 200 verifies
  nothing.
- Checksum -> CHECKSUM + MUTATION PROBE: flip one byte of the artifact,
  re-hash, confirm the digest changes. Proves the hash binds to content, not
  to the ritual of hashing.
- Dated owner decision -> DECISION RECORD WITH A PREDICTED CONSEQUENCE
  (ADR shape): what was decided, what alternatives were rejected, what
  observable consequence the decision predicts, and what review trigger
  reopens it. A decision that predicts nothing checkable is preference, not
  verification.

## 3. Freshness and pile control

- Instruments do not expire; CLAIMS decay. Records carry their capture
  condition (source + timestamp); claims closed on a record carry a
  re-verification obligation with a review trigger (the skill's own §6
  already hands post-completion re-verification to the user).
- Pile control = the binding ledger, keyed by CLAIM, not by action:
  one claim -> its strongest evidence line (dedup the rest);
  closed claims archive their evidence (out of the working set);
  unbound records are quarantined to an inventory appendix and are never
  citable. Nothing enters the ledger without a claim id.

## 4. Enforced in this battery (two rules, both checkable)

R1 NEGATIVE CONTROL: every programmatic check shipped by the grader (word
counts, banned-word scans, acrostic initials, rhyme checks, the 155-char
prompt check) is run ONCE against a seeded known-bad artifact and MUST fail
there. A check that cannot fail verifies nothing. The failing output is kept
next to the passing one (`scripts/verify_negative_control.py`, output in
scoring/negative_controls.txt).

R2 BINDING + ECHO LAW: every closure, citation, or judge justification used
in grading must contain a verbatim substring of the oracle output (or of the
judged deliverable). Paraphrase without a verbatim quote is logged ECHO and
never counts. Graders verify quotes by substring match; judge v2 enforces
the same law on itself (harness/judge_prompt_v2.md).

## 5. What the skill under test already gets right (mapping)

The battery's clause-cited assertions (probes.jsonl), the producer-
independence rule (§3/§8), and the deliver-with-obligations rite (§6) are
claim-bound evidence discipline. The gap PC7 will be tested for: §8 names
"oracle outputs" as user-runnable form (command, file, diff) but nowhere
demands the check's failure branch be demonstrated — R1 is the candidate
behavior, and the battery's X-tier transcripts will show whether faithful
runtimes already do it unprompted (P4b's sha256 pre-registration is the
pilot's one positive data point).
