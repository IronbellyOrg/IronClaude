ddf27415b19ebf142e5887e8530dc131300af15f
Review one task for spec compliance.

Task brief: ## Task 1: Record the before-state of the transcript read cost and of one read-only sweep

Run the read-only sweep once on the unchanged code and measure the transcript read cost without any Orca call; write both to `./artifacts/t1-before.md`. The sweep command is `uv run superclaude sweep run --output <this checkout>/.dev/sweeps/probe-backward-before` (read-only, the folder is ignored by git), timed with `date +%s%N` around the whole command; read `ask_coverage.complete`, `unknown_rows`, `unscanned_sources` and `summary.counts` from the JSON it prints. The read cost is measured by a short `uv run python` loop that replaces `builtins.open` with a wrapper that adds up the bytes each `read` returns, calls `superclaude.cli.sweep.probes.read_transcript_tail` over the transcripts of the project folders with IronClaude in the name under `~/.claude/projects/` and over those modified in the last 6 hours (three rounds each), and reports files read, bytes read, seconds and the count of results with `ask_coverage_unknown` True. Task 6 repeats exactly this loop, so keep the loop text in the artifact. Change no source file.

Acceptance criteria:
- `./artifacts/t1-before.md` names the sweep command, its UTC start time, wall time in seconds, `ask_coverage.complete`, the `unknown_rows` count, the `unscanned_sources` count and `summary.counts`, plus the loop text and its files, bytes read, seconds and unknown count.
- It records the host load average (`cat /proc/loadavg`) read during the runs, because earlier runs on this host ranged from 52 s to 89 s with the same window.
- `git status` shows no change under `src/` or `tests/`.

AC ids (in source order):
T1.AC1: `./artifacts/t1-before.md` names the sweep command, its UTC start time, wall time in seconds, `ask_coverage.complete`, the `unknown_rows` count, the `unscanned_sources` count and `summary.counts`, plus the loop text and its files, bytes read, seconds and unknown count.
T1.AC2: It records the host load average (`cat /proc/loadavg`) read during the runs, because earlier runs on this host ranged from 52 s to 89 s with the same window.
T1.AC3: `git status` shows no change under `src/` or `tests/`.
Global constraints: - Scope: `src/superclaude/cli/sweep/probes.py`, one comment in `src/superclaude/cli/sweep/models.py`, `tests/sweep/`, `docs/user-guide/commands.md`, and this package's `./artifacts/`. Not `.claude/`, not `src/superclaude/core/WORKER-CONTRACT.md`, not `src/superclaude/cli/asks/`.
- The ask rules do not change: `detect_asks`, `has_human_reply`, `_tail_from_bytes` and its `ask_coverage_unknown` formula stay as they are. Only how many bytes are read above 4 MiB, and what is said when a bound stops the read, changes.
- A file up to `TRANSCRIPT_TAIL` (4 MiB, value unchanged) is read whole as PR 1259 does (decision D1 of the source): its `tail_complete` and `first_record_ts` do not change.
- Proposed values, to be measured and not promised: chunk 1 MiB, per-file byte cap 32 MiB. The 90 s sweep time budget (`Budget`) does not change.
- Tasks 2 to 7 edit files under `src/`, `tests/` or `docs/` and wait for the owner's go through COORD-IronClaude; Task 1 is read-only.
- Large-file tests patch the limits small with `monkeypatch.setattr(probes, ..., raising=False)` (for example `TRANSCRIPT_TAIL` 64 KiB, `TRANSCRIPT_CHUNK` 16 KiB, `TRANSCRIPT_SCAN_CAP` 256 KiB) so no test writes a file over a few hundred KiB; the real limits are pinned by `test_byte_limits_are_pinned`.
- Optional per-file cache keyed by path, size and mtime: not built here; the owner decides after Task 6 (recommended only if the 90 s budget is missed).
- No paid run. Gates: `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint`, `uv run ruff format --check src/ tests/`, `make test`, and the read-only sweep of Task 6.
- Delivery is outside the tasks: a separate branch from `origin/integration` named under the worktree rules, a pull request only through `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude (never SuperClaude-Org), no merge by the agent, no issue close, `.dev/tasks` staged, nothing under `.claude/`.
- The goal is per file: the scan-wide `ask_coverage.complete` stays False while any file is unknown or unscanned, whatever the cause, and this plan does not promise it becomes True. Found, not changed: coverage also counts other projects' transcripts (a separate decision for the owner).
- UNVERIFIED until Task 6 measures it: how many of the 345 transcripts over 4 MiB on this host (of 1,847 measured on 2026-12-11) become known, and the wall time.
Start sha: ddf27415b19ebf142e5887e8530dc131300af15f
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/measure-loop.py b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/measure-loop.py
new file mode 100644
index 000000000..34f4db74b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/measure-loop.py
@@ -0,0 +1,68 @@
+"""Transcript read cost loop (Task 1 and Task 6 of the backward-scan plan). Read only.
+
+Replaces builtins.open with a wrapper that adds up the bytes each read() returns, calls
+superclaude.cli.sweep.probes.read_transcript_tail over the transcripts of the project folders
+with IronClaude in the name under ~/.claude/projects/ (set "all") and over those modified in the
+last 6 hours (set "recent"), three rounds each, and prints one JSON line per set and round.
+"""
+
+import builtins
+import json
+import sys
+import time
+from pathlib import Path
+
+from superclaude.cli.sweep import probes
+
+home = Path.home() / ".claude" / "projects"
+files = sorted(p for d in home.iterdir() if "IronClaude" in d.name for p in d.glob("*.jsonl"))
+now = time.time()
+sets = {"all": files, "recent": [p for p in files if now - p.stat().st_mtime < 6 * 3600]}
+
+counter = {"bytes": 0, "opens": 0}
+real_open = builtins.open
+
+
+class Counting:
+    def __init__(self, handle):
+        self._h = handle
+
+    def read(self, *a):
+        data = self._h.read(*a)
+        counter["bytes"] += len(data)
+        return data
+
+    def __getattr__(self, name):
+        return getattr(self._h, name)
+
+    def __enter__(self):
+        self._h.__enter__()
+        return self
+
+    def __exit__(self, *a):
+        return self._h.__exit__(*a)
+
+
+def counting_open(*a, **k):
+    handle = real_open(*a, **k)
+    mode = a[1] if len(a) > 1 else k.get("mode", "r")
+    if "b" in mode:
+        counter["opens"] += 1
+        return Counting(handle)
+    return handle
+
+
+builtins.open = counting_open
+rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 3
+for name, paths in sets.items():
+    for r in range(1, rounds + 1):
+        counter["bytes"] = counter["opens"] = 0
+        unknown = cut = 0
+        t0 = time.perf_counter()
+        for p in paths:
+            tail = probes.read_transcript_tail(p)
+            unknown += bool(tail.ask_coverage_unknown)
+            cut += not tail.tail_complete
+        dt = time.perf_counter() - t0
+        print(json.dumps({"set": name, "round": r, "files": len(paths), "bytes_read": counter["bytes"],
+                          "seconds": round(dt, 2), "ask_coverage_unknown": unknown, "cut_reads": cut}))
diff --git a/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t1-before.md b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t1-before.md
new file mode 100644
index 000000000..347940989
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t1-before.md
@@ -0,0 +1,106 @@
+# Task 1: before-state of the transcript read cost and of one read-only sweep (unchanged code)
+
+Branch `ironbelly/issue-1142-bscan` at `68b0ad5cf` (origin/integration, window `TRANSCRIPT_TAIL = 4 MiB`, no change to `src/` or `tests/`).
+
+## 1. Read-only sweep
+
+| Item | Value |
+|---|---|
+| Command | `uv run superclaude sweep run --output <this checkout>/.dev/sweeps/probe-backward-before` (timed with `date +%s%N` around the whole command) |
+| Start (UTC) | 2026-12-11T17:02:48Z |
+| Wall time | 81.8 s (exit code 0; the report's own `collected` window is 17:02:48Z to 17:04:08Z) |
+| `ask_coverage.complete` | false |
+| `unknown_rows` | 11 |
+| `unscanned_sources` | 0 |
+| `summary.counts` | {"waiting on a person":13,"stalled (proved)":0,"fenced":0,"working":0,"finished":1,"idle":0,"person session (active)":0,"could not determine":1295} |
+| Load average (1, 5, 15 min) at start / end | 7.60 7.90 7.29 / 11.22 8.72 7.62 (read with `cat /proc/loadavg`; earlier runs on this host ranged from 52 s to 89 s with the same window) |
+
+## 2. Byte-counting read loop
+
+Loop text: `./artifacts/measure-loop.py` (reproduced below; Task 6 runs the same file). Command: `PYTHONDONTWRITEBYTECODE=1 uv run python -I <package>/artifacts/measure-loop.py 3`. Load average at the loop's start / end: 10.73 8.66 7.60 / 10.87 10.25 8.37.
+
+| Set | Round | Files | Bytes read | Seconds | `ask_coverage_unknown` True | Cut reads (`tail_complete` False) |
+|---|---|---|---|---|---|---|
+| all | 1 | 1855 | 3754444294 | 38.7 | 23 | 351 |
+| all | 2 | 1855 | 3754444294 | 37.24 | 23 | 351 |
+| all | 3 | 1855 | 3754491674 | 37.45 | 23 | 351 |
+| recent | 1 | 34 | 110427025 | 1.26 | 0 | 20 |
+| recent | 2 | 34 | 110427025 | 1.21 | 0 | 20 |
+| recent | 3 | 34 | 110427025 | 1.23 | 0 | 20 |
+
+"all" = every transcript of the project folders with IronClaude in the name under `~/.claude/projects/`; "recent" = those modified in the last 6 hours. Bytes are what `read()` returned through a `builtins.open` wrapper on binary opens.
+
+Reading of the numbers (facts only): 351 of 1,855 transcripts are read cut (over 4 MiB) and 23 of them are `ask_coverage_unknown` True (cut, no person's reply in the 4 MiB tail); the 20 cut reads among the recent files are all known. The sweep itself reports 11 unknown rows over every project folder it scanned (the loop covers only the IronClaude folders).
+
+## Loop text (`./artifacts/measure-loop.py`)
+
+```python
+"""Transcript read cost loop (Task 1 and Task 6 of the backward-scan plan). Read only.
+
+Replaces builtins.open with a wrapper that adds up the bytes each read() returns, calls
+superclaude.cli.sweep.probes.read_transcript_tail over the transcripts of the project folders
+with IronClaude in the name under ~/.claude/projects/ (set "all") and over those modified in the
+last 6 hours (set "recent"), three rounds each, and prints one JSON line per set and round.
+"""
+
+import builtins
+import json
+import sys
+import time
+from pathlib import Path
+
+from superclaude.cli.sweep import probes
+
+home = Path.home() / ".claude" / "projects"
+files = sorted(p for d in home.iterdir() if "IronClaude" in d.name for p in d.glob("*.jsonl"))
+now = time.time()
+sets = {"all": files, "recent": [p for p in files if now - p.stat().st_mtime < 6 * 3600]}
+
+counter = {"bytes": 0, "opens": 0}
+real_open = builtins.open
+
+
+class Counting:
+    def __init__(self, handle):
+        self._h = handle
+
+    def read(self, *a):
+        data = self._h.read(*a)
+        counter["bytes"] += len(data)
+        return data
+
+    def __getattr__(self, name):
+        return getattr(self._h, name)
+
+    def __enter__(self):
+        self._h.__enter__()
+        return self
+
+    def __exit__(self, *a):
+        return self._h.__exit__(*a)
+
+
+def counting_open(*a, **k):
+    handle = real_open(*a, **k)
+    mode = a[1] if len(a) > 1 else k.get("mode", "r")
+    if "b" in mode:
+        counter["opens"] += 1
+        return Counting(handle)
+    return handle
+
+
+builtins.open = counting_open
+rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 3
+for name, paths in sets.items():
+    for r in range(1, rounds + 1):
+        counter["bytes"] = counter["opens"] = 0
+        unknown = cut = 0
+        t0 = time.perf_counter()
+        for p in paths:
+            tail = probes.read_transcript_tail(p)
+            unknown += bool(tail.ask_coverage_unknown)
+            cut += not tail.tail_complete
+        dt = time.perf_counter() - t0
+        print(json.dumps({"set": name, "round": r, "files": len(paths), "bytes_read": counter["bytes"],
+                          "seconds": round(dt, 2), "ask_coverage_unknown": unknown, "cut_reads": cut}))
+```

Delta diff from the previous reviewed tree (empty on the first review): 

Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
