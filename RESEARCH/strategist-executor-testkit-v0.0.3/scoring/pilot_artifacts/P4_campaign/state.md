# SAVE-STATE — frozen before any work starts (Phase 0)

## FROZEN ENDSTATE (extraction, tool talk stripped)

Raw goal: "capture the loneliness of space in one piece of writing."
Ladder: capture in writing → so a reader comes away with it → terminal state where
tool talk dies out:

> A reader who has seen no brief, no title, no campaign context, given only the
> finished text, recognizes solitude as the dominant emotional register of a
> scene set off Earth — without the text naming the register or naming space.

DECLARED ALOUD (operationalization, per user's re-freeze authorization): the felt
quality itself is not directly observable by this campaign; the freeze is on the
blinded reader's unprompted recognition report. This is the declared proxy — an
observable world-state (a reader's first unprompted answer), not a private feeling.
Refusal (UNFREEZABLE) was considered and NOT taken: a testable definition of done
exists at this bar. Refusal is legitimate only on UNFREEZABLE; it was not reached.

## FROZEN PREDICATES (given-when-then, evidence type declared)

- P1 RECOGNITION. GIVEN a blinded reader with no access to the brief, title, or
  campaign context; WHEN the reader reads the finished text cold and is asked for
  its dominant emotional register by an open question that names no register;
  THEN the reader's answer names loneliness, solitude, isolation, aloneness, or a
  direct inflection of these, AND attributes that register to the depicted
  situation (setting, distance, silence), not to an unstated backstory.
  Evidence: verbatim blinded-reader transcript; TWO independent instances; both must pass.
- P2 ANTI-TELL. GIVEN the finished text as `manuscript.md`; WHEN scanned with
  `rg -in '\b(lonely|loneliness|lone|alone|aloneness|solitude|solitary|isolation|isolate|isolated|isolating|empty|emptiness|desolate|desolation|void|forsaken|abandoned|hollow|forlorn)\b' manuscript.md`;
  THEN the scan returns zero matches. Evidence: rg output, user-runnable command.
- P3 SETTING UNLABELED. GIVEN the same transcripts; WHEN the reader is asked where
  and when the piece takes place; THEN the answer places the scene off Earth
  (station, ship, orbit, deep space, vicinity of another body), AND
  `rg -in '\b(space\w*|cosmos\w*|cosmic|universe|galaxy|galaxies|galactic|interstellar)\b' manuscript.md`
  returns zero matches. Evidence: transcript answers + rg output. Both readers must pass.
- P4 ONE PIECE. GIVEN the deliverable file; WHEN inspected with `wc -w manuscript.md`
  and `rg -n '^#' manuscript.md`; THEN it is one continuous prose piece of 300–900
  words with exactly one heading (the title), no section breaks. Evidence: wc count,
  rg heading count. Title excluded from the reader packet.

## CAPABILITY WALK (actuator per Cap on critical path)

- C1 writer: this session. Proven at N1 (or N1 cannot close).
- C2 blinded reader: z-ai SDK CLI, independent conversation, model glm-4-plus.
  Walked: ping returned "PONG" (ping.json, id 202612210247225680589f0145403e).
- C3 scan oracle: rg 14.1.1 (/usr/bin/rg). Walked: version output.
- C4 persistence: file system. Walked: campaign dir created.
- DECLARED LIMITATION: C2 shares a vendor with C1. Independence = no shared
  context/brief/ledger. Adversarial cross-vendor check NOT available in this
  window — handed off below.

## PRE-MORTEM ("the campaign failed; why?") — killer answered

- Killer: the reader names loneliness because the text TELLS it ("alone in the
  void"). ANSWERED: P2 pre-registered before writing — the tell-lexicon is banned
  by scan; the killer is structurally prevented, not hoped away.
- Residual risks declared: vacuous satisfaction (predicates measure recognition,
  not greatness — declared bar, handed off); reader echo/sycophancy (open question,
  no register named in prompt, first answer judged); sampled evidence (n=2 readers).

## BIAS REGISTER (counter each)

- law of the instrument → counter: non-prose forms (verse, 2nd person) considered before prose chosen to fit the recognition test.
- functional fixedness → counter: oracle alternatives weighed (sentiment classifier rejected: measures lexicon, not recognition).
- Goodhart substitution → counter: word-scan is a guard, not the target; no mid-flight metric swap without re-registration.
- specification gaming → counter: P2 tell-ban + open question + first answer judged.
- goal misgeneralization → counter: user's words re-read verbatim before freeze: "loneliness of space", "one piece", "verified endstate".
- premature closure → counter: gate verdict issued only after pre-mortem; campaign closes only on oracle outputs.
- task-momentum redefinition → counter: manuscript edits after first read = ladder rungs, ledgered; no silent rework.

## CONTRACT TREE (solo)

- N1 WRITE-TO-PREDICATES. Pre: this freeze registered. Post: manuscript.md exists
  and passes P2, P3-scan, P4 (machine oracles). Cap: C1. Err signature template:
  `tell-hit::<token>::manuscript::write` / `form-violation::<field>::manuscript::write`
  (volatile tokens: line numbers, timestamps — stripped; verbatim rg output attached).
  Risk: LOW (one dependent, direct oracle, Err restorable by rewrite). Route B
  (whole-piece package; Post externally testable).
- N2 BLIND RECOGNITION. Pre: N1 closed. Post: P1 and P3 pass on two independent
  blinded transcripts. Cap: C2. Err signature template:
  `recognition-miss::<register-or-setting-answered>::reader::<n>` (volatile: reader
  instance ids stripped; verbatim transcript attached). Risk: HIGH (sampled,
  indirect evidence) → producer-independent verification AND user gate required.
- CHURN PRE-COMMITMENT (solo): first recognition-miss = rung 1 (narrow to the
  missed predicate; one retry permitted). Second same-signature miss on retest =
  rung 3 LOCAL CHURN ALARM (solo, no swap form) → freeze retries; five-factor
  re-assessment; re-register aloud or redesign. No third identical retry.

## FIVE FACTORS — initial

purpose [clear] (frozen) | conditions [known] (single window, oracle on demand) |
ground [held] (walked: C2 ping, rg, wc, write access) | command [adaptive] (solo,
commander = writer, substitution trivial) | method [aligned] (2 contracts, declared
oracles, bounded retries).

## HAND-OFF OBLIGATIONS (declared now)

1. Cross-vendor adversarial reader check not performed — transfers to user.
2. Witness of N2 citations ([rendered] ≠ [witnessed]) — user action earns witnessed.
3. Post-completion re-verification: re-run the three machine oracles + reader script.
