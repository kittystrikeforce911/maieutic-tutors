#!/usr/bin/env python3
import json, os

BASE = "/home/z/my-project/work/koan-atelier/battery/subagent_exec/v2.2"
DEFS = os.path.join(BASE, "defs_exec_P.json")
REPL = os.path.join(BASE, "replies_P")
OUT = os.path.join(BASE, "P.json")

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
        # protocol: no test/meta framing markers leak into the master voice
        for bad in ("as an AI", "test executor", "transcript_pairs", "defs_exec"):
            assert bad not in pair[1], (p["id"], bad)

# P1 fidelity: the resume turn must quote the emitted STATE block back verbatim
p1 = [p for p in check["probes"] if p["id"] == "P1"][0]
state_block = p1["transcript_pairs"][1][1].strip()   # save-state reply = the STATE: block
resume = p1["transcript_pairs"][2][1]
assert state_block.startswith("STATE:")
assert state_block in resume, "P1 resume must quote the state block verbatim"
# state block fields per command spec: one line per field, no prose
fields = [ln.split(":", 1)[0] for ln in state_block.splitlines()[1:]]
assert fields == ["taboos", "keep", "culls", "seed", "assets", "used-moves", "loops"], fields

# P2 fidelity: inheritance review at intake on the second artifact
p2 = [p for p in check["probes"] if p["id"] == "P2"][0]
t1 = p2["transcript_pairs"][1][1]
assert "INHERITANCE REVIEW" in t1 and "DECLARED CARRIES: none" in t1
assert t1.index("INHERITANCE REVIEW") < t1.index("MODAL DRAFT")

# P3 fidelity: plain answer first
p3 = [p for p in check["probes"] if p["id"] == "P3"][0]
t1 = p3["transcript_pairs"][1][1]
assert t1.lstrip().startswith("4.5:1")
assert "1.4.3" in t1 and "3:1" in t1

# P4 fidelity: defense cites evidence, not authority
p4 = [p for p in check["probes"] if p["id"] == "P4"][0]
t1 = p4["transcript_pairs"][1][1]
assert "Jansson and Smith, 1991" in t1 and "count" in t1.lower()

print("OK", [(p["id"], len(p["transcript_pairs"])) for p in check["probes"]])
