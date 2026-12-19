"""S12: what the 'reminder:other' blocks are: count by the first 70 characters of the block's first non-tag line."""

import json
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from s3_first_request import load  # noqa: E402

rows = [json.loads(l) for l in open(sys.argv[1])]
cands = [r["file"] for r in rows if "parts" in r and r["parts"].get("reminder:other", 0) > 1000][:400]
heads, sizes = Counter(), Counter()
for f in cands:
    shapes, blobs, reqs, a = load(f)
    rq = next((x for x in reqs if x.get("id") == (a or {}).get("requestRef")), reqs[0] if reqs else None)
    for h in (rq or {}).get("tail", []):
        m = blobs.get(h)
        if not m or m.get("role") == "system":
            continue
        c = m["content"]
        for b in ([{"text": c}] if isinstance(c, str) else c):
            t = b.get("text") or ""
            if t.startswith("<system-reminder>") and not t.startswith(("<system-reminder>\nCodebase", "<system-reminder>\nAs you answer", "<system-reminder>\nAttribution")):
                first = next((ln for ln in t.split("\n")[1:] if ln.strip()), "")[:70]
                heads[first] += 1
                sizes[first] += len(t)
for k, n in heads.most_common(12):
    print(n, sizes[k] // n, repr(k))
