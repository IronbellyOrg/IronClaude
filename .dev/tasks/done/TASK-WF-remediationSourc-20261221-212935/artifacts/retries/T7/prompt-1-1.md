64b8a6c5f3dcbac6f9ada210965f8cf842c46543
Review one task for spec compliance.

Task brief: 
## Task 7: Name the --as route in the changed-tracked-files refusal

Edit scripts/worktree_cleanup.py _rule5 (lines 2185 to 2206). When there is no reason (not i.reason), append "; --as <label> saves them as a patch" to the changed-tracked-files refusal produced at lines 2189 to 2190 (the text is the same for list, archive, retire and prune, which cannot pass --as; that cost is accepted). The words must avoid the list in tests/worktree_cleanup/test_safety.py lines 28 to 31.

Acceptance criteria:
- test_changed_tracked_files_message_names_as asserts _rule5 returns "2 changed tracked files; --as <label> saves them as a patch" with no reason and decide(...).unread is False.
- The exact-text assertions are updated: tests/worktree_cleanup/test_rules.py lines 121, 596 (checked at 610) and 997, tests/worktree_cleanup/test_removal.py line 291; the substring checks at tests/worktree_cleanup/test_verbs.py line 406 and test_pipeline.py line 171 pass unchanged.

AC ids (in source order):
T7.AC1: test_changed_tracked_files_message_names_as asserts _rule5 returns "2 changed tracked files; --as <label> saves them as a patch" with no reason and decide(...).unread is False.
T7.AC2: The exact-text assertions are updated: tests/worktree_cleanup/test_rules.py lines 121, 596 (checked at 610) and 997, tests/worktree_cleanup/test_removal.py line 291; the substring checks at tests/worktree_cleanup/test_verbs.py line 406 and test_pipeline.py line 171 pass unchanged.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: 64b8a6c5f3dcbac6f9ada210965f8cf842c46543
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index c6383c8b6..ef5cb5d75 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -2414,7 +2414,8 @@ def _rule5(i: RuleInputs) -> str | None:
     if s is None:
         return "ignored local state: git status could not be read"
     if s.changed_tracked and not i.reason:  # under a reason they are saved as patches
-        return f"{_plural(len(s.changed_tracked), 'changed tracked file')}"
+        changed = _plural(len(s.changed_tracked), "changed tracked file")
+        return f"{changed}; --as <label> saves them as a patch"
     if s.untracked_outside_dev:
         return f"{_plural(len(s.untracked_outside_dev), 'untracked file')} outside .dev"
     if s.ignored_unknown:
diff --git a/tests/worktree_cleanup/test_removal.py b/tests/worktree_cleanup/test_removal.py
index d19d51e82..ac976307c 100644
--- a/tests/worktree_cleanup/test_removal.py
+++ b/tests/worktree_cleanup/test_removal.py
@@ -288,7 +288,10 @@ def test_a_tracked_edit_or_a_commit_after_the_pull_request_does_nothing(wc, setu
     edit = setup_orca.case.path / "README.md"
     edit.write_text("edited\n", encoding="utf-8")
     done = setup_orca.remove()
-    assert (done.status, done.reason) == ("kept", "1 changed tracked file")
+    assert (done.status, done.reason) == (
+        "kept",
+        "1 changed tracked file; --as <label> saves them as a patch",
+    )
     assert (
         setup_orca.runner.commands == [] and setup_orca.orca_calls == []
     )  # no archive, close or clear
diff --git a/tests/worktree_cleanup/test_rules.py b/tests/worktree_cleanup/test_rules.py
index cfec4b755..87f23e7bd 100644
--- a/tests/worktree_cleanup/test_rules.py
+++ b/tests/worktree_cleanup/test_rules.py
@@ -118,7 +118,11 @@ def case(wc, good, name):
             4, "issue lookup failed: o/r#4",
         ),
         "issue-missing": (dataclasses.replace(good, issues=None), 4, "issue lookup failed"),
-        "changed": (s(changed_tracked=["a", "b"]), 5, "2 changed tracked files"),
+        "changed": (
+            s(changed_tracked=["a", "b"]),
+            5,
+            "2 changed tracked files; --as <label> saves them as a patch",
+        ),
         "untracked": (s(untracked_outside_dev=["a"]), 5, "1 untracked file outside .dev"),
         "ignored-local": (s(ignored_unknown=[".env", "x.key"]), 5, "ignored local state: .env, x.key"),
         "state-unread": (with_facts(wc, good, state=None), 5, "ignored local state: git status could not be read"),
@@ -593,7 +597,10 @@ def test_idle_six_days_and_created_three_days_ago(wc, runner_cls, throwaway_repo
 @pytest.mark.parametrize(
     "mutate,reason",
     [
-        (lambda p: write(p / "README.md", "edited\n"), "1 changed tracked file"),
+        (
+            lambda p: write(p / "README.md", "edited\n"),
+            "1 changed tracked file; --as <label> saves them as a patch",
+        ),
         (lambda p: write(p / "loose.txt"), "1 untracked file outside .dev"),
         (
             lambda p: write(p / ".env", "NAME=placeholder\n"),
@@ -1101,10 +1108,23 @@ def test_without_a_reason_rule_3_ignores_the_local_count(wc, good):
     assert wc.decide(inp).decision == "removable"
 
 
+def test_changed_tracked_files_message_names_as(wc, good):
+    inp = with_facts(wc, good, state=state(wc, changed_tracked=["a", "b"]))
+    assert (
+        wc._rule5(inp) == "2 changed tracked files; --as <label> saves them as a patch"
+    )
+    assert wc.decide(inp).unread is False
+    # under a reason the edits are saved as patches, so there is no refusal to explain
+    assert wc._rule5(reasoned(wc, inp, "abandoned")) is None
+
+
 def test_rule_5_under_a_reason_accepts_tracked_edits_but_nothing_else(wc, good):
     edited = with_facts(wc, good, state=state(wc, changed_tracked=["a", "b"]))
     assert wc.decide(reasoned(wc, edited, "abandoned")).decision == "removable"
-    assert wc.decide(dataclasses.replace(edited)).reason == "2 changed tracked files"
+    assert (
+        wc.decide(dataclasses.replace(edited)).reason
+        == "2 changed tracked files; --as <label> saves them as a patch"
+    )
     for change, reason in (
         ({"untracked_outside_dev": ["x"]}, "1 untracked file outside .dev"),
         ({"ignored_unknown": [".env"]}, "ignored local state: .env"),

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
