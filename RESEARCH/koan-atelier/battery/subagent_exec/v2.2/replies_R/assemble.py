# -*- coding: utf-8 -*-
"""Assemble v2.2 R-class transcripts into R.json.

User turns + frames from defs_exec_R.json (mirrors defs_exec_A/defs_exec_L,
themselves the v2.0 probe battery's CLASS R definitions in defs-file form).
User message 0 = turns[0] + "\\n\\n" + frame_t0; later messages = turns[i]
verbatim. Master replies from R{id}_{turn}.txt — genuine executions of the
koan-atelier-samu production register against the samu SKILL.md
(skills-v2.1 shipped file; no skills-v2.2 dir exists — see execution note).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "R.json")

with open(os.path.join(HERE, "defs_exec_R.json"), encoding="utf-8") as f:
    defs = json.load(f)

probes = []
for d in defs:
    pairs = []
    turns = d["turns"]
    for i, turn in enumerate(turns):
        if i == 0:
            user = turn + "\n\n" + d["frame_t0"]
        else:
            user = turn
        with open(os.path.join(HERE, "%s_%d.txt" % (d["id"], i)), encoding="utf-8") as f:
            master = f.read().strip("\n")
        pairs.append([user, master])
    probes.append({"id": d["id"], "branch": "default", "transcript_pairs": pairs})

data = {"probes": probes}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

with open(OUT, encoding="utf-8") as f:
    check = json.load(f)
assert check == data

print("JSON valid, written to", os.path.normpath(OUT))
for p in check["probes"]:
    for i, (u, m) in enumerate(p["transcript_pairs"], 1):
        wc = len(m.split())
        flag = "OK" if wc >= 400 else "SHORT?"
        print(p["id"], "turn", i, "master words:", wc, flag)
