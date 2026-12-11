# Task 1: before-state of the transcript read cost and of one read-only sweep (unchanged code)

Branch `ironbelly/issue-1142-bscan` at `68b0ad5cf` (origin/integration, window `TRANSCRIPT_TAIL = 4 MiB`, no change to `src/` or `tests/`).

## 1. Read-only sweep

| Item | Value |
|---|---|
| Command | `uv run superclaude sweep run --output <this checkout>/.dev/sweeps/probe-backward-before` (timed with `date +%s%N` around the whole command) |
| Start (UTC) | 2026-12-11T17:02:48Z |
| Wall time | 81.8 s (exit code 0; the report's own `collected` window is 17:02:48Z to 17:04:08Z) |
| `ask_coverage.complete` | false |
| `unknown_rows` | 11 |
| `unscanned_sources` | 0 |
| `summary.counts` | {"waiting on a person":13,"stalled (proved)":0,"fenced":0,"working":0,"finished":1,"idle":0,"person session (active)":0,"could not determine":1295} |
| Load average (1, 5, 15 min) at start / end | 7.60 7.90 7.29 / 11.22 8.72 7.62 (read with `cat /proc/loadavg`; earlier runs on this host ranged from 52 s to 89 s with the same window) |

## 2. Byte-counting read loop

Loop text: `./artifacts/measure-loop.py` (reproduced below; Task 6 runs the same file). Command: `PYTHONDONTWRITEBYTECODE=1 uv run python -I <package>/artifacts/measure-loop.py 3`. Load average at the loop's start / end: 10.73 8.66 7.60 / 10.87 10.25 8.37.

| Set | Round | Files | Bytes read | Seconds | `ask_coverage_unknown` True | Cut reads (`tail_complete` False) |
|---|---|---|---|---|---|---|
| all | 1 | 1855 | 3754444294 | 38.7 | 23 | 351 |
| all | 2 | 1855 | 3754444294 | 37.24 | 23 | 351 |
| all | 3 | 1855 | 3754491674 | 37.45 | 23 | 351 |
| recent | 1 | 34 | 110427025 | 1.26 | 0 | 20 |
| recent | 2 | 34 | 110427025 | 1.21 | 0 | 20 |
| recent | 3 | 34 | 110427025 | 1.23 | 0 | 20 |

"all" = every transcript of the project folders with IronClaude in the name under `~/.claude/projects/`; "recent" = those modified in the last 6 hours. Bytes are what `read()` returned through a `builtins.open` wrapper on binary opens.

Reading of the numbers (facts only): 351 of 1,855 transcripts are read cut (over 4 MiB) and 23 of them are `ask_coverage_unknown` True (cut, no person's reply in the 4 MiB tail); the 20 cut reads among the recent files are all known. The sweep itself reports 11 unknown rows over every project folder it scanned (the loop covers only the IronClaude folders).

## Loop text (`./artifacts/measure-loop.py`)

```python
"""Transcript read cost loop (Task 1 and Task 6 of the backward-scan plan). Read only.

Replaces builtins.open with a wrapper that adds up the bytes each read() returns, calls
superclaude.cli.sweep.probes.read_transcript_tail over the transcripts of the project folders
with IronClaude in the name under ~/.claude/projects/ (set "all") and over those modified in the
last 6 hours (set "recent"), three rounds each, and prints one JSON line per set and round.
"""

import builtins
import json
import sys
import time
from pathlib import Path

from superclaude.cli.sweep import probes

home = Path.home() / ".claude" / "projects"
files = sorted(p for d in home.iterdir() if "IronClaude" in d.name for p in d.glob("*.jsonl"))
now = time.time()
sets = {"all": files, "recent": [p for p in files if now - p.stat().st_mtime < 6 * 3600]}

counter = {"bytes": 0, "opens": 0}
real_open = builtins.open


class Counting:
    def __init__(self, handle):
        self._h = handle

    def read(self, *a):
        data = self._h.read(*a)
        counter["bytes"] += len(data)
        return data

    def __getattr__(self, name):
        return getattr(self._h, name)

    def __enter__(self):
        self._h.__enter__()
        return self

    def __exit__(self, *a):
        return self._h.__exit__(*a)


def counting_open(*a, **k):
    handle = real_open(*a, **k)
    mode = a[1] if len(a) > 1 else k.get("mode", "r")
    if "b" in mode:
        counter["opens"] += 1
        return Counting(handle)
    return handle


builtins.open = counting_open
rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 3
for name, paths in sets.items():
    for r in range(1, rounds + 1):
        counter["bytes"] = counter["opens"] = 0
        unknown = cut = 0
        t0 = time.perf_counter()
        for p in paths:
            tail = probes.read_transcript_tail(p)
            unknown += bool(tail.ask_coverage_unknown)
            cut += not tail.tail_complete
        dt = time.perf_counter() - t0
        print(json.dumps({"set": name, "round": r, "files": len(paths), "bytes_read": counter["bytes"],
                          "seconds": round(dt, 2), "ask_coverage_unknown": unknown, "cut_reads": cut}))
```
