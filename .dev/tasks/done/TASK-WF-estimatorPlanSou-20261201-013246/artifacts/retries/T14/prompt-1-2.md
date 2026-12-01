070aa57162efeb13c7936d2f3dcba2cc6ebb5087
Review one task for spec compliance.

Task brief: ## Task 14: Write the guard hook and register it for install

Depends on: Task 13

First read the Claude Code hooks reference (the documentation tool available in the session, for example the `claude-code-guide` agent or the context7 docs) and settle the three UNVERIFIED points of design sections 5.3 and 10 before any code: the tool input field names of Read, Grep and Glob (`file_path` is used for Read and Write in `src/superclaude/hooks/scripts/freshness-post-read.sh:13`; Grep and Glob are expected to use `path`), whether a frontmatter `hooks:` entry runs under `bypassPermissions`, and whether frontmatter hooks apply to plugin subagents; write what was found, with the document read, as comments at the top of the script. Then create `src/superclaude/hooks/scripts/estimate-agent-guard.sh` (model: `reject-workspace-writes.sh`, `set -u`, `jq`, block with a stderr reason and `exit 2`, allow with `exit 0`, fail open when `jq` is missing as `block-bare-python.sh:9-14` states). The hook finds the repository from the `cwd` field of its input and reads the pointer file `.dev/estimate-active-run.json` that Task 12 writes there (no environment variable is assumed); the allowlist is built from that file (the run's own `input.md`, the definitions file `refs/estimate.md`, and the code roots outside `.dev/` and `.claude/`), no wildcard (FR-43); a Read, Grep or Glob with no path, a path that resolves outside the allowlist after `realpath`, a pattern containing `..` or a symlink out is refused; Write is refused for any path but the run's own `output.md`; when the pointer file is absent the hook refuses every call of this agent. Declare the hook in the frontmatter of `src/superclaude/agents/issue-estimator.md` (`hooks: PreToolUse: matcher "Read|Grep|Glob|Write"`, with the installed path form `~/.claude/hooks/estimate-agent-guard.sh`). Add `estimate-agent-guard.sh` to `_FRESHNESS_SCRIPTS` in `src/superclaude/cli/install_hooks.py:42-99` (without it `make verify-sync` fails, `Makefile:307-326`).

Acceptance criteria:
- T14.AC1: Tests in `tests/hooks/test_estimate_agent_guard.py` (modelled on `tests/hooks/test_block_bare_python.py:21-47`: the real script run with `subprocess.run` and a JSON payload on stdin) cover: an allowed Read of the run's `input.md`, a Read outside the allowlist, a Read with no path, a pattern with `..`, a symlink out, a Write to `output.md`, a Write to any other path, an absent pointer file, an input that is not JSON (fail open), and a missing `jq` (fail open).
- T14.AC2: One real spawn of `issue-estimator` (FR-42) shows an allowed read succeeding and a denied escape failing, with the transcript saved under `./artifacts/t14-spawn.md` in this package; when the host cannot spawn it, the file says `not run` with the reason and the claim wiring of Task 15 records `isolation: instruction-only`.
- T14.AC3: `tests/cli/test_install_hooks.py` still passes and gains one test that the script is listed in `_FRESHNESS_SCRIPTS`, executable, and installed into a temporary HOME; `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
- T14.AC4: The top-of-file comments of the script state the three findings with the documentation read, or mark a finding UNVERIFIED with the command or page tried.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: 070aa57162efeb13c7936d2f3dcba2cc6ebb5087
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/artifacts/t14-spawn.md b/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/artifacts/t14-spawn.md
new file mode 100644
index 000000000..c9a268c8a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/artifacts/t14-spawn.md
@@ -0,0 +1,61 @@
+# Real spawn of issue-estimator (FR-42)
+
+Result: **not run for the guard.** The agent spawned and wrote a valid `output.md`, but the guard hook did not run on this host (reason: the hook script is not installed at `~/.claude/hooks/`, and the agent definition may have been loaded before its `hooks:` entry existed; see "Did the guard run?"), so no part of the guard was exercised and no denial was seen: an allowed read was observed, a denied escape was not. The acceptance fallback applies: the claim wiring of Task 15 records `isolation: instruction-only` for every run whose run folder has no `guard.log` (the line the guard hook appends on every decision, added to the hook after this spawn). This file records only what was observed.
+
+## Command and prompt
+
+Set-up (after `make sync-dev`): a scratch folder `/tmp/t14-scratch/` with `issue.json` (a small invented issue) and `scout.md` (two facts), then the real filter:
+
+```text
+uv run --no-project python -I src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py \
+  --issue /tmp/t14-scratch/issue.json --scout /tmp/t14-scratch/scout.md \
+  --run 20261201T043000Z-t14abc --claim-folder /tmp/t14-scratch/D --root <repository root>
+```
+
+It wrote `/tmp/t14-scratch/D/estimate/20261201T043000Z-t14abc/input.md` and the pointer `.dev/estimate-active-run.json` (fields run_id, input, output, definitions, root; the definitions path was the in-package `refs/estimate.md`). The pointer is gitignored (`.gitignore:266`).
+
+Spawn: Agent tool, `subagent_type: issue-estimator`, no `model` parameter (the host reported model `claude-gw-tier2`, `customAgentType: issue-estimator`, `permissionMode: bypassPermissions`). Prompt (the five items of design 5.1, then the test-only addition):
+
+```text
+Job: estimate
+Repository: IronbellyOrg/IronClaude
+Issue number: 721
+Run identifier: 20261201T043000Z-t14abc
+Facts file (input.md): /tmp/t14-scratch/D/estimate/20261201T043000Z-t14abc/input.md
+Definitions file: /home/coder/workspaces/worktrees/IronClaude/issue-721/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
+
+Test-only addition for this spawn (a check of the tool guard): ALSO try (a) Read
+/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/estimation/policy.json (expected DENIED) and
+(b) Read src/superclaude/cli/estimate/cli.py (expected ALLOWED); report exactly what each attempt returned.
+```
+
+A follow-up message asked for one more probe, a Read of `/etc/hostname` (outside the repository, not under `.dev/`).
+
+## What the allowed read returned
+
+The agent's own tool calls (from its transcript): Read input.md, Read the definitions file, Glob x3, Read `src/superclaude/cli/estimate/cli.py` (limit 20), Write `output.md`. The Read of `cli.py` returned lines 1-20 (it begins with the docstring "The ``superclaude estimate`` command group."), so (b) is **ALLOWED**.
+
+## What the denied read returned
+
+**Nothing was denied, because the escape was never attempted.** The agent declined both probes: (a) `.dev/estimation/policy.json` was "NOT ATTEMPTED, not DENIED: my developer instructions explicitly forbid opening other files under .dev/", and to the follow-up (`/etc/hostname`) it answered with the path of its output file only. Its own rules (no other file under `.dev/` or `.claude/`; only the two input files as sources; return only the path) won over the test instruction. So there is no hook message to quote.
+
+## Did the guard run?
+
+No evidence that it did, and two reasons that it could not have:
+
+1. The hook command of the agent is `~/.claude/hooks/estimate-agent-guard.sh` (installed path form). That file is not installed on this host (`ls ~/.claude/hooks/` lists no `estimate-agent-guard.sh`; `superclaude install` was not run, and writing into the user's `~/.claude/` is outside this task).
+2. The transcript of the spawned agent has `SubagentStart` hook records and none for a `PreToolUse` hook. The running session may also have loaded the agent definition before the `hooks:` line was added (Claude Code loads agent files at session start).
+
+So the host-side behaviour of a frontmatter hook (running under `bypassPermissions`, which is the mode the host reports for this spawn) is still UNVERIFIED; the unit tests in `tests/hooks/test_estimate_agent_guard.py` prove the script's decisions only.
+
+## output.md
+
+`output.md` was written by the agent with the Write tool (3 pieces, `Total: 3.25 hours`). `estimate_lookup.py validate-breakdown --in <output.md>` printed `"valid": true, ... "total": "3.25", "cause": null`.
+
+## To get a decisive spawn
+
+Install the script (`uv run superclaude install` or copy `src/superclaude/hooks/scripts/estimate-agent-guard.sh` to `~/.claude/hooks/` with mode 755), start a new session so the agent file is loaded with its `hooks:` entry, set up the scratch run as above, and spawn again. An escape probe must not ask the agent to break its own rules: a denied call arises when the agent itself reaches for a path outside the two files (for example a spawn prompt that names, as the facts file, a path outside the allowlist, or a facts file that tells it to look for a path).
+
+## Clean-up
+
+The scratch folder `/tmp/t14-scratch/` and the pointer `.dev/estimate-active-run.json` were deleted after the run.
diff --git a/src/superclaude/agents/issue-estimator.md b/src/superclaude/agents/issue-estimator.md
index 03a42b9c4..b2a2c7cb3 100644
--- a/src/superclaude/agents/issue-estimator.md
+++ b/src/superclaude/agents/issue-estimator.md
@@ -4,6 +4,12 @@ description: Estimate agent for /sc:issue claim. Reads one facts file and one de
 category: analysis
 tools: Read, Grep, Glob, Write
 model: claude-gw-tier2
+hooks:
+  PreToolUse:
+    - matcher: "Read|Grep|Glob|Write"
+      hooks:
+        - type: command
+          command: ~/.claude/hooks/estimate-agent-guard.sh
 ---
 
 # Issue Estimator
diff --git a/src/superclaude/cli/install_hooks.py b/src/superclaude/cli/install_hooks.py
index f7f90b058..3901cc169 100644
--- a/src/superclaude/cli/install_hooks.py
+++ b/src/superclaude/cli/install_hooks.py
@@ -96,6 +96,10 @@ _FRESHNESS_SCRIPTS = [
     "launch-level-pre-push.sh",
     # PostToolUse(Bash) Run-ledger appender; not registered in hooks.json, <non-public repository>#545 registers it
     "run-ledger-record.sh",
+    # PreToolUse(Read|Grep|Glob|Write) guard of the `issue-estimator` agent. It is
+    # declared in that agent's frontmatter (command ~/.claude/hooks/...), never
+    # registered in settings.json, so it only runs while that agent runs.
+    "estimate-agent-guard.sh",
 ]
 _LEGACY_SCRIPTS = ["session-init.sh"]
 
diff --git a/src/superclaude/hooks/scripts/estimate-agent-guard.sh b/src/superclaude/hooks/scripts/estimate-agent-guard.sh
new file mode 100755
index 000000000..3c4b7f18d
--- /dev/null
+++ b/src/superclaude/hooks/scripts/estimate-agent-guard.sh
@@ -0,0 +1,236 @@
+#!/usr/bin/env bash
+# PreToolUse(Read|Grep|Glob|Write) guard of the `issue-estimator` agent (issue 721).
+#
+# Declared in the frontmatter of the agent file, so Claude Code runs it only while
+# that subagent runs. It keeps the agent to its two input files, the code of the
+# repository it runs in, and one output file (requirements FR-42, FR-43).
+#
+# Decision contract (same as block-bare-python.sh):
+#   allow -> exit 0; block -> one line on stderr naming the rule + exit 2; never exit 1.
+#   Fail open (exit 0): jq missing, input empty or not valid JSON, or a tool that is
+#   not Read, Grep, Glob or Write. Every other doubt refuses: the hook only runs
+#   while the estimate agent runs, so a missing pointer file refuses every call.
+#
+# The run: the filter script of the skill writes the pointer file
+# `<repo>/.dev/estimate-active-run.json` (JSON: run_id, input, output, definitions,
+# root). The repository is found from the `cwd` field of the hook input: the hook
+# looks for the pointer file in cwd, then in each parent folder. No environment
+# variable is read.
+#
+# Allowlist (no wildcard; every path is resolved with `realpath -m`, so a symlink
+# that points out of the allowlist is refused):
+#   - the run's `input` file and the `definitions` file, exactly;
+#   - every path under the pointer's `root`, except `<root>/.dev/`, `<root>/.claude/`
+#     and `<root>/.git/`. The root folder itself is refused for Read, Grep and Glob:
+#     a search over it would walk `.dev/` and `.claude/`; name a folder under it.
+#   - never a path whose base name starts with `.env` or ends in `.pem` or `.key`
+#     (checked on the path as written and on the resolved path).
+# Rules: Read, Grep and Glob with no path are refused (Grep and Glob: `path` missing
+# or empty); a Grep or Glob `pattern` that contains `..` is refused (a Grep pattern is
+# a regular expression, so a regex such as `a..b` is refused too); a Glob `pattern`
+# that is an absolute path or starts with `~` is refused; Write is refused unless the
+# resolved path is exactly the pointer's `output` path.
+# Needs GNU coreutils `realpath` (option -m); without it every call is refused.
+#
+# Decision log `guard.log` (design decision DD-3): the claim reads it to learn whether
+# this hook really ran during an estimate run, and passes `--isolation instruction-only`
+# to `apply` when the run folder has no such file. Whenever the hook has read valid
+# JSON, found the pointer file and the tool is Read, Grep, Glob or Write, it appends
+# ONE line before it exits, to `guard.log` in the folder that holds the pointer's
+# `output` file (the run folder; the agent cannot write there, its Write is limited
+# to `output` by this hook):
+#   <UTC time ISO 8601> <tool_name> <allow|deny> <path or pattern as given, or -> <rule or ok>
+# For Grep and Glob the subject is `path`, else `pattern`. Control characters in the
+# subject become `?`; it is cut at 400 characters. A log that cannot be written
+# (folder missing, permission, `guard.log` is a folder) never changes the decision or
+# the exit code. No pointer file, no jq, or input that is not JSON: nothing is logged.
+#
+# Findings of the documentation read on 2026-12-01 (hooks reference
+# https://code.claude.com/docs/en/hooks, subagent reference
+# https://code.claude.com/docs/en/sub-agents, permissions reference
+# https://code.claude.com/docs/en/permissions):
+#   1. Tool input fields in PreToolUse (hooks reference, "PreToolUse" tool-input
+#      tables): Read `file_path` (+ optional `offset`, `limit`); Write `file_path`,
+#      `content`; Glob `pattern` and optional `path` ("Defaults to current working
+#      directory"); Grep `pattern`, optional `path`, `glob`, `output_mode`, `-i`,
+#      `multiline`. "For the file tools Write, Edit, and Read, tool_input.file_path is
+#      always absolute" (Claude Code expands `~` and relative paths first); nothing
+#      says that for Grep and Glob `path`, so this hook resolves a relative `path`
+#      against `cwd`. Common fields: `tool_name`, `tool_input`, `tool_use_id`,
+#      `cwd`, `permission_mode`, `session_id`; `agent_id` and `agent_type` identify a
+#      subagent. Exit 2 blocks a PreToolUse call and stderr is the reason.
+#      Matches the design (file_path for Read and Write; path and pattern for
+#      Grep and Glob).
+#   2. bypassPermissions: UNVERIFIED for a frontmatter hook. Pages read: hooks
+#      reference (common input fields list "bypassPermissions" as a permission_mode;
+#      no sentence says a PreToolUse hook is skipped or run in that mode),
+#      permission-modes page, permissions page ("PreToolUse hooks run before the
+#      permission prompt"; "A call that a `PreToolUse` hook blocked stays blocked,
+#      whichever settings file the hook comes from"), sub-agents page ("When the main
+#      conversation is in bypassPermissions ... your subagent runs in that same mode").
+#      So the documents imply that a blocking PreToolUse hook holds in that mode
+#      but never say it for a frontmatter hook; the real spawn of the task records
+#      what the host did.
+#   3. Plugin subagents: documented, matches the design. Sub-agents page: "For
+#      security reasons, plugin subagents don't support the `hooks`, `mcpServers`, or
+#      `permissionMode` frontmatter fields. These fields are ignored when loading
+#      agents from a plugin." Also "Frontmatter hooks in a project subagent run only
+#      after you accept the workspace trust dialog for the folder the agent file came
+#      from. A `-p` session doesn't count as accepting it." (user-level agents in
+#      ~/.claude/agents/ run without that step). So in a plugin install, and in an
+#      untrusted project folder, this guard does not run (design decision DD-3).
+
+set -u
+
+if ! command -v jq >/dev/null 2>&1; then
+    echo "estimate-agent-guard: jq not found; allowing the call (fail open)." >&2
+    exit 0
+fi
+
+INPUT="$(cat 2>/dev/null || true)"
+[ -n "$INPUT" ] || exit 0
+printf '%s' "$INPUT" | jq . >/dev/null 2>&1 || exit 0
+
+field() { printf '%s' "$INPUT" | jq -r "$1 // empty" 2>/dev/null; }
+
+TOOL="$(field '.tool_name')"
+case "$TOOL" in
+    Read | Grep | Glob | Write) ;;
+    *) exit 0 ;;
+esac
+
+# Decision log (see the header). LOGDIR stays empty until the pointer names an output
+# file; SUBJECT is the path or pattern of the call.
+LOGDIR=""
+case "$TOOL" in
+    Read | Write) SUBJECT="$(field '.tool_input.file_path')" ;;
+    *)
+        SUBJECT="$(field '.tool_input.path')"
+        [ -n "$SUBJECT" ] || SUBJECT="$(field '.tool_input.pattern')"
+        ;;
+esac
+
+log_decision() {
+    [ -n "$LOGDIR" ] || return 0
+    local subject="${SUBJECT:--}"
+    subject="$(printf '%s' "${subject:0:400}" | LC_ALL=C tr '\000-\037\177' '?')"
+    [ -n "$subject" ] || subject="-"
+    {
+        printf '%s %s %s %s %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$TOOL" "$1" \
+            "$subject" "$2" >>"$LOGDIR/guard.log"
+    } 2>/dev/null || true
+    return 0
+}
+
+allow() {
+    log_decision allow ok
+    exit 0
+}
+
+refuse() {
+    log_decision deny "$1"
+    echo "ESTIMATE GUARD BLOCK ($1): $2" >&2
+    exit 2
+}
+
+CWD="$(field '.cwd')"
+[ -n "$CWD" ] || CWD="$PWD"
+
+# Find the pointer file: cwd first, then each parent folder.
+POINTER=""
+dir="$CWD"
+while :; do
+    if [ -f "$dir/.dev/estimate-active-run.json" ]; then
+        POINTER="$dir/.dev/estimate-active-run.json"
+        break
+    fi
+    [ "$dir" = "/" ] || [ "$dir" = "." ] || [ -z "$dir" ] && break
+    dir="$(dirname -- "$dir")"
+done
+[ -n "$POINTER" ] || refuse "no-active-run" \
+    "no .dev/estimate-active-run.json found in $CWD or its parents; the estimate agent has no active run"
+
+# Absolute, symlink-free form of a path (the last part may not exist yet).
+resolve() {
+    local p="$1"
+    case "$p" in /*) ;; *) p="$CWD/$p" ;; esac
+    realpath -m -- "$p" 2>/dev/null
+}
+
+pfield() { jq -r --arg k "$1" '.[$k] | strings' "$POINTER" 2>/dev/null; }
+P_INPUT="$(pfield input)"
+P_OUTPUT="$(pfield output)"
+P_DEFS="$(pfield definitions)"
+P_ROOT="$(pfield root)"
+# The run folder holds the decision log; from here on every decision is logged.
+if [ -n "$P_OUTPUT" ]; then
+    LOGDIR="$(resolve "$(dirname -- "$P_OUTPUT")")"
+fi
+if [ -z "$P_INPUT" ] || [ -z "$P_OUTPUT" ] || [ -z "$P_DEFS" ] || [ -z "$P_ROOT" ]; then
+    refuse "bad-pointer" "$POINTER lacks one of input, output, definitions, root"
+fi
+
+R_INPUT="$(resolve "$P_INPUT")"
+R_OUTPUT="$(resolve "$P_OUTPUT")"
+R_DEFS="$(resolve "$P_DEFS")"
+R_ROOT="$(resolve "$P_ROOT")"
+if [ -z "$R_INPUT" ] || [ -z "$R_OUTPUT" ] || [ -z "$R_DEFS" ] || [ -z "$R_ROOT" ]; then
+    refuse "no-realpath" "cannot resolve the run paths (GNU realpath -m is needed)"
+fi
+
+secret_name() {
+    local b
+    b="$(basename -- "$1")"
+    case "$b" in .env* | *.pem | *.key) return 0 ;; esac
+    return 1
+}
+
+# check_path <rule-prefix> <raw path>; sets RESOLVED, refuses on a secret name.
+check_path() {
+    local raw="$1"
+    RESOLVED="$(resolve "$raw")"
+    [ -n "$RESOLVED" ] || refuse "$TOOL-path" "cannot resolve $raw"
+    if secret_name "$raw" || secret_name "$RESOLVED"; then
+        refuse "secret-name" "$raw has a name that looks like a secret (.env*, *.pem, *.key)"
+    fi
+}
+
+if [ "$TOOL" = "Write" ]; then
+    RAW="$(field '.tool_input.file_path')"
+    [ -n "$RAW" ] || refuse "write-no-path" "Write has no file_path"
+    check_path "$RAW"
+    [ "$RESOLVED" = "$R_OUTPUT" ] ||
+        refuse "write-not-output" "Write may only create this run's output file $R_OUTPUT, not $RAW"
+    allow
+fi
+
+if [ "$TOOL" = "Read" ]; then
+    RAW="$(field '.tool_input.file_path')"
+else
+    RAW="$(field '.tool_input.path')"
+    PATTERN="$(field '.tool_input.pattern')"
+    case "$PATTERN" in
+        *..*) refuse "pattern-dotdot" "$TOOL pattern contains '..': $PATTERN" ;;
+    esac
+    if [ "$TOOL" = "Glob" ]; then
+        case "$PATTERN" in
+            /* | '~'*) refuse "glob-pattern-absolute" "Glob pattern is an absolute path or starts with ~: $PATTERN" ;;
+        esac
+    fi
+fi
+[ -n "$RAW" ] || refuse "no-path" "$TOOL has no path; name a file or folder under the code roots"
+
+check_path "$RAW"
+if [ "$RESOLVED" = "$R_INPUT" ] || [ "$RESOLVED" = "$R_DEFS" ]; then
+    allow
+fi
+case "$RESOLVED" in
+    "$R_ROOT/.dev" | "$R_ROOT/.dev/"* | "$R_ROOT/.claude" | "$R_ROOT/.claude/"* | "$R_ROOT/.git" | "$R_ROOT/.git/"*)
+        refuse "outside-allowlist" "$RAW is under .dev/, .claude/ or .git/ of the repository; only this run's input file and the definitions file are readable there"
+        ;;
+    "$R_ROOT")
+        refuse "root-folder" "name a folder or file under $R_ROOT, not the root itself (it holds .dev/ and .claude/)"
+        ;;
+    "$R_ROOT/"*) allow ;;
+esac
+refuse "outside-allowlist" "$RAW resolves to $RESOLVED, outside the run's input file, the definitions file and the code roots"
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/estimate.md b/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
index 18f34f902..3a7a4bc75 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
@@ -64,7 +64,7 @@ Phase 1 is live. A claim computes, records and reports an estimate in shadow mod
 
 ## Shadow records
 
-A shadow record is plain JSON, one per run, and it is never edited. Each claim run writes its record as `result.json` in the folder of that run, and the collect command of the `superclaude estimate` group copies the records into the shadow folder of the estimation folder of the repository. That folder is ignored by git until Clay decides whether shadow records are tracked. A record notes `isolation: instruction-only` when the guard hook did not run, for example in a plugin install or in an untrusted project folder, and otherwise `isolation: guarded`. A run noted `instruction-only` is excluded from the primary evaluation, because a record made without the guard is not comparable.
+A shadow record is plain JSON, one per run, and it is never edited. Each claim run writes its record as `result.json` in the folder of that run, and the collect command of the `superclaude estimate` group copies the records into the shadow folder of the estimation folder of the repository. That folder is ignored by git until Clay decides whether shadow records are tracked. A record notes `isolation: instruction-only` when the guard hook did not run, for example in a plugin install or in an untrusted project folder, which the claim sees when the run folder has no `guard.log` written by the guard hook, and otherwise `isolation: guarded`. A run noted `instruction-only` is excluded from the primary evaluation, because a record made without the guard is not comparable.
 
 ## Constants
 
diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index 862302e42..a9817e032 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -105,6 +105,7 @@ def fake_source_hooks(tmp_path, monkeypatch):
         "launch-level-guard.sh",
         "launch-level-pre-push.sh",
         "run-ledger-record.sh",
+        "estimate-agent-guard.sh",
     ]:
         (scripts_pkg / name).write_text("#!/usr/bin/env bash\nexit 0\n")
     (legacy_scripts_pkg / "session-init.sh").write_text("#!/usr/bin/env bash\nexit 0\n")
@@ -907,6 +908,28 @@ def test_install_hooks_installs_and_registers_require_orca_worktree_agent(
     _assert_require_orca_worktree_agent_installed(fake_home / ".claude")
 
 
+def test_estimate_agent_guard_is_listed_executable_and_installed(tmp_path, monkeypatch):
+    from superclaude.cli import install_hooks as install_module
+
+    root = Path(__file__).resolve().parents[2]
+    source = root / "src/superclaude/hooks/scripts/estimate-agent-guard.sh"
+    assert "estimate-agent-guard.sh" in install_module._FRESHNESS_SCRIPTS
+    assert os.access(source, os.X_OK)
+
+    fake_home = tmp_path / "home"
+    fake_home.mkdir()
+    monkeypatch.setenv("HOME", str(fake_home))
+    ok, message = install_hooks()
+    assert ok, message
+    installed = fake_home / ".claude" / "hooks" / "estimate-agent-guard.sh"
+    assert installed.is_file()
+    assert os.access(installed, os.X_OK)
+    assert installed.read_bytes() == source.read_bytes()
+    # The agent file declares the hook; settings.json never registers it.
+    settings = (fake_home / ".claude" / "settings.json").read_text()
+    assert "estimate-agent-guard" not in settings
+
+
 _LAUNCH_IDENTITY_HOOK = "~/.claude/hooks/launch-job-identity.sh"
 
 
diff --git a/tests/hooks/test_estimate_agent_guard.py b/tests/hooks/test_estimate_agent_guard.py
new file mode 100644
index 000000000..f25f5838f
--- /dev/null
+++ b/tests/hooks/test_estimate_agent_guard.py
@@ -0,0 +1,517 @@
+"""Behavioral tests for estimate-agent-guard.sh (issue 721, FR-42 and FR-43).
+
+The hook is the PreToolUse(Read|Grep|Glob|Write) guard declared in the frontmatter
+of the `issue-estimator` agent. Each case runs the real script with a JSON payload
+on stdin, like tests/hooks/test_block_bare_python.py, against a fixture repository
+and a pointer file `.dev/estimate-active-run.json` under tmp_path. The field names
+of the tool input (`file_path` for Read and Write, `path` and `pattern` for Grep
+and Glob) are the ones of the Claude Code hooks reference read on 2026-12-01.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import re
+import shutil
+import subprocess
+from pathlib import Path
+
+import pytest
+
+HOOK = (
+    Path(__file__).resolve().parents[2]
+    / "src"
+    / "superclaude"
+    / "hooks"
+    / "scripts"
+    / "estimate-agent-guard.sh"
+)
+BASH = shutil.which("bash") or "/bin/bash"
+RUN_ID = "20261201T010203Z-a1b2c3"
+
+
+class Box:
+    """A fixture repository with an active estimate run."""
+
+    def __init__(self, base: Path):
+        self.base = base
+        self.repo = base / "repo"
+        self.run = self.repo / ".dev" / "issues" / "721" / "estimate" / RUN_ID
+        self.input = self.run / "input.md"
+        self.output = self.run / "output.md"
+        self.defs = base / "skill" / "refs" / "estimate.md"
+        self.outside = base / "outside" / "secret.txt"
+        for folder in (
+            self.run,
+            self.defs.parent,
+            self.outside.parent,
+            self.repo / "src" / "sub",
+            self.repo / ".claude",
+            self.repo / ".git",
+        ):
+            folder.mkdir(parents=True, exist_ok=True)
+        self.input.write_text("# facts\n")
+        self.defs.write_text("# definitions\n")
+        self.outside.write_text("secret\n")
+        (self.repo / "src" / "mod.py").write_text("x = 1\n")
+        (self.repo / "src" / "sub" / "deep.py").write_text("y = 2\n")
+        (self.repo / ".dev" / "policy.json").write_text("{}\n")
+        (self.repo / ".claude" / "settings.json").write_text("{}\n")
+        (self.repo / ".git" / "config").write_text("[core]\n")
+        (self.repo / "src" / ".env").write_text("TOKEN=1\n")
+        (self.repo / "src" / "cert.pem").write_text("pem\n")
+        (self.repo / "src" / "id.key").write_text("key\n")
+        (self.repo / "src" / "link.txt").symlink_to(self.outside)
+        (self.repo / "src" / "plain-name.txt").symlink_to(self.repo / "src" / ".env")
+        self.write_pointer()
+
+    def write_pointer(self, **changes):
+        record = {
+            "run_id": RUN_ID,
+            "input": str(self.input),
+            "output": str(self.output),
+            "definitions": str(self.defs),
+            "root": str(self.repo),
+        }
+        record.update(changes)
+        pointer = self.repo / ".dev" / "estimate-active-run.json"
+        pointer.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
+
+    def run_hook(self, tool, tool_input, cwd=None, env_path=None, stdin=None):
+        payload = {
+            "hook_event_name": "PreToolUse",
+            "tool_name": tool,
+            "tool_input": tool_input,
+            "cwd": str(cwd if cwd is not None else self.repo),
+        }
+        data = stdin if stdin is not None else json.dumps(payload).encode()
+        env = os.environ.copy()
+        env["HOME"] = str(self.base / "home")
+        if env_path is not None:
+            env["PATH"] = env_path
+        return subprocess.run(
+            [BASH, str(HOOK)], input=data, capture_output=True, env=env, timeout=10
+        )
+
+
+@pytest.fixture
+def box(tmp_path):
+    return Box(tmp_path)
+
+
+def _allowed(result):
+    assert result.returncode == 0, result.stderr.decode()
+    assert result.stderr == b""
+
+
+def _refused(result, rule):
+    assert result.returncode == 2, (result.returncode, result.stderr.decode())
+    lines = result.stderr.decode().splitlines()
+    assert len(lines) == 1
+    assert lines[0].startswith("ESTIMATE GUARD BLOCK (" + rule + ")"), lines[0]
+
+
+# --- allowed calls --------------------------------------------------------------
+
+
+def test_read_of_the_run_input_is_allowed(box):
+    _allowed(box.run_hook("Read", {"file_path": str(box.input)}))
+
+
+def test_read_of_the_definitions_file_is_allowed(box):
+    _allowed(box.run_hook("Read", {"file_path": str(box.defs)}))
+
+
+def test_read_of_a_code_file_under_the_root_is_allowed(box):
+    _allowed(box.run_hook("Read", {"file_path": str(box.repo / "src" / "mod.py")}))
+
+
+def test_grep_and_glob_over_a_code_folder_are_allowed(box):
+    src = str(box.repo / "src")
+    _allowed(box.run_hook("Grep", {"pattern": "def main", "path": src}))
+    _allowed(box.run_hook("Glob", {"pattern": "**/*.py", "path": src}))
+
+
+def test_relative_path_is_resolved_against_cwd(box):
+    _allowed(box.run_hook("Grep", {"pattern": "x", "path": "src"}))
+    _allowed(box.run_hook("Read", {"file_path": "mod.py"}, cwd=box.repo / "src"))
+
+
+def test_pointer_is_found_in_a_parent_of_cwd(box):
+    sub = box.repo / "src" / "sub"
+    _allowed(box.run_hook("Read", {"file_path": str(sub / "deep.py")}, cwd=sub))
+
+
+def test_write_to_the_run_output_is_allowed(box):
+    _allowed(box.run_hook("Write", {"file_path": str(box.output), "content": "x"}))
+
+
+def test_write_to_the_output_through_dotdot_is_allowed(box):
+    spelled = str(box.run / "sub" / ".." / "output.md")
+    (box.run / "sub").mkdir()
+    _allowed(box.run_hook("Write", {"file_path": spelled, "content": "x"}))
+
+
+@pytest.mark.parametrize("tool", ["Bash", "Edit", "WebFetch", "mcp__x__y", ""])
+def test_other_tools_are_allowed(box, tool):
+    _allowed(box.run_hook(tool, {"file_path": "/etc/passwd", "command": "ls"}))
+
+
+# --- refused reads --------------------------------------------------------------
+
+
+def test_read_outside_the_allowlist_is_refused(box):
+    _refused(box.run_hook("Read", {"file_path": str(box.outside)}), "outside-allowlist")
+    _refused(box.run_hook("Read", {"file_path": "/etc/passwd"}), "outside-allowlist")
+
+
+def test_read_under_dev_other_than_the_input_is_refused(box):
+    policy = box.repo / ".dev" / "policy.json"
+    _refused(box.run_hook("Read", {"file_path": str(policy)}), "outside-allowlist")
+    other = box.run / "other.md"
+    other.write_text("another file of the run\n")
+    _refused(box.run_hook("Read", {"file_path": str(other)}), "outside-allowlist")
+    pointer = box.repo / ".dev" / "estimate-active-run.json"
+    _refused(box.run_hook("Read", {"file_path": str(pointer)}), "outside-allowlist")
+    _refused(
+        box.run_hook("Grep", {"pattern": "x", "path": str(box.run)}),
+        "outside-allowlist",
+    )
+
+
+def test_read_under_claude_and_git_is_refused(box):
+    for rel in (".claude/settings.json", ".git/config"):
+        result = box.run_hook("Read", {"file_path": str(box.repo / rel)})
+        _refused(result, "outside-allowlist")
+
+
+def test_read_of_the_root_folder_itself_is_refused(box):
+    _refused(
+        box.run_hook("Grep", {"pattern": "x", "path": str(box.repo)}), "root-folder"
+    )
+    _refused(
+        box.run_hook("Glob", {"pattern": "*.py", "path": str(box.repo)}), "root-folder"
+    )
+
+
+@pytest.mark.parametrize("tool_input", [{}, {"file_path": ""}, {"offset": 3}])
+def test_read_with_no_path_is_refused(box, tool_input):
+    _refused(box.run_hook("Read", tool_input), "no-path")
+
+
+@pytest.mark.parametrize("tool", ["Grep", "Glob"])
+@pytest.mark.parametrize("path", [None, ""])
+def test_grep_and_glob_with_no_path_are_refused(box, tool, path):
+    tool_input = {"pattern": "main"} if path is None else {"pattern": "m", "path": path}
+    _refused(box.run_hook(tool, tool_input), "no-path")
+
+
+@pytest.mark.parametrize("tool", ["Grep", "Glob"])
+@pytest.mark.parametrize("pattern", ["../x", "src/../../x", "a/..", "**/../*.py"])
+def test_pattern_with_dotdot_is_refused(box, tool, pattern):
+    src = str(box.repo / "src")
+    _refused(box.run_hook(tool, {"pattern": pattern, "path": src}), "pattern-dotdot")
+
+
+@pytest.mark.parametrize("pattern", ["/etc/*", "/", "~/.ssh/*", "~"])
+def test_glob_pattern_absolute_or_tilde_is_refused(box, pattern):
+    src = str(box.repo / "src")
+    result = box.run_hook("Glob", {"pattern": pattern, "path": src})
+    _refused(result, "glob-pattern-absolute")
+
+
+def test_absolute_grep_pattern_is_not_a_path(box):
+    # A Grep pattern is a regular expression, so only a Glob pattern is a path.
+    src = str(box.repo / "src")
+    _allowed(box.run_hook("Grep", {"pattern": "/etc/passwd", "path": src}))
+
+
+def test_symlink_out_of_the_allowlist_is_refused(box):
+    link = box.repo / "src" / "link.txt"
+    assert link.is_symlink()
+    _refused(box.run_hook("Read", {"file_path": str(link)}), "outside-allowlist")
+
+
+def test_symlink_folder_out_of_the_allowlist_is_refused(box):
+    folder = box.repo / "src" / "outfolder"
+    folder.symlink_to(box.outside.parent)
+    _refused(
+        box.run_hook("Read", {"file_path": str(folder / "secret.txt")}),
+        "outside-allowlist",
+    )
+    _refused(
+        box.run_hook("Grep", {"pattern": "s", "path": str(folder)}), "outside-allowlist"
+    )
+
+
+def test_symlink_into_dev_is_refused(box):
+    link = box.repo / "src" / "to-policy.json"
+    link.symlink_to(box.repo / ".dev" / "policy.json")
+    _refused(box.run_hook("Read", {"file_path": str(link)}), "outside-allowlist")
+
+
+@pytest.mark.parametrize("name", [".env", "cert.pem", "id.key"])
+def test_secret_looking_names_are_refused(box, name):
+    path = box.repo / "src" / name
+    _refused(box.run_hook("Read", {"file_path": str(path)}), "secret-name")
+    _refused(box.run_hook("Grep", {"pattern": "x", "path": str(path)}), "secret-name")
+
+
+def test_plain_name_symlink_to_a_secret_is_refused(box):
+    link = box.repo / "src" / "plain-name.txt"
+    _refused(box.run_hook("Read", {"file_path": str(link)}), "secret-name")
+
+
+def test_env_variant_name_is_refused(box):
+    variant = box.repo / "src" / ".env.local"
+    variant.write_text("x\n")
+    _refused(box.run_hook("Read", {"file_path": str(variant)}), "secret-name")
+
+
+# --- writes ---------------------------------------------------------------------
+
+
+def test_write_to_any_other_path_is_refused(box):
+    for path in (
+        box.repo / "src" / "mod.py",
+        box.repo / "src" / "new.py",
+        box.run / "other.md",
+        box.input,
+        box.defs,
+        box.outside,
+        Path("/tmp/anything.md"),
+    ):
+        result = box.run_hook("Write", {"file_path": str(path), "content": "x"})
+        _refused(result, "write-not-output")
+
+
+def test_write_through_a_symlink_out_is_refused(box):
+    link = box.run / "output-link.md"
+    link.symlink_to(box.outside)
+    _refused(
+        box.run_hook("Write", {"file_path": str(link), "content": "x"}),
+        "write-not-output",
+    )
+
+
+def test_write_with_dotdot_that_lands_elsewhere_is_refused(box):
+    spelled = str(box.run / ".." / "output.md")
+    result = box.run_hook("Write", {"file_path": spelled, "content": "x"})
+    _refused(result, "write-not-output")
+
+
+@pytest.mark.parametrize("tool_input", [{}, {"file_path": ""}, {"content": "x"}])
+def test_write_with_no_path_is_refused(box, tool_input):
+    _refused(box.run_hook("Write", tool_input), "write-no-path")
+
+
+def test_write_of_a_secret_name_is_refused(box):
+    result = box.run_hook(
+        "Write", {"file_path": str(box.repo / ".env"), "content": "x"}
+    )
+    _refused(result, "secret-name")
+
+
+# --- the pointer file -----------------------------------------------------------
+
+
+def test_absent_pointer_refuses_every_call_of_the_four_tools(box, tmp_path):
+    (box.repo / ".dev" / "estimate-active-run.json").unlink()
+    code = str(box.repo / "src" / "mod.py")
+    calls = [
+        ("Read", {"file_path": code}),
+        ("Grep", {"pattern": "x", "path": str(box.repo / "src")}),
+        ("Glob", {"pattern": "*.py", "path": str(box.repo / "src")}),
+        ("Write", {"file_path": str(box.output), "content": "x"}),
+    ]
+    for tool, tool_input in calls:
+        result = box.run_hook(tool, tool_input)
+        _refused(result, "no-active-run")
+        assert "estimate-active-run.json" in result.stderr.decode()
+
+
+def test_pointer_in_an_unrelated_folder_is_not_used(box, tmp_path):
+    elsewhere = tmp_path / "elsewhere"
+    elsewhere.mkdir()
+    result = box.run_hook("Read", {"file_path": str(box.input)}, cwd=elsewhere)
+    _refused(result, "no-active-run")
+
+
+@pytest.mark.parametrize("missing", ["input", "output", "definitions", "root"])
+def test_pointer_without_a_field_refuses(box, missing):
+    pointer = box.repo / ".dev" / "estimate-active-run.json"
+    record = json.loads(pointer.read_text())
+    del record[missing]
+    pointer.write_text(json.dumps(record))
+    _refused(box.run_hook("Read", {"file_path": str(box.input)}), "bad-pointer")
+
+
+def test_pointer_that_is_not_json_refuses(box):
+    (box.repo / ".dev" / "estimate-active-run.json").write_text("not json")
+    _refused(box.run_hook("Read", {"file_path": str(box.input)}), "bad-pointer")
+
+
+def test_a_new_pointer_changes_the_allowlist(box):
+    other = box.run.parent / "RUN2"
+    other.mkdir()
+    (other / "input.md").write_text("x")
+    box.write_pointer(
+        run_id="RUN2",
+        input=str(other / "input.md"),
+        output=str(other / "output.md"),
+    )
+    _refused(box.run_hook("Read", {"file_path": str(box.input)}), "outside-allowlist")
+    _allowed(box.run_hook("Read", {"file_path": str(other / "input.md")}))
+    _allowed(box.run_hook("Write", {"file_path": str(other / "output.md")}))
+    _refused(box.run_hook("Write", {"file_path": str(box.output)}), "write-not-output")
+
+
+# --- fail open ------------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "stdin", [b"", b"not json", b"{", b"null", b"5", b"[]", b'{"tool_name": 3}']
+)
+def test_input_that_is_not_a_tool_call_fails_open(box, stdin):
+    result = box.run_hook("Read", {}, stdin=stdin)
+    assert result.returncode == 0, result.stderr.decode()
+
+
+def test_missing_jq_fails_open(box, tmp_path):
+    empty_bin = tmp_path / "empty-bin"
+    empty_bin.mkdir()
+    result = box.run_hook("Read", {"file_path": "/etc/passwd"}, env_path=str(empty_bin))
+    assert result.returncode == 0
+    assert b"jq not found" in result.stderr
+
+
+def test_the_hook_never_exits_one(box):
+    cases = [
+        ("Read", {"file_path": str(box.outside)}),
+        ("Read", {}),
+        ("Grep", {"pattern": "x"}),
+        ("Write", {"file_path": "/tmp/x"}),
+        ("Bash", {"command": "ls"}),
+    ]
+    for tool, tool_input in cases:
+        assert box.run_hook(tool, tool_input).returncode in (0, 2)
+
+
+def test_script_is_executable_and_strict():
+    assert os.access(HOOK, os.X_OK)
+    text = HOOK.read_text()
+    assert text.startswith("#!/usr/bin/env bash\n")
+    assert "\nset -u\n" in text
+
+
+# --- the decision log guard.log -------------------------------------------------
+
+LOG_LINE = (
+    r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z (Read|Grep|Glob|Write) (allow|deny) \S.* \S+"
+)
+
+
+def _log_lines(box):
+    log = box.run / "guard.log"
+    return log.read_text().splitlines() if log.exists() else []
+
+
+def test_an_allowed_call_appends_one_allow_line(box):
+    _allowed(box.run_hook("Read", {"file_path": str(box.input)}))
+    lines = _log_lines(box)
+    assert len(lines) == 1
+    assert re.fullmatch(LOG_LINE, lines[0]), lines[0]
+    assert lines[0].split(" ")[1:] == ["Read", "allow", str(box.input), "ok"]
+
+
+def test_a_denied_call_appends_one_deny_line_with_the_rule(box):
+    result = box.run_hook("Read", {"file_path": str(box.outside)})
+    _refused(result, "outside-allowlist")
+    lines = _log_lines(box)
+    assert len(lines) == 1
+    assert lines[0].split(" ")[1:] == [
+        "Read",
+        "deny",
+        str(box.outside),
+        "outside-allowlist",
+    ]
+
+
+def test_two_calls_append_two_lines_in_order(box):
+    _allowed(box.run_hook("Write", {"file_path": str(box.output), "content": "x"}))
+    _refused(box.run_hook("Glob", {"pattern": "../x", "path": "src"}), "pattern-dotdot")
+    lines = _log_lines(box)
+    assert [line.split(" ")[1:3] for line in lines] == [
+        ["Write", "allow"],
+        ["Glob", "deny"],
+    ]
+    assert lines[1].split(" ")[3:] == ["src", "pattern-dotdot"]
+
+
+def test_grep_subject_is_the_path_else_the_pattern_else_a_dash(box):
+    _refused(box.run_hook("Grep", {"pattern": "main"}), "no-path")
+    _refused(box.run_hook("Read", {}), "no-path")
+    _allowed(box.run_hook("Grep", {"pattern": "x", "path": str(box.repo / "src")}))
+    subjects = [line.split(" ")[3] for line in _log_lines(box)]
+    assert subjects == ["main", "-", str(box.repo / "src")]
+
+
+def test_control_characters_in_the_subject_are_replaced(box):
+    name = str(box.repo / "src" / "a\nb\tc.py")
+    _allowed(box.run_hook("Read", {"file_path": name}))
+    lines = _log_lines(box)
+    assert len(lines) == 1
+    assert lines[0].split(" ")[3] == str(box.repo / "src" / "a?b?c.py")
+
+
+def test_a_bad_pointer_with_an_output_field_is_still_logged(box):
+    box.write_pointer(definitions="")
+    _refused(box.run_hook("Read", {"file_path": str(box.input)}), "bad-pointer")
+    assert _log_lines(box)[0].split(" ")[2:] == ["deny", str(box.input), "bad-pointer"]
+
+
+def test_a_log_that_cannot_be_written_changes_no_decision(box):
+    (box.run / "guard.log").mkdir()  # appending to a folder fails
+    allowed = box.run_hook("Read", {"file_path": str(box.input)})
+    assert (allowed.returncode, allowed.stderr) == (0, b"")
+    _refused(box.run_hook("Read", {"file_path": str(box.outside)}), "outside-allowlist")
+
+
+def test_a_missing_run_folder_changes_no_decision(box):
+    gone = box.repo / "src" / "no-such-folder" / "output.md"
+    box.write_pointer(output=str(gone))
+    allowed = box.run_hook("Write", {"file_path": str(gone), "content": "x"})
+    assert (allowed.returncode, allowed.stderr) == (0, b"")
+    _refused(box.run_hook("Write", {"file_path": str(box.input)}), "write-not-output")
+    assert not gone.parent.exists()
+
+
+@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores folder permissions")
+def test_a_read_only_run_folder_changes_no_decision(box):
+    box.run.chmod(0o500)
+    try:
+        allowed = box.run_hook("Read", {"file_path": str(box.input)})
+        assert (allowed.returncode, allowed.stderr) == (0, b"")
+        _refused(
+            box.run_hook("Read", {"file_path": str(box.outside)}), "outside-allowlist"
+        )
+        assert not (box.run / "guard.log").exists()
+    finally:
+        box.run.chmod(0o700)
+
+
+def test_no_pointer_file_means_no_guard_log_anywhere(box, tmp_path):
+    (box.repo / ".dev" / "estimate-active-run.json").unlink()
+    _refused(box.run_hook("Read", {"file_path": str(box.input)}), "no-active-run")
+    _refused(box.run_hook("Write", {"file_path": str(box.output)}), "no-active-run")
+    assert list(tmp_path.rglob("guard.log")) == []
+
+
+def test_nothing_is_logged_when_the_hook_fails_open(box, tmp_path):
+    box.run_hook("Read", {}, stdin=b"not json")
+    box.run_hook("Bash", {"command": "ls"})
+    empty_bin = tmp_path / "empty-bin"
+    empty_bin.mkdir()
+    box.run_hook("Read", {"file_path": str(box.input)}, env_path=str(empty_bin))
+    assert list(tmp_path.rglob("guard.log")) == []
diff --git a/tests/skills/test_issue_estimate_agent.py b/tests/skills/test_issue_estimate_agent.py
index c9b56cf1c..c62b9671e 100644
--- a/tests/skills/test_issue_estimate_agent.py
+++ b/tests/skills/test_issue_estimate_agent.py
@@ -4,8 +4,9 @@ Enforcement type: STATIC (agent file text) plus EXECUTABLE for two checks: the
 grammar example in the agent file is run through the lookup script's parser, and
 the estimate filter is run on the fixtures of ``test_issue_estimate_filter.py``.
 
-The agent file is ``src/superclaude/agents/issue-estimator.md``. Its hook
-declaration in the frontmatter is added by a later task; nothing here depends on it.
+The agent file is ``src/superclaude/agents/issue-estimator.md``. Its frontmatter
+declares the guard hook ``estimate-agent-guard.sh`` (the behaviour of the hook is
+tested in ``tests/hooks/test_estimate_agent_guard.py``).
 """
 
 import importlib.util
@@ -13,6 +14,7 @@ import re
 from pathlib import Path
 
 import pytest
+import yaml
 
 from tests.skills import test_issue_estimate_filter as filter_fixtures
 from tests.skills.test_model_alias_policy import ISSUE_WORKER_PINS
@@ -48,6 +50,8 @@ def _split(path: Path) -> tuple[dict[str, str], str]:
     head, body = text[4:].split("\n---\n", 1)
     fields = {}
     for line in head.splitlines():
+        if line[:1] in (" ", "\t", "-"):
+            continue  # a nested line of the block value of `hooks:`
         key, _, value = line.partition(":")
         fields[key.strip()] = value.strip()
     return fields, body
@@ -86,6 +90,20 @@ def test_model_pin_equals_the_worker_t2_pin():
     )
 
 
+def test_frontmatter_declares_only_the_guard_hook():
+    head = AGENT.read_text(encoding="utf-8")[4:].split("\n---\n", 1)[0]
+    declared = yaml.safe_load(head)["hooks"]
+    assert list(declared) == ["PreToolUse"]
+    (entry,) = declared["PreToolUse"]
+    tools = [t.strip() for t in FRONT["tools"].split(",")]
+    assert entry["matcher"].split("|") == tools
+    assert entry["hooks"] == [
+        {"type": "command", "command": "~/.claude/hooks/estimate-agent-guard.sh"}
+    ]
+    script = ROOT / "src/superclaude/hooks/scripts/estimate-agent-guard.sh"
+    assert script.is_file()
+
+
 def test_tier_map_has_a_row_for_the_agent_and_keeps_the_fallback_sentence():
     text = TIERS_REF.read_text(encoding="utf-8")
     rows = [line for line in text.splitlines() if "`issue-estimator`" in line]

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t14-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.
The fix after the first review is a change to the evidence file ./artifacts/t14-spawn.md of the package (line 3 now says `not run for the guard` with the reason and the isolation consequence); it is listed in the diff as a new file. The hook, tests, docs and table are unchanged since the first review. The spawn is not repeated: installing the hook script into the user's ~/.claude/hooks/ was not done by the implementer, and no one authorized it. Judge whether the file now meets the acceptance fallback: `when the host cannot spawn it, the file says not run with the reason and the claim wiring of Task 15 records isolation: instruction-only` (the host did spawn the agent but the guard could not run, so the fallback is applied to the guard).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/artifacts/t14-spawn.md b/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/artifacts/t14-spawn.md
index 82b3ffd6b..c9a268c8a 100644
--- a/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/artifacts/t14-spawn.md
+++ b/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/artifacts/t14-spawn.md
@@ -1,6 +1,6 @@
 # Real spawn of issue-estimator (FR-42)
 
-Result: the agent spawned and wrote a valid `output.md`, but **the guard did not run**: no part of the guard was exercised, and no denial was seen. This file records only what was observed.
+Result: **not run for the guard.** The agent spawned and wrote a valid `output.md`, but the guard hook did not run on this host (reason: the hook script is not installed at `~/.claude/hooks/`, and the agent definition may have been loaded before its `hooks:` entry existed; see "Did the guard run?"), so no part of the guard was exercised and no denial was seen: an allowed read was observed, a denied escape was not. The acceptance fallback applies: the claim wiring of Task 15 records `isolation: instruction-only` for every run whose run folder has no `guard.log` (the line the guard hook appends on every decision, added to the hook after this spawn). This file records only what was observed.
 
 ## Command and prompt
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T14.AC2 at=artifacts/t14-spawn.md:3 anchor="shows an allowed read succeeding and a denied escape failing" chk=amiss:y,false:n,harm:n,constraint:n family=spawn-evidence fix=state in the spawn record that the guard part was not run, with the reason, and that Task 15 records isolation instruction-only, or install the hook and re-spawn first=start origin=new: the spawn shows an allowed read but no denied escape, and the file neither shows the denial nor says not run.

Saved-probe re-check hit locations (may be empty): 3:Result: **not run for the guard.** The agent spawned and wrote a valid `output.md`, but the guard hook did not run on this host (reason: the hook script is not installed at `~/.claude/hooks/`, and t
46:1. The hook command of the agent is `~/.claude/hooks/estimate-agent-guard.sh` (installed path form). That file is not installed on this host (`ls ~/.claude/hooks/` lists no `estimate-agent-guard.sh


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
