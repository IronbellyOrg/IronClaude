e1d605184f1cd1adc83bafa47e536a5fb08fd24c
Review one task for spec compliance.

Task brief: ## Task 3: Refuse a regeneration that raises the label to Simple

Depends on: Task 2

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.2 (Regeneration). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; test in `tests/skills/test_workflow_remediation.py`.

Regeneration builds a new package without calling `place` (`refs/remediation.md` lines 109-112), so the label can change there. In `mark` (lines 900-970), in the regenerate branch that runs when `--supersedes`, `--route regenerate` and `--finding-counts` are given (lines 932-953), after `tasks_dir` is known (line 944): read the new package's `source.md` and the superseded package's `source.md` (found in `archive/` and then `to-do/`, as the `regenerations` lookup does at lines 946-952) with `_read_source_text` of Task 2 and parse each with `_complexity`, and refuse with `E-REMEDIATE-SOURCE` when the new value is true and the old value is false. A missing source file counts as false. A lowered or dropped label is accepted. Copy `remediate.py` to its plugin twin. `mark` has one caller, `main` (line 2045); the other keys `mark` writes are unchanged.

Test `test_mark_regenerate_refuses_label_raised_to_simple`: old package labelled complex and new package labelled simple gives `E-REMEDIATE-SOURCE` and writes nothing; the reverse (old simple, new complex) and equal labels are accepted.

Acceptance criteria:
- The new test passes and fails on the unchanged file (no check exists), and the existing `mark` tests still pass.
- A refused call leaves the new package's `return-contract.yaml` byte-identical to its state before the call.
- The plugin twin of `remediate.py` is byte-equal to the source file.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:900

AC ids (source order):
T3.AC1: The new test passes and fails on the unchanged file (no check exists), and the existing `mark` tests still pass.
T3.AC2: A refused call leaves the new package's `return-contract.yaml` byte-identical to its state before the call.
T3.AC3: The plugin twin of `remediate.py` is byte-equal to the source file.
T3.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:900
Global constraints: ## Constraints
- Keep the owner's stop of 2026-12-14 exactly as it is: route row R0, `mark --review-fail` writing `review_verdict: FAIL`, the gate refusal and the `/sc:implement` refusal. The proposal to replace the stop with a handoff (Option 3B in `./source.md` section 5) is an open owner decision (D-1) that Task 7 records in `refs/remediation.md`; no task builds it. No task changes `route`, `_gate_package` or `gate` in `remediate.py`.
- Keep the blocking categories Decision, Missing and Safety, the cap of 3 fix cycles and `contract_version: "1.1"`. A `Blocking (Safety):` finding is never regraded or downgraded. No key is added to any `return-contract.yaml`.
- `./source.md` section "Revision 1" wins over the earlier sections of that file where they differ: it fixes the state where route row R1 decides alone (Task 6), the front-matter `slug:` line in `changed_sections` (Task 1), the final-review brief (Task 8) and the Safety lookup (Task 5).
- Edit product files only under `src/superclaude/`, `plugins/superclaude/` and `tests/`. Anything under `.claude/` is a generated mirror: never edit it by hand and never stage it. Evidence a task owns goes under `./artifacts/` of this package.
- Every task that edits a file of `src/superclaude/skills/sc-workflow-protocol/` (or `managed-workspace.md`, the shared review prompt) copies the changed file byte for byte to its twin under `plugins/superclaude/` in the same task, because byte-equality tests (`tests/skills/test_workflow_remediation.py` near lines 2974 and 3630, `tests/commands/test_workflow_command.py` near lines 84 and 93) fail on any difference. `src/superclaude/agents/reflect-reviewer.md` has no plugin twin and none is created.
- Files outside the issue's allowed paths (the workflow skill folder and the three test files `tests/skills/test_workflow_remediation.py`, `tests/skills/test_plan_gate.py`, `tests/agents/test_workflow_reviser_readonly.py`) are: the plugin twins, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, and everything in Phase 5 and Task 14. Decision D-3 of `./source.md` is given by the owner's approval of this plan: the approval request names D-3 and waits for the owner's own go. Without that go, stop before Task 1 and report: every skill-folder edit needs its plugin twin, and the twin tests fail without it.
- Word-for-word texts that tasks insert are in `./artifacts/required-texts.md`, sections T-R1 to T-R7. Insert them unchanged.
- Open owner decisions that stay open and are not decided by any task: D-1 replace the stop with a handoff; D-2 accept that a rule-2 finding takes a Medium pass and a final review, so "passes with notes" is not delivered as worded; D-4 the narrower after-merge definition; D-5 a separate sweep issue for the stale "cap of 2 fix cycles" line (the line is left alone; it is pinned verbatim in 14 files). Two consequences of D-2 are stated here for the owner: a `regraded` prior is not standing, so a blocker that already repeated is not stopped by row R0; and a regraded blocker whose route prints `none` (the Medium pass already used, or `--medium` 0) is only listed under `unresolved`, not repaired.
- Full test runs: run `make test` once, alone, in the background, wait on that process with a bounded wait, and keep only its summary line and its failure lines under `./artifacts/` (never the whole verbose log). Fix a red gate by fixing the environment first: `make sync-dev`, `uv sync --extra dev`, and `chmod 755` on scripts that git records as 755. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named in the evidence file.
- The recorded first-review runs named in `./source.md` section 7 call live models and are not run by this plan; Task 14 creates their suite files and the coordinator runs them.
- Run every Python command with `uv run`.
Start sha: e1d605184f1cd1adc83bafa47e536a5fb08fd24c
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index 15c21f3d2..f7beded61 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -972,6 +972,20 @@ def mark(
         # counter is looked up in the sibling archive/ and then to-do/ (a missing package
         # or key counts as 0; a malformed counter refuses)
         tasks_dir = pkg.resolve().parent.parent
+        # a regeneration builds a new package without `place`, so the Simple label could be
+        # raised there: refuse a new Simple label over an old one that is not Simple (a missing
+        # source.md counts as not Simple; a lowered or dropped label is accepted)
+        old_simple = False
+        for state in ("archive", "to-do"):
+            if (tasks_dir / state / supersedes).is_dir():
+                old_simple = _complexity(_read_source_text(tasks_dir / state / supersedes))
+                break
+        if _complexity(_read_source_text(pkg)) and not old_simple:
+            _fail(
+                "E-REMEDIATE-SOURCE",
+                f"{pkg.name}: a regeneration may not raise the Simple label of source.md "
+                f"(the superseded package {supersedes} is not Simple)",
+            )
         previous = 0
         for state in ("archive", "to-do"):
             found = _read_regenerations(
diff --git a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index 15c21f3d2..f7beded61 100644
--- a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -972,6 +972,20 @@ def mark(
         # counter is looked up in the sibling archive/ and then to-do/ (a missing package
         # or key counts as 0; a malformed counter refuses)
         tasks_dir = pkg.resolve().parent.parent
+        # a regeneration builds a new package without `place`, so the Simple label could be
+        # raised there: refuse a new Simple label over an old one that is not Simple (a missing
+        # source.md counts as not Simple; a lowered or dropped label is accepted)
+        old_simple = False
+        for state in ("archive", "to-do"):
+            if (tasks_dir / state / supersedes).is_dir():
+                old_simple = _complexity(_read_source_text(tasks_dir / state / supersedes))
+                break
+        if _complexity(_read_source_text(pkg)) and not old_simple:
+            _fail(
+                "E-REMEDIATE-SOURCE",
+                f"{pkg.name}: a regeneration may not raise the Simple label of source.md "
+                f"(the superseded package {supersedes} is not Simple)",
+            )
         previous = 0
         for state in ("archive", "to-do"):
             found = _read_regenerations(
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 0dfc129d6..c07fcfb49 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -1594,6 +1594,29 @@ def _regenerate(pkg):
     return (pkg / "return-contract.yaml").read_text()
 
 
+def test_mark_regenerate_refuses_label_raised_to_simple(repo):
+    old = _superseded(repo, "archive", BASE_CONTRACT)
+    pkg = make_pkg(repo)
+    _set_label(old, "complex")
+    _set_label(pkg, "simple")
+    before = (pkg / "return-contract.yaml").read_bytes()
+    with pytest.raises(rm.RemediateError) as exc:
+        rm.mark(pkg, supersedes=OLDER, route_name="regenerate", finding_counts=COUNTS)
+    assert exc.value.code == "E-REMEDIATE-SOURCE"
+    assert (pkg / "return-contract.yaml").read_bytes() == before  # nothing written
+    # a missing source.md of the superseded package counts as not Simple
+    (old / "source.md").unlink()
+    with pytest.raises(rm.RemediateError):
+        rm.mark(pkg, supersedes=OLDER, route_name="regenerate", finding_counts=COUNTS)
+    assert (pkg / "return-contract.yaml").read_bytes() == before
+    # the reverse and equal labels are accepted
+    for old_label, new_label in (("simple", "complex"), ("simple", "simple"), ("complex", "complex")):
+        _set_label(old, old_label)
+        _set_label(pkg, new_label)
+        (pkg / "return-contract.yaml").write_bytes(before)
+        assert "remediation_route: regenerate" in _regenerate(pkg)
+
+
 def test_mark_regenerate_counts_one_from_an_old_contract_without_the_key(repo):
     _superseded(repo, "archive", BASE_CONTRACT)
     assert "regenerations: 1" in _regenerate(make_pkg(repo, contract=None))

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor plus codegraph; context only):
- mark (remediate.py): one caller, main (the `mark` subcommand lambda); its argument list and the keys it writes are unchanged. The new check sits in the regenerate branch only, before the single contract write at the end of mark, so a refusal writes nothing.
- _complexity and _read_source_text are the Task 2 helpers; no other symbol changed.
- Plugin twin plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py is in the touched set and byte-equal.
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
