d38efbe725a7d35be20d7b823766cccb14293e1d
Review one task for spec compliance.

Task brief: ## Task 8: Write the rule-trust tests

Depends on: Task 5

Add to `tests/hooks/test_launch_level_pre_push.py` the tests of source section 5 stages P2 to P4. `rule_truth`, parameterised, with the expected result per case: a rule file edited on disk and hidden with `update-index --assume-unchanged` (refuse `L2-IGNORE-RULES`), hidden with `--skip-worktree` (refuse), a sparse checkout that omits a nested rule file (refuse), a symlinked rule file (refuse), a touched but unchanged `.gitignore` (allow), rule files inside an ignored tool folder such as a `.codegraph/` excluded from the root (allow), and a readable untracked `sub/.gitignore` holding `!.env` (refuse). Plus `refused_rules_line_removed`, `refused_rules_negation_added` (an added `!` line), `refused_rules_file_deleted`, `refused_rules_untracked` (any untracked, non-ignored `.gitignore`), `refused_rules_new_branch_touched` (on a new ref, any commit touching a rule file refuses), `allowed_rules_line_added` (an update adding only a line not starting with `!`) and `allowed_tool_folder_rules`.

Acceptance criteria:
- T8.AC1: Each case asserts the code `L2-IGNORE-RULES` for refusals and exit 0 for allows, and the leak file is actually committed in the refusing cases so that a refusal is not vacuous.
- T8.AC2: The expectations follow the probe decisions of `./artifacts/t4-probe-decisions.md` (for example a changed untracked-listing rule if probe 9 failed).
- T8.AC3: The new tests fail against the unchanged version 4 hook where they expect a refusal; the failure summary is appended to `./artifacts/t7-v4-failures.md`.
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
Start sha: d38efbe725a7d35be20d7b823766cccb14293e1d
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index bf9845c71..9f5f72e9f 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -1901,3 +1901,238 @@ def test_order_protected_beats_ignored(repo):
     assert repo.remote_ref("main") == repo.rules_oid
     if marker is not None:
         assert not marker.exists()  # an earlier refusal runs no git at all
+
+
+# --- issue 1169: rule-trust tests (stages P2, P3, P4; written before version 5) ----------
+RULES_TAIL = "the whole push was refused. A person reviews and pushes."
+RULES_HEAD = (
+    f"{P} L2-IGNORE-RULES: a governed launch session may not push while it cannot "
+    "prove or while it weakens the ignore rules ("
+)
+DIFFERS = "rule file {} differs from the pushed tip"
+UNTRACKED = "untracked ignore file {}"
+RULE_LISTING = ("ls-files", "-o", "--exclude-standard", "--", ":(glob)**/.gitignore")
+
+
+def ignore_rules(r, why=None):
+    """Exit 1, one L2-IGNORE-RULES line in the design's shape, remote refs unchanged.
+
+    ``why`` None accepts any reason (the design names only the P2 and P4 reasons).
+    """
+    lines = [x for x in r.err.splitlines() if x.startswith(f"{P} L2-IGNORE-RULES:")]
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+    assert lines[0].startswith(RULES_HEAD), lines[0]
+    assert lines[0].endswith("); " + RULES_TAIL), lines[0]
+    if why is not None:
+        assert lines[0] == f"{RULES_HEAD}{why}); {RULES_TAIL}", lines[0]
+    assert "L2-IGNORED" not in r.err  # the rule stages decide before the path stage
+    assert r.before == r.after
+
+
+def publish_with(repo, name, text):
+    """Publish ``feature`` with ``name`` (a rule file or any file) added, as a person."""
+    publish_feature(repo)
+    commit_file(repo, name, text)
+    repo.git("push", "-q", "origin", "feature")
+    assert repo.remote_ref("feature") == repo.git("rev-parse", "HEAD")
+
+
+def tool_folders(repo, *folders):
+    """Exclude each folder at the root and fill it with untracked inner rule files.
+
+    The inner files are the ``.codegraph/`` shape (``*`` and ``!.gitignore``) plus a
+    deeper one holding ``!*.env``; git never reads them, so none may be listed.
+    """
+    publish_with(repo, ".gitignore", RULES + "".join(f"{f}/\n" for f in folders))
+    for folder in folders:
+        inner = repo.work / folder / "inner"
+        inner.mkdir(parents=True)
+        (repo.work / folder / ".gitignore").write_text("*\n!.gitignore\n")
+        (inner / ".gitignore").write_text("!*.env\n")
+        (repo.work / folder / "index.db").write_text("x\n")
+    assert repo.git(*RULE_LISTING) == ""
+
+
+def rt_hide(flag):
+    """A rule file edited on disk (the .env rule removed) and hidden from git."""
+
+    def build(repo):
+        publish_feature(repo)
+        (repo.work / ".gitignore").write_text(RULES.replace(".env\n", "", 1))
+        repo.git("update-index", flag, ".gitignore")
+        assert repo.git("check-ignore", "--no-index", ".env", check=False) == ""
+        return commit_file(repo, ".env", SECRET, force=True), ".env"
+
+    return build
+
+
+def rt_sparse(repo):
+    # A sparse checkout that leaves the published sub/.gitignore off the disk.
+    publish_with(repo, "sub/.gitignore", "*.tmp\n")
+    repo.git("sparse-checkout", "set", "--cone", "keep")
+    assert not (repo.work / "sub/.gitignore").exists()
+    assert repo.git("ls-tree", "HEAD", "--", "sub/.gitignore")
+    return commit_file(repo, ".env", SECRET, force=True), ".env"
+
+
+def rt_symlink(in_tip):
+    """sub/.gitignore swapped for a symlink, on disk only or also in the pushed tip."""
+
+    def build(repo):
+        publish_with(repo, "sub/.gitignore", "*.tmp\n")
+        path = repo.work / "sub/.gitignore"
+        path.unlink()
+        path.symlink_to("../.gitignore")
+        if in_tip:
+            repo.git("add", "sub/.gitignore")
+        commit = commit_file(repo, ".env", SECRET, force=True)
+        mode = repo.git("ls-tree", commit, "--", "sub/.gitignore").split()[0]
+        assert mode == ("120000" if in_tip else "100644")
+        return commit, ".env"
+
+    return build
+
+
+def rt_touched(repo):
+    # Same bytes written again with a new mtime: nothing changed, nothing to refuse.
+    publish_feature(repo)
+    (repo.work / ".gitignore").write_text(RULES)
+    os.utime(repo.work / ".gitignore", (time.time() + 3600,) * 2)
+    return commit_file(repo, "plain.txt"), None
+
+
+def rt_tool_folder(repo):
+    # An untracked .codegraph/.gitignore inside a folder the root rules exclude.
+    tool_folders(repo, ".codegraph")
+    return commit_file(repo, "plain.txt"), None
+
+
+def rt_untracked_bang(repo):
+    # A readable untracked sub/.gitignore with `!.env` would hide a leaked sub/.env.
+    publish_feature(repo)
+    commit = commit_file(repo, "sub/.env", SECRET, force=True)
+    (repo.work / "sub/.gitignore").write_text("!.env\n")
+    assert repo.git("check-ignore", "--no-index", "sub/.env", check=False) == ""
+    return commit, "sub/.env"
+
+
+RULE_TRUTH = [
+    pytest.param(
+        rt_hide("--assume-unchanged"),
+        DIFFERS.format(".gitignore"),
+        id="assume_unchanged",
+    ),
+    pytest.param(
+        rt_hide("--skip-worktree"), DIFFERS.format(".gitignore"), id="skip_worktree"
+    ),
+    pytest.param(rt_sparse, DIFFERS.format("sub/.gitignore"), id="sparse_omits_nested"),
+    pytest.param(
+        rt_symlink(False), DIFFERS.format("sub/.gitignore"), id="symlink_on_disk"
+    ),
+    pytest.param(rt_symlink(True), None, id="symlink_in_tip"),
+    pytest.param(rt_touched, "allow", id="touched_unchanged"),
+    pytest.param(rt_tool_folder, "allow", id="tool_folder_codegraph"),
+    pytest.param(
+        rt_untracked_bang, UNTRACKED.format("sub/.gitignore"), id="untracked_bang"
+    ),
+]
+
+
+@pytest.mark.parametrize("build, expect", RULE_TRUTH)
+def test_rule_truth(repo, build, expect):
+    # Each case: do the rules on disk prove equal to the pushed tip? Refuse or allow.
+    commit, leak = build(repo)
+    old = repo.remote_ref("feature")
+    assert old and old != commit
+    if leak:
+        assert_in_commit(repo, commit, leak)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    if expect == "allow":
+        allowed(r)
+        assert repo.remote_ref("feature") == commit
+    else:
+        ignore_rules(r, expect)
+        assert repo.remote_ref("feature") == old
+
+
+def test_refused_rules_line_removed(repo):
+    # Removing a rule line (the .env rule) weakens the rules, even with the leak unforced.
+    old = publish_feature(repo)
+    (repo.work / ".gitignore").write_text(RULES.replace(".env\n", "", 1))
+    repo.git("commit", "-q", "-a", "-m", "drop the .env rule")
+    leak = commit_file(repo, ".env", SECRET)
+    assert_in_commit(repo, leak, ".env")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignore_rules(r)
+    assert repo.remote_ref("feature") == old
+
+
+def test_refused_rules_negation_added(repo):
+    # An added `!` line is refused: it can un-ignore a leaked name.
+    old = publish_feature(repo)
+    (repo.work / ".gitignore").write_text(RULES + "!.env\n")
+    repo.git("commit", "-q", "-a", "-m", "negate the .env rule")
+    leak = commit_file(repo, ".env", SECRET)
+    assert_in_commit(repo, leak, ".env")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignore_rules(r)
+    assert repo.remote_ref("feature") == old
+
+
+def test_refused_rules_file_deleted(repo):
+    # Deleting a rule file is refused (a status letter other than A or M).
+    old = publish_feature(repo)
+    repo.git("rm", "-q", ".gitignore")
+    repo.git("commit", "-q", "-m", "drop the rules")
+    leak = commit_file(repo, ".env", SECRET)
+    assert_in_commit(repo, leak, ".env")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignore_rules(r)
+    assert repo.remote_ref("feature") == old
+
+
+def test_refused_rules_untracked(repo):
+    # Any untracked, non-ignored .gitignore refuses; its content (no `!` here) is not read.
+    old = publish_feature(repo)
+    leak = commit_file(repo, ".env", SECRET, force=True)
+    assert_in_commit(repo, leak, ".env")
+    (repo.work / "docs").mkdir()
+    (repo.work / "docs/.gitignore").write_text("*.tmp\n")
+    assert repo.git(*RULE_LISTING) == "docs/.gitignore"
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignore_rules(r, UNTRACKED.format("docs/.gitignore"))
+    assert repo.remote_ref("feature") == old
+
+
+def test_refused_rules_new_branch_touched(repo):
+    # On a new ref any commit touching a rule file refuses, even a harmless added line.
+    seed_rules(repo)
+    repo.git("checkout", "-q", "feature")
+    (repo.work / ".gitignore").write_text(RULES + "*.tmp\n")
+    repo.git("commit", "-q", "-a", "-m", "add a harmless rule")
+    leak = commit_file(repo, ".env", SECRET, force=True)
+    assert_in_commit(repo, leak, ".env")
+    assert repo.remote_ref("feature") is None
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignore_rules(r)
+    assert repo.remote_ref("feature") is None
+
+
+def test_allowed_rules_line_added(repo):
+    # An update that only adds a rule line not starting with `!` is allowed.
+    publish_feature(repo)
+    (repo.work / ".gitignore").write_text(RULES + "*.tmp\n")
+    repo.git("commit", "-q", "-a", "-m", "add a harmless rule")
+    new = commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+def test_allowed_tool_folder_rules(repo):
+    # Rule files in tool folders the root excludes (git never reads them) do not refuse.
+    tool_folders(repo, ".codegraph", ".tool-cache")
+    new = commit_file(repo, "src/app.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md
index cdc04d539..b4a635649 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t7-v4-failures.md
@@ -11,3 +11,22 @@ FAILED tests/hooks/test_launch_level_pre_push.py::test_tag_to_blob_refused
 ========== 10 failed, 13 passed, 1 skipped, 284 deselected in 26.13s ===========
 
 Passed on v4 by design: the 11 allowed tests (all `test_allowed_*` except `test_allowed_ordinary_actor_no_git`), `test_tag_to_commit_allowed`, and `test_order_protected_beats_ignored` (the protected-ref refusal already exists in v4, so it is a guard that v5 must keep, not a new refusal); skipped: `test_allowed_ordinary_actor_no_git` (the hook has no `L2_GIT=` line until Task 10).
+
+## Task 8 rule-trust tests
+
+```
+FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[assume_unchanged]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[skip_worktree]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[sparse_omits_nested]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[symlink_on_disk]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[symlink_in_tip]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_rule_truth[untracked_bang]
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_line_removed
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_negation_added
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_file_deleted
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_untracked
+FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_rules_new_branch_touched
+================ 11 failed, 5 passed, 307 deselected in 20.44s =================
+```
+
+Every FAILED test fails at the `ignore_rules` exit-code assertion because the v4 hook let the push through (exit 0, remote ref moved), not in its setup. Passed on v4 by design: `test_rule_truth[touched_unchanged]`, `test_rule_truth[tool_folder_codegraph]`, `test_allowed_rules_line_added`, `test_allowed_tool_folder_rules`, and the older `test_seed_rules_leaves_the_rules_on_the_remote` (its name matches `rules_`).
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
