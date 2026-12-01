af07331c3a3ad0a6e5ac0d8b3250512c21506c20

Review one task for spec compliance.

Task brief: ## Task 3: Add a test that the old immediate-block wording is gone and the lock is never mutated

Depends on: Task 2

In `tests/skills/test_worker_contract.py`, next to `test_contract_states_rule`, add one small test that reads the contract through `_contract()` and asserts that the sentence `reports `blocked` with the path.` is absent from WC-9 and that the phrase `never deletes, moves or edits the lock` appears in the WC-9 section only (the text from the WC-9 heading line up to the next line that starts with `- **WC-`). Add a mutation-negative companion in the same style as `test_rule_check_fails_when_rule_removed`, using the existing `_patched_copy(tmp_path, monkeypatch, text)` helper, that puts the old sentence back and expects the new test's check function to raise `AssertionError`.

Acceptance criteria:
- A new test function in `tests/skills/test_worker_contract.py` fails when the old sentence is put back into the contract, and passes on the contract as edited in Task 1.
- The companion test using `_patched_copy` demonstrates that failure.
- `uv run pytest tests/skills/test_worker_contract.py` passes in full, and `make lint` reports no new ruff finding for the test file.

AC ids, in the order of the Acceptance criteria bullets: T3.AC1, T3.AC2, T3.AC3
Global constraints: 
- Change only the three files named in the tasks. `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` never mention `index.lock`, so leave them alone.
- `src/superclaude/core/WORKER-CONTRACT.md` has no copy under `plugins/` or `.claude/`; it is the only place to edit the rule. Do not touch `src/superclaude/skills/sc-git-protocol/` (its lock refusal stays as it is) and add no lock manager, helper retry or Orca patch.
- Keep every existing WC-9 git-write restriction and the WC-5 mapping of a blocked worker to a failed outcome unchanged.
- Do not lengthen the bound for long hooks and do not add environment changes to Orca calls.
Start sha: af07331c3a3ad0a6e5ac0d8b3250512c21506c20
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 2007b3166..896593bda 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -1063,6 +1063,31 @@ def test_contract_states_rule(rule):
     _check_rule(_contract(), rule)
 
 
+_OLD_LOCK_SENTENCE = "reports `blocked` with the path."
+_LOCK_NO_MUTATION = "never deletes, moves or edits the lock"
+
+
+def _wc9_section(text: str) -> str:
+    lines = text.splitlines()
+    start = next(i for i, ln in enumerate(lines) if ln.startswith("- **WC-9."))
+    end = next(
+        (i for i in range(start + 1, len(lines)) if lines[i].startswith("- **WC-")),
+        len(lines),
+    )
+    return "\n".join(lines[start:end])
+
+
+def _check_wc9_lock_wording(text: str) -> None:
+    section = _wc9_section(text)
+    assert _OLD_LOCK_SENTENCE not in section, "WC-9 still blocks at once on index.lock"
+    assert section.count(_LOCK_NO_MUTATION) == 1, "WC-9 lost the no-mutation lock rule"
+    assert text.count(_LOCK_NO_MUTATION) == 1, "no-mutation lock rule is outside WC-9"
+
+
+def test_wc9_index_lock_wording_is_bounded_wait():
+    _check_wc9_lock_wording(_contract())
+
+
 def test_never_as_worker_list_names_every_listed_command():
     _check_never_as_worker(_contract())
 
@@ -1297,6 +1322,21 @@ def test_rule_check_fails_when_rule_removed(rule, tmp_path, monkeypatch):
         _check_rule(_contract(), rule)
 
 
+def test_wc9_lock_check_fails_when_old_sentence_returns(tmp_path, monkeypatch):
+    text = _contract()
+    # end of the WC-9 private-index sub-bullet, inside WC-9
+    anchor = "its revert stay allowed."
+    assert text.count(anchor) == 1
+    _check_wc9_lock_wording(text)
+    patched = text.replace(
+        anchor,
+        f"{anchor} A worker that finds `index.lock` in its worktree {_OLD_LOCK_SENTENCE}",
+    )
+    _patched_copy(tmp_path, monkeypatch, patched)
+    with pytest.raises(AssertionError):
+        _check_wc9_lock_wording(_contract())
+
+
 _S12_ROW = "| S12 API-error halt |"
 _S13_ROW = "| S13 hook cap reached |"
 
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t3-test.log ---
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.1.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-446
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.1.0
collected 829 items

tests/skills/test_worker_contract.py ................................... [  4%]
........................................................................ [ 12%]
........................................................................ [ 21%]
........................................................................ [ 30%]
........................................................................ [ 38%]
........................................................................ [ 47%]
........................................................................ [ 56%]
........................................................................ [ 65%]
........................................................................ [ 73%]
........................................................................ [ 82%]
........................................................................ [ 91%]
........................................................................ [ 99%]
..                                                                       [100%]

============================= 829 passed in 1.88s ==============================
rc=0
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t3-new-tests.log ---
tests/skills/test_worker_contract.py::test_wc9_index_lock_wording_is_bounded_wait PASSED [ 50%]
tests/skills/test_worker_contract.py::test_wc9_lock_check_fails_when_old_sentence_returns PASSED [100%]
====================== 2 passed, 827 deselected in 0.26s =======================
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t3-lint.log ---
🔍 Checking architecture policy compliance...

=== Check 1/2: Bidirectional Command ↔ Skill Links ===
  ✅ [Check 1]: adversarial → sc-adversarial-protocol
  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
  ✅ [Check 1]: closeout → sc-closeout-protocol
  ✅ [Check 1]: git → sc-git-protocol
  ✅ [Check 1]: graph → sc-graph-protocol
  ✅ [Check 1]: impact → sc-impact-protocol
  ✅ [Check 1]: implement → sc-implement-protocol
  ✅ [Check 1]: init-lite → sc-init-lite-protocol
  ✅ [Check 1]: issue → sc-issue-protocol
  ✅ [Check 1]: pm → sc-pm-protocol
  ✅ [Check 1]: post-release → sc-post-release-protocol
  ✅ [Check 1]: pr-submit → sc-pr-submit-protocol
  ✅ [Check 1]: recommend → sc-recommend (utility skill; no -protocol suffix)
  ✅ [Check 1]: reflect → sc-reflect-protocol
  ✅ [Check 1]: release-split → sc-release-split-protocol
  ✅ [Check 1]: swarm-wizard → sc-swarm-wizard-protocol
  ✅ [Check 1]: sweep → sc-sweep-protocol
  ✅ [Check 1]: task → sc-task-protocol
  ✅ [Check 1]: troubleshoot → sc-troubleshoot-protocol
  ✅ [Check 1]: validate-tests → sc-validate-tests-protocol
  ✅ [Check 1]: workflow → sc-workflow-protocol
  ✅ [Check 2]: sc-adversarial-protocol ← adversarial.md
  ✅ [Check 2]: sc-auggie-review-protocol ← auggie-review.md
  ✅ [Check 2]: sc-brainstorm-protocol ← brainstorm.md
  ✅ [Check 2]: sc-cleanup-audit-protocol ← cleanup-audit.md
  ✅ [Check 2]: sc-cli-eval-protocol ← cli-eval.md
  ✅ [Check 2]: sc-closeout-protocol ← closeout.md
  ✅ [Check 2]: sc-git-protocol ← git.md
  ✅ [Check 2]: sc-graph-protocol ← graph.md
  ✅ [Check 2]: sc-impact-protocol ← impact.md
  ✅ [Check 2]: sc-implement-protocol ← implement.md
  ✅ [Check 2]: sc-init-lite-protocol ← init-lite.md
  ✅ [Check 2]: sc-issue-protocol ← issue.md
  ✅ [Check 2]: sc-pm-protocol ← pm.md
  ✅ [Check 2]: sc-post-release-protocol ← post-release.md
  ✅ [Check 2]: sc-pr-submit-protocol ← pr-submit.md
  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
  ✅ [Check 2]: sc-task-protocol ← task.md
  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
  ✅ [Check 2]: sc-workflow-protocol ← workflow.md

=== Check 3/4: Command Size Limits ===
  ⚠️  WARN [Check 3]: brainstorm.md (214 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: reflect.md (315 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: spec-panel.md (488 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: troubleshoot.md (226 lines, warn threshold 200)

=== Check 6: Activation Section Present (for paired commands) ===
  ✅ [Check 6]: adversarial.md has ## Activation
  ✅ [Check 6]: auggie-review.md has ## Activation
  ✅ [Check 6]: brainstorm.md has ## Activation
  ✅ [Check 6]: cleanup-audit.md has ## Activation
  ✅ [Check 6]: cli-eval.md has ## Activation
  ✅ [Check 6]: closeout.md has ## Activation
  ✅ [Check 6]: git.md has ## Activation
  ✅ [Check 6]: graph.md has ## Activation
  ✅ [Check 6]: impact.md has ## Activation
  ✅ [Check 6]: implement.md has ## Activation
  ✅ [Check 6]: init-lite.md has ## Activation
  ✅ [Check 6]: issue.md has ## Activation
  ✅ [Check 6]: pm.md has ## Activation
  ✅ [Check 6]: post-release.md has ## Activation
  ✅ [Check 6]: pr-submit.md has ## Activation
  ✅ [Check 6]: reflect.md has ## Activation
  ✅ [Check 6]: release-split.md has ## Activation
  ✅ [Check 6]: swarm-wizard.md has ## Activation
  ✅ [Check 6]: sweep.md has ## Activation
  ✅ [Check 6]: task.md has ## Activation
  ✅ [Check 6]: troubleshoot.md has ## Activation
  ✅ [Check 6]: validate-tests.md has ## Activation
  ✅ [Check 6]: workflow.md has ## Activation

=== Check 8: Skill Frontmatter Completeness ===
  ✅ [Check 8]: sc-adversarial-protocol frontmatter complete
  ✅ [Check 8]: sc-auggie-review-protocol frontmatter complete
  ✅ [Check 8]: sc-brainstorm-protocol frontmatter complete
  ✅ [Check 8]: sc-cleanup-audit-protocol frontmatter complete
  ✅ [Check 8]: sc-cli-eval-protocol frontmatter complete
  ✅ [Check 8]: sc-closeout-protocol frontmatter complete
  ✅ [Check 8]: sc-git-protocol frontmatter complete
  ✅ [Check 8]: sc-graph-protocol frontmatter complete
  ✅ [Check 8]: sc-impact-protocol frontmatter complete
  ✅ [Check 8]: sc-implement-protocol frontmatter complete
  ✅ [Check 8]: sc-init-lite-protocol frontmatter complete
  ✅ [Check 8]: sc-issue-protocol frontmatter complete
  ✅ [Check 8]: sc-pm-protocol frontmatter complete
  ✅ [Check 8]: sc-post-release-protocol frontmatter complete
  ✅ [Check 8]: sc-pr-submit-protocol frontmatter complete
  ✅ [Check 8]: sc-reflect-protocol frontmatter complete
  ✅ [Check 8]: sc-release-split-protocol frontmatter complete
  ✅ [Check 8]: sc-swarm-wizard-protocol frontmatter complete
  ✅ [Check 8]: sc-sweep-protocol frontmatter complete
  ✅ [Check 8]: sc-task-protocol frontmatter complete
  ✅ [Check 8]: sc-troubleshoot-protocol frontmatter complete
  ✅ [Check 8]: sc-validate-tests-protocol frontmatter complete
  ✅ [Check 8]: sc-workflow-protocol frontmatter complete

=== Check 9: Protocol Naming Consistency ===
  ✅ [Check 9]: sc:adversarial-protocol ends in -protocol
  ✅ [Check 9]: sc:auggie-review-protocol ends in -protocol
  ✅ [Check 9]: sc:brainstorm-protocol ends in -protocol
  ✅ [Check 9]: sc:cleanup-audit-protocol ends in -protocol
  ✅ [Check 9]: sc:cli-eval-protocol ends in -protocol
  ✅ [Check 9]: sc:closeout-protocol ends in -protocol
  ✅ [Check 9]: sc:git-protocol ends in -protocol
  ✅ [Check 9]: sc:graph-protocol ends in -protocol
  ✅ [Check 9]: sc:impact-protocol ends in -protocol
  ✅ [Check 9]: sc:implement-protocol ends in -protocol
  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
  ✅ [Check 9]: sc:issue-protocol ends in -protocol
  ✅ [Check 9]: sc:pm-protocol ends in -protocol
  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
  ✅ [Check 9]: sc:task-protocol ends in -protocol
  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
  ✅ [Check 9]: sc:workflow-protocol ends in -protocol

=== Check 10: Workspace Suffix Blocklist ===
  ✅ [Check 10]: no *-workspace directories under .claude/skills/

=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
  ✅ [Check 11]: no contract-constant duplications

=== Checks 5/7: NEEDS DESIGN (skipped) ===
  ℹ️  Check 5 (inline protocol detection) — pending design
  ℹ️  Check 7 (activation references correct skill) — pending design

=== Summary ===
  Errors:   0
  Warnings: 4
  ✅ PASS — architecture policy compliant (4 warning(s))
Running linter...
uv run ruff check .
All checks passed!
rc=0

Codegraph context
index_state=fresh checked_at=2026-12-01T08:56:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-446 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-446
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. The task adds new functions only (_wc9_section, _check_wc9_lock_wording, test_wc9_index_lock_wording_is_bounded_wait, test_wc9_lock_check_fails_when_old_sentence_returns) and reuses _contract (tests/skills/test_worker_contract.py:887) and _patched_copy (tests/skills/test_worker_contract.py:1221); no existing symbol's definition or signature changed, so there are no dependents outside the diff.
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
