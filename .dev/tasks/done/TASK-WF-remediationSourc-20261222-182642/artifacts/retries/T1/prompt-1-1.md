c34924c957995a071a7b6f20469e844c653e7979
Review one task for spec compliance.

Task brief: ## Task 1: Qualify the audit-base ref in src/superclaude/cli/reflect/config.py and pin it with a real-repository test

Write the new test first. In tests/cli/reflect/test_base_precedence.py, beside the test near line 112, add a test that builds a real repository with a trunk commit holding the trusted roles file, a feature branch whose own roles file says development = origin/HEAD (the trunk roles file says development = trunk, a local branch that exists, because the merge-base call near line 136 is unchanged (R2:F5)) and that commits one feature file, and a refs/remotes/origin/HEAD pointing at trunk. Run it over the three shadow shapes: a local branch refs/heads/origin/HEAD, a tag refs/tags/origin/HEAD and the ref refs/origin/HEAD, each pointing at the feature commit. It asserts that the resolved base equals the trunk commit, differs from the feature HEAD, and that git diff --name-only against the base contains the feature's committed file. Run it on the unfixed tree and save the failing output to ./artifacts/t1-red.log.

Then change line 87 of src/superclaude/cli/reflect/config.py from the short name origin/HEAD:ROLES_FILE to refs/remotes/origin/HEAD:ROLES_FILE and update the docstrings near lines 14 and 82 to say the fully qualified ref is read (the message text near line 90 stays). The merge-base HEAD call near line 136 stays unchanged on purpose: the role value comes from the trusted roles file and changing it would need a local integration branch.

Update the pinned git argv in tests/cli/reflect/test_base_precedence.py (near line 77, the _SHOW pin), tests/cli/reflect/test_cli_smoke.py (near lines 263 and 288) and tests/core/test_default_branch_agreement.py (near line 42) to the fully qualified ref. Read each line before editing it, because the line numbers come from the diagnosis.

Acceptance criteria:
- src/superclaude/cli/reflect/config.py passes refs/remotes/origin/HEAD:ROLES_FILE to git show and its docstrings describe the fully qualified ref; line 136 (merge-base HEAD with the role value) is unchanged.
- The new real-repository test in tests/cli/reflect/test_base_precedence.py failed on the unfixed code (output in ./artifacts/t1-red.log) and passes after the change (output in ./artifacts/t1-green.log) for all three shadow shapes, asserting base equals trunk, base differs from HEAD, and the diff against the base names the feature file.
- uv run pytest tests/cli/reflect tests/core/test_default_branch_agreement.py -q passes with the updated argv pins.
- Callers that must keep working: the reflect base resolution used by tests/cli/reflect/test_cli_smoke.py and the roles-file reads covered by tests/cli/reflect/test_base_precedence.py.


AC ids: the bullets under "Acceptance criteria:" in order are T1.AC1, T1.AC2, T1.AC3, T1.AC4.
Global constraints: - Change only the files named in the tasks; src/superclaude/cli/coord_watch/target.py, src/superclaude/cli/engine/orca.py, src/superclaude/cli/asks/module.py and src/superclaude/cli/coord_watch/module.py stay unchanged.
- Edit installed primitives only under src/superclaude/ and run make sync-dev afterwards; never stage anything under .claude/ and never stage .dev/issues/.
- Every new regression test is first run on the unfixed code and its failing output is saved under ./artifacts/ as negative evidence; after the fix the same test is run again and its passing output is saved beside it.
- The closure of the escape class stays unproven until an independent reviewer who did not write the change has reviewed it; that review is the executor's final review, not a task here.
Start sha: c34924c957995a071a7b6f20469e844c653e7979
Diff against the start snapshot: diff --git a/src/superclaude/cli/reflect/config.py b/src/superclaude/cli/reflect/config.py
index 1dea4cbfa..d822d2898 100644
--- a/src/superclaude/cli/reflect/config.py
+++ b/src/superclaude/cli/reflect/config.py
@@ -11,7 +11,7 @@ Isolation guardrails:
 
 FR-3 input derivation, FR-4 pinned output dir + ``.claude`` STOP, G1 max_turns
 default (Open Question OQ6), OQ1 base-branch default: the development role of
-``.github/branch-roles.conf`` as committed on ``origin/HEAD``, read at call time.
+``.github/branch-roles.conf`` as committed on ``refs/remotes/origin/HEAD``, read at call time.
 """
 
 from __future__ import annotations
@@ -79,12 +79,15 @@ def _git(cwd: Path, *args: str) -> str:
 def _development_branch(cwd: Path) -> str:
     """Read the development role from the remote's default branch, at call time.
 
-    The roles file is read from ``origin/HEAD``, never from the working tree: the
-    branch being audited could set ``development = HEAD`` and make the default
-    diff empty. A role named ``HEAD`` is refused as well.
+    The roles file is read from ``refs/remotes/origin/HEAD``, never from the working
+    tree: the branch being audited could set ``development = HEAD`` and make the
+    default diff empty. A role named ``HEAD`` is refused as well. The ref is spelled
+    in full because git resolves the short name ``origin/HEAD`` through ``refs/``,
+    ``refs/tags/`` and ``refs/heads/`` before ``refs/remotes/``, so a local branch,
+    tag or ref of that name would let the audited branch supply its own roles file.
     """
     try:
-        text = _git(cwd, "show", f"origin/HEAD:{ROLES_FILE}")
+        text = _git(cwd, "show", f"refs/remotes/origin/HEAD:{ROLES_FILE}")
     except (OSError, subprocess.SubprocessError) as exc:
         raise ValueError(
             f"{ROLES_FILE} cannot be read from origin/HEAD ({exc}); "
diff --git a/tests/cli/reflect/test_base_precedence.py b/tests/cli/reflect/test_base_precedence.py
index cf6bb1a71..e342c3732 100644
--- a/tests/cli/reflect/test_base_precedence.py
+++ b/tests/cli/reflect/test_base_precedence.py
@@ -74,7 +74,7 @@ def _blank(tasklist) -> None:
     )
 
 
-_SHOW = ("show", "origin/HEAD:.github/branch-roles.conf")
+_SHOW = ("show", "refs/remotes/origin/HEAD:.github/branch-roles.conf")
 
 
 def _strict_git(monkeypatch, roles_text, calls, merge_base=_FAKE_BASE) -> None:
@@ -149,6 +149,55 @@ def test_default_base_comes_from_the_remote_default_branch(
     assert base == trunk != git("rev-parse", "HEAD").stdout.strip()
 
 
+@pytest.mark.parametrize(
+    "shadow_ref",
+    ["refs/heads/origin/HEAD", "refs/tags/origin/HEAD", "refs/origin/HEAD"],
+    ids=["local-branch", "tag", "refs-origin"],
+)
+def test_a_local_ref_named_origin_head_cannot_choose_the_audit_base(
+    tmp_path, monkeypatch, shadow_ref
+) -> None:
+    """G3 (issue 1618): a ref spelled ``origin/HEAD`` must not shadow the remote default branch.
+
+    git resolves the short name ``origin/HEAD`` through refs/, refs/tags/ and refs/heads/ before
+    refs/remotes/, so the roles file was read from the audited commit and its own role won.
+    """
+    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
+        monkeypatch.delenv(var, raising=False)
+    monkeypatch.setenv("GIT_CONFIG_GLOBAL", "/dev/null")
+    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
+    root = tmp_path / "repo"
+    (root / ".github").mkdir(parents=True)
+    roles_file = root / ".github/branch-roles.conf"
+    roles_file.write_text(_ROLES)  # trunk's roles name the local branch trunk
+    ident = "-c user.name=t -c user.email=t@t -c commit.gpgsign=false".split()
+
+    def git(*args):
+        cmd = ["git", "-C", str(root), *ident, *args]
+        return subprocess.run(cmd, capture_output=True, text=True)
+
+    def run(*args):
+        assert git(*args).returncode == 0, args
+
+    for args in (("init", "-b", "trunk"), ("add", "."), ("commit", "-m", "init")):
+        run(*args)
+    trunk = git("rev-parse", "HEAD").stdout.strip()
+    run("update-ref", "refs/remotes/origin/trunk", trunk)
+    run("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/trunk")
+    run("switch", "-c", "feature")
+    roles_file.write_text("[roles]\n\tdevelopment = origin/HEAD\n")
+    (root / "change.txt").write_text("change\n")
+    run("add", ".")
+    run("commit", "-m", "feature work")
+    feature = git("rev-parse", "HEAD").stdout.strip()
+    run("update-ref", shadow_ref, feature)  # the shadow points at the audited commit
+    base = config_mod._resolve_base(root, {})
+    assert base == trunk
+    assert base != feature
+    # the effective input: the diff against the base must still contain the feature's file
+    assert "change.txt" in git("diff", "--name-only", base).stdout.split()
+
+
 @pytest.mark.parametrize(
     "roles_text",
     [None, "# no section\n", "[roles]\n\tdevelopment = HEAD\n"],
diff --git a/tests/cli/reflect/test_cli_smoke.py b/tests/cli/reflect/test_cli_smoke.py
index 11734791b..d755cb32f 100644
--- a/tests/cli/reflect/test_cli_smoke.py
+++ b/tests/cli/reflect/test_cli_smoke.py
@@ -260,7 +260,7 @@ def test_base_unresolved_message_is_actionable(temp_tasklist, monkeypatch) -> No
 
     # ---- master-only path: resolution unchanged, exactly ONE merge-base call ----
     def _fake_git_master(cwd, *args):
-        if args == ("show", "origin/HEAD:.github/branch-roles.conf"):
+        if args == ("show", "refs/remotes/origin/HEAD:.github/branch-roles.conf"):
             return roles_text
         if args and args[0] == "rev-parse":
             return _FAKE_HEAD
@@ -285,7 +285,7 @@ def test_base_unresolved_message_is_actionable(temp_tasklist, monkeypatch) -> No
 
     # ---- main-only path: master doesn't exist -> actionable base-unresolved ----
     def _fake_git_main_only(cwd, *args):
-        if args == ("show", "origin/HEAD:.github/branch-roles.conf"):
+        if args == ("show", "refs/remotes/origin/HEAD:.github/branch-roles.conf"):
             return roles_text
         if args and args[0] == "rev-parse":
             return _FAKE_HEAD
diff --git a/tests/core/test_default_branch_agreement.py b/tests/core/test_default_branch_agreement.py
index a64870a62..d190615a6 100644
--- a/tests/core/test_default_branch_agreement.py
+++ b/tests/core/test_default_branch_agreement.py
@@ -39,7 +39,10 @@ def test_reflect_default_base_is_the_development_role(monkeypatch) -> None:
     """Reflect's default base is the roles file as committed on origin/HEAD (strict fake of ``_git``)."""
 
     def fake(cwd, *args):
-        assert args == ("show", "origin/HEAD:.github/branch-roles.conf"), args
+        assert args == (
+            "show",
+            "refs/remotes/origin/HEAD:.github/branch-roles.conf",
+        ), args
         return (ROOT / ".github/branch-roles.conf").read_text()
 
     monkeypatch.setattr(config_mod, "_git", fake)

=== Codegraph context ===
index_state=fresh checked_at=2026-12-22T18:29:52Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1618 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1618
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the changed literal sits in reflect config.py (_resolve_base reads the roles file); Grep for "origin/HEAD:" under tests/ and src/ lists only the four argv pins in the diff. The logs ./artifacts/t1-red.log and ./artifacts/t1-green.log of this task are in the package folder .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-182642/artifacts/.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
