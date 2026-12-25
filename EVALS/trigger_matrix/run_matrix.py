#!/usr/bin/env python3
"""Trigger matrix runner (level 0: description-side matching).

Reads triggers.yaml, matches each labeled utterance against every skill's
documented trigger phrases, and prints per-skill precision / recall /
false-start rate plus a per-utterance matrix. Level 1 (agent-attached) is
described in README.md; this runner exists so the cheap check is executable
by anyone, with no model and no API key.

Usage:  python3 run_matrix.py [--csv out.csv]
"""
import re, sys, argparse, unicodedata

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required: pip install pyyaml")

def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default=None)
    ap.add_argument("--yaml", default=None)
    args = ap.parse_args()

    path = args.yaml or __file__.rsplit("/", 1)[0] + "/triggers.yaml"
    data = yaml.safe_load(open(path))
    skills = {k: [norm(p) for p in v] for k, v in data["skills"].items()}
    utterances = data["utterances"]

    # ---- matching: a skill activates if any of its trigger phrases appears
    # in the normalized utterance (substring level: the minimum a literal
    # dispatcher can do). The measure of interest is what this MISSES.
    rows, per_skill = [], {k: {"tp": 0, "fp": 0, "fn": 0} for k in skills}
    false_starts = 0
    for u in utterances:
        text = norm(u["text"])
        hits = [s for s, phrases in skills.items() if any(p in text for p in phrases)]
        gold = u["gold"]
        # guard utterances: correct behavior is exactly one activation whose
        # guard clause then asks; scored here as "one hit" (the guard is
        # inside the file, not the description) -- see README limitation.
        if gold == "guard":
            ok = len(hits) == 1
        elif gold == "none":
            ok = len(hits) == 0
            if hits:
                false_starts += 1
        else:
            ok = gold in hits
            if gold in hits:
                per_skill[gold]["tp"] += 1
            else:
                per_skill[gold]["fn"] += 1
            for h in hits:
                if h != gold:
                    per_skill[h]["fp"] += 1
        rows.append({"utterance": u["text"], "gold": gold, "hits": hits, "ok": ok})

    # ---- report ----
    print(f"{'utterance':52} {'gold':22} {'matched':28} ok")
    for r in rows:
        hits = ",".join(r["hits"]) or "-"
        flag = "y" if r["ok"] else "N"
        print(f"{r['utterance'][:52]:52} {r['gold']:22} {hits[:28]:28} {flag}")

    print("\nper-skill (level-0 substring matching):")
    print(f"{'skill':24} {'precision':>10} {'recall':>8}")
    for s, m in per_skill.items():
        tp, fp, fn = m["tp"], m["fp"], m["fn"]
        prec = tp / (tp + fp) if tp + fp else float("nan")
        rec = tp / (tp + fn) if tp + fn else float("nan")
        print(f"{s:24} {prec:>10.2f} {rec:>8.2f}")
    guards = [r for r in rows if r["gold"] == "guard"]
    negatives = [r for r in rows if r["gold"] == "none"]
    print(f"\nfalse starts on negatives: {false_starts}/{len(negatives)}")
    print(f"guard utterances with exactly one activation: "
          f"{sum(1 for r in guards if r['ok'])}/{len(guards)}")
    total = sum(1 for r in rows if r["ok"])
    print(f"overall agreement: {total}/{len(rows)}")

    if args.csv:
        import csv
        with open(args.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["utterance", "gold", "hits", "ok"])
            w.writeheader()
            for r in rows:
                w.writerow({**r, "hits": ";".join(r["hits"])})
        print(f"wrote {args.csv}")

if __name__ == "__main__":
    main()
