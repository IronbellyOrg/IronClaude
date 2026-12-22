fd55b2301f1f69ac2f7bd3e0a5b92af3abaac7a8
Review one task for spec compliance.

Task brief: ## Task 10: Add the runner, the record arrays, the gate and the version header to the hook

Depends on: Task 6, Task 7, Task 8, Task 9

Edit `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (bash, `#!/bin/bash -p`, `LC_ALL=C`, `set -f`). Set line 2 to `# launch-level-pre-push-version: 5` and reword the header sentence at line 12 to: no file is written; git is called only for a governed push, read-only, with a cleared environment, and never over the network. In the same task change `L2_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (line 1022) and in the `tests/cli` install-hooks test file (line 1209, edited with the file tools) to the same `# launch-level-pre-push-version: 5` line, because `_l2_packaged` (lines 1386-1387) rejects a hook that lacks the constant's line and the `Repo` fixture asserts a successful install (`tests/hooks/test_launch_level_pre_push.py` lines 152-155); the sha256 pin (line 1210 of the same test file) is left for Task 14. Add globals near line 22: `L2_GIT=/usr/bin/git` on its own line, `L2_WT=$PWD` captured before `l2_actor` runs, `L2_UPD_LOCAL=()`, `L2_UPD_REMOTE=()`, `L2_NEW_LOCAL=()`. In `l2_record` (lines 191-213), after the protected and off-branch logic and only for a valid record, append the local oid of a non-delete record (`F2` not all zeros; zero detection accepts 40 and 64 characters as `l2_check` does) to `L2_NEW_LOCAL` when `F4` (remote oid) is all zeros, else append `F2` to `L2_UPD_LOCAL` and `F4` to `L2_UPD_REMOTE` at the same index. Add `l2_git` (the one runner: `/usr/bin/env -i HOME="$L2_HOME" PATH=/usr/bin:/bin LC_ALL=C GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 GIT_NO_LAZY_FETCH=1 GIT_NO_REPLACE_OBJECTS=1 /usr/bin/timeout "$L2_T" "$L2_GIT" -c core.fsmonitor=false --no-pager --literal-pathspecs -C "$L2_WT" "$@"`, stderr to `/dev/null`, stdin left to the caller; apply any fallback of `./artifacts/t4-probe-decisions.md` for probes 1, 11 and 12), `l2_budget` (sets `L2_T` to the smaller of 10 and `30 - SECONDS`; fails when under 2 seconds remain) and `l2_refuse` (prints one message in the existing `$L2_P` style ending "A person reviews and pushes." and exits 1, never naming a bypass). The three messages are `L2-IGNORED: a governed launch session may not push <path or a path>, which the ignore rules match and which a pushed commit adds; the whole push was refused.`, `L2-IGNORE-RULES: a governed launch session may not push while it cannot prove or while it weakens the ignore rules (<why>); the whole push was refused.` and `L2-PATHS-UNKNOWN: could not list the pushed paths (<why>); the whole push was refused.` Add one main-flow line before line 248 that calls `l2_paths` only when the actor is governed, `L2_HIT` and `L2_OFF` are empty and an array is non-empty; give `l2_paths` a first line `SECONDS=0` and, for now, only the gate (the stages come in Tasks 11 and 12).

Acceptance criteria:
- T10.AC1: `bash -n` passes on the hook, version line 2 reads version 5, the header sentence is reworded, both `L2_VERSION_LINE` constants read the same version 5 line, and `install_l2` returns `installed` for a fresh clone in the `Repo` fixture (the existing tests of `tests/hooks/test_launch_level_pre_push.py` run with `-k "not test_t23_hook_sha256_pinned_with_version_line"` show no setup failure).
- T10.AC2: Ordinary-actor tests (`test_td3_ordinary_does_not_read_stdin`, `test_t19_t19a_ordinary_never_reads_stdin`) pass unchanged and `allowed_ordinary_actor_no_git` and `allowed_delete_only` pass; the malformed, protected and off-branch refusals keep their text and priority (`order_protected_beats_ignored` passes).
- T10.AC3: The smoke test of the `L2_GIT=` seam from Task 5 passes, and the hook still exits 2 for a malformed stream before any array is used.
- T10.AC4: The callers `l2_record` (called by `l2_read`, hook lines 226 and 232) and the main flow at line 248 still behave for existing records.
- T10.AC5: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:238
Global constraints: ## Constraints

- Scope: the only behaviour change is one new stage, `l2_paths`, in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and its byte-equal plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. The first-layer guard `src/superclaude/hooks/scripts/launch-level-guard.sh` (version 6) is not edited; its xargs and parallel refusal (lines 324-327) and its tests (`tests/hooks/test_launch_level_guard.py` lines 2403-2411) stay as they are. No pre-commit hook, no change to the claim's install logic in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` except the version constant, no unknown-actor policy change, no content scanning, no network call from the hook, no file written by the hook.
- Owner choices: the five open owner decisions of the source (new-ref route, unknown actors, stale-hook replacement, a `.gitignore` negation for issue logs, residual sentences) are built at their recommended defaults, which keep today's behaviour. Nothing in this plan waits on an owner answer; a non-default choice is a separate change.
- Source of truth: edit `src/superclaude/` and `plugins/superclaude/` only. `.claude/` holds gitignored copies made by `make sync-dev`; nothing under `.claude/` is ever staged.
- Python and tests: all Python runs through `uv run` (`uv run pytest <path> -v`); never `python -m`, bare `pip` or `python script.py`.
- The agent's own shell runs under the launch guard, which refuses forced adds and other git forms. Every git operation of a test (preparing leak shapes with `git add -f`, plumbing commits, probes) runs inside pytest through Python `subprocess`, the way the `Repo` fixture in `tests/hooks/test_launch_level_pre_push.py` already does; the plan never asks the agent to run a forced add in its own shell.
- Test environment and evidence: a red gate is fixed by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as mode 755). Run one full test run alone, in the background, and wait on the process itself or bound the wait. Keep only the summary and failure lines of full test runs as evidence in `./artifacts/` (never a whole verbose log). A failure that remains is shown to fail identically on a clean copy of `origin/integration` and is named.
- Git: feature branch only, never `master` or `main`; `.dev/tasks/` is staged by the executor; no commit or push happens inside these tasks.
- Every behavioural test is written before the hook change and must fail against the version 4 hook; a probe that contradicts the source's design records the fallback named in the source's probe table and the later tasks follow it.
- Version constants move with the hook: Task 10 changes `L2_VERSION_LINE` in `orca_worktree.py` and in the `tests/cli` install-hooks test file together with the hook's own version line, so the `Repo` fixture can still install the hook. From Task 10 until Task 14 re-pins the sha256, exactly two digest-pin tests are expected to fail because the hook bytes change with every edit: `test_t23_hook_sha256_pinned_with_version_line` in `tests/hooks/test_launch_level_pre_push.py` and the sha256 pin test of the `tests/cli` install-hooks test file. Every pytest acceptance of Tasks 10 to 12 that runs `tests/hooks/test_launch_level_pre_push.py` adds `-k "not test_t23_hook_sha256_pinned_with_version_line"`; the pin tests of the `tests/cli` folder are run only in Tasks 13 and 14, selected with `-k "launch_level_pre_push_script"`, and show the sha256 pin failing until Task 14.
- Shell commands and the launch guard: the agent's shell refuses any command whose text contains the name of the install-hooks test file (the guard reads it as tampering with hooks). No shell command in any task names that file: run the `tests/cli` folder (`uv run pytest tests/cli -q`) or select with `-k`, and read or edit the file only with the file tools. If a file tool is also refused for it, stop that task, report blocked with the guard's text and do not work around it.
Start sha: fd55b2301f1f69ac2f7bd3e0a5b92af3abaac7a8
Diff against the start snapshot: diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index 21369b4d8..8c8fda30e 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -1,5 +1,5 @@
 #!/bin/bash -p
-# launch-level-pre-push-version: 4
+# launch-level-pre-push-version: 5
 # Launch-level L2 git pre-push hook, IronbellyOrg/IronClaude issue #441.
 # Installed by the claim as <git-common-dir>/hooks/pre-push next to its data
 # file pre-push.launch-level (line 1: pinned HOME, line 2: pinned uv directory).
@@ -9,7 +9,8 @@
 # unknown actor is refused only for those four refs. A governed session whose level record
 # is full-submit (issue 1143) may push only to refs/heads/<the branch on the record's second
 # line>; with no usable branch on the record it pushes nothing. Exit 0 allows, 1 refuses, 2
-# refuses a malformed stream. Arguments are ignored; no file is written and git is never called.
+# refuses a malformed stream. Arguments are ignored; no file is written; git is called only
+# for a governed push, read-only, with a cleared environment, and never over the network.
 # -p: bash ignores BASH_ENV, ENV, SHELLOPTS and imported functions. Linux only.
 
 LC_ALL=C
@@ -19,6 +20,12 @@ set -f
 L2_PROTECTED=(refs/heads/main refs/heads/master refs/heads/integration refs/heads/staging) # identity-floor
 L2_HOOKS=${0%/*}
 L2_DATA=$L2_HOOKS/pre-push.launch-level
+L2_GIT=/usr/bin/git
+L2_WT=$PWD # the worktree top; git hooks run there, and l2_actor's cd is in a subshell
+L2_T=10    # per-call git cap in seconds, set by l2_budget
+L2_UPD_LOCAL=()  # local oids of update records, paired by index with L2_UPD_REMOTE
+L2_UPD_REMOTE=()
+L2_NEW_LOCAL=()  # local oids of new refs (remote oid all zeros)
 L2_HOME=
 L2_UVDIR=
 L2_ACTOR=unknown
@@ -210,6 +217,15 @@ l2_record() {
             L2_OFF=$F3
         fi
     fi
+    # A delete (local oid all zeros) has nothing to list; a new ref has an all-zero remote oid.
+    # l2_check has already fixed both oids at 40 or 64 lowercase hex characters.
+    [[ $F2 =~ ^0+$ ]] && return
+    if [[ $F4 =~ ^0+$ ]]; then
+        L2_NEW_LOCAL+=("$F2")
+    else
+        L2_UPD_LOCAL+=("$F2")
+        L2_UPD_REMOTE+=("$F4")
+    fi
 }
 
 # NFR-010: read stdin to EOF in 4096-byte chunks; read -d '' stops at a NUL, so
@@ -235,6 +251,47 @@ l2_read() {
     done
 }
 
+# Issue 1169: the one git runner. Cleared environment, no lazy fetch, no replace objects, no
+# fsmonitor program, no pager, a per-call timeout. It carries no --literal-pathspecs: the
+# constant :(glob) calls need the magic, and check-ignore rejects the flag (probe 12 and 15);
+# a caller that needs it passes it as its first argument. Stdin belongs to the caller.
+l2_git() {
+    /usr/bin/env -i HOME="$L2_HOME" PATH=/usr/bin:/bin LC_ALL=C GIT_CONFIG_NOSYSTEM=1 \
+        GIT_TERMINAL_PROMPT=0 GIT_NO_LAZY_FETCH=1 GIT_NO_REPLACE_OBJECTS=1 \
+        /usr/bin/timeout "$L2_T" "$L2_GIT" -c core.fsmonitor=false --no-pager -C "$L2_WT" "$@" 2>/dev/null
+}
+
+# Set L2_T to the smaller of 10 and the seconds left of the 30-second total; fail when under 2 remain.
+l2_budget() {
+    local left=$((30 - SECONDS))
+    (( left >= 2 )) || return 1
+    L2_T=$(( left < 10 ? left : 10 ))
+}
+
+# $1 is the code (IGNORED, IGNORE-RULES or PATHS-UNKNOWN), $2 the why, $3 the first ignored path.
+# Prints one line and exits 1; the message never names a way around the refusal.
+l2_refuse() {
+    local why=$2 path=$3 msg
+    case $1 in
+    IGNORED)
+        [[ -n $path && $path != *[[:cntrl:]]* ]] || path='a path'
+        msg="L2-IGNORED: a governed launch session may not push $path, which the ignore rules match and which a pushed commit adds; the whole push was refused." ;;
+    IGNORE-RULES)
+        msg="L2-IGNORE-RULES: a governed launch session may not push while it cannot prove or while it weakens the ignore rules ($why); the whole push was refused." ;;
+    *)
+        msg="L2-PATHS-UNKNOWN: could not list the pushed paths ($why); the whole push was refused." ;;
+    esac
+    printf '%s\n' "$L2_P $msg A person reviews and pushes." >&2
+    exit 1
+}
+
+# The committed-path check for a governed push. Stages P1 to P6 follow; for now only the gate
+# in the main flow below decides whether it runs. SECONDS is reset because bash -p imports it.
+l2_paths() {
+    SECONDS=0
+    return 0
+}
+
 l2_actor
 [[ $L2_ACTOR != ordinary ]] || exit 0
 [[ $L2_ACTOR != governed ]] || l2_level
@@ -245,6 +302,7 @@ if [[ -n $L2_BAD_N ]]; then
     printf '%s\n' "$L2_P L2-MALFORMED: git sent pre-push record $L2_BAD_N that this hook cannot read ($L2_BAD_CHECK); the whole push was refused." >&2
     exit 2
 fi
+if [[ $L2_ACTOR == governed && -z $L2_HIT && -z $L2_OFF ]] && (( ${#L2_UPD_LOCAL[@]} + ${#L2_NEW_LOCAL[@]} > 0 )); then l2_paths; fi
 [[ -n $L2_HIT || -n $L2_OFF ]] || exit 0
 if [[ $L2_ACTOR == governed ]]; then
     if [[ -n $L2_HIT ]]; then
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 7b9dabeec..575b8b240 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1019,7 +1019,7 @@ L2_ABSENT_WHY = "the owned L2 pre-push hook is not in effect for this worktree:
 GUARD_COMMAND = "~/.claude/hooks/launch-level-guard.sh"
 IDENTITY_COMMAND = "~/.claude/hooks/launch-job-identity.sh"
 GUARD_VERSION_LINE = "# launch-level-guard-version: 6"
-L2_VERSION_LINE = "# launch-level-pre-push-version: 4"
+L2_VERSION_LINE = "# launch-level-pre-push-version: 5"
 GOVERNED_TOOLS = (
     "Bash",
     "Skill",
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
