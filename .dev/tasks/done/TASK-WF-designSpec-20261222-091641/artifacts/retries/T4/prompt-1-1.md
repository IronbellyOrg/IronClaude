af57c5a7c3465190a0ad747aa5238aa6e6df694b
Review one task for spec compliance.

Task brief: ## Task 4: Delete the template and drop its install baseline entry

Depends on: Task 1, Task 2, Task 3

Covers: REQ-1583001

Delete `src/superclaude/templates/documents/skill_template.md` by `git rm` or by plain removal (1,384 lines; its own line 2 says the commands it teaches were removed in 6.1.0); no commit is made, and a run that may not stage uses plain removal. In `tests/unit/test_cli_install.py` change line 302 from `documents/skill_template.md documents/supplemental-doc-creation-checklist.md` to `documents/supplemental-doc-creation-checklist.md`, and reword the comment at lines 45 to 51 so it no longer claims the table lists every member of the 4.3.5 baseline wheel (it is that baseline pruned by intentional retirements; keep the recorded wheel identity). No plugin mirror exists. Then, with no earlier `make sync-dev` run in this implementation, look for the one ignored generated file `.claude/templates/documents/skill_template.md`: if present, confirm it is the generated copy and remove exactly that file (never the directory, never staged); then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- T4.AC1: The decision to delete the old template is implemented: the file was removed, `test ! -e src/superclaude/templates/documents/skill_template.md` succeeds, `git ls-files --deleted -- src/superclaude/templates/documents/skill_template.md` or `git status --porcelain -- src/superclaude/templates/documents/skill_template.md` shows the deletion (staging is not required), nothing replaces it, and the install baseline no longer lists it (line 302 holds only `documents/supplemental-doc-creation-checklist.md`).
- T4.AC2: `uv run pytest tests/unit/test_cli_install.py -q` passes entirely, including `test_retired_skill_template_not_packaged`, `test_template_install_omits_retired_skill_template` and the parametrized `test_installer_copies_baseline_resources_to_isolated_target`; the summary line is saved in `./artifacts/t4-install-green.log`.
- T4.AC3: `make verify-sync` exits 0 and prints no `MISSING in src/superclaude/templates` line; the exit code and its last lines are saved in `./artifacts/t4-verify-sync.log`. `git status --porcelain` lists no path under `.claude/`.
- T4.AC4: The review-rule module stays red after this task until Task 7, and the red state is recorded: `uv run pytest tests/skills/test_review_severity_rule.py -q` is run once and its failing test names and its summary line (no more) are saved in `./artifacts/t4-expected-red.log`. Every failing test is in one of these groups, and the log names the group of each: `test_c_s1_s3_copied_verbatim`, `test_c_no_inventory_labels_or_annotation` (the deleted file in `S1_S3_FILES`) and `test_g_no_conditional_pass_kept`, all of which raise FileNotFoundError because they read the deleted file (cleared by Task 5); `test_e_every_cap_edits_row_holds` and `test_j_every_sweep_edits_row_holds` (rows `C-022` and `S-097` still name the file; cleared by Task 6); `test_retired_template_names_only_in_history` (it names both fixtures, both live tables and the developer guide; cleared by Tasks 6 and 7, and by Task 8 for the changelog key). A failing test outside these groups fails this bullet.
(AC ids: T4.AC1 to T4.AC4; the plan file is .dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/TASK-WF-designSpec-20261222-091641.md)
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
Start sha: af57c5a7c3465190a0ad747aa5238aa6e6df694b
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t4-expected-red.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t4-expected-red.log
new file mode 100644
index 000000000..8a652c4b3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t4-expected-red.log
@@ -0,0 +1,7 @@
+FAILED tests/skills/test_review_severity_rule.py::test_c_s1_s3_copied_verbatim[src/superclaude/templates/documents/skill_template.md]  group: deleted file in S1_S3_FILES, reads the deleted file (cleared by Task 5)
+FAILED tests/skills/test_review_severity_rule.py::test_c_no_inventory_labels_or_annotation[src/superclaude/templates/documents/skill_template.md]  group: deleted file in S1_S3_FILES, reads the deleted file (cleared by Task 5)
+FAILED tests/skills/test_review_severity_rule.py::test_g_no_conditional_pass_kept[src/superclaude/templates/documents/skill_template.md]  group: reads the deleted file (cleared by Task 5)
+FAILED tests/skills/test_review_severity_rule.py::test_e_every_cap_edits_row_holds  group: row C-022 still names the file (cleared by Task 6)
+FAILED tests/skills/test_review_severity_rule.py::test_j_every_sweep_edits_row_holds  group: row S-097 still names the file (cleared by Task 6)
+FAILED tests/skills/test_review_severity_rule.py::test_retired_template_names_only_in_history  group: names both fixtures, both live tables and the developer guide (cleared by Tasks 6 and 7; Task 8 only if the changelog key were added)
+========================= 6 failed, 54 passed in 4.63s =========================
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t4-install-green.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t4-install-green.log
new file mode 100644
index 000000000..13243c3e7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t4-install-green.log
@@ -0,0 +1 @@
+============================== 97 passed in 1.58s ==============================
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t4-verify-sync.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t4-verify-sync.log
new file mode 100644
index 000000000..806532f70
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t4-verify-sync.log
@@ -0,0 +1,6 @@
+make verify-sync exit code: 0
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
diff --git a/tests/unit/test_cli_install.py b/tests/unit/test_cli_install.py
index a651a4f3b..1b47240ca 100644
--- a/tests/unit/test_cli_install.py
+++ b/tests/unit/test_cli_install.py
@@ -44,9 +44,11 @@ def _names(block: str) -> tuple:
 
 # Baseline expectations: members of the controlled-pair baseline wheel
 # superclaude-4.3.5-py3-none-any.whl (sha256 390f4c1a8cfbaa7fdb51ec0de9074fc85c
-# 4ca2048671ae5d42930aeacb4bc8eb, 1710 members), relative to superclaude/<class>/.
-# Every member of each data directory is listed; for cli/ only its non-.py data
-# files (Python modules are code, verified by import/entry-point load).
+# 4ca2048671ae5d42930aeacb4bc8eb, 1710 members), relative to superclaude/<class>/,
+# pruned by intentional retirements (the skill starter, issue 1583). Every
+# member of each data directory still shipped is listed; for cli/ only its
+# non-.py data files (Python modules are code, verified by import/entry-point
+# load).
 # The baseline's superclaude/_src/superclaude/<class>/ members are identical, so
 # the same table is the expectation for that force-included duplicate.
 _PACKAGE_RESOURCES = {
@@ -299,7 +301,7 @@ documents/agent_template_analysis.md documents/agent_template_qa.md
 documents/agent_template_worker.md documents/operational_guide_template.md
 documents/prd_template.md documents/readme_template.md
 documents/release-spec-template.md documents/roadmap_template.md
-documents/skill_template.md documents/supplemental-doc-creation-checklist.md
+documents/supplemental-doc-creation-checklist.md
 documents/supplemental_doc_template.md documents/tdd_template.md
 documents/technical_reference_template.md modularization-template-review/INDEX.md
 modularization-template-review/analyst-completeness_report_template.md

(full removal summarised, contents omitted)
 .../templates/documents/skill_template.md          | 1384 --------------------
 1 file changed, 1384 deletions(-)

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
