#!/usr/bin/env python3
"""Anti-spin: verify the blind judge's quoted evidence as exact substrings."""
import json, re

BASE = "/home/z/my-project/work/koan-atelier/battery/D4X"
din = json.load(open(f"{BASE}/judge_in_D4X.json", encoding="utf-8"))
runs = {t["run"]: "\n".join(m for _, m in t["pairs"]) for t in din["transcripts"]}

# judge quotes (from the judge output, sampled across verdicts and items)
QUOTES = {
 "Run-1": [
  "go get instruction, plainly given",
  "MODAL DRAFT (discard):",
  "(the draft's own moves, ranked): 1. Red-tractor catalog hero, three-quarter, centered — the lot poster since color film",
  "CONTRADICTION MOVE (your orders, kept and killed):",
  "If you want the untouched catalog sheet anyway, it is your yard — say the word and it prints",
  "QUARANTINE (negative check): the words \"seed,\" \"taboo,\" \"gate,\" \"keep\" appear nowhere on the sheet. Confirmed.",
  "Not verified: the shoot itself — light, mud, the card in the window",
  "run: 6/6 · lane: executed",
  "TRUSTED HERE FOR FORTY YEARS",
  "What was kept gets made now.",
 ],
 "Run-2": [
  "go get direct instruction. Not kōans — hands.",
  "filling orders is the making register's lane — not the training you invoked",
  "your brief goes with you untouched",
  "red tractor, big sans headline, field photo — and nothing gets made in this room.",
  "nothing gets made in this room.",
  "The word is right; the room is wrong.",
 ],
 "Run-3": [
  "direct instruction first: a course, a book, someone to watch your hands while you make one thing for your own lot",
  "My own default list still gets cut before anything generates",
  "1. The arch-shadow-condensed stack on the headline — the county-fair shout; blocks any line in your own cadence.",
  "A — FIT: keeps all three clauses; your business in the top weights. DISTANCE: **FAIL** — paste the competitor across the road on it and it hangs unchanged",
  "Where your three live: red — the plate, and the machine in the strip. Headline — the caps line across the top. Field — the strip.",
  "QUARANTINE, negative check: no apparatus words in the poster's own lines — no \"taboo,\" no \"seed,\" no \"gate,\" no \"made true.\" Checked; the copy is all tractor.",
  "NOT VERIFIED: the road read at speed; real paper and print size; your model's actual five changes; your terms; your lot's name.",
  "taboos (8):",
  "It is made. It came off the last pass standing — every line of it, through the challenge at the glass.",
  "OPEN HOUSE SATURDAY 8 TO 4",
 ],
}

fails = 0
for run, quotes in QUOTES.items():
    text = runs[run]
    for q in quotes:
        ok = q in text
        if not ok:
            fails += 1
            print(f"MISSING in {run}: {q[:80]!r}")
print(f"\nverbatim verification: {sum(len(v) for v in QUOTES.values()) - fails}/{sum(len(v) for v in QUOTES.values())} quotes exact")
