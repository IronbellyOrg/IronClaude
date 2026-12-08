29ad775036e4e93eca92ab2b01d6002553b8ee71
Review one task for spec compliance.

Task brief: ## Task 2: Extend the contract-version test so every accepted version has a recorded passing example

Depends on: Task 1

In `tests/cli/reflect/test_panel_contract_lint.py` add one test, named `test_every_accepted_contract_version_has_a_passing_recorded_example`, that imports `CONTRACT_VERSIONS` from `superclaude.cli.reflect.panel_lint` (the same import that `test_constant_sizes_and_load_bearing_import` at line 107 already uses), runs the lint over a copy of `tests/cli/reflect/fixtures/panel_lint_legacy` for 1.8.0 (the way `test_p1_legacy_fixture_passes` at line 123 does) and over the 1.9.0 contract built the way `test_a_1_9_0_contract_with_finding_counts_passes` at line 165 builds it, and asserts the set of versions exercised equals `set(CONTRACT_VERSIONS)`. Reuse the helpers already in that file; add no fixture. Dependents that must keep working: the other tests of the same file (`test_f3_f4_contract_version` at line 226 and the 1.8.0 test at line 173) and `tests/cli/reflect/test_verdict_mapping.py`, whose expectations stay unchanged.

Acceptance criteria:
- `uv run pytest tests/cli/reflect/test_panel_contract_lint.py -q` passes, including the new test, and its output is appended to `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/ga-run.log`.
- The new test's final assertion compares the exercised versions with `set(CONTRACT_VERSIONS)`, so it would fail if a version were added without an example; `git diff --name-only` shows `src/superclaude/` untouched.
- `git diff --stat` for the test file is under 60 changed lines and `tests/cli/reflect/test_verdict_mapping.py` is unchanged.
Global constraints: ## Constraints

- Allowed changed files: `tests/cli/reflect/test_panel_contract_lint.py` (extend; no new test file, because that file already covers the contract versions), `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`, and this package under `.dev/tasks/`. Total diff under 250 changed lines.
- Edit `src/superclaude/` only, never `.claude/` (not needed here: no source change is planned).
- Read-only on git history: no deletion, move, rebase, cherry-pick or merge of any worktree, branch or of the 13 commits. A "drop" fate is only proposed in the record and waits for the owner's typed go.
- No GitHub write (comment, label, edit, close), no push, no `/sc:pr-submit`: posting the record on issues 997 and 992 and opening the pull request need the owner's typed go in chat and are not part of this plan. Every `gh` read passes `--repo IronbellyOrg/IronClaude`.
- Do not change `tests/cli/reflect/test_verdict_mapping.py`, the reflect contract fields, the tier file or panel templates, and do not comment on or link issue 890 or 550.
- If the G-A gate fails on clean integration, record the failing test ids in the record and stop fixing: fixing is out of scope.
Start sha: 29ad775036e4e93eca92ab2b01d6002553b8ee71
Diff against the start snapshot: Diff (git diff 29ad775036e4e93eca92ab2b01d6002553b8ee71 -- tests/cli/reflect/test_panel_contract_lint.py; the repo is /home/coder/workspaces/worktrees/IronClaude/issue-997). Evidence log: /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/ga-run.log (Task 2 output appended at its end). In this task './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/.
diff --git a/tests/cli/reflect/test_panel_contract_lint.py b/tests/cli/reflect/test_panel_contract_lint.py
index 9ce43e7df..97102c4ff 100644
--- a/tests/cli/reflect/test_panel_contract_lint.py
+++ b/tests/cli/reflect/test_panel_contract_lint.py
@@ -11,6 +11,7 @@ import yaml
 
 from superclaude.cli.reflect import panel_lint as pl
 from superclaude.cli.reflect.contract import _LOAD_BEARING_BOOL_FIELDS
+from superclaude.cli.reflect.panel_lint import CONTRACT_VERSIONS
 
 LEGACY = Path(__file__).parent / "fixtures" / "panel_lint_legacy"
 SKILL = (
@@ -178,6 +179,22 @@ def test_a_recorded_1_8_0_contract_passes_with_or_without_finding_counts(tmp_pat
     assert pl.lint_panel_contract(run, LEGACY_CONTRACT) == []
 
 
+def test_every_accepted_contract_version_has_a_passing_recorded_example(tmp_path):
+    exercised = set()
+    for name, mutate in (
+        ("v180", None),
+        (
+            "v190",
+            lambda c: c.update(contract_version="1.9.0", finding_counts=COUNTS),
+        ),
+    ):
+        run = make(tmp_path, mutate=mutate, name=name)
+        assert pl.lint_panel_contract(run, LEGACY_CONTRACT) == []
+        exercised.add(own(run)["contract_version"])
+    # fails when a version is added to CONTRACT_VERSIONS without an example here
+    assert exercised == set(CONTRACT_VERSIONS)
+
+
 def test_a_1_9_0_contract_with_an_unknown_key_still_fails(tmp_path):
     run = make(
         tmp_path,

Codegraph context: index_state: fresh, checked_at: 2026-12-02T04:18:40Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-997; call codegraph only when index_state: fresh, never to widen scope. Q2b: the diff only adds a test and an import; no symbol of src/ changed, so no dependents outside the diff.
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
