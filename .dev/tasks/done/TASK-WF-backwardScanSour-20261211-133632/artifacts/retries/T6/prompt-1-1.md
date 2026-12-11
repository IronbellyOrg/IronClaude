ca152d521f5bc35b73370ef73454d6262b0efdb9
Review one task for spec compliance.

Task brief: ## Task 6: Measure the after-state and write the comparison with the before-state

Depends on: Task 5

Repeat the measurements of Task 1 on the changed code, with the same sweep command (`--output <this checkout>/.dev/sweeps/probe-backward-after`), the same timing and the same byte-counting loop text from `./artifacts/t1-before.md`, and write `./artifacts/t6-after.md` with the two states side by side. State how many transcripts above 4 MiB became known and how many still hit the byte cap, report the load average, and add `ask_coverage.complete` with, for every unknown row and every `claude project ` unscanned source left, its cause (a cap hit, a budget skip, or a row of another project). If the sweep exceeded 90 s or showed a time-budget `unscanned` row, first count the JSON parses of one capped file with the same `_json_or_none` counter as Task 3 and report it, then report the numbers and pick the largest `TRANSCRIPT_SCAN_CAP` that fits (change that constant in `src/superclaude/cli/sweep/probes.py` and its pin in `tests/sweep/test_probes_allowlist.py` together) and rerun. Restate the cache recommendation of the Constraints in the light of these numbers.

Acceptance criteria:
- `./artifacts/t6-after.md` compares before and after for every item of `./artifacts/t1-before.md` (sweep time, `complete`, unknown rows, unscanned sources, counts, files, bytes read, seconds), reports any change in `summary.counts` and describes it rather than hiding it, and does not promise a result the numbers do not show.
- The file names the cause of every remaining unknown row and unscanned ask source, or says it could not be established.
- It lists every file the time budget skipped with its modification time, and says whether a session modified in the last 6 hours was skipped; if one was, it recommends reading newest files first as a separate decision for the owner (the read order in this plan does not change) (INV-010).
- The final sweep run stayed under 90 s with no time-budget `unscanned` row; if it did not, the file says so plainly and names the cap chosen. It ends with one line: cache recommended or not, and why.

AC ids (in source order):
T6.AC1: `./artifacts/t6-after.md` compares before and after for every item of `./artifacts/t1-before.md` (sweep time, `complete`, unknown rows, unscanned sources, counts, files, bytes read, seconds), reports any change in `summary.counts` and describes it rather than hiding it, and does not promise a result the numbers do not show.
T6.AC2: The file names the cause of every remaining unknown row and unscanned ask source, or says it could not be established.
T6.AC3: It lists every file the time budget skipped with its modification time, and says whether a session modified in the last 6 hours was skipped; if one was, it recommends reading newest files first as a separate decision for the owner (the read order in this plan does not change) (INV-010).
T6.AC4: The final sweep run stayed under 90 s with no time-budget `unscanned` row; if it did not, the file says so plainly and names the cap chosen. It ends with one line: cache recommended or not, and why.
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
Start sha: ca152d521f5bc35b73370ef73454d6262b0efdb9
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-after.md b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-after.md
new file mode 100644
index 000000000..5d7318560
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-after.md
@@ -0,0 +1,78 @@
+# Task 6: after-state of the transcript read cost and of one read-only sweep, next to the before-state
+
+Branch `ironbelly/issue-1142-bscan`, changed code (backward chunked read, chunk 1 MiB, cap 32 MiB, whole read up to 4 MiB; Tasks 3 to 5 done). Before-state: `./t1-before.md` (unchanged code at `68b0ad5cf`). One sweep and three loop rounds per state; nothing here is an average over many runs.
+
+## 1. Read-only sweep, side by side
+
+| Item | Before (`./t1-before.md`) | After |
+|---|---|---|
+| Command | `uv run superclaude sweep run --output <checkout>/.dev/sweeps/probe-backward-before` | the same, with `.../probe-backward-after` (metadata in `./t6-sweep-meta.txt`) |
+| Start (UTC) | 2026-12-11T17:02:48Z | 2026-12-11T17:27:58Z |
+| Wall time (`date +%s%N` around the command) | 81.8 s | 80.24 s (exit code 0; report window 17:27:58Z to 17:29:17Z) |
+| `ask_coverage.complete` | false | **true** |
+| `unknown_rows` | 11 | 0 |
+| `excluded_rows` (stale rule, issue 1285) | 8 | 0 |
+| `unscanned_sources` (ask sources) | 0 | 0 |
+| Time-budget `unscanned` rows | 0 | 0 |
+| `scan cap` rows | not applicable | 0 |
+| Load average at start / end | 7.60 7.90 7.29 / 11.22 8.72 7.62 | 6.79 6.49 6.97 / 8.63 7.28 7.22 |
+| `summary.counts` | waiting on a person 13, finished 1, could not determine 1295 | waiting on a person 10, finished 1, could not determine 1300 (all other classes 0 in both) |
+
+The sweep stayed under 90 s with no time-budget `unscanned` row. Earlier runs on this host ranged from 52 s to 89 s with the same window, so 80 s is inside that range and leaves about 10 s of headroom, not a wide margin.
+
+### The change in `summary.counts`, described
+
+Waiting on a person fell by 3 (13 to 10) and could not determine rose by 5 (1295 to 1300). Row by row (`orca:` rows are Orca terminals, `transcript:` rows are sessions seen only through their transcript):
+
+- Four rows went from waiting on a person (open dispatch ask, "the worker moved on") to could not determine: `orca:ctx_21af52abf9d4` (ask of 2026-11-08), `orca:ctx_6c922cf310da` (2026-11-17), `orca:ctx_ca1933dec970` (2026-11-05) and `transcript:aeed9574-5824-4173-83b1-f4c5a27a1fd1` (2026-11-04).
+- One row went the other way: `transcript:a690e3fd-fcbb-48e6-84c2-82975e501eb4` went from could not determine to waiting on a person, with an open marker ask dated 2026-12-11T17:18:57Z, which is activity after the before-sweep started.
+- Two rows exist only in the after-sweep (`transcript:0a779430-0cd9-4d19-b0af-d68d8b07e97e`, `transcript:e02c6971-d867-44d1-bee4-af113ce660a5`, both could not determine): sessions that appeared in the 25 minutes between the two runs.
+- Net: waiting 13 - 4 + 1 = 10; could not determine 1295 + 4 - 1 + 2 = 1300. The two sweeps ran 25 minutes apart on a live host, so a difference in a live session's row is not by itself caused by the code change.
+
+Cause of the four rows that stopped waiting, checked in the transcripts (`/tmp` script reading the files read-only): in each of the four sessions a person's reply lies after the ask and inside the last 1 MiB of the file (for example the session of `ctx_21af52abf9d4` is 50,574,070 bytes and its last person's reply starts at byte 50,381,956, about 192 KB from the end; the other three are 11.2 MB, 20.2 MB and 11.5 MB with the last reply 33 KB, 208 KB and 558 KB from the end). The new read stops at the chunk that holds that reply, so the old ask, which was in the old 4 MiB tail but is not in the new data, must lie before that chunk (the position of each ask itself was not printed). The old 4 MiB tail still held it, and `detect_asks` settles a dispatch or selection ask only by its own tool result (`src/superclaude/cli/sweep/asks.py` `_dispatch_asks`, `_selection_asks`), not by a later person's reply, so the old code reported it as open. This is a real behaviour change, not noise: an unanswered dispatch ask that lies before the last person's reply of a long transcript is no longer reported. The ask rules were not changed (plan constraint); the effect follows from reading less far back. All four asks are weeks old and the worker moved on in each. The plan's own premise (`has_human_reply` docstring: a person's reply "settles every ask before it") holds for marker asks but not for dispatch and selection asks, so this is a decision for the owner, not something this task changes.
+
+## 2. Byte-counting read loop, same file (`./measure-loop.py`), side by side
+
+Command: `PYTHONDONTWRITEBYTECODE=1 uv run python -I <package>/artifacts/measure-loop.py 3` (output in `./t6-loop.txt`). Load average at the loop's start / end: before 10.73 8.66 7.60 / 10.87 10.25 8.37; after 11.43 8.19 7.52 / 7.48 7.76 7.44.
+
+| Set | Round | Files (before / after) | Bytes read (before / after) | Seconds (before / after) | `ask_coverage_unknown` True (before / after) | Cut reads (before / after) |
+|---|---|---|---|---|---|---|
+| all | 1 | 1855 / 1857 | 3754444294 / 2826990320 | 38.7 / 30.59 | 23 / 0 | 351 / 330 |
+| all | 2 | 1855 / 1857 | 3754444294 / 2826990320 | 37.24 / 31.0 | 23 / 0 | 351 / 330 |
+| all | 3 | 1855 / 1857 | 3754491674 / 2826990320 | 37.45 / 29.06 | 23 / 0 | 351 / 330 |
+| recent | 1 | 34 / 36 | 110427025 / 49216746 | 1.26 / 0.63 | 0 / 0 | 20 / 20 |
+| recent | 2 | 34 / 36 | 110427025 / 49216746 | 1.21 / 0.64 | 0 / 0 | 20 / 20 |
+| recent | 3 | 34 / 36 | 110427025 / 49216746 | 1.23 / 0.64 | 0 / 0 | 20 / 20 |
+
+The file counts differ by 2 (all) and 2 (recent) because new transcripts appeared in the 25 minutes between the measurements. The change reads fewer bytes in total (about 25 % fewer for "all"), because a file whose last chunk holds a person's reply is read in 1 MiB instead of 4 MiB, and about 20 % less time (30 s against 37.5 s for "all", measured under a different host load, so the time ratio is indicative only).
+
+## 3. How the transcripts above 4 MiB are read now (`./t6-classify.py`, output `./t6-classify.txt`)
+
+| Item | Value |
+|---|---|
+| Transcripts in the "all" set / above 4 MiB | 1857 / 351 |
+| Read back to byte 0 (`tail_complete` True) | 21 |
+| Stopped at a chunk holding a person's reply | 330 |
+| Hit the 32 MiB cap (the case that gets a `claude project ... scan cap` row) | 0 |
+| Largest transcript | 160.1 MiB |
+| Seconds for the 351 files | 9.35 |
+
+Before the change, 23 reads of the "all" set were `ask_coverage_unknown` True (the loop above), all of them among the 351 cut reads. Now none is. Per-file results of the before-state were not saved, so which of the 23 became which of the 21 byte-0 reads cannot be matched one to one; the totals are what the two runs show (the sets also differ by 2 new files).
+
+## 4. Remaining unknown rows and unscanned sources, with cause
+
+- Unknown rows: 0 (before: 11). Nothing to explain. Excluded rows went from 8 to 0 as well: the stale rule of issue 1285 leaves a row out of ask coverage (`report._ask_coverage` docstring), and with no row left unknown none is left to exclude (inferred from that docstring and the counts, not checked row by row).
+- `claude project ` unscanned sources: 0 (no cap hit). Transcript `unscanned` rows: 0 (no budget skip, no conflict).
+- Other unscanned sources left in the sweep are `contract ...` rows (worktree removed, contract gone; outside root); they are not ask sources and are unchanged between the two sweeps.
+
+## 5. Time budget
+
+No file was skipped by the time budget in the after-sweep (0 time-budget rows), so there is no list of skipped files and no session modified in the last 6 hours was skipped. No read-newest-first recommendation is needed. Because the sweep was not over 90 s and showed no time-budget row, no JSON-parse count of a capped file was needed and `TRANSCRIPT_SCAN_CAP` stays at 32 MiB (no file hit it).
+
+## 6. What these numbers do not show
+
+- One sweep per state, 25 minutes apart, on a live host whose other load changed (the load averages are listed above). A single run is not a distribution; earlier runs on this host spread over 52 s to 89 s.
+- `ask_coverage.complete` is true here because this host, in this run, has no unknown row and no unscanned ask source. The plan does not promise it stays true: a transcript over 32 MiB without a person's reply, or a slower run that hits the 90 s budget, makes it false again by the named rows of Task 4.
+- The four rows of section 1 changed class because of the shorter read (decision for the owner, see section 1).
+
+Cache recommendation: not recommended, because the sweep stayed under 90 s with no time-budget row and the transcript read now costs fewer bytes than before; revisit only if a future run misses the 90 s budget.
diff --git a/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-classify.py b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-classify.py
new file mode 100644
index 000000000..48dc784e1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-classify.py
@@ -0,0 +1,34 @@
+"""Task 6: how each transcript above 4 MiB is read after the change. Read only.
+
+Over the same "all" set as measure-loop.py (the project folders with IronClaude in the name under
+~/.claude/projects/), for every file larger than TRANSCRIPT_TAIL it reads the file with
+superclaude.cli.sweep.probes.read_transcript_tail and prints one JSON object: how many ended at
+byte 0, how many stopped at a person's reply, how many hit the byte cap (the case that gets the
+"scan cap" source row), and the largest file. Files over the cap are listed with their size.
+"""
+
+import json
+import time
+from pathlib import Path
+
+from superclaude.cli.sweep import probes
+
+home = Path.home() / ".claude" / "projects"
+files = sorted(p for d in home.iterdir() if "IronClaude" in d.name for p in d.glob("*.jsonl"))
+big = [p for p in files if p.stat().st_size > probes.TRANSCRIPT_TAIL]
+out = {"files": len(files), "over_tail": len(big), "reached_byte_0": 0, "stopped_at_reply": 0, "cap_hit": 0}
+cap_files = []
+t0 = time.perf_counter()
+for p in big:
+    tail = probes.read_transcript_tail(p)
+    if tail.tail_complete:
+        out["reached_byte_0"] += 1
+    elif tail.ask_coverage_unknown or not tail.readable:
+        out["cap_hit"] += 1
+        cap_files.append((p.stat().st_size, p.name))
+    else:
+        out["stopped_at_reply"] += 1
+out["seconds"] = round(time.perf_counter() - t0, 2)
+out["largest_mib"] = round(max((p.stat().st_size for p in big), default=0) / 1048576, 1)
+out["cap_files_mib"] = [(round(s / 1048576, 1), n[:8]) for s, n in sorted(cap_files, reverse=True)]
+print(json.dumps(out))
diff --git a/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-classify.txt b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-classify.txt
new file mode 100644
index 000000000..636a02e61
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-classify.txt
@@ -0,0 +1 @@
+{"files": 1857, "over_tail": 351, "reached_byte_0": 21, "stopped_at_reply": 330, "cap_hit": 0, "seconds": 9.35, "largest_mib": 160.1, "cap_files_mib": []}
diff --git a/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-loop.txt b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-loop.txt
new file mode 100644
index 000000000..5e7eab60f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-loop.txt
@@ -0,0 +1,8 @@
+load_start=11.43 8.19 7.52
+{"set": "all", "round": 1, "files": 1857, "bytes_read": 2826990320, "seconds": 30.59, "ask_coverage_unknown": 0, "cut_reads": 330}
+{"set": "all", "round": 2, "files": 1857, "bytes_read": 2826990320, "seconds": 31.0, "ask_coverage_unknown": 0, "cut_reads": 330}
+{"set": "all", "round": 3, "files": 1857, "bytes_read": 2826990320, "seconds": 29.06, "ask_coverage_unknown": 0, "cut_reads": 330}
+{"set": "recent", "round": 1, "files": 36, "bytes_read": 49216746, "seconds": 0.63, "ask_coverage_unknown": 0, "cut_reads": 20}
+{"set": "recent", "round": 2, "files": 36, "bytes_read": 49216746, "seconds": 0.64, "ask_coverage_unknown": 0, "cut_reads": 20}
+{"set": "recent", "round": 3, "files": 36, "bytes_read": 49216746, "seconds": 0.64, "ask_coverage_unknown": 0, "cut_reads": 20}
+load_end=7.48 7.76 7.44
diff --git a/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-sweep-meta.txt b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-sweep-meta.txt
new file mode 100644
index 000000000..840ce3889
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t6-sweep-meta.txt
@@ -0,0 +1,2 @@
+start_utc=2026-12-11T17:27:58Z load_start=6.79 6.49 6.97
+rc=0 wall_s=8024e-2 load_end=8.63 7.28 7.22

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
