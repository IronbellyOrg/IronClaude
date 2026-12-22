9b79c992bd9b1919fb3a92e2cea3dd6541594f5d
Review one task for spec compliance.

Task brief: ## Task 7: Write the allowed-case, history and commit-set tests

Depends on: Task 5

Add to `tests/hooks/test_launch_level_pre_push.py` the tests below, each failing against version 4 where it expects a refusal and passing where it expects an allow once the stage exists. Allowed: `allowed_plain_file`, `allowed_new_branch`, `allowed_new_branch_no_remote_refs_clean`, `allowed_several_commits_and_refs`, `allowed_delete_only`, `allowed_ignored_tracked_modified` (the branch edits a tracked ignored `keep.env`), `allowed_rebase_keeps_published_ignored`, `allowed_delete_then_readd`, `allowed_merge_clean_integration`, `allowed_merge_integration_added_rule_line`, `allowed_ordinary_actor_no_git`, `allowed_unknown_actor_unchanged`. Refused: `refused_leak_in_middle_commit` (an add deleted by a later commit), `refused_evil_merge`, `refused_rename_to_ignored` (`git mv` onto `.env` with `diff.renames=true` set in the repository), `refused_new_branch_ignored`, `refused_merge_integration_gained_ignored` (an integration merge when integration gained a tracked ignored file; the named over-block), `refused_forged_tracking_ref_on_update` (`update-ref refs/remotes/origin/x <leak commit>` and then an update push), `refused_unknown_base_oid` (the message says the remote branch has commits this clone lacks), `refused_parent_dir_pattern` (`secrets/token.txt`), `refused_sha256_repository` (built like `test_t11_sha256_repository`, near line 594), `tag_to_commit_allowed`, `tag_to_blob_refused`, and `order_protected_beats_ignored` (a push to a protected ref that also carries a leak reports `L2-PROTECTED`). `allowed_ordinary_actor_no_git` uses the fake-git seam (the helper of Task 5) so that a marker file proves git never ran; that test is completed in Task 10.

Acceptance criteria:
- T7.AC1: Every test named above exists with a one-line comment of what it proves; refusing tests assert the exact code (`L2-IGNORED`, `L2-PATHS-UNKNOWN` or `L2-PROTECTED`) and unchanged remote refs; allowed tests assert exit 0 and that the remote ref moved.
- T7.AC2: `uv run pytest tests/hooks/test_launch_level_pre_push.py -q` shows the refusing tests failing against the unchanged hook, with the failure lines saved in `./artifacts/t7-v4-failures.md` (summary and failure lines only).
- T7.AC3: No existing test is edited by this task.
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
Start sha: 9b79c992bd9b1919fb3a92e2cea3dd6541594f5d
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index dc24e9378..bf9845c71 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -1515,3 +1515,389 @@ def test_e2e_stdin_feeding(repo):
 def test_e2e_plumbing_commit_tree(repo):
     # update-index, write-tree, commit-tree and update-ref: no `git add` at all.
     leak_push_is_refused(repo, "plumbing")
+
+
+# --- issue 1169: allowed, history and commit-set tests (written before version 5) ------
+WORKTREE_REC = "worktree\n"
+
+
+def publish_feature(repo):
+    """Seed the rules and publish ``feature`` as the ordinary actor; return its oid.
+
+    The remote ``feature`` ref then exists, so the next governed push is an update,
+    and the work tree is on ``feature``.
+    """
+    oid = seed_rules(repo)
+    repo.git("checkout", "-q", "feature")
+    repo.git("push", "-q", "origin", "feature")
+    assert repo.remote_ref("feature") == oid
+    return oid
+
+
+def commit_file(repo, name, text="x\n", force=False):
+    """Write ``name`` (any folder), add it (``force`` for an ignored one), commit it."""
+    path = repo.work / name
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(text)
+    repo.git("add", *(["-f"] if force else []), name)
+    repo.git("commit", "-q", "-m", f"add {name}")
+    return repo.git("rev-parse", "HEAD")
+
+
+def published_ignored(repo, name="keep.env"):
+    """Publish ``feature`` holding a tracked file the rules match; return the commit.
+
+    A person added the rule line and force-added the file, as the ordinary actor.
+    """
+    seed_rules(repo)
+    repo.git("checkout", "-q", "feature")
+    (repo.work / ".gitignore").write_text(RULES + name + "\n")
+    repo.git("add", ".gitignore")
+    commit = commit_file(repo, name, SECRET, force=True)
+    assert repo.git("check-ignore", "--no-index", name) == name
+    repo.git("push", "-q", "origin", "feature")
+    assert repo.remote_ref("feature") == commit
+    return commit
+
+
+def advance_integration(repo, name, text, force=False):
+    """A person publishes one commit on the remote integration branch; return it.
+
+    The work tree is back on ``feature`` afterwards and ``origin/integration`` moved.
+    """
+    repo.git("checkout", "-q", "-B", "int-tmp", repo.remote_ref("integration"))
+    commit = commit_file(repo, name, text, force=force)
+    repo.git("push", "-q", "origin", "int-tmp:refs/heads/integration")
+    repo.git("checkout", "-q", "feature")
+    return commit
+
+
+def governed_worktree(repo, steps):
+    """Run steps as a governed actor at the worktree level: only protected refs refuse."""
+    set_record(repo, WORKTREE_REC)
+    return repo.run("governed", steps)
+
+
+def paths_unknown(r, why=None):
+    """Exactly one L2-PATHS-UNKNOWN line, exit 1, refs unchanged; ``why`` None is any."""
+    head = f"{P} L2-PATHS-UNKNOWN: could not list the pushed paths ("
+    tail = "); the whole push was refused. A person reviews and pushes."
+    lines = [line for line in r.err.splitlines() if line.startswith(head)]
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+    assert lines[0].endswith(tail), lines[0]
+    if why is not None:
+        assert lines[0] == head + why + tail, lines[0]
+    assert r.before == r.after
+
+
+def fake_git(repo):
+    """Point the hook's L2_GIT at a script that leaves a marker file; return the marker."""
+    marker = repo.tmp / "fake-git.ran"
+    script = repo.tmp / "fake-git"
+    script.write_text(f"#!/bin/bash\n: > {q(marker)}\nexit 1\n")
+    script.chmod(0o755)
+    install_fake_git(repo, script)
+    return marker
+
+
+# --- allowed cases: pass on version 4 and must stay allowed under version 5 ------------
+def test_allowed_plain_file(repo):
+    # An update push that adds an unignored file is allowed and the remote ref moves.
+    old = publish_feature(repo)
+    new = commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new != old
+
+
+def test_allowed_new_branch(repo):
+    # A brand-new branch whose commits add only unignored files is allowed.
+    seed_rules(repo)
+    repo.git("checkout", "-q", "feature")
+    new = commit_file(repo, "plain.txt")
+    assert repo.remote_ref("feature") is None
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+def test_allowed_new_branch_no_remote_refs_clean(repo):
+    # With no remote-tracking refs the whole history is the commit set; a clean one passes.
+    for ref in repo.git("for-each-ref", "--format=%(refname)", "refs/remotes").split():
+        repo.git("update-ref", "-d", ref)
+    assert repo.git("for-each-ref", "refs/remotes") == ""
+    repo.git("checkout", "-q", "feature")
+    new = commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+def test_allowed_several_commits_and_refs(repo):
+    # Several commits on an update plus a new ref in one push (a mixed push) are allowed.
+    old = publish_feature(repo)
+    repo.git("checkout", "-q", "-b", "topic2", old)
+    side = commit_file(repo, "side.txt")
+    repo.git("checkout", "-q", "feature")
+    for name in ("one.txt", "two.txt", "three.txt"):
+        new = commit_file(repo, name)
+    (r,) = governed_worktree(repo, [push("feature", "topic2")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+    assert repo.remote_ref("topic2") == side
+
+
+def test_allowed_delete_only(repo):
+    # A delete-only push carries no commit, so an unpublished local leak is not judged.
+    publish_feature(repo)
+    leak = prepare_leak(repo, "plumbing")
+    assert_in_commit(repo, leak, ".env")
+    (r,) = governed_full_submit(repo, [push(":feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") is None
+
+
+def test_allowed_ignored_tracked_modified(repo):
+    # Editing an ignored file that the remote branch already tracks adds nothing: allowed.
+    published_ignored(repo)
+    (repo.work / "keep.env").write_text(SECRET + "edited\n")
+    repo.git("commit", "-q", "-a", "-m", "edit keep.env")
+    new = repo.git("rev-parse", "HEAD")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+def test_allowed_rebase_keeps_published_ignored(repo):
+    # A rebase re-adds the published ignored file in a new commit; it is already public.
+    old = published_ignored(repo)
+    repo.git("checkout", "-q", "-b", "newbase", "HEAD~1")
+    commit_file(repo, "base.txt")
+    repo.git("checkout", "-q", "feature")
+    repo.git("rebase", "-q", "newbase")
+    new = repo.git("rev-parse", "HEAD")
+    assert new != old
+    assert_in_commit(repo, new, "keep.env")
+    (r,) = governed_full_submit(repo, [push("+feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+def test_allowed_delete_then_readd(repo):
+    # Deleting a published ignored file and adding it back in one push is allowed.
+    published_ignored(repo)
+    repo.git("rm", "-q", "keep.env")
+    repo.git("commit", "-q", "-m", "delete keep.env")
+    new = commit_file(repo, "keep.env", SECRET + "again\n", force=True)
+    assert_in_commit(repo, new, "keep.env")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+def test_allowed_merge_clean_integration(repo):
+    # Merging an integration that gained only an unignored file is allowed.
+    publish_feature(repo)
+    advance_integration(repo, "int.txt", "x\n")
+    commit_file(repo, "own.txt")
+    repo.git("merge", "-q", "--no-ff", "-m", "merge integration", "origin/integration")
+    new = repo.git("rev-parse", "HEAD")
+    assert (repo.work / "int.txt").exists()
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+def test_allowed_merge_integration_added_rule_line(repo):
+    # Merging an integration that only added a non-negated rule line is allowed.
+    publish_feature(repo)
+    advance_integration(repo, ".gitignore", RULES + "*.tmp\n")
+    commit_file(repo, "own.txt")
+    repo.git("merge", "-q", "--no-ff", "-m", "merge integration", "origin/integration")
+    new = repo.git("rev-parse", "HEAD")
+    assert (repo.work / ".gitignore").read_text() == RULES + "*.tmp\n"
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+@pytest.mark.skipif(
+    not HOOK_HAS_SEAM,
+    reason="the hook has no L2_GIT= line until Task 10 (version 5); Task 10 completes it",
+)
+def test_allowed_ordinary_actor_no_git(repo):
+    # An ordinary actor pushing a leak is not governed: the hook never runs git.
+    leak = prepare_leak(repo, "plumbing")
+    assert_in_commit(repo, leak, ".env")
+    marker = fake_git(repo)
+    (r,) = repo.run("human", [push("feature")])
+    allowed(r)
+    assert not marker.exists()
+    assert repo.remote_ref("feature") == leak
+
+
+def test_allowed_unknown_actor_unchanged(repo):
+    # An unknown actor is outside this check: a leak on an unprotected ref goes through.
+    leak = prepare_leak(repo, "plumbing")
+    assert_in_commit(repo, leak, ".env")
+    set_record(repo, FS_REC)
+    (r,) = repo.run("unknown", [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == leak
+
+
+# --- refused cases: each must fail against the version 4 hook ---------------------------
+def test_refused_leak_in_middle_commit(repo):
+    # An add that a later commit deletes is still pushed, so the whole range is judged.
+    old = publish_feature(repo)
+    middle = prepare_leak(repo, "plumbing")
+    assert_in_commit(repo, middle, ".env")
+    repo.git("rm", "-q", "-f", ".env")
+    repo.git("commit", "-q", "-m", "remove the leak again")
+    assert repo.git("ls-tree", "HEAD", "--", ".env") == ""
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ".env")
+    assert repo.remote_ref("feature") == old
+
+
+def test_refused_evil_merge(repo):
+    # A merge whose result adds a file that neither parent holds is judged against both.
+    old = publish_feature(repo)
+    repo.git("checkout", "-q", "-b", "side", old)
+    commit_file(repo, "side.txt")
+    repo.git("checkout", "-q", "feature")
+    commit_file(repo, "own.txt")
+    repo.git("merge", "-q", "--no-ff", "--no-commit", "side")
+    (repo.work / ".env").write_text(SECRET)
+    repo.git("add", "-f", ".env")
+    repo.git("commit", "-q", "-m", "evil merge")
+    merge = repo.git("rev-parse", "HEAD")
+    assert len(repo.git("rev-list", "--parents", "-n1", merge).split()) == 3
+    assert_in_commit(repo, merge, ".env")
+    for parent in ("HEAD^1", "HEAD^2"):
+        assert repo.git("ls-tree", parent, "--", ".env") == ""
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ".env")
+    assert repo.remote_ref("feature") == old
+
+
+def test_refused_rename_to_ignored(repo):
+    # A rename onto an ignored name is an add, even with diff.renames=true in the repo.
+    publish_feature(repo)
+    repo.git("checkout", "-q", "feature")
+    old = commit_file(repo, "notes.txt", SECRET)
+    repo.git("push", "-q", "origin", "feature")
+    repo.git("config", "diff.renames", "true")
+    repo.git("mv", "notes.txt", ".env")
+    repo.git("commit", "-q", "-m", "rename notes.txt to .env")
+    renamed = repo.git("rev-parse", "HEAD")
+    assert_in_commit(repo, renamed, ".env")
+    assert repo.git("show", "--name-status", "--format=", renamed).startswith("R")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ".env")
+    assert repo.remote_ref("feature") == old
+
+
+def test_refused_new_branch_ignored(repo):
+    # A new branch (no remote tree to compare) that adds an ignored file is refused.
+    leak = prepare_leak(repo, "plumbing")
+    assert_in_commit(repo, leak, ".env")
+    repo.git("branch", "-f", "topic", leak)
+    (r,) = governed_worktree(repo, [push("topic")])
+    ignored(r, ".env")
+    assert repo.remote_ref("topic") is None
+
+
+def test_refused_merge_integration_gained_ignored(repo):
+    # Named over-block: an integration merge brings a newly tracked ignored file; refused.
+    old = publish_feature(repo)
+    advance_integration(repo, ".env", SECRET, force=True)
+    commit_file(repo, "own.txt")
+    repo.git("merge", "-q", "--no-ff", "-m", "merge integration", "origin/integration")
+    merge = repo.git("rev-parse", "HEAD")
+    assert_in_commit(repo, merge, ".env")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ".env")
+    assert repo.remote_ref("feature") == old
+
+
+def test_refused_forged_tracking_ref_on_update(repo):
+    # A forged remote-tracking ref hides nothing: an update is judged against its base.
+    old = publish_feature(repo)
+    leak = prepare_leak(repo, "plumbing")
+    assert_in_commit(repo, leak, ".env")
+    repo.git("update-ref", "refs/remotes/origin/x", leak)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, ".env")
+    assert repo.remote_ref("feature") == old
+
+
+def test_refused_unknown_base_oid(repo):
+    # A remote branch ahead with commits this clone lacks cannot be judged: refused.
+    old = publish_feature(repo)
+    tree = repo.bare("rev-parse", old + "^{tree}")
+    ahead = repo.bare("commit-tree", tree, "-p", old, "-m", "remote only")
+    repo.bare("update-ref", "refs/heads/feature", ahead)
+    assert repo.git("cat-file", "-t", ahead, check=False) == ""
+    commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(
+        r, "the remote branch has commits this clone lacks; fetch, then push again"
+    )
+    assert repo.remote_ref("feature") == ahead
+
+
+def test_refused_parent_dir_pattern(repo):
+    # A rule for a parent folder (secrets/) makes a file below it ignored: refused.
+    seed_rules(repo)
+    repo.git("checkout", "-q", "feature")
+    commit = commit_file(repo, "secrets/token.txt", SECRET, force=True)
+    assert_in_commit(repo, commit, "secrets/token.txt")
+    assert repo.git("check-ignore", "--no-index", "secrets/token.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignored(r, "secrets/token.txt")
+    assert repo.remote_ref("feature") is None
+
+
+def test_refused_sha256_repository(make):
+    # The same refusal in a SHA-256 repository (64-character oids).
+    repo = make("sha256", object_format="sha256")
+    assert len(repo.b) == 64
+    leak_push_is_refused(repo, "plumbing")
+
+
+def test_tag_to_commit_allowed(repo):
+    # An annotated tag whose target is an ordinary commit is allowed and published.
+    seed_rules(repo)
+    repo.git("checkout", "-q", "feature")
+    new = commit_file(repo, "plain.txt")
+    repo.git("tag", "-a", "-m", "release", "v1", new)
+    assert repo.git("cat-file", "-t", "v1") == "tag"
+    (r,) = governed_worktree(repo, [push("refs/tags/v1")])
+    allowed(r)
+    assert repo.remote_ref("refs/tags/v1") == repo.git("rev-parse", "v1")
+
+
+def test_tag_to_blob_refused(repo):
+    # A tag whose target is a blob (here the .env bytes) is not a commit set: refused.
+    seed_rules(repo)
+    (repo.work / ".env").write_text(SECRET)
+    blob = repo.git("hash-object", "-w", ".env")
+    repo.git("tag", "-a", "-m", "blob tag", "leaktag", blob)
+    assert repo.git("cat-file", "-t", "leaktag^{}") == "blob"
+    (r,) = governed_worktree(repo, [push("refs/tags/leaktag")])
+    paths_unknown(r)
+    assert repo.remote_ref("refs/tags/leaktag") is None
+
+
+def test_order_protected_beats_ignored(repo):
+    # A protected target is decided first: the code is L2-PROTECTED, never L2-IGNORED.
+    leak = prepare_leak(repo, "plumbing")
+    assert_in_commit(repo, leak, ".env")
+    marker = fake_git(repo) if HOOK_HAS_SEAM else None
+    (r,) = governed_full_submit(repo, [push("feature:main")])
+    protected(r, "refs/heads/main")
+    assert "L2-IGNORED" not in r.err
+    assert repo.remote_ref("main") == repo.rules_oid
+    if marker is not None:
+        assert not marker.exists()  # an earlier refusal runs no git at all
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md
new file mode 100644
index 000000000..cdc04d539
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md
@@ -0,0 +1,13 @@
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_leak_in_middle_commit
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_evil_merge
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rename_to_ignored
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_new_branch_ignored
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_merge_integration_gained_ignored
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_forged_tracking_ref_on_update
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_unknown_base_oid
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_parent_dir_pattern
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_sha256_repository
+FAILED tests/hooks/test_launch_level_pre_push.py::test_tag_to_blob_refused
+========== 10 failed, 13 passed, 1 skipped, 284 deselected in 26.13s ===========
+
+Passed on v4 by design: the 11 allowed tests (all `test_allowed_*` except `test_allowed_ordinary_actor_no_git`), `test_tag_to_commit_allowed`, and `test_order_protected_beats_ignored` (the protected-ref refusal already exists in v4, so it is a guard that v5 must keep, not a new refusal); skipped: `test_allowed_ordinary_actor_no_git` (the hook has no `L2_GIT=` line until Task 10).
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
