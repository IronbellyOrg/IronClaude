24fc4ed9212cade5d7aa5a8d31a6d6786d25bdf3
Review one task for spec compliance.

Task brief: 
## Task 8: Accept REPO/FOLDER as a worktree selector

Edit scripts/worktree_cleanup.py resolve_selector (lines 4836 to 4853). After the real-path match and the unique folder-name match, also accept REPOFOLDER/WORKTREEFOLDER where REPOFOLDER equals os.path.basename of the worktree's repo_path (case-sensitive) and WORKTREEFOLDER its folder name, with a trailing slash allowed. A bare name that matches several worktrees stays refused with the existing text; two repos with the same base name and the same folder stay ambiguous.

Acceptance criteria:
- tests/worktree_cleanup/test_verbs.py near lines 370 to 378: with repo paths /a/IronFlow and /b/IronOrca and folder issue-5 in both, IronFlow/issue-5 and IronOrca/issue-5 resolve to their own worktree, Iron/issue-5 finds none, IronFlow/issue-5/ works, the bare issue-5 still gives "matches 2 worktrees; give the full path", and two repos with the same base name and the same folder stay ambiguous.
- Through main with the throwaway repo, retire main/done --apply resolves the worktree (ThrowawayRepo.main is named main).

AC ids (in source order):
T8.AC1: tests/worktree_cleanup/test_verbs.py near lines 370 to 378: with repo paths /a/IronFlow and /b/IronOrca and folder issue-5 in both, IronFlow/issue-5 and IronOrca/issue-5 resolve to their own worktree, Iron/issue-5 finds none, IronFlow/issue-5/ works, the bare issue-5 still gives "matches 2 worktrees; give the full path", and two repos with the same base name and the same folder stay ambiguous.
T8.AC2: Through main with the throwaway repo, retire main/done --apply resolves the worktree (ThrowawayRepo.main is named main).
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: 24fc4ed9212cade5d7aa5a8d31a6d6786d25bdf3
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index ef5cb5d75..e052135a6 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -5081,6 +5081,19 @@ def resolve_selector(
         return named[0], ""
     if named:
         return None, f"{selector} matches {len(named)} worktrees; give the full path"
+    # REPO/FOLDER: the repo folder's name and the worktree folder's name, case-sensitive
+    parts = selector.rstrip("/").split("/")
+    if len(parts) == 2 and all(parts):
+        pair = [
+            p
+            for p in found.worktrees
+            if os.path.basename(p[0].repo_path.rstrip("/")) == parts[0]
+            and os.path.basename(p[0].path.rstrip("/")) == parts[1]
+        ]
+        if len(pair) == 1:
+            return pair[0], ""
+        if pair:
+            return None, f"{selector} matches {len(pair)} worktrees; give the full path"
     return None, f"{selector} is not a git worktree of one of our repos"
 
 
diff --git a/tests/worktree_cleanup/test_verbs.py b/tests/worktree_cleanup/test_verbs.py
index 610bdd9c0..234a1a114 100644
--- a/tests/worktree_cleanup/test_verbs.py
+++ b/tests/worktree_cleanup/test_verbs.py
@@ -378,6 +378,37 @@ def test_retire_exit_64_for_unknown_ambiguous_not_removable_or_run_from_inside(
     assert wc.resolve_selector(found, "/b/same")[0] is found.worktrees[1]
 
 
+def test_resolve_selector_accepts_repo_slash_folder(wc):
+    def wt(path, repo):
+        return (wc.GitWorktree(path, repo, "h", "b", False, False, False, False, False), None)  # fmt: skip
+
+    found = wc.Found(
+        [wt("/a/IronFlow-wts/issue-5", "/a/IronFlow"), wt("/b/x/issue-5", "/b/IronOrca")],
+        [], [],
+    )  # fmt: skip
+    assert wc.resolve_selector(found, "IronFlow/issue-5")[0] is found.worktrees[0]
+    assert wc.resolve_selector(found, "IronOrca/issue-5")[0] is found.worktrees[1]
+    assert wc.resolve_selector(found, "IronFlow/issue-5/")[0] is found.worktrees[0]
+    assert wc.resolve_selector(found, "Iron/issue-5")[0] is None
+    assert wc.resolve_selector(found, "ironflow/issue-5")[0] is None  # case-sensitive
+    match, problem = wc.resolve_selector(found, "issue-5")
+    assert match is None and "matches 2 worktrees; give the full path" in problem
+    # two repos with the same base name and the same folder stay ambiguous
+    twin = wc.Found(
+        [wt("/p/one/issue-5", "/p/IronFlow"), wt("/q/two/issue-5", "/q/IronFlow")],
+        [], [],
+    )  # fmt: skip
+    match, problem = wc.resolve_selector(twin, "IronFlow/issue-5")
+    assert match is None and "matches 2 worktrees" in problem
+
+
+def test_retire_accepts_repo_slash_folder_through_main(world):
+    world.add("done")
+    assert world.paths["done"].exists()
+    assert world.run("retire", "main/done", "--apply") == 0
+    assert not world.paths["done"].exists()
+
+
 # -- archive -------------------------------------------------------------------------------------------------
 
 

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
