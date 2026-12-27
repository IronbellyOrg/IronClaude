argv: git diff 2e8e3d343ed843771d7e73d355611ca6c65a3737 -- tests/hooks/test_launch_level_pre_push.py
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=328 of=328 truncated=no
raw: .dev/evidence/TASK-WF-part09Source-20261227-005639/t2-diff-20261227T012430Z-5d40e530.log sha256=5d40e530bd70400bc26d8fed9bbd6d52b7e242d5e18755ed936020fc9f501d09 bytes=14396 lines=328 redactions=0
@@ raw 1-328 sha256=5d40e530bd70400bc26d8fed9bbd6d52b7e242d5e18755ed936020fc9f501d09
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index fa35a89f4d..ede8c0da59 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -1358,13 +1358,6 @@ V4_HOOK_SHA256 = "dc0af04aaee329fc9d563344da619c2f2ef015083ca4fdfcd1f2dab987b9c0
 # The unedited version 5 hook, vendored before the version 6 edit (issue 1622).
 V5_HOOK = Path(__file__).parent / "fixtures/launch-level-pre-push-v5.sh"
 V5_HOOK_SHA256 = "226a366791780be081d52a5431fad69c62a3e5039529b44e4d606b308bf83337"
-HOOK_HAS_SEAM = any(
-    line.startswith("L2_GIT=") for line in HOOK.read_text().splitlines()
-)
-needs_seam = pytest.mark.skipif(
-    not HOOK_HAS_SEAM,
-    reason="the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it",
-)
 
 
 def seed_rules(repo):
@@ -1473,7 +1466,6 @@ def install_fake_git(repo, fake):
 SECONDS_STEP = "env SECONDS=-100000 " + push("feature")
 
 
-@needs_seam
 def test_budget_resets_imported_seconds(repo):
     # The push runs with SECONDS=-100000 exported (bash imports it, probe 14). The stage
     # resets the counter, so four slow calls (29.2 s in all) leave under 2 s of the 30 and
@@ -1527,10 +1519,6 @@ def test_prepare_leak_puts_the_ignored_file_in_a_commit(repo, shape):
     assert repo.remote_ref("feature") is None
 
 
-@pytest.mark.skipif(
-    not HOOK_HAS_SEAM,
-    reason="the hook has no L2_GIT= line until Task 10 (version 5) adds it",
-)
 def test_install_fake_git_replaces_only_the_seam_line(repo):
     before = repo.hook.read_text().split("\n")
     install_fake_git(repo, "/tmp/fake-git")
@@ -1542,6 +1530,20 @@ def test_install_fake_git_replaces_only_the_seam_line(repo):
     assert repo.hook.stat().st_mode & 0o777 == 0o755
 
 
+def test_install_fake_git_fails_loudly_without_the_seam_line(repo):
+    # A hook that lost its L2_GIT= line must fail the tests that stub git, not skip them.
+    kept = [
+        line
+        for line in repo.hook.read_text().split("\n")
+        if not line.startswith("L2_GIT=")
+    ]
+    staged = repo.hook.with_name(".pre-push.noseam")
+    staged.write_text("\n".join(kept))
+    os.replace(staged, repo.hook)  # by rename, as install_fake_git does
+    with pytest.raises(AssertionError, match="expected one L2_GIT= line, found 0"):
+        install_fake_git(repo, "/tmp/fake-git")
+
+
 # --- issue 1169: end-to-end leak tests (written before the version 5 stage) -----------
 def ignored(r, path):
     line = (
@@ -1799,10 +1801,6 @@ def test_allowed_merge_integration_added_rule_line(repo):
     assert repo.remote_ref("feature") == new
 
 
-@pytest.mark.skipif(
-    not HOOK_HAS_SEAM,
-    reason="the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it",
-)
 def test_allowed_ordinary_actor_no_git(repo):
     # An ordinary actor pushing a leak is not governed: the hook never runs git.
     leak = prepare_leak(repo, "plumbing")
@@ -1972,13 +1970,12 @@ def test_order_protected_beats_ignored(repo):
     # A protected target is decided first: the code is L2-PROTECTED, never L2-IGNORED.
     leak = prepare_leak(repo, "plumbing")
     assert_in_commit(repo, leak, ".env")
-    marker = fake_git(repo) if HOOK_HAS_SEAM else None
+    marker = fake_git(repo)
     (r,) = governed_full_submit(repo, [push("feature:main")])
     protected(r, "refs/heads/main")
     assert "L2-IGNORED" not in r.err
     assert repo.remote_ref("main") == repo.rules_oid
-    if marker is not None:
-        assert not marker.exists()  # an earlier refusal runs no git at all
+    assert not marker.exists()  # an earlier refusal runs no git at all
 
 
 # --- issue 1169: rule-trust tests (stages P2, P3, P4; written before version 5) ----------
@@ -2623,7 +2620,6 @@ def list_stub(repo, total):
 
 
 # --- runner: git missing, hung, failing, failing after output, output over the cap -----
-@needs_seam
 def test_pathcheck_git_missing(repo):
     # The hook's git is not there: the timeout wrapper exits 127, which is a refusal.
     update_leak(repo)
@@ -2632,7 +2628,6 @@ def test_pathcheck_git_missing(repo):
     paths_unknown(r, "git missing")
 
 
-@needs_seam
 def test_pathcheck_git_timeout(repo):
     # A git that hangs is cut off at the 10-second per-call cap (the test takes ~10 s).
     update_leak(repo)
@@ -2641,7 +2636,6 @@ def test_pathcheck_git_timeout(repo):
     paths_unknown(r, "git timed out")
 
 
-@needs_seam
 def test_pathcheck_git_exit_128(repo):
     # A git that dies with status 128 (fatal) is a refusal, not an empty answer.
     update_leak(repo)
@@ -2650,7 +2644,6 @@ def test_pathcheck_git_exit_128(repo):
     paths_unknown(r, "git failed")
 
 
-@needs_seam
 def test_pathcheck_log_fails_after_output(repo):
     # `log` prints part of a list (a harmless path, not the leak) and then fails: the
     # half-written list must refuse. Read as "nothing ignored" the push would publish .env.
@@ -2667,7 +2660,6 @@ def test_pathcheck_log_fails_after_output(repo):
     assert repo.remote_ref("feature") != repo.git("rev-parse", "feature")
 
 
-@needs_seam
 def test_pathcheck_output_over_cap(repo):
     # A list far over the cap refuses with no partial verdict: the leak is the last path,
     # past any cut-off, so a stage that judged the first part would let the push through.
@@ -2678,7 +2670,6 @@ def test_pathcheck_output_over_cap(repo):
     assert "log" in calls_made(calls) and "check-ignore" not in calls_made(calls)
 
 
-@needs_seam
 def test_pathcheck_raw_output_over_cap(repo):
     # PR 1610 finding: git's raw output was kept whole before any cap applied. 5 MiB of one
     # repeated path (a candidate list of one entry once de-duplicated) now refuses while the
@@ -2698,7 +2689,6 @@ def test_pathcheck_raw_output_over_cap(repo):
     assert "check-ignore" not in calls_made(calls)
 
 
-@needs_seam
 def test_pathcheck_record_count_over_cap(repo):
     # PR 1610 finding: every record is its own array element, which costs far more than its bytes,
     # so 300000 one-byte paths (under the byte cap) must refuse too; the leak is the last record.
@@ -2716,7 +2706,6 @@ def test_pathcheck_record_count_over_cap(repo):
     assert "check-ignore" not in calls_made(calls)
 
 
-@needs_seam
 def test_pathcheck_one_endless_record_is_cut_off(repo):
     # PR 1610 finding: one record with no delimiter was read whole before its size was checked.
     # A git that prints one endless record now refuses at the byte cap, not at the 10-second timeout.
@@ -2734,7 +2723,6 @@ def test_pathcheck_one_endless_record_is_cut_off(repo):
     assert time.monotonic() - started < 8
 
 
-@needs_seam
 def test_rule_patch_line_over_cap(repo):
     # The same bound for the rule patch scan: a 2 MiB line with no newline refuses, it is not
     # cut and read on as new lines.
@@ -2750,7 +2738,6 @@ def test_rule_patch_line_over_cap(repo):
     paths_unknown(r, "output too large")
 
 
-@needs_seam
 def test_rule_file_swapped_while_git_decides(repo):
     # PR 1610 finding: the rule file was hashed, then git read it again. A helper that swaps it while
     # check-ignore runs (and puts it back) must not get a verdict from the weakened copy.
@@ -2767,7 +2754,6 @@ def test_rule_file_swapped_while_git_decides(repo):
     ignore_rules(r, "rule file .gitignore changed while the hook read it")
 
 
-@needs_seam
 def test_graft_made_after_the_check_cannot_hide_a_commit(repo):
     # PR 1610 finding: a graft created after the one-time check (and removed before the objects are
     # packed) made the commit list skip the commit that added .env. The runner switches grafts off.
@@ -2788,7 +2774,6 @@ def test_graft_made_after_the_check_cannot_hide_a_commit(repo):
     assert not graft.exists()
 
 
-@needs_seam
 @pytest.mark.parametrize("delta", [-1, 0, 1], ids=["limit-1", "limit", "limit+1"])
 def test_cap_is_complete(repo, delta):
     # Grandfathered-size filler first and the forbidden path last: at or under the cap the
@@ -2803,7 +2788,6 @@ def test_cap_is_complete(repo, delta):
 
 
 # --- budget: 30 s in total, never more than the time that is left ---------------------
-@needs_seam
 def test_budget_shrinks_per_call(repo):
     # After 26 s the next call may take only the 4 s that are left, not the 10 s cap: a
     # call that needs 6 s is cut off ("git timed out"). With a fixed 10 s per call it would
@@ -2944,7 +2928,6 @@ def test_refused_grafts_present(repo):
     assert repo.remote_ref("feature") == old
 
 
-@needs_seam
 def test_refused_grafts_present_before_the_object_stage(repo):
     # The grafts refusal comes before any git call that reads objects.
     old, leak = update_leak(repo)
@@ -2955,7 +2938,6 @@ def test_refused_grafts_present_before_the_object_stage(repo):
     assert not {"cat-file", "log", "diff", "check-ignore"} & set(calls_made(calls))
 
 
-@needs_seam
 def test_runner_flags_literal_pathspecs_only_on_the_allowance(repo):
     # F12: the constant-glob calls (diff, log, ls-files) and check-ignore must run without
     # --literal-pathspecs (with it the glob matches nothing, a silent fail-open, and
@@ -3464,9 +3446,8 @@ def test_no_shallow_file_leaves_a_clean_push_allowed(repo):
     assert repo.remote_ref("feature") == new
 
 
-@needs_seam
 @pytest.mark.xfail(
-    strict=False,
+    strict=True,
     reason="stated residual: a marker that exists only inside one git call is seen by no recheck point",
 )
 def test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual(repo):
@@ -3485,7 +3466,6 @@ def test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual(repo):
 
 
 # --- issue 1622 (PR 1610 finding F3, exclude sources): identity of info/exclude --------------------
-@needs_seam
 def test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused(repo):
     # The session blanks .git/info/exclude while git decides and restores it afterwards: the digests
     # before and after agree, so only the file's identity (inode, size, change time) shows it.
@@ -3511,7 +3491,6 @@ def test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused(repo):
 
 
 # --- issue 1622 (PR 1658 review finding, excludes link): the link itself, not only its target ------
-@needs_seam
 def test_symlinked_excludes_file_retargeted_and_restored_inside_check_ignore_is_refused(
     repo,
 ):
@@ -3540,7 +3519,6 @@ def test_symlinked_excludes_file_retargeted_and_restored_inside_check_ignore_is_
 
 
 # --- issue 1622 (PR 1610 finding F3, nested rule folder): the folder that holds a rule file -------
-@needs_seam
 def test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused(
     repo,
 ):
@@ -3638,7 +3616,6 @@ def run_hook_directly(repo, oid, *args):
     return r
 
 
-@needs_seam
 def test_forged_tracking_ref_on_a_new_branch_is_refused(repo):
     leak = new_branch_leak(repo)
     repo.git(
@@ -3649,7 +3626,6 @@ def test_forged_tracking_ref_on_a_new_branch_is_refused(repo):
     assert repo.remote_ref("feature") is None
 
 
-@needs_seam
 def test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs(repo):
     new = new_branch_clean(repo)
     calls = git_stub(repo)
@@ -3661,7 +3637,6 @@ def test_clean_new_branch_is_allowed_with_the_remote_reporting_its_refs(repo):
     assert len(refs) == 1 and len(get_url) == 1, full_calls(calls)
 
 
-@needs_seam
 def test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_lacks(
     repo,
 ):
@@ -3685,7 +3660,6 @@ def test_clean_new_branch_is_allowed_while_the_remote_holds_a_commit_the_clone_l
     assert repo.remote_ref("feature") == new
 
 
-@needs_seam
 @pytest.mark.parametrize("failing", ["--refs", "--get-url"])
 def test_unreachable_remote_refuses_with_a_clear_message(repo, failing):
     # The stub fails only the named ls-remote call; a failed address check and a failed lookup use
@@ -3700,7 +3674,6 @@ def test_unreachable_remote_refuses_with_a_clear_message(repo, failing):
     assert repo.remote_ref("feature") is None
 
 
-@needs_seam
 @pytest.mark.parametrize("url", ["-x", "--no-verify", ""])
 def test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote(
     repo, url
@@ -3712,7 +3685,6 @@ def test_new_branch_push_with_a_dash_url_argument_is_refused_without_ls_remote(
     assert "ls-remote" not in calls_made(calls)
 
 
-@needs_seam
 def test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote(repo):
     oid = new_branch_clean(repo)
     calls = git_stub(repo)
@@ -3721,7 +3693,6 @@ def test_new_branch_push_without_a_url_argument_is_refused_without_ls_remote(rep
     assert "ls-remote" not in calls_made(calls)
 
 
-@needs_seam
 def test_new_branch_to_a_remote_without_refs_is_allowed(repo):
     # A remote that reports no refs excludes nothing, so the whole history of the new branch is
     # judged; this history holds no rule file (no seed_rules), so a clean branch is allowed.
@@ -3739,7 +3710,6 @@ def test_new_branch_to_a_remote_without_refs_is_allowed(repo):
     assert calls_made(calls).count("cat-file") == 1, calls_made(calls)
 
 
-@needs_seam
 def test_pushurl_differs_from_url_uses_the_push_url(repo):
     # remote.origin.url names a second repository that holds the leak; the push goes to the real
     # remote through pushurl, and the hook is given that address, so the leak is still refused.
@@ -3754,7 +3724,6 @@ def test_pushurl_differs_from_url_uses_the_push_url(repo):
     assert repo.remote_ref("feature") is None
 
 
-@needs_seam
 def test_ls_remote_call_carries_the_github_login_helper_option(repo):
     # The hook's git runs with GIT_CONFIG_NOSYSTEM=1 and the login helper is set only in the system
     # git config, so the lookup call alone carries it. A live login cannot be tried in these tests: the
@@ -3778,7 +3747,6 @@ def test_ls_remote_call_carries_the_github_login_helper_option(repo):
         assert not any(a.startswith("credential.") for a in row), row
 
 
-@needs_seam
 def test_rewritten_push_url_is_refused(repo):
     # git applies url.<base>.insteadOf (from .git/config, which a worker can write) to the address a
     # lookup is given, and not to an address that pushInsteadOf made. So the lookup could read a
@@ -3795,7 +3763,6 @@ def test_rewritten_push_url_is_refused(repo):
     assert repo.remote_ref("feature") is None
 
 
-@needs_seam
 def test_unrewritten_push_url_passes_the_address_check(repo):
     new = new_branch_clean(repo)
     calls = git_stub(repo)
