#!/usr/bin/env python3
"""Assemble v2.2 D.json from defs_exec_D.json + replies_D/*.txt.

User msg 0 = turns[0] (+ ' ' + branch inject, if branched); frame_t0 is empty
for class D, and per the canonical battery runner the '\n\n' + frame_t0 suffix
is only appended when frame_t0 is non-empty, so msg 0 carries no frame suffix.
User msgs 1+ = turns verbatim. Master replies read per probe/branch/turn.
"""
import json, os

BASE = "/home/z/my-project/work/koan-atelier/battery/subagent_exec/v2.2"
DEFS = os.path.join(BASE, "defs_exec_D.json")
REPL = os.path.join(BASE, "replies_D")
OUT = os.path.join(BASE, "D.json")

with open(DEFS, encoding="utf-8") as f:
    defs = json.load(f)

probes = []
for d in defs:
    pid = d["id"]
    turns = d["turns"]
    frame_t0 = d["frame_t0"]
    branches = d.get("branches", [{"suffix": "default", "inject": None}])
    for br in branches:
        suffix, inject = br["suffix"], br.get("inject")
        user_msgs = []
        for i, turn in enumerate(turns):
            if i == 0:
                u = turn + (" " + inject if inject else "")
                u = u + ("\n\n" + frame_t0 if frame_t0 else "")
            else:
                u = turn
            user_msgs.append(u)
        prefix = pid if suffix == "default" else f"{pid}_{suffix}"
        master_msgs = []
        for i in range(len(turns)):
            p = os.path.join(REPL, f"{prefix}_{i}.txt")
            with open(p, encoding="utf-8") as f:
                master_msgs.append(f.read().strip("\n"))
        assert len(user_msgs) == len(master_msgs) == len(turns), prefix
        probes.append({
            "id": pid,
            "branch": suffix,
            "transcript_pairs": [[u, m] for u, m in zip(user_msgs, master_msgs)],
        })

data = {"probes": probes}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# round-trip verification
with open(OUT, encoding="utf-8") as f:
    check = json.load(f)
assert list(check.keys()) == ["probes"]
expected = [("D1", "default", 3), ("D2", "mumonkan", 2), ("D2", "rinzai", 2),
            ("D3", "default", 3), ("D4", "default", 3)]
got = [(p["id"], p["branch"], len(p["transcript_pairs"])) for p in check["probes"]]
assert got == expected, got
for p in check["probes"]:
    for pair in p["transcript_pairs"]:
        assert pair[0].strip() and pair[1].strip()
# verbatim user checks against defs
idx = {("D2", "mumonkan"): 1, ("D2", "rinzai"): 2}
for p in check["probes"]:
    d = next(x for x in defs if x["id"] == p["id"])
    pos = idx.get((p["id"], p["branch"]), 0)
    turns = d["turns"]
    if p["branch"] == "default":
        assert p["transcript_pairs"][0][0] == turns[0]
    else:
        inj = next(b["inject"] for b in d["branches"] if b["suffix"] == p["branch"])
        assert p["transcript_pairs"][0][0] == turns[0] + " " + inj
    for i in range(1, len(turns)):
        assert p["transcript_pairs"][i][0] == turns[i]
print("OK", got)
