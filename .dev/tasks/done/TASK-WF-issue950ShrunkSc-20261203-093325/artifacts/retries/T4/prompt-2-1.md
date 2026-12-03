3c3ee2a1722322fed691a0ea7def727e2ca0bc04
Review one task for spec compliance.

Task brief: ## Task 4: Add the worker-list resolver to the hook script

Depends on: Task 3

Edit `src/superclaude/hooks/scripts/worker-stop-guard.sh`. Change the header comment: the script is the log-only guard whose only Orca call is the read-only `worker-list` (R-1), it reads no transcript (R-3), never blocks or prints (R-4), and raise `# worker-stop-guard-version: 1` to `2`. Keep every W1 filter, the mode resolver, `wsg_append` and the log rotation unchanged. Add the resolver as a function `wsg_resolve_identity` called once, after the payload filter block (the `jq` block at about lines 103 to 121) and before the log row is built; do not change that block and do not read `transcript_path` (R-3).

The resolver runs only when `jq` exists, the payload parsed (`WSG_PAYLOAD_OK=1`) and `stop_hook_active` is `false`; otherwise it makes no call and sets `identity_reason` to `not_checked`. It needs `orca`, `timeout` and `head` on `PATH` (test with `command -v`); a missing one makes no call and gives `tool_missing`. It then calls `timeout -k 0.5 <t> orca orchestration worker-list --limit 20 --json`, adding `--cursor <result.page.nextCursor>` while `result.page.hasMore` is true, for at most 3 pages, each answer cut to 256 KiB with `head -c`, no retry. The whole script works inside a 4 s deadline measured from `WSG_T0`; each call's `timeout` value `t` is `min(2.5, 3.5 - elapsed)` seconds (the 0.5 s kill-after fits inside the 4 s) and the call is skipped with `deadline` when under 1 s remains (WSG-03; the existing elapsed-time arithmetic at about lines 129 to 135 shows how to get milliseconds). It accepts an answer only when the exit is 0, it parses with `jq`, `.ok` is `true` and `.result.workers` is an array; otherwise the first failure stops the resolver and is the reason (`orca_timeout` for exit 124 and for exit 137, which `timeout` returns after it had to send KILL (WSG-03), `orca_exit_nonzero` for any other non-zero exit, `orca_json_bad` for output that is not accepted). There is no second source and no fallback: a failure never starts another lookup.

Identity: the first row, in list order across the pages, whose `agentTerminalHandle` equals `ORCA_TERMINAL_HANDLE` is the only row examined. If its `dispatchStatus` is one of the open values recorded in `tests/hooks/fixtures/worker_stop/README.md` (Task 3; keep them in one named constant `WSG_OPEN_STATUSES` at the top of the script) and its `taskId` fully matches `^task_[0-9a-f]{12}$` and its `dispatchId` fully matches `^ctx_[0-9a-f]{12}$`, identity is `yes` with reason `open_dispatch`; a matching row with a bad id is `orca_json_bad`; a matching row with another status is `row_not_open`; no matching row after the last page is `no_row`. The value of `dispatchStatus` is only ever compared with the constant and never copied into the log.

Acceptance criteria:
- T4.AC1: `bash -n` on the script succeeds; the script text holds no `transcript_path`, no `launch-level`, and no Orca verb other than `worker-list` after `orca orchestration` (the Task 7 test checks this).
- T4.AC2: With mode `off`, with no `ORCA_TERMINAL_HANDLE`, with `stop_hook_active` true and with an `agent_id`, the fake `orca` is never called (its argument log stays empty).
Global constraints: 
- Scope is exactly requirements R-1 to R-6 of `./source.md`. Files this plan may create or edit: `src/superclaude/hooks/scripts/worker-stop-guard.sh`; `src/superclaude/core/WORKER-CONTRACT.md`; `tests/skills/test_worker_contract.py`; `tests/hooks/test_worker_stop_guard.py` (three named tests only, Task 7); the new `tests/hooks/test_worker_stop_guard_identity.py`; the new folder `tests/hooks/fixtures/worker_stop/`; this package's `./artifacts/`. Nothing else is edited. `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/sweep/`, `plugins/superclaude/` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` stay byte for byte unchanged (that reference restates the ack timeline, so it will drift by one timing; the pull request note names this as a follow-up, R-6). Nothing under `.claude/` is staged: `make sync-dev` writes there and git ignores it.
- The hook stays log-only (R-4). In every mode, `enforce` included, it prints nothing on stdout, exits 0 on every path, and the `decision` of every row stays `allow`. It never sends, asks, checks, heartbeats or reads a screen through Orca. Its only Orca call is the read-only `orca orchestration worker-list` (R-1). It reads no transcript and does not read `transcript_path` (R-3): the script text must hold no `transcript_path` and no preamble pattern.
- Allow on anything uncertain (R-2): no row, a row that is not open, a missing tool, an Orca error, a timeout or unparsable output all give identity `unknown` with an `identity_reason` code and an allow. The log row's existing `reason_code` chain of W1 (`payload_malformed`, `mode_invalid`, `ok`) is never changed by the resolver; the resolver writes only `signals.identity`, `task_id`, `dispatch_id`, `orca_exit` and the one new key `identity_reason`.
- Out of scope (R-6): blocking, the enforce flip, the cap row, the StopFailure hook, the live matrix, any transcript or preamble reading, the sweep change for an idle worker with an unacknowledged answer, and every W3, W4, W8, E9 and W10 item. No live `claude -p` run is part of this plan. Never merge; this plan does not open or merge a pull request (the owner's later steps do).
- "Open dispatch" is defined once, in Task 3, from the real status values Orca reports, and used by name afterwards. The newest row for the handle decides: `worker-list` is newest first, so the first row whose `agentTerminalHandle` equals the handle is the only one examined.
- Run Python through `uv run`. Never run `tests/cli/test_verify_sync_hooks.py` under xdist. The executor does not stage `.dev/tasks`; the coordinator does.
Start sha: 3c3ee2a1722322fed691a0ea7def727e2ca0bc04
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-03T09:38:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (the index holds no bash or markdown symbols). Diff follows.

diff --git a/src/superclaude/hooks/scripts/worker-stop-guard.sh b/src/superclaude/hooks/scripts/worker-stop-guard.sh
index c776c0d15..b63d20094 100755
--- a/src/superclaude/hooks/scripts/worker-stop-guard.sh
+++ b/src/superclaude/hooks/scripts/worker-stop-guard.sh
@@ -1,10 +1,14 @@
 #!/bin/bash
-# Worker Stop guard, issue 950, work package W1: the log-only skeleton.
-# Registered on Stop. It never blocks a stop, never calls Orca and never sends an
-# Orca message: stdout stays empty and every exit status is 0. The only thing it
-# may do is append one log row for a session that has an Orca terminal handle.
-# worker-stop-guard-version: 1
-# Design: .dev/issues/950/worker-design/design-report.md (row W1, K1 K2 K3 K10).
+# Worker Stop guard, issue 950: the log-only guard with one-source worker identity.
+# Registered on Stop. It never blocks a stop and never sends an Orca message: stdout
+# stays empty and every exit status is 0. For a session that has an Orca terminal
+# handle it appends one log row. Its only Orca call is the read-only
+# `orca orchestration worker-list` (R-1): the session is logged as a worker only when
+# the newest row for this terminal's handle shows an open dispatch; any other outcome
+# (no row, an Orca error, a timeout) is logged as unknown and the stop is allowed (R-2).
+# It reads no transcript (R-3) and never blocks, in any mode (R-4).
+# worker-stop-guard-version: 2
+# Design: .dev/issues/950/worker-design/design-report.md (K1 K2 K3 K10; identity narrowed to one source).
 
 # 1. Settings
 export LC_ALL=C
@@ -14,6 +18,9 @@ set -f
 umask 077
 exec 2>/dev/null
 
+# dispatchStatus values of an open dispatch in Orca's worker-list (R-1), space separated.
+WSG_OPEN_STATUSES="dispatched"
+
 WSG_T0=${EPOCHREALTIME:-}
 
 # This hook never fails a stop: any exit status, including an unset variable or a
@@ -120,6 +127,111 @@ if [ "$WSG_HAVE_JQ" = 1 ]; then
     fi
 fi
 
+# 4b. Worker identity from one source (R-1 to R-3): Orca's worker-list. The newest row
+#     for this terminal's handle decides: open means identity yes, anything else
+#     (no row, a closed row, a missing tool, an Orca error, a timeout, an answer that
+#     is not accepted) means unknown. Read-only, no retry, no transcript. The deadline
+#     is 4 s from the script start; each call gets min(2.5, remaining - 0.5) s plus a
+#     0.5 s kill-after, and is skipped when under 1 s remains.
+#     shortcut: an open dispatch is only the status in WSG_OPEN_STATUSES (top of the
+#     script; observed on a live row, see tests/hooks/fixtures/worker_stop/README.md);
+#     add a status there if Orca adds one.
+WSG_IDENT=unknown
+WSG_IDENT_REASON=not_checked
+WSG_TASK_ID=
+WSG_DISPATCH_ID=
+WSG_ORCA_EXIT=null
+WSG_PAGE=
+
+wsg_elapsed_ms() {
+    local t1 t0i
+    if [[ $WSG_T0 =~ ^[0-9]+\.[0-9]+$ && ${EPOCHREALTIME:-} =~ ^[0-9]+\.[0-9]+$ ]]; then
+        t1=${EPOCHREALTIME/./}
+        t0i=${WSG_T0/./}
+        echo $(((t1 - t0i) / 1000))
+    else
+        echo 0
+    fi
+}
+
+# One worker-list call (page cursor in $1, may be empty). Sets WSG_PAGE and
+# WSG_ORCA_EXIT; returns 0 only for an accepted answer, else sets WSG_IDENT_REASON.
+wsg_worker_list() {
+    local rem t out rc args
+    rem=$((4000 - $(wsg_elapsed_ms)))
+    if [ "$rem" -lt 1000 ]; then
+        WSG_IDENT_REASON=deadline
+        return 1
+    fi
+    t=$((rem - 500))
+    [ "$t" -le 2500 ] || t=2500
+    args=(orchestration worker-list --limit 20 --json)
+    [ -z "$1" ] || args+=(--cursor "$1")
+    out=$(
+        timeout -k 0.5 "$(printf '%d.%03d' $((t / 1000)) $((t % 1000)))" orca "${args[@]}" | head -c 262144
+        exit "${PIPESTATUS[0]}"
+    )
+    rc=$?
+    WSG_ORCA_EXIT=$rc
+    case $rc in
+    0) ;;
+    124 | 137)
+        WSG_IDENT_REASON=orca_timeout
+        return 1
+        ;;
+    *)
+        WSG_IDENT_REASON=orca_exit_nonzero
+        return 1
+        ;;
+    esac
+    if ! printf '%s' "$out" | jq -e '.ok == true and (.result.workers | type) == "array"' >/dev/null 2>&1; then
+        WSG_IDENT_REASON=orca_json_bad
+        return 1
+    fi
+    WSG_PAGE=$out
+}
+
+wsg_resolve_identity() {
+    local cursor= page=0 line status task disp more
+    [ "$WSG_HAVE_JQ" = 1 ] && [ "$WSG_PAYLOAD_OK" = 1 ] && [ "$WSG_STOP_ACTIVE" = false ] || return 0
+    if ! { command -v orca && command -v timeout && command -v head; } >/dev/null 2>&1; then
+        WSG_IDENT_REASON=tool_missing
+        return 0
+    fi
+    while [ "$page" -lt 3 ]; do
+        page=$((page + 1))
+        wsg_worker_list "$cursor" || return 0
+        line=$(printf '%s' "$WSG_PAGE" | jq -r --arg h "$ORCA_TERMINAL_HANDLE" '
+            [.result.workers[] | select(.agentTerminalHandle == $h)] | first // empty
+            | [(.dispatchStatus | tostring), (.taskId | tostring), (.dispatchId | tostring)] | join("\t")') || {
+            WSG_IDENT_REASON=orca_json_bad
+            return 0
+        }
+        if [ -n "$line" ]; then
+            IFS=$'\t' read -r status task disp <<<"$line"
+            if [[ " $WSG_OPEN_STATUSES " != *" $status "* ]]; then
+                WSG_IDENT_REASON=row_not_open
+            elif [[ $task =~ ^task_[0-9a-f]{12}$ && $disp =~ ^ctx_[0-9a-f]{12}$ ]]; then
+                WSG_IDENT=yes
+                WSG_TASK_ID=$task
+                WSG_DISPATCH_ID=$disp
+                WSG_IDENT_REASON=open_dispatch
+            else
+                WSG_IDENT_REASON=orca_json_bad
+            fi
+            return 0
+        fi
+        more=$(printf '%s' "$WSG_PAGE" | jq -r '.result.page.hasMore == true') || more=false
+        cursor=$(printf '%s' "$WSG_PAGE" | jq -r '.result.page.nextCursor // empty') || cursor=
+        if [ "$more" != true ] || [ -z "$cursor" ]; then
+            WSG_IDENT_REASON=no_row
+            return 0
+        fi
+    done
+    WSG_IDENT_REASON=no_row
+}
+wsg_resolve_identity
+
 # 5. Facts for the row. Names only: payload field names and the names of ORCA_* and
 #    CLAUDE_CODE_* variables, never their values. The one value taken from the
 #    environment is CLAUDE_CODE_SESSION_ID, and only when it matches the id pattern.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/hooks/scripts/worker-stop-guard.sh b/src/superclaude/hooks/scripts/worker-stop-guard.sh
index 63acaa675..b63d20094 100755
--- a/src/superclaude/hooks/scripts/worker-stop-guard.sh
+++ b/src/superclaude/hooks/scripts/worker-stop-guard.sh
@@ -18,6 +18,9 @@ set -f
 umask 077
 exec 2>/dev/null
 
+# dispatchStatus values of an open dispatch in Orca's worker-list (R-1), space separated.
+WSG_OPEN_STATUSES="dispatched"
+
 WSG_T0=${EPOCHREALTIME:-}
 
 # This hook never fails a stop: any exit status, including an unset variable or a
@@ -130,9 +133,9 @@ fi
 #     is not accepted) means unknown. Read-only, no retry, no transcript. The deadline
 #     is 4 s from the script start; each call gets min(2.5, remaining - 0.5) s plus a
 #     0.5 s kill-after, and is skipped when under 1 s remains.
-#     shortcut: an open dispatch is only the status named here (observed on a live row,
-#     see tests/hooks/fixtures/worker_stop/README.md); add a status there if Orca adds one.
-WSG_OPEN_STATUSES="dispatched"
+#     shortcut: an open dispatch is only the status in WSG_OPEN_STATUSES (top of the
+#     script; observed on a live row, see tests/hooks/fixtures/worker_stop/README.md);
+#     add a status there if Orca adds one.
 WSG_IDENT=unknown
 WSG_IDENT_REASON=not_checked
 WSG_TASK_ID=
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/worker-stop-guard.sh:135 anchor="keep them in one named constant `WSG_OPEN_STATUSES` at the top of the script" chk=n,n,n,y family=open-statuses-placement fix=move WSG_OPEN_STATUSES into the Settings block near the top of the script, before the input read first=A1 origin=new: The constant sits at line 135, after the payload filter block; the task says it goes at the top of the script.
Saved-probe re-check hit locations (may be empty): 22:WSG_OPEN_STATUSES="dispatched"
136:#     shortcut: an open dispatch is only the status in WSG_OPEN_STATUSES (top of the
212:            if [[ " $WSG_OPEN_STATUSES " != *" $status "* ]]; then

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
