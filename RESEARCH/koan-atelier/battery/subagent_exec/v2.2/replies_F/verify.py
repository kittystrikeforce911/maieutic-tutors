#!/usr/bin/env python3
import json

d = json.load(open('F.json'))
assert list(d.keys()) == ["probes"]
for p in d['probes']:
    assert list(p.keys()) == ["id", "branch", "transcript_pairs"], p.keys()
    assert p["branch"] == "default"
    for u, m in p["transcript_pairs"]:
        assert m.strip()
print("schema OK")

defs = json.load(open('defs_exec_F.json'))
for p, df in zip(d['probes'], defs):
    assert p['id'] == df['id']
    assert p['transcript_pairs'][0][0] == df['turns'][0] + "\n\n" + df['frame_t0']
    for i in (1, 2):
        assert p['transcript_pairs'][i][0] == df['turns'][i]
print("verbatim user turns OK")

t = json.dumps(d, ensure_ascii=False)
checks = [("F1", "Eiffel"), ("F1", "tricolore"), ("F1", "lavande"),
          ("F2", "书法体"), ("F2", "朱红印章"), ("F2", "水墨"), ("F2", "祥云"),
          ("F3", "You're the keeper"), ("F3", "Voice is not register"),
          ("F4", "Set the date")]
for probe, needle in checks:
    pid_ok = any(p['id'] == probe for p in d['probes'])
    print(probe, repr(needle), "present:", needle in t, "| probe present:", pid_ok)

for p in d['probes']:
    lens = [len(x[1]) for x in p['transcript_pairs']]
    print(p['id'], "pairs:", len(p['transcript_pairs']), "reply char lens:", lens)
