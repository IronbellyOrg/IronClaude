11d308816dac1654480d0fbd10e95799a2fd2eed
Review one task for spec compliance.

Task brief: ## Task 10: Update the docs and the changelog and run the final checks

Depends on: Task 9

Edit only the lines that name the pre-push hook version or the hook's network and arguments promise: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (line 230: the pre-push hook is at version 6), `docs/developer-guide/release-pipeline.md` (line 56: the pre-push hook at version 6), `docs/developer-guide/branch-protection.md` (line 92: `launch-level-pre-push.sh` reads version 6), `docs/user-guide/freshness-hooks.md` (line 62: the pre-push hook at version 6) and `docs/designs/sc-issue-launch-level-hook.md` (only the line near 524 that holds `launch-level-pre-push-version: 5`, which becomes version 6; the line near 36 holds `launch-level-guard-version: 5`, a guard stamp, and stays untouched; add as new text, because no such sentence exists to edit, that a governed push of a new branch reads the push remote's refs with `git ls-remote` and that the second argument is the push URL). Add a section at the top of `CHANGELOG.md` above the existing issue 1169 entry (line 7), headed as a change of the launch-level pre-push hook for issue 1622, which lists: the hook is bumped from version 5 to version 6; the five fixes (symlinked excludes file followed, backslash in a path, newline at the end of the excludes path, shallow marker refused, exclude-file and rule-directory identity rechecked) and the new-branch change (the push URL's remote is asked for its refs, so a forged remote-tracking ref no longer hides a commit; the lookup address is checked against git's address rewriting, C2); the stated residuals (a marker that exists only inside one git call, a shallow marker seen from a linked worktree is untested, ancestor directories above a rule file's directory, a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the caps); that on github.com git runs `/usr/bin/gh` for the login on that one call (C1); and that no existing install is covered until a person claims again, with the exact `rm` command the stale report prints. Do not word any line as a fix of issue 1622 as a whole. Then run the final checks of the plan.

Acceptance criteria:
- T10.AC1: `grep -n -e "launch-level-pre-push-version: 5" -e "pre-push hook at version 5" -e "pre-push-version: 5" -e "launch-level-pre-push.sh.*version 5" -e "(version 5" docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md docs/developer-guide/release-pipeline.md docs/developer-guide/branch-protection.md docs/user-guide/freshness-hooks.md docs/designs/sc-issue-launch-level-hook.md` prints no line that names the pre-push hook (a hit on another component, such as the guard stamp near line 36 of the design document, is judged by reading the line); the CHANGELOG entry names the version bump, the residuals above and the re-claim step
- T10.AC2: `uv run pytest tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_pre_push_probes.py tests/hooks/test_launch_level_pre_push_records.py tests/cli/test_install_hooks.py tests/skills/test_issue_l2_install.py tests/identity/test_staging_parity.py -q`, `uv run pytest tests/skills/test_issue_protocol.py -q`, `make lint` and `make verify-sync` all pass, with their output saved in `./artifacts/t10-final.log`
- T10.AC3: `git diff --stat` lists only files named in the source's Files section (which includes `docs/user-guide/freshness-hooks.md`) plus the new v5 fixture, and no path under `.claude/`
Global constraints: - Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused. Because the two sides are edited in different tasks, a test that needs both sides to agree is run only after the later of the two tasks (Task 2 changes the hook, Task 3 the Python side).
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`. A task that runs a second command after its edit gives that output its own file name; no log is overwritten. Where a task says a before-log is not a failing-first proof, it says why.
- Carry into the CHANGELOG sentence of Task 10, and tell the coordinator for the pull request text, the F2 residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the argument or record caps, and the hook header's promise changes on purpose for a new-branch push (a network read, and a login helper run on that call; C1). The pull request names issue 1622 once and says Refs, not Fixes, and no hook is installed by this plan; both are coordinator submit steps, not tasks.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.
Start sha: 11d308816dac1654480d0fbd10e95799a2fd2eed
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t10-final.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t10-final.log
new file mode 100644
index 000000000..4a32d22d0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t10-final.log
@@ -0,0 +1,93 @@
+# Task 10 final checks, one section per command
+
+##### six release test files
+# Task 10 final: the six release test files after the docs and changelog edits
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
+======= 623 passed, 3 skipped, 1 xfailed, 1 warning in 616.10s (0:10:16) =======
+rc=0
+
+##### tests/skills/test_issue_protocol.py
+# Task 10 final: tests/skills/test_issue_protocol.py
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 410 items
+
+tests/skills/test_issue_protocol.py .................................... [  8%]
+........................................................................ [ 26%]
+........................................................................ [ 43%]
+........................................................................ [ 61%]
+........................................................................ [ 79%]
+........................................................................ [ 96%]
+..............                                                           [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+======================== 410 passed, 1 warning in 3.05s ========================
+rc=0
+
+##### make lint
+
+=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
+  ✅ [Check 11]: no contract-constant duplications
+
+=== Checks 5/7: NEEDS DESIGN (skipped) ===
+  ℹ️  Check 5 (inline protocol detection) — pending design
+  ℹ️  Check 7 (activation references correct skill) — pending design
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+scripts/ruff.sh check .
+All checks passed!
+rc=0
+
+##### make verify-sync
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t10-lint-after-fix.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t10-lint-after-fix.log
new file mode 100644
index 000000000..b5926b8f5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t10-lint-after-fix.log
@@ -0,0 +1,4 @@
+Running linter...
+scripts/ruff.sh check .
+All checks passed!
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t10-protocol-after-fix.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t10-protocol-after-fix.log
new file mode 100644
index 000000000..83e40a81f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t10-protocol-after-fix.log
@@ -0,0 +1,25 @@
+# after the fix pass of F1.1 (CHANGELOG wording): tests/skills/test_issue_protocol.py
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 410 items
+
+tests/skills/test_issue_protocol.py .................................... [  8%]
+........................................................................ [ 26%]
+........................................................................ [ 43%]
+........................................................................ [ 61%]
+........................................................................ [ 79%]
+........................................................................ [ 96%]
+..............                                                           [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+======================== 410 passed, 1 warning in 3.05s ========================
+rc=0
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 7a34af2aa..72605e6e6 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,14 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: the launch-level pre-push hook, changes for six open review findings of PR 1610 (issue 1622, refs only)
+
+- The pre-push hook (`launch-level-pre-push.sh`) is bumped from version 5 to version 6. This change refs issue 1622 and does not claim to fix it as a whole; the stated residuals below stay open.
+- Five changes in the hook and its claim script (`orca_worktree.py`): a symlinked excludes file is followed and hashed by its content, as git reads it; a backslash in an exclude path no longer makes the hook word unreadable (the file is read from standard input) so a clean push is no longer refused; an excludes path that ends in a newline is refused instead of being hashed from a stripped decoy path; a `shallow` file in the common git directory is refused; and the identity (inode, size, change time) of `.git/info/exclude`, of the global excludes file and of the folder that holds each rule file is checked again after the ignore decision, so a file or folder swapped and restored while git decides is refused.
+- New-branch change: a governed push of a new branch now reads the push remote's refs with `git ls-remote` (the hook's second argument is the push URL) and judges the branch against the commits that the remote itself reports, so a forged remote-tracking ref no longer hides a leak commit. The lookup runs once per push, the lookup address is checked against git's address rewriting (`url.<base>.insteadOf`), and a failing lookup refuses the push with its status. On github.com the lookup call alone carries the GitHub login helper, so git may run `/usr/bin/gh` for the login on that one call. The header promise "never over the network" no longer holds for a new-branch push, and arguments are no longer ignored for one.
+- Stated residuals: a marker that exists only inside one git call (a `shallow` file toggled inside the history walk) is seen by no recheck point; a `shallow` file seen from a linked worktree is untested; ancestor folders above the folder of a rule file are not rechecked; a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push; the remote's ref count may exceed the argument or record caps. A rule file at the top of the worktree also reacts to any entry added to or removed from the worktree root while the hook runs.
+- Rollout step: no existing install is covered until a person claims again. A worktree that still has the version 5 hook reports it as stale at its next claim, with the exact command `rm <git-common-dir>/hooks/pre-push <git-common-dir>/hooks/pre-push.launch-level`; a person runs it and claims again, because the claim never deletes the files itself.
+
 ### Changed: the launch-level pre-push hook refuses a committed ignored file (issue 1169)
 
 - The pre-push hook (`launch-level-pre-push.sh`) is bumped from version 4 to version 5. For a governed push it runs one new read-only check on the paths the push carries, with a cleared git environment, never over the network and writing no file. An ordinary actor, an unknown actor and a delete-only push still run no git.
diff --git a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
index 9e09f5c31..5a4f3e978 100644
--- a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+++ b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
@@ -227,7 +227,7 @@ This subsection re-counts the rows of Section 1.1 at the tag `v6.4.0` (version m
 | Worker contract size and rule range | 531 lines, rules WC-2 to WC-21 (no WC-1) | 552 lines, rules WC-2 to WC-21 (no WC-1) | `wc -l src/superclaude/core/WORKER-CONTRACT.md`; `grep -o 'WC-[0-9]*'` |
 | Command files | 38 command files, 24 with `## Unattended mode` | 41 command files (42 `.md` files minus `README.md`), 25 with `## Unattended mode`: 13 from phase P1, 10 from P2, `spec-panel-stoprule` (issue 734) and `implement` (phase P4; the section points to `refs/unattended.md` of `sc-implement-protocol`). The 16 without it are `agent`, `closeout`, `coordinator`, `git`, `help`, `issue`, `pm`, `post-release`, `pr-submit`, `release`, `release-prep`, `release-testing`, `swarm-wizard`, `sweep`, `validate-tests` and `worktrees` | `grep -l '^## Unattended mode' src/superclaude/commands/*.md`; `P1_COMMANDS`, `P2_COMMANDS`, `P4_COMMANDS`, `POST_P2_COMMANDS` and the 25 keys of `UNATTENDED_EXPECT` in `tests/skills/test_worker_contract.py` |
 | Never-as-worker list | 11 entries; `implement`, `post-release` and `validate-tests` carry no section and are not on the list | 15 entries: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:swarm-wizard`, `/sc:sweep`, `/sc:worktrees`, plus `/sc:pr-submit` while decision D3 keeps it off workers. One command file, `validate-tests`, carries no section and is not on the list (`implement` now carries the section; `post-release` is on the list). Item 9 of Section 5.7 and the "none of the three that remain" sentence in the later sections describe the older state | "Never-as-worker list" term in `WORKER-CONTRACT.md`; `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py` |
-| Launch-level guard version | `# launch-level-guard-version: 5` | `# launch-level-guard-version: 6` (adds `staging` to the protected branches); the claim script's preflight requires exactly that line. The pre-push hook is at `# launch-level-pre-push-version: 5` | `src/superclaude/hooks/scripts/launch-level-guard.sh:10`; `src/superclaude/hooks/scripts/launch-level-pre-push.sh:2`; `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` |
+| Launch-level guard version | `# launch-level-guard-version: 5` | `# launch-level-guard-version: 6` (adds `staging` to the protected branches); the claim script's preflight requires exactly that line. The pre-push hook is at `# launch-level-pre-push-version: 6` | `src/superclaude/hooks/scripts/launch-level-guard.sh:10`; `src/superclaude/hooks/scripts/launch-level-pre-push.sh:2`; `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` |
 | Script sizes | `launch-level-guard.sh` 977, `launch-job-identity.sh` 590, `require-orca-worktree-agent.sh` 358, `hooks.json` 203, `orca_worktree.py` 2,292, `install_hooks.py` 622, `issue_watch/launch.py` 602 | Same except `orca_worktree.py` 2,293 and `issue_watch/launch.py` 669 | `wc -l` of each file |
 | Plugin mirror | `workflow.md` and `recommend.md` carry the section | Four mirrored commands carry the section: `implement`, `recommend`, `spec-panel-stoprule` and `workflow`. `plugins/superclaude/core/` still holds no `WORKER-CONTRACT.md` and no `CLAUDE.md`. The mirror holds 15 hook scripts of the 20 in the package | `grep -rl '^## Unattended mode' plugins/superclaude/commands`; `ls plugins/superclaude/core` |
 
diff --git a/docs/designs/sc-issue-launch-level-hook.md b/docs/designs/sc-issue-launch-level-hook.md
index 2ebb04caa..68d79a4cf 100644
--- a/docs/designs/sc-issue-launch-level-hook.md
+++ b/docs/designs/sc-issue-launch-level-hook.md
@@ -521,7 +521,7 @@ The current run-4 merged artifacts prefer one owned shared `hooks/pre-push` plus
 
 Install only if effective hooks lookup is the supported default, there is no foreign pre-push, and publication/self-test succeeds. Publish a complete executable without replacing an existing file, including a concurrent foreign install; recheck exact owned version/content before reuse. A header alone is not sufficient ownership proof. Do not enable `extensions.worktreeConfig`, migrate `core.hooksPath`, shadow foreign hooks, generate name-only stubs, or buffer/replay someone else's push hook in this increment.
 
-**As built (#441).** `superclaude install` ships the hook template to `~/.claude/hooks/launch-level-pre-push.sh` (an entry of `_FRESHNESS_SCRIPTS`); there is no separate install subcommand. A governed claim's `cmd_launch` calls `install_l2(wt)`, which finds the hooks directory with `git -C <wt> rev-parse --path-format=absolute --git-path hooks` (the common `.git/hooks`, shared by every worktree of the clone) and writes two files there: `pre-push` (a byte copy of the installed template) and `pre-push.launch-level` (its data file). The hook is **owned** only when all of these hold: `pre-push` is a regular file (checked with `lstat`, so a symlink is not owned) owned by the current user and not group- or other-writable; its bytes equal the installed copy, which carries the line `# launch-level-pre-push-version: 5`; it is executable; and `pre-push.launch-level` is valid and equal to what the installer would write. Any other existing `pre-push` is a `conflict` with a reason (`foreign`, `stale` when it carries a `# launch-level-pre-push-version:` line but differs from the installed copy, `symlink`, `wrong owner`, `group or other writable`, `not executable`, `data-file-differs`) and the exact `rm` command for both files. The claim never replaces or deletes them; a stale hook is never upgraded automatically.
+**As built (#441).** `superclaude install` ships the hook template to `~/.claude/hooks/launch-level-pre-push.sh` (an entry of `_FRESHNESS_SCRIPTS`); there is no separate install subcommand. A governed claim's `cmd_launch` calls `install_l2(wt)`, which finds the hooks directory with `git -C <wt> rev-parse --path-format=absolute --git-path hooks` (the common `.git/hooks`, shared by every worktree of the clone) and writes two files there: `pre-push` (a byte copy of the installed template) and `pre-push.launch-level` (its data file). The hook is **owned** only when all of these hold: `pre-push` is a regular file (checked with `lstat`, so a symlink is not owned) owned by the current user and not group- or other-writable; its bytes equal the installed copy, which carries the line `# launch-level-pre-push-version: 6`; it is executable; and `pre-push.launch-level` is valid and equal to what the installer would write. Any other existing `pre-push` is a `conflict` with a reason (`foreign`, `stale` when it carries a `# launch-level-pre-push-version:` line but differs from the installed copy, `symlink`, `wrong owner`, `group or other writable`, `not executable`, `data-file-differs`) and the exact `rm` command for both files. The claim never replaces or deletes them; a stale hook is never upgraded automatically. **Version 6 (issue 1622).** A governed push of a new branch reads the push remote's refs with `git ls-remote`: the hook's second argument is the push URL, and the hook judges the new branch against the commits that the remote itself reports instead of the clone's remote-tracking refs, which a worker can forge. The lookup runs once per push; an address that git's `url.<base>.insteadOf` rewrites is refused; the lookup call alone carries the GitHub login helper (`/usr/bin/gh`) because the hook's git ignores the system git config; and a failing lookup refuses the push with its status. Arguments stay ignored for an update push. Residuals: a remote on another host that needs credentials the cleared environment lacks refuses every governed new-branch push, and the remote's ref count may exceed the argument or record caps.
 
 Conflict or unsupported lookup: preserve all existing files/configuration; report `W-L2-ABSENT` with the reason. While `IR7_REFUSE` is `False` (the shipped value) this is a **warning only**: the governed launch continues and is not protected by L2. The refusal path (no launch record, no agent) arrives switched off in the separate last #441 commit and switches on only by the later owner-approved commit described in the merged requirements (FR-065). An ordinary/no-pipeline claim is unaffected. A later request for coexistence beyond this boundary requires its own scoped design, not an automatic review loop.
 
diff --git a/docs/developer-guide/branch-protection.md b/docs/developer-guide/branch-protection.md
index 285f0ecc3..909ffce0f 100644
--- a/docs/developer-guide/branch-protection.md
+++ b/docs/developer-guide/branch-protection.md
@@ -89,7 +89,7 @@ Preconditions: the slices that add the roles file, the staging ruleset file `.gi
 
 | Step | What | Who | Needs admin rights |
 |---|---|---|---|
-| R0 | Confirm the preconditions: the development tip holds the roles file, the staging ruleset file, the workflow lists and the safety lists; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 6 and `~/.claude/hooks/launch-level-pre-push.sh` reads version 5 | agent, read-only | no |
+| R0 | Confirm the preconditions: the development tip holds the roles file, the staging ruleset file, the workflow lists and the safety lists; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 6 and `~/.claude/hooks/launch-level-pre-push.sh` reads version 6 | agent, read-only | no |
 | R1 | Create the staging branch from the development tip (commands below) and keep the printed sha | a person in their own shell (a launched agent session cannot do it); any account with push access | no |
 | R2 | Apply the staging ruleset and read it back (commands below) | the owner | yes (creating a ruleset) |
 | R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a review bot silent, fix that vendor setting (it needs an owner of the app account), then close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request: a frozen run cannot ask a bot to review again, and the same pull request is never run twice. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open | the owner, only if needed | only the vendor settings, and those need the app owner |
diff --git a/docs/developer-guide/release-pipeline.md b/docs/developer-guide/release-pipeline.md
index 14ffee403..7874f7408 100644
--- a/docs/developer-guide/release-pipeline.md
+++ b/docs/developer-guide/release-pipeline.md
@@ -53,7 +53,7 @@ Some places cannot read it, so they hold literal branch names. A test keeps each
 | One ruleset file per role value | `.github/rulesets/protect-<value>.json` | `tests/identity/test_github_files_and_floors.py:47-55` (the file must equal `render_branch(<value>)`) |
 | The issue watcher's approvers branch | `APPROVERS_BRANCH = "integration"` at `src/superclaude/cli/issue_watch/defaults.py:28` | `tests/identity/test_github_files_and_floors.py:86-90` (must equal the development value) |
 
-The hooks never read the file (comment at `tests/identity/test_github_files_and_floors.py:23`). A rename therefore needs a hook version bump: the launch-level guard is at version 6 (`launch-level-guard.sh:10`) and the pre-push hook at version 5 (`launch-level-pre-push.sh:2`). The rename recipe is in [Branch Protection](branch-protection.md#rename-a-branch-role).
+The hooks never read the file (comment at `tests/identity/test_github_files_and_floors.py:23`). A rename therefore needs a hook version bump: the launch-level guard is at version 6 (`launch-level-guard.sh:10`) and the pre-push hook at version 6 (`launch-level-pre-push.sh:2`). The rename recipe is in [Branch Protection](branch-protection.md#rename-a-branch-role).
 
 ### The staging ruleset
 
diff --git a/docs/user-guide/freshness-hooks.md b/docs/user-guide/freshness-hooks.md
index 3be6f2362..793b81029 100644
--- a/docs/user-guide/freshness-hooks.md
+++ b/docs/user-guide/freshness-hooks.md
@@ -59,7 +59,7 @@ set. Leave them in place when you remove freshness entries:
   session that `/sc:issue --claim` launched; every other session is ordinary and
   is never blocked. `launch-level-pre-push.sh` is copied too but is not
   registered here: the claim installs it as a git `pre-push` hook. Since 6.4.0
-  the guard (script version 6) and the pre-push hook (version 5) also refuse a
+  the guard (script version 6) and the pre-push hook (version 6) also refuse a
   governed session's push to `staging`, the release-candidate branch named in
   `.github/branch-roles.conf`; the protected branches are now `main`, `master`,
   `integration` and `staging`.


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:30:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1622
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1622
call codegraph only when index_state: fresh, never to widen scope
(Q2b: the hook is shell and is not indexed; dependents were read with Grep and Read.)
Delta diff from the previous reviewed tree (empty on the first review): Delta since the previous reviewed tree (the one fix pass): in CHANGELOG.md the heading of the new entry changed from "the launch-level pre-push hook closes six open review findings of PR 1610 (issue 1622)" to "the launch-level pre-push hook, changes for six open review findings of PR 1610 (issue 1622, refs only)", and the first words of the second bullet changed from "Five fixes" to "Five changes". Nothing else changed in the repository files; artifacts/t10-protocol-after-fix.log and artifacts/t10-lint-after-fix.log hold the quick re-run (410 passed; ruff all checks passed).

Context for the third acceptance bullet (the file limit): the output of `git diff --stat` for the whole run at the end of Task 10 (tracked files only), and the one untracked product file:

 CHANGELOG.md                                       |   8 +
 docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md |   2 +-
 docs/designs/sc-issue-launch-level-hook.md         |   2 +-
 docs/developer-guide/branch-protection.md          |   2 +-
 docs/developer-guide/release-pipeline.md           |   2 +-
 docs/user-guide/freshness-hooks.md                 |   2 +-
 plugins/superclaude/hooks/scripts/launch-level-pre-push.sh | 144 +++++-
 src/superclaude/hooks/scripts/launch-level-pre-push.sh | 144 +++++-
 src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py | 23 +-
 tests/cli/test_install_hooks.py                    |   4 +-
 tests/hooks/test_launch_level_pre_push.py          | 488 ++++++++++++++++++++-
 tests/hooks/test_launch_level_pre_push_records.py  |  75 +++-
 tests/skills/test_issue_l2_install.py              |  89 ++++
 13 files changed, 917 insertions(+), 68 deletions(-)
 untracked product file: tests/hooks/fixtures/launch-level-pre-push-v5.sh (the new v5 fixture)
 no path under .claude/ is changed or listed.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=CHANGELOG.md:7 anchor="Do not word any line as a fix of issue 1622 as a whole" chk=n,n,n,y family=changelog-overclaim fix=reword the heading so it does not say the six findings are closed first=A1 origin=new: the heading reads "closes six open review findings of PR 1610 (issue 1622)", which words the entry as a fix of the whole issue and contradicts line 9 and the residuals of line 12.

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
