2ca726156e121d605f0c6fe8d5b856514268fb15
Review one task for spec compliance.

Task brief:
## Task 7: Write the gate script

Create `src/superclaude/hooks/scripts/block-detached-background.sh` (mode 755; the executor runs `chmod 755` on it), a PreToolUse(Bash) gate in the style of `src/superclaude/hooks/scripts/block-bare-python.sh` and `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: same decision contract (allow exit 0; block one message on stderr and exit 2; never exit 1; fail open on a missing `jq` or `awk`, input that is not JSON, a tool other than Bash, an empty command, or any scanner error), the input read once with `INPUT="$(cat ...)"`, and `jq` extracting `.tool_input.command` and `.tool_input.run_in_background`. The gate acts only when `run_in_background` is the boolean `true`. One small stateful `awk` scanner reads the command on stdin (never through `awk -v` or the environment) and reports a detached job when it finds a lone `&`: an unquoted, unescaped `&` that is not `&&`, not followed by `>` (`&>`, `&>>`), and not preceded by `>`, `<` or `|` (so `2>&1`, `>&2`, `<&0` and `|&` are not lone). The scanner tracks single quotes, double quotes with backslash escapes, `$'...'`, an unquoted backslash escape and a `#` comment that starts a word. A command that also has `wait` as the first word of a simple command (at the start, or after a newline, `;`, `&`, `&&`, `||`, `|`, `(` or `{`) is allowed (the jobs are joined, not detached); that exemption is for the whole command, wherever the `wait` stands. Write the known ceilings in the header comment, each in the form `shortcut: <the limit>, <when to upgrade>`: heredoc bodies and command-substitution bodies are scanned as ordinary text (a false block is possible), a `wait` command word anywhere in the command exempts the whole command (a `wait` that comes before the `&` still exempts it), a command run through `bash -c` or `eval` is not scanned. The block message is exactly these two lines on stderr: `DETACHED BACKGROUND JOB BLOCK: this call sets run_in_background and also puts a job behind a lone `&`, so the tracked task ends at once and nothing watches the job (WC-10).` and `Make the long command itself the background task: remove the `&` (and any setsid or nohup wrapper), keep run_in_background true, and write its output to a file that you read with a bounded wait (a time limit and a check that the process still runs).`

Acceptance criteria:
- T7.AC1: The script exists with mode 755, passes `bash -n`, and starts with `#!/usr/bin/env bash`.
- T7.AC2: Fed `{"tool_name":"Bash","tool_input":{"command":"nohup sleep 100 > out.log 2>&1 &","run_in_background":true}}` it prints the two-line message on stderr and exits 2; fed the same command with `run_in_background` false or absent it exits 0 with no output.
- T7.AC3: Fed a background call whose only ampersands are `&&`, `2>&1`, `&>file`, `|&`, a quoted `'a & b'` or `"a & b"`, an escaped `\&`, a comment `# a &` or `$'a&b'`, it exits 0; fed `sleep 1 & wait` with `run_in_background` true it exits 0; fed `echo wait &` it exits 2.
- T7.AC4: The header comment states the ceilings, and its `wait` ceiling matches the exemption described in this task (the whole command is exempt when `wait` is a command word anywhere in it).
- T7.AC5: It reads no runtime id (session, dispatch or Run): its only input is the tool JSON on standard input.
- T7.AC6: Start state: none, reads no runtime id at start: src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:342

Global constraints:

- Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wake), D2-a (a refusing gate plus one sentence in WC-10), D3 read as drop. No repository text holds the coordinator's own timed sweep (it lives in the coordinator's session and memory notes), so D3 removes no repository text: `### WC-16. Coordinator loop` in `src/superclaude/core/WORKER-CONTRACT.md` already says no session schedules the pass, and it stays word for word (`tests/skills/test_worker_contract.py` pins it). The coordinator drops its own timed sweep only after a quiet wake has reached it in a live run; the executor reports that sentence in its completion message to the coordinator (never in the three-line result file) and does nothing else about it.
- Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same commit as this branch and has no pull request). Do not edit `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/ledger.py`. Tasks 1 to 10 build and test the progress value from synthetic sweep input and do not need 1614. The live end-to-end check in Task 2 needs it: when the branch lacks the 1614 fix, that check is recorded as `not run` and the executor tells the coordinator, who decides whether to merge `origin/integration` again; the pull request body then uses the weaker issue line.
- Allowed files (from the source): `src/superclaude/cli/sweep/{classify,models,report}.py`, `src/superclaude/cli/coord_watch/observation.py`, one new script under `src/superclaude/hooks/scripts/`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and their tests under `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`. One line outside that list is needed: the script-name list in `tests/cli/test_install_hooks.py` (the installer test fixture writes one fake source per script name, and a name with no source is reported as a failed copy). The source says to stop and ask the owner when a diff would leave the allowed files, so Task 8 makes that one-line edit only when the plan approval the executor received names that file; without that, the executor stops at Task 8 and ends its message with a `DECISION NEEDED:` line that names the file and the reason. `src/superclaude/cli/sweep/contract.py` is not edited: the watcher reads the new path without it being in `WATCH_CONSUMED_FIELDS`, the way issue 1443 did for `lifecycle`, because a quiet publication tick still hands the watcher the fresh scan (`quiet_step` in `src/superclaude/cli/sweep/module.py`). The coordinator-protocol skill files `refs/wake.md` and `refs/watch.md` are scaffolding placeholders owned by a later child of issue 716 and are not edited; the coordinator procedure goes into WORKER-CONTRACT.md, where the liveness rules already live. Keep the whole diff under 900 changed lines.
- Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the criterion for tests names them) belong to the row-reader fix of issue 1614, which owns `tests/sweep/fixtures/`. Unless that fix and its fixture are on the branch when the pull request is made, the pull request names issue 1599 with the weaker `Refs` line, never `Fixes`.
- Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a restart, or a row that joins the baseline while quiet) is adopted silently by the existing seed and join rules of `changes.py`; only a change after the row is in the baseline sends a wake. A worker that is first seen as `could not determine` is still announced once after the existing 10-minute hold.
- A progress value of `quiet` is a request to inspect. It never changes a row's class, rule, class counts or `waiting_kind`, and the statement that a stalled worker is proved only by Orca stays as it is.
- Existing tests pin exact shapes that the new key and the new registration change. Besides the tests named in the tasks, the executor runs the whole of `tests/sweep/`, `tests/coord_watch/` and `tests/hooks/` after each code task and updates every expectation that fails only because of `progress` or the new Bash registration, in those folders.
- The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hooks/`. If it does, stop that task, report it as blocked with the refused path, and never work around the guard.
- Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they stay unstaged.

Start sha: 2ca726156e121d605f0c6fe8d5b856514268fb15
Diff against the start snapshot:
diff --git a/src/superclaude/hooks/scripts/block-detached-background.sh b/src/superclaude/hooks/scripts/block-detached-background.sh
new file mode 100755
index 000000000..e0c9810ef
--- /dev/null
+++ b/src/superclaude/hooks/scripts/block-detached-background.sh
@@ -0,0 +1,114 @@
+#!/usr/bin/env bash
+# PreToolUse(Bash) detached-background gate (IronbellyOrg/IronClaude issue #1599, WC-10).
+#
+# Blocks a Bash tool call that sets run_in_background to true and also puts its
+# job behind a lone `&` (for example `nohup cmd > out.log 2>&1 &`). The tracked
+# background task is then the shell that returns at once, so it reports "done"
+# while the real job runs unwatched. The fix the message gives: make the long
+# command itself the background task. Applies to subagent Bash calls too,
+# because PreToolUse hooks fire inside subagents.
+#
+# Decision contract (same as block-bare-python.sh):
+#   allow -> exit 0; block -> one two-line message on stderr + exit 2; never
+#   exit 1. Fail open (exit 0): jq or awk missing, input not valid JSON, tool is
+#   not Bash, no or empty tool_input.command, run_in_background not the boolean
+#   true, or any scanner error. The hook blocks only when the scanner
+#   positively reports a lone `&`. It reads only the tool JSON on standard
+#   input, no session, dispatch or Run id.
+#
+# How a command is read: jq extracts tool_input.command and pipes it, on
+# stdin, to one small stateful awk scanner (never through awk -v or the
+# environment, which mangle backslashes). A lone `&` is an unquoted, unescaped
+# `&` that is not `&&`, is not followed by `>` (`&>`, `&>>`) and is not
+# preceded by `>`, `<` or `|` (so `2>&1`, `>&2`, `<&0` and `|&` are not lone).
+# The scanner tracks single quotes, double quotes with backslash escapes,
+# $'...', an unquoted backslash escape (a backslash-newline joins lines) and a
+# `#` that starts a word (a comment to the end of the line).
+#
+# A command that also has `wait` as the first word of a simple command (at the
+# start, or after a newline, `;`, `&`, `&&`, `||`, `|`, `(` or `{`) is allowed:
+# its jobs are joined, not detached.
+#
+# Known ceilings:
+#   - shortcut: heredoc bodies and command-substitution bodies are scanned as
+#     ordinary text, so a lone `&` inside one is a false block; upgrade when
+#     such a false block is reported.
+#   - shortcut: a `wait` command word anywhere in the command exempts the whole
+#     command, also a `wait` that comes before the `&`; upgrade when a command
+#     that waits for one job and detaches another has to be blocked.
+#   - shortcut: a command run through `bash -c` or `eval` is not scanned;
+#     upgrade when such a detached job has to be blocked.
+
+set -u
+
+if ! command -v jq >/dev/null 2>&1; then
+    echo "block-detached-background: jq not found; allowing the command (fail open)." >&2
+    exit 0
+fi
+if ! command -v awk >/dev/null 2>&1; then
+    echo "block-detached-background: awk not found; allowing the command (fail open)." >&2
+    exit 0
+fi
+
+read -r -d '' SCANNER <<'AWK'
+function endword() {
+    if (inw) {
+        if (!qd && cmdpos && w == "wait") waitseen = 1
+        cmdpos = (!qd && w == "{") ? 1 : 0
+    }
+    inw = 0; qd = 0; w = ""
+}
+function sepc() { endword(); cmdpos = 1 }
+{ t = t $0 "\n" }
+END {
+    n = length(t); pc = ""; mode = ""; cmdpos = 1; inw = 0; qd = 0; w = ""
+    lone = 0; waitseen = 0
+    for (i = 1; i <= n; i++) {
+        c = substr(t, i, 1)
+        if (mode == "sq") { if (c == "\047") mode = ""; continue }
+        if (mode == "dq") { if (c == "\\") i++; else if (c == "\"") mode = ""; continue }
+        if (mode == "ansi") { if (c == "\\") i++; else if (c == "\047") mode = ""; continue }
+        nx = substr(t, i + 1, 1)
+        if (c == "\\") {
+            if (nx == "\n") { i++; continue }
+            inw = 1; qd = 1; i++; pc = "x"; continue
+        }
+        if (c == "\047") { inw = 1; qd = 1; mode = "sq"; pc = "x"; continue }
+        if (c == "\"") { inw = 1; qd = 1; mode = "dq"; pc = "x"; continue }
+        if (c == "$" && nx == "\047") { inw = 1; qd = 1; mode = "ansi"; i++; pc = "x"; continue }
+        if (c == "#" && !inw) { while (i < n && substr(t, i + 1, 1) != "\n") i++; continue }
+        if (c == " " || c == "\t" || c == "\r") { endword(); pc = c; continue }
+        if (c == "\n" || c == ";" || c == "|" || c == "(") { sepc(); pc = c; continue }
+        if (c == ")") { endword(); cmdpos = 0; pc = c; continue }
+        if (c == "<" || c == ">") { endword(); pc = c; continue }
+        if (c == "&") {
+            endword()
+            if (nx == "&") { i++; cmdpos = 1; pc = "&"; continue }
+            if (nx == ">") { i++; if (substr(t, i + 1, 1) == ">") i++; pc = ">"; continue }
+            if (pc == ">" || pc == "<" || pc == "|") { pc = "&"; continue }
+            lone = 1; cmdpos = 1; pc = "&"; continue
+        }
+        w = w c; inw = 1; pc = c
+    }
+    endword()
+    if (lone && !waitseen) print "detached"
+}
+AWK
+
+INPUT="$(cat 2>/dev/null || true)"
+[ -n "$INPUT" ] || exit 0
+
+BG="$(printf '%s' "$INPUT" \
+    | jq -r 'if .tool_name == "Bash" and .tool_input.run_in_background == true then "yes" else "no" end' 2>/dev/null)" || BG=""
+[ "$BG" = "yes" ] || exit 0
+
+HIT="$(printf '%s' "$INPUT" \
+    | jq -j '.tool_input.command // "" | strings' 2>/dev/null \
+    | LC_ALL=C awk "$SCANNER" 2>/dev/null)" || HIT=""
+[ "$HIT" = "detached" ] || exit 0
+
+cat >&2 <<'MSG'
+DETACHED BACKGROUND JOB BLOCK: this call sets run_in_background and also puts a job behind a lone `&`, so the tracked task ends at once and nothing watches the job (WC-10).
+Make the long command itself the background task: remove the `&` (and any setsid or nohup wrapper), keep run_in_background true, and write its output to a file that you read with a bounded wait (a time limit and a check that the process still runs).
+MSG
+exit 2
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): the new script has no dependent yet; Task 8 registers it in hooks.json and in _FRESHNESS_SCRIPTS of install_hooks.py, and Task 9 and 10 test it. Model scripts read for the contract: src/superclaude/hooks/scripts/block-bare-python.sh and src/superclaude/hooks/scripts/require-orca-worktree-agent.sh (INPUT read at line 342). A manual run of the script (a Bash script of 40 cases written to /tmp/sc-impl-1599/t7-check.sh) gave: mode 755, bash -n ok, every blocked case exit 2 with exactly two stderr lines, every allowed case exit 0 with empty stderr, fail-open cases (not JSON, empty input, other tool, no command, run_in_background the string "true", no jq on PATH) exit 0. Automated tests for it are Task 9.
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
