adfbda69dbff816bd508803ad1db03288b860d08
Review one task for spec compliance.

Task brief: ## Task 2: Add the package absence test and the install omission test

Depends on: Task 1

Covers: REQ-1583003

In `tests/unit/test_cli_install.py` add two tests and one literal `RETIRED = "documents/skill_template.md"`. Place the first as a module-level function beside the package-resource tests (the class `TestInstalledPackageResources`, which ends at line 869) and the second after the body of `test_installer_copies_baseline_resources_to_isolated_target` (the function starts at line 1005 and its body ends at line 1013). The module must stay free of Git and of checkout paths (its docstring, lines 9 to 11, says it also runs outside the checkout against an installed wheel).

The first test, `test_retired_skill_template_not_packaged`, collects violations in one list and asserts the list is empty: `RETIRED` is in `templates_mod.list_available_templates()`; `(PKG / "templates" / RETIRED).exists()`; `(src_root / "superclaude" / "templates" / RETIRED).exists()` with `src_root = _force_include_roots()[0]`; `RETIRED` is in `_PACKAGE_RESOURCES["templates"]`. The second, `test_template_install_omits_retired_skill_template(tmp_path)`, calls the existing helper `_install_templates(tmp_path / "t")` (line 957, which forces the install and returns the result, the target and the baseline list) and unpacks `(success, message), root, expected`. It collects violations in one list and asserts the list is empty: the install did not succeed (name the message), `RETIRED` is in `expected`, `(root / RETIRED).exists()`. Then, as its last step, it calls `_assert_present(root, expected)` so an empty or broken install cannot satisfy the absence. Collecting the violations means a red run on the unchanged tree reaches every surface, the installed file included. Reuse `_assert_present` (line 456) and the autouse `_isolated_home` fixture (line 464); add no `force=False` case, no private-copy test, no registry and no matcher test.

Acceptance criteria:
- T2.AC1: Both tests exist with those names in `tests/unit/test_cli_install.py`, use only the imported package, `_force_include_roots`, `_PACKAGE_RESOURCES`, `_install_templates` and `_assert_present`, and the file has no new import of `subprocess` or `git`.
- T2.AC2: Red run before any deletion: `uv run pytest tests/unit/test_cli_install.py -k "retired_skill_template or omits_retired" -q` fails, and the failure lines and the summary line (no more) are saved in `./artifacts/t2-red.log`. Each failure is an assertion that names the still-shipped path or the baseline entry (the file exists, is listed, was written by the installer, and line 302 still names it); no failure is an import, collection or fixture error.
- T2.AC3: The existing tests of the module still pass on the unchanged tree: `uv run pytest tests/unit/test_cli_install.py -q -k "not retired_skill_template and not omits_retired"` prints only passes.
- T2.AC4: A regression check that fails against the unchanged old state is in place for the package and the installation: the new tests fail now and are the proof after the cleanup.
(AC ids: T2.AC1 to T2.AC4; the plan file is .dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/TASK-WF-designSpec-20261222-091641.md)
Global constraints: ## Constraints

- Delete, do not replace. No new starter, redirect stub, alias or migration is added. No installer module changes: `src/superclaude/cli/install_templates.py`, `src/superclaude/cli/install_retired_files.py`, `pyproject.toml` and `Makefile` stay as they are. The retire step covers commands, skills and agents only, so an installed `~/.claude/templates/documents/skill_template.md` on upgraded workspaces stays; that is an accepted risk.
- Files this plan may change: `src/superclaude/templates/documents/skill_template.md` (deleted), `tests/skills/test_review_severity_rule.py`, `tests/skills/fixtures/review_severity_cap_edits.yaml`, `tests/skills/fixtures/review_severity_sweep_edits.yaml`, `tests/unit/test_cli_install.py`, `docs/developer-guide/review-severity-rule.md`; and only with the owner's yes: `.dev/review-severity-rule/cap-edits.yaml`, `.dev/review-severity-rule/sweep-edits.yaml` (owner decision 1) and `CHANGELOG.md` (owner decision 2).
- Not edited: `docs/developer-guide/agent-dispositions.md` (frozen audit snapshot), `docs/releases/v6.1.0.md` (published release record), the six install transcripts under `docs/testing/`, every other `.dev/` record, and the three held stage 4 records of issue 552 (the older and the revised plan `TASK-WF-blockerStage4-20261116-030206` and `TASK-WF-blockerStage4-20261117-170451` and the request `stage4-request.md` of the `BLOCKER-CLASSIFICATION-PROGRAM-20261115` folder): they check text inside the template, their review-cap check already prints 0 on today's tree, and issue 552 is closed with stage 4 held. They stay unchanged; their disposition goes into the reason text of the `.dev/tasks/` scan key and into the retirement evidence file.
- Issue 1572 (the skill creator, assigned to another person) is not touched in any way. Its work in progress could not be read when this plan was written. If it turns out to load, copy or name the old template, stop and record that as an open owner decision; nothing in this plan edits its files.
- Order matters. The new tests are added and run red before the template is deleted. The template is deleted (by `git rm` or plain removal) before the first `make sync-dev` of the implementation, because `make sync-dev` copies but never deletes and a leftover ignored copy `.claude/templates/documents/skill_template.md` makes `make verify-sync` fail (Makefile reverse loop) and with it `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero` inside `make test`. Never stage `.claude/` copies.
- The literal `skill_template.md` stays a plain string literal in the scan needle and in the absence test; never build it from pieces, or the exact scan keys of those two files go stale.
- Red evidence must come from assertion failures. An import error, collection error or missing fixture is not a valid red run.
- Test evidence goes under `./artifacts/`, the `artifacts/` folder of this plan's own package (never the project-root `artifacts/` folder). For any full test run keep only the summary line and the failure lines (issue 1591), never a whole verbose log.
- Environment: fix a red gate by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as 755), then run one full test run alone, in the background. When waiting on that run, wait on the process itself or bound the wait; a wait loop on a marker line must also stop when the test process is gone. A failure that remains must be shown to fail identically on a clean copy of `origin/integration` and be named in the evidence file.
- If the session's launch guard blocks a command that names a `.claude` path, check or remove the one generated file through the file tools or end the message with a `DECISION NEEDED:` line naming that exact file; never widen the removal to the directory.
- Plain English, no em or en dashes in any changed text (guide row, changelog bullet, test docstrings and comments).
Start sha: adfbda69dbff816bd508803ad1db03288b860d08
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t2-red.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t2-red.log
new file mode 100644
index 000000000..39e7dcdd7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t2-red.log
@@ -0,0 +1,5 @@
+E   AssertionError: ['listed as an installable template: documents/skill_template.md', 'present in the package: /home/coder/workspaces/worktrees/IronClaude/issue-1583/src/superclaude/templates/documents/skill_template.md', 'present in the force-included copy: /home/coder/workspaces/worktrees/IronClaude/issue-1583/src/superclaude/templates/documents/skill_template.md', 'still named in the install baseline: documents/skill_template.md']
+E   AssertionError: ['the baseline list still expects documents/skill_template.md', 'the installer wrote /tmp/pytest-of-coder/pytest-1853/test_template_install_omits_re0/t/documents/skill_template.md']
+FAILED tests/unit/test_cli_install.py::test_retired_skill_template_not_packaged - AssertionError: ['listed as an installable template: documents/skill_template.md', 'present in the package: /home/coder/workspaces/worktrees/IronClaude/issue-1583/src/superclaude/templates/documents/skill_template.md', 'present in the force-included copy: /home/coder/workspaces/worktrees/IronClaude/issue-1583/src/superclaude/templates/documents/skill_template.md', 'still named in the install baseline: documents/skill_template.md']
+FAILED tests/unit/test_cli_install.py::test_template_install_omits_retired_skill_template - AssertionError: ['the baseline list still expects documents/skill_template.md', 'the installer wrote /tmp/pytest-of-coder/pytest-1853/test_template_install_omits_re0/t/documents/skill_template.md']
+======================= 2 failed, 95 deselected in 1.41s =======================
diff --git a/tests/unit/test_cli_install.py b/tests/unit/test_cli_install.py
index c80506c47..a651a4f3b 100644
--- a/tests/unit/test_cli_install.py
+++ b/tests/unit/test_cli_install.py
@@ -869,6 +869,27 @@ class TestInstalledPackageResources:
             _assert_present(tmp_path, ["present.md", "absent.md"])
 
 
+# The skill starter retired by issue 1583. It must stay out of every shipped
+# location and out of the baseline table above.
+RETIRED = "documents/skill_template.md"
+
+
+def test_retired_skill_template_not_packaged():
+    """The retired skill starter is not listed, not on disk and not in the baseline."""
+    src_root, _plugins_root = _force_include_roots()
+    violations = []
+    if RETIRED in templates_mod.list_available_templates():
+        violations.append(f"listed as an installable template: {RETIRED}")
+    if (PKG / "templates" / RETIRED).exists():
+        violations.append(f"present in the package: {PKG / 'templates' / RETIRED}")
+    duplicate = src_root / "superclaude" / "templates" / RETIRED
+    if duplicate.exists():
+        violations.append(f"present in the force-included copy: {duplicate}")
+    if RETIRED in _PACKAGE_RESOURCES["templates"]:
+        violations.append(f"still named in the install baseline: {RETIRED}")
+    assert not violations, violations
+
+
 # Installer source lookups and the package-relative path each must resolve to.
 _RESOLVERS = {
     "core": (core_mod._get_core_source, "core"),
@@ -1013,6 +1034,20 @@ def test_installer_copies_baseline_resources_to_isolated_target(
     assert list(_isolated_home.iterdir()) == [], "installer wrote into HOME"
 
 
+def test_template_install_omits_retired_skill_template(tmp_path):
+    """A forced template install neither expects nor writes the retired skill starter."""
+    (success, message), root, expected = _install_templates(tmp_path / "t")
+    violations = []
+    if success is not True:
+        violations.append(f"the template install did not succeed: {message}")
+    if RETIRED in expected:
+        violations.append(f"the baseline list still expects {RETIRED}")
+    if (root / RETIRED).exists():
+        violations.append(f"the installer wrote {root / RETIRED}")
+    assert not violations, violations
+    _assert_present(root, expected)
+
+
 # Module seam each installer uses to find its source, and a call that must fail
 # (not skip) when that source is missing.
 _MISSING_SOURCE = {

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
