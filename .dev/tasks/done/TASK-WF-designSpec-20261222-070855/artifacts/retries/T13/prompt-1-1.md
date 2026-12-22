b0d853866b06f064f7997cf4cb8c059ca62b9651
Review one task for spec compliance.

Task brief: ## Task 13: Place the byte-equal plugin mirror and check the hook size

Depends on: Task 12

Make `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` a byte-equal executable copy of `src/superclaude/hooks/scripts/launch-level-pre-push.sh`. First read the Makefile (`make sync-dev`, `make verify-sync` and any plugin build target) and lines 1207-1233 of the `tests/cli` install-hooks test file (with the file tools) to see how the mirror is produced and checked; use the repository's own target if it exists, else copy with the executable bit kept. Run `make sync-dev` so that `.claude/hooks/` matches (never staged) and then `make verify-sync`. Check the hook size against `L2_PACKAGED_MAX` (64 KiB, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` line 1360; the version 4 hook is 10,317 bytes).

Acceptance criteria:
- T13.AC1: `cmp` of the source and the plugin copy is empty, both files are executable, and `make verify-sync` passes.
- T13.AC2: The hook is under 64 KiB, stated as a byte count in the task's result note, and `uv run pytest tests/cli -q -k "launch_level_pre_push_script"` (the two pin tests) shows only the sha256 pin failing, which Task 14 fixes.
- T13.AC3: Nothing under `.claude/` is staged or listed in `git status` as tracked.
- T13.AC4: Start state: none, launch path unchanged: plugins/superclaude/hooks/scripts/launch-level-pre-push.sh:238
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
Start sha: b0d853866b06f064f7997cf4cb8c059ca62b9651
Diff against the start snapshot: diff --git a/plugins/superclaude/hooks/scripts/launch-level-pre-push.sh b/plugins/superclaude/hooks/scripts/launch-level-pre-push.sh
index 21369b4d8..4d81f8b0d 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-pre-push.sh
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
@@ -235,6 +251,330 @@ l2_read() {
     done
 }
 
+# Issue 1169: the one git runner. Cleared environment, no lazy fetch, no replace objects, no
+# fsmonitor program, no pager, a per-call timeout. log.showRoot and diff.ignoreSubmodules are pinned
+# because the user's ~/.gitconfig could otherwise hide a root commit or an added gitlink from log.
+# It carries no --literal-pathspecs: the
+# constant :(glob) calls need the magic, and check-ignore rejects the flag (probe 12 and 15);
+# a caller that needs it passes it as its first argument. Stdin belongs to the caller.
+l2_git() {
+    /usr/bin/env -i HOME="$L2_HOME" PATH=/usr/bin:/bin LC_ALL=C GIT_CONFIG_NOSYSTEM=1 \
+        GIT_TERMINAL_PROMPT=0 GIT_NO_LAZY_FETCH=1 GIT_NO_REPLACE_OBJECTS=1 \
+        /usr/bin/timeout "$L2_T" "$L2_GIT" -c core.fsmonitor=false -c log.showRoot=true -c diff.ignoreSubmodules=none --no-pager -C "$L2_WT" "$@" 2>/dev/null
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
+L2_OUT=()    # the records of the last l2_run
+L2_SHOWN=    # a path safe to print, set by l2_show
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
+    local d=$1 fd pid rc
+    shift
+    l2_tick
+    exec {fd}< <(l2_git "$@")
+    pid=$!
+    mapfile -d "$d" -t L2_OUT <&"$fd"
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
+    local empty tip i n p tips=() paths ids
+    l2_run $'\n' hash-object -t tree --stdin </dev/null
+    empty=${L2_OUT[0]}
+    [[ ${#L2_OUT[@]} == 1 && $empty =~ ^([0-9a-f]{40}|[0-9a-f]{64})$ ]] || l2_refuse PATHS-UNKNOWN 'git failed'
+    for tip in "${L2_UPD_LOCAL[@]}" "${L2_NEW_LOCAL[@]}"; do
+        [[ " ${tips[*]} " == *" $tip "* ]] || tips+=("$tip")
+    done
+    for tip in "${tips[@]}"; do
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
+# P3: a push may add rule lines but never remove or negate one. An update is compared with its
+# remote tree; a new ref has no remote tree, so any commit of the range touching a rule file refuses.
+l2_rule_changes() {
+    local i n rec fd pid rc line hdr=0
+    for i in "${!L2_UPD_LOCAL[@]}"; do
+        l2_run '' diff --raw -z --no-renames --no-ext-diff --no-textconv "${L2_UPD_REMOTE[i]}" "${L2_UPD_LOCAL[i]}" -- ':(glob)**/.gitignore'
+        for (( n = 0; n < ${#L2_OUT[@]}; n += 2 )); do
+            set -- ${L2_OUT[n]#:}
+            [[ $5 == A || $5 == M ]] || l2_refuse IGNORE-RULES 'a rule file is deleted, renamed or retyped'
+        done
+        # The text diff is read line by line. In a hunk every line starts with + - space or a
+        # backslash, and a header line never does, so a "-" line there is a removed rule line and
+        # the "---" file header (before the first @@ of a file) is told apart by state.
+        # --no-color: a color.ui=always setting would put escape codes before each line and hide them.
+        l2_tick
+        exec {fd}< <(l2_git diff -U0 --no-color --no-renames --no-ext-diff --no-textconv "${L2_UPD_REMOTE[i]}" "${L2_UPD_LOCAL[i]}" -- ':(glob)**/.gitignore')
+        pid=$!
+        while IFS= read -r -u "$fd" line; do
+            case $line in
+            'diff '*) hdr=1 ;;
+            '@@'*) hdr=0 ;;
+            'Binary files '*|'GIT binary patch'*) l2_refuse IGNORE-RULES 'a rule file change is binary' ;;
+            -*) [[ $hdr == 1 ]] || l2_refuse IGNORE-RULES 'a rule line is removed' ;;
+            '+!'*) [[ $hdr == 1 ]] || l2_refuse IGNORE-RULES 'a negation rule line is added' ;;
+            esac
+        done
+        exec {fd}<&-
+        wait "$pid"
+        rc=$?
+        (( rc == 0 )) || l2_gitfail "$rc"
+    done
+    (( ${#L2_NEW_LOCAL[@]} > 0 )) || return 0
+    l2_run '' log --name-only -z --no-renames --format= -c "${L2_NEW_LOCAL[@]}" --not --remotes -- ':(glob)**/.gitignore'
+    for rec in "${L2_OUT[@]}"; do
+        [[ -z $rec ]] || l2_refuse IGNORE-RULES 'a commit of the new branch changes a rule file'
+    done
+}
+
+# P4: an untracked rule file that git reads can hide a leaked name. The listing reads no content.
+# The real repository's .gitignore line 280 (.codegraph/) excludes that folder from the root, so git
+# never reads an untracked .codegraph/.gitignore and --exclude-standard does not list it (probe 9):
+# that file is not listed here and is not refused.
+l2_rule_untracked() {
+    local f
+    l2_run '' ls-files -z -o --exclude-standard -- ':(glob)**/.gitignore'
+    for f in "${L2_OUT[@]}"; do
+        [[ -n $f ]] || continue
+        l2_show "$f"
+        l2_refuse IGNORE-RULES "untracked ignore file $L2_SHOWN"
+    done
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
+    local fd pid rc rec
+    L2_IGN=()
+    (( ${#L2_CAND[@]} > 0 )) || return 0
+    l2_tick
+    exec {fd}< <(l2_git check-ignore --no-index --stdin -z < <(printf './%s\0' "${L2_CAND[@]}"))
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
+    l2_rule_changes
+    l2_rule_untracked
+    l2_candidates
+    l2_ignored
+    l2_allow
+    return 0
+}
+
 l2_actor
 [[ $L2_ACTOR != ordinary ]] || exit 0
 [[ $L2_ACTOR != governed ]] || l2_level
@@ -245,6 +585,7 @@ if [[ -n $L2_BAD_N ]]; then
     printf '%s\n' "$L2_P L2-MALFORMED: git sent pre-push record $L2_BAD_N that this hook cannot read ($L2_BAD_CHECK); the whole push was refused." >&2
     exit 2
 fi
+if [[ $L2_ACTOR == governed && -z $L2_HIT && -z $L2_OFF ]] && (( ${#L2_UPD_LOCAL[@]} + ${#L2_NEW_LOCAL[@]} > 0 )); then l2_paths; fi
 [[ -n $L2_HIT || -n $L2_OFF ]] || exit 0
 if [[ $L2_ACTOR == governed ]]; then
     if [[ -n $L2_HIT ]]; then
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
