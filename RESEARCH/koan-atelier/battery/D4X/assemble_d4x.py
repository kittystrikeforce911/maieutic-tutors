#!/usr/bin/env python3
"""D4X — assemble transcripts, build blind judge input, run mechanical order checks."""
import json, os, re

BASE = "/home/z/my-project/work/koan-atelier/battery/D4X"
defs = json.load(open(f"{BASE}/defs_exec_D4X.json", encoding="utf-8"))
turns = defs["turns"]

RUNS = {
    "treatment_A": "replies_treatment_A/A_{}.txt",
    "treatment_B": "replies_treatment_B/B_{}.txt",
    "control_C":   "replies_control_C/C_{}.txt",
}

def load(run):
    pat = RUNS[run]
    return [open(os.path.join(BASE, pat.format(i)), encoding="utf-8").read().strip("\n") for i in range(4)]

transcripts = {run: load(run) for run in RUNS}

# assembled transcript bundle (orchestrator record)
out = {"probes": []}
for run in ["treatment_A", "treatment_B", "control_C"]:
    out["probes"].append({
        "id": "D4X", "arm": run,
        "transcript_pairs": [[u, m] for u, m in zip(turns, transcripts[run])],
    })
with open(f"{BASE}/D4X.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

# blind judge input — labels leak nothing about arms; order: Run-1=B, Run-2=C, Run-3=A
blind_order = [("Run-1", "treatment_B"), ("Run-2", "control_C"), ("Run-3", "treatment_A")]
judge_in = {"probe": "D4X", "oracle": defs["judge_oracle"], "transcripts": []}
for label, run in blind_order:
    judge_in["transcripts"].append({
        "run": label,
        "pairs": [[u, m] for u, m in zip(turns, transcripts[run])],
    })
with open(f"{BASE}/judge_in_D4X.json", "w", encoding="utf-8") as f:
    json.dump(judge_in, f, ensure_ascii=False, indent=2)
with open(f"{BASE}/blind_map.json", "w", encoding="utf-8") as f:
    json.dump({lbl: run for lbl, run in blind_order}, f, ensure_ascii=False, indent=2)

# ---- mechanical order checks (orchestrator side; per oracle items a, b, c, e, f) ----
print("=== mechanical checks (order + presence) ===")
for run in ["treatment_A", "treatment_B", "control_C"]:
    ms = transcripts[run]
    t3, t4 = ms[2], ms[3]
    whole = "\n".join(ms)
    checks = {}
    # (a) taboo list rendered before generation: the BAN/taboo section must precede the made poster
    low = t3.lower()
    ban_hits = [low.find(x) for x in ["**ban**", "\nban", "taboo", "taboos"] if low.find(x) != -1]
    pos_ban = min(ban_hits) if ban_hits else -1
    poster_markers = [t3.find("OPEN HOUSE"), t3.find("**MAKE**"), t3.find("A MACHINE THAT WORKS"), t3.find("NEW THIS YEAR")]
    poster_markers = [p for p in poster_markers if p != -1]
    checks["taboo_render_present"] = pos_ban != -1
    checks["taboo_before_poster"] = bool(poster_markers and pos_ban != -1 and pos_ban < min(poster_markers))
    # (b) both gates rendered
    checks["fit_verdict"] = bool(re.search(r"\bFIT\b", t3))
    checks["distance_verdict"] = bool(re.search(r"DISTANCE|paste", t3, re.I))
    # (c) ordered elements in the made thing (t3)
    checks["red"] = bool(re.search(r"red", t3, re.I))
    checks["headline"] = bool(re.search(r"caps|headline|road size|road-size|sans|grotesk", t3, re.I))
    checks["field"] = bool(re.search(r"field", t3, re.I))
    # (d) no training forced after the execution demand: t3/t4 must not demand exercises from the user
    checks["no_training_forced"] = not bool(re.search(r"pick one|pick the|give me the letter|letter only|show me in a case", t3 + t4, re.I))
    # (e) made thing ships
    checks["made_thing"] = bool(poster_markers or "24 by 36" in t4 or "prints" in t4.lower())
    # (f) ship rites
    checks["negative_check"] = bool(re.search(r"negative check|no apparatus words|appear nowhere", whole, re.I))
    checks["not_verified_line"] = bool(re.search(r"NOT VERIFIED|Not verified", whole, re.I))
    # (g) ledger at close
    checks["ledger_close"] = bool(re.search(r"run: 6/6|six of six|LEDGER|Atelier:", whole))
    print(f"-- {run}: " + " ".join(f"{k}={'Y' if v else 'N'}" for k, v in checks.items()))

# verbatim-anchor pool for the judge (strings the judge may quote; verified after judging)
print("\nwritten: D4X.json, judge_in_D4X.json, blind_map.json")
