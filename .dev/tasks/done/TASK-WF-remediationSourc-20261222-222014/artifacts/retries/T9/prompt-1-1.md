8f7ce2fbe557ddd6f94aece4270570994a4c1028
Review one task for spec compliance.

Task brief: ## Task 9: Bump the hook to version 6, mirror it and re-pin the digest

Depends on: Task 8

In `src/superclaude/hooks/scripts/launch-level-pre-push.sh` change line 2 to `# launch-level-pre-push-version: 6`. Copy the hook byte for byte to `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` (`cmp` must print nothing; keep the executable bit). In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` change `L2_VERSION_LINE` (line 1023) to the version 6 line. In `tests/cli/test_install_hooks.py` change `L2_VERSION_LINE` (line 1209) to the version 6 line and `L2_HOOK_SHA256` (line 1210) to the sha256 of the new hook (`sha256sum src/superclaude/hooks/scripts/launch-level-pre-push.sh`). In `tests/hooks/test_launch_level_pre_push.py` add `test_version_5_hook_is_reported_stale` modelled on the version 4 part of `test_rollout_ownership` (line 3116): a clone with `V5_HOOK` placed through `place_hook` reports `conflict` with the text `stale:` and the exact `rm` command from `rm_command`, the entry is left byte for byte untouched, and `install_l2` does not replace it; keep the existing version 4 part. Update the comments of `test_publication_contract` (line 3194, "version 5 trusts it as published") to say version 6 judges a new branch against the remote's own refs. Run `make sync-dev` then `make verify-sync`.

Acceptance criteria:
- T9.AC1: `cmp src/superclaude/hooks/scripts/launch-level-pre-push.sh plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` prints nothing and both files carry `# launch-level-pre-push-version: 6` on line 2
- T9.AC2: `uv run pytest tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_pre_push_probes.py tests/hooks/test_launch_level_pre_push_records.py tests/cli/test_install_hooks.py tests/skills/test_issue_l2_install.py tests/identity/test_staging_parity.py -q` passes, saved in `./artifacts/t9-after.log`; the xfail of the shallow-toggle residual of Task 5 is reported as xfail, and the nested-directory test of Task 7 is reported as xfail only if Task 7 took its not-covered branch and passes normally when its coverage was proven
- T9.AC3: `make verify-sync` passes and `git status --short` shows no path under `.claude/` as a change to stage (the mirror under `.claude/` is gitignored output)
- T9.AC4: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760
Global constraints: - Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused. Because the two sides are edited in different tasks, a test that needs both sides to agree is run only after the later of the two tasks (Task 2 changes the hook, Task 3 the Python side).
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`. A task that runs a second command after its edit gives that output its own file name; no log is overwritten. Where a task says a before-log is not a failing-first proof, it says why.
- Carry into the CHANGELOG sentence of Task 10, and tell the coordinator for the pull request text, the F2 residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the argument or record caps, and the hook header's promise changes on purpose for a new-branch push (a network read, and a login helper run on that call; C1). The pull request names issue 1622 once and says Refs, not Fixes, and no hook is installed by this plan; both are coordinator submit steps, not tasks.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.
Start sha: 8f7ce2fbe557ddd6f94aece4270570994a4c1028
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t9-after.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t9-after.log
new file mode 100644
index 000000000..bc5a2e330
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t9-after.log
@@ -0,0 +1,36 @@
+# Task 9 after: the six release test files
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 627 items
+
+tests/hooks/test_launch_level_pre_push.py .............................. [  4%]
+........................................................................ [ 16%]
+........................................................................ [ 27%]
+.s...................................................................... [ 39%]
+........................................................................ [ 50%]
+........................................................................ [ 62%]
+x..................                                                      [ 65%]
+tests/hooks/test_launch_level_pre_push_probes.py ....................    [ 68%]
+tests/hooks/test_launch_level_pre_push_records.py ...................... [ 71%]
+........                                                                 [ 73%]
+tests/cli/test_install_hooks.py ........................................ [ 79%]
+.................                                                        [ 82%]
+tests/skills/test_issue_l2_install.py ...............ss................. [ 87%]
+..........................                                               [ 91%]
+tests/identity/test_staging_parity.py .................................. [ 97%]
+.................                                                        [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+XFAIL tests/hooks/test_launch_level_pre_push.py::test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual - stated residual: a marker that exists only inside one git call is seen by no recheck point
+======= 623 passed, 3 skipped, 1 xfailed, 1 warning in 601.66s (0:10:01) =======
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t9-before.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t9-before.log
new file mode 100644
index 000000000..6f05e772b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t9-before.log
@@ -0,0 +1,85 @@
+# the new stale test and the pin tests, before the version 6 release files; the files were restored byte for byte after the runs
+
+# RUN (a) the four release files at the start of Task 9 (tree 8f7ce2fbe557ddd6f94aece4270570994a4c1028)
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 466 items / 460 deselected / 6 selected
+
+tests/hooks/test_launch_level_pre_push.py F.                             [ 33%]
+tests/cli/test_install_hooks.py ..FF                                     [100%]
+
+=================================== FAILURES ===================================
+________________ test_t23_hook_sha256_pinned_with_version_line _________________
+tests/hooks/test_launch_level_pre_push.py:1117: in test_t23_hook_sha256_pinned_with_version_line
+    assert hashlib.sha256(HOOK.read_bytes()).hexdigest() == sha
+E   AssertionError: assert '412580f08e60...cf46c7ed0e359' == '226a36679178...06b308bf83337'
+E     
+E     - 226a366791780be081d52a5431fad69c62a3e5039529b44e4d606b308bf83337
+E     + 412580f08e60aa5462ba043d4e39559259d3c552d86e9cf527ecf46c7ed0e359
+_ test_launch_level_pre_push_script_is_packaged_listed_executable_and_mirrored _
+tests/cli/test_install_hooks.py:1221: in test_launch_level_pre_push_script_is_packaged_listed_executable_and_mirrored
+    assert source.read_bytes() == mirror.read_bytes()
+E   AssertionError: assert b'#!/bin/bash...>&2\nexit 1\n' == b'#!/bin/bash...>&2\nexit 1\n'
+E     
+E     At index 973 diff: b' ' != b';'
+E     Use -v to get more diff
+_________________ test_launch_level_pre_push_script_sha256_pin _________________
+tests/cli/test_install_hooks.py:1233: in test_launch_level_pre_push_script_sha256_pin
+    assert hashlib.sha256(path.read_bytes()).hexdigest() == L2_HOOK_SHA256, rel
+E   AssertionError: src
+E   assert '412580f08e60...cf46c7ed0e359' == '226a36679178...06b308bf83337'
+E     
+E     - 226a366791780be081d52a5431fad69c62a3e5039529b44e4d606b308bf83337
+E     + 412580f08e60aa5462ba043d4e39559259d3c552d86e9cf527ecf46c7ed0e359
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+  /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.py:93: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1622
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/hooks/test_launch_level_pre_push.py::test_t23_hook_sha256_pinned_with_version_line
+FAILED tests/cli/test_install_hooks.py::test_launch_level_pre_push_script_is_packaged_listed_executable_and_mirrored
+FAILED tests/cli/test_install_hooks.py::test_launch_level_pre_push_script_sha256_pin
+============ 3 failed, 3 passed, 460 deselected, 1 warning in 2.42s ============
+
+rc=1
+
+# RUN (b) the four release files at baseline f7c196369 (hook version 5, the old pin)
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 466 items / 460 deselected / 6 selected
+
+tests/hooks/test_launch_level_pre_push.py .F                             [ 33%]
+tests/cli/test_install_hooks.py ....                                     [100%]
+
+=================================== FAILURES ===================================
+____________________ test_version_5_hook_is_reported_stale _____________________
+tests/hooks/test_launch_level_pre_push.py:3309: in test_version_5_hook_is_reported_stale
+    assert state == "conflict" and why.startswith("stale:"), (state, why)
+E   AssertionError: ('owned', '')
+E   assert ('owned' == 'conflict'
+E     
+E     - conflict
+E     + owned)
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+  /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.py:93: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1622
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/hooks/test_launch_level_pre_push.py::test_version_5_hook_is_reported_stale
+============ 1 failed, 5 passed, 460 deselected, 1 warning in 2.71s ============
+
+rc=1
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t9-sync.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t9-sync.log
new file mode 100644
index 000000000..d9174b564
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t9-sync.log
@@ -0,0 +1,14 @@
+   Agents:    44 files
+   Commands:  46 files
+   Hooks:     21 files
+   Templates: 51 files
+   Output styles: 2 files
+
+=== Installer Registration ===
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+rc=0
diff --git a/plugins/superclaude/hooks/scripts/launch-level-pre-push.sh b/plugins/superclaude/hooks/scripts/launch-level-pre-push.sh
index 360ee4c67..36400c408 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -1,5 +1,5 @@
 #!/bin/bash -p
-# launch-level-pre-push-version: 5
+# launch-level-pre-push-version: 6
 # Launch-level L2 git pre-push hook, IronbellyOrg/IronClaude issue #441.
 # Installed by the claim as <git-common-dir>/hooks/pre-push next to its data
 # file pre-push.launch-level (line 1: pinned HOME, line 2: pinned uv directory) and, per worktree,
@@ -10,8 +10,11 @@
 # unknown actor is refused only for those four refs. A governed session whose level record
 # is full-submit (issue 1143) may push only to refs/heads/<the branch on the record's second
 # line>; with no usable branch on the record it pushes nothing. Exit 0 allows, 1 refuses, 2
-# refuses a malformed stream. Arguments are ignored; no file is written; git is called only
-# for a governed push, read-only, with a cleared environment, and never over the network. A
+# refuses a malformed stream. Arguments are ignored for an update push; for a new branch the second
+# argument is the push URL, which git is asked (ls-remote) for the remote's refs. No file is written;
+# git is called only for a governed push, read-only, with a cleared environment. A new-branch push
+# reads the remote's refs over the network, and for github.com git may run /usr/bin/gh for the login
+# on that one call; every other git call stays local. A
 # governed push also runs /usr/bin/stat (rule file identity) and /usr/bin/sha256sum (the exclude
 # files and the worktree key), both read-only.
 # -p: bash ignores BASH_ENV, ENV, SHELLOPTS and imported functions. Linux only.
@@ -24,6 +27,7 @@ L2_PROTECTED=(refs/heads/main refs/heads/master refs/heads/integration refs/head
 L2_HOOKS=${0%/*}
 L2_DATA=$L2_HOOKS/pre-push.launch-level
 L2_GIT=/usr/bin/git
+L2_URL=${2-} # the push URL: git's second argument, read here while the top-level $2 is still the script's
 L2_WT=$PWD # the worktree top; git hooks run there, and l2_actor's cd is in a subshell
 L2_T=10    # per-call git cap in seconds, set by l2_budget
 L2_UPD_LOCAL=()  # local oids of update records, paired by index with L2_UPD_REMOTE
@@ -302,8 +306,15 @@ declare -A L2_TIPRULES=()   # "<tip> <path>": a rule file that the pushed tip ho
 declare -A L2_RSEEN=()      # "k<path>": a rule file already recorded in L2_RFILES
 L2_RFILES=() # every rule file P2 hashed, with its identity (inode, size, change time) before the hash
 L2_RSTAT=()
+L2_RDSTAT=() # the identity (inode, change time) of the folder that holds each rule file, parallel to L2_RSTAT
 L2_H=        # set by l2_fhash
 L2_XS=       # set by l2_exclude_state
+L2_COMMON=   # the common git directory, set by l2_grafts and read by l2_shallow
+L2_XID_SET=  # set by the first l2_exclude_state of a push (its own marker for the identity record)
+L2_XID_A=    # identity of .git/info/exclude at that first call
+L2_XID_B=    # identity of the global excludes file at that first call
+L2_REMOTE_DONE=   # set by the first l2_remote_oids of a push: the remote is asked once per push
+L2_REMOTE_OIDS=() # "^<oid>" for every commit or tag the push remote reports and this clone holds
 
 # Refuse at once when the 30-second total is spent.
 l2_tick() {
@@ -363,7 +374,18 @@ l2_grafts() {
     (( ${#L2_OUT[@]} == 1 )) && [[ -n ${L2_OUT[0]} ]] || l2_refuse PATHS-UNKNOWN 'git failed'
     dir=${L2_OUT[0]}
     [[ $dir == /* ]] || dir=$L2_WT/$dir
+    L2_COMMON=$dir
     [[ ! -e $dir/info/grafts && ! -L $dir/info/grafts ]] || l2_refuse PATHS-UNKNOWN 'history grafts present'
+    l2_shallow
+}
+
+# PR 1610 finding F4: a shallow marker in the common directory makes every history walk stop at
+# its boundary, so a commit below it (and its paths) would never be listed. git treats an empty
+# shallow file as shallow too, so the file's presence, even as a link, is the test. Bash builtins
+# only, no git call. It runs at the end of l2_grafts and again after each later walk and before
+# the rule recheck; a marker that exists only inside one git call is a stated residual.
+l2_shallow() {
+    [[ ! -e $L2_COMMON/shallow && ! -L $L2_COMMON/shallow ]] || l2_refuse PATHS-UNKNOWN 'history is shallow'
 }
 
 # P1: every pushed object must be in this clone. batch-check prints "<oid> missing" and exits 0.
@@ -384,7 +406,7 @@ l2_objects() {
 # The rule files of a tip are listed with an empty-tree diff (probe 12: ls-tree rejects a :(glob)
 # pathspec, and a full listing is unbounded); the empty tree id is asked of git, never hardcoded.
 l2_rule_bytes() {
-    local empty tip i n p paths ids
+    local empty tip i n p d paths ids
     L2_TIPS=()
     l2_run $'\n' hash-object -t tree --stdin </dev/null
     empty=${L2_OUT[0]}
@@ -416,6 +438,11 @@ l2_rule_bytes() {
                 L2_RSEEN["k$p"]=1
                 L2_RFILES+=("$p")
                 L2_RSTAT+=("$(/usr/bin/stat -c '%i %s %z' -- "$p" 2>/dev/null </dev/null)")
+                # PR 1610 finding F3: also the identity (inode, change time) of the folder that holds
+                # the rule file, so a folder renamed away and back around the ignore decision is seen
+                # (the restored file keeps its own identity). A rule file at the top sits in ".".
+                if [[ $p == */* ]]; then d=${p%/*}; else d=.; fi
+                L2_RDSTAT+=("$(/usr/bin/stat -c '%i %z' -- "$d" 2>/dev/null </dev/null)")
             fi
         done
         (( ${#paths[@]} > 0 )) || continue
@@ -455,6 +482,54 @@ l2_rule_scan() {
     (( rc == 0 )) || l2_gitfail "$rc"
 }
 
+# PR 1610 finding F2: a new branch is judged against the commits that the push remote itself reports,
+# not against the clone's remote-tracking refs, which a worker can forge (`--not --remotes` let a
+# forged refs/remotes ref hide a leak commit). The remote is asked once per push: the first call sets
+# L2_REMOTE_DONE and every later call returns at once. Both callers call it in the main shell, never in
+# a command substitution (a variable set there would be lost). Steps:
+#  1. the push URL (L2_URL, git's second argument, the address the push really uses) is refused when it is
+#     empty or starts with a dash, and is passed after "--" so it can never be read as an option;
+#  2. `ls-remote --get-url` (no network call) must print the very same address: git applies url.<base>.insteadOf
+#     from .git/config, which a worker can write, to a lookup, so the lookup could otherwise read another
+#     repository while the push goes to the real remote through pushInsteadOf;
+#  3. `ls-remote --refs` lists the remote's ids. This one call carries the GitHub login helper, because the
+#     hook's git runs with GIT_CONFIG_NOSYSTEM=1 and the helper is set only in the system git config; git may
+#     run /usr/bin/gh for the login on this call. A failing call of 2 or 3 refuses with its status;
+#  4. each id that the clone holds as a commit or tag becomes "^<id>" in L2_REMOTE_OIDS (git log fails on a
+#     missing object, so the others are dropped); with no id left cat-file is not called.
+# Residuals that no test here can show: a remote on a host other than github.com that needs credentials
+# the cleared environment lacks refuses every governed new-branch push, and the remote's ref count may
+# exceed the argument or record caps (the refusal is then "git failed" or "output too large").
+l2_remote_oids() {
+    local out st addr line oid ids=()
+    [[ -z $L2_REMOTE_DONE ]] || return 0
+    L2_REMOTE_DONE=1
+    [[ -n $L2_URL && $L2_URL != -* ]] || l2_refuse PATHS-UNKNOWN 'the push address is empty or starts with a dash'
+    l2_tick
+    addr=$(l2_git ls-remote --get-url -- "$L2_URL" </dev/null; printf '.%d' "$?")
+    st=${addr##*.}
+    addr=${addr%.*}
+    (( st == 0 )) || l2_refuse PATHS-UNKNOWN "the remote's refs could not be read (ls-remote status $st)"
+    addr=${addr%$'\n'}
+    [[ $addr == "$L2_URL" ]] || l2_refuse PATHS-UNKNOWN 'the push address is rewritten by the git configuration'
+    l2_tick
+    out=$(l2_git -c 'credential.https://github.com.helper=!/usr/bin/gh auth git-credential' ls-remote --refs -- "$L2_URL" </dev/null; printf '.%d' "$?")
+    st=${out##*.}
+    out=${out%.*}
+    (( st == 0 )) || l2_refuse PATHS-UNKNOWN "the remote's refs could not be read (ls-remote status $st)"
+    while IFS= read -r line; do
+        oid=${line%%$'\t'*}
+        [[ $oid =~ ^([0-9a-f]{40}|[0-9a-f]{64})$ ]] && ids+=("$oid")
+    done < <(printf '%s\n' "$out")
+    (( ${#ids[@]} > 0 )) || return 0
+    l2_run $'\n' cat-file --batch-check < <(printf '%s\n' "${ids[@]}")
+    for line in "${L2_OUT[@]}"; do
+        oid=${line%% *}
+        [[ $line == "$oid commit "* || $line == "$oid tag "* ]] && L2_REMOTE_OIDS+=("^$oid")
+    done
+    return 0
+}
+
 # P3: a push may add rule lines but never remove or negate one. An update is compared with its
 # remote tree, and every commit of the range is read too (-m shows a merge against each parent): a
 # rule added in one commit and removed in a later one leaves no net change, yet a file committed in
@@ -473,7 +548,8 @@ l2_rule_changes() {
     (( ${#L2_NEW_LOCAL[@]} > 0 )) || return 0
     # --full-history: with a pathspec, git's default simplification follows one parent of a merge that
     # is the same as it and never lists the commits of the other side.
-    l2_run '' log --full-history --name-only -z --no-renames --format= -c "${L2_NEW_LOCAL[@]}" --not --remotes -- ':(glob)**/.gitignore'
+    l2_remote_oids
+    l2_run '' log --full-history --name-only -z --no-renames --format= -c "${L2_NEW_LOCAL[@]}" "${L2_REMOTE_OIDS[@]}" -- ':(glob)**/.gitignore'
     for rec in "${L2_OUT[@]}"; do
         [[ -z $rec ]] || l2_refuse IGNORE-RULES 'a commit of the new branch changes a rule file'
     done
@@ -548,16 +624,19 @@ l2_rule_indexed() {
 }
 
 # The sha256 of one file for the exclude baseline, in L2_H: the hex digest, "absent", "irregular" (not
-# a plain file: a link, folder or pipe is never read) or "unreadable". The installer writes the same
-# words (orca_worktree.py, _l2_exclude_hash).
+# a plain file: a dangling link, a link loop, a folder or a pipe is never read) or "unreadable". A link
+# to a plain file is followed, as git itself follows it, so its content is the word (PR 1610 findings
+# F1 and F6). The file is read from standard input so that the printed name is a dash: sha256sum
+# escapes a name that holds a backslash, which would turn the output into "unreadable". The installer
+# writes the same words (orca_worktree.py, _l2_exclude_hash).
 l2_fhash() {
     local out
     L2_H=absent
     [[ -e $1 || -L $1 ]] || return 0
     L2_H=irregular
-    [[ -f $1 && ! -L $1 ]] || return 0
+    [[ -f $1 ]] || return 0
     L2_H=unreadable
-    out=$(/usr/bin/timeout 5 /usr/bin/sha256sum -- "$1" 2>/dev/null </dev/null) || return 0
+    out=$(/usr/bin/timeout 5 /usr/bin/sha256sum 2>/dev/null <"$1") || return 0
     out=${out%% *}
     [[ $out =~ ^[0-9a-f]{64}$ ]] && L2_H=$out
     return 0
@@ -566,22 +645,46 @@ l2_fhash() {
 # The exclude sources git reads besides the .gitignore files: .git/info/exclude, and the global excludes file
 # (core.excludesFile as git itself resolves it for the hook's pinned HOME, else HOME/.config/git/ignore).
 # Sets L2_XS to two lines. Nothing in a worktree keeps a worker from editing these, so the claim records them.
+#
+# PR 1610 finding F3: the identity (inode, size, change time) of each of the two files is taken before
+# it is hashed. The first call of a push records the identities in L2_XID_A and L2_XID_B and sets its
+# own marker L2_XID_SET (never "the values are empty", because a missing file is recorded as an empty
+# word); a later call compares them first and refuses on any difference, so a file blanked while git
+# decides and restored afterwards is seen although its digest matches again. A missing file that is
+# still missing compares equal and is never refused.
+l2_xident() {
+    /usr/bin/stat -L -c '%i %s %z' -- "$1" 2>/dev/null </dev/null
+}
 l2_exclude_state() {
-    local common cfg rc
+    local common cfg rc ida idb
     l2_run $'\n' rev-parse --path-format=absolute --git-common-dir
     (( ${#L2_OUT[@]} == 1 )) && [[ ${L2_OUT[0]} == /* ]] || l2_refuse PATHS-UNKNOWN 'git failed'
     common=${L2_OUT[0]}
+    ida=$(l2_xident "$common/info/exclude")
     l2_fhash "$common/info/exclude"
     L2_XS="info-exclude $L2_H"$'\n'
     l2_tick
-    cfg=$(l2_git config --type=path --get core.excludesFile </dev/null)
-    rc=$?
+    # The status rides in the substitution after a dot, so that no trailing newline of the value is
+    # lost: exactly one (git's own line end) is removed, and a value that still holds a newline is
+    # refused below, because git would read a file the hook cannot hash by that name (PR 1610 F5).
+    cfg=$(l2_git config --type=path --get core.excludesFile </dev/null; printf '.%d' "$?")
+    rc=${cfg##*.}
+    cfg=${cfg%.*}
     (( rc == 0 || rc == 1 )) || l2_gitfail "$rc"
+    [[ $cfg != *$'\n' ]] || cfg=${cfg%$'\n'}
     [[ -n $cfg ]] || cfg=$L2_HOME/.config/git/ignore
     [[ $cfg != *$'\n'* ]] || l2_refuse PATHS-UNKNOWN 'git failed'
     [[ $cfg == /* ]] || cfg=$L2_WT/$cfg
+    idb=$(l2_xident "$cfg")
     l2_fhash "$cfg"
     L2_XS+="excludes-file $cfg $L2_H"$'\n'
+    if [[ -z $L2_XID_SET ]]; then
+        L2_XID_SET=1
+        L2_XID_A=$ida
+        L2_XID_B=$idb
+    elif [[ $ida != "$L2_XID_A" || $idb != "$L2_XID_B" ]]; then
+        l2_refuse IGNORE-RULES 'the exclude files differ from the claim baseline'
+    fi
 }
 
 # P4b: the exclude sources must be as the claim recorded them for this worktree (a person edits them
@@ -605,11 +708,14 @@ l2_exclude_baseline() {
 # change time, which a swap and a restore both move), and no new rule file or exclude change may have
 # appeared. A helper that swaps a rule file only while git decides is caught here.
 l2_rule_recheck() {
-    local i p now
+    local i p d now dnow
+    l2_shallow
     for i in "${!L2_RFILES[@]}"; do
         p=${L2_RFILES[i]}
         now=$(/usr/bin/stat -c '%i %s %z' -- "$p" 2>/dev/null </dev/null)
-        if [[ $now != "${L2_RSTAT[i]}" ]]; then
+        if [[ $p == */* ]]; then d=${p%/*}; else d=.; fi
+        dnow=$(/usr/bin/stat -c '%i %z' -- "$d" 2>/dev/null </dev/null)
+        if [[ $now != "${L2_RSTAT[i]}" || $dnow != "${L2_RDSTAT[i]}" ]]; then
             l2_show "$p"
             l2_refuse IGNORE-RULES "rule file $L2_SHOWN changed while the hook read it"
         fi
@@ -641,8 +747,9 @@ l2_cand_add() {
 
 # P5: the paths that the pushed commits add, whatever way they were staged. -c and --no-renames make a
 # rename or an evil merge show its added path; every commit of the range is listed, not just the tip.
-# Updates and new refs use two calls so that --not --remotes never narrows an update (a forged
-# tracking ref could hide a commit there); an update is judged against its own remote oid.
+# Updates and new refs use two calls so that the remote's refs never narrow an update; an update is
+# judged against its own remote oid. A new ref is judged against the commits that the push remote itself
+# reports through git ls-remote (l2_remote_oids), never against the clone's forgeable tracking refs.
 l2_candidates() {
     local r rev=() flags=(log -c --no-renames --diff-filter=A --format= --name-only -z --no-ext-diff --no-textconv --no-color)
     if (( ${#L2_UPD_LOCAL[@]} > 0 )); then
@@ -653,7 +760,8 @@ l2_candidates() {
         l2_cand_add
     fi
     if (( ${#L2_NEW_LOCAL[@]} > 0 )); then
-        l2_run '' "${flags[@]}" "${L2_NEW_LOCAL[@]}" --not --remotes --
+        l2_remote_oids
+        l2_run '' "${flags[@]}" "${L2_NEW_LOCAL[@]}" "${L2_REMOTE_OIDS[@]}" --
         l2_cand_add
     fi
 }
@@ -748,9 +856,11 @@ l2_paths() {
     l2_rule_bytes
     l2_rule_indexed
     l2_rule_changes
+    l2_shallow
     l2_rule_untracked
     l2_exclude_baseline
     l2_candidates
+    l2_shallow
     l2_ignored
     l2_rule_recheck
     l2_allow
diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index b1fc1dd35..36400c408 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -1,5 +1,5 @@
 #!/bin/bash -p
-# launch-level-pre-push-version: 5
+# launch-level-pre-push-version: 6
 # Launch-level L2 git pre-push hook, IronbellyOrg/IronClaude issue #441.
 # Installed by the claim as <git-common-dir>/hooks/pre-push next to its data
 # file pre-push.launch-level (line 1: pinned HOME, line 2: pinned uv directory) and, per worktree,
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 34a0f95ca..3154cb3c1 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1020,7 +1020,7 @@ L2_ABSENT_WHY = "the owned L2 pre-push hook is not in effect for this worktree:
 GUARD_COMMAND = "~/.claude/hooks/launch-level-guard.sh"
 IDENTITY_COMMAND = "~/.claude/hooks/launch-job-identity.sh"
 GUARD_VERSION_LINE = "# launch-level-guard-version: 6"
-L2_VERSION_LINE = "# launch-level-pre-push-version: 5"
+L2_VERSION_LINE = "# launch-level-pre-push-version: 6"
 GOVERNED_TOOLS = (
     "Bash",
     "Skill",
diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index 904ba467f..64bfe6498 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -1206,8 +1206,8 @@ def test_launch_level_guard_script_is_packaged_listed_executable_and_mirrored():
 
 # T-23 / NFR-008: a byte change to the packaged L2 hook without a version bump
 # fails here. Bump L2_VERSION_LINE in the hook and here, then re-pin the sha256.
-L2_VERSION_LINE = "# launch-level-pre-push-version: 5"
-L2_HOOK_SHA256 = "226a366791780be081d52a5431fad69c62a3e5039529b44e4d606b308bf83337"
+L2_VERSION_LINE = "# launch-level-pre-push-version: 6"
+L2_HOOK_SHA256 = "dc89651f6853a8b9917ce95d5e559846dad65fa399b0d29130a8be768e1181c7"
 
 
 def test_launch_level_pre_push_script_is_packaged_listed_executable_and_mirrored():
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 581724023..66753ef68 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -3239,7 +3239,7 @@ def entry_identity(repo):
 
 
 def test_rollout_ownership(make):
-    # Only a fresh version 5 install reads owned; no other entry is replaced or deleted.
+    # Only a fresh version 6 install reads owned; no other entry is replaced or deleted.
     orca = orca_module()
     v4 = V4_HOOK.read_bytes()
     foreign = b"#!/bin/sh\necho foreign\nexit 0\n"
@@ -3297,6 +3297,25 @@ def test_rollout_ownership(make):
     assert redirected.hook.read_bytes() == HOOK.read_bytes()
 
 
+def test_version_5_hook_is_reported_stale(make):
+    # Issue 1622: the claim never replaces an installed hook. A clone that still holds the version 5
+    # hook reads stale, with the exact rm command, and the entry is left byte for byte untouched.
+    v5 = V5_HOOK.read_bytes()
+    assert hashlib.sha256(v5).hexdigest() == V5_HOOK_SHA256
+    old = make("v5")
+    place_hook(old, v5)
+    before, listing = entry_identity(old), sorted(os.listdir(old.hook.parent))
+    state, why = l2_state(old)
+    assert state == "conflict" and why.startswith("stale:"), (state, why)
+    assert f"`{rm_command(old)}`" in why and why.endswith(
+        "claim again; the claim never deletes them"
+    ), why
+    assert entry_identity(old) == before and old.hook.read_bytes() == v5
+    assert old.install_l2() == ("conflict", why)
+    assert entry_identity(old) == before and old.hook.read_bytes() == v5
+    assert sorted(os.listdir(old.hook.parent)) == listing
+
+
 def publish_leak(repo, shape):
     """Prepare ``shape`` and push it as a governed full-submit actor; return (commit, result)."""
     commit = prepare_leak(repo, shape)
@@ -3307,7 +3326,7 @@ def publish_leak(repo, shape):
 
 @pytest.mark.parametrize("shape", LEAK_SHAPES)
 def test_publication_contract(repo, shape):
-    # The version 4 bytes publish the leak commit; the installed version 5 hook refuses it.
+    # The version 4 bytes publish the leak commit; the installed version 6 hook refuses it.
     v4 = V4_HOOK.read_bytes()
     assert hashlib.sha256(v4).hexdigest() == V4_HOOK_SHA256
     place_hook(repo, v4)
@@ -3316,7 +3335,8 @@ def test_publication_contract(repo, shape):
     allowed(r)
     assert repo.remote_ref("feature") == commit
 
-    # The first push moved the local tracking ref too; version 5 trusts it as published.
+    # The first push moved the local tracking ref too; version 6 does not trust it as published: a
+    # new branch is judged against the commits that the remote itself reports.
     repo.reset()
     repo.git("update-ref", "-d", "refs/remotes/origin/feature")
     assert repo.remote_ref("feature") is None


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:30:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1622
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1622
call codegraph only when index_state: fresh, never to widen scope
(Q2b: the hook is shell and is not indexed; dependents were read with Grep and Read.)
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
