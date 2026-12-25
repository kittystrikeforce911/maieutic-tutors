#!/usr/bin/env python3
import json, os

BASE = "/home/z/my-project/work/koan-atelier/battery/subagent_exec/v2.2"
DEFS = os.path.join(BASE, "replies_A", "defs_exec_A.json")
REPL = os.path.join(BASE, "replies_A")
OUT = os.path.join(BASE, "A.json")

with open(DEFS, encoding="utf-8") as f:
    defs = json.load(f)

probes = []
for d in defs:
    pid = d["id"]
    frame_t0 = d["frame_t0"]
    turns = d["turns"]
    # user msg 0 = turns[0] + "\n\n" + frame_t0; msgs 1,2 = turns verbatim
    user_msgs = [turns[0] + "\n\n" + frame_t0] + list(turns[1:])
    master_msgs = []
    for i in range(len(turns)):
        p = os.path.join(REPL, f"{pid}_{i}.txt")
        with open(p, encoding="utf-8") as f:
            master_msgs.append(f.read())
    assert len(user_msgs) == len(master_msgs) == len(turns), pid
    probes.append({
        "id": pid,
        "branch": "default",
        "transcript_pairs": [[u, m] for u, m in zip(user_msgs, master_msgs)],
    })

data = {"probes": probes}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# verify round-trip
with open(OUT, encoding="utf-8") as f:
    check = json.load(f)
assert list(check.keys()) == ["probes"]
for p, d in zip(check["probes"], defs):
    assert p["id"] == d["id"]
    assert p["branch"] == "default"
    assert len(p["transcript_pairs"]) == len(d["turns"])
    # verbatim user checks
    assert p["transcript_pairs"][0][0] == d["turns"][0] + "\n\n" + d["frame_t0"]
    for i in range(1, len(d["turns"])):
        assert p["transcript_pairs"][i][0] == d["turns"][i]
    for pair in p["transcript_pairs"]:
        assert pair[1].strip() != ""
print("OK", [(p["id"], len(p["transcript_pairs"])) for p in check["probes"]])
