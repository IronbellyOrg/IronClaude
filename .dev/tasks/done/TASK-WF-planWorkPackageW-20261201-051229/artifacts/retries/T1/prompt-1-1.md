456a5a8a9dc055237bc6cd4131f72fd32232f306
Review one task for spec compliance.

Task brief: 
## Task 1: Create the script with its fail-open envelope, cheap filters and mode resolver

Create `src/superclaude/hooks/scripts/worker-stop-guard.sh` (git mode 100755, like every sibling in that folder). Copy the layout of `src/superclaude/hooks/scripts/launch-level-guard.sh` lines 1 to 16 and 146 to 167: first line `#!/bin/bash`, a header comment that says the script is the W1 log-only skeleton of issue 950, never blocks and never calls Orca, a line `# worker-stop-guard-version: 1` within the first 10 lines, then `export LC_ALL=C`, `set -u -o pipefail`, `set -f`, `umask 077`, and an `EXIT` trap that turns every exit status into 0 (this hook never fails a stop and prints nothing on stdout).

The script, in this order: records its start time from `EPOCHREALTIME` when the shell sets it; reads stdin once with `cat`; exits 0 when `ORCA_TERMINAL_HANDLE` is empty or unset; resolves the mode; exits 0 when the mode is `off`; then, when `jq` exists, parses the payload and exits 0 when `stop_hook_active` is the boolean `true` or `agent_id` is a non-empty string. When `jq` is missing it does not parse and goes on. After the filters it exits 0 without writing (Task 2 adds the log).

Mode resolver, first hit wins (requirements lines 213 to 226): the file `$HOME/.claude/state/worker-stop/mode`, a regular file, first line with trailing spaces and newline removed, holding exactly `off` gives `off` with source `file`; otherwise the variable `SUPERCLAUDE_WORKER_STOP_GUARD` set to `off`, `log` or `enforce` gives that mode with source `env`; set to anything else gives `log`, source `env`, reason `mode_invalid`; otherwise the same file holding `log` or `enforce` gives that mode with source `file`; any other or unreadable file content gives `log`, source `file`, reason `mode_invalid`; with no file and no variable the result is `log` with source `default`. The resolver reads the file with shell builtins, writes nothing, and the script never writes the mode file.

Acceptance criteria (ids added by the orchestrator):
T1.AC1: The file exists at that path with git mode 100755, first line `#!/bin/bash`, the `worker-stop-guard-version: 1` line in the first 10 lines, and `bash -n` on it succeeds.
T1.AC2: The script text contains neither `launch-level` nor `orca orchestration`, and never runs `orca` (the only `orca` token it may hold is in a `command -v` test added by Task 2).
T1.AC3: Run with a temporary `HOME`, `jq` present and empty `ORCA_TERMINAL_HANDLE`: exit 0, empty stdout, and `$HOME/.claude/state` does not exist afterwards. The same for `ORCA_TERMINAL_HANDLE=term_x` with `stop_hook_active` true and with `agent_id` set. With a mode file holding `off` while `SUPERCLAUDE_WORKER_STOP_GUARD=enforce` (B2): exit 0, empty stdout, no `decisions.jsonl` exists afterwards, nothing new was created under `$HOME/.claude/state`, and the mode file is unchanged.
T1.AC4: An unreadable mode file, a file holding `OFF` or `bogus`, and an invalid variable value all resolve to `log`, never to `off` and never to `enforce`.
T1.AC5: `src/superclaude/hooks/scripts/launch-level-guard.sh` is unchanged.

Global constraints: 
- Scope is work package W1 of `.dev/issues/950/worker-design/design-report.md` (row W1, line 247; components K1, K2, K3 and K10; installer and test changes of section 7.1). Seven files change: the new `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, and the new `tests/hooks/test_worker_stop_guard.py` and `tests/hooks/test_worker_stop_guard_registration.py`. No other file is edited, staged, committed or pushed. Nothing under `.claude/` is staged: `make sync-dev` writes there, and that folder is ignored by git.
- Out of scope, named by the owner: W0 (fixtures), W2 (identity, K4 and K5), W3 (delivery, K6 and exceptions E5 to E7), W4 (state store, cap, block causes, emitter, K8, K9, K11, and the `cap_reached` row writer), W8 (the sweep read), W10 (direct send), the StopFailure retry hook, and the allow row E9 of owner answer 5. Also out of scope: `plugins/superclaude/hooks/`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/hooks/scripts/launch-level-guard.sh`, which stay byte for byte unchanged.
- Log-only means: the script writes nothing to stdout, exits 0 on every path, makes no Orca call and sends no Orca message (it may only test whether `orca` is on `PATH` with `command -v`, never run it), and never blocks, even when the resolved mode is `enforce`. The mode is resolved and logged only. A mode file holding `off` beats an environment value `enforce` (owner answer 6; `merged-requirements.md:394`). Only the owner flips to `enforce` (answer 1).
- The only writes the script makes are under `~/.claude/state/worker-stop/`: `decisions.jsonl` and one rotated prior file. It never writes the mode file and never touches `~/.claude/state/launch-level/`. A Stop with no `ORCA_TERMINAL_HANDLE`, with `stop_hook_active` true, with an `agent_id`, or with mode `off` writes nothing, and the state folder is not created.
- The log holds names only: payload field names and the names of `ORCA_*` and `CLAUDE_CODE_*` environment variables, never their values, with one exception (B3): the validated value of `CLAUDE_CODE_SESSION_ID` in `env_session_id`; and no transcript text, token or report content (requirements line 243).
- Differences from the design report, stated so the owner can reject them. First, the coordinator's brief says the hook "logs would-block decisions"; W1 has no identity or delivery resolver (K4 to K8 belong to W2, W3 and W4), so it cannot decide a would-block: every W1 row has decision `allow` and the five signals `unknown`, and the `would-block` value of the `decision` field first appears with W4. Second, there is no dispatch ID in W1, so the per-event-key rule of design section 5 is not built: one row is written per handled Stop. Third, the closed reason codes of design section 4.2 have no code for a missing `jq`; W1 adds `jq_missing`. Fourth, the design names no file for the rotated prior log; W1 uses `decisions.jsonl.1`. Fifth, the handle test runs before the mode test and the mode test before the payload test (the design lists the payload tests first); the observable result is the same, and the common non-worker Stop spends no process start.
- Open points for the owner, not decided here: whether the new hook belongs in the checked-in subset mirror `plugins/superclaude/hooks/` (the design's file list does not name it; which check, if any, requires it is UNVERIFIED); and whether a per-eval HOME can inherit `ORCA_TERMINAL_HANDLE`: `deploy_hooks_to` installs the hook into every eval HOME and `src/superclaude/cli/eval` has no `ORCA_` reference, so an eval started from an Orca terminal would log into its own eval HOME (design report line 210 says eval HOMEs are unaffected; UNVERIFIED).
- Run Python through `uv run`. Do not run the verify-sync tests under xdist (`tests/cli/test_verify_sync_hooks.py:1-30`). The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: 456a5a8a9dc055237bc6cd4131f72fd32232f306
Diff against the start snapshot: 
diff --git a/src/superclaude/hooks/scripts/worker-stop-guard.sh b/src/superclaude/hooks/scripts/worker-stop-guard.sh
new file mode 100755
index 000000000..19ef83e6d
--- /dev/null
+++ b/src/superclaude/hooks/scripts/worker-stop-guard.sh
@@ -0,0 +1,121 @@
+#!/bin/bash
+# Worker Stop guard, issue 950, work package W1: the log-only skeleton.
+# Registered on Stop. It never blocks a stop, never calls Orca and never sends an
+# Orca message: stdout stays empty and every exit status is 0. The only thing it
+# may do is append one log row for a session that has an Orca terminal handle.
+# worker-stop-guard-version: 1
+# Design: .dev/issues/950/worker-design/design-report.md (row W1, K1 K2 K3 K10).
+
+# 1. Settings
+export LC_ALL=C
+export TZ=UTC
+set -u -o pipefail
+set -f
+umask 077
+exec 2>/dev/null
+
+WSG_T0=${EPOCHREALTIME:-}
+
+# This hook never fails a stop: any exit status, including an unset variable or a
+# failed command, becomes 0.
+wsg_on_exit() {
+    trap - EXIT
+    exit 0
+}
+trap wsg_on_exit EXIT
+
+# 2. Input (read once) and the cheapest filter: no Orca terminal handle, no work.
+WSG_INPUT=$(cat)
+[ -n "${ORCA_TERMINAL_HANDLE:-}" ] || exit 0
+[ -n "${HOME:-}" ] || exit 0
+
+# 3. Mode resolver (requirements lines 213 to 226). First hit wins:
+#    file holding off; the variable; the file with log or enforce; log.
+#    An invalid or unreadable value is log, never off and never enforce.
+WSG_STATE_DIR="$HOME/.claude/state/worker-stop"
+WSG_MODE_FILE="$WSG_STATE_DIR/mode"
+WSG_MODE=log
+WSG_MODE_SOURCE=default
+WSG_MODE_REASON=
+WSG_FILE_STATE=absent
+WSG_FILE_VALUE=
+
+wsg_read_mode_file() {
+    local line=
+    if [ -L "$WSG_MODE_FILE" ]; then
+        WSG_FILE_STATE=unreadable
+    elif [ -e "$WSG_MODE_FILE" ]; then
+        if [ -f "$WSG_MODE_FILE" ] && [ -r "$WSG_MODE_FILE" ]; then
+            IFS= read -r -n 64 line <"$WSG_MODE_FILE" || true
+            line=${line%"${line##*[![:space:]]}"}
+            WSG_FILE_VALUE=$line
+            WSG_FILE_STATE=ok
+        else
+            WSG_FILE_STATE=unreadable
+        fi
+    fi
+}
+
+wsg_resolve_mode() {
+    local envv=${SUPERCLAUDE_WORKER_STOP_GUARD:-}
+    wsg_read_mode_file
+    if [ "$WSG_FILE_STATE" = ok ] && [ "$WSG_FILE_VALUE" = off ]; then
+        WSG_MODE=off
+        WSG_MODE_SOURCE=file
+        return 0
+    fi
+    if [ -n "$envv" ]; then
+        WSG_MODE_SOURCE=env
+        case $envv in
+        off | log | enforce) WSG_MODE=$envv ;;
+        *)
+            WSG_MODE=log
+            WSG_MODE_REASON=mode_invalid
+            ;;
+        esac
+        return 0
+    fi
+    case $WSG_FILE_STATE in
+    ok)
+        WSG_MODE_SOURCE=file
+        case $WSG_FILE_VALUE in
+        log | enforce) WSG_MODE=$WSG_FILE_VALUE ;;
+        *)
+            WSG_MODE=log
+            WSG_MODE_REASON=mode_invalid
+            ;;
+        esac
+        ;;
+    unreadable)
+        WSG_MODE=log
+        WSG_MODE_SOURCE=file
+        WSG_MODE_REASON=mode_invalid
+        ;;
+    esac
+}
+
+wsg_resolve_mode
+[ "$WSG_MODE" != off ] || exit 0
+
+# 4. Payload filters. With no jq the payload is not parsed and the run goes on.
+WSG_HAVE_JQ=0
+command -v jq >/dev/null 2>&1 && WSG_HAVE_JQ=1
+WSG_PAYLOAD_OK=0
+WSG_STOP_ACTIVE=missing
+if [ "$WSG_HAVE_JQ" = 1 ]; then
+    if printf '%s' "$WSG_INPUT" | jq -e 'type == "object"' >/dev/null 2>&1; then
+        WSG_PAYLOAD_OK=1
+        WSG_FIELDS=$(printf '%s' "$WSG_INPUT" | jq -r '[
+            (.stop_hook_active | if type == "boolean" then tostring else "bad" end),
+            ((.agent_id // "") | if . == "" then "no" else "yes" end)
+        ] | join(" ")')
+        WSG_STOP_ACTIVE=${WSG_FIELDS%% *}
+        WSG_AGENT=${WSG_FIELDS##* }
+        # Stop hook already active (E1) or a subagent payload (E2): allow, no write.
+        [ "$WSG_STOP_ACTIVE" != true ] || exit 0
+        [ "$WSG_AGENT" != yes ] || exit 0
+    fi
+fi
+
+# Task 2 adds the decision log here. Until then the script writes nothing.
+exit 0

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:18:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: this is a new shell script with no callers yet (Task 3 registers it). It is read-only context that shell files are not indexed by codegraph. Run evidence (acceptance runs, mode probe, static checks) is in .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-051229/artifacts/t1-run.log (the reviewer may read it).

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
