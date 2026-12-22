---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-091641
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Retire the obsolete skill starter template and guard its absence (issue 1583)

Source: ./source.md
Goal: the shipped starter `src/superclaude/templates/documents/skill_template.md` is gone and not replaced; the install baseline, the review-rule tests, both edit-table fixtures (and, with the owner's yes, their two live source tables) and the developer guide agree with that; a new package check, a new install check and a new whole-tree reference scan fail on the unchanged tree and pass after the cleanup; every tracked file that still names the starter is explained by a reviewed key; the three Makefile gates pass.

## Constraints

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

## Phase 1: Entry gate

## Task 1: Check issue 1572 and open the owner decisions file

Covers: REQ-1583001

Write `./artifacts/owner-decisions.md` with the block for decision 3, the issue 1572 entry gate from `./source.md` section 8: obtain the skill creator's source or its owner's confirmation that it does not load, copy or name `skill_template.md` (absence of source is not an answer about dependence). Directly checked source evidence of the skill creator is a valid answer for this decision: the file and lines read, and what they show. Decisions 1 and 2 of the same section are not recorded here: Task 6 records decision 1 and Task 8 records decision 2, each as its first step, so that Tasks 2 to 5 never wait for an answer they do not need. Decisions 1 and 2 need the owner's own words: in chat, in a dashboard response, or in the coordinator's relay of the owner's quoted words with the coordinator's name and date; an agent's inference, a recommendation or another agent's message is never an answer.

Acceptance criteria:
- `./artifacts/owner-decisions.md` holds the decision 3 block with the finding and its evidence: the path and lines of the skill creator's source that were read, or the owner's confirmation quoted with channel and date. A block that has neither is not written; the executor ends its message with a `DECISION NEEDED:` line naming decision 3 and one line per answer saying what it would do, and the task stays open.
- If the skill creator loads, copies or names the old template, the task ends with an open owner decision and nothing is deleted: Task 4, the task that deletes the file, depends on this task.
- The file ends with the non-blocking owner note, copied word for word from `./source.md` section 8 ("Issue 552 is closed and its stage 4 was on hold ..."), marked as a note for the coordinator to deliver, not a decision.
- No file of issue 1572 is read for editing or changed, and this task changes no repository file: `git status --porcelain` shows no path other than paths under `.dev/tasks/`, this issue's `.dev/` records and the reflect memory note under `docs/memory/reflect/`.

## Phase 2: Red proof, tests first

## Task 2: Add the package absence test and the install omission test

Depends on: Task 1

Covers: REQ-1583003

In `tests/unit/test_cli_install.py` add two tests and one literal `RETIRED = "documents/skill_template.md"`. Place the first as a module-level function beside the package-resource tests (the class `TestInstalledPackageResources`, which ends at line 869) and the second after the body of `test_installer_copies_baseline_resources_to_isolated_target` (the function starts at line 1005 and its body ends at line 1013). The module must stay free of Git and of checkout paths (its docstring, lines 9 to 11, says it also runs outside the checkout against an installed wheel).

The first test, `test_retired_skill_template_not_packaged`, collects violations in one list and asserts the list is empty: `RETIRED` is in `templates_mod.list_available_templates()`; `(PKG / "templates" / RETIRED).exists()`; `(src_root / "superclaude" / "templates" / RETIRED).exists()` with `src_root = _force_include_roots()[0]`; `RETIRED` is in `_PACKAGE_RESOURCES["templates"]`. The second, `test_template_install_omits_retired_skill_template(tmp_path)`, calls the existing helper `_install_templates(tmp_path / "t")` (line 957, which forces the install and returns the result, the target and the baseline list) and unpacks `(success, message), root, expected`. It collects violations in one list and asserts the list is empty: the install did not succeed (name the message), `RETIRED` is in `expected`, `(root / RETIRED).exists()`. Then, as its last step, it calls `_assert_present(root, expected)` so an empty or broken install cannot satisfy the absence. Collecting the violations means a red run on the unchanged tree reaches every surface, the installed file included. Reuse `_assert_present` (line 456) and the autouse `_isolated_home` fixture (line 464); add no `force=False` case, no private-copy test, no registry and no matcher test.

Acceptance criteria:
- Both tests exist with those names in `tests/unit/test_cli_install.py`, use only the imported package, `_force_include_roots`, `_PACKAGE_RESOURCES`, `_install_templates` and `_assert_present`, and the file has no new import of `subprocess` or `git`.
- Red run before any deletion: `uv run pytest tests/unit/test_cli_install.py -k "retired_skill_template or omits_retired" -q` fails, and the failure lines and the summary line (no more) are saved in `./artifacts/t2-red.log`. Each failure is an assertion that names the still-shipped path or the baseline entry (the file exists, is listed, was written by the installer, and line 302 still names it); no failure is an import, collection or fixture error.
- The existing tests of the module still pass on the unchanged tree: `uv run pytest tests/unit/test_cli_install.py -q -k "not retired_skill_template and not omits_retired"` prints only passes.
- A regression check that fails against the unchanged old state is in place for the package and the installation: the new tests fail now and are the proof after the cleanup.

## Task 3: Add the whole-tree reference scan

Depends on: Task 1

Covers: REQ-1583002, REQ-1583003

Append a new section `(l)` at the end of `tests/skills/test_review_severity_rule.py` (after the last line of `test_k_zero_tolerance_only_with_a_qualifier`; appending keeps the lines the developer guide cites, such as `:69-75`, valid). Add `_RETIRED_NAME = "skill_template.md"` (literal), the map `_RETIRED_TEMPLATE_HISTORY` (key to non-empty reason), the tuple `_MUST_NOT_NAME`, a helper `_tracked_hits(name)` and the test `test_retired_template_names_only_in_history`. The helper runs `git grep -l -z -F -e <name>` with `cwd=_REPO`, `capture_output=True`, `text=True`; return code 1 means no hit (empty list); any other non-zero code raises, so the test fails and never skips; stdout is split on NUL. The Git call runs only inside the test, never at import, because `tests/skills/test_implement_severity_static.py`, `tests/skills/test_review_severity_mapping.py`, `tests/skills/test_spec_panel_review_loop.py` and `tests/skills/test_spec_panel_stoprule.py` import names from this module.

The test collects four kinds of problem in one list and asserts it is empty, with the offending paths in the message: a hit that is in `_MUST_NOT_NAME` (both fixtures `tests/skills/fixtures/review_severity_cap_edits.yaml` and `tests/skills/fixtures/review_severity_sweep_edits.yaml`, and both live tables `.dev/review-severity-rule/cap-edits.yaml` and `.dev/review-severity-rule/sweep-edits.yaml`; this takes precedence over a prefix key); a hit that matches no key (an exact key equals the path, a key ending in a slash is a prefix); a key that matches no hit; a blank or whitespace-only reason. Keys now (17): exact `tests/skills/test_review_severity_rule.py`, `tests/unit/test_cli_install.py`, `docs/developer-guide/agent-dispositions.md` (reason: dated snapshot of the issue 572 audit, the column is stale in every row); prefix `docs/releases/`, `docs/testing/` (captured install output of release test runs); and one prefix per `.dev/` group: `.dev/archive/`, `.dev/brainstorms/`, `.dev/cleanup/bundle/`, `.dev/codegraph-migration/evidence/`, `.dev/designs/`, `.dev/estimation/dataset/`, `.dev/issuecleanup/`, `.dev/issues/`, `.dev/launch-level-observations/evidence/`, `.dev/reflect/`, `.dev/review-severity-rule/`, `.dev/tasks/` (reason records the three held stage 4 records and why they stay). There is no blanket `.dev/` key. The key `CHANGELOG.md` is added only by Task 8. One docstring sentence states the known limits: a new plan or script inside an already keyed group, a new live reference inside an exact-key file, a name built from pieces, a future release page telling readers to use the file, and an editable-only run for the duplicate wheel payload are not caught.

Acceptance criteria:
- The test exists in section `(l)` at the end of the module, uses `cwd=_REPO`, treats git return code 1 as no hit, fails on any other non-zero code, and makes no Git call at import time: `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_review_severity_mapping.py -q --collect-only` still collects.
- Red run before any other edit: `uv run pytest tests/skills/test_review_severity_rule.py -k retired_template_names -q` fails on an assertion whose message names both fixtures and both live tables (must-not-name) and `docs/developer-guide/review-severity-rule.md` (matches no key); the failure lines and the summary line are saved in `./artifacts/t3-red.log`. The run is not an import or collection error.
- The 17 keys are exactly the groups counted for the design: `git grep -l -F skill_template.md -- .dev` reports hits only under those 12 `.dev/` prefixes (265 files at the baseline), and every key matches at least one tracked hit now.
- This scan is the regression check that fails against the unchanged old state (its failure is recorded in `./artifacts/t3-red.log`) and passes after the selected cleanup; the passing run is recorded in Task 9.

## Phase 3: Remove the shipped payload

## Task 4: Delete the template and drop its install baseline entry

Depends on: Task 1, Task 2, Task 3

Covers: REQ-1583001

Delete `src/superclaude/templates/documents/skill_template.md` by `git rm` or by plain removal (1,384 lines; its own line 2 says the commands it teaches were removed in 6.1.0); no commit is made, and a run that may not stage uses plain removal. In `tests/unit/test_cli_install.py` change line 302 from `documents/skill_template.md documents/supplemental-doc-creation-checklist.md` to `documents/supplemental-doc-creation-checklist.md`, and reword the comment at lines 45 to 51 so it no longer claims the table lists every member of the 4.3.5 baseline wheel (it is that baseline pruned by intentional retirements; keep the recorded wheel identity). No plugin mirror exists. Then, with no earlier `make sync-dev` run in this implementation, look for the one ignored generated file `.claude/templates/documents/skill_template.md`: if present, confirm it is the generated copy and remove exactly that file (never the directory, never staged); then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- The decision to delete the old template is implemented: the file was removed, `test ! -e src/superclaude/templates/documents/skill_template.md` succeeds, `git ls-files --deleted -- src/superclaude/templates/documents/skill_template.md` or `git status --porcelain -- src/superclaude/templates/documents/skill_template.md` shows the deletion (staging is not required), nothing replaces it, and the install baseline no longer lists it (line 302 holds only `documents/supplemental-doc-creation-checklist.md`).
- `uv run pytest tests/unit/test_cli_install.py -q` passes entirely, including `test_retired_skill_template_not_packaged`, `test_template_install_omits_retired_skill_template` and the parametrized `test_installer_copies_baseline_resources_to_isolated_target`; the summary line is saved in `./artifacts/t4-install-green.log`.
- `make verify-sync` exits 0 and prints no `MISSING in src/superclaude/templates` line; the exit code and its last lines are saved in `./artifacts/t4-verify-sync.log`. `git status --porcelain` lists no path under `.claude/`.
- The review-rule module stays red after this task until Task 7, and the red state is recorded: `uv run pytest tests/skills/test_review_severity_rule.py -q` is run once and its failing test names and its summary line (no more) are saved in `./artifacts/t4-expected-red.log`. Every failing test is in one of these groups, and the log names the group of each: `test_c_s1_s3_copied_verbatim`, `test_c_no_inventory_labels_or_annotation` (the deleted file in `S1_S3_FILES`) and `test_g_no_conditional_pass_kept`, all of which raise FileNotFoundError because they read the deleted file (cleared by Task 5); `test_e_every_cap_edits_row_holds` and `test_j_every_sweep_edits_row_holds` (rows `C-022` and `S-097` still name the file; cleared by Task 6); `test_retired_template_names_only_in_history` (it names both fixtures, both live tables and the developer guide; cleared by Tasks 6 and 7, and by Task 8 for the changelog key). A failing test outside these groups fails this bullet.

## Phase 4: Review-rule module and edit tables

## Task 5: Update the carrier set and remove check (g)

Depends on: Task 4

Covers: REQ-1583001

In `tests/skills/test_review_severity_rule.py` make these edits by matching the text they name, not by line number: the first edit moves every line below it, so the line numbers given here are those of the file before this task. Remove the `src/superclaude/templates/documents/skill_template.md` entry from `S1_S3_FILES` (lines 181 to 193; eleven entries become ten) and change the section comment at line 179 from "eleven-file set" to "ten-file set". Replace `S5_FILES = S1_S3_FILES[:6]` (line 194) by an explicit tuple of exactly `src/superclaude/agents/rf-qa.md`, `src/superclaude/agents/rf-qa-qualitative.md`, `src/superclaude/templates/documents/agent_template_qa.md`, `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` and `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md`, and directly after it add one module-level guard `assert set(S5_FILES) <= set(S1_S3_FILES)`. After the removal a bare `[:6]` would pull in `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md`, which carries S1 to S3 but no S5 bullet. Delete section (g) by its content (lines 356 to 368 before any edit): the comment line `# --- (g) shared verdict suffixes kept ---`, `NO_CONDITIONAL_PASS` and `test_g_no_conditional_pass_kept` with its decorator (the sentence it checks exists only in the deleted file). Leave exactly two blank lines between the code before the removed block and the comment `# --- (h) sc-implement-protocol plugin twins ---` that follows it (the format check in Task 9 rejects more). Never leave an empty parametrize list, which pytest skips silently, and do not renumber the other check letters.

Acceptance criteria:
- `S1_S3_FILES` has ten entries and none names the deleted template; `S5_FILES` is the explicit five-path tuple followed by the subset guard; `grep -n "NO_CONDITIONAL_PASS\|test_g_" tests/skills/test_review_severity_rule.py` prints nothing; the section comment says "ten-file set"; exactly two blank lines separate the code before the removed block from the section (h) comment.
- `uv run pytest tests/skills/test_review_severity_rule.py -k "test_c_ or test_d_" -q` passes, including `test_c_s1_s3_copied_verbatim` for every remaining carrier (the tests and fixtures reflect the decision), and `uv run pytest tests/skills/test_review_severity_rule.py --collect-only -q` lists no `test_g_` item (not skipped); the output tail is saved in `./artifacts/t5-carriers.log`.
- The dependents of `canonical_rule_bullets` still pass: `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_review_severity_mapping.py tests/skills/test_spec_panel_review_loop.py tests/skills/test_spec_panel_stoprule.py -q` prints no failure.

## Task 6: Remove the two retired rows from the fixtures and the live tables

Depends on: Task 5, Task 1

Covers: REQ-1583001

First step, before any edit: record owner decision 1 in `./artifacts/owner-decisions.md` (the block holds the answer, the owner's quoted words, the channel and the date). Decision 1: may the two live tables `.dev/review-severity-rule/cap-edits.yaml` and `.dev/review-severity-rule/sweep-edits.yaml` be edited? Recommended yes; no means the byte-equality test `test_ej_fixtures_are_byte_copies_of_the_plan_tables` must be redesigned first and this plan stops. The answer needs the owner's own words (see Task 1). A block that cannot be written from the owner's words is not written: the executor ends its message with a `DECISION NEEDED:` line naming decision 1 and one line per answer saying what it would do, and edits nothing in this task.

Then delete the whole row `C-022` (the block at lines 144 to 151, `file: src/superclaude/templates/documents/skill_template.md`) from `tests/skills/fixtures/review_severity_cap_edits.yaml` and the whole row `S-097` (lines 159 to 166, the only row of the sweep table's `verdict` group) from `tests/skills/fixtures/review_severity_sweep_edits.yaml`. With the owner's yes, delete the same two blocks at the same lines from `.dev/review-severity-rule/cap-edits.yaml` and `.dev/review-severity-rule/sweep-edits.yaml`, keeping every other byte. In `tests/skills/test_review_severity_rule.py` change the asserted counts from 52 to 51 (`assert len(rows) == 52` in `test_e_every_cap_edits_row_holds`) and from 25 to 24 (`assert len(rows) == 25` in `test_j_every_sweep_edits_row_holds`), found by that text because Task 5 moved the lines; do not special-case the deleted file in `_failing_rows` and renumber no surviving row. The header block of the sweep fixture (lines 23 to 25) names the now empty `verdict` group; change it only if needed and then identically in the live table so byte equality holds. The stored `line:` values of the two rows (427; 883 and 884) are stale (the text sat at template lines 428 and 890 to 891) and disappear with the rows.

Acceptance criteria:
- `./artifacts/owner-decisions.md` holds the decision 1 block with the answer yes, the owner's quoted words, the channel and the date, before any row is removed.
- `grep -c "^  - id:" tests/skills/fixtures/review_severity_cap_edits.yaml` prints 51 and the same on the sweep fixture prints 24; the surviving rows are unchanged (`git diff` of each fixture shows exactly one 8-line row block removed, plus the header line only if it was needed).
- `cmp tests/skills/fixtures/review_severity_cap_edits.yaml .dev/review-severity-rule/cap-edits.yaml` and the same for the sweep pair print nothing, with both live tables present, so the fixtures and tables reflect the decision and the equality test keeps its meaning.
- `uv run pytest tests/skills/test_review_severity_rule.py -k "test_c_ or test_d_ or test_e_ or test_j_ or test_ej_" -q` passes with the counts 51 and 24; the summary is saved in `./artifacts/t6-tables.log`.
- No file of the `.dev/review-severity-rule/` folder other than the two live tables changes; `git diff --stat` for that folder lists only those two files.

## Phase 5: Documentation and the removal note

## Task 7: Update the developer guide for the new carrier set and the new scan

Depends on: Task 3, Task 6

Covers: REQ-1583002

In `docs/developer-guide/review-severity-rule.md` make these edits and no other. Line 65: "Eleven tracked files" to "Ten tracked files", "six of them also carry S5" to "five of them also carry S5", "the QA agent and skill templates" to "the QA agent template". Line 74: the table cell "rf-qa, rf-qa-qualitative agents; QA and skill templates; both MDTM templates" to "rf-qa, rf-qa-qualitative agents; QA agent template; both MDTM templates". Line 99: "eleven-file set" to "ten-file set". Line 101: "52 cap-edit or 25 sweep-edit rows" to "51 cap-edit or 24 sweep-edit rows" and "`len(rows) == 52` and `== 25`" to "`len(rows) == 51` and `== 24`". Line 103: delete the row (g). After the last check row add a row (l): a tracked file naming the retired starter without an explained key, or a fixture or live table naming it, checked by `test_retired_template_names_only_in_history`. Line 115: cite the ten-file set by the symbols `S1_S3_FILES` and `S5_FILES` in `test_review_severity_rule.py` instead of a line range. Line 114 stays as it is (`:69-75`, valid because nothing is inserted above line 75 of the module). Name the retired starter in words in the guide; do not write its file name there.

Acceptance criteria:
- `grep -n -i "eleven\|skill templates\|len(rows) == 52" docs/developer-guide/review-severity-rule.md` prints nothing, and the guide describes ten carriers, five stricter-rule carriers, 51 and 24 rows and no check (g).
- The new row (l) names `test_retired_template_names_only_in_history`; the guide holds no literal `skill_template.md` (`git grep -l -F skill_template.md -- docs/developer-guide/review-severity-rule.md` prints nothing), so the references are resolved by the decision, not left as live callers.
- `uv run pytest tests/skills/test_review_severity_rule.py -k retired_template_names -q` now passes (the guide was the last unexplained hit besides the optional changelog), summary saved in `./artifacts/t7-scan-green.log`.
- Line 114 of the guide still reads `test_review_severity_rule.py:69-75`, and lines 69 to 75 of that module still hold the `S_OPENINGS` tuple it cites (the function `canonical_rule_bullets` sits at lines 78 to 96, outside that range).

## Task 8: Add the removal note to the changelog (owner decision 2)

Depends on: Task 1, Task 7

Covers: REQ-1583002

First step, before any edit: record owner decision 2 in `./artifacts/owner-decisions.md` (the block holds the answer, the owner's quoted words, the channel and the date). Decision 2: may a `CHANGELOG.md` `[Unreleased]` removal note be added? Recommended yes; `CHANGELOG.md` is outside the issue's eight allowed files. The answer needs the owner's own words (see Task 1). A block that cannot be written from the owner's words is not written: the executor ends its message with a `DECISION NEEDED:` line naming decision 2 and one line per answer saying what it would do, and edits nothing in this task.

If the answer is yes: in `CHANGELOG.md` under `## [Unreleased]` add, in the style of the existing entries (a heading `### Removed: <title> (issue N)` followed by bullets), the heading `### Removed: the old skill starter template (issue 1583)` and one bullet saying that the starter `skill_template.md` is no longer shipped (write the literal file name `skill_template.md` in the bullet: the new scan key needs a hit), that an installed copy under `~/.claude/templates/documents/` is not removed by install or update, and that it can be deleted by hand unless it was edited. Add the exact key `CHANGELOG.md` (reason: the approved `[Unreleased]` removal note) to `_RETIRED_TEMPLATE_HISTORY` in the same change, so the scan has 18 keys. Confirm that the edit does not change the version release prep selects (the `[Unreleased]` block already carries `Changed:`, `Removed:` and `New:` headings). If the answer is no: write no note anywhere (not in `docs/releases/v6.1.0.md` either), add no `CHANGELOG.md` key, and record the undocumented orphan as a residual risk in the evidence file.

Acceptance criteria:
- `./artifacts/owner-decisions.md` holds the decision 2 block with the answer, the owner's quoted words, the channel and the date, before any edit.
- With yes: the changelog has exactly one new `### Removed:` heading and one bullet for this removal under `[Unreleased]`, the bullet holds the literal `skill_template.md` (`git grep -c -F skill_template.md -- CHANGELOG.md` prints 1 or more), the scan has the `CHANGELOG.md` key, and `uv run pytest tests/skills/test_review_severity_rule.py -k retired_template_names -q` passes (the note's hit is explained). With no: `git diff --stat -- CHANGELOG.md` is empty, the key is absent and the scan still passes.
- The new text uses plain words and no em or en dash, and the bullet names no tool or file other than the starter and the installed path.
- `git diff -- docs/releases/v6.1.0.md docs/developer-guide/agent-dispositions.md` is empty: both stay as frozen records.

## Phase 6: Reference accounting and the gates

## Task 9: Write the retirement evidence file and run the three gates

Depends on: Task 4, Task 5, Task 6, Task 7, Task 8

Covers: REQ-1583002, REQ-1583003, REQ-1583004

Write `./artifacts/retirement-evidence.md` and run the gates in this order. First, list `git grep -l -F skill_template.md`, group the hits by scan key and record the count per group and the reason of each key, so every tracked file that still names the starter is accounted for as a test, a retained record or a captured transcript; state that outside `.dev/` only the two test modules, `docs/developer-guide/agent-dispositions.md`, `docs/releases/v6.1.0.md`, the six transcripts under `docs/testing/` (and `CHANGELOG.md` with decision 2 yes) still name it, that the two live tables and both fixtures no longer do, and that the three held stage 4 records are unchanged. Then run the targeted tests, `make lint`, `uv run ruff format --check tests/skills/test_review_severity_rule.py tests/unit/test_cli_install.py` (CI runs `ruff format --check src/ tests/`, which `make lint` does not), and one full `make test` alone in the background under the environment rules of the Constraints. The file also records the red evidence of Tasks 2 and 3 and the expected-red record of Task 4 by path, the optional installed-wheel run if it was made (otherwise the sentence that the duplicate payload was not exercised by an isolated wheel), the owner note, and the residual risks listed in section 10 of `./source.md` plus, if decision 2 was no, the installed copy left without a changelog note.

Acceptance criteria:
- The tracked search for `skill_template.md` is resolved and explained: `./artifacts/retirement-evidence.md` lists every group with its count, and `uv run pytest tests/skills/test_review_severity_rule.py -k retired_template_names -q` passes with no unexplained hit, no stale key and no blank reason; both live tables and both fixtures are absent from the hit list.
- The regression check that failed against the unchanged old state now passes after the selected cleanup: `uv run pytest tests/unit/test_cli_install.py tests/skills/test_review_severity_rule.py -k "retired" -q` passes, the red logs `./artifacts/t2-red.log` and `./artifacts/t3-red.log` show assertion failures from before the deletion, and the passing summary is saved in `./artifacts/t9-green.log`.
- The regression gate passes: `make lint` exits 0, the ruff format check exits 0, `make verify-sync` exits 0 (rerun after any later edit to a synced folder; none is expected), and `make test` exits 0 with only its summary line and failure lines kept in `./artifacts/t9-full-test.log`. A failure that remains is shown to fail identically on a clean copy of `origin/integration`, named, and recorded in the evidence file; it is never called a pass.
- `git status --porcelain` lists only the files of the Constraints, paths under `.dev/tasks/` (this plan's package and its archived predecessor), this issue's `.dev/` records and the reflect memory note `docs/memory/reflect/deviation-patterns-issue-1583.md`; nothing under `.claude/` is staged; no installer module, `Makefile` or `pyproject.toml` changed.
- `./artifacts/retirement-evidence.md` has a residual-risk section naming each risk of section 10 of `./source.md`; when decision 2 was no it also names the installed copy left without a changelog note, which is the record Task 8 relies on.
