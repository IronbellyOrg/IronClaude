db05e12473bb0fbf93157fa04ac1e627133e0c60
Review one task for spec compliance.

Task brief: 
## Task 15: Stop a hook test from leaving relative-home in the repository root

Edit tests/hooks/test_launch_job_identity.py. In test_bad_home_and_symlinked_home_are_not_identity_authority (lines 575 to 581) add the monkeypatch fixture and call monkeypatch.chdir(tmp_path) before the loop, so the relative HOME relative-home resolves under tmp_path (job.call at lines 53 to 61 passes no cwd). Add test_the_relative_home_test_leaves_the_repository_root_clean that records whether relative-home exists under the repository root, runs the loop of that test in a subprocess or directly, and asserts the folder is still absent afterwards. Remove nothing else.

Acceptance criteria:
- Running only that test with uv run pytest and then listing the repository root shows no relative-home folder (before the change the test created relative-home/.cache/uv/sdists-v9/.git).
- The rest of tests/hooks/test_launch_job_identity.py passes unchanged.

AC ids (in source order):
T15.AC1: Running only that test with uv run pytest and then listing the repository root shows no relative-home folder (before the change the test created relative-home/.cache/uv/sdists-v9/.git).
T15.AC2: The rest of tests/hooks/test_launch_job_identity.py passes unchanged.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: db05e12473bb0fbf93157fa04ac1e627133e0c60
Diff against the start snapshot: 
diff --git a/tests/hooks/test_launch_job_identity.py b/tests/hooks/test_launch_job_identity.py
index 5f34bc1a7..e29015872 100644
--- a/tests/hooks/test_launch_job_identity.py
+++ b/tests/hooks/test_launch_job_identity.py
@@ -572,7 +572,11 @@ def test_unsafe_modes_refused(job, target):
         path.chmod(original)
 
 
-def test_bad_home_and_symlinked_home_are_not_identity_authority(job, tmp_path):
+def test_bad_home_and_symlinked_home_are_not_identity_authority(
+    job, tmp_path, monkeypatch
+):
+    # The relative HOME must resolve under tmp_path, not under the repository root.
+    monkeypatch.chdir(tmp_path)
     alias = tmp_path / "home-link"
     alias.symlink_to(job.home, target_is_directory=True)
     for home in (str(alias), "relative-home"):
@@ -581,6 +585,23 @@ def test_bad_home_and_symlinked_home_are_not_identity_authority(job, tmp_path):
         assert job.identify() == {"status": "unknown"}
 
 
+def test_the_relative_home_test_leaves_the_repository_root_clean():
+    root = Path(__file__).resolve().parents[2]
+    stray = root / "relative-home"
+    assert not stray.exists(), f"remove {stray} first, a past run left it"
+    test = f"{Path(__file__).resolve()}::test_bad_home_and_symlinked_home_are_not_identity_authority"
+    result = subprocess.run(
+        ["uv", "run", "pytest", test, "-q", "-p", "no:cacheprovider"],
+        cwd=root,
+        env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"),
+        capture_output=True,
+        text=True,
+        timeout=120,
+    )
+    assert result.returncode == 0, result.stdout + result.stderr
+    assert not stray.exists()
+
+
 def test_invalid_and_symlinked_job_registry_unknown(job, tmp_path):
     process = job.start("sleep 30")
     path = job.live_record()

Codegraph context
index_state: fresh
checked_at: 2026-12-21T21:34:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the dependents of changed symbols were not listed beyond the diff.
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
