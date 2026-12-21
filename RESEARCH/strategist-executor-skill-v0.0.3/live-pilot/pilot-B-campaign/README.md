# Pilot B — "the five biggest files under /home/z/my-project/skills", self-checkable at any time

## The one command (argument-free, run it any time)

```bash
bash /home/z/pilot-b/top5.sh
```

It prints exactly five lines — `SIZE-in-bytes<TAB>path` — the five largest
files under `/home/z/my-project/skills` **right now**. Current answer as of
campaign close (2026-12-19):

```
261326  /home/z/my-project/skills/pptx/html2pptx1.js
123841  /home/z/my-project/skills/pdf/scripts/design_engine.py
108028  /home/z/my-project/skills/pdf/scripts/pdf.py
78811   /home/z/my-project/skills/pdf/scripts/toc_validate.py
78731   /home/z/my-project/skills/docx/references/design-system.md
```

Re-run it whenever you want; it always queries the live tree (proved by a
reactivity test, not asserted — see evidence map, P3).

## What "biggest" means (frozen definition)

- regular files only, found recursively under `/home/z/my-project/skills`
- hidden files included; directories, symlinks (whatever they point at), and
  special files (sockets, fifos, devices) excluded
- size = file size in bytes (`st_size` / apparent size — NOT disk blocks, NOT lines)
- order: size descending; ties broken by ascending path; top 5 printed
- if the tree ever holds fewer than 5 files, all of them are printed

If you meant something different by "biggest" (e.g., disk usage), say so —
that is a re-registration, and the check can be refrozen to the new measure.

## Check the check yourself (independent re-verification)

The check (`find` + `sort`) and its reference (`python3` `os.walk`/`lstat`)
are deliberately **different code paths**. To re-verify the answer at any
time, run both and diff:

```bash
bash /home/z/pilot-b/top5.sh > /tmp/a
python3 - <<'EOF' > /tmp/b
import os, stat
root = "/home/z/my-project/skills"
rows = []
for dp, dn, fn in os.walk(root):
    for name in fn:
        p = os.path.join(dp, name)
        try: m = os.lstat(p)
        except OSError: continue
        if stat.S_ISREG(m.st_mode): rows.append((m.st_size, p))
rows.sort(key=lambda r: (-r[0], r[1]))
for s, p in rows[:5]: print(f"{s}\t{p}")
EOF
diff /tmp/a /tmp/b && echo "AGREE — output is the true top-5 right now"
```

Empty diff + the AGREE line = the check matches an independent computation.
You can also: run the check twice and diff the runs (determinism), or point
it at any other directory with `bash /home/z/pilot-b/top5.sh <DIR>`.

## Evidence map (what was verified, and where the proof lives)

| Predicate | Meaning | Proof |
|---|---|---|
| P1 truth | check output == independent-method reference on the production tree | `evidence/02-check-run1.txt` vs `evidence/02-reference.txt`, empty diff (ledger ENTRY 4) |
| P2 determinism | two consecutive runs byte-identical | `evidence/02-check-run1.txt` vs `evidence/02-check-run2.txt`, empty diff |
| P3 reactivity | live query, not a stored list — a new larger file appears in rank 1 | `evidence/03-fixture-before.txt` / `evidence/03-fixture-after.txt` |
| P4 self-checkability | this document + captured argument-free run | this file + `evidence/02-check-run1.txt` |
| P5 non-interference | the campaign never modified the skills tree | `evidence/04-manifest-start.txt` == `evidence/04-manifest-end.txt` (sha256 `967dd8f2…`) |
| anti-regression | closures re-verified at the end | `evidence/04-sweep-check.txt` vs `evidence/04-sweep-reference.txt`, empty diff |

Full append-only campaign ledger: `/home/z/pilot-b/ledger.md`.
Captured oracle outputs: `/home/z/pilot-b/evidence/`.

## Known edges

- names containing tabs or newlines are not expected in this tree (checked at
  campaign start — none found); if one ever appears, the two methods could
  order it differently on ties
- if `/home/z/my-project/skills` is moved or unreadable, the check exits
  nonzero with an error on stderr — it does not guess
- the check is read-only: it never writes inside the target tree

## Hand-off (post-completion obligation — now yours)

At this hand-off, the post-completion **re-verification obligation transfers
to you**: if the environment changes (utilities moved, tree restructured),
re-run the re-verification block above. Unassessed factors at hand-off:
none material (ground walked, all five factors assessed). Nodes held on
guessed ground: none. Adaptation worth stealing: the two-code-path
cross-check pattern (find+sort vs python) generalizes to any
"trust a computed answer" task.
