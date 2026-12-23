a849c8912acbfd7d6b9b34f11030da0a5c6bab39
Review one task for spec compliance.

Task brief: ## Task 1: Add the digest-pinned version 5 hook fixture

Create `tests/hooks/fixtures/launch-level-pre-push-v5.sh` as a byte-exact copy of the hook as committed at baseline `f7c196369` (run `git show f7c196369:src/superclaude/hooks/scripts/launch-level-pre-push.sh`, which prints the version 5 text; the working copy of the hook is still unchanged when this task runs). Keep its executable bit. In `tests/hooks/test_launch_level_pre_push.py`, next to `V4_HOOK` and `V4_HOOK_SHA256` (lines 1329 and 1330) add `V5_HOOK` and `V5_HOOK_SHA256`, and add `test_vendored_v5_hook_digest` next to `test_vendored_v4_hook_digest` (line 1437) with the same three assertions: the sha256 equals the pin, line 2 is `# launch-level-pre-push-version: 5`, the file is executable. The pin must equal the `L2_HOOK_SHA256` value currently in `tests/cli/test_install_hooks.py:1210` (`226a366791780be081d52a5431fad69c62a3e5039529b44e4d606b308bf83337`). Do not touch the v4 fixture.

Acceptance criteria:
- T1.AC1: `tests/hooks/fixtures/launch-level-pre-push-v5.sh` exists, is executable and its sha256 equals the value pinned in `V5_HOOK_SHA256` and in `tests/cli/test_install_hooks.py:1210`
- T1.AC2: `uv run pytest tests/hooks/test_launch_level_pre_push.py -k "vendored_v4_hook_digest or vendored_v5_hook_digest" -q` passes, and the v4 fixture file is byte-identical to its committed version (`git diff --stat -- tests/hooks/fixtures/launch-level-pre-push-v4.sh` prints nothing)
Global constraints: - Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused. Because the two sides are edited in different tasks, a test that needs both sides to agree is run only after the later of the two tasks (Task 2 changes the hook, Task 3 the Python side).
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`. A task that runs a second command after its edit gives that output its own file name; no log is overwritten. Where a task says a before-log is not a failing-first proof, it says why.
- Carry into the CHANGELOG sentence of Task 10, and tell the coordinator for the pull request text, the F2 residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the argument or record caps, and the hook header's promise changes on purpose for a new-branch push (a network read, and a login helper run on that call; C1). The pull request names issue 1622 once and says Refs, not Fixes, and no hook is installed by this plan; both are coordinator submit steps, not tasks.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.
Start sha: a849c8912acbfd7d6b9b34f11030da0a5c6bab39
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t1-after.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t1-after.log
new file mode 100644
index 000000000..c0fb8dccc
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t1-after.log
@@ -0,0 +1,18 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 380 items / 378 deselected / 2 selected
+
+tests/hooks/test_launch_level_pre_push.py ..                             [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+  /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.py:93: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1622
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================= 2 passed, 378 deselected, 1 warning in 0.48s =================
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t1-before.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t1-before.log
new file mode 100644
index 000000000..4f7402cd7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t1-before.log
@@ -0,0 +1,35 @@
+# failing-first run: the new test with the fixture file moved aside (the state before Task 1 created it); the file was moved back after the run
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 380 items / 379 deselected / 1 selected
+
+tests/hooks/test_launch_level_pre_push.py F                              [100%]
+
+=================================== FAILURES ===================================
+_________________________ test_vendored_v5_hook_digest _________________________
+tests/hooks/test_launch_level_pre_push.py:1448: in test_vendored_v5_hook_digest
+    data = V5_HOOK.read_bytes()
+           ^^^^^^^^^^^^^^^^^^^^
+/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1050: in read_bytes
+    with self.open(mode='rb') as f:
+         ^^^^^^^^^^^^^^^^^^^^
+/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1044: in open
+    return io.open(self, mode, buffering, encoding, errors, newline)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/hooks/fixtures/launch-level-pre-push-v5.sh'
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+  /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.py:93: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1622
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/hooks/test_launch_level_pre_push.py::test_vendored_v5_hook_digest
+================ 1 failed, 379 deselected, 1 warning in 25.27s =================
+
+rc=1
diff --git a/tests/hooks/fixtures/launch-level-pre-push-v5.sh b/tests/hooks/fixtures/launch-level-pre-push-v5.sh
new file mode 100755
index 000000000..360ee4c67
--- /dev/null
+++ b/tests/hooks/fixtures/launch-level-pre-push-v5.sh
@@ -0,0 +1,789 @@
+#!/bin/bash -p
+# launch-level-pre-push-version: 5
+# Launch-level L2 git pre-push hook, IronbellyOrg/IronClaude issue #441.
+# Installed by the claim as <git-common-dir>/hooks/pre-push next to its data
+# file pre-push.launch-level (line 1: pinned HOME, line 2: pinned uv directory) and, per worktree,
+# pre-push.launch-level.exclude-<key>, the claim's record of the exclude files (read only).
+# The actor is decided first by the launch-job identity selector; an ordinary
+# push exits 0 at once and silently, without reading stdin. A governed push to
+# refs/heads/main, refs/heads/master, refs/heads/integration or refs/heads/staging is refused; an
+# unknown actor is refused only for those four refs. A governed session whose level record
+# is full-submit (issue 1143) may push only to refs/heads/<the branch on the record's second
+# line>; with no usable branch on the record it pushes nothing. Exit 0 allows, 1 refuses, 2
+# refuses a malformed stream. Arguments are ignored; no file is written; git is called only
+# for a governed push, read-only, with a cleared environment, and never over the network. A
+# governed push also runs /usr/bin/stat (rule file identity) and /usr/bin/sha256sum (the exclude
+# files and the worktree key), both read-only.
+# -p: bash ignores BASH_ENV, ENV, SHELLOPTS and imported functions. Linux only.
+
+LC_ALL=C
+export LC_ALL
+set -f
+
+L2_PROTECTED=(refs/heads/main refs/heads/master refs/heads/integration refs/heads/staging) # identity-floor
+L2_HOOKS=${0%/*}
+L2_DATA=$L2_HOOKS/pre-push.launch-level
+L2_GIT=/usr/bin/git
+L2_WT=$PWD # the worktree top; git hooks run there, and l2_actor's cd is in a subshell
+L2_T=10    # per-call git cap in seconds, set by l2_budget
+L2_UPD_LOCAL=()  # local oids of update records, paired by index with L2_UPD_REMOTE
+L2_UPD_REMOTE=()
+L2_NEW_LOCAL=()  # local oids of new refs (remote oid all zeros)
+L2_HOME=
+L2_UVDIR=
+L2_ACTOR=unknown
+L2_WHY=
+L2_RECORD=
+L2_REASON=
+L2_SID=   # the governed session id from the selector
+L2_FS=0   # 1 when that session's level record is full-submit
+L2_BR=    # the branch on a full-submit record; empty when missing or not usable
+L2_OFF=   # the first pushed ref a full-submit session may not push to
+L2_RE_BR='^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$'
+
+# FR-020: two absolute paths, each newline-terminated, in an owned regular file
+# that is neither group- nor other-writable. Sets L2_HOME and L2_UVDIR.
+l2_data() {
+    local meta content line1 line2
+    [[ -f $L2_DATA && ! -L $L2_DATA && -O $L2_DATA ]] || return 1
+    # shortcut: bash has no builtin for mode bits, so /usr/bin/stat reads them
+    # (owner-approved FR-001 exception). Missing, failing or hung stat: untrusted.
+    meta=$(/usr/bin/timeout 5 /usr/bin/stat -c '%a %s' -- "$L2_DATA" </dev/null 2>/dev/null) || return 1
+    [[ $meta =~ ^([0-7]{3,4})\ ([0-9]{1,5})$ ]] || return 1
+    (( (8#${BASH_REMATCH[1]} & 8#022) == 0 && BASH_REMATCH[2] <= 8194 )) || return 1
+    # read -d '' returns 0 only when it meets a NUL byte, which is invalid here.
+    content=
+    IFS= read -r -d '' content <"$L2_DATA" && return 1
+    line1=${content%%$'\n'*}
+    line2=${content#*$'\n'}
+    line2=${line2%%$'\n'*}
+    [[ $content == "$line1"$'\n'"$line2"$'\n' ]] || return 1
+    [[ $line1 == /* && $line2 == /* ]] || return 1
+    L2_HOME=$line1
+    L2_UVDIR=$line2
+    return 0
+}
+
+# FR-021/FR-022: run the selector once with a cleared environment and map its
+# single output line to governed, ordinary or unknown (with a why).
+l2_actor() {
+    local script out rc
+    L2_ACTOR=unknown
+    if ! l2_data; then
+        L2_WHY='no valid data file'
+        return
+    fi
+    script=$L2_HOME/.claude/hooks/launch-job-identity.sh
+    if [[ ! -f $script || ! -x $script ]]; then
+        L2_WHY='identity script missing'
+        return
+    fi
+    # The trailing '.' keeps the selector's own newlines countable.
+    out=$( ( cd / && exec /usr/bin/env -i HOME="$L2_HOME" PATH="$L2_UVDIR:/usr/bin:/bin" UV_NO_CONFIG=1 /usr/bin/timeout 10 "$script" identify "$$" ) </dev/null 2>/dev/null
+        rc=$?
+        printf '.'
+        exit "$rc" )
+    rc=$?
+    if (( rc == 124 )); then
+        L2_WHY='identity check timed out'
+        return
+    fi
+    if (( rc != 0 )); then
+        L2_WHY='identity check failed'
+        return
+    fi
+    L2_WHY='identity unknown'
+    [[ $out == *$'\n.' ]] || return
+    out=${out%$'\n.'}
+    [[ $out != *$'\n'* ]] || return
+    local s1='^\{"status": "ordinary"\}$'
+    local s2='^\{"status": "ordinary", "reason": "released"\}$'
+    local s3='^\{"status": "governed", "session_id": "([A-Za-z0-9][A-Za-z0-9_-]{0,127})"\}$'
+    local s4='^\{"status": "unknown"\}$'
+    # A path with a quote, backslash or control byte cannot be shown safely, so
+    # it falls to the plain unknown why.
+    local s5='^\{"status": "unknown", "reason": "(stale|orphaned|foreign|unreadable)", "record": "(/[^"'"'"'\\[:cntrl:]]*)"\}$'
+    if [[ $out =~ $s1 || $out =~ $s2 ]]; then
+        L2_ACTOR=ordinary
+    elif [[ $out =~ $s3 ]]; then
+        L2_ACTOR=governed
+        L2_SID=${BASH_REMATCH[1]}
+    elif [[ $out =~ $s4 ]]; then
+        L2_WHY='identity unknown'
+    elif [[ $out =~ $s5 ]]; then
+        L2_REASON=${BASH_REMATCH[1]}
+        L2_RECORD=${BASH_REMATCH[2]}
+        L2_WHY="job record $L2_REASON at $L2_RECORD"
+    fi
+    # Every other line stays unknown with why 'identity unknown'.
+}
+
+# Issue 1143: the level record of the governed session, read after the selector has
+# accepted it. Sets L2_FS=1 when its first line is full-submit, and L2_BR to the branch on
+# its second line when that line is a usable branch name (the same characters, no "..",
+# no "//" as the L1 guard). The selector has just named this session governed, so a record
+# that is gone, not a plain file of ours or not readable now fails closed: L2_FS=1 with no
+# branch, and every push is refused.
+l2_level() {
+    local file rec first rest br
+    L2_FS=0
+    L2_BR=
+    [[ -n $L2_SID ]] || return 0
+    file=$L2_HOME/.claude/state/launch-level/sessions/$L2_SID
+    if [[ ! -f $file || -L $file || ! -O $file || ! -r $file ]]; then
+        L2_FS=1
+        return 0
+    fi
+    rec=
+    IFS= read -r -N 300 rec <"$file" 2>/dev/null
+    # A valid record is never empty: an empty read means the file went away or could not be
+    # opened between the checks above and this read, which fails closed too.
+    if [[ -z $rec ]]; then
+        L2_FS=1
+        return 0
+    fi
+    first=${rec%%$'\n'*}
+    [[ $first == full-submit ]] || return 0
+    L2_FS=1
+    case $rec in
+    *$'\n'*) rest=${rec#*$'\n'} ;;
+    *) rest= ;;
+    esac
+    br=${rest%$'\n'}
+    if [[ -n $br && $br != *$'\n'* && $br != *..* && $br != *//* && $br =~ $L2_RE_BR ]]; then
+        L2_BR=$br
+    fi
+    return 0
+}
+
+# FR-004: split one record from the right; field 1 keeps its spaces.
+l2_split() {
+    local rest=$1
+    [[ $rest == *' '*' '*' '* ]] || return 1
+    F4=${rest##* }
+    rest=${rest% *}
+    F3=${rest##* }
+    rest=${rest% *}
+    F2=${rest##* }
+    F1=${rest% *}
+    return 0
+}
+
+# FR-006: set L2_CHECK to the name of the first failed check, or leave it empty.
+# $1 is the record, $2 is 1 when the record contained a NUL byte.
+l2_check() {
+    local oid='^([0-9a-f]{40}|[0-9a-f]{64})$'
+    local ref='^refs/[^/]+/.'
+    L2_CHECK=
+    if [[ -z $1 && $2 != 1 ]]; then
+        L2_CHECK='blank line'
+    elif [[ $2 == 1 || $1 == *[$'\t\r']* ]]; then
+        L2_CHECK='tab, CR or NUL'
+    elif ! l2_split "$1"; then
+        L2_CHECK='fewer than three spaces'
+    elif [[ -z $F1 || -z $F2 || -z $F3 || -z $F4 ]]; then
+        L2_CHECK='empty field'
+    elif [[ ! $F2 =~ $oid || ! $F4 =~ $oid ]]; then
+        L2_CHECK='object id is not 40 or 64 lowercase hex'
+    elif (( ${#F2} != ${#F4} )); then
+        L2_CHECK='object ids differ in length'
+    elif [[ ! $F3 =~ $ref || $F3 =~ [[:space:][:cntrl:]] ]]; then
+        L2_CHECK='destination is not a refs/ name'
+    fi
+}
+
+L2_N=0
+L2_BAD_N=
+L2_BAD_CHECK=
+L2_HIT=
+
+# One record: count it, keep the first malformed one, else the first protected.
+l2_record() {
+    local p
+    L2_N=$((L2_N + 1))
+    [[ -z $L2_BAD_N ]] || return
+    l2_check "$1" "$2"
+    if [[ -n $L2_CHECK ]]; then
+        L2_BAD_N=$L2_N
+        L2_BAD_CHECK=$L2_CHECK
+        return
+    fi
+    for p in "${L2_PROTECTED[@]}"; do
+        if [[ -z $L2_HIT && $F3 == "$p" ]]; then
+            L2_HIT=$p
+            return
+        fi
+    done
+    # A full-submit session pushes only refs/heads/<its recorded branch>.
+    if [[ $L2_FS == 1 && -z $L2_OFF ]]; then
+        if [[ -z $L2_BR || $F3 != "refs/heads/$L2_BR" ]]; then
+            L2_OFF=$F3
+        fi
+    fi
+    # A delete (local oid all zeros) has nothing to list; a new ref has an all-zero remote oid.
+    # l2_check has already fixed both oids at 40 or 64 lowercase hex characters.
+    [[ $F2 =~ ^0+$ ]] && return
+    if [[ $F4 =~ ^0+$ ]]; then
+        L2_NEW_LOCAL+=("$F2")
+    else
+        L2_UPD_LOCAL+=("$F2")
+        L2_UPD_REMOTE+=("$F4")
+    fi
+}
+
+# NFR-010: read stdin to EOF in 4096-byte chunks; read -d '' stops at a NUL, so
+# a short chunk with status 0 marks a NUL in the current record. Only the
+# unfinished record is kept between chunks.
+l2_read() {
+    local chunk rc pending= nul=0
+    while :; do
+        chunk=
+        IFS= read -r -d '' -n 4096 chunk
+        rc=$?
+        pending+=$chunk
+        while [[ $pending == *$'\n'* ]]; do
+            l2_record "${pending%%$'\n'*}" "$nul"
+            pending=${pending#*$'\n'}
+            nul=0
+        done
+        (( rc == 0 && ${#chunk} < 4096 )) && nul=1
+        if (( rc != 0 )); then
+            [[ -z $pending && $nul == 0 ]] || l2_record "$pending" "$nul"
+            return
+        fi
+    done
+}
+
+# Issue 1169: the one git runner. Cleared environment, no lazy fetch, no replace objects, no
+# fsmonitor program, no pager, a per-call timeout. log.showRoot and diff.ignoreSubmodules are pinned
+# because the user's ~/.gitconfig could otherwise hide a root commit or an added gitlink from log;
+# log.showSignature is pinned off because gpg diagnostics would be printed before the first path.
+# GIT_GRAFT_FILE=/dev/null switches off info/grafts for every call, so a graft made after the one-time
+# check in l2_grafts (and removed again before the objects are packed) cannot hide a commit.
+# It carries no --literal-pathspecs: the
+# constant :(glob) calls need the magic, and check-ignore rejects the flag (probe 12 and 15);
+# a caller that needs it passes it as its first argument. Stdin belongs to the caller.
+l2_git() {
+    /usr/bin/env -i HOME="$L2_HOME" PATH=/usr/bin:/bin LC_ALL=C GIT_CONFIG_NOSYSTEM=1 \
+        GIT_TERMINAL_PROMPT=0 GIT_NO_LAZY_FETCH=1 GIT_NO_REPLACE_OBJECTS=1 GIT_GRAFT_FILE=/dev/null \
+        /usr/bin/timeout "$L2_T" "$L2_GIT" -c core.fsmonitor=false -c log.showRoot=true -c log.showSignature=false -c diff.ignoreSubmodules=none --no-pager -C "$L2_WT" "$@" 2>/dev/null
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
+L2_RAW_CAP=4194304   # l2_run keeps at most 4 MiB of git output (a record plus one delimiter byte each)
+L2_REC_CAP=262144    # and at most 256 Ki records: each one is its own array element, which costs far more than its bytes
+L2_OUT=()    # the records of the last l2_run
+L2_SHOWN=    # a path safe to print, set by l2_show
+L2_TIPS=()   # the distinct pushed tips
+declare -A L2_TIPRULES=()   # "<tip> <path>": a rule file that the pushed tip holds
+declare -A L2_RSEEN=()      # "k<path>": a rule file already recorded in L2_RFILES
+L2_RFILES=() # every rule file P2 hashed, with its identity (inode, size, change time) before the hash
+L2_RSTAT=()
+L2_H=        # set by l2_fhash
+L2_XS=       # set by l2_exclude_state
+
+# Refuse at once when the 30-second total is spent.
+l2_tick() {
+    l2_budget || l2_refuse PATHS-UNKNOWN 'budget exhausted'
+}
+
+# $1 is the exit status of a failed l2_git call: refuse with the why it stands for.
+l2_gitfail() {
+    case $1 in
+    127) l2_refuse PATHS-UNKNOWN 'git missing' ;;
+    124) l2_refuse PATHS-UNKNOWN 'git timed out' ;;
+    *) l2_refuse PATHS-UNKNOWN 'git failed' ;;
+    esac
+}
+
+# l2_run <delimiter> <git arguments...>: run l2_git and keep what it prints, split at the
+# delimiter ('' is NUL), in L2_OUT. No file and no pipeline: the status comes from wait, and any
+# status but 0 refuses, so a list cut short by a failing git is never taken for a whole one.
+# Stdin is the caller's (a redirect on the l2_run call reaches git). Call it only in the main
+# shell: l2_refuse exits, and L2_OUT is lost in a subshell.
+l2_run() {
+    local d=$1 fd pid rc rec n=0 c=0
+    shift
+    l2_tick
+    exec {fd}< <(l2_git "$@")
+    pid=$!
+    # Read record by record so that the memory bound holds while the output arrives (LC_ALL=C:
+    # ${#rec} counts bytes). Both the bytes and the number of records are capped. The last record may
+    # lack its delimiter, which read reports as a failure.
+    L2_OUT=()
+    # -n: a single record is read only up to what is left of the byte cap, plus one byte that proves it over.
+    while IFS= read -r -d "$d" -n $((L2_RAW_CAP - n + 1)) -u "$fd" rec || [[ -n $rec ]]; do
+        n=$((n + ${#rec} + 1))
+        c=$((c + 1))
+        (( n <= L2_RAW_CAP && c <= L2_REC_CAP )) || l2_refuse PATHS-UNKNOWN 'output too large'
+        L2_OUT+=("$rec")
+        rec=
+    done
+    exec {fd}<&-
+    wait "$pid"
+    rc=$?
+    (( rc == 0 )) || l2_gitfail "$rc"
+}
+
+# Set L2_SHOWN to $1, or to "a path" when it has no text or a control byte (the shown-path rule).
+l2_show() {
+    L2_SHOWN=$1
+    [[ -n $1 && $1 != *[[:cntrl:]]* ]] || L2_SHOWN='a path'
+}
+
+# Probe 11 (F11): GIT_NO_REPLACE_OBJECTS does not switch info/grafts off, so a graft in the
+# common git directory could show an innocent history. The directory is relative to $L2_WT in
+# a main worktree and absolute in a linked one.
+l2_grafts() {
+    local dir
+    l2_run $'\n' rev-parse --git-common-dir
+    (( ${#L2_OUT[@]} == 1 )) && [[ -n ${L2_OUT[0]} ]] || l2_refuse PATHS-UNKNOWN 'git failed'
+    dir=${L2_OUT[0]}
+    [[ $dir == /* ]] || dir=$L2_WT/$dir
+    [[ ! -e $dir/info/grafts && ! -L $dir/info/grafts ]] || l2_refuse PATHS-UNKNOWN 'history grafts present'
+}
+
+# P1: every pushed object must be in this clone. batch-check prints "<oid> missing" and exits 0.
+l2_objects() {
+    local line oid r
+    l2_run $'\n' cat-file --batch-check < <(printf '%s\n' "${L2_UPD_LOCAL[@]}" "${L2_NEW_LOCAL[@]}" "${L2_UPD_REMOTE[@]}")
+    for line in "${L2_OUT[@]}"; do
+        [[ $line == *' missing' ]] || continue
+        oid=${line% missing}
+        for r in "${L2_UPD_REMOTE[@]}"; do
+            [[ $r != "$oid" ]] || l2_refuse PATHS-UNKNOWN 'the remote branch has commits this clone lacks; fetch, then push again'
+        done
+        l2_refuse PATHS-UNKNOWN 'object missing'
+    done
+}
+
+# P2: each rule file of a pushed tip must be on disk as that tip has it, since git reads the disk.
+# The rule files of a tip are listed with an empty-tree diff (probe 12: ls-tree rejects a :(glob)
+# pathspec, and a full listing is unbounded); the empty tree id is asked of git, never hardcoded.
+l2_rule_bytes() {
+    local empty tip i n p paths ids
+    L2_TIPS=()
+    l2_run $'\n' hash-object -t tree --stdin </dev/null
+    empty=${L2_OUT[0]}
+    [[ ${#L2_OUT[@]} == 1 && $empty =~ ^([0-9a-f]{40}|[0-9a-f]{64})$ ]] || l2_refuse PATHS-UNKNOWN 'git failed'
+    for tip in "${L2_UPD_LOCAL[@]}" "${L2_NEW_LOCAL[@]}"; do
+        [[ " ${L2_TIPS[*]} " == *" $tip "* ]] || L2_TIPS+=("$tip")
+    done
+    for tip in "${L2_TIPS[@]}"; do
+        l2_run '' diff --raw -z --no-abbrev --no-renames --no-ext-diff --no-textconv "$empty" "$tip" -- ':(glob)**/.gitignore'
+        n=${#L2_OUT[@]}
+        (( n % 2 == 0 )) || l2_refuse PATHS-UNKNOWN 'git failed'
+        (( n <= 512 )) || l2_refuse PATHS-UNKNOWN 'rule files over the cap'
+        paths=()
+        ids=()
+        for (( i = 0; i < n; i += 2 )); do
+            # ":<old mode> <new mode> <old oid> <new oid> <status>"; set -f makes the split safe
+            set -- ${L2_OUT[i]#:}
+            p=${L2_OUT[i + 1]}
+            l2_show "$p"
+            # a symlinked rule file shows mode 120000; only plain files are read as rules
+            [[ $5 == A && ( $2 == 100644 || $2 == 100755 ) && -f $p && ! -L $p ]] ||
+                l2_refuse IGNORE-RULES "rule file $L2_SHOWN differs from the pushed tip"
+            paths+=("$p")
+            ids+=("$4")
+            L2_TIPRULES["$tip $p"]=1
+            # The file's identity (inode, size, change time) before it is hashed: l2_rule_recheck
+            # compares it again after the ignore decision, so a swap and restore cannot go unseen.
+            if [[ -z ${L2_RSEEN["k$p"]+x} ]]; then
+                L2_RSEEN["k$p"]=1
+                L2_RFILES+=("$p")
+                L2_RSTAT+=("$(/usr/bin/stat -c '%i %s %z' -- "$p" 2>/dev/null </dev/null)")
+            fi
+        done
+        (( ${#paths[@]} > 0 )) || continue
+        l2_run $'\n' hash-object --no-filters -- "${paths[@]}"
+        for i in "${!paths[@]}"; do
+            if [[ ${L2_OUT[i]} != "${ids[i]}" ]]; then
+                l2_show "${paths[i]}"
+                l2_refuse IGNORE-RULES "rule file $L2_SHOWN differs from the pushed tip"
+            fi
+        done
+    done
+}
+
+# Read one git patch of rule files line by line (the arguments are the git command). In a hunk every
+# line starts with + - space or a backslash, and a header line never does, so a "-" line there is a
+# removed rule line and the "---" file header (before the first @@ of a file) is told apart by state.
+# --no-color: a color.ui=always setting would put escape codes before each line and hide them.
+l2_rule_scan() {
+    local fd pid rc line hdr=0
+    l2_tick
+    exec {fd}< <(l2_git "$@")
+    pid=$!
+    # -n: no line is read past 1 MiB; a longer one refuses, it is never cut and its rest read as a new line.
+    while IFS= read -r -n 1048577 -u "$fd" line; do
+        (( ${#line} <= 1048576 )) || l2_refuse PATHS-UNKNOWN 'output too large'
+        case $line in
+        'diff '*) hdr=1 ;;
+        '@@'*) hdr=0 ;;
+        'Binary files '*|'GIT binary patch'*) l2_refuse IGNORE-RULES 'a rule file change is binary' ;;
+        -*) [[ $hdr == 1 ]] || l2_refuse IGNORE-RULES 'a rule line is removed' ;;
+        '+!'*|$'+\357\273\277!'*) [[ $hdr == 1 ]] || l2_refuse IGNORE-RULES 'a negation rule line is added' ;;
+        esac
+    done
+    exec {fd}<&-
+    wait "$pid"
+    rc=$?
+    (( rc == 0 )) || l2_gitfail "$rc"
+}
+
+# P3: a push may add rule lines but never remove or negate one. An update is compared with its
+# remote tree, and every commit of the range is read too (-m shows a merge against each parent): a
+# rule added in one commit and removed in a later one leaves no net change, yet a file committed in
+# between was ignored. A new ref has no remote tree, so any commit of the range touching a rule file refuses.
+l2_rule_changes() {
+    local i n rec
+    for i in "${!L2_UPD_LOCAL[@]}"; do
+        l2_run '' diff --raw -z --no-renames --no-ext-diff --no-textconv "${L2_UPD_REMOTE[i]}" "${L2_UPD_LOCAL[i]}" -- ':(glob)**/.gitignore'
+        for (( n = 0; n < ${#L2_OUT[@]}; n += 2 )); do
+            set -- ${L2_OUT[n]#:}
+            [[ $5 == A || $5 == M ]] || l2_refuse IGNORE-RULES 'a rule file is deleted, renamed or retyped'
+        done
+        l2_rule_scan diff -U0 --no-color --no-renames --no-ext-diff --no-textconv "${L2_UPD_REMOTE[i]}" "${L2_UPD_LOCAL[i]}" -- ':(glob)**/.gitignore'
+        l2_rule_scan log -p -m --full-history -U0 --no-color --no-renames --no-ext-diff --no-textconv --format= "${L2_UPD_LOCAL[i]}" "^${L2_UPD_REMOTE[i]}" -- ':(glob)**/.gitignore'
+    done
+    (( ${#L2_NEW_LOCAL[@]} > 0 )) || return 0
+    # --full-history: with a pathspec, git's default simplification follows one parent of a merge that
+    # is the same as it and never lists the commits of the other side.
+    l2_run '' log --full-history --name-only -z --no-renames --format= -c "${L2_NEW_LOCAL[@]}" --not --remotes -- ':(glob)**/.gitignore'
+    for rec in "${L2_OUT[@]}"; do
+        [[ -z $rec ]] || l2_refuse IGNORE-RULES 'a commit of the new branch changes a rule file'
+    done
+}
+
+# P4: an untracked rule file that git reads can hide a leaked name. The listing reads no content.
+# The real repository's .gitignore line 280 (.codegraph/) excludes that folder from the root, so git
+# never reads an untracked .codegraph/.gitignore and --exclude-standard does not list it (probe 9):
+# that file is not listed here and is not refused.
+# A rule file whose own name an ignore rule matches is still read by git, so a second listing asks
+# for the ignored ones. --directory shows a folder that a rule excludes as one entry with a trailing
+# slash (git never reads inside it, so that entry is skipped); every other entry is a file git reads.
+l2_rule_untracked() {
+    local f
+    l2_run '' ls-files -z -o --exclude-standard -- ':(glob)**/.gitignore'
+    for f in "${L2_OUT[@]}"; do
+        [[ -n $f ]] || continue
+        l2_show "$f"
+        l2_refuse IGNORE-RULES "untracked ignore file $L2_SHOWN"
+    done
+    l2_run '' ls-files -z -o -i --exclude-standard --directory -- ':(glob)**/.gitignore'
+    for f in "${L2_OUT[@]}"; do
+        [[ -n $f && $f != */ ]] || continue
+        l2_show "$f"
+        l2_refuse IGNORE-RULES "untracked ignore file $L2_SHOWN"
+    done
+}
+
+# P2b: a rule file that is in the index but that a pushed tip lacks is still read by git from the work
+# tree (or from the index when it is not checked out), and P2 never saw it. Every such file refuses,
+# except one inside a folder that an ignore rule excludes: git never reads inside that folder.
+l2_rule_indexed() {
+    local p tip anc idx=() miss=() dirs=() skip keep=("${L2_IGN[@]}") d
+    declare -A dirig=()
+    l2_run '' ls-files -z --cached -- ':(glob)**/.gitignore'
+    for p in "${L2_OUT[@]}"; do
+        [[ -z $p ]] || idx+=("$p")
+    done
+    (( ${#idx[@]} <= 512 )) || l2_refuse PATHS-UNKNOWN 'rule files over the cap'
+    for p in "${idx[@]}"; do
+        for tip in "${L2_TIPS[@]}"; do
+            [[ -z ${L2_TIPRULES["$tip $p"]+x} ]] || continue
+            miss+=("$p")
+            break
+        done
+    done
+    (( ${#miss[@]} > 0 )) || return 0
+    for p in "${miss[@]}"; do
+        anc=
+        while [[ $p == */* ]]; do
+            p=${p%/*}
+            anc=$p/
+            [[ " ${dirs[*]} " == *" $anc "* ]] || dirs+=("$anc")
+        done
+    done
+    l2_check_ignore "${dirs[@]}"
+    for d in "${L2_IGN[@]}"; do
+        dirig["k$d"]=1
+    done
+    L2_IGN=("${keep[@]}")
+    for p in "${miss[@]}"; do
+        skip=0
+        anc=$p
+        while [[ $anc == */* ]]; do
+            anc=${anc%/*}
+            [[ -z ${dirig["k$anc/"]+x} ]] || skip=1
+        done
+        (( skip == 1 )) && continue
+        l2_show "$p"
+        l2_refuse IGNORE-RULES "rule file $L2_SHOWN is in the index but a pushed tip lacks it"
+    done
+}
+
+# The sha256 of one file for the exclude baseline, in L2_H: the hex digest, "absent", "irregular" (not
+# a plain file: a link, folder or pipe is never read) or "unreadable". The installer writes the same
+# words (orca_worktree.py, _l2_exclude_hash).
+l2_fhash() {
+    local out
+    L2_H=absent
+    [[ -e $1 || -L $1 ]] || return 0
+    L2_H=irregular
+    [[ -f $1 && ! -L $1 ]] || return 0
+    L2_H=unreadable
+    out=$(/usr/bin/timeout 5 /usr/bin/sha256sum -- "$1" 2>/dev/null </dev/null) || return 0
+    out=${out%% *}
+    [[ $out =~ ^[0-9a-f]{64}$ ]] && L2_H=$out
+    return 0
+}
+
+# The exclude sources git reads besides the .gitignore files: .git/info/exclude, and the global excludes file
+# (core.excludesFile as git itself resolves it for the hook's pinned HOME, else HOME/.config/git/ignore).
+# Sets L2_XS to two lines. Nothing in a worktree keeps a worker from editing these, so the claim records them.
+l2_exclude_state() {
+    local common cfg rc
+    l2_run $'\n' rev-parse --path-format=absolute --git-common-dir
+    (( ${#L2_OUT[@]} == 1 )) && [[ ${L2_OUT[0]} == /* ]] || l2_refuse PATHS-UNKNOWN 'git failed'
+    common=${L2_OUT[0]}
+    l2_fhash "$common/info/exclude"
+    L2_XS="info-exclude $L2_H"$'\n'
+    l2_tick
+    cfg=$(l2_git config --type=path --get core.excludesFile </dev/null)
+    rc=$?
+    (( rc == 0 || rc == 1 )) || l2_gitfail "$rc"
+    [[ -n $cfg ]] || cfg=$L2_HOME/.config/git/ignore
+    [[ $cfg != *$'\n'* ]] || l2_refuse PATHS-UNKNOWN 'git failed'
+    [[ $cfg == /* ]] || cfg=$L2_WT/$cfg
+    l2_fhash "$cfg"
+    L2_XS+="excludes-file $cfg $L2_H"$'\n'
+}
+
+# P4b: the exclude sources must be as the claim recorded them for this worktree (a person edits them
+# between claims, never the session). The record is <hooks>/pre-push.launch-level.exclude-<key>, key =
+# the first 16 hex digits of the sha256 of the worktree top path. A missing record refuses.
+l2_exclude_baseline() {
+    local top key file have=
+    l2_run $'\n' rev-parse --show-toplevel
+    (( ${#L2_OUT[@]} == 1 )) && [[ ${L2_OUT[0]} == /* ]] || l2_refuse PATHS-UNKNOWN 'git failed'
+    top=${L2_OUT[0]}
+    read -r key _ < <(printf '%s' "$top" | /usr/bin/sha256sum 2>/dev/null)
+    [[ $key =~ ^[0-9a-f]{64}$ ]] || l2_refuse PATHS-UNKNOWN 'git failed'
+    file=$L2_HOOKS/pre-push.launch-level.exclude-${key:0:16}
+    [[ -f $file && ! -L $file && -O $file ]] || l2_refuse IGNORE-RULES 'no exclude baseline for this worktree'
+    IFS= read -r -N 4096 have <"$file" 2>/dev/null
+    l2_exclude_state
+    [[ $have == "$L2_XS" ]] || l2_refuse IGNORE-RULES 'the exclude files differ from the claim baseline'
+}
+
+# After the ignore decision: the rule files must be the very files that were hashed (same inode, size and
+# change time, which a swap and a restore both move), and no new rule file or exclude change may have
+# appeared. A helper that swaps a rule file only while git decides is caught here.
+l2_rule_recheck() {
+    local i p now
+    for i in "${!L2_RFILES[@]}"; do
+        p=${L2_RFILES[i]}
+        now=$(/usr/bin/stat -c '%i %s %z' -- "$p" 2>/dev/null </dev/null)
+        if [[ $now != "${L2_RSTAT[i]}" ]]; then
+            l2_show "$p"
+            l2_refuse IGNORE-RULES "rule file $L2_SHOWN changed while the hook read it"
+        fi
+    done
+    l2_rule_untracked
+    l2_rule_indexed
+    l2_exclude_baseline
+}
+
+L2_CAP=1048576   # the candidate list may hold 1 MiB, counted in bytes with one separator per path
+L2_CAND=()       # P5: the paths that a pushed commit adds
+L2_CAND_N=0      # their byte count so far
+L2_IGN=()        # P6: the candidates that the ignore rules match
+declare -A L2_SEEN=()   # keys are "k" plus a path: the prefix keeps odd names ("@", "*") plain keys
+declare -A L2_PUB=()    # the same, for the paths that a remote tree of the push holds
+
+# Keep the records of the last l2_run as candidates: no empty record, no duplicate, at most L2_CAP
+# bytes in all. Over the cap refuses; a partial list is never judged (LC_ALL=C: ${#rec} is bytes).
+l2_cand_add() {
+    local rec
+    for rec in "${L2_OUT[@]}"; do
+        [[ -n $rec && -z ${L2_SEEN["k$rec"]+x} ]] || continue
+        L2_SEEN["k$rec"]=1
+        L2_CAND_N=$((L2_CAND_N + ${#rec} + 1))
+        (( L2_CAND_N <= L2_CAP )) || l2_refuse PATHS-UNKNOWN 'output too large'
+        L2_CAND+=("$rec")
+    done
+}
+
+# P5: the paths that the pushed commits add, whatever way they were staged. -c and --no-renames make a
+# rename or an evil merge show its added path; every commit of the range is listed, not just the tip.
+# Updates and new refs use two calls so that --not --remotes never narrows an update (a forged
+# tracking ref could hide a commit there); an update is judged against its own remote oid.
+l2_candidates() {
+    local r rev=() flags=(log -c --no-renames --diff-filter=A --format= --name-only -z --no-ext-diff --no-textconv --no-color)
+    if (( ${#L2_UPD_LOCAL[@]} > 0 )); then
+        for r in "${L2_UPD_REMOTE[@]}"; do
+            rev+=("^$r")
+        done
+        l2_run '' "${flags[@]}" "${L2_UPD_LOCAL[@]}" "${rev[@]}" --
+        l2_cand_add
+    fi
+    if (( ${#L2_NEW_LOCAL[@]} > 0 )); then
+        l2_run '' "${flags[@]}" "${L2_NEW_LOCAL[@]}" --not --remotes --
+        l2_cand_add
+    fi
+}
+
+# P6, the ignore decision: set L2_IGN to the candidates the rules match. Each is fed as "./<path>" so
+# that a name starting with ":" is read as a name and not as pathspec magic (probe 15), and one
+# leading "./" is stripped from each printed record. check-ignore exits 1 for "none ignored" and 0
+# with the ignored paths printed; any other status refuses. Read file-free like l2_run, which
+# cannot be used here because it treats status 1 as a failure.
+l2_ignored() {
+    l2_check_ignore "${L2_CAND[@]}"
+}
+
+# l2_check_ignore <paths...>: the paths that the rules match, in L2_IGN (a folder is given with a
+# trailing slash).
+l2_check_ignore() {
+    local fd pid rc rec
+    L2_IGN=()
+    (( $# > 0 )) || return 0
+    l2_tick
+    exec {fd}< <(l2_git check-ignore --no-index --stdin -z < <(printf './%s\0' "$@"))
+    pid=$!
+    mapfile -d '' -t L2_OUT <&"$fd"
+    exec {fd}<&-
+    wait "$pid"
+    rc=$?
+    (( rc == 0 || rc == 1 )) || l2_gitfail "$rc"
+    (( rc == 0 )) || return 0
+    for rec in "${L2_OUT[@]}"; do
+        [[ -z $rec ]] || L2_IGN+=("${rec#./}")
+    done
+}
+
+# One ls-tree of remote oid $1 for the paths that follow it (literal pathspecs: the runner has no flag,
+# so it goes first after the runner's own options). A record is "<mode> <type> <oid>" TAB "<name>"; the
+# path counts as published only for a blob (or a submodule's commit) whose name is exactly the path.
+l2_published() {
+    local oid=$1 rec meta type
+    shift
+    l2_run '' --literal-pathspecs ls-tree -r -z "$oid" -- "$@"
+    for rec in "${L2_OUT[@]}"; do
+        [[ $rec == *$'\t'* ]] || continue
+        meta=${rec%%$'\t'*}
+        type=${meta#* }
+        type=${type%% *}
+        [[ $type == blob || $type == commit ]] || continue
+        L2_PUB["k${rec#*$'\t'}"]=1
+    done
+}
+
+# P6, the allowance: an ignored path that a remote tree of this push already holds is public already
+# (a rebase, or a delete and re-add, adds it again). All remote oids of one push come from one server,
+# so a path in any of their trees counts. A new ref has no remote tree and so no allowance. Chunks of
+# at most 512 paths and 64 KiB of arguments. Any path left refuses.
+l2_allow() {
+    local oid p chunk bytes oids=() todo
+    (( ${#L2_IGN[@]} > 0 )) || return 0
+    for oid in "${L2_UPD_REMOTE[@]}"; do
+        [[ " ${oids[*]} " == *" $oid "* ]] || oids+=("$oid")
+    done
+    for oid in "${oids[@]}"; do
+        todo=()
+        for p in "${L2_IGN[@]}"; do
+            [[ -n ${L2_PUB["k$p"]+x} ]] || todo+=("$p")
+        done
+        (( ${#todo[@]} > 0 )) || break
+        chunk=()
+        bytes=0
+        for p in "${todo[@]}"; do
+            if (( ${#chunk[@]} > 0 && (${#chunk[@]} >= 512 || bytes + ${#p} + 1 > 65536) )); then
+                l2_published "$oid" "${chunk[@]}"
+                chunk=()
+                bytes=0
+            fi
+            chunk+=("$p")
+            bytes=$((bytes + ${#p} + 1))
+        done
+        l2_published "$oid" "${chunk[@]}"
+    done
+    for p in "${L2_IGN[@]}"; do
+        [[ -n ${L2_PUB["k$p"]+x} ]] || l2_refuse IGNORED '' "$p"
+    done
+}
+
+# The committed-path check for a governed push: stages P1 to P6. Each stage refuses at once, so a
+# later stage runs only when the earlier ones passed. The gate in the main flow below decides whether
+# it runs. SECONDS is reset because bash -p imports it.
+l2_paths() {
+    SECONDS=0
+    l2_grafts
+    l2_objects
+    l2_rule_bytes
+    l2_rule_indexed
+    l2_rule_changes
+    l2_rule_untracked
+    l2_exclude_baseline
+    l2_candidates
+    l2_ignored
+    l2_rule_recheck
+    l2_allow
+    return 0
+}
+
+l2_actor
+[[ $L2_ACTOR != ordinary ]] || exit 0
+[[ $L2_ACTOR != governed ]] || l2_level
+l2_read
+
+L2_P='launch-level pre-push:'
+if [[ -n $L2_BAD_N ]]; then
+    printf '%s\n' "$L2_P L2-MALFORMED: git sent pre-push record $L2_BAD_N that this hook cannot read ($L2_BAD_CHECK); the whole push was refused." >&2
+    exit 2
+fi
+if [[ $L2_ACTOR == governed && -z $L2_HIT && -z $L2_OFF ]] && (( ${#L2_UPD_LOCAL[@]} + ${#L2_NEW_LOCAL[@]} > 0 )); then l2_paths; fi
+[[ -n $L2_HIT || -n $L2_OFF ]] || exit 0
+if [[ $L2_ACTOR == governed ]]; then
+    if [[ -n $L2_HIT ]]; then
+        printf '%s\n' "$L2_P L2-PROTECTED: a governed launch session may not push to $L2_HIT; the whole push was refused. A person releases the session as the claim's launch result describes." >&2
+    elif [[ -n $L2_BR ]]; then
+        printf '%s\n' "$L2_P L2-OFF-BRANCH: a governed full-submit launch session may push only to refs/heads/$L2_BR, not to $L2_OFF; the whole push was refused." >&2
+    else
+        printf '%s\n' "$L2_P L2-OFF-BRANCH: a governed full-submit launch session whose record names no usable branch may not push to $L2_OFF; the whole push was refused." >&2
+    fi
+    exit 1
+fi
+L2_ROUTE="$L2_P to push there, a person fixes the cause (check $L2_DATA and ~/.claude/hooks/launch-job-identity.sh) or releases the session by deleting its level record."
+if [[ $L2_REASON == stale ]]; then
+    L2_ROUTE+=" For this job record: no launch job owns this session any more; a person removes the record with: rm '$L2_RECORD'"
+elif [[ -n $L2_REASON ]]; then
+    L2_ROUTE+=" The job record is kept as evidence and must not be deleted while that launch job's processes run."
+fi
+printf '%s\n%s\n' "$L2_P L2-UNKNOWN: could not classify this push ($L2_WHY) and it targets $L2_HIT; the whole push was refused, and pushes to other refs are allowed." "$L2_ROUTE" >&2
+exit 1
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 0dc6afc60..5c938118e 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -1328,6 +1328,9 @@ ENV_PATCH = (
 # The unedited version 4 hook, vendored before the version 5 edit (plan Task 5).
 V4_HOOK = Path(__file__).parent / "fixtures/launch-level-pre-push-v4.sh"
 V4_HOOK_SHA256 = "dc0af04aaee329fc9d563344da619c2f2ef015083ca4fdfcd1f2dab987b9c0c1"
+# The unedited version 5 hook, vendored before the version 6 edit (issue 1622).
+V5_HOOK = Path(__file__).parent / "fixtures/launch-level-pre-push-v5.sh"
+V5_HOOK_SHA256 = "226a366791780be081d52a5431fad69c62a3e5039529b44e4d606b308bf83337"
 HOOK_HAS_SEAM = any(
     line.startswith("L2_GIT=") for line in HOOK.read_text().splitlines()
 )
@@ -1441,6 +1444,13 @@ def test_vendored_v4_hook_digest():
     assert V4_HOOK.stat().st_mode & 0o111
 
 
+def test_vendored_v5_hook_digest():
+    data = V5_HOOK.read_bytes()
+    assert hashlib.sha256(data).hexdigest() == V5_HOOK_SHA256
+    assert data.splitlines()[1] == b"# launch-level-pre-push-version: 5"
+    assert V5_HOOK.stat().st_mode & 0o111
+
+
 def test_seed_rules_leaves_the_rules_on_the_remote(repo):
     oid = seed_rules(repo)
     for branch in BRANCHES:


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:30:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1622
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1622
call codegraph only when index_state: fresh, never to widen scope
(Q2b: the hook is shell and is not indexed; dependents were read with Grep and Read.)
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t1-before.log:1 anchor="before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`" chk=n,n,n,y family=failing-first-evidence fix=run the two new digest tests against the tree without the fixture and the test edit and save the output as ./artifacts/t1-before.log first=start origin=new: Task 1 edits a Python test file, and the artifacts folder held only t1-after.log and no t1-before.log.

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
