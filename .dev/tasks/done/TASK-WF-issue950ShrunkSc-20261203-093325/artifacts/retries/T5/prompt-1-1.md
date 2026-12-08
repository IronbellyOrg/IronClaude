6391afe481c3174ccac6ecdfe7c6187409168b5c
Review one task for spec compliance.

Task brief: ## Task 5: Log the resolver result in the existing row and keep W1's reason chain intact

Depends on: Task 4

Edit `src/superclaude/hooks/scripts/worker-stop-guard.sh` (the row builder at about lines 205 to 253). When the resolver says yes, the row carries `signals.identity: "yes"`, `task_id` and `dispatch_id` (the two validated ids) in the keys that already exist; in every other case they stay `"unknown"` and `null`. `orca_exit` carries the exit status of the last Orca call whenever a call was made (so it is `0` on a good answer and also set on a timeout or error), and stays `null` when no call was made. Add exactly one new row key, `identity_reason`, always present in the `jq`-built row, holding one of `open_dispatch`, `row_not_open`, `no_row`, `tool_missing`, `orca_timeout`, `orca_exit_nonzero`, `orca_json_bad`, `deadline`, `not_checked`. The existing `reason_code` (`ok`, `payload_malformed`, `mode_invalid`) and every other key keep their W1 value and meaning; the printf-built row used when `jq` is missing is unchanged. Nothing from an Orca answer other than the two validated ids and the closed reason is written to the log. `decision` stays `allow`, `blocks` stays `null`, and the other signals (`settled`, `fenced`, `pending_ask`, `interrupt`) stay `unknown`.

Acceptance criteria:
- T5.AC1: With the fake `orca` of Task 4 and the fixture's open row, one Stop writes one row with `signals.identity` `yes`, the fake ids, `identity_reason` `open_dispatch`, `orca_exit` 0, `reason_code` `ok`, `decision` `allow`, and empty stdout; with the handle that has only a closed row it writes identity `unknown`, null ids, `identity_reason` `row_not_open`, `reason_code` still `ok`.
- T5.AC2: With a fake `orca` that exits 3, prints garbage or sleeps 30 s, the rows read `orca_exit_nonzero` (with `orca_exit` 3), `orca_json_bad` and `orca_timeout` (with `orca_exit` 124); the script ends within 5 s every time, exits 0 and prints nothing.
- T5.AC3: A second fake `orca` ignores TERM (`trap '' TERM` then `sleep 30`): the run still ends within 5 s, exits 0, prints nothing and writes the row with `orca_timeout` and `orca_exit` 137 (WSG-03).
- T5.AC4: Running the script by hand with a fake `orca` first on `PATH` that prints the Task 3 fixture (and a real `timeout` and `head`) with a handle equal to the fixture's open row gives a row with identity yes; with a handle that has no row, `identity_reason` `no_row`; the run reads the result from the log row, and the executor records both runs in `./artifacts/resolver-smoke.md` (commands and the two resulting reason values) (WSG-02).
- T5.AC5: `make sync-dev` and then `make verify-sync` are clean, and `git status --short` shows no path under `.claude/` as staged.
Global constraints: 
- Scope is exactly requirements R-1 to R-6 of `./source.md`. Files this plan may create or edit: `src/superclaude/hooks/scripts/worker-stop-guard.sh`; `src/superclaude/core/WORKER-CONTRACT.md`; `tests/skills/test_worker_contract.py`; `tests/hooks/test_worker_stop_guard.py` (three named tests only, Task 7); the new `tests/hooks/test_worker_stop_guard_identity.py`; the new folder `tests/hooks/fixtures/worker_stop/`; this package's `./artifacts/`. Nothing else is edited. `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/sweep/`, `plugins/superclaude/` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` stay byte for byte unchanged (that reference restates the ack timeline, so it will drift by one timing; the pull request note names this as a follow-up, R-6). Nothing under `.claude/` is staged: `make sync-dev` writes there and git ignores it.
- The hook stays log-only (R-4). In every mode, `enforce` included, it prints nothing on stdout, exits 0 on every path, and the `decision` of every row stays `allow`. It never sends, asks, checks, heartbeats or reads a screen through Orca. Its only Orca call is the read-only `orca orchestration worker-list` (R-1). It reads no transcript and does not read `transcript_path` (R-3): the script text must hold no `transcript_path` and no preamble pattern.
- Allow on anything uncertain (R-2): no row, a row that is not open, a missing tool, an Orca error, a timeout or unparsable output all give identity `unknown` with an `identity_reason` code and an allow. The log row's existing `reason_code` chain of W1 (`payload_malformed`, `mode_invalid`, `ok`) is never changed by the resolver; the resolver writes only `signals.identity`, `task_id`, `dispatch_id`, `orca_exit` and the one new key `identity_reason`.
- Out of scope (R-6): blocking, the enforce flip, the cap row, the StopFailure hook, the live matrix, any transcript or preamble reading, the sweep change for an idle worker with an unacknowledged answer, and every W3, W4, W8, E9 and W10 item. No live `claude -p` run is part of this plan. Never merge; this plan does not open or merge a pull request (the owner's later steps do).
- "Open dispatch" is defined once, in Task 3, from the real status values Orca reports, and used by name afterwards. The newest row for the handle decides: `worker-list` is newest first, so the first row whose `agentTerminalHandle` equals the handle is the only one examined.
- Run Python through `uv run`. Never run `tests/cli/test_verify_sync_hooks.py` under xdist. The executor does not stage `.dev/tasks`; the coordinator does.
Start sha: 6391afe481c3174ccac6ecdfe7c6187409168b5c
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-03T09:38:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (the index holds no bash or markdown symbols). Diff follows.

diff --git a/src/superclaude/hooks/scripts/worker-stop-guard.sh b/src/superclaude/hooks/scripts/worker-stop-guard.sh
index b63d20094..6beb73816 100755
--- a/src/superclaude/hooks/scripts/worker-stop-guard.sh
+++ b/src/superclaude/hooks/scripts/worker-stop-guard.sh
@@ -337,23 +337,26 @@ else
         --arg time "$WSG_NOW" --arg mode "$WSG_MODE" --arg msrc "$WSG_MODE_SOURCE" \
         --argjson mtime "$WSG_MTIME" --arg reason "$WSG_REASON" --argjson facts "$WSG_FACTS" \
         --argjson elapsed "$WSG_ELAPSED" --arg esid "$WSG_ESID" --arg orca "$WSG_ORCA_ON_PATH" \
+        --arg ident "$WSG_IDENT" --arg task "$WSG_TASK_ID" --arg disp "$WSG_DISPATCH_ID" \
+        --arg ireason "$WSG_IDENT_REASON" --argjson oexit "$WSG_ORCA_EXIT" \
         --argjson eo "$(wsg_env_names ORCA_)" --argjson ec "$(wsg_env_names CLAUDE_CODE_)" '{
             version: 1,
             time: $time,
             session_id: $facts.sid,
             payload_session_id: $facts.sid,
-            task_id: null,
-            dispatch_id: null,
+            task_id: (if $task == "" then null else $task end),
+            dispatch_id: (if $disp == "" then null else $disp end),
             mode: $mode,
             mode_source: $msrc,
             mode_file_mtime: $mtime,
-            signals: {identity: "unknown", settled: "unknown", fenced: "unknown",
+            signals: {identity: $ident, settled: "unknown", fenced: "unknown",
                       pending_ask: "unknown", interrupt: "unknown"},
+            identity_reason: $ireason,
             decision: "allow",
             reason_code: $reason,
             blocks: null,
             elapsed_ms: $elapsed,
-            orca_exit: null,
+            orca_exit: $oexit,
             ask_message_id: null,
             env_session_id: (if $esid == "" then null else $esid end),
             hook_event_name: $facts.hev,
diff --git a/.dev/tasks/to-do/TASK-WF-issue950ShrunkSc-20261203-093325/artifacts/resolver-smoke.md b/.dev/tasks/to-do/TASK-WF-issue950ShrunkSc-20261203-093325/artifacts/resolver-smoke.md
new file mode 100644
index 000000000..608eb8e2b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue950ShrunkSc-20261203-093325/artifacts/resolver-smoke.md
@@ -0,0 +1,22 @@
+# Task 5 by-hand smoke (resolver result read from the log row)
+
+Command: `bash /tmp/smoke5.sh` (fake `orca` scripts first on PATH; real timeout, head and jq; the fixture tests/hooks/fixtures/worker_stop/orca-worker-list.json). Run 2026-12-03. Output:
+
+```text
+open handle: rc=0 stdout=[] ms=57
+{"identity":"yes","task_id":"task_aaaaaaaaaaaa","dispatch_id":"ctx_bbbbbbbbbbbb","identity_reason":"open_dispatch","orca_exit":0,"reason_code":"ok","decision":"allow"}
+closed handle: rc=0 stdout=[] ms=60
+{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"row_not_open","orca_exit":0,"reason_code":"ok","decision":"allow"}
+no row (hasMore true, no cursor loop): rc=0 stdout=[] ms=118
+{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"no_row","orca_exit":0,"reason_code":"ok","decision":"allow"}
+orca exits 3: rc=0 stdout=[] ms=50
+{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"orca_exit_nonzero","orca_exit":3,"reason_code":"ok","decision":"allow"}
+garbage output: rc=0 stdout=[] ms=50
+{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"orca_json_bad","orca_exit":0,"reason_code":"ok","decision":"allow"}
+sleeper obeys TERM: rc=0 stdout=[] ms=2541
+{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"orca_timeout","orca_exit":124,"reason_code":"ok","decision":"allow"}
+sleeper ignores TERM: rc=0 stdout=[] ms=3033
+{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"orca_timeout","orca_exit":137,"reason_code":"ok","decision":"allow"}
+```
+
+Reasons seen: open handle gives identity yes with open_dispatch; a handle with no row gives no_row; a closed row gives row_not_open; exit 3 gives orca_exit_nonzero (orca_exit 3); garbage gives orca_json_bad; a sleeper that obeys TERM gives orca_timeout (orca_exit 124) in 2.5 s; a sleeper that ignores TERM gives orca_timeout (orca_exit 137) in 3.0 s. Every run exits 0 with empty stdout and decision allow.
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
