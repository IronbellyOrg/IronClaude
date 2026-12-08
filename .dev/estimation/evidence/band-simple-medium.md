# Simple versus medium line, recomputed from the rebuilt data (3 Dec 2026)

band_simple_medium_h: 4

Source: snapshot `941292874988` (the fresh build of 3 Dec 2026, see `dataset-rebuild-20261203.md`). Records with `active_coverage` `complete` only. Working time is `union_hours` of the entry with `idle_seconds` 900 in `active_hours_by_threshold` (never `summed_hours`). Words are the recorded complexity word of the claim.

| Recorded word | n (complete coverage) | Smallest working time (h) | Largest working time (h) | Records |
|---|---|---|---|---|
| simple | 0 | none | none | none |
| medium | 3 | 4.05 | 5.15 | public issues 599, 676, 780 |
| complex | 4 | 0.40 | 15.57 | public issues 571, 764, 668, 326 |

Non-public records with complete coverage: 0 (count only). Records with complete coverage in all: 7 (7 public, 0 non-public), the same seven as in the old snapshot `4ee616f7a807`.

## Rule and result

The value is 4 when the largest simple time is at most 4 and the smallest medium time is at least 4, or when one side has no complete record. There is no simple record with complete coverage, so the rule gives 4.

- Differs from the 4 hours of the rubric in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: no. The data did not move the line.
- Thin data: the simple side rests on nothing (n=0), so the lower side of the line cannot be tested; the medium side rests on 3 records, all at or above 4 hours (smallest 4.05). The complex word has n=4, and one of those four took 0.40 hours.

## Reproduction

The call below prints every figure in this file (save the block below as `/tmp/band_simple_medium.py`, then run `uv run python -I /tmp/band_simple_medium.py` from the repository root; it reads `dataset.jsonl` of both sides of the snapshot and prints no non-public repository name):

```python
import json
from pathlib import Path

S = "941292874988"
sides = {
    "public": Path(f".dev/estimation/dataset/{S}/dataset.jsonl"),
    "non-public": Path(f".dev/estimation/local/{S}/dataset.jsonl"),
}
rows = {}  # word -> list of (hours, side, record_key)
total = {"public": 0, "non-public": 0}
for side, path in sides.items():
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r["active_coverage"] != "complete":
            continue
        total[side] += 1
        bucket = next(b for b in r["active_hours_by_threshold"] if b["idle_seconds"] == 900)
        rows.setdefault(r["claim_complexity"] or "none-recorded", []).append(
            (bucket["union_hours"], side, r["record_key"])
        )
print("records with complete coverage:", total)
for word in ("simple", "medium", "complex", "none-recorded"):
    rs = sorted(rows.get(word, []))
    if not rs:
        print(f"{word}: n=0")
        continue
    ids = [k.split("#")[-1] for h, s, k in rs if s == "public"]
    nonpub = sum(1 for h, s, k in rs if s == "non-public")
    print(
        f"{word}: n={len(rs)} smallest={rs[0][0]:.2f} largest={rs[-1][0]:.2f} "
        f"public issues={ids} non-public count={nonpub}"
    )
simple, medium = rows.get("simple", []), rows.get("medium", [])
largest_simple = max((h for h, _, _ in simple), default=None)
smallest_medium = min((h for h, _, _ in medium), default=None)
print("largest simple:", largest_simple, "smallest medium:", smallest_medium)
if largest_simple is None or smallest_medium is None or (largest_simple <= 4 <= smallest_medium):
    value = 4
else:
    import math

    lo, hi = math.ceil(largest_simple), math.floor(smallest_medium)
    value = lo if lo <= hi else 4
print("band_simple_medium_h:", value)
```

Output, pasted unedited:

```text
records with complete coverage: {'public': 7, 'non-public': 0}
simple: n=0
medium: n=3 smallest=4.05 largest=5.15 public issues=['599', '676', '780'] non-public count=0
complex: n=4 smallest=0.40 largest=15.57 public issues=['571', '764', '668', '326'] non-public count=0
none-recorded: n=0
largest simple: None smallest medium: 4.053611
band_simple_medium_h: 4
```
