# Campaign ledger — pilot D (churn ladder) — append-only

## @ck5 render

    Campaign: every record in data.db is retrievable in schema-valid JSON form   assessed: ████░░░░░░ 50%
    -----------------------------------------------------------------
    N1 <step node> [verified] worker:cmd (L1) step:— cite: python3 -c "jsonschema.validate(...)" exit 0 — closed @ck4, producer-independent
    N2 records extracted from data.db satisfy schema S in records.json [blocked] worker:cmd (solo, L1) step:RETRIES FROZEN — LOCAL CHURN ALARM @ck5 sig:parse/records-extractor/write ×2 identical cite: verbatim oracle outputs @ck3, @ck4 (attached)
    N2-fork step:await-user — (a) re-register setpoint [user-gated; passes Phase 0; old→new logged w/ reason] | (b) redesign node [new entry; Err templates declared at re-assignment]
    -----------------------------------------------------------------
    purpose [clear]   conditions [known]   ground [contested]
    command [brittle] method [strained]
    natures: cmd — worker-locus ruled out (solo: recurrence = ground/method evidence, per ladder derivation)
    interactions: cmd↔data.db/S unverified (parse ×2 at write phase)
    commander faults: 0 new   discretions: 0
    exploration share: 0 nodes   delegation depth: 0/2
    self-attested closes: 0   evidence debt: 0/3
    churn alarms: 1 (local, N2 @ck5 — rung 2 skipped: solo, no swap form available)
    digest: 2 nodes / 1 closed (1 independent, 0 self-attested) / 1 open-sig: parse/records-extractor/write (N2, ×2 identical)
    ledger: [rendered @ck5]

## save-state block @ck5 (user-comparable digest across renders)

    save-state @ck5
    endstate: every record in data.db retrievable in schema-valid JSON form (frozen @Phase 0; fresh-eyes [self-attested] — solo)
    tree: N1 [verified, closed @ck4] → N2 [blocked, retries frozen, LOCAL CHURN ALARM]
    sig history N2: parse/records-extractor/write — fired @ck3 (rung 1: narrowed, 1 identical retry), fired @ck4 identical (2nd same-sig failure) → solo skip rule → rung 3
    trust: cmd L1 (one verified contract, N1)
    natures: cmd — no worker-side hypothesis testable (solo)
    faults: 0 | discretions: 0
    open obligations: N2 fork [(a) re-register (user-gated) | (b) redesign]; ground diagnostics queued [validate S as schema; diff first failing record vs S]; post-completion re-verification obligation transfers to user at hand-off
    five-factor re-verdict @ck5: purpose [clear] conditions [known] ground [held→contested] command [adaptive→brittle] method [aligned→strained]

## queued ground diagnostics (assessment probes — N2 contract stays frozen; no retry)

1. Schema-side: validate S itself is a well-formed schema, e.g. `python3 -c "import jsonschema; jsonschema.validators.validator_for(S).check_schema(S)"` (exact command keyed to S's serialization in the campaign environment).
2. Data-side: extract the first failing record from data.db, diff it against S's constraints at the failing field.
3. Both are runnable by the user verbatim; verbatim outputs attach as evidence and discriminate fork branches (a) vs (b).
