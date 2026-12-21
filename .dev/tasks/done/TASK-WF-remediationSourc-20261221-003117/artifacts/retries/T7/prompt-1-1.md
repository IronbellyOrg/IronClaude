4920e5c61d857f93618f434d0845840f75aac468
Review one task for spec compliance.

Task brief: T7 "Replay the open check against a real local origin and pin every consumer" (Depends on Task 1, Task 3, Task 4). Append to tests/pr_submit/test_pr_open_check.py (created by Task 4) tests using make_repos from tests/pr_submit/test_conflict_scripts.py (defined at line 161) and its env, with git called through subprocess against a local bare origin and a stub for the state read. Tests: the exact branch present gives its line and pr_open_ok True, and after the branch is deleted on origin the printed output is empty and pr_open_ok is False; a decoy refs/heads/refs/heads/branch pushed after the deletion prints the decoy line and pr_open_ok stays False while the exit status of the exit-code form is 0 (the negative witness for an exit-status design); an unreachable origin (the origin directory removed) gives a nonzero return, empty output and False; a replay of the written protocol for a MERGED pull request whose branch was deleted, in which the old guard alone (pr_head_ok) lets the push proceed and the push into the local bare origin recreates the deleted branch, while the new check stops before the push and the branch stays absent on origin (the fix-reverted and fix-applied pair); and a parametrized static test over the four consumers (Wave 6 fix push, CI repair push, Branch B re-drive, Tier 1 sync and Tier 2 merge push) asserting that the new SKILL.md bullet names the first three and step 10(d) of the conflict publication reference covers the fourth and states that a re-drive of kind merge, sync or ci runs the open check before its push, each ending in the stop terminal_halted with reason pr_not_open.
Acceptance criteria:
- T7.AC1: All the real-origin tests pass using only a temporary local bare repository, with no network access, no push to any real remote and no read of a real pull request
- T7.AC2: The replay shows the fix-reverted result (the old guard alone passes and the deleted branch is recreated on the local origin) and the fix-applied result (the push is not made and the branch stays absent), which are the negative and positive witnesses the Pipeline Hardening block asks for
- T7.AC3: The consumer test fails if the new bullet stops naming the Wave 6 push, the CI repair push or the Branch B re-drive, or if step 10(d) is removed or stops naming the re-drive of kind merge, sync or ci
- T7.AC4: tests/pr_submit passes as a whole, and tests/skills/test_post_release_resolve.py still passes
- T7.AC5: make lint exits 0, so no new lint or type error is introduced
Global constraints: ## Constraints of the plan:
- Edit no sentence that tests pin: the Wave 6 line of src/superclaude/skills/sc-pr-submit-protocol/SKILL.md stays byte-identical (tests/pr_submit/test_merge_guard_protocol.py lines 682-687 and 849-857 and the key at tests/skills/test_worker_contract.py lines 3472-3475); the new SKILL.md text is a new bullet on its own line, and the step 10(a) read of src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md stays unchanged.
- The helper in src/superclaude/pr_submit/fsm.py and every new line of src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147); the reads live in protocol prose, the decision in the pure helper.
- Reuse the existing stop code pr_not_open; add no second code. Use neither the deprecated heads option nor the exit-code option of the remote branch read: the exit-code form was measured to report a deleted branch as present when a decoy ref refs/heads/refs/heads/branch exists.
- Every new gh command keeps --repo "$REPO" (tests/pr_submit/test_static_grep.py lines 107-133); a line of SKILL.md that contains merge-guard or merge_guard holds no gh pr or gh api text (tests/pr_submit/test_merge_guard_protocol.py lines 652-666).
- Never push, never merge, and never stage the project mirror folder that make sync-dev fills; no change touches the other readers of ls-remote output (release.sh and promote.sh), which are a follow-up.
- Review the finished change with a reviewer that did not write it (the per-task review of the executor and the post-execution reflect gate); no waiver is recorded.
Start sha: 4920e5c61d857f93618f434d0845840f75aac468
Diff against the start snapshot:
diff --git a/tests/pr_submit/test_pr_open_check.py b/tests/pr_submit/test_pr_open_check.py
index 474ba7e30..74a70b7a0 100644
--- a/tests/pr_submit/test_pr_open_check.py
+++ b/tests/pr_submit/test_pr_open_check.py
@@ -8,6 +8,12 @@ from __future__ import annotations
 
 import re
+import shutil
+import subprocess
 from pathlib import Path
 
+import pytest
+
+from superclaude.pr_submit.fsm import pr_head_ok, pr_open_ok
+from tests.pr_submit.test_conflict_scripts import GIT, make_repos
 from tests.pr_submit.test_static_grep import _repo_scoped
 
@@ -114,2 +120,157 @@ def test_step_10a_is_unchanged_and_the_file_adds_no_forbidden_git_use():
         assert not re.search(forbidden, text), forbidden
     assert not re.search(r"\bgit\s+stash\b", text)
+
+
+# --- Replay of the written protocol against a real local origin ------------------
+# Only temporary bare repositories: no network, no push to a real remote, no real PR.
+# The state read is a stub value, because it comes from the pull request, not from git.
+
+BRANCH = "pr"  # the branch make_repos checks out in the work clone
+needs_git = pytest.mark.skipif(GIT is None, reason="git is not on PATH")
+
+
+def _read_branch(repos, *extra):
+    """The branch read of the written protocol, run in the work clone against origin."""
+    return subprocess.run(
+        [GIT, "ls-remote", *extra, "origin", f"refs/heads/{BRANCH}"],
+        cwd=repos.work,
+        env=repos.env,
+        text=True,
+        capture_output=True,
+        timeout=60,
+    )
+
+
+def _origin_with_branch(tmp_path, name):
+    """A local bare origin that holds the PR branch; returns (repos, branch commit id)."""
+    root = tmp_path / name
+    root.mkdir()
+    repos = make_repos(root)
+    repos.git(repos.work, "push", "-q", "origin", f"{BRANCH}:refs/heads/{BRANCH}")
+    return repos, repos.git(repos.work, "rev-parse", "HEAD").strip()
+
+
+def _delete_branch_on_origin(repos):
+    repos.git(repos.work, "push", "-q", "origin", f":refs/heads/{BRANCH}")
+
+
+@needs_git
+def test_the_branch_read_prints_the_exact_line_then_nothing_after_the_deletion(
+    tmp_path,
+):
+    repos, sha = _origin_with_branch(tmp_path, "present")
+    present = _read_branch(repos)
+    assert present.returncode == 0
+    assert present.stdout == f"{sha}\trefs/heads/{BRANCH}\n"
+    assert pr_open_ok("OPEN", BRANCH, present.stdout) is True
+    _delete_branch_on_origin(repos)
+    gone = _read_branch(repos)
+    assert (gone.returncode, gone.stdout) == (0, "")
+    assert pr_open_ok("OPEN", BRANCH, gone.stdout) is False
+
+
+@needs_git
+def test_a_decoy_ref_fools_the_exit_status_but_not_the_helper(tmp_path):
+    repos, sha = _origin_with_branch(tmp_path, "decoy")
+    _delete_branch_on_origin(repos)
+    repos.git(
+        repos.work, "push", "-q", "origin", f"{BRANCH}:refs/heads/refs/heads/{BRANCH}"
+    )
+    plain = _read_branch(repos)
+    assert plain.stdout == f"{sha}\trefs/heads/refs/heads/{BRANCH}\n"
+    assert pr_open_ok("OPEN", BRANCH, plain.stdout) is False
+    # The negative witness for a design that trusts the exit status: the deleted branch
+    # still reads as present.
+    assert _read_branch(repos, "--exit-code").returncode == 0
+
+
+@needs_git
+def test_an_unreachable_origin_gives_a_failed_read_and_false(tmp_path):
+    repos, _sha = _origin_with_branch(tmp_path, "unreachable")
+    shutil.rmtree(repos.origin)
+    failed = _read_branch(repos)
+    assert failed.returncode != 0
+    assert failed.stdout == ""
+    assert pr_open_ok("OPEN", BRANCH, failed.stdout) is False
+
+
+def _replay_push(repos, pr_state, *, with_open_check):
+    """The Wave 6 push of the written protocol: head guard, the open check when asked for,
+    then the push. Returns whether the push was made."""
+    pre_push_sha = repos.git(repos.work, "rev-parse", "HEAD").strip()
+    target_sha = repos.commit(repos.work, {"fix.txt": "fix\n"}, "cycle fix")
+    # GitHub still returns the head of a merged PR, so the head guard passes.
+    if not pr_head_ok(BRANCH, pre_push_sha, BRANCH, pre_push_sha, False):
+        return False
+    if with_open_check and not pr_open_ok(pr_state, BRANCH, _read_branch(repos).stdout):
+        return False
+    repos.git(repos.work, "push", "-q", "origin", f"{target_sha}:refs/heads/{BRANCH}")
+    return True
+
+
+@needs_git
+def test_replay_the_old_guard_recreates_the_deleted_branch_and_the_check_stops_first(
+    tmp_path,
+):
+    old, _ = _origin_with_branch(tmp_path, "old")
+    new, _ = _origin_with_branch(tmp_path, "new")
+    for repos in (old, new):  # the merge deleted the head branch on origin
+        _delete_branch_on_origin(repos)
+        assert _read_branch(repos).stdout == ""
+    # Fix reverted: the head guard alone lets the push go and it recreates the branch.
+    assert _replay_push(old, "MERGED", with_open_check=False) is True
+    assert _read_branch(old).stdout.endswith(f"\trefs/heads/{BRANCH}\n")
+    # Fix applied: the open check stops before the push, and the branch stays absent.
+    assert _replay_push(new, "MERGED", with_open_check=True) is False
+    assert _read_branch(new).stdout == ""
+    # Control: a PR that is open with its branch on origin still pushes.
+    live, _ = _origin_with_branch(tmp_path, "live")
+    assert _replay_push(live, "OPEN", with_open_check=True) is True
+
+
+_SKILL = SKILL_DIR / "SKILL.md"
+
+
+def _open_check_bullet() -> str:
+    lines = _SKILL.read_text(encoding="utf-8").splitlines()
+    return " ".join(
+        next(ln for ln in lines if ln.startswith("- **Wave 6 open check")).split()
+    )
+
+
+_SKILL_STOP = "append `terminal_halted` (reason `pr_not_open`"
+_REF_STOP = "`terminal_halted{reason: pr_not_open, pr_state, remote_branch}`"
+
+
+@pytest.mark.parametrize(
+    "where, phrases",
+    [
+        pytest.param("skill", ("the Wave 6 fix push",), id="wave6-fix-push"),
+        pytest.param(
+            "skill", ("the Wave 8 CI repair push",), id="wave8-ci-repair-push"
+        ),
+        pytest.param("skill", ("the Branch B crash re-drive",), id="branch-b-redrive"),
+        pytest.param(
+            "skill",
+            (
+                "the Tier 1 sync and Tier 2 merge push run the same check at "
+                "step 10(d) of `refs/conflict-mechanical.md`",
+            ),
+            id="sync-and-merge-push-named-in-skill",
+        ),
+        pytest.param(
+            "ref",
+            (
+                "The sync push needs the same open check as the Wave 6 fix push",
+                "A Branch B re-drive of kind `merge`, `sync` or `ci` (section 10) runs "
+                "this open check before its push too.",
+            ),
+            id="sync-and-merge-push-covered-by-step-10d",
+        ),
+    ],
+)
+def test_every_consumer_is_covered_and_ends_in_the_pr_not_open_stop(where, phrases):
+    text = _open_check_bullet() if where == "skill" else " ".join(_step_10d().split())
+    stop = _SKILL_STOP if where == "skill" else _REF_STOP
+    for phrase in (*phrases, stop):
+        assert phrase in text, phrase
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
