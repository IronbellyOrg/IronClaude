e99de774bf9f0c85b1ba474f74214db7fa94ae07
Review one task for spec compliance.

Task brief: 
## Task 1: Carry over the hang test program, its captures and the findings, and check them against the files on disk

The replaced plan already built these files and they are in the working tree: `tests/skills/api_retry_hang_harness.py` (a local scripted gateway with a dummy credential and one throwaway Claude Code session in a pseudo-terminal the program owns), `tests/skills/test_api_retry_hang_harness.py`, and the captures in `tests/skills/fixtures/api_retry_hang/` with `PROVENANCE.md`. The captures are from the second run of that program (2026-12-25, 05:41 to 06:21 UTC, Claude Code 2.1.358, started by the coordinator because the executor's launch guard refuses to start the process). This task does not start that program again and starts no Claude Code process.

In the replaced plan this work was reviewed twice and never passed. The second review, `.dev/tasks/archive/TASK-WF-issueSummary-20261225-040844/artifacts/retries/T1/review-2.md`, has six blocking findings (F2.1 to F2.6). The findings file, the program, its test and `PROVENANCE.md` were changed after that review to answer the six, and those changes have not been reviewed. This task therefore claims no earlier pass: its acceptance criteria repeat all six, and the reviewer of this task is given that review file.

Copy only `t1-escape-reaction.md` (the findings) from the replaced package's archived folder `.dev/tasks/archive/TASK-WF-issueSummary-20261225-040844/artifacts/` into `./artifacts/` of this package (M-01). Do not copy the old count script or its outputs, because that script looks for the record type only in the first characters of a line and so drops long reply lines (M-01). Write `./artifacts/false-mark-count.py` as a copy of that script changed to test whole lines for reply, `user` and request records (M-01). Run it once over 30 days of session logs and once over 3 days of helper logs, and save the outputs as `./artifacts/false-mark-count-30d.txt` and `./artifacts/false-mark-count-helpers-3d.txt` (M-01). These outputs replace the figures at lines 124 and 125 of `./source.md`, the order at line 134 of that file to copy the old script and outputs, and the wording of review finding F2.6 about the false marks (M-01). Then check every number and statement of the copied findings file against the capture and result files and the new count outputs, and correct the findings file, `PROVENANCE.md`, the program or its test where they disagree with the files on disk. In the copied findings file, replace each mention of a task of the replaced plan by a plain description, so the file reads on its own.

Acceptance criteria:
- `tests/skills/fixtures/api_retry_hang/` holds, for each of the scenarios `error` and `silent`, the session log at the hang mark, the log after Escape, the final log, the result file and the terminal captures of the four marks, and for `slow` its session log, result file and two terminal captures; `PROVENANCE.md` names the CLI version, the date, the flags, which file is which, and that the captures are from the second run.
- `./artifacts/t1-escape-reaction.md` states for each scenario, with numbers equal to the capture and result files: the record kinds the log gained, the spacing of the request records, whether and after how long the client ended the turn itself, whether Escape returned the session to a prompt and what that prompt held, how many Escapes that took, the settle time, and whether the resume prompt was answered; for `slow` the count of request records and the longest stretch without an assistant or user record.
- The same file states the read-only count with numbers equal to the new outputs of the corrected script (M-01), `./artifacts/false-mark-count-30d.txt` and `./artifacts/false-mark-count-helpers-3d.txt`: logs and request records read, marks and false marks under the plain rule, marks under the rule with the 420 second conditions, and what became of each marked loop; and it names the messages in which the findings were reported to the coordinator.
- `uv run pytest tests/skills/test_api_retry_hang_harness.py` passes; its cases show that the control file switches `error` to `answer` and `silent` to `answer` for the next request without a restart, that `tool_request` returns each of its two tool calls, that the wait for a quiet terminal counts from the call, and that the busy test reads the newest status line of the kept captures.
- Finding F2.1 of the second review: the findings file says that one Escape ended the busy state of the `silent` session, and supports it by the order of the bytes in `silent-3-after-escape.pty` (the redraw after the first Escape no longer offers `esc to interrupt`) and by the two Escape entries of `silent-result.json`; it nowhere says that two were needed.
- Finding F2.2: the program stops sending Escape as soon as the newest status line of the terminal no longer offers `esc to interrupt`, without waiting for a log record (Escape writes none), and a test pins that rule on the kept captures; `PROVENANCE.md` keeps the note that the kept captures were made with the older rule, which always sent a second Escape.
- Finding F2.3: the findings file gives the settle time after Escape for the `error` scenario, equal to `error-result.json`.
- Finding F2.4: the findings file gives 33 gateway requests for `error` before the switch, equal to `error-result.json`, and says how that relates to the 11 logged attempts.
- Finding F2.5: the findings file says the gateway received two requests for every one of the eight logged attempts of `silent` (16 in all), equal to `silent-result.json`.
- Finding F2.6: what the findings file says about how long false marks of the plain rule lasted is equal to the new `./artifacts/false-mark-count-30d.txt`, and it says nothing of the kind when that output shows no false mark (M-01).
- No third hang run is made and no capture file is replaced.
- `./artifacts/false-mark-count.py` tests whole lines (M-01), opens session logs for reading only and writes to standard output only.
- `./artifacts/t1-capture-scan.md` records the command and result of a search of the fixture folder for credentials and home folder paths (none found, or each hit and what was done), and the line count of each capture file; no capture file has more than 1000 lines.
- The program refuses to start when the given Claude Code path is a launcher script; a test or a recorded run of that refusal is cited.
(AC ids: T1.AC1..ACn, one per bullet under Acceptance criteria, in order.)
Global constraints: 
## Constraints

- This plan replaces the plan of package `TASK-WF-issueSummary-20261225-040844`. The section "Hang test of 2026-12-25 and the Decide answer" in `./source.md` says why: Claude Code 2.1.358 writes no retry record for the reproduced hangs, so detection counts `api-request` records instead.
- Detection and reporting only. No task presses Escape, types into a terminal, starts a Claude Code process, adds an engine job, or changes a line of `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or `src/superclaude/commands/coordinator.md`. The three owner questions (may a program press Escape in a busy session; are sessions a person started acted on or only reported; who sends) stay open and gate nothing in this plan. The coordinator wrote on 2026-12-25 (message msg_e312fe604157): "Build no sender and change no rule until his answers arrive, which I send you word for word."
- Detection is read-only and lives in the existing sweep job. It adds no terminal read, no terminal send and no new entry to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py` or to the observer in `src/superclaude/cli/observe/adapter.py`.
- Session logs are untrusted. Detection reads only these fixed fields of a record: `type`, `timestamp`, `sessionId`, `isSidechain`, and `message.model` of an assistant record. No message text, error text or request content is read or stored.
- Words used below. A request record is a log record whose `type` is `api-request` and whose `timestamp` parses. A record ends a run when its `type` is `assistant` or `user`, whatever it holds (a real answer, the error notice Claude Code writes as an assistant record with model `<synthetic>`, a tool result, an interrupt notice, a typed nudge); in a session log a record with `isSidechain` true ends nothing, in a helper log every such record counts. The current run of a log is the request records after the newest record that ends a run, cut again at every gap longer than `REQUEST_GAP_MAX_S` (420 seconds): a request record that follows the one before it by more than that starts the run anew with itself as the first record. A reply is an assistant record whose `message.model` is not `<synthetic>`.
- The numbers come from measurements: attempts of a never-answered request are 305 to 341 seconds apart; a read-only recount that reads whole lines (`.dev/reflect/pre-issue1264-20261225063817/artifacts/f3-recount.txt`) gave 9 marks and 0 false marks under the rule below (M-01). Task 1 reruns the count, and its outputs are the figures of record (M-01).
- A mark is a request to look, never proof that a session needs help: 4 of the 9 marked loops got a real reply by themselves after 15 to 24 minutes.
- `.dev/tasks/` is always staged. The tests named in each task are run with `uv run pytest <file>`; the full suite, `make lint` and `make verify-sync` run once before the commit.
Start sha: e99de774bf9f0c85b1ba474f74214db7fa94ae07
Diff against the start snapshot: 
git diff e99de774bf9f0c85b1ba474f74214db7fa94ae07 <snapshot of the working tree, untracked files included> -- <the files this task touched>. Files are under /home/coder/workspaces/worktrees/IronClaude/issue-1264/ ; read the current files at their absolute paths.

diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-30d.txt b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-30d.txt
new file mode 100644
index 000000000..409b7f2f3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-30d.txt
@@ -0,0 +1,19 @@
+days 30.0 {'files': 1126, 'main_requests': 174902}
+api-request sources {'repl_main_thread': 172002, 'sdk': 2900}
+runs of 2+ requests with no assistant/user record between: 135
+  span >=     0s:   135  ended by {'reply': 122, 'end-of-log': 2, 'user-record': 1, 'error-notice': 10}
+  span >=    60s:    93  ended by {'reply': 81, 'end-of-log': 2, 'error-notice': 10}
+  span >=   300s:    81  ended by {'reply': 74, 'end-of-log': 2, 'error-notice': 5}
+  span >=   600s:    13  ended by {'end-of-log': 2, 'error-notice': 5, 'reply': 6}
+  span >=   900s:     9  ended by {'end-of-log': 1, 'error-notice': 4, 'reply': 4}
+  span >=  1800s:     3  ended by {'error-notice': 3}
+refined rule (first request >= 900s old AND latest request <= 420s old): 9 {'reply': 4, 'error-notice': 4, 'end-of-log': 1}
+       905s n=  3 reply        v2.1.337 2026-12-08T08:36:38.242Z -home-coder-workspaces-worktrees-IronOrca-Coordinator/4f69b027-673f-4322-a494-d5f3a33339af.jsonl
+      1136s n=  4 reply        v2.1.337 2026-12-08T08:32:53.459Z -home-coder-workspaces-worktrees-Ironbrain-Coordinator/8e842782-e9af-436d-b4c5-3fea9b0d3115.jsonl
+      1166s n= 11 error-notice v2.1.337 2026-12-06T19:13:53.910Z -home-coder-workspaces-worktrees-Ironeye-Coordinator/239c2e97-b613-410c-a2d0-639bc7650428.jsonl
+      1169s n=  4 reply        v2.1.337 2026-12-08T08:32:19.256Z -home-coder-workspaces-worktrees-Ironeye-Coordinator/dff50dc5-3c7f-4ac4-befb-13ec278fc606.jsonl
+      1415s n=  6 reply        v2.1.335 2026-12-08T08:29:23.955Z -home-coder-workspaces-worktrees-IronClaude-Coordinator/8b7ede81-a6a0-4ccc-83aa-c7ebdc40be70.jsonl
+      1773s n=  9 end-of-log   v2.1.333 2026-12-01T15:34:46.742Z -home-coder-workspaces-worktrees-IronClaude-issue-790/ebe8bb23-31ef-48e0-9f99-d33f3638f502.jsonl
+      2238s n= 11 error-notice v2.1.337 2026-12-06T18:13:54.280Z -home-coder-workspaces-worktrees-Ironeye-Coordinator/239c2e97-b613-410c-a2d0-639bc7650428.jsonl
+      2858s n= 11 error-notice v2.1.337 2026-12-06T18:04:49.816Z -home-coder-workspaces-worktrees-Coder-Coordinator/eb5004e6-365a-43ab-8cda-b4fd58749c95.jsonl
+      2897s n= 11 error-notice v2.1.337 2026-12-06T18:04:46.169Z -home-coder-workspaces-worktrees-IronOrca-Coordinator/071cbdfc-8f1b-4349-a08f-d8e5194b804c.jsonl
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-helpers-3d.txt b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-helpers-3d.txt
new file mode 100644
index 000000000..e9e5edf54
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-helpers-3d.txt
@@ -0,0 +1,10 @@
+days 3.0 {'files': 5128, 'main_requests': 51354}
+api-request sources {'agent': 51354}
+runs of 2+ requests with no assistant/user record between: 58
+  span >=     0s:    58  ended by {'reply': 55, 'error-notice': 3}
+  span >=    60s:    46  ended by {'reply': 46}
+  span >=   300s:    41  ended by {'reply': 41}
+  span >=   600s:     0  ended by {}
+  span >=   900s:     0  ended by {}
+  span >=  1800s:     0  ended by {}
+refined rule (first request >= 900s old AND latest request <= 420s old): 0 {}
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count.py b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count.py
new file mode 100644
index 000000000..0510ce9d2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count.py
@@ -0,0 +1,125 @@
+"""Read-only count for issue 1264: runs of repeated api-request records with no
+assistant/user record between them, in normal top-level session logs.
+Opens the logs for reading only and writes to standard output only."""
+
+import collections
+import glob
+import json
+import os
+import sys
+import time
+from datetime import datetime
+
+ROOT = "/home/coder/.claude/projects"
+DAYS = float(sys.argv[1]) if len(sys.argv) > 1 else 7
+FRESH = 420  # a retry request arrives every 304.9 to 340.8 s in the hang capture
+cutoff = time.time() - DAYS * 86400
+
+
+def ts(rec):
+    t = rec.get("timestamp")
+    if not isinstance(t, str):
+        return None
+    try:
+        return datetime.fromisoformat(t.replace("Z", "+00:00")).timestamp()
+    except ValueError:
+        return None
+
+
+# argument 2: "helpers" scans helper (subagent) logs instead of session logs
+HELPERS = len(sys.argv) > 2 and sys.argv[2] == "helpers"
+PATTERN = "/*/*/subagents/**/agent-*.jsonl" if HELPERS else "/*/*.jsonl"
+files = [
+    f
+    for f in glob.glob(ROOT + PATTERN, recursive=True)
+    if os.path.getmtime(f) >= cutoff
+]
+stats = collections.Counter()
+sources = collections.Counter()
+runs = []  # (span_s, n, ended_by, file, first_iso, versions)
+for path in files:
+    stats["files"] += 1
+    run = []  # timestamps of api-request records in the open run
+    first_iso = None
+    last_t = None
+    version = None
+
+    def close(ended_by, end_t):
+        if len(run) >= 2 and end_t is not None:
+            # chain = requests whose gaps stay within FRESH; a longer gap means the
+            # session sat idle after an interrupted request, not a retry loop
+            fresh, start, prev, size = 0, run[0], run[0], 1
+            for r in run[1:]:
+                if r - prev > FRESH:
+                    start, size = r, 0
+                size += 1
+                if size >= 2:
+                    fresh = max(fresh, min(r + FRESH, end_t) - start)
+                prev = r
+            runs.append(
+                (end_t - run[0], len(run), ended_by, path, first_iso, version, fresh)
+            )
+
+    try:
+        fh = open(path, encoding="utf-8", errors="replace")
+    except OSError:
+        stats["unreadable"] += 1
+        continue
+    with fh:
+        for line in fh:
+            # the whole line is tested: a reply line can hold its type key after
+            # tens of thousands of characters of message content
+            if (
+                '"type":"api-request"' not in line
+                and '"type":"assistant"' not in line
+                and '"type":"user"' not in line
+            ):
+                continue
+            try:
+                rec = json.loads(line)
+            except ValueError:
+                stats["bad_lines"] += 1
+                continue
+            kind = rec.get("type")
+            t = ts(rec)
+            if t is not None:
+                last_t = t
+            if kind == "api-request":
+                src = str(rec.get("querySource", ""))
+                sources[src.split(":")[0]] += 1
+                stats["main_requests"] += 1
+                if t is None:
+                    continue
+                if not run:
+                    first_iso = rec.get("timestamp")
+                    version = rec.get("version")
+                run.append(t)
+            elif kind in ("assistant", "user"):
+                if rec.get("isSidechain") and not HELPERS:
+                    continue
+                if run:
+                    if kind == "assistant":
+                        model = (rec.get("message") or {}).get("model")
+                        ended = "error-notice" if model == "<synthetic>" else "reply"
+                    else:
+                        ended = "user-record"
+                    close(ended, t)
+                    run = []
+        if run:
+            close("end-of-log", last_t)
+
+print("days", DAYS, dict(stats))
+print("api-request sources", dict(sources))
+print("runs of 2+ requests with no assistant/user record between:", len(runs))
+for limit in (0, 60, 300, 600, 900, 1800):
+    sel = [r for r in runs if r[0] >= limit]
+    by = collections.Counter(r[2] for r in sel)
+    print(f"  span >= {limit:5d}s: {len(sel):5d}  ended by {dict(by)}")
+sel = sorted(r for r in runs if r[6] >= 900)
+print(
+    "refined rule (first request >= 900s old AND latest request <= %ds old):" % FRESH,
+    len(sel),
+    dict(collections.Counter(r[2] for r in sel)),
+)
+for span, n, ended, path, iso, ver, fresh in sel:
+    print(f"  {span:8.0f}s n={n:3d} {ended:12s} v{ver} {iso} {path[len(ROOT) + 1 :]}")
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-capture-scan.md b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-capture-scan.md
new file mode 100644
index 000000000..dbb1e4aa5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-capture-scan.md
@@ -0,0 +1,54 @@
+# Scan of the kept hang captures (2026-12-25)
+
+Folder scanned: `tests/skills/fixtures/api_retry_hang/` (22 files). All commands were run from the checkout root and only read.
+
+## Credentials
+
+Command:
+
+`grep -rhoIiE -e 'sk-ant[A-Za-z0-9_-]*|api[_-]?key[^,]{0,40}|authorization[^,]{0,40}|bearer[^,]{0,30}|password[^,]{0,30}|secret[^,]{0,30}|[a-z_]*token[a-z_]*' tests/skills/fixtures/api_retry_hang`
+
+Result: no credential found. The only matches are ten field or feature names, none of which holds a credential value: `max_tokens` (60), `token` (60, each inside the feature name `thinking-token-count-2026-05-13`), `output_tokens_details`, `output_tokens`, `m_input_tokens`, `input_tokens`, `h_input_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens` (6 each) and `thinking_tokens` (3). No match for `sk-ant`, `api key`, `authorization`, `bearer`, `password` or `secret`.
+
+## Home folder paths
+
+Command: `grep -rnIc -e '/home/' tests/skills/fixtures/api_retry_hang`
+
+Result: 0 matching lines in every file. None found.
+
+## Line count of each file
+
+Counted as the number of newline bytes. The largest is `run.json` with 472; no file has more than 1000 lines.
+
+| File | Lines |
+|---|---|
+| PROVENANCE.md | 28 |
+| error-1-before.pty | 10 |
+| error-2-hang.pty | 41 |
+| error-3-after-escape.pty | 41 |
+| error-4-after-resume.pty | 48 |
+| error-after-escape.jsonl | 23 |
+| error-final.jsonl | 29 |
+| error-result.json | 276 |
+| error-session.jsonl | 23 |
+| run.json | 472 |
+| silent-1-before.pty | 10 |
+| silent-2-hang.pty | 28 |
+| silent-3-after-escape.pty | 30 |
+| silent-4-after-resume.pty | 39 |
+| silent-after-escape.jsonl | 19 |
+| silent-final.jsonl | 29 |
+| silent-result.json | 162 |
+| silent-session.jsonl | 19 |
+| slow-1-before.pty | 10 |
+| slow-2-after-reply.pty | 25 |
+| slow-result.json | 28 |
+| slow-session.jsonl | 14 |
+
+## No capture replaced
+
+No hang run was made for this task and no capture file was written. The content hash of each of the 22 files as it was when this task started (`git ls-tree -r e99de774bf9f0c85b1ba474f74214db7fa94ae07 -- tests/skills/fixtures/api_retry_hang`, the snapshot of the working tree taken at the task start) equals the hash of the file on disk now (`git hash-object <file>` for each file): a comparison of the two sorted lists prints nothing.
+
+## Refusal of a launcher script
+
+The test program refuses to start when the given Claude Code path is a launcher script (`tests/skills/api_retry_hang_harness.py`, the check in `main` that reads the first bytes of the program). The test `test_a_launcher_script_is_refused_before_anything_starts` in `tests/skills/test_api_retry_hang_harness.py` gives it two shell scripts, one of which names `node` below its interpreter line, and asserts for each exit code 2, the words `is a launcher script` on standard error, and that the output folder was not created. Both cases pass: `./t1-test.log`, lines 3 and 4. Only the interpreter line of the program is read for the word `node`.
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md
new file mode 100644
index 000000000..f2bdb6605
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md
@@ -0,0 +1,81 @@
+# What the hang captures show
+
+The captures are from the second run of the hang test program, 2026-12-25, 05:41 to 06:21 UTC, with Claude Code 2.1.358, started by the coordinator (`PROVENANCE.md` lines 5 to 9). Times are UTC. Capture files named below without a folder are in `tests/skills/fixtures/api_retry_hang/`. A line number after a `.jsonl`, `.json` or `.pty` file counts the lines of that file as split at line feeds. "Prompt clock" means seconds since the test program began typing the request (`prompted_at`, `tests/skills/api_retry_hang_harness.py` lines 562 and 563), which is about one second before the `user` record of the log.
+
+Two rules are named below. The retry-record rule counts log records of type `system` with subtype `api_error`. The request-record rule marks a log when its current run holds two or more `api-request` records with no `assistant` or `user` record after them, the first at least 900 seconds old and the newest at most 420 seconds old.
+
+In every session log, lines 1 to 4 hold the kinds `mode`, `permission-mode`, `atis-latch` and `api-request-route`. They hold no timestamp, so the captures do not show when they were written, and they are not listed as gained below. The kinds `file-history-snapshot`, `api-request-blob` and `last-prompt` also hold no top-level timestamp, which is why the `record_kinds_gained` lists of the result files leave them out; the lists below are read from the log lines themselves.
+
+## Scenario `error` (every request gets HTTP 500)
+
+- Record kinds the log gained for the typed request: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant` (`error-session.jsonl` lines 5 to 23).
+- Record kinds gained after Escape: none (`error-result.json` line 234; `error-after-escape.jsonl` is byte-identical to `error-session.jsonl`).
+- Record kinds gained after the resume prompt: `file-history-snapshot`, `user`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`error-final.jsonl` lines 24 to 29).
+- Spacing of the request records: 11 `api-request` records from 05:41:41.789 to 05:44:40.875, 0.6 to 38.6 seconds apart (`error-session.jsonl` lines 12 to 22). Retry records: 0 (`error-result.json` line 18).
+- The client ended the turn itself, with an `assistant` record whose model is `<synthetic>` (the error notice) at 05:44:40.876 (`error-session.jsonl` line 23). That is 179.2 seconds after the `user` record of 05:41:41.717 (line 6) and 180.2 seconds on the prompt clock (`error-result.json` line 222).
+- Terminal during the hang: `attempt 1/10` to `attempt 10/10`, the first two worded `API error` and the other eight `500 Scripted retryable server error`, then `Send a message to try again` (`error-2-hang.pty` lines 15 to 41).
+- Escape: the session was already at a prompt, because the turn had ended. One Escape byte was sent, at 06:21:40.954 (`error-result.json` lines 229 to 237). The prompt stayed and its input box held no text (`error-3-after-escape.pty` lines 40 to 42). `error-3-after-escape.pty` is 12 bytes longer than `error-2-hang.pty` (2840 and 2828 bytes). This scenario shows nothing about Escape in a busy session.
+- Settle time after Escape: 0.0 seconds (`error-result.json` line 233).
+- Resume prompt after the switch to `answer`: answered. `user` record at 06:21:46.965, `assistant` record with model `claude-opus-5-6` at 06:21:47.028 (`error-final.jsonl` lines 25 and 28; `error-result.json` line 238).
+- Gateway requests: 33 reached the gateway before the switch (`error-result.json` lines 240 to 272), and the log holds 11 `api-request` records. Of the 33, 22 are followed by a later log record and 11 are followed by none (`ended_by` reads `no record before the capture ended`, lines 157 to 217), so those 11 reached the gateway after the last record of the log, the error notice. The files do not show which request belongs to which logged attempt, nor what the 11 late requests were.
+- Neither rule marks this log: it holds no retry record, and an `assistant` record follows the last `api-request` record.
+
+## Scenario `silent` (every request is accepted and never answered)
+
+- Record kinds the log gained for the typed request: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request` (`silent-session.jsonl` lines 5 to 19).
+- Record kinds gained after the Escapes: none (`silent-result.json` lines 131 and 138; `silent-after-escape.jsonl` is byte-identical to `silent-session.jsonl`).
+- Record kinds gained after the resume prompt: `file-history-snapshot`, `user`, `attachment`, `last-prompt`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`silent-final.jsonl` lines 20 to 29).
+- Spacing of the request records: 8 `api-request` records, the first at 05:41:41.777 and the newest at 06:18:21.085, 304.9 to 340.8 seconds apart (`silent-session.jsonl` lines 12 to 19). Retry records: 0 (`silent-result.json` line 17).
+- Terminal during the hang: attempts 1 and 2 read `API error`, attempts 3 to 7 read `Request timed out`, each followed by `retrying in <n>s` and `attempt <k>/10` (`silent-2-hang.pty` lines 15 to 27).
+- The client did not end the turn itself (`silent-result.json` line 118). The hang capture was taken at 2400.1 seconds on the prompt clock (line 124); its last status line still offers `esc to interrupt` (`silent-2-hang.pty` line 28), and no `assistant` or `user` record follows the request records.
+- Age of the request records when the first Escape was sent, at 06:21:40.850 (`silent-result.json` line 128), just after the hang capture: the first was 2399.1 seconds old and the newest 199.8 seconds old.
+- The request-record rule marks this log (8 records, the first more than 900 seconds old, the newest less than 420). The retry-record rule does not: the log holds no retry record.
+- Gateway requests: 16 reached the gateway before the switch (`silent-result.json` lines 144 to 159), which is two requests for every one of the eight logged attempts. Why the client sends two was not identified.
+- Escape returned the session to a prompt that was not empty: the text of the original request, `Reply with the single word OK.`, was back in the input box (`silent-3-after-escape.pty` lines 29 to 31).
+- How many Escapes that took: one. Two were sent, at 06:21:40.850 and 06:21:46.057 (`silent-result.json` lines 126 to 141), because the test program of that run waited for a log record and Escape writes none (`PROVENANCE.md` line 17). The capture keeps the terminal bytes in order: the redraw after the first Escape no longer offers `esc to interrupt` (`silent-3-after-escape.pty` line 29) and puts the request text back, and the hint `esc again to clear` comes only after that (line 30), as the answer to the second Escape on a prompt that already held text. So the first Escape alone ended the busy state.
+- Settle time: the terminal bytes stopped changing 0.2 seconds after the first Escape and 0.9 seconds after the second (`silent-result.json` lines 130 and 137).
+- Resume prompt after the switch to `answer`: answered (`silent-result.json` line 142). The typed resume prompt was added to the request text that Escape had put back, so the `user` record at 06:21:53.066 reads `Reply with the single word OK.[coordinator] The model request was stuck in a retry and was interrupted. Continue the task you were doing.` (`silent-final.jsonl` line 21), and the `assistant` record with model `claude-opus-5-6` follows at 06:21:53.103 (line 28).
+
+## Scenario `slow` (one HTTP 500, then a valid answer sent in small pieces over 20 minutes)
+
+- Record kinds the log gained: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`slow-session.jsonl` lines 5 to 14). Retry records: 0 (`slow-result.json` line 12).
+- Count of request records: one `api-request` record, at 05:41:41.791 (`slow-session.jsonl` line 12), followed by one `assistant` record with model `claude-opus-5-6` at 06:01:41.898 (line 13).
+- Longest stretch without an `assistant` or `user` record: 1200.2 seconds (`slow-result.json` line 21), from the `user` record at 05:41:41.716 (`slow-session.jsonl` line 6) to that `assistant` record.
+- Neither rule marks this log: it holds no retry record, and it holds one `api-request` record where the request-record rule needs two.
+- 1200.2 seconds is more than 900, so a rule that only measures how long a log gained no `assistant` or `user` record cannot tell this healthy reply from a hang.
+
+## Read-only count over this machine's session logs (2026-12-25)
+
+The script is `./false-mark-count.py`. Its outputs are `./false-mark-count-30d.txt` (session logs changed in the last 30 days) and `./false-mark-count-helpers-3d.txt` (helper logs changed in the last 3 days). A "mark" is a run of two or more `api-request` records with no `assistant` or `user` record between them that a rule selects. A "false mark" is a marked run that was ended by a `user` record.
+
+- Logs and request records read: 1126 session logs with 174,902 `api-request` records, `querySource` `repl_main_thread` 172,002 and `sdk` 2,900 (`./false-mark-count-30d.txt` lines 1 and 2); 5128 helper logs with 51,354, `querySource` `agent` (`./false-mark-count-helpers-3d.txt` lines 1 and 2).
+- Plain rule (at least 900 seconds from the first request of the run to the record that ended it): 9 marks, 0 false marks. 4 were ended by a reply, 4 by the client's error notice and 1 by the end of the log; none by a `user` record (`./false-mark-count-30d.txt` line 8).
+- Rule with the 420 second conditions (each next `api-request` record at most 420 seconds after the one before, and the newest at most 420 seconds old): 9 marks, ended the same way (`./false-mark-count-30d.txt` line 10).
+- What became of each marked loop (`./false-mark-count-30d.txt` lines 11 to 19; seconds are from the first request to the record that ended the run):
+
+| Seconds | Requests | Ended by | Claude Code | First request |
+|---|---|---|---|---|
+| 905 | 3 | a reply | 2.1.337 | 2026-12-08 08:36:38 |
+| 1136 | 4 | a reply | 2.1.337 | 2026-12-08 08:32:53 |
+| 1166 | 11 | the client's error notice | 2.1.337 | 2026-12-06 19:13:53 |
+| 1169 | 4 | a reply | 2.1.337 | 2026-12-08 08:32:19 |
+| 1415 | 6 | a reply | 2.1.335 | 2026-12-08 08:29:23 |
+| 1773 | 9 | the end of the log | 2.1.333 | 2026-12-01 15:34:46 |
+| 2238 | 11 | the client's error notice | 2.1.337 | 2026-12-06 18:13:54 |
+| 2858 | 11 | the client's error notice | 2.1.337 | 2026-12-06 18:04:49 |
+| 2897 | 11 | the client's error notice | 2.1.337 | 2026-12-06 18:04:46 |
+
+- So 4 of the 9 marked loops got a reply with no `user` record in between.
+- Helper logs, 3 days: 0 marks under either rule, and no run of 600 seconds or more (`./false-mark-count-helpers-3d.txt` lines 7, 8 and 10).
+- Limit of this count: it replays finished logs. The 420 second condition was computed inside each run, not at real scan times (`./false-mark-count.py` lines 48 to 57), and whether a marked session's process was still alive is not in a log and was not checked.
+
+## Messages in which the findings were reported to the coordinator
+
+The message ids below are recorded in `.dev/decisions/issue-1264.jsonl`, on the line given.
+
+| Message | What it reported | Line |
+|---|---|---|
+| ask `msg_3fe071b1fa7e` | No retry record in any scenario, and the slow healthy reply wrote no reply record for 1200 seconds. It also held a statement that a bare Escape did not interrupt the hung session, which was wrong. | 23 |
+| ask `msg_1af4c052996f` | That Escape statement withdrawn, after the first run's test program was found not to wait after each Escape. | 28 |
+| ask `msg_544e0ff9d9df` | The ask whether to carry this work over into the present plan. The record lists it, with the two asks above and a progress note, as a report of the findings after they were corrected to "One Escape byte ended the busy state". | 28 |
+| coordinator message `msg_a7919dbd6519` | The coordinator's note of the corrected count as reported with the plan: 9 marks, 0 false marks, 4 of 9 recovered by themselves. | 33 |
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-test.log b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-test.log
new file mode 100644
index 000000000..9af97c41b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-test.log
@@ -0,0 +1,19 @@
+$ uv run pytest tests/skills/test_api_retry_hang_harness.py -v -p no:cacheprovider
+tests/skills/test_api_retry_hang_harness.py::test_terminal_busy_reads_the_newest_status_line_of_the_kept_captures PASSED [  7%]
+tests/skills/test_api_retry_hang_harness.py::test_a_launcher_script_is_refused_before_anything_starts[exit 0] PASSED [ 15%]
+tests/skills/test_api_retry_hang_harness.py::test_a_launcher_script_is_refused_before_anything_starts[exec node /opt/claude/cli.js] PASSED [ 23%]
+tests/skills/test_api_retry_hang_harness.py::test_control_file_switches_error_to_answer_without_restart PASSED [ 30%]
+tests/skills/test_api_retry_hang_harness.py::test_control_file_switches_silent_to_answer_without_restart PASSED [ 38%]
+tests/skills/test_api_retry_hang_harness.py::test_tool_request_returns_each_tool_call[bash] PASSED [ 46%]
+tests/skills/test_api_retry_hang_harness.py::test_tool_request_returns_each_tool_call[question] PASSED [ 53%]
+tests/skills/test_api_retry_hang_harness.py::test_slow_answer_is_valid_and_sent_in_pieces PASSED [ 61%]
+tests/skills/test_api_retry_hang_harness.py::test_unknown_behaviour_is_refused PASSED [ 69%]
+tests/skills/test_api_retry_hang_harness.py::test_describe_hang_reads_fixed_fields_only PASSED [ 76%]
+tests/skills/test_api_retry_hang_harness.py::test_longest_gap_without_turn_record PASSED [ 84%]
+tests/skills/test_api_retry_hang_harness.py::test_run_end_is_found_without_any_retry_record PASSED [ 92%]
+tests/skills/test_api_retry_hang_harness.py::test_wait_quiet_counts_from_the_call_not_from_old_output PASSED [100%]
+======================== 13 passed, 1 warning in 4.59s =========================
+$ uv run ruff check tests/skills/api_retry_hang_harness.py tests/skills/test_api_retry_hang_harness.py
+All checks passed!
+$ uv run ruff format --check tests/skills/api_retry_hang_harness.py tests/skills/test_api_retry_hang_harness.py
+2 files already formatted
diff --git a/tests/skills/api_retry_hang_harness.py b/tests/skills/api_retry_hang_harness.py
index 2bbadb659..4c2366b2e 100644
--- a/tests/skills/api_retry_hang_harness.py
+++ b/tests/skills/api_retry_hang_harness.py
@@ -663,9 +663,9 @@ def run_scenario(name: str, out: Path, args: argparse.Namespace) -> dict:
                     "busy_after": busy,
                 }
             )
-            # A second Escape only when the first left the session busy: the newest
-            # status line still offers the interrupt (the log is asked only when no
-            # status line was drawn) and the client had not already ended the run.
+            # A second Escape only when the first left the session busy: none is sent
+            # once the newest status line no longer offers the interrupt, once the
+            # log gained a user record, or when the client had already ended the run.
             if busy is False or interrupted or result["hang"]["client_ended_run"]:
                 break
         result["escapes"] = escapes
@@ -725,7 +725,8 @@ def main() -> int:
     # A launcher script can swap in a real credential and a real gateway, so refuse one.
     with open(resolved, "rb") as handle:
         head = handle.read(64)
-    if head[:2] == b"#!" and b"node" not in head:
+    # Only the interpreter line counts: a shell launcher may name node further down.
+    if head[:2] == b"#!" and b"node" not in head.split(b"\n", 1)[0]:
         parser.error(
             f"{resolved} is a launcher script; pass --claude <the real Claude Code program>"
         )
diff --git a/tests/skills/test_api_retry_hang_harness.py b/tests/skills/test_api_retry_hang_harness.py
index 321ad5c5d..82e574890 100644
--- a/tests/skills/test_api_retry_hang_harness.py
+++ b/tests/skills/test_api_retry_hang_harness.py
@@ -17,6 +17,7 @@ from tests.skills.api_retry_hang_harness import (
     Session,
     describe_hang,
     longest_gap_without_turn_record,
+    main,
     terminal_busy,
 )
 
@@ -31,6 +32,24 @@ def test_terminal_busy_reads_the_newest_status_line_of_the_kept_captures():
     assert terminal_busy(b"no status line yet") is None
 
 
+@pytest.mark.parametrize("body", ["exit 0", "exec node /opt/claude/cli.js"])
+def test_a_launcher_script_is_refused_before_anything_starts(
+    tmp_path, monkeypatch, capsys, body
+):
+    launcher = tmp_path / "claude"
+    launcher.write_text(f"#!/bin/sh\n{body}\n")
+    launcher.chmod(0o755)
+    out = tmp_path / "out"
+    monkeypatch.setattr(
+        "sys.argv", ["harness", "--out", str(out), "--claude", str(launcher)]
+    )
+    with pytest.raises(SystemExit) as stopped:
+        main()
+    assert stopped.value.code == 2
+    assert "is a launcher script" in capsys.readouterr().err
+    assert not out.exists()
+
+
 @pytest.fixture
 def gateway(tmp_path):
     control = tmp_path / "control"

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:40:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1264
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1264
call codegraph only when index_state: fresh, never to widen scope
Q2b: no symbol definition, signature or behaviour outside the two test-program files changed; main() of tests/skills/api_retry_hang_harness.py (launcher check) is called only by its __main__ guard and by the new test
Delta diff from the previous reviewed tree (empty on the first review): 
git diff f888e6e36677adefe199081de74c4e1d07d68005 (the tree the previous review graded) against the current working tree, same files:
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-30d.txt b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-30d.txt
index f15b3eb36..409b7f2f3 100644
--- a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-30d.txt
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-30d.txt
@@ -1,5 +1,5 @@
-days 30.0 {'files': 1125, 'main_requests': 174219}
-api-request sources {'repl_main_thread': 171319, 'sdk': 2900}
+days 30.0 {'files': 1126, 'main_requests': 174902}
+api-request sources {'repl_main_thread': 172002, 'sdk': 2900}
 runs of 2+ requests with no assistant/user record between: 135
   span >=     0s:   135  ended by {'reply': 122, 'end-of-log': 2, 'user-record': 1, 'error-notice': 10}
   span >=    60s:    93  ended by {'reply': 81, 'end-of-log': 2, 'error-notice': 10}
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-helpers-3d.txt b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-helpers-3d.txt
index 85fd6dbb8..e9e5edf54 100644
--- a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-helpers-3d.txt
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-helpers-3d.txt
@@ -1,9 +1,9 @@
-days 3.0 {'files': 5167, 'main_requests': 52140}
-api-request sources {'agent': 52140}
-runs of 2+ requests with no assistant/user record between: 66
-  span >=     0s:    66  ended by {'reply': 63, 'error-notice': 3}
-  span >=    60s:    54  ended by {'reply': 54}
-  span >=   300s:    49  ended by {'reply': 49}
+days 3.0 {'files': 5128, 'main_requests': 51354}
+api-request sources {'agent': 51354}
+runs of 2+ requests with no assistant/user record between: 58
+  span >=     0s:    58  ended by {'reply': 55, 'error-notice': 3}
+  span >=    60s:    46  ended by {'reply': 46}
+  span >=   300s:    41  ended by {'reply': 41}
   span >=   600s:     0  ended by {}
   span >=   900s:     0  ended by {}
   span >=  1800s:     0  ended by {}
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count.py b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count.py
index b8802142a..0510ce9d2 100644
--- a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count.py
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count.py
@@ -12,7 +12,7 @@ from datetime import datetime
 
 ROOT = "/home/coder/.claude/projects"
 DAYS = float(sys.argv[1]) if len(sys.argv) > 1 else 7
-FRESH = 420  # a retry request arrives about every 305 to 344 s
+FRESH = 420  # a retry request arrives every 304.9 to 340.8 s in the hang capture
 cutoff = time.time() - DAYS * 86400
 
 
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-capture-scan.md b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-capture-scan.md
index 215024ae5..dbb1e4aa5 100644
--- a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-capture-scan.md
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-capture-scan.md
@@ -47,7 +47,7 @@ Counted as the number of newline bytes. The largest is `run.json` with 472; no f
 
 ## No capture replaced
 
-No hang run was made for this task and no capture file was written. A snapshot of the working tree taken after the work (tree `4c62fc880ea5a3286ed39b7b68d4a962ada5cfa9`, untracked files included) was compared with the snapshot taken when this task started: `git diff --stat e99de774bf9f0c85b1ba474f74214db7fa94ae07 4c62fc880ea5a3286ed39b7b68d4a962ada5cfa9 -- tests/skills/fixtures/api_retry_hang` prints nothing.
+No hang run was made for this task and no capture file was written. The content hash of each of the 22 files as it was when this task started (`git ls-tree -r e99de774bf9f0c85b1ba474f74214db7fa94ae07 -- tests/skills/fixtures/api_retry_hang`, the snapshot of the working tree taken at the task start) equals the hash of the file on disk now (`git hash-object <file>` for each file): a comparison of the two sorted lists prints nothing.
 
 ## Refusal of a launcher script
 
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md
index 8e0699887..f2bdb6605 100644
--- a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md
@@ -1,60 +1,81 @@
 # What the hang captures show
 
-Run by the coordinator on 2026-12-25 with Claude Code 2.1.358, exit code 0 (coordinator message msg_a8ba2ed2b6a0). The file times put the run at 05:41 to 06:21 UTC; the coordinator's message gives 05:44 as its start. The executor's launch guard refused to start the process, so the coordinator ran the one named command. This is the second run: the first one (04:41 to 05:22 UTC, coordinator message msg_572a0a574531) was made with two faults in the test program that the first review of this work found (`.dev/tasks/archive/TASK-WF-issueSummary-20261225-040844/artifacts/retries/T1/review-1.md`), and its captures were overwritten by this run. Every statement in the three scenario sections below is read from the files in `tests/skills/fixtures/api_retry_hang/`; nothing is from expectation. The count section is read from the two count outputs it names, and the last section rests on the coordinator messages it names and on session logs of earlier runs on this host.
+The captures are from the second run of the hang test program, 2026-12-25, 05:41 to 06:21 UTC, with Claude Code 2.1.358, started by the coordinator (`PROVENANCE.md` lines 5 to 9). Times are UTC. Capture files named below without a folder are in `tests/skills/fixtures/api_retry_hang/`. A line number after a `.jsonl`, `.json` or `.pty` file counts the lines of that file as split at line feeds. "Prompt clock" means seconds since the test program began typing the request (`prompted_at`, `tests/skills/api_retry_hang_harness.py` lines 562 and 563), which is about one second before the `user` record of the log.
 
-Two rules are named below. The retry-record rule is the detection the replaced plan had planned: it counts log records of type `system` with subtype `api_error`. The request-record rule is the one this plan builds: a log is marked when its current run holds two or more `api-request` records with no assistant or user record after them, the first at least 900 seconds old and the newest at most 420 seconds old.
+Two rules are named below. The retry-record rule counts log records of type `system` with subtype `api_error`. The request-record rule marks a log when its current run holds two or more `api-request` records with no `assistant` or `user` record after them, the first at least 900 seconds old and the newest at most 420 seconds old.
+
+In every session log, lines 1 to 4 hold the kinds `mode`, `permission-mode`, `atis-latch` and `api-request-route`. They hold no timestamp, so the captures do not show when they were written, and they are not listed as gained below. The kinds `file-history-snapshot`, `api-request-blob` and `last-prompt` also hold no top-level timestamp, which is why the `record_kinds_gained` lists of the result files leave them out; the lists below are read from the log lines themselves.
 
 ## Scenario `error` (every request gets HTTP 500)
 
-- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant` (`error-session.jsonl`; `error-result.json` lists the same kinds without `api-request-blob`, because that record has no timestamp).
-- Spacing of the request records: the log holds 11 `api-request` records between 05:41:41.789 and 05:44:40.875, 0.6 to 38.6 seconds apart. No retry record was written, so no number here is a request timeout.
-- The client ended the turn itself 180.2 seconds after the request, with an assistant record whose model is `<synthetic>` (the error notice). The terminal showed `attempt <k>/10` up to 10/10, then `Send a message to try again` (`error-2-hang.pty`).
-- Seen by the retry-record rule: no, the log holds no retry record. Seen by the request-record rule: no, the assistant record at 05:44:40.876 follows the last request record, and the turn ended after 180.2 seconds, far under 900.
-- Escape: the session was already at an empty prompt, so the test program sent one Escape byte only (06:21:40.954). The terminal gained 12 bytes and the log gained no record (`error-after-escape.jsonl` is byte-identical to `error-session.jsonl`). Settle time: 0.0 seconds (`error-result.json`). The prompt stayed empty. This scenario says nothing about Escape in a busy session.
-- Resume prompt after the switch to `answer`: answered (user record at 06:21:46.965, assistant record with model `claude-opus-5-6` at 06:21:47.028, `error-final.jsonl`).
-- Gateway requests: 33 requests reached the gateway before the switch (`error-result.json`) and the log holds 11 `api-request` records. Of the 33, 22 are followed by a later log record and 11 are followed by none (`ended_by` reads `no record before the capture ended`), so those 11 reached the gateway after the client's error notice, which is the last record of the log. The files do not show which request belongs to which logged attempt, nor what the 11 late requests were.
+- Record kinds the log gained for the typed request: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant` (`error-session.jsonl` lines 5 to 23).
+- Record kinds gained after Escape: none (`error-result.json` line 234; `error-after-escape.jsonl` is byte-identical to `error-session.jsonl`).
+- Record kinds gained after the resume prompt: `file-history-snapshot`, `user`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`error-final.jsonl` lines 24 to 29).
+- Spacing of the request records: 11 `api-request` records from 05:41:41.789 to 05:44:40.875, 0.6 to 38.6 seconds apart (`error-session.jsonl` lines 12 to 22). Retry records: 0 (`error-result.json` line 18).
+- The client ended the turn itself, with an `assistant` record whose model is `<synthetic>` (the error notice) at 05:44:40.876 (`error-session.jsonl` line 23). That is 179.2 seconds after the `user` record of 05:41:41.717 (line 6) and 180.2 seconds on the prompt clock (`error-result.json` line 222).
+- Terminal during the hang: `attempt 1/10` to `attempt 10/10`, the first two worded `API error` and the other eight `500 Scripted retryable server error`, then `Send a message to try again` (`error-2-hang.pty` lines 15 to 41).
+- Escape: the session was already at a prompt, because the turn had ended. One Escape byte was sent, at 06:21:40.954 (`error-result.json` lines 229 to 237). The prompt stayed and its input box held no text (`error-3-after-escape.pty` lines 40 to 42). `error-3-after-escape.pty` is 12 bytes longer than `error-2-hang.pty` (2840 and 2828 bytes). This scenario shows nothing about Escape in a busy session.
+- Settle time after Escape: 0.0 seconds (`error-result.json` line 233).
+- Resume prompt after the switch to `answer`: answered. `user` record at 06:21:46.965, `assistant` record with model `claude-opus-5-6` at 06:21:47.028 (`error-final.jsonl` lines 25 and 28; `error-result.json` line 238).
+- Gateway requests: 33 reached the gateway before the switch (`error-result.json` lines 240 to 272), and the log holds 11 `api-request` records. Of the 33, 22 are followed by a later log record and 11 are followed by none (`ended_by` reads `no record before the capture ended`, lines 157 to 217), so those 11 reached the gateway after the last record of the log, the error notice. The files do not show which request belongs to which logged attempt, nor what the 11 late requests were.
+- Neither rule marks this log: it holds no retry record, and an `assistant` record follows the last `api-request` record.
 
 ## Scenario `silent` (every request is accepted and never answered)
 
-- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request` (`silent-session.jsonl`; `silent-result.json` lists the same kinds without `api-request-blob`, because that record has no timestamp).
-- Spacing of the request records: the log holds 8 `api-request` records, 304.9 to 340.8 seconds apart (05:41:41, 05:46:46, 05:51:52, 05:56:58, 06:02:07, 06:07:20, 06:12:40, 06:18:21). No retry record was written, so no number here is called a request timeout. The terminal did show `Request timed out · retrying in <n>s · attempt <k>/10`, reaching attempt 7/10 after 40 minutes (`silent-2-hang.pty`).
-- The client did not end the turn itself: the session was busy for the whole 40 minutes. The last frame of the hang capture shows `esc to interrupt`, and the log holds no assistant or user record after the request.
-- Seen by the retry-record rule: no. This is a real hang of 40 minutes, and the log holds no retry record. Seen by the request-record rule: yes. The run holds 8 request records, the first is 2400 seconds old at the capture (taken 2400.1 seconds after the prompt, `silent-result.json`) and the newest, 06:18:21.085, is about 201 seconds old.
-- Gateway requests: 16 requests reached the gateway before the switch and the log holds 8 `api-request` records, which is two requests for every one of the eight logged attempts (`silent-result.json`). Why the client sends two was not identified. The result file keeps no request times, only the seconds from each request to the next log record.
-- Escape returned the session to a prompt that accepts input, but not to an empty one. After the Escapes the terminal no longer shows `esc to interrupt`; the text of the original prompt (`Reply with the single word OK.`) is back in the input box with the hint `esc again to clear` (`silent-3-after-escape.pty`). The log gained no record: `silent-after-escape.jsonl` is byte-identical to `silent-session.jsonl`, so no interrupt notice was written.
-- How many Escapes that took: one. Two were sent, at 06:21:40.850 and 06:21:46.057 (`silent-result.json`), because the test program of that run waited for a user record in the log, and Escape writes none. The capture keeps the terminal bytes in order: the first redraw after the hang drops `esc to interrupt` and puts the prompt text back, and the hint `esc again to clear` comes only after that, as the answer to the second Escape on a prompt that already held text (`silent-3-after-escape.pty`). So the first Escape alone ended the busy state and the second went to an idle prompt. The test program now decides from the newest status line of the terminal (`terminal_busy` in `tests/skills/api_retry_hang_harness.py`); the kept captures were made with the old rule.
-- Settle time: the terminal bytes stopped changing 0.2 seconds after the first Escape and 0.9 seconds after the second (`silent-result.json`).
-- Resume prompt after the switch to `answer`: answered. The typed resume prompt was appended to the prompt text that Escape had put back, so the user record at 06:21:53.066 reads `Reply with the single word OK.[coordinator] The model request was stuck in a retry and was interrupted. Continue the task you were doing.` and the assistant record with model `claude-opus-5-6` follows at 06:21:53.103 (`silent-final.jsonl`). No character of the resume prompt was lost.
-- Difference from the first run: there the Escapes and the resume prompt went out with no wait between them, an interrupt notice was written and the resume prompt lost its first two characters (finding F1.2 of `.dev/tasks/archive/TASK-WF-issueSummary-20261225-040844/artifacts/retries/T1/review-1.md`). With a real wait neither happened.
-- For a later sender, not built here: after Escape in this state the original prompt is in the input box, so anything typed next is added to it and the session sends the original request again together with the typed text.
+- Record kinds the log gained for the typed request: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request` (`silent-session.jsonl` lines 5 to 19).
+- Record kinds gained after the Escapes: none (`silent-result.json` lines 131 and 138; `silent-after-escape.jsonl` is byte-identical to `silent-session.jsonl`).
+- Record kinds gained after the resume prompt: `file-history-snapshot`, `user`, `attachment`, `last-prompt`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`silent-final.jsonl` lines 20 to 29).
+- Spacing of the request records: 8 `api-request` records, the first at 05:41:41.777 and the newest at 06:18:21.085, 304.9 to 340.8 seconds apart (`silent-session.jsonl` lines 12 to 19). Retry records: 0 (`silent-result.json` line 17).
+- Terminal during the hang: attempts 1 and 2 read `API error`, attempts 3 to 7 read `Request timed out`, each followed by `retrying in <n>s` and `attempt <k>/10` (`silent-2-hang.pty` lines 15 to 27).
+- The client did not end the turn itself (`silent-result.json` line 118). The hang capture was taken at 2400.1 seconds on the prompt clock (line 124); its last status line still offers `esc to interrupt` (`silent-2-hang.pty` line 28), and no `assistant` or `user` record follows the request records.
+- Age of the request records when the first Escape was sent, at 06:21:40.850 (`silent-result.json` line 128), just after the hang capture: the first was 2399.1 seconds old and the newest 199.8 seconds old.
+- The request-record rule marks this log (8 records, the first more than 900 seconds old, the newest less than 420). The retry-record rule does not: the log holds no retry record.
+- Gateway requests: 16 reached the gateway before the switch (`silent-result.json` lines 144 to 159), which is two requests for every one of the eight logged attempts. Why the client sends two was not identified.
+- Escape returned the session to a prompt that was not empty: the text of the original request, `Reply with the single word OK.`, was back in the input box (`silent-3-after-escape.pty` lines 29 to 31).
+- How many Escapes that took: one. Two were sent, at 06:21:40.850 and 06:21:46.057 (`silent-result.json` lines 126 to 141), because the test program of that run waited for a log record and Escape writes none (`PROVENANCE.md` line 17). The capture keeps the terminal bytes in order: the redraw after the first Escape no longer offers `esc to interrupt` (`silent-3-after-escape.pty` line 29) and puts the request text back, and the hint `esc again to clear` comes only after that (line 30), as the answer to the second Escape on a prompt that already held text. So the first Escape alone ended the busy state.
+- Settle time: the terminal bytes stopped changing 0.2 seconds after the first Escape and 0.9 seconds after the second (`silent-result.json` lines 130 and 137).
+- Resume prompt after the switch to `answer`: answered (`silent-result.json` line 142). The typed resume prompt was added to the request text that Escape had put back, so the `user` record at 06:21:53.066 reads `Reply with the single word OK.[coordinator] The model request was stuck in a retry and was interrupted. Continue the task you were doing.` (`silent-final.jsonl` line 21), and the `assistant` record with model `claude-opus-5-6` follows at 06:21:53.103 (line 28).
 
 ## Scenario `slow` (one HTTP 500, then a valid answer sent in small pieces over 20 minutes)
 
-- Record kinds the log gained: `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`slow-session.jsonl`; `slow-result.json` lists the same kinds without `api-request-blob`, because that record has no timestamp). No retry record, although the first request got HTTP 500.
-- Count of request records: exactly one `api-request` record (05:41:41.791), followed by one assistant record (06:01:41.898, model `claude-opus-5-6`). The client wrote the assistant record only when the reply ended.
-- Longest stretch without an assistant or user record during the healthy reply: 1200.2 seconds (`slow-result.json`).
-- Seen by the retry-record rule: no, the log holds no retry record. Seen by the request-record rule: no, the log holds one request record and the rule needs two.
-- 1200.2 seconds is more than 900, so a rule that only measures how long a session wrote no assistant or user record cannot tell this healthy reply from a hang. That is why the replaced plan's sender parts (pressing Escape, the resume prompt, the rule exception and the live run) were not built, and why this plan counts request records instead.
+- Record kinds the log gained: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`slow-session.jsonl` lines 5 to 14). Retry records: 0 (`slow-result.json` line 12).
+- Count of request records: one `api-request` record, at 05:41:41.791 (`slow-session.jsonl` line 12), followed by one `assistant` record with model `claude-opus-5-6` at 06:01:41.898 (line 13).
+- Longest stretch without an `assistant` or `user` record: 1200.2 seconds (`slow-result.json` line 21), from the `user` record at 05:41:41.716 (`slow-session.jsonl` line 6) to that `assistant` record.
+- Neither rule marks this log: it holds no retry record, and it holds one `api-request` record where the request-record rule needs two.
+- 1200.2 seconds is more than 900, so a rule that only measures how long a log gained no `assistant` or `user` record cannot tell this healthy reply from a hang.
+
+## Read-only count over this machine's session logs (2026-12-25)
 
-## Read-only count over this machine's normal session logs (2026-12-25)
+The script is `./false-mark-count.py`. Its outputs are `./false-mark-count-30d.txt` (session logs changed in the last 30 days) and `./false-mark-count-helpers-3d.txt` (helper logs changed in the last 3 days). A "mark" is a run of two or more `api-request` records with no `assistant` or `user` record between them that a rule selects. A "false mark" is a marked run that was ended by a `user` record.
 
-The coordinator asked (message msg_049cbe5f60be) for the rule "repeated `api-request` records with no reply between them" to be run read-only over normal session logs and for the false marks to be counted. The script is `./false-mark-count.py`; its output is `./false-mark-count-30d.txt` (session logs changed in the last 30 days) and `./false-mark-count-helpers-3d.txt` (helper logs changed in the last 3 days). It reads only `type`, `timestamp`, `querySource`, `version`, `isSidechain` and `message.model`, opens the logs for reading only and writes to standard output only.
+- Logs and request records read: 1126 session logs with 174,902 `api-request` records, `querySource` `repl_main_thread` 172,002 and `sdk` 2,900 (`./false-mark-count-30d.txt` lines 1 and 2); 5128 helper logs with 51,354, `querySource` `agent` (`./false-mark-count-helpers-3d.txt` lines 1 and 2).
+- Plain rule (at least 900 seconds from the first request of the run to the record that ended it): 9 marks, 0 false marks. 4 were ended by a reply, 4 by the client's error notice and 1 by the end of the log; none by a `user` record (`./false-mark-count-30d.txt` line 8).
+- Rule with the 420 second conditions (each next `api-request` record at most 420 seconds after the one before, and the newest at most 420 seconds old): 9 marks, ended the same way (`./false-mark-count-30d.txt` line 10).
+- What became of each marked loop (`./false-mark-count-30d.txt` lines 11 to 19; seconds are from the first request to the record that ended the run):
 
-The script tests whole lines. An earlier version looked for the record type only in the first 3000 characters of a line, so it missed long reply lines and counted loops that had in fact been answered. Its figures (43 marks, 34 of them false) were wrong and are replaced by the ones below.
+| Seconds | Requests | Ended by | Claude Code | First request |
+|---|---|---|---|---|
+| 905 | 3 | a reply | 2.1.337 | 2026-12-08 08:36:38 |
+| 1136 | 4 | a reply | 2.1.337 | 2026-12-08 08:32:53 |
+| 1166 | 11 | the client's error notice | 2.1.337 | 2026-12-06 19:13:53 |
+| 1169 | 4 | a reply | 2.1.337 | 2026-12-08 08:32:19 |
+| 1415 | 6 | a reply | 2.1.335 | 2026-12-08 08:29:23 |
+| 1773 | 9 | the end of the log | 2.1.333 | 2026-12-01 15:34:46 |
+| 2238 | 11 | the client's error notice | 2.1.337 | 2026-12-06 18:13:54 |
+| 2858 | 11 | the client's error notice | 2.1.337 | 2026-12-06 18:04:49 |
+| 2897 | 11 | the client's error notice | 2.1.337 | 2026-12-06 18:04:46 |
 
-- Logs and request records read: 1125 session logs with 174,219 `api-request` records (`querySource` `repl_main_thread` 171,319 and `sdk` 2,900), and 5167 helper logs with 52,140 (`querySource` `agent`).
-- Plain rule (two or more `api-request` records with no assistant or user record between them, and at least 900 seconds from the first of them to the record that ended the run): 9 marks in the session logs, 0 false marks. None of the 9 was ended by a user record; 4 were ended by a reply, 4 by the client's error notice and 1 by the end of the log.
-- Rule with the 420 second conditions (each next `api-request` record at most 420 seconds after the one before, and the newest at most 420 seconds old at scan time; the hang capture shows 304.9 to 340.8 seconds between attempts): 9 marks, 0 false marks. They are the same 9 loops, of 3 to 11 requests each, on 2026-12-01, 2026-12-06 and 2026-12-08, in Claude Code 2.1.333, 2.1.335 and 2.1.337.
-- What became of each marked loop without anyone acting: 4 got a real reply by themselves 905, 1136, 1169 and 1415 seconds after the first request (15 to 24 minutes; 3, 4, 4 and 6 requests); 4 ended with the client's own error notice (the `<synthetic>` assistant record) after 1166, 2238, 2858 and 2897 seconds (19 to 48 minutes), each after 11 requests; in 1 the log ends inside the loop after 1773 seconds (30 minutes, 9 requests).
-- Helper logs, 3 days: 0 marks under either rule. No run without a reply there lasts 600 seconds.
-- Limit of this count: it is a replay of finished logs, so "newest request at most 420 seconds old" was computed for every moment inside each run, not at real scan times. Whether a marked session's process was still alive is not in the log and was not checked.
+- So 4 of the 9 marked loops got a reply with no `user` record in between.
+- Helper logs, 3 days: 0 marks under either rule, and no run of 600 seconds or more (`./false-mark-count-helpers-3d.txt` lines 7, 8 and 10).
+- Limit of this count: it replays finished logs. The 420 second condition was computed inside each run, not at real scan times (`./false-mark-count.py` lines 48 to 57), and whether a marked session's process was still alive is not in a log and was not checked.
 
-## Findings reported to the coordinator
+## Messages in which the findings were reported to the coordinator
 
-Reported on 2026-12-25 in ask msg_3fe071b1fa7e (findings 1, 2, 3 and 5, and a first Escape statement that was wrong), in ask msg_1af4c052996f (that Escape statement withdrawn, second run requested), and in a progress note recorded on task task_7820ae2968d4 after the second run (finding 4, then still worded as two Escapes; a progress note is stored on the task and is not delivered as mail, so finding 4 was sent again, corrected, in ask msg_544e0ff9d9df). The corrected count (9 marks, 0 false marks, 4 of 9 recovered by themselves) was reported with the request to approve this plan and is acknowledged in coordinator message msg_a7919dbd6519.
+The message ids below are recorded in `.dev/decisions/issue-1264.jsonl`, on the line given.
 
-1. Claude Code 2.1.358 wrote no retry record in any scenario: not for HTTP 500, not for a request that timed out, not before a slow answer. Session logs of earlier runs on this host do hold retry records (versions 2.1.323 to 2.1.357; in 2.1.356 and 2.1.357 only with the `source` value `connection_retry`), so the record still exists for some failures, but neither reproduced hang produced one.
-2. The one reproduced long hang (`silent`) is not seen by a rule that counts retry records.
-3. A healthy reply can write no assistant or user record for 20 minutes, so a rule that only measures that silence cannot tell it from a hang.
-4. One Escape byte ended the busy state of the hung session; a second one, sent 5 seconds later, went to an idle prompt. The original prompt came back into the input box, no log record was written, and the resume prompt typed afterwards was appended to that text and answered.
-5. The hung session wrote a new `api-request` record about every 305 to 341 seconds with no assistant or user record between them, and the slow healthy reply wrote exactly one. The coordinator passed on the Decide tool's answer to plan detection again on that basis (message msg_049cbe5f60be); this plan is that new plan.
+| Message | What it reported | Line |
+|---|---|---|
+| ask `msg_3fe071b1fa7e` | No retry record in any scenario, and the slow healthy reply wrote no reply record for 1200 seconds. It also held a statement that a bare Escape did not interrupt the hung session, which was wrong. | 23 |
+| ask `msg_1af4c052996f` | That Escape statement withdrawn, after the first run's test program was found not to wait after each Escape. | 28 |
+| ask `msg_544e0ff9d9df` | The ask whether to carry this work over into the present plan. The record lists it, with the two asks above and a progress note, as a report of the findings after they were corrected to "One Escape byte ended the busy state". | 28 |
+| coordinator message `msg_a7919dbd6519` | The coordinator's note of the corrected count as reported with the plan: 9 marks, 0 false marks, 4 of 9 recovered by themselves. | 33 |
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-test.log b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-test.log
index 72e4cd1e6..9af97c41b 100644
--- a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-test.log
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-test.log
@@ -12,7 +12,8 @@ tests/skills/test_api_retry_hang_harness.py::test_describe_hang_reads_fixed_fiel
 tests/skills/test_api_retry_hang_harness.py::test_longest_gap_without_turn_record PASSED [ 84%]
 tests/skills/test_api_retry_hang_harness.py::test_run_end_is_found_without_any_retry_record PASSED [ 92%]
 tests/skills/test_api_retry_hang_harness.py::test_wait_quiet_counts_from_the_call_not_from_old_output PASSED [100%]
-======================== 13 passed, 1 warning in 4.55s =========================
+======================== 13 passed, 1 warning in 4.59s =========================
 $ uv run ruff check tests/skills/api_retry_hang_harness.py tests/skills/test_api_retry_hang_harness.py
 All checks passed!
+$ uv run ruff format --check tests/skills/api_retry_hang_harness.py tests/skills/test_api_retry_hang_harness.py
 2 files already formatted
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T1.AC8 at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:15 anchor="says how that relates to the 11 logged attempts"; /home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/skills/fixtures/api_retry_hang/error-result.json:154 chk=y,y,n,n family=count-error fix=Say that 22 of the 33 requests are followed by a later log record and 11 arrived after the last one (the error notice), that the files do not show what those 11 were, and drop "three requests per logged attempt" and "why the client sends three" covers="says how that relates to the 11 logged attempts" first=A1 origin=new: The file says 33 requests against 11 logged attempts "is three requests per logged attempt". That is only 33 divided by 11. In `error-result.json`, 22 requests (lines 22-153) are followed by a later log record and 11 (lines 154-219) are followed by none. The last log record is the client's error notice at 05:44:40.876 (`error-session.jsonl:23`). So those 11 reached the gateway after the client had ended the turn and cannot be part of the 11 logged attempts.
F1.2 sev=blocking trigger=B1 ac=T1.AC14 at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/skills/api_retry_hang_harness.py:728 anchor="refuses to start when the given Claude Code path is a launcher script"; /home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/skills/api_retry_hang_harness.py:728 chk=y,y,n,n family=launcher-guard fix=Look for node only in the interpreter named on the first line, not anywhere in the first 64 bytes, and add a test with a shell launcher whose text mentions node covers="The program refuses to start when the given Claude Code path is a launcher script" first=start origin=inherited: The check lets a script through whenever the bytes `node` appear anywhere in its first 64 bytes. A shell launcher such as `#!/bin/sh` followed by `exec node .../cli.js` or `exec /usr/lib/node_modules/...` is accepted and started. The comment at line 725 gives the risk: a launcher can swap in a real credential and a real gateway. The only test (`test_api_retry_hang_harness.py:39`) uses a script without that word.
F1.3 sev=blocking trigger=B1 ac=T1.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:9 anchor="the record kinds the log gained"; /home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/skills/fixtures/api_retry_hang/error-session.jsonl:11 chk=y,y,n,n family=record-kinds fix=Add `api-request-blob` to the lists at lines 9, 19 and 33 (it has no timestamp, so the result files leave it out) covers="the record kinds the log gained" first=A1 origin=new: All three scenario lists leave out `api-request-blob`, which each cited session log gained after the typed request (line 11 of `error-session.jsonl`, `silent-session.jsonl` and `slow-session.jsonl`).
F1.4 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:3 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:41 chk=n,y,n,n family=source-claim fix=Limit the sentence to the three scenario sections and name the other sources first=A1 origin=new: The file says every statement below is read from the capture folder. The count section comes from the two count outputs (line 41), and the reported-findings section rests on coordinator messages and on session logs of earlier runs (lines 54 and 56).
F2.1 sev=blocking trigger=B1 ac=T1.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:22 anchor="with numbers equal to the capture and result files"; /home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/skills/fixtures/api_retry_hang/silent-result.json:128 chk=y,y,n,n family=age-error fix=Change "about 201 seconds old" to "about 200" and "2400 seconds old" to "about 2399", or say 2400.1 seconds is the age of the typed prompt, not of the first request record covers="with numbers equal to the capture and result files" first=A1 origin=late: The hang capture was taken before the first Escape, sent at 06:21:40.850. The newest request record is 06:18:21.085 (silent-session.jsonl:19), so it was at most 199.8 seconds old, not about 201. The first request record is 05:41:41.777 (silent-session.jsonl:12), so it was at most 2399.1 seconds old. The 2400.1 seconds in the result file counts from the typed prompt, about one second before that record.
F2.2 sev=blocking trigger=B1 ac=T1.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:19 anchor="the record kinds the log gained"; /home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/skills/fixtures/api_retry_hang/silent-session.jsonl:5 chk=y,y,n,n family=record-kinds fix=Add `file-history-snapshot` to the lists at lines 9, 19 and 33, and say that the write time of the untimestamped records on lines 1 to 4 of each log (mode, permission-mode, atis-latch, api-request-route) is not known from the captures covers="the record kinds the log gained" first=A2 origin=fix-induced: All three lists leave out `file-history-snapshot`. It was written for the typed request: its inner timestamp 05:41:41.726 is later than that of the user record (05:41:41.724) and its messageId is that record's uuid (silent-session.jsonl lines 5 and 6). The log gains another one when the resume prompt is typed (silent-final.jsonl:20, error-final.jsonl:24). It has no top-level timestamp, the same reason the file gives for adding `api-request-blob` by hand.
F2.3 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:3 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:28 chk=n,y,n,n family=source-claim fix=Say "except where a bullet names another source", and name the replaced plan's count outputs as the source of the 43 and 34 figures at line 43 first=A2 origin=fix-induced: Line 3 says every statement in the three scenario sections is read from the capture folder. Line 28 reports what happened in the first run, whose captures were overwritten, from a review file. Line 37 reports why parts of the replaced plan were not built, which no capture holds. Line 3 also says the count section is read from the two new count outputs, but the 43 marks and 34 false ones at line 43 are only in the replaced plan's old output.
Saved-probe re-check hit locations (may be empty): 
Saved probes re-run on the current files (hit locations only; a family with no line has no hit now):
launcher-guard: tests/skills/api_retry_hang_harness.py:729
record-kinds: .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:11
record-kinds: .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:25
record-kinds: .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:41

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
