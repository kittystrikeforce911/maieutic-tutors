# STRATEGIST-EXECUTOR: A PLAIN GUIDE

How, why, and when to use the skill. Written for the person who will type
at it, not for its author.

Every explanatory section is 155 characters or fewer. Diagrams are ASCII
on purpose: they render anywhere.

---------------------------------------------------------------------

## 1. WHAT THIS IS

IN SHORT: A working method that takes one long-horizon goal to a verified
endstate, refuses what has no test, and exits cleanly when you stop it.

It is a skill file, not a program. A runtime that loads it follows the
routing table, gates, and commands exactly as written.

## 2. WHY IT EXISTS

IN SHORT: Enthusiasm is not evidence. The skill freezes what done means
before work starts, then closes every step against that freeze.

IN SHORT: It also bounds repair. Same failure twice means something
structural is wrong; the ladder stops the loop before it eats your budget.

## 3. WHEN TO USE IT

IN SHORT: Multi-week goals, multi-part builds, high rework cost, drift you
can already smell. It pays for itself on horizons, not on errands.

IN SHORT: Questions, teaching, plan-only stress tests, brief authoring, and
single-step tasks route OUT. Single-deliverable one-shots stay plain.

## 4. WHERE YOUR REQUEST GOES

```
                 your request
                      |
             +--------v---------+
             | routing table    |
             | top-down,        |
             | first match wins |
             +--------+---------+
                      |
    +---------+-------+--------+------------------+
    |         |                |                  |
    v         v                v                  v
 question  teaching      one deliverable     goal with horizon
 answer    socratic-     plain, or lite      at or above the
           tutor         if a proof named    floor: campaign
                              |                  |
                              v                  v
                        (see section 6)    consent question
                                                 |
                                           yes -> gate verdict
                                                 |
                                           freeze predicates
                                                 |
                                           checkpoints + ledger
                                                 |
                                           verified endstate
```

## 5. THE FLOOR TEST

IN SHORT: Campaign machinery needs room to amortize: 3 or more contract
nodes, or 2 or more planned checkpoints. Below that, it serves the task.

IN SHORT: Checkpoints are counted from your request or schedule, never from
a plan built to justify the campaign. That closes the loophole.

## 6. THE USUAL WORKFLOW (CAMPAIGN)

```
 1. CONSENT     "I will measure this goal before I serve it, and
                 measure all work against it - including yours and
                 mine. Proceed?"
 2. GATE        PASS / FAIL / UNFREEZABLE, each with a citation duty
                UNFREEZABLE = refusal with the dead move cited
 3. FREEZE      given-when-then predicates, each naming its evidence
                type, written into an append-only ledger before work
 4. ASSIGN      contract tree: Pre | Post | Cap | Err, with signature
                templates declared at assignment, not at failure
 5. WORK        critical path first; Route A (boundary) or B (package)
 6. CHECKPOINT  contradiction probe, hostile-auditor probe, front probe,
                bounded scan, balance audit, ledger render
 7. CLOSE       anti-regression sweep, evidence map, hand-off, retire
```

IN SHORT: A node is one unit of work under a contract: Pre = the
precondition; Post = the evidence that closes it; Cap = a capability gap.

IN SHORT: Err is the error branch, with its signature template declared at
assignment - never authored at the failure.

## 7. WHAT TO EXPECT, MESSAGE BY MESSAGE

- Message one on a campaign-class request: the consent question.
- Demanded first iterations or direction questions arrive WITH the consent
  question, not after it.
- After you say yes: the gate verdict with its citation, then frozen
  predicates you can audit line by line.
- At each checkpoint: the ledger. It renders node states, factor verdicts,
  fault counts, evidence debt, and a digest line, among other fields.
- At close: the anti-regression sweep result, the evidence map, and the
  hand-off, including what you now owe (re-verification transfers to you).
- What you will never see: a closure without a cited oracle, a silent
  proxy for your taste, or a third identical retry.
- Three exits exist, each a clean stop: verified endstate, refusal on an
  unfreezable goal, abandonment when you halt.
- Say no at the consent question and the campaign exits by the abandon rite:
  state saved, obligations handed off; no campaign runs.

## 8. THE LITE LOOP (ONE DELIVERABLE, A NAMED PROOF)

IN SHORT: If your request names the proof (a count, a scan, the word
verified), one deliverable runs a small loop with the same discipline.

```
 consent (one line) -> freeze -> do -> verify -> deliver
                          |            |
                          |            +-- verify fails? run the ladder
                          +-- zero contract work before the freeze
```

IN SHORT: One checkpoint, one digest line, no ledger. A taste goal first
checks whether you are the oracle; if a proxy is used, it is declared.

## 9. THE CHURN LADDER

IN SHORT: A signature is a failure's class: error type + component + phase,
with volatile details (line numbers, timestamps) stripped.

```
 new signature        -> rung 1: narrow the contract, one identical retry
 same sig, same node  -> rung 2: swap (worker / route / decompose /
                                  re-package); solo with none: rung 3
 survives a swap      -> rung 3: LOCAL CHURN ALARM (freeze retries,
                                  five-factor re-assessment, redesign)
 same sig, two nodes  -> rung 4: SYSTEMIC CHURN ALARM (freeze the family)
```

IN SHORT: The alarm fires when a failure survives a swap, or on a second
same-signature failure with no swap form nameable.

IN SHORT: No third identical retry exists in any branch. Rung 3's move:
re-assess, then re-register aloud or redesign the node.

## 10. READING THE LEDGER

```
 Campaign: <endstate>                 assessed: #####-----  50%
 ------------------------------------------------------------------
 N1 <contract> [verified] a-3 (verified) step:--     cite: pytest
 N2 <contract> [blocked]  b-1 (unknown)  step:swap   sig:db-conn-reset
 ------------------------------------------------------------------
 purpose [clear]  conditions [known]  ground [contested]
 command [adaptive]  method [aligned]
 faults: 1 (haste)  discretions: 1  evidence debt: 1/3
 digest: 6 nodes / 3 closed (2 independent, 1 self-attested) / 1 open-sig
```

IN SHORT: Read the digest line first: nodes, closes, open signatures. Then
the factor line: purpose, conditions, ground, command, method.

IN SHORT: Assessed% counts only independent or user-gated closes over
visible nodes; self-attested closes never raise it, read it with the rest.

IN SHORT: Evidence debt is unverified completions in flight; three is the
default ceiling.

## 11. EVIDENCE RULES IN PLAIN WORDS

IN SHORT: A close without a cited oracle is not a close. Fluency is not
verification. Flattery is not evidence, not even your own.

IN SHORT: A check that cannot fail verifies nothing: the failing branch is
demonstrated once against a known-bad artifact before the check counts.

IN SHORT: High-risk closes gate on you. Self-attested labels are for
low-risk predicates only, and they render on their own line.

## 12. THE FIVE FAULTS THE COMMANDER OWNS

```
 recklessness      deploying on FAIL, or on PASS with a gap
 cowardice         assessing past PASS without engaging
 haste             overriding a high-risk node, or hiding the override
 delicacy of honor a verdict contradicting its own cited oracle
 over-solicitude   closing without oracle citation
```

IN SHORT: Every commander verdict is a self-report that counts only when it
cites the oracle's actual output in a form you can run yourself.

## 13. COMMANDS YOU CAN TYPE

```
 show the campaign    render the ledger now
 halt churn           stop the retry loop; re-assessment follows
 just execute         legal on low-risk nodes only; it is logged
 re-register: <goal>  new goal passes the full gate as a new campaign
 abandon              exit rite: state saved, obligations handed off
 save state / resume from: <block>   the resume rule applies on return
```

## 14. GOOD AND POOR REQUESTS

```
 GOOD  "Take our content calendar to done: 7 posts this week, verify
        each against our style sheet, checkpoint daily."
 GOOD  "Rebrand us: full brand book by end of quarter, Fridays with me."
 POOR  "Run this campaign: my wedding toast."      (one deliverable)
 POOR  "Write a haiku."                            (errand)
```

IN SHORT: If the work is one deliverable, skip the campaign verbs. Name the
proof instead and the lite loop picks it up honestly.

## 15. COST

IN SHORT: The machinery is expensive on purpose. On long horizons the
freeze prevents rework that costs more than the ceremony. On errands it
steps aside.

IN SHORT: Measured bands: plain one-shots 1.4-2.3x a no-skill baseline;
verification-demanded one-shots 1.4-4.7x; campaigns amortize by design.

## 16. WHAT VALIDATION SHOWS

IN SHORT: 66-run battery plus 22-run patch validation: consent correct in
both directions, zero silent proxies, zero uncited closures, zero faults.

IN SHORT: Blind judges: win rate 0.5 at battery scale, every Goodhart flag
on a baseline output.

IN SHORT: The patch added the lite loop, the floor test, and the rule that
demanded artifacts ship with consent.

---------------------------------------------------------------------

End of guide. The skill itself is SKILL.md; the evidence is in the kit.
