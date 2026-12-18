b6873ba9b8ca4f636b4ae334de21c7093f8c0956
Review one task for spec compliance.

Task brief: ## Task 29: Run the gates and check the changed files against the allowed list

Depends on: Task 7, Task 10, Task 11, Task 13, Task 14, Task 21, Task 22, Task 23, Task 25, Task 26, Task 27, Task 28

Run `make sync-dev`, then the repository's own gates: `make test`, `make lint`, `make verify-sync`, and `uv run python src/superclaude/cli/pragmatic_helper.py --check`. Save each command's output under `./artifacts/gates/` (copy no secret). If a check fails, fix the cause in the right earlier task's files and run it again; if a check cannot run, record why. Then list the changed files with `git status --short`, `git diff --name-only` and `git diff --cached --name-only` and compare them with this allowed list of 35 paths (36 if Task 23 built the file scan, which adds `src/superclaude/cli/sweep/probes.py`), plus the task package itself:

- `src/superclaude/output-styles/pragmatic.md`
- `src/superclaude/output-styles/pragmatic-helper.md`
- `src/superclaude/core/WORKER-CONTRACT.md`
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`
- `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`
- `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md`
- `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md`
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md`
- `src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
- `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`
- `src/superclaude/cli/sweep/ask_format.py`
- `src/superclaude/cli/asks/commands.py`
- `src/superclaude/cli/sweep/asks.py`
- `src/superclaude/cli/sweep/models.py`
- `src/superclaude/cli/sweep/report.py`
- `src/superclaude/cli/sweep/contract.py`
- `src/superclaude/cli/asks/store.py`
- `src/superclaude/cli/asks/relay.py`
- `src/superclaude/hooks/scripts/ask-format-check.sh`
- `src/superclaude/hooks/hooks.json`
- `src/superclaude/cli/install_hooks.py`
- `tests/commands/test_plain_language_rule.py`
- `tests/cli/test_ask_format.py`
- `tests/skills/test_worker_contract.py`
- `tests/skills/test_launch_prompt_handoff.py`
- `tests/engine/test_import_boundaries.py`
- `tests/sweep/test_asks.py`
- `tests/sweep/test_relay_contract.py`
- `tests/sweep/test_cli_contract.py`
- `tests/sweep/fixtures/ask-format-coverage.jsonl`
- `tests/asks/test_asks.py`
- `tests/hooks/test_ask_format_check.py`
- `tests/hooks/test_ask_format_check_registration.py`

Covers: REQ-1298003

Acceptance criteria:
- Tests, lint and sync pass: the outputs of the full test run, the lint run and the sync check are saved under `./artifacts/gates/` and each exited 0, and the helper style check exited 0.
- Only the allowed files changed: every changed or untracked path is in the list above, is the task package, or lies under `.dev/issues/` or `.dev/brainstorms/` (working files that are never staged), and no path under `.claude/` (except an unchanged settings file) and none under `.dev/issues/` is staged.
- The submit step reruns that listing after staging and checks it against the list plus `.dev/tasks`.
- The comparison is saved in `./artifacts/gates/changed-files.md` with any difference explained.

AC ids (source order):
T29.AC1: Tests, lint and sync pass: the outputs of the full test run, the lint run and the sync check are saved under `./artifacts/gates/` and each exited 0, and the helper style check exited 0.
T29.AC2: Only the allowed files changed: every changed or untracked path is in the list above, is the task package, or lies under `.dev/issues/` or `.dev/brainstorms/` (working files that are never staged), and no path under `.claude/` (except an unchanged settings file) and none under `.dev/issues/` is staged.
T29.AC3: The submit step reruns that listing after staging and checks it against the list plus `.dev/tasks`.
T29.AC4: The comparison is saved in `./artifacts/gates/changed-files.md` with any difference explained.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: b6873ba9b8ca4f636b4ae334de21c7093f8c0956
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/allowed-list-differences.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/allowed-list-differences.md
index 020107b93..585728155 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/allowed-list-differences.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/allowed-list-differences.md
@@ -4,3 +4,5 @@ Kept as a running list while the tasks are built; Task 29 copies it into `gates/
 
 - `tests/skills/test_issue_protocol.py` (Task 14): the test `test_stage_text_is_unchanged[templates/launch-prompt.md:whole-file]` pins the sha256 of the whole launch prompt. Task 14 changes one sentence of that file, so the pin had to move to the new digest (`f60254b8...`), as issues 1147 and 1078 did before. The plan's allowed list does not name this test file. The card-moving text the pin protects is unchanged. The commit plan of Task 30 assigns this path to commit A together with the other WC-20 pins.
 - `tests/cli/test_install_hooks.py` (Task 25): registering the ask format check on `Stop` (a plan requirement) makes three installer tests (five cases) fail, because they hard-code the framework `Stop` list as the worker guard alone: `test_launch_identity_real_install_preserves_policies_and_is_idempotent` (`len(stop_list) == 2`), `test_worker_stop_guard_coexists_with_orca_shaped_user_stop_hook` and `test_worker_stop_guard_installs_alone_when_no_user_stop_hook`; a fourth test builds a fake source folder from a fixed script list and needed `ask-format-check.sh` added (`test_case_1_missing_target_creates` and its siblings). The edit adds the new Stop registration to the expected lists and the script name to the fixed list; nothing else in the file changes. Task 25's own acceptance criterion names this test file as one that must pass, and the plan's allowed list does not name it. The only other way to keep it green is not to register the `Stop` entry, which the task text requires. The commit plan of Task 30 assigns this path to commit C (the hook commit).
+- `tests/sweep/test_report.py` (Task 20): `test_marker_ask_is_listed_with_age_flag_and_the_question` compares the whole `asks[]` item of the report, so the four new keys (`source_path`, `quality`, `repairs`, `fields`) had to be added to its expected item (forced edit, four lines). The same file also gained one new test, `test_an_ask_with_a_source_path_a_quality_list_and_a_repair_link_is_serialised`, which checks the four keys with values and that every string is sanitised. Task 20's acceptance criterion names this file as one that must pass, and the plan's allowed list does not name it. The commit plan of Task 30 assigns this path to commit B (the sweep slice).
+- `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` and `docs/testing/release/G16-guard-hooks.md` (Task 29): the full test run failed two tests of `tests/skills/test_release_testing_coverage.py` with `hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no covers cell: add it to templates/catalogue.md and its step file`. Shipping a new hook script requires its name in the `covers` cell of one catalogue row and a `#### hook: <name>` entry in that row's step file. The edit adds `hook:ask-format-check.sh` and its source path to row G16 of the catalogue (guard and launch hooks), and the matching entry (`hookcheck ask-format-check.sh`, expected `registered=3`) to the step file, with the hook count in its intro (ten to eleven, nine to ten with tests). Nothing else in either file changes. Neither path is on the plan's allowed list; the plan did not foresee the release-testing coverage rule. The only other way to keep the tests green is not to ship the script, which Task 24 requires. The commit plan of Task 30 assigns both paths to commit C (the hook commit).
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/changed-files.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/changed-files.md
new file mode 100644
index 000000000..cd442ef9f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/changed-files.md
@@ -0,0 +1,44 @@
+# Changed files against the allowed list (Task 29)
+
+Listing taken with `git status --short -uall`, `git diff --name-only` and `git diff --cached --name-only` (a read-only helper, `/tmp/sc-implement-review/changed29.py`, ran the three commands and compared the paths with the 35-path allowed list of Task 29, parsed from the plan). Nothing is staged yet: `git diff --cached --name-only` printed no path. The submit step reruns this listing after staging.
+
+| Group | Paths |
+|---|---|
+| On the allowed list | 35 of 35 (every path of the list changed; Task 23 built no file scan, so `src/superclaude/cli/sweep/probes.py` is not changed and the list has no 36th path) |
+| The task package and other `.dev/tasks` paths | 230 (this package, and the archived earlier plan `.dev/tasks/archive/TASK-WF-designSpec-20261217-221551/`) |
+| Working files that are never staged | 95 (under `.dev/issues/` and `.dev/brainstorms/`) |
+| Under `.claude/` | none changed or staged (`make sync-dev` wrote the gitignored copy only) |
+| **Outside all of the above** | **5 paths, explained below** |
+
+## The five paths outside the allowed list
+
+Each is an edit forced by a change the plan requires. Each is a one-purpose edit; the reasons are kept in `./artifacts/allowed-list-differences.md`.
+
+1. `tests/skills/test_issue_protocol.py` (Task 14): the pinned sha256 of the whole launch prompt moved to the new digest, as the pin test requires after the one-sentence change of Task 14. The path was accepted by the Ruling recorded on the ledger line `T14: Ruling:` (the coordinator's relay of the owner's words of 2026-12-18 03:18 UTC).
+2. `tests/sweep/test_report.py` (Task 20): the exact `asks[]` item of one existing report test needs the four new keys; one new test of the four keys was added in the same file.
+3. `tests/cli/test_install_hooks.py` (Task 25): three installer tests (five cases) hard-code the `Stop` registration list, and a fake source folder lists the hook scripts; both needed the new hook.
+4. `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (Task 29): the release-testing coverage test requires every shipped hook script in one `covers` cell of the catalogue. Row G16 gained `hook:ask-format-check.sh` and its source path.
+5. `docs/testing/release/G16-guard-hooks.md` (Task 29): the step file of row G16 gained the matching `#### hook: ask-format-check.sh` entry and the updated hook counts.
+
+Paths 2 to 5 have no recorded Ruling yet. They are the same kind of difference as path 1 (an edit that the plan's own change forces, with no other way to keep the test green except to drop a requirement), and they are reported to the coordinator in the final message of this run.
+
+## Gate outputs (all in this folder)
+
+| Gate | Result | File |
+|---|---|---|
+| `make sync-dev` | exit 0 | `sync-dev.txt` |
+| `make lint` | exit 0 | `lint.txt` |
+| `make verify-sync` | exit 0, "All components in sync" | `verify-sync.txt` |
+| `uv run python src/superclaude/cli/pragmatic_helper.py --check` | exit 0 | `pragmatic-helper-check.txt` |
+| `make test`, first run | exit 2: 41,251 passed, 5 failed, 86 skipped, 8 xfailed | `test-summary-first-run.txt` |
+| `make test`, second run (after the last edits of this work) | exit 2: 41,253 passed, 3 failed, 86 skipped, 8 xfailed | `test-summary.txt` (the non-passing lines; the full log is `.dev/issues/1298/gates-test-full-2.txt`, a working file that is never staged) |
+
+The first run had five failures. Two tests of `tests/skills/test_release_testing_coverage.py` failed because of this change (paths 4 and 5 above); after the two edits they pass in the second full run (`test-rerun-of-the-five.txt` and `test-rerun-release-testing.txt` hold the targeted reruns that came first).
+
+The three failures that remain in the second run do not come from this change, and none of them can pass in this environment:
+- `tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval` and `::test_ruff_passes_on_real_adapter_module` run `python -m ruff` and the venv has no `ruff` module (`No module named ruff`).
+- `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` runs `git add .claude/settings.local.json` in a throwaway repository under `/tmp`, and that call exits 1 on this machine.
+
+Evidence that they do not come from this change: `test-base-tree-three.txt` runs the same three tests on a clean export of the start commit (`git archive HEAD`, none of this work) and all three fail there with the same messages. Installing `ruff` into the venv was not done (an install needs an approval this run does not hold).
+
+So `make test` does not exit 0 in this environment, before or after this work; the difference between the start commit and this tree is nil for the test gate (the same three tests fail, and 41,253 others pass).
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/exit-codes.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/exit-codes.txt
new file mode 100644
index 000000000..bf4719eb4
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/exit-codes.txt
@@ -0,0 +1,5 @@
+sync-dev exit=0
+lint exit=0
+verify-sync exit=0
+helper style check exit=0
+make test exit=2 (second run: 41,253 passed, 3 failed, 86 skipped, 8 xfailed; the 3 fail the same way on a clean export of the start commit, see test-base-tree-three.txt and changed-files.md)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/lint.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/lint.txt
new file mode 100644
index 000000000..0fae02c9f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/lint.txt
@@ -0,0 +1,175 @@
+🔍 Checking architecture policy compliance...
+
+=== Check 1/2: Bidirectional Command ↔ Skill Links ===
+  ✅ [Check 1]: adversarial → sc-adversarial-protocol
+  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
+  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
+  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
+  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
+  ✅ [Check 1]: closeout → sc-closeout-protocol
+  ✅ [Check 1]: coordinator → sc-coordinator-protocol
+  ✅ [Check 1]: git → sc-git-protocol
+  ✅ [Check 1]: graph → sc-graph-protocol
+  ✅ [Check 1]: impact → sc-impact-protocol
+  ✅ [Check 1]: implement → sc-implement-protocol
+  ✅ [Check 1]: init-lite → sc-init-lite-protocol
+  ✅ [Check 1]: issue → sc-issue-protocol
+  ✅ [Check 1]: pm → sc-pm-protocol
+  ✅ [Check 1]: post-release → sc-post-release-protocol
+  ✅ [Check 1]: pr-submit → sc-pr-submit-protocol
+  ✅ [Check 1]: recommend → sc-recommend (utility skill; no -protocol suffix)
+  ✅ [Check 1]: reflect → sc-reflect-protocol
+  ✅ [Check 1]: release-prep → sc-release-prep-protocol
+  ✅ [Check 1]: release-split → sc-release-split-protocol
+  ✅ [Check 1]: release-testing → sc-release-testing-protocol
+  ✅ [Check 1]: release → sc-release-protocol
+  ✅ [Check 1]: spec-panel-stoprule → sc-spec-panel-stoprule-protocol
+  ✅ [Check 1]: swarm-wizard → sc-swarm-wizard-protocol
+  ✅ [Check 1]: sweep → sc-sweep-protocol
+  ✅ [Check 1]: task → sc-task-protocol
+  ✅ [Check 1]: troubleshoot → sc-troubleshoot-protocol
+  ✅ [Check 1]: validate-tests → sc-validate-tests-protocol
+  ✅ [Check 1]: workflow → sc-workflow-protocol
+  ✅ [Check 2]: sc-adversarial-protocol ← adversarial.md
+  ✅ [Check 2]: sc-auggie-review-protocol ← auggie-review.md
+  ✅ [Check 2]: sc-brainstorm-protocol ← brainstorm.md
+  ✅ [Check 2]: sc-cleanup-audit-protocol ← cleanup-audit.md
+  ✅ [Check 2]: sc-cli-eval-protocol ← cli-eval.md
+  ✅ [Check 2]: sc-closeout-protocol ← closeout.md
+  ✅ [Check 2]: sc-coordinator-protocol ← coordinator.md
+  ✅ [Check 2]: sc-git-protocol ← git.md
+  ✅ [Check 2]: sc-graph-protocol ← graph.md
+  ✅ [Check 2]: sc-impact-protocol ← impact.md
+  ✅ [Check 2]: sc-implement-protocol ← implement.md
+  ✅ [Check 2]: sc-init-lite-protocol ← init-lite.md
+  ✅ [Check 2]: sc-issue-protocol ← issue.md
+  ✅ [Check 2]: sc-pm-protocol ← pm.md
+  ✅ [Check 2]: sc-post-release-protocol ← post-release.md
+  ✅ [Check 2]: sc-pr-submit-protocol ← pr-submit.md
+  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
+  ✅ [Check 2]: sc-release-prep-protocol ← release-prep.md
+  ✅ [Check 2]: sc-release-protocol ← release.md
+  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
+  ✅ [Check 2]: sc-release-testing-protocol ← release-testing.md
+  ✅ [Check 2]: sc-spec-panel-stoprule-protocol ← spec-panel-stoprule.md
+  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
+  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
+  ✅ [Check 2]: sc-task-protocol ← task.md
+  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
+  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
+  ✅ [Check 2]: sc-workflow-protocol ← workflow.md
+
+=== Check 3/4: Command Size Limits ===
+  ⚠️  WARN [Check 3]: brainstorm.md (214 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: reflect.md (315 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: spec-panel-stoprule.md (496 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: spec-panel.md (488 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: troubleshoot.md (226 lines, warn threshold 200)
+
+=== Check 6: Activation Section Present (for paired commands) ===
+  ✅ [Check 6]: adversarial.md has ## Activation
+  ✅ [Check 6]: auggie-review.md has ## Activation
+  ✅ [Check 6]: brainstorm.md has ## Activation
+  ✅ [Check 6]: cleanup-audit.md has ## Activation
+  ✅ [Check 6]: cli-eval.md has ## Activation
+  ✅ [Check 6]: closeout.md has ## Activation
+  ✅ [Check 6]: coordinator.md has ## Activation
+  ✅ [Check 6]: git.md has ## Activation
+  ✅ [Check 6]: graph.md has ## Activation
+  ✅ [Check 6]: impact.md has ## Activation
+  ✅ [Check 6]: implement.md has ## Activation
+  ✅ [Check 6]: init-lite.md has ## Activation
+  ✅ [Check 6]: issue.md has ## Activation
+  ✅ [Check 6]: pm.md has ## Activation
+  ✅ [Check 6]: post-release.md has ## Activation
+  ✅ [Check 6]: pr-submit.md has ## Activation
+  ✅ [Check 6]: reflect.md has ## Activation
+  ✅ [Check 6]: release-prep.md has ## Activation
+  ✅ [Check 6]: release.md has ## Activation
+  ✅ [Check 6]: release-split.md has ## Activation
+  ✅ [Check 6]: release-testing.md has ## Activation
+  ✅ [Check 6]: spec-panel-stoprule.md has ## Activation
+  ✅ [Check 6]: swarm-wizard.md has ## Activation
+  ✅ [Check 6]: sweep.md has ## Activation
+  ✅ [Check 6]: task.md has ## Activation
+  ✅ [Check 6]: troubleshoot.md has ## Activation
+  ✅ [Check 6]: validate-tests.md has ## Activation
+  ✅ [Check 6]: workflow.md has ## Activation
+
+=== Check 8: Skill Frontmatter Completeness ===
+  ✅ [Check 8]: sc-adversarial-protocol frontmatter complete
+  ✅ [Check 8]: sc-auggie-review-protocol frontmatter complete
+  ✅ [Check 8]: sc-brainstorm-protocol frontmatter complete
+  ✅ [Check 8]: sc-cleanup-audit-protocol frontmatter complete
+  ✅ [Check 8]: sc-cli-eval-protocol frontmatter complete
+  ✅ [Check 8]: sc-closeout-protocol frontmatter complete
+  ✅ [Check 8]: sc-coordinator-protocol frontmatter complete
+  ✅ [Check 8]: sc-git-protocol frontmatter complete
+  ✅ [Check 8]: sc-graph-protocol frontmatter complete
+  ✅ [Check 8]: sc-impact-protocol frontmatter complete
+  ✅ [Check 8]: sc-implement-protocol frontmatter complete
+  ✅ [Check 8]: sc-init-lite-protocol frontmatter complete
+  ✅ [Check 8]: sc-issue-protocol frontmatter complete
+  ✅ [Check 8]: sc-pm-protocol frontmatter complete
+  ✅ [Check 8]: sc-post-release-protocol frontmatter complete
+  ✅ [Check 8]: sc-pr-submit-protocol frontmatter complete
+  ✅ [Check 8]: sc-reflect-protocol frontmatter complete
+  ✅ [Check 8]: sc-release-prep-protocol frontmatter complete
+  ✅ [Check 8]: sc-release-protocol frontmatter complete
+  ✅ [Check 8]: sc-release-split-protocol frontmatter complete
+  ✅ [Check 8]: sc-release-testing-protocol frontmatter complete
+  ✅ [Check 8]: sc-spec-panel-stoprule-protocol frontmatter complete
+  ✅ [Check 8]: sc-swarm-wizard-protocol frontmatter complete
+  ✅ [Check 8]: sc-sweep-protocol frontmatter complete
+  ✅ [Check 8]: sc-task-protocol frontmatter complete
+  ✅ [Check 8]: sc-troubleshoot-protocol frontmatter complete
+  ✅ [Check 8]: sc-validate-tests-protocol frontmatter complete
+  ✅ [Check 8]: sc-workflow-protocol frontmatter complete
+
+=== Check 9: Protocol Naming Consistency ===
+  ✅ [Check 9]: sc:adversarial-protocol ends in -protocol
+  ✅ [Check 9]: sc:auggie-review-protocol ends in -protocol
+  ✅ [Check 9]: sc:brainstorm-protocol ends in -protocol
+  ✅ [Check 9]: sc:cleanup-audit-protocol ends in -protocol
+  ✅ [Check 9]: sc:cli-eval-protocol ends in -protocol
+  ✅ [Check 9]: sc:closeout-protocol ends in -protocol
+  ✅ [Check 9]: sc:coordinator-protocol ends in -protocol
+  ✅ [Check 9]: sc:git-protocol ends in -protocol
+  ✅ [Check 9]: sc:graph-protocol ends in -protocol
+  ✅ [Check 9]: sc:impact-protocol ends in -protocol
+  ✅ [Check 9]: sc:implement-protocol ends in -protocol
+  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
+  ✅ [Check 9]: sc:issue-protocol ends in -protocol
+  ✅ [Check 9]: sc:pm-protocol ends in -protocol
+  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
+  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
+  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
+  ✅ [Check 9]: sc:release-prep-protocol ends in -protocol
+  ✅ [Check 9]: sc:release-protocol ends in -protocol
+  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
+  ✅ [Check 9]: sc:release-testing-protocol ends in -protocol
+  ✅ [Check 9]: sc-spec-panel-stoprule-protocol ends in -protocol
+  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
+  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
+  ✅ [Check 9]: sc:task-protocol ends in -protocol
+  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
+  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
+  ✅ [Check 9]: sc:workflow-protocol ends in -protocol
+
+=== Check 10: Workspace Suffix Blocklist ===
+  ✅ [Check 10]: no *-workspace directories under .claude/skills/
+
+=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
+  ✅ [Check 11]: no contract-constant duplications
+
+=== Checks 5/7: NEEDS DESIGN (skipped) ===
+  ℹ️  Check 5 (inline protocol detection) — pending design
+  ℹ️  Check 7 (activation references correct skill) — pending design
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/pragmatic-helper-check.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/pragmatic-helper-check.txt
new file mode 100644
index 000000000..9effd5bc4
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/pragmatic-helper-check.txt
@@ -0,0 +1,2 @@
+command: uv run python src/superclaude/cli/pragmatic_helper.py --check
+exit=0 (the command prints nothing when the generated helper file matches)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/sync-dev.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/sync-dev.txt
new file mode 100644
index 000000000..b450e87e0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/sync-dev.txt
@@ -0,0 +1,8 @@
+🔄 Syncing src/superclaude/ → .claude/ for local development...
+✅ Sync complete.
+   Skills:   33 directories
+   Agents:    45 files
+   Commands:  42 files
+   Hooks:     21 files
+   Templates: 52 files
+   Output styles: 2 files
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-base-tree-three.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-base-tree-three.txt
new file mode 100644
index 000000000..4947116c5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-base-tree-three.txt
@@ -0,0 +1,17 @@
+command: the three tests run on a clean export of the start commit aa218cd154bd126da834dfb2ef6d9deec42ba60b (git archive, no changes of this work), with PYTHONPATH on the export's src/ (superclaude imported from <export>/src/superclaude/__init__.py)
+exit=1
+
+============================= test session starts ==============================
+=================================== FAILURES ===================================
+E   AssertionError: Expected TID251 ban-api violation in ruff output; got: ''
+E   assert 'TID251' in ''
+E    +  where '' = CompletedProcess(args=['<real-tree>/.venv/bin/python', '-m', 'ruff', 'check...1, stdout='', stderr='<real-tree>/.venv/bin/python: No module named ruff\n').stdout
+E   AssertionError: adapter module trips its own ban rule: '' '<real-tree>/.venv/bin/python: No module named ruff\n'
+E   assert 1 == 0
+E    +  where 1 = CompletedProcess(args=['<real-tree>/.venv/bin/python', '-m', 'ruff', 'check...1, stdout='', stderr='<real-tree>/.venv/bin/python: No module named ruff\n').returncode
+E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-1212/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
+=========================== short test summary info ============================
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+============================== 3 failed in 8.43s ===============================
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-rerun-of-the-five.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-rerun-of-the-five.txt
new file mode 100644
index 000000000..acd7e9b21
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-rerun-of-the-five.txt
@@ -0,0 +1,38 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1298
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collected 5 items
+
+tests/cli/eval/test_claude_process_adapter.py FF                         [ 40%]
+tests/skills/test_issue_orca_worktree.py F                               [ 60%]
+tests/skills/test_release_testing_coverage.py ..                         [100%]
+
+=================================== FAILURES ===================================
+__________ test_ruff_flags_synthetic_anthropic_import_under_cli_eval ___________
+tests/cli/eval/test_claude_process_adapter.py:457: in test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+    assert "TID251" in result.stdout, (
+E   AssertionError: Expected TID251 ban-api violation in ruff output; got: ''
+E   assert 'TID251' in ''
+E    +  where '' = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python', '-m', 'ruff', 'check...1, stdout='', stderr='/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n').stdout
+___________________ test_ruff_passes_on_real_adapter_module ____________________
+tests/cli/eval/test_claude_process_adapter.py:481: in test_ruff_passes_on_real_adapter_module
+    assert result.returncode == 0, (
+E   AssertionError: adapter module trips its own ban rule: '' '/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n'
+E   assert 1 == 0
+E    +  where 1 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python', '-m', 'ruff', 'check...1, stdout='', stderr='/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n').returncode
+________________ test_ws_tracked_settings_file_is_not_modified _________________
+tests/skills/test_issue_orca_worktree.py:3275: in test_ws_tracked_settings_file_is_not_modified
+    git(wt, "add", WS_FILE)
+tests/skills/test_issue_orca_worktree.py:204: in git
+    proc = subprocess.run(
+/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-1208/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
+=========================== short test summary info ============================
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+========================= 3 failed, 2 passed in 0.73s ==========================
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-rerun-release-testing.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-rerun-release-testing.txt
new file mode 100644
index 000000000..319a99fc5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-rerun-release-testing.txt
@@ -0,0 +1,24 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1298
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collected 452 items
+
+tests/skills/test_release_testing_file_tests.py ........................ [  5%]
+........................................................................ [ 21%]
+........................................................................ [ 37%]
+.............................................................            [ 50%]
+tests/skills/test_release_testing_baselines.py ......................... [ 56%]
+.......                                                                  [ 57%]
+tests/skills/test_release_testing_e2e_install.py ....................... [ 62%]
+...............................                                          [ 69%]
+tests/pr_submit/test_planted_instruction.py .......xxxxxx......          [ 73%]
+tests/skills/test_release_testing_coverage.py .......................... [ 79%]
+..                                                                       [ 80%]
+tests/skills/test_release_testing_step_files.py ........................ [ 85%]
+..................................................................       [100%]
+
+================== 446 passed, 6 xfailed in 155.03s (0:02:35) ==================
+exit=0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary-first-run.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary-first-run.txt
new file mode 100644
index 000000000..30c928161
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary-first-run.txt
@@ -0,0 +1,151 @@
+command: make test (full suite, run once; the verbose line of every passing test is left out; the full log is kept in .dev/issues/1298/gates-test-full.txt, a working file that is never staged)
+Running tests...
+uv run pytest
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python
+cachedir: .pytest_cache
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1298
+configfile: pyproject.toml
+testpaths: tests
+plugins: anyio-4.16.0, superclaude-6.4.1
+collecting ... collected 41349 items / 1 skipped
+
+tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval FAILED [  4%]
+tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module FAILED [  4%]
+tests/skills/test_api_error_detection_run.py::test_halt_is_detected_within_minutes_on_a_simulated_clock 
+detected at +10 min after the error (first sweep at or after W=10; sweeps every 5 min; transcript age 10 min >= 5)
+PASSED [ 60%]
+tests/skills/test_api_error_recovery_run.py::test_recoverable_error_run_detect_record_send_resume 
+  +0 min sweep: not-due send_allowed=False (last transcript entry is 0:00:00 old, needs 5 min; 0:00:00.139000 since last semantic progress, needs W=10 min)
+  +5 min sweep: not-due send_allowed=False (0:05:00.139000 since last semantic progress, needs W=10 min)
+  +10 min sweep: S12 send_allowed=True (terminal API error, idle at an empty prompt, W and transcript age reached)
+  +10 min sent the retry message once for incident cdd68c50
+  +15 min sweep: not-due send_allowed=False (no terminal API error in the latest completed turn: the generic S3 path, not this message)
+  +15 min substantive resumed work seen (a new assistant turn)
+  detect +10 min -> record intent in run notes -> send once (+10 min) -> observe progress +15 min | gateway message requests: 2 | simulated coordinator, scripted gateway
+PASSED [ 60%]
+tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message 
+  REAL CLI (simulated coordinator, scripted gateway): detect +10 min -> send once -> observe progress +15 min | gateway message requests: 2
+PASSED [ 60%]
+tests/skills/test_issue_estimate_filter.py::test_precision_report_on_the_fixture_set 
+ESTIMATE FILTER PRECISION (fixture set: issue 721 body, its review comment, findings comment, MASKED_LINES and KEPT_LINES)
+  lines that should survive: 72; survived: 72 (precision 100.0%)
+  lines that should be masked: 45; masked: 45 (recall 100.0%)
+  masked-pattern fixture lines that survived: 0
+  requirement lines lost: 0
+PASSED [ 66%]
+tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified FAILED [ 67%]
+tests/skills/test_release_testing_coverage.py::test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists FAILED [ 71%]
+tests/skills/test_release_testing_coverage.py::test_removing_a_covers_name_fails_and_names_the_surface FAILED [ 71%]
+tests/skills/test_turn_end_marker.py::test_every_pause_in_a_skill_or_command_ends_with_the_marker_or_is_exempt 
+ok     src/superclaude/commands/coordinator.md:43: 'wait for the person'
+EXEMPT src/superclaude/skills/ccsession-tag/README.md:1022: 'Stop and ask'
+ok     src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:350: 'Wait for explicit user sign-off'
+ok     src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135: 'Wait for user'
+ok     src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:39: 'STOP and ask'
+ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31: 'wait for the person'
+ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:104: 'wait for the person'
+ok     src/superclaude/skills/sc-git-protocol/refs/submodule.md:48: 'Stop and ask'
+ok     src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:100: 'STOP and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/refs/claim.md:203: 'approve the plan'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:79: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45: 'Stop and ask'
+ok     src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:37: 'approve the plan'
+ok     src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:177: 'Reply **yes**'
+PASSED [ 75%]
+
+=================================== FAILURES ===================================
+__________ test_ruff_flags_synthetic_anthropic_import_under_cli_eval ___________
+tests/cli/eval/test_claude_process_adapter.py:457: in test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+    assert "TID251" in result.stdout, (
+E   AssertionError: Expected TID251 ban-api violation in ruff output; got: ''
+E   assert 'TID251' in ''
+E    +  where '' = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python', '-m', 'ruff', 'check', '--no-cache', '/home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/eval/_t02_19_ban_probe.py'], returncode=1, stdout='', stderr='/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n').stdout
+___________________ test_ruff_passes_on_real_adapter_module ____________________
+tests/cli/eval/test_claude_process_adapter.py:481: in test_ruff_passes_on_real_adapter_module
+    assert result.returncode == 0, (
+E   AssertionError: adapter module trips its own ban rule: '' '/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n'
+E   assert 1 == 0
+E    +  where 1 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python', '-m', 'ruff', 'check', '--no-cache', '--select=TID251', '/home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/eval/claude_process.py'], returncode=1, stdout='', stderr='/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n').returncode
+________________ test_ws_tracked_settings_file_is_not_modified _________________
+tests/skills/test_issue_orca_worktree.py:3275: in test_ws_tracked_settings_file_is_not_modified
+    git(wt, "add", WS_FILE)
+tests/skills/test_issue_orca_worktree.py:204: in git
+    proc = subprocess.run(
+/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-1175/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
+_______ test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists _______
+tests/skills/test_release_testing_coverage.py:419: in test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists
+    assert_clean(coverage_problems(rows, shipped))
+tests/skills/test_release_testing_coverage.py:414: in assert_clean
+    assert not problems, "\n" + "\n".join(problems)
+E   AssertionError: 
+E     hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file
+E   assert not ['hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file']
+___________ test_removing_a_covers_name_fails_and_names_the_surface ____________
+tests/skills/test_release_testing_coverage.py:518: in test_removing_a_covers_name_fails_and_names_the_surface
+    assert_clean(coverage_problems(load_rows(catalogue), shipped))
+tests/skills/test_release_testing_coverage.py:414: in assert_clean
+    assert not problems, "\n" + "\n".join(problems)
+E   AssertionError: 
+E     hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file
+E   assert not ['hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file']
+=============================== warnings summary ===============================
+tests/audit/test_invariant_preservation_NFR_6_through_10.py::TestInvariant3_PersistentArtifact::test_canonical_subdirs_all_present
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/lib/python3.11/site-packages/_pytest/fixtures.py:1392: PytestRemovedIn10Warning: Class-scoped fixtures defined as instance methods are deprecated.
+  Instance attributes set in the 'observed_subdirs' fixture will NOT be visible to test methods,
+  as each test gets a new instance while the fixture runs only once per class.
+  Use a @classmethod decorator below @pytest.fixture and set attributes on cls instead.
+  See https://docs.pytest.org/en/stable/deprecations.html#class-scoped-fixture-as-instance-method
+    fixturefunc = resolve_fixture_function(fixturedef, request)
+
+tests/audit/test_invariant_preservation_NFR_6_through_10.py::TestInvariant4_ZeroTrustQA::test_pass_bullet_byte_identical
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/lib/python3.11/site-packages/_pytest/fixtures.py:1392: PytestRemovedIn10Warning: Class-scoped fixtures defined as instance methods are deprecated.
+  Instance attributes set in the 'rf_qa_text' fixture will NOT be visible to test methods,
+  as each test gets a new instance while the fixture runs only once per class.
+  Use a @classmethod decorator below @pytest.fixture and set attributes on cls instead.
+  See https://docs.pytest.org/en/stable/deprecations.html#class-scoped-fixture-as-instance-method
+    fixturefunc = resolve_fixture_function(fixturedef, request)
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_runs_without_tasklist
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:90: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_does_not_launch_reflect_audit_machinery
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:109: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_does_not_write_lock_by_default
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:133: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_output_is_metadata_only
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:157: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_output_redacts_raw_payload_body
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:259: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_wrong_operand_state_mutation_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_loaded_start_index' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_sentinel_ambiguity_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_replayed_event_offset' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+FAILED tests/skills/test_release_testing_coverage.py::test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists
+FAILED tests/skills/test_release_testing_coverage.py::test_removing_a_covers_name_fails_and_names_the_surface
+= 5 failed, 41251 passed, 86 skipped, 8 xfailed, 9 warnings in 2570.81s (0:42:50) =
+make: *** [Makefile:15: test] Error 1
+test exit=2
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary.txt
new file mode 100644
index 000000000..f54cf09c5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary.txt
@@ -0,0 +1,131 @@
+command: make test (full suite, second run, after the last edits of this work; the verbose line of every passing test is left out; the full log is .dev/issues/1298/gates-test-full-2.txt, a working file that is never staged)
+Running tests...
+uv run pytest
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python
+cachedir: .pytest_cache
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1298
+configfile: pyproject.toml
+testpaths: tests
+plugins: anyio-4.16.0, superclaude-6.4.1
+collecting ... collected 41349 items / 1 skipped
+
+tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval FAILED [  4%]
+tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module FAILED [  4%]
+tests/skills/test_api_error_detection_run.py::test_halt_is_detected_within_minutes_on_a_simulated_clock 
+detected at +10 min after the error (first sweep at or after W=10; sweeps every 5 min; transcript age 10 min >= 5)
+PASSED [ 60%]
+tests/skills/test_api_error_recovery_run.py::test_recoverable_error_run_detect_record_send_resume 
+  +0 min sweep: not-due send_allowed=False (last transcript entry is 0:00:00 old, needs 5 min; 0:00:00.139000 since last semantic progress, needs W=10 min)
+  +5 min sweep: not-due send_allowed=False (0:05:00.139000 since last semantic progress, needs W=10 min)
+  +10 min sweep: S12 send_allowed=True (terminal API error, idle at an empty prompt, W and transcript age reached)
+  +10 min sent the retry message once for incident cdd68c50
+  +15 min sweep: not-due send_allowed=False (no terminal API error in the latest completed turn: the generic S3 path, not this message)
+  +15 min substantive resumed work seen (a new assistant turn)
+  detect +10 min -> record intent in run notes -> send once (+10 min) -> observe progress +15 min | gateway message requests: 2 | simulated coordinator, scripted gateway
+PASSED [ 60%]
+tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message 
+  REAL CLI (simulated coordinator, scripted gateway): detect +10 min -> send once -> observe progress +15 min | gateway message requests: 2
+PASSED [ 60%]
+tests/skills/test_issue_estimate_filter.py::test_precision_report_on_the_fixture_set 
+ESTIMATE FILTER PRECISION (fixture set: issue 721 body, its review comment, findings comment, MASKED_LINES and KEPT_LINES)
+  lines that should survive: 72; survived: 72 (precision 100.0%)
+  lines that should be masked: 45; masked: 45 (recall 100.0%)
+  masked-pattern fixture lines that survived: 0
+  requirement lines lost: 0
+PASSED [ 66%]
+tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified FAILED [ 67%]
+tests/skills/test_turn_end_marker.py::test_every_pause_in_a_skill_or_command_ends_with_the_marker_or_is_exempt 
+ok     src/superclaude/commands/coordinator.md:43: 'wait for the person'
+EXEMPT src/superclaude/skills/ccsession-tag/README.md:1022: 'Stop and ask'
+ok     src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:350: 'Wait for explicit user sign-off'
+ok     src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135: 'Wait for user'
+ok     src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:39: 'STOP and ask'
+ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31: 'wait for the person'
+ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:104: 'wait for the person'
+ok     src/superclaude/skills/sc-git-protocol/refs/submodule.md:48: 'Stop and ask'
+ok     src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:100: 'STOP and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/refs/claim.md:203: 'approve the plan'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:79: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45: 'Stop and ask'
+ok     src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:37: 'approve the plan'
+ok     src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:177: 'Reply **yes**'
+PASSED [ 75%]
+
+=================================== FAILURES ===================================
+__________ test_ruff_flags_synthetic_anthropic_import_under_cli_eval ___________
+tests/cli/eval/test_claude_process_adapter.py:457: in test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+    assert "TID251" in result.stdout, (
+E   AssertionError: Expected TID251 ban-api violation in ruff output; got: ''
+E   assert 'TID251' in ''
+E    +  where '' = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python', '-m', 'ruff', 'check', '--no-cache', '/home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/eval/_t02_19_ban_probe.py'], returncode=1, stdout='', stderr='/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n').stdout
+___________________ test_ruff_passes_on_real_adapter_module ____________________
+tests/cli/eval/test_claude_process_adapter.py:481: in test_ruff_passes_on_real_adapter_module
+    assert result.returncode == 0, (
+E   AssertionError: adapter module trips its own ban rule: '' '/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n'
+E   assert 1 == 0
+E    +  where 1 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python', '-m', 'ruff', 'check', '--no-cache', '--select=TID251', '/home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/eval/claude_process.py'], returncode=1, stdout='', stderr='/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n').returncode
+________________ test_ws_tracked_settings_file_is_not_modified _________________
+tests/skills/test_issue_orca_worktree.py:3275: in test_ws_tracked_settings_file_is_not_modified
+    git(wt, "add", WS_FILE)
+tests/skills/test_issue_orca_worktree.py:204: in git
+    proc = subprocess.run(
+/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-1214/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
+=============================== warnings summary ===============================
+tests/audit/test_invariant_preservation_NFR_6_through_10.py::TestInvariant3_PersistentArtifact::test_canonical_subdirs_all_present
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/lib/python3.11/site-packages/_pytest/fixtures.py:1392: PytestRemovedIn10Warning: Class-scoped fixtures defined as instance methods are deprecated.
+  Instance attributes set in the 'observed_subdirs' fixture will NOT be visible to test methods,
+  as each test gets a new instance while the fixture runs only once per class.
+  Use a @classmethod decorator below @pytest.fixture and set attributes on cls instead.
+  See https://docs.pytest.org/en/stable/deprecations.html#class-scoped-fixture-as-instance-method
+    fixturefunc = resolve_fixture_function(fixturedef, request)
+
+tests/audit/test_invariant_preservation_NFR_6_through_10.py::TestInvariant4_ZeroTrustQA::test_pass_bullet_byte_identical
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/lib/python3.11/site-packages/_pytest/fixtures.py:1392: PytestRemovedIn10Warning: Class-scoped fixtures defined as instance methods are deprecated.
+  Instance attributes set in the 'rf_qa_text' fixture will NOT be visible to test methods,
+  as each test gets a new instance while the fixture runs only once per class.
+  Use a @classmethod decorator below @pytest.fixture and set attributes on cls instead.
+  See https://docs.pytest.org/en/stable/deprecations.html#class-scoped-fixture-as-instance-method
+    fixturefunc = resolve_fixture_function(fixturedef, request)
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_runs_without_tasklist
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:90: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_does_not_launch_reflect_audit_machinery
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:109: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_does_not_write_lock_by_default
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:133: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_output_is_metadata_only
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:157: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_output_redacts_raw_payload_body
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:259: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_wrong_operand_state_mutation_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_loaded_start_index' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_sentinel_ambiguity_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_replayed_event_offset' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+= 3 failed, 41253 passed, 86 skipped, 8 xfailed, 9 warnings in 2566.72s (0:42:46) =
+make: *** [Makefile:15: test] Error 1
+test exit=2
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/verify-sync.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/verify-sync.txt
new file mode 100644
index 000000000..edcac0cbb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/verify-sync.txt
@@ -0,0 +1,217 @@
+🔍 Verifying src/superclaude/ ↔ .claude/ sync...
+
+=== Skills ===
+  ✅ ccsession-tag
+  ✅ confidence-check
+  ✅ sc-adversarial-protocol
+  ✅ sc-auggie-review-protocol
+  ✅ sc-bare-review
+  ✅ sc-brainstorm-protocol
+  ✅ sc-cleanup-audit-protocol
+  ✅ sc-cli-eval-protocol
+  ✅ sc-closeout-protocol
+  ✅ sc-coordinator-protocol
+  ✅ sc-crash-recovery
+  ✅ sc-git-protocol
+  ✅ sc-graph-protocol
+  ✅ sc-impact-protocol
+  ✅ sc-implement-protocol
+  ✅ sc-init-lite-protocol
+  ✅ sc-issue-protocol
+  ✅ sc-pm-protocol
+  ✅ sc-post-release-protocol
+  ✅ sc-pr-submit-protocol
+  ✅ sc-recommend
+  ✅ sc-reflect-protocol
+  ✅ sc-release-prep-protocol
+  ✅ sc-release-protocol
+  ✅ sc-release-split-protocol
+  ✅ sc-release-testing-protocol
+  ✅ sc-spec-panel-stoprule-protocol
+  ✅ sc-swarm-wizard-protocol
+  ✅ sc-sweep-protocol
+  ✅ sc-task-protocol
+  ✅ sc-troubleshoot-protocol
+  ✅ sc-validate-tests-protocol
+  ✅ sc-workflow-protocol
+
+=== Agents ===
+  ✅ audit-analyzer.md
+  ✅ audit-comparator.md
+  ✅ audit-consolidator.md
+  ✅ audit-scanner.md
+  ✅ audit-validator.md
+  ✅ auggie-reviewer.md
+  ✅ backend-architect.md
+  ✅ confidence-calibrator.md
+  ✅ debate-orchestrator.md
+  ✅ deep-research-agent.md
+  ✅ deep-research.md
+  ✅ devops-architect.md
+  ✅ eval-docs-loader.md
+  ✅ eval-run-reporter.md
+  ✅ eval-suite-author.md
+  ✅ evidence-validator.md
+  ✅ finding-grader.md
+  ✅ implement-retry-adviser.md
+  ✅ issue-estimator.md
+  ✅ issue-judge-t1.md
+  ✅ issue-judge-t2.md
+  ✅ issue-judge-t3.md
+  ✅ issue-worker-t1.md
+  ✅ issue-worker-t2.md
+  ✅ issue-worker-t3.md
+  ✅ merge-executor.md
+  ✅ performance-engineer.md
+  ✅ pm-agent.md
+  ✅ python-expert.md
+  ✅ quality-engineer.md
+  ✅ refactoring-expert.md
+  ✅ reflect-reviewer.md
+  ✅ repo-index.md
+  ✅ requirements-analyst.md
+  ✅ reuse-auditor.md
+  ✅ rf-qa-qualitative.md
+  ✅ rf-qa.md
+  ✅ root-cause-analyst.md
+  ✅ security-engineer.md
+  ✅ self-review.md
+  ✅ socratic-mentor.md
+  ✅ system-architect.md
+  ✅ technical-writer.md
+  ✅ troubleshoot-analyst.md
+  ✅ workflow-reviser.md
+
+=== Commands ===
+  ✅ adversarial.md
+  ✅ agent.md
+  ✅ analyze.md
+  ✅ auggie-review.md
+  ✅ brainstorm.md
+  ✅ business-panel.md
+  ✅ cleanup-audit.md
+  ✅ cleanup.md
+  ✅ cli-eval.md
+  ✅ closeout.md
+  ✅ coordinator.md
+  ✅ design.md
+  ✅ document.md
+  ✅ explain.md
+  ✅ git.md
+  ✅ graph.md
+  ✅ handoff.md
+  ✅ help.md
+  ✅ impact.md
+  ✅ implement.md
+  ✅ init-lite.md
+  ✅ issue.md
+  ✅ pm.md
+  ✅ post-release.md
+  ✅ pr-submit.md
+  ✅ recommend.md
+  ✅ reflect.md
+  ✅ release-prep.md
+  ✅ release-split.md
+  ✅ release-testing.md
+  ✅ release.md
+  ✅ research.md
+  ✅ spec-panel-stoprule.md
+  ✅ spec-panel.md
+  ✅ swarm-wizard.md
+  ✅ sweep.md
+  ✅ task.md
+  ✅ test.md
+  ✅ troubleshoot.md
+  ✅ validate-tests.md
+  ✅ workflow.md
+  ✅ worktrees.md
+
+=== Hooks ===
+  ✅ ask-format-check.sh
+  ✅ auggie-flag-clear.sh
+  ✅ block-bare-python.sh
+  ✅ codegraph-session-start.sh
+  ✅ estimate-agent-guard.sh
+  ✅ freshness-file-changed.sh
+  ✅ freshness-post-read.sh
+  ✅ freshness-pre-edit.sh
+  ✅ freshness-session-start.sh
+  ✅ freshness-subagent-start.sh
+  ✅ freshness-subagent-stop.sh
+  ✅ freshness-user-prompt.sh
+  ✅ launch-job-identity.sh
+  ✅ launch-level-guard.sh
+  ✅ launch-level-pre-push.sh
+  ✅ reject-workspace-writes.sh
+  ✅ require-orca-worktree-agent.sh
+  ✅ run-ledger-record.sh
+  ✅ sc-recommend-phase0.sh
+  ✅ worker-stop-guard.sh
+  ✅ pragmatic-subagent.js
+
+=== Templates ===
+  ✅ workflow/05_prd_template.md
+  ✅ workflow/03_project_plan_template.md
+  ✅ workflow/03_component_authoring_template.md
+  ✅ workflow/00_mdtm_template_simple_task.md
+  ✅ workflow/01_mdtm_template_generic_task__gfdoc.md
+  ✅ workflow/06_architecture_proposal_template.md
+  ✅ workflow/02_mdtm_template_complex_task.md
+  ✅ workflow/04_feature_brief_template.md
+  ✅ workflow/changelog_template.md
+  ✅ workflow/01_mdtm_template_generic_task.md
+  ✅ workflow/99_mdtm_template_generic_task_old.md
+  ✅ documents/prd_template.md
+  ✅ documents/operational_guide_template.md
+  ✅ documents/GFxAI_Master_Documentation_Template.md
+  ✅ documents/tdd_template.md
+  ✅ documents/agent_template_analysis.md
+  ✅ documents/supplemental-doc-creation-checklist.md
+  ✅ documents/agent_template_qa.md
+  ✅ documents/skill_template.md
+  ✅ documents/roadmap_template.md
+  ✅ documents/agent_template_worker.md
+  ✅ documents/release-spec-template.md
+  ✅ documents/supplemental_doc_template.md
+  ✅ documents/technical_reference_template.md
+  ✅ documents/readme_template.md
+  ✅ modularization-template-review/qa-fix-summary_template.md
+  ✅ modularization-template-review/qa-task-research-alignment_report_template.md
+  ✅ modularization-template-review/analyst-synthesis-review_report_template.md
+  ✅ modularization-template-review/research-notes_template.md
+  ✅ modularization-template-review/synthetic-dnsp-finding.contract
+  ✅ modularization-template-review/INDEX.md
+  ✅ modularization-template-review/qa-task-validation-structure_report_template.md
+  ✅ modularization-template-review/qa-cross-source-contradictions_template.md
+  ✅ modularization-template-review/track-scope-map_template.md
+  ✅ modularization-template-review/claim-evidence-matrix_template.md
+  ✅ modularization-template-review/qa-inventory_report_template.md
+  ✅ modularization-template-review/analyst-coverage-matrix_template.md
+  ✅ modularization-template-review/codebase-research_template.md
+  ✅ modularization-template-review/analyst-completeness_report_template.md
+  ✅ modularization-template-review/analyst-gap-analysis_template.md
+  ✅ modularization-template-review/qa-lens_report_template.md
+  ✅ modularization-template-review/qa-consolidated-findings_template.md
+  ✅ modularization-template-review/qa-task-validation-b2_report_template.md
+  ✅ modularization-template-review/qa-research-gap_report_template.md
+  ✅ modularization-template-review/qa-research-evidence_report_template.md
+  ✅ modularization-template-review/qa-qualitative-operational_report_template.md
+  ✅ modularization-template-review/qa-qualitative-sufficiency_report_template.md
+  ✅ modularization-template-review/analyst-cross-validation_report_template.md
+  ✅ modularization-template-review/qa-acceptance-methodology-audit_template.md
+  ✅ modularization-template-review/pipeline-complete_report_template.md
+  ✅ modularization-template-review/qa-source-fidelity_template.md
+  ✅ modularization-template-review/qa-research-depth_report_template.md
+  ✅ modularization-template-review/web-research_template.md
+
+=== Output styles ===
+  ✅ pragmatic-helper.md
+  ✅ pragmatic.md
+
+=== Installer Registration ===
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
diff --git a/docs/testing/release/G16-guard-hooks.md b/docs/testing/release/G16-guard-hooks.md
index 3d0e1e639..3d1da206c 100644
--- a/docs/testing/release/G16-guard-hooks.md
+++ b/docs/testing/release/G16-guard-hooks.md
@@ -1,8 +1,8 @@
 # Guard and launch hooks
 
-covers: hook:block-bare-python.sh, hook:require-orca-worktree-agent.sh, hook:reject-workspace-writes.sh, hook:sc-recommend-phase0.sh, hook:launch-job-identity.sh, hook:launch-level-guard.sh, hook:launch-level-pre-push.sh, hook:estimate-agent-guard.sh, hook:worker-stop-guard.sh, hook:run-ledger-record.sh
+covers: hook:block-bare-python.sh, hook:require-orca-worktree-agent.sh, hook:reject-workspace-writes.sh, hook:sc-recommend-phase0.sh, hook:launch-job-identity.sh, hook:launch-level-guard.sh, hook:launch-level-pre-push.sh, hook:estimate-agent-guard.sh, hook:worker-stop-guard.sh, hook:run-ledger-record.sh, hook:ask-format-check.sh
 
-Ten hooks that guard commands and launches. Nine of them already have tests that run the real script with a fed event (the files are named in each entry and run in the CI `Tests` workflow: covered by C1, not repeated here). Those tests run the source copy, so each of those entries only checks the installed copy: the script is there and executable, it parses (`bash -n`, which runs nothing), and its registration in the user `settings.json` is what the entry says. `reject-workspace-writes.sh` has no behaviour test in `tests/` (checked on this tree), so it gets a Tier B run with fed events.
+Eleven hooks that guard commands and launches. Ten of them already have tests that run the real script with a fed event (the files are named in each entry and run in the CI `Tests` workflow: covered by C1, not repeated here). Those tests run the source copy, so each of those entries only checks the installed copy: the script is there and executable, it parses (`bash -n`, which runs nothing), and its registration in the user `settings.json` is what the entry says. `reject-workspace-writes.sh` has no behaviour test in `tests/` (checked on this tree), so it gets a Tier B run with fed events.
 
 `H` is the hooks folder of the installed candidate (`~/.claude/hooks`) and `SETTINGS` its `settings.json`: both are only read. There is no Tier C step: none of these hooks has a live-session behaviour that the tests cannot see.
 
@@ -147,6 +147,20 @@ It is not registered in `settings.json` (a separate change registers it): the sc
 
 **Result:** (the runner fills this in)
 
+#### hook: ask-format-check.sh
+
+**Do:**
+
+```bash
+hookcheck ask-format-check.sh
+```
+
+**Expected result:** `ask-format-check.sh present=0 syntax=0 registered=3`.
+
+It is registered three times (`PreToolUse`, `SubagentStop` and `Stop`, each with an event argument), warns by default, logs, blocks only in enforce mode, and exits 0 either way. Its hook routes are unproven against a live session (the probe has not run), so this entry checks only the installed copy and its registration. Behaviour with a fed event: covered by C1 in `tests/hooks/test_ask_format_check.py`, `tests/hooks/test_ask_format_check_registration.py`.
+
+**Result:** (the runner fills this in)
+
 ### Tier B - hooks run with a fed event in a throwaway HOME
 
 #### hook: reject-workspace-writes.sh
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
index 34a3235c7..2d9e9b9fa 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
@@ -17,7 +17,7 @@
 | G13 | Research | cmd:research, agent:deep-research, agent:deep-research-agent | docs/testing/release/G13-research.md | src/*/commands/research.md, src/*/agents/deep-research.md, src/*/agents/deep-research-agent.md, src/*/core/RESEARCH_CONFIG.md, src/*/mcp/MCP_Tavily.md, src/*/mcp/MCP_Context7.md, src/*/modes/MODE_DeepResearch.md | no | Simple |
 | G14 | Specialist agents and confidence | skill:confidence-check, agent:backend-architect, agent:devops-architect, agent:performance-engineer, agent:python-expert, agent:quality-engineer, agent:refactoring-expert, agent:requirements-analyst, agent:security-engineer, agent:self-review, agent:socratic-mentor, agent:system-architect, agent:technical-writer, agent:rf-qa, agent:rf-qa-qualitative | docs/testing/release/G14-specialist-agents.md | src/*/skills/confidence-check/**, src/*/agents/backend-architect.md, src/*/agents/devops-architect.md, src/*/agents/performance-engineer.md, src/*/agents/python-expert.md, src/*/agents/quality-engineer.md, src/*/agents/refactoring-expert.md, src/*/agents/requirements-analyst.md, src/*/agents/security-engineer.md, src/*/agents/self-review.md, src/*/agents/socratic-mentor.md, src/*/agents/system-architect.md, src/*/agents/technical-writer.md, src/*/agents/rf-qa.md, src/*/agents/rf-qa-qualitative.md, src/*/pm_agent/**, src/*/execution/**, src/*/pytest_plugin.py | no | Simple |
 | G15 | Freshness hooks | hook:freshness-session-start.sh, hook:freshness-user-prompt.sh, hook:freshness-pre-edit.sh, hook:freshness-post-read.sh, hook:freshness-file-changed.sh, hook:freshness-subagent-start.sh, hook:freshness-subagent-stop.sh, hook:auggie-flag-clear.sh | docs/testing/release/G15-freshness-hooks.md | src/*/hooks/scripts/freshness-session-start.sh, src/*/hooks/scripts/freshness-user-prompt.sh, src/*/hooks/scripts/freshness-pre-edit.sh, src/*/hooks/scripts/freshness-post-read.sh, src/*/hooks/scripts/freshness-file-changed.sh, src/*/hooks/scripts/freshness-subagent-start.sh, src/*/hooks/scripts/freshness-subagent-stop.sh, src/*/hooks/scripts/auggie-flag-clear.sh, src/*/hooks/hooks.json, src/*/core/BASH_INSPECTION_POLICY.md | no | Medium |
-| G16 | Guard and launch hooks | hook:block-bare-python.sh, hook:require-orca-worktree-agent.sh, hook:reject-workspace-writes.sh, hook:sc-recommend-phase0.sh, hook:launch-job-identity.sh, hook:launch-level-guard.sh, hook:launch-level-pre-push.sh, hook:estimate-agent-guard.sh, hook:worker-stop-guard.sh, hook:run-ledger-record.sh | docs/testing/release/G16-guard-hooks.md | src/*/hooks/scripts/block-bare-python.sh, src/*/hooks/scripts/require-orca-worktree-agent.sh, src/*/hooks/scripts/reject-workspace-writes.sh, src/*/hooks/scripts/sc-recommend-phase0.sh, src/*/hooks/scripts/launch-job-identity.sh, src/*/hooks/scripts/launch-level-guard.sh, src/*/hooks/scripts/launch-level-pre-push.sh, src/*/hooks/scripts/estimate-agent-guard.sh, src/*/hooks/scripts/worker-stop-guard.sh, src/*/hooks/scripts/run-ledger-record.sh, src/*/hooks/hooks.json | no | Medium |
+| G16 | Guard and launch hooks | hook:block-bare-python.sh, hook:require-orca-worktree-agent.sh, hook:reject-workspace-writes.sh, hook:sc-recommend-phase0.sh, hook:launch-job-identity.sh, hook:launch-level-guard.sh, hook:launch-level-pre-push.sh, hook:estimate-agent-guard.sh, hook:worker-stop-guard.sh, hook:run-ledger-record.sh, hook:ask-format-check.sh | docs/testing/release/G16-guard-hooks.md | src/*/hooks/scripts/block-bare-python.sh, src/*/hooks/scripts/require-orca-worktree-agent.sh, src/*/hooks/scripts/reject-workspace-writes.sh, src/*/hooks/scripts/sc-recommend-phase0.sh, src/*/hooks/scripts/launch-job-identity.sh, src/*/hooks/scripts/launch-level-guard.sh, src/*/hooks/scripts/launch-level-pre-push.sh, src/*/hooks/scripts/estimate-agent-guard.sh, src/*/hooks/scripts/worker-stop-guard.sh, src/*/hooks/scripts/run-ledger-record.sh, src/*/hooks/scripts/ask-format-check.sh, src/*/hooks/hooks.json | no | Medium |
 | G17 | Session start and ccsession | skill:ccsession-tag, hook:session-init.sh, hook:codegraph-session-start.sh, hook:pragmatic-subagent.js, hook:ccsession-session-start.sh, hook:ccsession-session-name.sh | docs/testing/release/G17-session-ccsession.md | src/*/skills/ccsession-tag/**, src/*/scripts/session-init.sh, src/*/hooks/scripts/codegraph-session-start.sh, src/*/hooks/scripts/pragmatic-subagent.js, src/*/skills/ccsession-tag/hooks/session-start.sh, src/*/skills/ccsession-tag/hooks/session-name.sh, src/*/hooks/hooks.json, src/*/cli/ic.py, src/*/output-styles/pragmatic.md | no | Medium |
 | G18 | Installer, doctor, MCP, version | cli:install, cli:install-skill, cli:update, cli:doctor, cli:mcp, cli:version | docs/testing/release/G18-installer-doctor.md | src/*/cli/m?in.py, src/*/cli/install*, src/*/cli/doctor.py, src/*/core/PRINCIPLES.md, src/*/core/RULES.md, src/*/mcp/**, src/*/rules/**, src/*/modes/**, src/*/templates/**, update.sh, pyproject.toml | no | Medium |
 | C1 | CI green on the staging head |  | docs/testing/release/XC-cross-cutting.md | ** | yes | Simple |


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. This is the re-review after the one fix pass. For F1.1 the fix pass (a) ran `make test` a second time after the last edits (the two release-testing edits): 41,253 passed, 3 failed, 86 skipped, 8 xfailed, exit 2 (`gates/test-summary.txt`; the first run is kept as `gates/test-summary-first-run.txt`), and (b) ran the three remaining failing tests on a clean export of the start commit (`git archive HEAD`, none of this work): all three fail there with the same messages (`gates/test-base-tree-three.txt`: `No module named ruff` twice, and a `git add` of a settings file in a throwaway repository under /tmp that exits 1). The test gate therefore cannot exit 0 in this environment before or after this work; the code of this change adds no failure. For F2.1 nothing in the files can change the finding: a Ruling is the owner's to give and the run has none for `tests/sweep/test_report.py`, `tests/cli/test_install_hooks.py`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` and `docs/testing/release/G16-guard-hooks.md`; `tests/skills/test_issue_protocol.py` has the Ruling of Task 14 (`progress.md`). The comparison and the explanation of each of the five paths are in `gates/changed-files.md` and `artifacts/allowed-list-differences.md`, and the run reports the four to the coordinator. Nothing is staged and nothing under `.claude/` is changed or staged. The other gate outputs are unchanged: sync, lint, verify-sync and the helper check exit 0.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/changed-files.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/changed-files.md
index 4f8bfcb82..cd442ef9f 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/changed-files.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/changed-files.md
@@ -30,10 +30,15 @@ Paths 2 to 5 have no recorded Ruling yet. They are the same kind of difference a
 | `make lint` | exit 0 | `lint.txt` |
 | `make verify-sync` | exit 0, "All components in sync" | `verify-sync.txt` |
 | `uv run python src/superclaude/cli/pragmatic_helper.py --check` | exit 0 | `pragmatic-helper-check.txt` |
-| `make test` | exit 2: 41,251 passed, 5 failed, 86 skipped, 8 xfailed | `test-summary.txt` (the non-passing lines; the full log is `.dev/issues/1298/gates-test-full.txt`, a working file that is never staged) |
+| `make test`, first run | exit 2: 41,251 passed, 5 failed, 86 skipped, 8 xfailed | `test-summary-first-run.txt` |
+| `make test`, second run (after the last edits of this work) | exit 2: 41,253 passed, 3 failed, 86 skipped, 8 xfailed | `test-summary.txt` (the non-passing lines; the full log is `.dev/issues/1298/gates-test-full-2.txt`, a working file that is never staged) |
 
-The five failures of `make test`:
-- Two tests of `tests/skills/test_release_testing_coverage.py` failed because of this change (path 4 and 5 above). After the two edits they pass (`test-rerun-of-the-five.txt`: 2 passed), and every test file that reads the catalogue passes (`test-rerun-release-testing.txt`: 446 passed, 6 xfailed; the four files of `tests/skills/test_release_testing_coverage.py`, `test_release_testing_step_files.py`, `test_release_testing_record.py` and `test_release_testing_protocol.py` passed in a separate run, 619 passed).
-- Three tests fail for reasons that are not in files of this change, and none of them can pass in this environment: `tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval` and `::test_ruff_passes_on_real_adapter_module` run `python -m ruff` and the venv has no `ruff` module (`No module named ruff`); `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` runs `git add .claude/settings.local.json` in a throwaway repository under `/tmp` and that call exits 1 on this machine. The error text of each is in `test-rerun-of-the-five.txt`. Installing `ruff` into the venv was not done (an install needs an approval this run does not hold).
+The first run had five failures. Two tests of `tests/skills/test_release_testing_coverage.py` failed because of this change (paths 4 and 5 above); after the two edits they pass in the second full run (`test-rerun-of-the-five.txt` and `test-rerun-release-testing.txt` hold the targeted reruns that came first).
 
-So the full run did not exit 0, and the cause of the remaining three is the environment. No later full run was made after the two edits of paths 4 and 5, because a full run takes about 43 minutes; the tests that read those two files were rerun instead (above), and no other test reads them (a search of `tests/` for their paths finds eight test files: seven `tests/skills/test_release_testing_*.py` files and `tests/pr_submit/test_planted_instruction.py`; all eight were rerun after the edits and passed).
+The three failures that remain in the second run do not come from this change, and none of them can pass in this environment:
+- `tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval` and `::test_ruff_passes_on_real_adapter_module` run `python -m ruff` and the venv has no `ruff` module (`No module named ruff`).
+- `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` runs `git add .claude/settings.local.json` in a throwaway repository under `/tmp`, and that call exits 1 on this machine.
+
+Evidence that they do not come from this change: `test-base-tree-three.txt` runs the same three tests on a clean export of the start commit (`git archive HEAD`, none of this work) and all three fail there with the same messages. Installing `ruff` into the venv was not done (an install needs an approval this run does not hold).
+
+So `make test` does not exit 0 in this environment, before or after this work; the difference between the start commit and this tree is nil for the test gate (the same three tests fail, and 41,253 others pass).
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/exit-codes.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/exit-codes.txt
index 49d9b8dd8..bf4719eb4 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/exit-codes.txt
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/exit-codes.txt
@@ -2,4 +2,4 @@ sync-dev exit=0
 lint exit=0
 verify-sync exit=0
 helper style check exit=0
-make test exit=2 (41,251 passed, 5 failed, 86 skipped, 8 xfailed; 2 of the failures were caused by this change and now pass, 3 are environment-only; see changed-files.md)
+make test exit=2 (second run: 41,253 passed, 3 failed, 86 skipped, 8 xfailed; the 3 fail the same way on a clean export of the start commit, see test-base-tree-three.txt and changed-files.md)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-base-tree-three.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-base-tree-three.txt
new file mode 100644
index 000000000..4947116c5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-base-tree-three.txt
@@ -0,0 +1,17 @@
+command: the three tests run on a clean export of the start commit aa218cd154bd126da834dfb2ef6d9deec42ba60b (git archive, no changes of this work), with PYTHONPATH on the export's src/ (superclaude imported from <export>/src/superclaude/__init__.py)
+exit=1
+
+============================= test session starts ==============================
+=================================== FAILURES ===================================
+E   AssertionError: Expected TID251 ban-api violation in ruff output; got: ''
+E   assert 'TID251' in ''
+E    +  where '' = CompletedProcess(args=['<real-tree>/.venv/bin/python', '-m', 'ruff', 'check...1, stdout='', stderr='<real-tree>/.venv/bin/python: No module named ruff\n').stdout
+E   AssertionError: adapter module trips its own ban rule: '' '<real-tree>/.venv/bin/python: No module named ruff\n'
+E   assert 1 == 0
+E    +  where 1 = CompletedProcess(args=['<real-tree>/.venv/bin/python', '-m', 'ruff', 'check...1, stdout='', stderr='<real-tree>/.venv/bin/python: No module named ruff\n').returncode
+E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-1212/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
+=========================== short test summary info ============================
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+============================== 3 failed in 8.43s ===============================
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary-first-run.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary-first-run.txt
new file mode 100644
index 000000000..30c928161
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary-first-run.txt
@@ -0,0 +1,151 @@
+command: make test (full suite, run once; the verbose line of every passing test is left out; the full log is kept in .dev/issues/1298/gates-test-full.txt, a working file that is never staged)
+Running tests...
+uv run pytest
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python
+cachedir: .pytest_cache
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1298
+configfile: pyproject.toml
+testpaths: tests
+plugins: anyio-4.16.0, superclaude-6.4.1
+collecting ... collected 41349 items / 1 skipped
+
+tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval FAILED [  4%]
+tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module FAILED [  4%]
+tests/skills/test_api_error_detection_run.py::test_halt_is_detected_within_minutes_on_a_simulated_clock 
+detected at +10 min after the error (first sweep at or after W=10; sweeps every 5 min; transcript age 10 min >= 5)
+PASSED [ 60%]
+tests/skills/test_api_error_recovery_run.py::test_recoverable_error_run_detect_record_send_resume 
+  +0 min sweep: not-due send_allowed=False (last transcript entry is 0:00:00 old, needs 5 min; 0:00:00.139000 since last semantic progress, needs W=10 min)
+  +5 min sweep: not-due send_allowed=False (0:05:00.139000 since last semantic progress, needs W=10 min)
+  +10 min sweep: S12 send_allowed=True (terminal API error, idle at an empty prompt, W and transcript age reached)
+  +10 min sent the retry message once for incident cdd68c50
+  +15 min sweep: not-due send_allowed=False (no terminal API error in the latest completed turn: the generic S3 path, not this message)
+  +15 min substantive resumed work seen (a new assistant turn)
+  detect +10 min -> record intent in run notes -> send once (+10 min) -> observe progress +15 min | gateway message requests: 2 | simulated coordinator, scripted gateway
+PASSED [ 60%]
+tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message 
+  REAL CLI (simulated coordinator, scripted gateway): detect +10 min -> send once -> observe progress +15 min | gateway message requests: 2
+PASSED [ 60%]
+tests/skills/test_issue_estimate_filter.py::test_precision_report_on_the_fixture_set 
+ESTIMATE FILTER PRECISION (fixture set: issue 721 body, its review comment, findings comment, MASKED_LINES and KEPT_LINES)
+  lines that should survive: 72; survived: 72 (precision 100.0%)
+  lines that should be masked: 45; masked: 45 (recall 100.0%)
+  masked-pattern fixture lines that survived: 0
+  requirement lines lost: 0
+PASSED [ 66%]
+tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified FAILED [ 67%]
+tests/skills/test_release_testing_coverage.py::test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists FAILED [ 71%]
+tests/skills/test_release_testing_coverage.py::test_removing_a_covers_name_fails_and_names_the_surface FAILED [ 71%]
+tests/skills/test_turn_end_marker.py::test_every_pause_in_a_skill_or_command_ends_with_the_marker_or_is_exempt 
+ok     src/superclaude/commands/coordinator.md:43: 'wait for the person'
+EXEMPT src/superclaude/skills/ccsession-tag/README.md:1022: 'Stop and ask'
+ok     src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:350: 'Wait for explicit user sign-off'
+ok     src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135: 'Wait for user'
+ok     src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:39: 'STOP and ask'
+ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31: 'wait for the person'
+ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:104: 'wait for the person'
+ok     src/superclaude/skills/sc-git-protocol/refs/submodule.md:48: 'Stop and ask'
+ok     src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:100: 'STOP and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/refs/claim.md:203: 'approve the plan'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:79: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45: 'Stop and ask'
+ok     src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:37: 'approve the plan'
+ok     src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:177: 'Reply **yes**'
+PASSED [ 75%]
+
+=================================== FAILURES ===================================
+__________ test_ruff_flags_synthetic_anthropic_import_under_cli_eval ___________
+tests/cli/eval/test_claude_process_adapter.py:457: in test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+    assert "TID251" in result.stdout, (
+E   AssertionError: Expected TID251 ban-api violation in ruff output; got: ''
+E   assert 'TID251' in ''
+E    +  where '' = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python', '-m', 'ruff', 'check', '--no-cache', '/home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/eval/_t02_19_ban_probe.py'], returncode=1, stdout='', stderr='/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n').stdout
+___________________ test_ruff_passes_on_real_adapter_module ____________________
+tests/cli/eval/test_claude_process_adapter.py:481: in test_ruff_passes_on_real_adapter_module
+    assert result.returncode == 0, (
+E   AssertionError: adapter module trips its own ban rule: '' '/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n'
+E   assert 1 == 0
+E    +  where 1 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python', '-m', 'ruff', 'check', '--no-cache', '--select=TID251', '/home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/eval/claude_process.py'], returncode=1, stdout='', stderr='/home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/bin/python: No module named ruff\n').returncode
+________________ test_ws_tracked_settings_file_is_not_modified _________________
+tests/skills/test_issue_orca_worktree.py:3275: in test_ws_tracked_settings_file_is_not_modified
+    git(wt, "add", WS_FILE)
+tests/skills/test_issue_orca_worktree.py:204: in git
+    proc = subprocess.run(
+/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-1175/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
+_______ test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists _______
+tests/skills/test_release_testing_coverage.py:419: in test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists
+    assert_clean(coverage_problems(rows, shipped))
+tests/skills/test_release_testing_coverage.py:414: in assert_clean
+    assert not problems, "\n" + "\n".join(problems)
+E   AssertionError: 
+E     hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file
+E   assert not ['hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file']
+___________ test_removing_a_covers_name_fails_and_names_the_surface ____________
+tests/skills/test_release_testing_coverage.py:518: in test_removing_a_covers_name_fails_and_names_the_surface
+    assert_clean(coverage_problems(load_rows(catalogue), shipped))
+tests/skills/test_release_testing_coverage.py:414: in assert_clean
+    assert not problems, "\n" + "\n".join(problems)
+E   AssertionError: 
+E     hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file
+E   assert not ['hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file']
+=============================== warnings summary ===============================
+tests/audit/test_invariant_preservation_NFR_6_through_10.py::TestInvariant3_PersistentArtifact::test_canonical_subdirs_all_present
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/lib/python3.11/site-packages/_pytest/fixtures.py:1392: PytestRemovedIn10Warning: Class-scoped fixtures defined as instance methods are deprecated.
+  Instance attributes set in the 'observed_subdirs' fixture will NOT be visible to test methods,
+  as each test gets a new instance while the fixture runs only once per class.
+  Use a @classmethod decorator below @pytest.fixture and set attributes on cls instead.
+  See https://docs.pytest.org/en/stable/deprecations.html#class-scoped-fixture-as-instance-method
+    fixturefunc = resolve_fixture_function(fixturedef, request)
+
+tests/audit/test_invariant_preservation_NFR_6_through_10.py::TestInvariant4_ZeroTrustQA::test_pass_bullet_byte_identical
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/lib/python3.11/site-packages/_pytest/fixtures.py:1392: PytestRemovedIn10Warning: Class-scoped fixtures defined as instance methods are deprecated.
+  Instance attributes set in the 'rf_qa_text' fixture will NOT be visible to test methods,
+  as each test gets a new instance while the fixture runs only once per class.
+  Use a @classmethod decorator below @pytest.fixture and set attributes on cls instead.
+  See https://docs.pytest.org/en/stable/deprecations.html#class-scoped-fixture-as-instance-method
+    fixturefunc = resolve_fixture_function(fixturedef, request)
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_runs_without_tasklist
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:90: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_does_not_launch_reflect_audit_machinery
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:109: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_does_not_write_lock_by_default
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:133: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_output_is_metadata_only
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:157: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_output_redacts_raw_payload_body
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/cli/reflect/test_contract_status_cli.py:259: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_wrong_operand_state_mutation_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_loaded_start_index' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_sentinel_ambiguity_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_replayed_event_offset' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+FAILED tests/skills/test_release_testing_coverage.py::test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists
+FAILED tests/skills/test_release_testing_coverage.py::test_removing_a_covers_name_fails_and_names_the_surface
+= 5 failed, 41251 passed, 86 skipped, 8 xfailed, 9 warnings in 2570.81s (0:42:50) =
+make: *** [Makefile:15: test] Error 1
+test exit=2
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary.txt
index 30c928161..f54cf09c5 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary.txt
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/test-summary.txt
@@ -1,4 +1,4 @@
-command: make test (full suite, run once; the verbose line of every passing test is left out; the full log is kept in .dev/issues/1298/gates-test-full.txt, a working file that is never staged)
+command: make test (full suite, second run, after the last edits of this work; the verbose line of every passing test is left out; the full log is .dev/issues/1298/gates-test-full-2.txt, a working file that is never staged)
 Running tests...
 uv run pytest
 ============================= test session starts ==============================
@@ -36,8 +36,6 @@ ESTIMATE FILTER PRECISION (fixture set: issue 721 body, its review comment, find
   requirement lines lost: 0
 PASSED [ 66%]
 tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified FAILED [ 67%]
-tests/skills/test_release_testing_coverage.py::test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists FAILED [ 71%]
-tests/skills/test_release_testing_coverage.py::test_removing_a_covers_name_fails_and_names_the_surface FAILED [ 71%]
 tests/skills/test_turn_end_marker.py::test_every_pause_in_a_skill_or_command_ends_with_the_marker_or_is_exempt 
 ok     src/superclaude/commands/coordinator.md:43: 'wait for the person'
 EXEMPT src/superclaude/skills/ccsession-tag/README.md:1022: 'Stop and ask'
@@ -77,23 +75,7 @@ tests/skills/test_issue_orca_worktree.py:204: in git
     proc = subprocess.run(
 /home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/subprocess.py:571: in run
     raise CalledProcessError(retcode, process.args,
-E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-1175/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
-_______ test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists _______
-tests/skills/test_release_testing_coverage.py:419: in test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists
-    assert_clean(coverage_problems(rows, shipped))
-tests/skills/test_release_testing_coverage.py:414: in assert_clean
-    assert not problems, "\n" + "\n".join(problems)
-E   AssertionError: 
-E     hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file
-E   assert not ['hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file']
-___________ test_removing_a_covers_name_fails_and_names_the_surface ____________
-tests/skills/test_release_testing_coverage.py:518: in test_removing_a_covers_name_fails_and_names_the_surface
-    assert_clean(coverage_problems(load_rows(catalogue), shipped))
-tests/skills/test_release_testing_coverage.py:414: in assert_clean
-    assert not problems, "\n" + "\n".join(problems)
-E   AssertionError: 
-E     hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file
-E   assert not ['hook:ask-format-check.sh is shipped (_FRESHNESS_SCRIPTS) but is in no `covers` cell: add it to `templates/catalogue.md` and its step file']
+E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-1214/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
 =============================== warnings summary ===============================
 tests/audit/test_invariant_preservation_NFR_6_through_10.py::TestInvariant3_PersistentArtifact::test_canonical_subdirs_all_present
   /home/coder/workspaces/worktrees/IronClaude/issue-1298/.venv/lib/python3.11/site-packages/_pytest/fixtures.py:1392: PytestRemovedIn10Warning: Class-scoped fixtures defined as instance methods are deprecated.
@@ -144,8 +126,6 @@ tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_senti
 FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
 FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
 FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
-FAILED tests/skills/test_release_testing_coverage.py::test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists
-FAILED tests/skills/test_release_testing_coverage.py::test_removing_a_covers_name_fails_and_names_the_surface
-= 5 failed, 41251 passed, 86 skipped, 8 xfailed, 9 warnings in 2570.81s (0:42:50) =
+= 3 failed, 41253 passed, 86 skipped, 8 xfailed, 9 warnings in 2566.72s (0:42:46) =
 make: *** [Makefile:15: test] Error 1
 test exit=2
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T29.AC1 at=.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/exit-codes.txt:5 anchor="the outputs of the full test run, the lint run and the sync check are saved under `./artifacts/gates/` and each exited 0" chk=y,n,n,n family=gate-test-run-not-green fix=make the full test run exit 0, or get a recorded Ruling that accepts the 3 environment failures; the evidence for that Ruling should show the 3 failing tests also fail on the start sha, and the full suite should be rerun after the catalogue and G16 edits, because the saved full run predates them covers="each exited 0" first=start origin=new: the full `make test` run exited 2 with 5 failures; two were fixed afterwards but only by rerunning the eight test files that read the two edited files, and three still fail; the report calls them environment-only but nothing in the evidence shows they fail on the start sha too.
F2.1 sev=blocking trigger=B1 ac=T29.AC2 at=.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/gates/changed-files.md:99-109 anchor="every changed or untracked path is in the list above, is the task package, or lies under `.dev/issues/` or `.dev/brainstorms/`" chk=y,n,n,n family=paths-outside-allowed-list fix=get a recorded Ruling for the four paths without one (tests/sweep/test_report.py, tests/cli/test_install_hooks.py, src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md and docs/testing/release/G16-guard-hooks.md), as progress.md has for tests/skills/test_issue_protocol.py; or, if the owner does not accept them, drop the edits covers="a path outside that list fails the gate" first=start origin=new: five changed paths are outside the 35-path allowed list and are not the task package or working files; only tests/skills/test_issue_protocol.py has a Ruling; the other four have none and changed-files.md says so.
Saved-probe re-check hit locations (may be empty): family gate-test-run-not-green (grep -n -F -e "make test exit" gates/exit-codes.txt): hit location: gates/exit-codes.txt:5
family paths-outside-allowed-list (grep -n -F -e "Ruling:" progress.md): hit location: progress.md:49 (the Ruling of Task 14 only)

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
