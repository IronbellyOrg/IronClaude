70f490123e5b2b40a2dc25647a9fa2939cefef38
Review one task for spec compliance.

Task brief: ## Task 8: Exclude only the commits the push URL's remote reports for a new branch

Depends on: Task 7

In `src/superclaude/hooks/scripts/launch-level-pre-push.sh` read the hook's second argument (the URL git pushes to) into a new global at the top of the script, directly after the `L2_GIT=` line (the top-level `$2` is still the script argument there). Add `l2_remote_oids`, called by `l2_rule_changes` (line 473 onward) and `l2_candidates` (line 655 onward) before their new-branch walks, and it asks the remote once per push: it sets a done-marker global on its first call and returns at once on every later call, and both callers call it in the main shell, never inside a command substitution (a global set in a substitution is lost). It refuses with `L2-PATHS-UNKNOWN` when the URL is empty or starts with a dash; then (C2) runs `l2_git ls-remote --get-url -- "$url"` (no network call) with a status suffix and refuses with `L2-PATHS-UNKNOWN` when its status is not 0 or the printed address differs from "$url", because git applies `url.<other>.insteadOf` from `.git/config`, which a worker can write, so the lookup could read a fake repository while the push goes to the real one through `pushInsteadOf`; the same done-marker covers both calls, both are made in the main shell, and only the marker assignment must stay there (the printed address is captured by a status-suffixed substitution, which holds no marker); then runs `l2_git -c 'credential.https://github.com.helper=!/usr/bin/gh auth git-credential' ls-remote --refs -- "$url"` (C1: the option is on this one call only, a fixed path and a fixed host, because the hook's git runs with `GIT_CONFIG_NOSYSTEM=1` and the login helper is set only in the system git config) with a status suffix, refusing with the text `the remote's refs could not be read (ls-remote status <n>)` when the status is not 0 (use `l2_tick` first, as `l2_run` does); keeps each reported object id that matches 40 or 64 lowercase hex digits; asks `l2_run $'\n' cat-file --batch-check` which of them the clone holds as a commit or tag and drops the others (`git log ^<missing>` fails), and when no reported id is left skips that call so nothing is fed to it; and fills `L2_REMOTE_OIDS` with `^<oid>` entries. Replace `--not --remotes` at line 476 and line 656 by `"${L2_REMOTE_OIDS[@]}"`; the update walks (lines 470, 471 and 652) stay judged against their own remote id. Rewrite the header comment (lines 13 to 16) and the comment above `l2_candidates` (lines 642 to 645) to say that a new-branch push reads the remote's refs through git ls-remote and that the push URL argument is used for that; the arguments are still ignored for an update push. The header sentence "git is called ... with a cleared environment, and never over the network" must also say that on a new-branch push git may run `/usr/bin/gh` for the login on that one call (C1). The plan passes the push URL, not the remote name, as the hook's second argument in tests, which departs from the source sentence that says to pass the remote name: git hands the hook the remote name as the first argument and the URL as the second, and version 6 reads the second one. State in a comment above `l2_remote_oids` the two residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push (C1: github.com is no longer a residual), and the remote's ref count may exceed the argument or record caps.

Records tests (`tests/hooks/test_launch_level_pre_push_records.py`). Add a small helper that makes a bare repository in the test's temporary directory and returns its path. The test `test_option_named_remote_and_args_are_ignored` (line 326) keeps its three rows that are not new-branch records (ORDINARY, GOVERNED PROTECTED and UNKNOWN THREE), for all four argument tuples; rename it and its comment so they say that the arguments are ignored for updates. The GOVERNED `other` row streams a new branch (its record ends in the zero id), and every one of the four argument tuples leaves the second argument either starting with a dash (`-x`, `--no-verify`, `--delete`) or empty, which the new rule refuses; move that row to its own test `test_new_branch_record_reads_the_push_url_argument`, which expects `L2-PATHS-UNKNOWN` for the four dash-or-empty tuples (the empty tuple included, so the empty-URL half of the rule keeps a test) and the allowed outcome `(0, "", "")` when the second argument is the path of a real local bare repository from the helper. The old wording "arguments do not change an allowed push" does not hold for a new-branch record and is not kept. Two other tests of this file stream a new branch under a governed actor with the default URL `https://example.invalid/r.git` and expect `(0, "", "")`: `test_td1_actor_mapping[GOVERNED]` and `test_td4_final_line_without_newline`; they pass the path of a local bare repository from the helper as the second argument, so that no test ever resolves the default URL (a network lookup). Then run the whole hook test files (`tests/hooks/test_launch_level_pre_push.py`, `tests/hooks/test_launch_level_pre_push_probes.py`, `tests/hooks/test_launch_level_pre_push_records.py`) and give every other test that streams a new branch to the hook directly the same local bare repository path.

Main hook tests (`tests/hooks/test_launch_level_pre_push.py`; reference for the first four shapes: `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_f2_closure_probe.py`): `test_forged_tracking_ref_on_a_new_branch_is_refused` (`seed_rules`, `prepare_leak(repo, "plumbing")`, `git update-ref refs/remotes/origin/forge <leak>`, governed full-submit push of `feature`; expected `L2-IGNORED` for `.env` and no remote branch; on version 5 it is allowed), `test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs` (it uses `git_stub` and `calls_made` and also asserts that exactly one recorded call of `full_calls` carries `--refs`, so the lookup runs once per push although two walks need it; the `--get-url` call is a second recorded `ls-remote` subcommand, allowed exactly once and not counted as the lookup, C2), `test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_lacks` (a second clone pushes a branch `other` to the same bare remote; the first clone never fetches it), `test_unreachable_remote_refuses_with_a_clear_message` (a fake git made with `git_stub` exits 128 on `ls-remote`; expected `L2-PATHS-UNKNOWN` and the text above), `test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote` (the records-file `Hook` has no fake-git seam, so this test calls `git_stub(repo)`, runs `repo.hook` directly with the arguments `("origin", "-x")` and a new-branch record on standard input from `repo.work`, and asserts `"ls-remote" not in calls_made(calls)`), `test_new_branch_to_a_remote_without_refs_is_allowed` (runs `repo.hook` directly with the arguments `("origin", <path of a fresh empty bare repository>)` and a clean new-branch record; `ls-remote` prints nothing and the observed outcome is recorded; a clean branch is expected to be allowed) and `test_pushurl_differs_from_url_uses_the_push_url` (`remote.origin.url` points at a second bare repository that holds the leak commit, `remote.origin.pushurl` at the real remote; the leak is still refused because the lookup uses the push URL) and `test_ls_remote_call_carries_the_github_login_helper_option` (C1; it uses `git_stub` and `full_calls`/`split_call`, and asserts that the recorded `ls-remote` lookup call carries exactly the option `-c` `credential.https://github.com.helper=!/usr/bin/gh auth git-credential` among its options and that no other recorded git call carries any `credential.` option; the hook's own tests cannot log in to github.com, so the option is shown by the recorded call line, not by a live login, and the live observation of the coordinator, private repositories read with the option (rc 0) and refused without it, is the evidence behind the choice). Add `test_rewritten_push_url_is_refused` (C2: a second bare repository holds the leak commit, `url.<fake>.insteadOf=<the real remote address>` is written to `.git/config`, and the push reaches the real remote through `pushInsteadOf`; expected refusal `L2-PATHS-UNKNOWN`; failing-first, on version 5 the forged-ref shape is allowed). If git refuses to build that shape, record what was observed in `./artifacts/t8-insteadof-observed.md`, keep the address-equality check, and test it directly by running `repo.hook` with a URL for which git config rewrites the address and asserting refusal (C2). Add the control `test_unrewritten_push_url_passes_the_address_check` (C2): an unrewritten URL passes the equality check.

Acceptance criteria:
- T8.AC1: A governed push of a new branch that carries `.env`, with a forged `refs/remotes/origin/forge` ref present, is refused with `L2-IGNORED` after the change and was allowed before (failing-first logs `./artifacts/t8-before.log` and `./artifacts/t8-after.log`)
- T8.AC2: A clean new branch is allowed, also while the remote holds a commit the clone never fetched and also when the remote reports no refs; an `ls-remote` failure is refused with the clear text; a URL argument starting with a dash is refused with no `ls-remote` call recorded; a differing push URL is the one used; exactly one `ls-remote --refs` lookup is recorded per push (C2: the `--get-url` call is not counted as the lookup)
- T8.AC3: A push address that git config rewrites is refused with `L2-PATHS-UNKNOWN`, an unrewritten address passes, and at most one `--get-url` call and one `--refs` lookup are recorded per push (C2; `test_rewritten_push_url_is_refused`, or its direct fallback test with `./artifacts/t8-insteadof-observed.md`)
- T8.AC4: The recorded `ls-remote` lookup call carries the GitHub login helper option and no other recorded git call carries a `credential.` option (C1; `test_ls_remote_call_carries_the_github_login_helper_option`)
- T8.AC5: No `--not --remotes` remains on a command line of the hook (`grep -n -e '--not --remotes' src/superclaude/hooks/scripts/launch-level-pre-push.sh` prints only comment lines or nothing)
- T8.AC6: `tests/hooks/test_launch_level_pre_push.py`, `tests/hooks/test_launch_level_pre_push_probes.py` and `tests/hooks/test_launch_level_pre_push_records.py` pass except for the digest, mirror and version-pin tests that Task 9 repairs, and `test_option_named_remote_and_args_are_ignored` passes for its three update rows; the existing controls `test_allowed_new_branch`, `test_allowed_new_branch_no_remote_refs_clean`, `test_refused_forged_tracking_ref_on_update` and `test_publication_contract` still pass
- T8.AC7: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760
Global constraints: - Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused. Because the two sides are edited in different tasks, a test that needs both sides to agree is run only after the later of the two tasks (Task 2 changes the hook, Task 3 the Python side).
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`. A task that runs a second command after its edit gives that output its own file name; no log is overwritten. Where a task says a before-log is not a failing-first proof, it says why.
- Carry into the CHANGELOG sentence of Task 10, and tell the coordinator for the pull request text, the F2 residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the argument or record caps, and the hook header's promise changes on purpose for a new-branch push (a network read, and a login helper run on that call; C1). The pull request names issue 1622 once and says Refs, not Fixes, and no hook is installed by this plan; both are coordinator submit steps, not tasks.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.
Start sha: 70f490123e5b2b40a2dc25647a9fa2939cefef38
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-after-fix.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-after-fix.log
new file mode 100644
index 000000000..32eabc3de
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-after-fix.log
@@ -0,0 +1,21 @@
+# after the fix pass of F1.1 (here-string replaced by a process substitution): the Task 8 tests and the records file
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 438 items / 396 deselected / 42 selected
+
+tests/hooks/test_launch_level_pre_push.py ................               [ 38%]
+tests/hooks/test_launch_level_pre_push_records.py ...................... [ 90%]
+....                                                                     [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================ 42 passed, 396 deselected, 1 warning in 22.98s ================
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-after.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-after.log
new file mode 100644
index 000000000..8e69c9240
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-after.log
@@ -0,0 +1,38 @@
+# hook edited (Task 8); the three hook test files in full; the version, digest and mirror tests of Task 9 may still fail
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 458 items
+
+tests/hooks/test_launch_level_pre_push.py .............................. [  6%]
+........................................................................ [ 22%]
+........................................................................ [ 37%]
+.s.................................................................F.... [ 53%]
+........................................................................ [ 69%]
+.......................................................................x [ 85%]
+..................                                                       [ 89%]
+tests/hooks/test_launch_level_pre_push_probes.py ....................    [ 93%]
+tests/hooks/test_launch_level_pre_push_records.py ...................... [ 98%]
+........                                                                 [100%]
+
+=================================== FAILURES ===================================
+________________ test_t23_hook_sha256_pinned_with_version_line _________________
+tests/hooks/test_launch_level_pre_push.py:1117: in test_t23_hook_sha256_pinned_with_version_line
+    assert hashlib.sha256(HOOK.read_bytes()).hexdigest() == sha
+E   AssertionError: assert '01a60de793c7...fcff2f4ff7131' == '226a36679178...06b308bf83337'
+E     
+E     - 226a366791780be081d52a5431fad69c62a3e5039529b44e4d606b308bf83337
+E     + 01a60de793c7f7368d08bd80697209fd546c7938a073989e7e5fcff2f4ff7131
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+XFAIL tests/hooks/test_launch_level_pre_push.py::test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual - stated residual: a marker that exists only inside one git call is seen by no recheck point
+== 1 failed, 455 passed, 1 skipped, 1 xfailed, 1 warning in 624.43s (0:10:24) ==
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-before.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-before.log
new file mode 100644
index 000000000..19eeab941
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-before.log
@@ -0,0 +1,129 @@
+# the final Task 8 tests against the hook as it stood at the start of Task 8 (Tasks 2 to 7 in, no remote lookup); the hook file was restored byte for byte after the run
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 408 items / 394 deselected / 14 selected
+
+tests/hooks/test_launch_level_pre_push.py FF.FFFFFFF.FFF                 [100%]
+
+=================================== FAILURES ===================================
+_____________ test_forged_tracking_ref_on_a_new_branch_is_refused ______________
+tests/hooks/test_launch_level_pre_push.py:3546: in test_forged_tracking_ref_on_a_new_branch_is_refused
+    ignored(r, ".env")
+tests/hooks/test_launch_level_pre_push.py:1503: in ignored
+    assert r.rc == 1 and line in r.err.splitlines(), (r.rc, r.err)
+E   AssertionError: (0, 'To /tmp/pytest-of-coder/pytest-2647/test_forged_tracking_ref_on_a_0/r/remote.git
+E      * [new branch]      feature -> feature
+E     ')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x70c00d3be8d0>.rc
+_____ test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs ______
+tests/hooks/test_launch_level_pre_push.py:3559: in test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs
+    assert len(refs) == 1 and len(get_url) == 1, full_calls(calls)
+E   AssertionError: [['-c', 'core.fsmonitor=false', '-c', 'log.showRoot=true', '-c', 'log.showSignature=false', ...], ['-c', 'core.fsmonit...ure=false', ...], ['-c', 'core.fsmonitor=false', '-c', 'log.showRoot=true', '-c', 'log.showSignature=false', ...], ...]
+E   assert (0 == 1)
+E    +  where 0 = len([])
+_________ test_unreachable_remote_refuses_with_a_clear_message[--refs] _________
+tests/hooks/test_launch_level_pre_push.py:3593: in test_unreachable_remote_refuses_with_a_clear_message
+    paths_unknown(r, "the remote's refs could not be read (ls-remote status 128)")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, 'To /tmp/pytest-of-coder/pytest-2647/test_unreachable_remote_refuse0/r/remote.git
+E      * [new branch]      feature -> feature
+E     ')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x70c00d533f10>.rc
+_______ test_unreachable_remote_refuses_with_a_clear_message[--get-url] ________
+tests/hooks/test_launch_level_pre_push.py:3593: in test_unreachable_remote_refuses_with_a_clear_message
+    paths_unknown(r, "the remote's refs could not be read (ls-remote status 128)")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, 'To /tmp/pytest-of-coder/pytest-2647/test_unreachable_remote_refuse1/r/remote.git
+E      * [new branch]      feature -> feature
+E     ')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x70c00d7eb210>.rc
+_ test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[-x] _
+tests/hooks/test_launch_level_pre_push.py:3603: in test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote
+    paths_unknown(r, "the push address is empty or starts with a dash")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, '')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x70c00d98fed0>.rc
+_ test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[--no-verify] _
+tests/hooks/test_launch_level_pre_push.py:3603: in test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote
+    paths_unknown(r, "the push address is empty or starts with a dash")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, '')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x70c00dcf4fd0>.rc
+_ test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[] _
+tests/hooks/test_launch_level_pre_push.py:3603: in test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote
+    paths_unknown(r, "the push address is empty or starts with a dash")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, '')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x70c00d09b250>.rc
+___ test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote ___
+tests/hooks/test_launch_level_pre_push.py:3612: in test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote
+    paths_unknown(r, "the push address is empty or starts with a dash")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, '')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x70c00d02a3d0>.rc
+_____________ test_new_branch_to_a_remote_without_refs_is_allowed ______________
+tests/hooks/test_launch_level_pre_push.py:3628: in test_new_branch_to_a_remote_without_refs_is_allowed
+    assert len(refs) == 1
+E   assert 0 == 1
+E    +  where 0 = len([])
+__________ test_ls_remote_call_carries_the_github_login_helper_option __________
+tests/hooks/test_launch_level_pre_push.py:3661: in test_ls_remote_call_carries_the_github_login_helper_option
+    assert len(refs) == 1
+E   assert 0 == 1
+E    +  where 0 = len([])
+______________________ test_rewritten_push_url_is_refused ______________________
+tests/hooks/test_launch_level_pre_push.py:3685: in test_rewritten_push_url_is_refused
+    paths_unknown(r, "the push address is rewritten by the git configuration")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (1, "launch-level pre-push: L2-IGNORED: a governed launch session may not push .env, which the ignore rules match and ...nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-2647/test_rewritten_push_url_is_ref0/r/remote.git'
+E     ")
+E   assert (1 == 1 and 0 == 1)
+E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x70c00d627450>.rc
+E    +  and   0 = len([])
+______________ test_unrewritten_push_url_passes_the_address_check ______________
+tests/hooks/test_launch_level_pre_push.py:3697: in test_unrewritten_push_url_passes_the_address_check
+    assert len(get_url) == 1 and get_url[0][-1] == str(repo.remote), get_url
+E   AssertionError: []
+E   assert (0 == 1)
+E    +  where 0 = len([])
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+  /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.py:93: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1622
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/hooks/test_launch_level_pre_push.py::test_forged_tracking_ref_on_a_new_branch_is_refused
+FAILED tests/hooks/test_launch_level_pre_push.py::test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs
+FAILED tests/hooks/test_launch_level_pre_push.py::test_unreachable_remote_refuses_with_a_clear_message[--refs]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_unreachable_remote_refuses_with_a_clear_message[--get-url]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[-x]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[--no-verify]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote[]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote
+FAILED tests/hooks/test_launch_level_pre_push.py::test_new_branch_to_a_remote_without_refs_is_allowed
+FAILED tests/hooks/test_launch_level_pre_push.py::test_ls_remote_call_carries_the_github_login_helper_option
+FAILED tests/hooks/test_launch_level_pre_push.py::test_rewritten_push_url_is_refused
+FAILED tests/hooks/test_launch_level_pre_push.py::test_unrewritten_push_url_passes_the_address_check
+=========== 12 failed, 2 passed, 394 deselected, 1 warning in 23.05s ===========
+
+rc=1
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-c2-before.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-c2-before.log
new file mode 100644
index 000000000..1a94e392f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t8-c2-before.log
@@ -0,0 +1,41 @@
+# the final C2 tests against the current hook with only the --get-url address check taken out (lookup and login helper kept); the hook file was restored byte for byte after the run
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 408 items / 406 deselected / 2 selected
+
+tests/hooks/test_launch_level_pre_push.py FF                             [100%]
+
+=================================== FAILURES ===================================
+______________________ test_rewritten_push_url_is_refused ______________________
+tests/hooks/test_launch_level_pre_push.py:3685: in test_rewritten_push_url_is_refused
+    paths_unknown(r, "the push address is rewritten by the git configuration")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, 'To /tmp/pytest-of-coder/pytest-2648/test_rewritten_push_url_is_ref0/r/remote.git
+E      * [new branch]      feature -> feature
+E     ')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x78bcad72a610>.rc
+______________ test_unrewritten_push_url_passes_the_address_check ______________
+tests/hooks/test_launch_level_pre_push.py:3697: in test_unrewritten_push_url_passes_the_address_check
+    assert len(get_url) == 1 and get_url[0][-1] == str(repo.remote), get_url
+E   AssertionError: []
+E   assert (0 == 1)
+E    +  where 0 = len([])
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+  /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.py:93: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1622
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/hooks/test_launch_level_pre_push.py::test_rewritten_push_url_is_refused
+FAILED tests/hooks/test_launch_level_pre_push.py::test_unrewritten_push_url_passes_the_address_check
+================= 2 failed, 406 deselected, 1 warning in 3.89s =================
+
+rc=1
diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index 862194d6f..b1fc1dd35 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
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
@@ -309,6 +313,8 @@ L2_COMMON=   # the common git directory, set by l2_grafts and read by l2_shallow
 L2_XID_SET=  # set by the first l2_exclude_state of a push (its own marker for the identity record)
 L2_XID_A=    # identity of .git/info/exclude at that first call
 L2_XID_B=    # identity of the global excludes file at that first call
+L2_REMOTE_DONE=   # set by the first l2_remote_oids of a push: the remote is asked once per push
+L2_REMOTE_OIDS=() # "^<oid>" for every commit or tag the push remote reports and this clone holds
 
 # Refuse at once when the 30-second total is spent.
 l2_tick() {
@@ -476,6 +482,54 @@ l2_rule_scan() {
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
@@ -494,7 +548,8 @@ l2_rule_changes() {
     (( ${#L2_NEW_LOCAL[@]} > 0 )) || return 0
     # --full-history: with a pathspec, git's default simplification follows one parent of a merge that
     # is the same as it and never lists the commits of the other side.
-    l2_run '' log --full-history --name-only -z --no-renames --format= -c "${L2_NEW_LOCAL[@]}" --not --remotes -- ':(glob)**/.gitignore'
+    l2_remote_oids
+    l2_run '' log --full-history --name-only -z --no-renames --format= -c "${L2_NEW_LOCAL[@]}" "${L2_REMOTE_OIDS[@]}" -- ':(glob)**/.gitignore'
     for rec in "${L2_OUT[@]}"; do
         [[ -z $rec ]] || l2_refuse IGNORE-RULES 'a commit of the new branch changes a rule file'
     done
@@ -692,8 +747,9 @@ l2_cand_add() {
 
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
@@ -704,7 +760,8 @@ l2_candidates() {
         l2_cand_add
     fi
     if (( ${#L2_NEW_LOCAL[@]} > 0 )); then
-        l2_run '' "${flags[@]}" "${L2_NEW_LOCAL[@]}" --not --remotes --
+        l2_remote_oids
+        l2_run '' "${flags[@]}" "${L2_NEW_LOCAL[@]}" "${L2_REMOTE_OIDS[@]}" --
         l2_cand_add
     fi
 }
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 92134441d..581724023 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -3493,3 +3493,205 @@ def test_unchanged_exclude_files_leave_a_clean_push_allowed(repo):
     (r,) = governed_full_submit(repo, [push("feature")])
     allowed(r)
     assert repo.remote_ref("feature") == second
+
+
+# --- issue 1622 (PR 1610 finding F2): a new branch is judged against the remote's own refs ------
+# The hook used `--not --remotes`, so a forged refs/remotes ref hid a leak commit. It now asks the
+# push URL (the hook's second argument) for its refs with `git ls-remote` and excludes only the
+# commits that the remote itself reports. The hook's tests pass a local bare repository, never a
+# network address.
+LOGIN_HELPER = "credential.https://github.com.helper=!/usr/bin/gh auth git-credential"
+ZERO = "0" * 40
+
+
+def new_branch_leak(repo):
+    """Seed the rules and return the leak commit (adds .env) on ``feature``, a new branch."""
+    seed_rules(repo)
+    repo.git("checkout", "-q", "feature")
+    return prepare_leak(repo, "plumbing")
+
+
+def new_branch_clean(repo):
+    seed_rules(repo)
+    repo.git("checkout", "-q", "feature")
+    return commit_file(repo, "plain.txt")
+
+
+def lookup_calls(calls):
+    """(the ``ls-remote --refs`` calls, the ``ls-remote --get-url`` calls), as argument lists."""
+    rows = [c for c in full_calls(calls) if split_call(c)[1] == "ls-remote"]
+    return (
+        [c for c in rows if "--refs" in c],
+        [c for c in rows if "--get-url" in c],
+    )
+
+
+def run_hook_directly(repo, oid, *args):
+    """Pipe one new-branch record of ``feature`` into the installed hook as the governed actor.
+
+    The hook sees the arguments git would give it (``origin``, then the push URL), so a test can
+    pass an address that no real push would carry.
+    """
+    record = f"refs/heads/feature {oid} refs/heads/feature {ZERO}\n"
+    command = f"printf '%s' {q(record)} | {q(repo.hook)} {shlex.join(args)}"
+    (r,) = governed_full_submit(repo, [command])
+    return r
+
+
+@needs_seam
+def test_forged_tracking_ref_on_a_new_branch_is_refused(repo):
+    leak = new_branch_leak(repo)
+    repo.git("update-ref", "refs/remotes/origin/forge", leak)  # a forged remote-tracking ref
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ".env")
+    assert repo.remote_ref("feature") is None
+
+
+@needs_seam
+def test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs(repo):
+    new = new_branch_clean(repo)
+    calls = git_stub(repo)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+    refs, get_url = lookup_calls(calls)
+    # the lookup runs once per push although two walks need it; --get-url is not the lookup
+    assert len(refs) == 1 and len(get_url) == 1, full_calls(calls)
+
+
+@needs_seam
+def test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_lacks(repo):
+    seed_rules(repo)
+    other = repo.tmp / "clone2"
+    repo.g("clone", "-q", repo.remote, other)
+    repo.g("-C", other, "config", "user.name", "L2 fixture")
+    repo.g("-C", other, "config", "user.email", "fixture@example.invalid")
+    (other / "elsewhere.txt").write_text("e\n")
+    repo.g("-C", other, "add", "elsewhere.txt")
+    repo.g("-C", other, "commit", "-q", "-m", "elsewhere")
+    repo.g("-C", other, "push", "-q", "origin", "HEAD:refs/heads/other")
+    lacking = repo.bare("rev-parse", "refs/heads/other")
+    assert not repo.git("cat-file", "-t", lacking, check=False)  # this clone never fetched it
+    repo.git("checkout", "-q", "feature")
+    new = commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+@needs_seam
+@pytest.mark.parametrize("failing", ["--refs", "--get-url"])
+def test_unreachable_remote_refuses_with_a_clear_message(repo, failing):
+    # The stub fails only the named ls-remote call; a failed address check and a failed lookup use
+    # the same status wording.
+    new_branch_clean(repo)
+    git_stub(
+        repo,
+        f"if [[ $sub == ls-remote && \" $* \" == *' {failing} '* ]]; then exit 128; fi\n",
+    )
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "the remote's refs could not be read (ls-remote status 128)")
+    assert repo.remote_ref("feature") is None
+
+
+@needs_seam
+@pytest.mark.parametrize("url", ["-x", "--no-verify", ""])
+def test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote(repo, url):
+    oid = new_branch_clean(repo)
+    calls = git_stub(repo)
+    r = run_hook_directly(repo, oid, "origin", url)
+    paths_unknown(r, "the push address is empty or starts with a dash")
+    assert "ls-remote" not in calls_made(calls)
+
+
+@needs_seam
+def test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote(repo):
+    oid = new_branch_clean(repo)
+    calls = git_stub(repo)
+    r = run_hook_directly(repo, oid, "origin")
+    paths_unknown(r, "the push address is empty or starts with a dash")
+    assert "ls-remote" not in calls_made(calls)
+
+
+@needs_seam
+def test_new_branch_to_a_remote_without_refs_is_allowed(repo):
+    # A remote that reports no refs excludes nothing, so the whole history of the new branch is
+    # judged; this history holds no rule file (no seed_rules), so a clean branch is allowed.
+    repo.git("checkout", "-q", "feature")
+    oid = commit_file(repo, "plain.txt")
+    empty = repo.tmp / "empty.git"
+    repo.g("init", "-q", "--bare", empty)
+    calls = git_stub(repo)
+    r = run_hook_directly(repo, oid, "origin", str(empty))
+    allowed(r)
+    refs, _ = lookup_calls(calls)
+    assert len(refs) == 1
+    # an empty list of remote ids is never fed to cat-file --batch-check: its only call is the
+    # one that checks the pushed objects (l2_objects), not a second one for the remote ids
+    assert calls_made(calls).count("cat-file") == 1, calls_made(calls)
+
+
+@needs_seam
+def test_pushurl_differs_from_url_uses_the_push_url(repo):
+    # remote.origin.url names a second repository that holds the leak; the push goes to the real
+    # remote through pushurl, and the hook is given that address, so the leak is still refused.
+    leak = new_branch_leak(repo)
+    fake = repo.tmp / "fake.git"
+    repo.g("init", "-q", "--bare", fake)
+    repo.git("push", "-q", str(fake), f"{leak}:refs/heads/leak")
+    repo.git("config", "remote.origin.pushurl", str(repo.remote))
+    repo.git("config", "remote.origin.url", str(fake))
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ".env")
+    assert repo.remote_ref("feature") is None
+
+
+@needs_seam
+def test_ls_remote_call_carries_the_github_login_helper_option(repo):
+    # The hook's git runs with GIT_CONFIG_NOSYSTEM=1 and the login helper is set only in the system
+    # git config, so the lookup call alone carries it. A live login cannot be tried in these tests: the
+    # recorded call line is the evidence, and the coordinator's own observation (private repositories
+    # read with the option, refused without it) is the reason for the choice.
+    new_branch_clean(repo)
+    calls = git_stub(repo)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    rows = full_calls(calls)
+    refs = [c for c in rows if split_call(c)[1] == "ls-remote" and "--refs" in c]
+    assert len(refs) == 1
+    options = split_call(refs[0])[0]
+    assert any(
+        options[i] == "-c" and options[i + 1] == LOGIN_HELPER for i in range(len(options) - 1)
+    ), options
+    for row in rows:
+        if row is refs[0]:
+            continue
+        assert not any(a.startswith("credential.") for a in row), row
+
+
+@needs_seam
+def test_rewritten_push_url_is_refused(repo):
+    # git applies url.<base>.insteadOf (from .git/config, which a worker can write) to the address a
+    # lookup is given, and not to an address that pushInsteadOf made. So the lookup could read a
+    # repository that holds the leak while the push goes to the real remote.
+    leak = new_branch_leak(repo)
+    fake = repo.tmp / "fake.git"
+    repo.g("init", "-q", "--bare", fake)
+    repo.git("push", "-q", str(fake), f"{leak}:refs/heads/leak")
+    real = str(repo.remote)
+    repo.git("config", f"url.{fake}.insteadOf", real)
+    repo.git("config", f"url.{real}.pushInsteadOf", real)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "the push address is rewritten by the git configuration")
+    assert repo.remote_ref("feature") is None
+
+
+@needs_seam
+def test_unrewritten_push_url_passes_the_address_check(repo):
+    new = new_branch_clean(repo)
+    calls = git_stub(repo)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+    _, get_url = lookup_calls(calls)
+    assert len(get_url) == 1 and get_url[0][-1] == str(repo.remote), get_url
diff --git a/tests/hooks/test_launch_level_pre_push_records.py b/tests/hooks/test_launch_level_pre_push_records.py
index 2028e7cd7..8146de4f0 100644
--- a/tests/hooks/test_launch_level_pre_push_records.py
+++ b/tests/hooks/test_launch_level_pre_push_records.py
@@ -150,6 +150,23 @@ class Hook:
         baseline.chmod(0o644)
         return f"refs/heads/feature {oid} refs/heads/feature {Z}\n", repo
 
+    def bare_remote(self):
+        """Issue 1622: a real, empty bare repository, as the push URL of a new-branch stream.
+
+        A governed push of a new branch asks the push URL (the hook's second argument) for its
+        refs with git ls-remote, so a test that streams one passes this path instead of the
+        default address of ``run``, which no test may resolve (it is a network name).
+        """
+        path = self.tmp / "remote.git"
+        if not path.exists():
+            subprocess.run(
+                ["/usr/bin/git", "init", "-q", "--bare", str(path)],
+                check=True,
+                capture_output=True,
+                env={"PATH": os.environ["PATH"], "GIT_CONFIG_GLOBAL": "/dev/null"},
+            )
+        return str(path)
+
 
 @pytest.fixture
 def hook(tmp_path):
@@ -210,8 +227,11 @@ def test_td1_actor_mapping(hook, line, expected):
     # Issue 1169 (t1-baseline.md, test_td1_actor_mapping row GOVERNED): a governed push now
     # runs the path stage, which refuses the synthetic id A with L2-PATHS-UNKNOWN. The push of
     # a real commit to a non-protected ref is still allowed for every actor.
+    # Issue 1622: that stream is a new branch, so its push URL (the second argument) is asked for
+    # its refs; the path of a local bare repository stands in for the default network address.
     records, repo = hook.real_other()
-    assert outcome(hook.run(records, cwd=repo)) == (0, "", "")
+    args = ("origin", hook.bare_remote())
+    assert outcome(hook.run(records, args, cwd=repo)) == (0, "", "")
 
 
 @pytest.mark.parametrize("line", [UNKNOWN, '{"status":"ordinary"}\n', ORDINARY * 2, ""])
@@ -277,8 +297,10 @@ def test_td4_final_line_without_newline(hook):
     # Issue 1169 (t1-baseline.md, test_td4_final_line_without_newline row): the governed push
     # of the synthetic id A now meets the path stage and is refused L2-PATHS-UNKNOWN, so the
     # unterminated final line is parsed here from a real commit, which is allowed.
+    # Issue 1622: a new-branch stream, so the second argument is the push URL (a local bare repository).
     records, repo = hook.real_other()
-    assert outcome(hook.run(records.rstrip("\n"), cwd=repo)) == (0, "", "")
+    args = ("origin", hook.bare_remote())
+    assert outcome(hook.run(records.rstrip("\n"), args, cwd=repo)) == (0, "", "")
     last = THREE.rstrip("\n")
     expected = (2, "", malformed(2, "fewer than three spaces"))
     assert outcome(hook.run(OTHER + last)) == expected
@@ -318,21 +340,38 @@ def test_td5_hook_writes_no_file(hook):
         assert listing(hook.tmp) == before
 
 
-# --- FR-009/FR-010: arguments are ignored, including option-like names ---------
-@pytest.mark.parametrize(
-    "args",
-    [("--force", "-x"), ("-o", "--no-verify"), ("--", "--delete"), ()],
-)
-def test_option_named_remote_and_args_are_ignored(hook, args):
-    # Issue 1169 (t1-baseline.md, row (GOVERNED, OTHER)): a governed push now runs the path
-    # stage, which refuses the synthetic id A with L2-PATHS-UNKNOWN; the row uses a real
-    # commit, so it still shows that the arguments do not change an allowed push.
-    other, repo = hook.real_other()
-    for actor, records, expected, cwd in [
-        (ORDINARY, PROTECTED, (0, "", ""), None),
-        (GOVERNED, PROTECTED, (1, "", refused_governed("refs/heads/main")), None),
-        (GOVERNED, other, (0, "", ""), repo),
-        (UNKNOWN, THREE, (2, "", malformed(1, "fewer than three spaces")), None),
+# --- FR-009/FR-010: arguments are ignored for updates, including option-like names ---------
+URL_ARGS = [("--force", "-x"), ("-o", "--no-verify"), ("--", "--delete"), ()]
+
+
+@pytest.mark.parametrize("args", URL_ARGS)
+def test_option_named_remote_and_args_are_ignored_for_updates(hook, args):
+    # Issue 1622: the arguments are ignored for every record but a new branch, whose second argument
+    # is the push URL (the test below). The rows here are not new-branch records: a push to a
+    # protected ref, a malformed stream, and an ordinary actor.
+    for actor, records, expected in [
+        (ORDINARY, PROTECTED, (0, "", "")),
+        (GOVERNED, PROTECTED, (1, "", refused_governed("refs/heads/main"))),
+        (UNKNOWN, THREE, (2, "", malformed(1, "fewer than three spaces"))),
     ]:
         hook.actor(actor)
-        assert outcome(hook.run(records, args, cwd=cwd)) == expected
+        assert outcome(hook.run(records, args)) == expected
+
+
+def test_new_branch_record_reads_the_push_url_argument(hook):
+    # A new-branch record no longer ignores its arguments: the second one is the push URL. An empty
+    # one or one that starts with a dash is refused for every one of the four argument tuples above
+    # (the empty tuple included); a real local bare repository is allowed. (Issue 1169 row
+    # (GOVERNED, OTHER): this was the third row of the old test; the stream is a real commit.)
+    other, repo = hook.real_other()
+    hook.actor(GOVERNED)
+    why = "the push address is empty or starts with a dash"
+    refused = (
+        1,
+        "",
+        f"{P} L2-PATHS-UNKNOWN: could not list the pushed paths ({why}); the whole push was "
+        "refused. A person reviews and pushes.\n",
+    )
+    for args in URL_ARGS:
+        assert outcome(hook.run(other, args, cwd=repo)) == refused, args
+    assert outcome(hook.run(other, ("origin", hook.bare_remote()), cwd=repo)) == (0, "", "")


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:30:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1622
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1622
call codegraph only when index_state: fresh, never to widen scope
(Q2b: the hook is shell and is not indexed; dependents were read with Grep and Read.)
Delta diff from the previous reviewed tree (empty on the first review): Delta since the previous reviewed tree (the one fix pass): in src/superclaude/hooks/scripts/launch-level-pre-push.sh, l2_remote_oids, the line `    done <<<"$out"` became `    done < <(printf '%s\n' "$out")`. Nothing else changed in the repository files; the new log artifacts/t8-after-fix.log holds the re-run (42 passed).

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/launch-level-pre-push.sh:523 anchor="The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written" chk=n,n,n,y family=hook-writes-no-file fix=replace done <<<"$out" with done < <(printf '%s\n' "$out") first=A1 origin=new: l2_remote_oids reads the ls-remote output with a here-string, which bash may back with a temporary file once the text is larger than its pipe size; the header says no file is written.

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
