937d30405cd7903676d2e1caa546930adbb91da0
Review one task for spec compliance.

Task brief: ## Task 4: Remove the two unused package markers and the unused profile template

Remove `src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py` (C-1225), `src/superclaude/skills/sc-release-split-protocol/__init__.py` (C-1228) and `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md` (C-1327, C-1341). Remove their entries from the file list in `tests/unit/test_cli_install.py`. Before removing the template, check that its field lists are present in `rules/pass2-structural-audit.md`, `rules/pass3-cross-cutting.md`, `src/superclaude/agents/audit-analyzer.md` and `src/superclaude/agents/audit-comparator.md`; keep the template and record `not a defect` if any field exists nowhere else.

Covers: REQ-1782001, REQ-1782003, REQ-1782005, REQ-1782006

Acceptance criteria:
- T4.AC1: The part's staged files outside `.dev/`, listed by `git diff --cached --name-only` before the commit, are inside the skill folders, command files, tests and documents this plan names (R2:M2).
- T4.AC2: `./artifacts/t4-reference-search.md` holds the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for each removed file, run before the change, and every live hit is updated.
- T4.AC3: `tests/unit/test_cli_install.py` passes, and `make sync-dev && make verify-sync` and `make lint` pass.
- T4.AC4: `uv run pytest tests/skills tests/release_prep -q` passes (R2:M1).
- T4.AC5: A test in `tests/unit/test_cli_install.py`, in the form of `test_retired_skill_template_not_packaged`, fails on the old tree and asserts that neither removed `__init__.py` exists under `PKG / "skills"` (B3).
- T4.AC6: A stale copy of a removed file left under `.claude/skills/` by an earlier sync is deleted, not staged.
- T4.AC7: `./artifacts/outcomes-part1.md` has a line for C-1225, C-1228, C-1327 and C-1341, and says how the part's pull request is opened (see Constraints, R2:M3).
Global constraints: - Delivery is in four parts, one per phase below, each with its own pull request. One `/sc:implement` run delivers exactly one part: it runs only that phase's tasks, stops at the end of the phase and leaves this package open for the next part. The first run delivers Part 1. The request that starts `/sc:implement` names that phase's task numbers as its scope (R2:M9). Each part's pull request is opened after its implement run ends, with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/` (R2:M3).
- Each task records one line per statement it handles in `./artifacts/outcomes-part<phase number>.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). The owner ordered on 2026-12-27 that no follow-up issues are filed, so `known note` replaces the issue's "moved to a named follow-up issue". These lines go into the pull request body of the part, where each `fixed` line also names its commit id (R2:M4).
- A security statement left open as a known note is marked `SECURITY OPEN` on its line.
- Most statements were not re-read by the audit report: read the real code first, and record `not a defect` with the line when the statement does not hold. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: 937d30405cd7903676d2e1caa546930adbb91da0
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
index 1daa345c5c..3bb9fb7d2a 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
@@ -8,3 +8,9 @@
 - C-0733: fixed. `sc-release-testing-protocol/scripts/common.sh` filters by author with a 10000 limit and keeps standard error out of the JSON; tests `test_open_finds_the_parent_among_more_than_500_open_issues` and `test_open_ignores_a_warning_gh_prints_on_standard_error` in `tests/skills/test_release_testing_file_tests.py`.
 - C-0939: fixed. `sc-cleanup-audit-protocol/SKILL.md` and `commands/cleanup-audit.md` take the file count and types from `repo-inventory.sh`; wording change, no new test.
 - C-0940: fixed. `sc-cleanup-audit-protocol/templates/pass-summary.md` has a REVIEW row; wording change, no new test.
+- C-1225: fixed. `sc-cleanup-audit-protocol/__init__.py` removed; test `test_removed_skill_package_marker_not_packaged` in `tests/unit/test_cli_install.py`. Reference search: `artifacts/t4-reference-search.md`.
+- C-1228: fixed. `sc-release-split-protocol/__init__.py` removed; same test.
+- C-1327: fixed. `sc-cleanup-audit-protocol/templates/finding-profile.md` removed; its field lists stay in the rules files and audit agents. Removal only, no new test.
+- C-1341: fixed. Same removal, and its entry left the installed-file list in `tests/unit/test_cli_install.py`.
+
+The pull request for this part is opened with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-reference-search.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-reference-search.md
new file mode 100644
index 0000000000..4d129b072c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-reference-search.md
@@ -0,0 +1,18 @@
+# Reference search before removal (run at tree 937d30405cd7)
+
+## git grep -n -F '__init__.py' -- . ':!.dev' ':!.claude-audit'
+
+The full output has many hits for other `__init__.py` files. A live hit is one that refers to a removed file:
+
+    tests/unit/test_cli_install.py:183:sc-cleanup-audit-protocol/SKILL.md sc-cleanup-audit-protocol/__init__.py
+    tests/unit/test_cli_install.py:252:sc-release-split-protocol/__init__.py
+
+## git grep -n -F 'finding-profile.md' -- . ':!.dev' ':!.claude-audit'
+
+    tests/unit/test_cli_install.py:192:sc-cleanup-audit-protocol/templates/finding-profile.md
+
+All three hits are entries of the installed-file list and are removed in this task.
+
+## Field lists of finding-profile.md
+
+The 8 Pass 2 fields are in `rules/pass2-structural-audit.md` and `agents/audit-analyzer.md`. The 7 Pass 3 fields are in `rules/pass3-cross-cutting.md` and `agents/audit-comparator.md`.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-staged-files.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-staged-files.md
new file mode 100644
index 0000000000..93af7872c0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-staged-files.md
@@ -0,0 +1,15 @@
+# Staged files outside .dev, before the commit
+
+    docs/testing/release/a6-baseline.md
+    src/superclaude/commands/cleanup-audit.md
+    src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md
+    src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py
+    src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh
+    src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md
+    src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md
+    src/superclaude/skills/sc-release-split-protocol/__init__.py
+    src/superclaude/skills/sc-release-testing-protocol/refs/run.md
+    src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+    tests/skills/test_release_testing_file_tests.py
+    tests/skills/test_repo_inventory_batches.py
+    tests/unit/test_cli_install.py
diff --git a/src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py b/src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py
deleted file mode 100644
index 69b20702d2..0000000000
--- a/src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py
+++ /dev/null
@@ -1 +0,0 @@
-# sc-cleanup-audit skill package
diff --git a/src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md b/src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md
deleted file mode 100644
index 80788e642b..0000000000
--- a/src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md
+++ /dev/null
@@ -1,70 +0,0 @@
-# Finding Profile Templates
-
-## Purpose
-
-Mandatory per-file profile formats for Pass 2 and Pass 3. **ALL fields are MANDATORY. Reports with missing fields are FAILED.**
-
----
-
-## Pass 2 Profile (8 Mandatory Fields)
-
-```markdown
-### `filepath`
-
-| Field | Value |
-|-------|-------|
-| **What it does** | {1-2 sentence plain-English explanation} |
-| **Nature** | {script / test / doc / config / source code / data / asset / migration / one-time artifact} |
-| **References** | {Who/what references this file? Grep results with files + line numbers. "None found" must be stated explicitly with grep command used} |
-| **CI/CD usage** | {Called by any automation? Check workflows, compose files, Makefile, package.json, Dockerfiles. State "None" with evidence if not used} |
-| **Superseded by / duplicates** | {Is there a newer/better version? Check for _v2, _enhanced, _new variants. State "No superseding file found" if none} |
-| **Risk notes** | {Runtime/CI/test/doc impact if removed or moved} |
-| **Recommendation** | {KEEP / MOVE / DELETE / FLAG} — {finding type if applicable} — {brief reason} |
-| **Verification notes** | {Explicit list of what was checked — prevents lazy KEEP} |
-```
-
-### Pass 2 Validation Rules
-
-- All 8 fields must be present and non-empty
-- "N/A" is only acceptable for **Superseded by / duplicates** when explicitly checked
-- **References** must include the grep command used, even if result is "None found"
-- **Verification notes** must list at least 2 specific checks performed
-- Missing or empty fields → report FAILED → must regenerate
-
----
-
-## Pass 3 Profile (7 Mandatory Fields)
-
-```markdown
-### `filepath`
-
-| Field | Value |
-|-------|-------|
-| **What it does** | {1-2 sentence explanation} |
-| **Nature** | {file type classification} |
-| **References** | {Grep results with files + line numbers} |
-| **Similar files** | {Other files serving same/overlapping purpose; quantify % overlap or key differences. "No similar files found" is valid} |
-| **Superseded?** | {Newer/better version exists? Evidence required} |
-| **Currently used?** | {Referenced by running app, CI/CD, build? Evidence required — cite specific references} |
-| **Recommendation** | {DELETE / CONSOLIDATE (with what) / MOVE / FLAG / KEEP} — {reason} |
-```
-
-### Pass 3 Validation Rules
-
-- All 7 fields must be present and non-empty
-- **Similar files** must include comparison methodology (how similarity was determined)
-- **Currently used?** must cite specific evidence, not just "yes" or "no"
-- For CONSOLIDATE: **Similar files** must include overlap percentage
-- Missing or empty fields → report FAILED → must regenerate
-
----
-
-## Common Validation Failures
-
-| Failure | Example | Fix |
-|---------|---------|-----|
-| Missing grep evidence | "No references" without command | Add: `grep -r "filename" . → 0 matches` |
-| Lazy KEEP | "Seems important" | Add specific reference: `imported by src/app.js:42` |
-| Empty verification notes | Field left blank | List: "Checked: imports, CI workflows, package.json" |
-| Unquantified overlap | "Similar to other file" | Add: "85% overlap, differs in lines 42-58" |
-| Missing nature classification | Field says "file" | Use taxonomy: script / test / doc / config / source code / data / asset |
diff --git a/src/superclaude/skills/sc-release-split-protocol/__init__.py b/src/superclaude/skills/sc-release-split-protocol/__init__.py
deleted file mode 100644
index e69de29bb2..0000000000
diff --git a/tests/unit/test_cli_install.py b/tests/unit/test_cli_install.py
index c802162f81..31a417b50d 100644
--- a/tests/unit/test_cli_install.py
+++ b/tests/unit/test_cli_install.py
@@ -180,7 +180,7 @@ sc-brainstorm-protocol/SKILL.md
 sc-brainstorm-protocol/refs/agent-spec-builder.md
 sc-brainstorm-protocol/refs/handoff-routing.md
 sc-brainstorm-protocol/refs/socratic-templates.md
-sc-cleanup-audit-protocol/SKILL.md sc-cleanup-audit-protocol/__init__.py
+sc-cleanup-audit-protocol/SKILL.md
 sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md
 sc-cleanup-audit-protocol/rules/pass1-surface-scan.md
 sc-cleanup-audit-protocol/rules/pass2-structural-audit.md
@@ -189,7 +189,6 @@ sc-cleanup-audit-protocol/rules/verification-protocol.md
 sc-graph-protocol/SKILL.md sc-cleanup-audit-protocol/scripts/repo-inventory.sh
 sc-cleanup-audit-protocol/templates/batch-report.md
 sc-cleanup-audit-protocol/templates/final-report.md
-sc-cleanup-audit-protocol/templates/finding-profile.md
 sc-cleanup-audit-protocol/templates/pass-summary.md
 sc-cli-eval-protocol/SKILL.md sc-cli-eval-protocol/__init__.py
 sc-cli-eval-protocol/refs/create-pipeline.md
@@ -249,7 +248,6 @@ sc-reflect-protocol/refs/remediation-handoff.md
 sc-reflect-protocol/refs/report-template.md
 sc-reflect-protocol/refs/reviewer-spec.md
 sc-reflect-protocol/refs/runtime-surface.md sc-release-split-protocol/SKILL.md
-sc-release-split-protocol/__init__.py
 sc-release-split-protocol/refs/adversarial-integration.md
 sc-release-split-protocol/refs/phase-templates.md
 sc-release-split-protocol/refs/verification-protocol.md
@@ -805,6 +803,14 @@ def test_retired_skill_template_not_packaged():
     assert not violations, violations
 
 
+# Unused package markers removed by issue 1782: a hyphenated folder cannot be imported.
+@pytest.mark.parametrize(
+    "skill", ["sc-cleanup-audit-protocol", "sc-release-split-protocol"]
+)
+def test_removed_skill_package_marker_not_packaged(skill):
+    assert not (PKG / "skills" / skill / "__init__.py").exists()
+
+
 # Installer source lookups and the package-relative path each must resolve to.
 _RESOLVERS = {
     "core": (core_mod._get_core_source, "core"),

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
