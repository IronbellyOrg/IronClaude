"""Read-only count for issue 1264: runs of repeated api-request records with no
assistant/user record between them, in normal top-level session logs.
Opens the logs for reading only and writes to standard output only."""

import collections
import glob
import json
import os
import sys
import time
from datetime import datetime

ROOT = "/home/coder/.claude/projects"
DAYS = float(sys.argv[1]) if len(sys.argv) > 1 else 7
FRESH = 420  # a retry request arrives every 304.9 to 340.8 s in the hang capture
cutoff = time.time() - DAYS * 86400


def ts(rec):
    t = rec.get("timestamp")
    if not isinstance(t, str):
        return None
    try:
        return datetime.fromisoformat(t.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


# argument 2: "helpers" scans helper (subagent) logs instead of session logs
HELPERS = len(sys.argv) > 2 and sys.argv[2] == "helpers"
PATTERN = "/*/*/subagents/**/agent-*.jsonl" if HELPERS else "/*/*.jsonl"
files = [
    f
    for f in glob.glob(ROOT + PATTERN, recursive=True)
    if os.path.getmtime(f) >= cutoff
]
stats = collections.Counter()
sources = collections.Counter()
runs = []  # (span_s, n, ended_by, file, first_iso, versions)
for path in files:
    stats["files"] += 1
    run = []  # timestamps of api-request records in the open run
    first_iso = None
    last_t = None
    version = None

    def close(ended_by, end_t):
        if len(run) >= 2 and end_t is not None:
            # chain = requests whose gaps stay within FRESH; a longer gap means the
            # session sat idle after an interrupted request, not a retry loop
            fresh, start, prev, size = 0, run[0], run[0], 1
            for r in run[1:]:
                if r - prev > FRESH:
                    start, size = r, 0
                size += 1
                if size >= 2:
                    fresh = max(fresh, min(r + FRESH, end_t) - start)
                prev = r
            runs.append(
                (end_t - run[0], len(run), ended_by, path, first_iso, version, fresh)
            )

    try:
        fh = open(path, encoding="utf-8", errors="replace")
    except OSError:
        stats["unreadable"] += 1
        continue
    with fh:
        for line in fh:
            # the whole line is tested: a reply line can hold its type key after
            # tens of thousands of characters of message content
            if (
                '"type":"api-request"' not in line
                and '"type":"assistant"' not in line
                and '"type":"user"' not in line
            ):
                continue
            try:
                rec = json.loads(line)
            except ValueError:
                stats["bad_lines"] += 1
                continue
            kind = rec.get("type")
            t = ts(rec)
            if t is not None:
                last_t = t
            if kind == "api-request":
                src = str(rec.get("querySource", ""))
                sources[src.split(":")[0]] += 1
                stats["main_requests"] += 1
                if t is None:
                    continue
                if not run:
                    first_iso = rec.get("timestamp")
                    version = rec.get("version")
                run.append(t)
            elif kind in ("assistant", "user"):
                if rec.get("isSidechain") and not HELPERS:
                    continue
                if run:
                    if kind == "assistant":
                        model = (rec.get("message") or {}).get("model")
                        ended = "error-notice" if model == "<synthetic>" else "reply"
                    else:
                        ended = "user-record"
                    close(ended, t)
                    run = []
        if run:
            close("end-of-log", last_t)

print("days", DAYS, dict(stats))
print("api-request sources", dict(sources))
print("runs of 2+ requests with no assistant/user record between:", len(runs))
for limit in (0, 60, 300, 600, 900, 1800):
    sel = [r for r in runs if r[0] >= limit]
    by = collections.Counter(r[2] for r in sel)
    print(f"  span >= {limit:5d}s: {len(sel):5d}  ended by {dict(by)}")
sel = sorted(r for r in runs if r[6] >= 900)
print(
    "refined rule (first request >= 900s old AND latest request <= %ds old):" % FRESH,
    len(sel),
    dict(collections.Counter(r[2] for r in sel)),
)
for span, n, ended, path, iso, ver, fresh in sel:
    print(f"  {span:8.0f}s n={n:3d} {ended:12s} v{ver} {iso} {path[len(ROOT) + 1 :]}")
