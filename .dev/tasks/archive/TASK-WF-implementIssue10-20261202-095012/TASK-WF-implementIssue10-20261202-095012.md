---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementIssue10-20261202-095012
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# Cross-caller review-panel check and final caller document (issue 1009, RP-12)

Source: ./source.md
Goal: One deterministic test in `tests/review/test_review_cross_caller.py` shows that spec-panel and reflect's `panel` engine resolve the same template through the same resolver and parse their findings through the shared finding model under RP-5's grading statement, and `docs/reference/review-panel-callers.md` describes the shipped paths with rollback notes. No production feature code.

## Constraints

- Only two repo paths may change: `tests/review/test_review_cross_caller.py` (new) and `docs/reference/review-panel-callers.md` (existing, from pull request 1058). The task package under `.dev/tasks/` and its `./artifacts/` folder are not counted: they are always staged. Nothing under `src/superclaude/` changes. A failure that needs a production change goes back to RP-5 (issue 1002), RP-6 (issue 1003) or RP-10 (issue 1007) and is reported, not fixed here.
- Do not fake the missing pieces and do not build them. At plan time RP-5 (pull request 1068), RP-6 (1070), RP-9 (1072) and RP-10 (1073) are open plan-only pull requests; reflect on `origin/integration` rejects `--t2-engine panel` and defaults to `legacy`. A mocked, skipped or text-only check is never reported as completed cross-caller evidence.
- Owner answer D2-b (https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557): workflow keeps calling reflect with defaults. Add no explicit panel flag leg and no Wave 4R change. Issue 520 acceptance item 4 stays "not covered until reflect's default changes".
- Mocks may stand in for model output only. They never replace template resolution or finding parsing, the two boundaries under test.
- Keep reflect's stable contract 1.9.0 and its verdict expectations untouched (`tests/cli/reflect/test_verdict_mapping.py` keeps at least 38 `def test_` lines).
- Every `gh` command in this plan passes `--repo IronbellyOrg/IronClaude` (project rule: a fork's `gh` can default to the upstream parent). Never stage anything under `.claude/`. Post nothing on any issue; delete no worktree or branch.
- `./artifacts/` always means the artifacts folder inside this task package, never the project-root `artifacts/` folder.

## Phase 1: Dependency checkpoint

## Task 1: Record what the dependencies shipped and fix the test depth

Run `git fetch origin`, then for each of RP-5 (pull request 1068, branch `ironbelly/issue-1002`), RP-6 (1070, `ironbelly/issue-1003`), RP-9 (1072, `ironbelly/issue-1006`) and RP-10 (1073, `ironbelly/issue-1007`) read the pull request state with `gh pr view <number> --repo IronbellyOrg/IronClaude --json state,mergedAt` and, when merged, the names it shipped on `origin/integration`. Check these specific names with `git grep` on `origin/integration`: `GRADING_STATEMENT`, `check_citation_file` and `check_finding_citations` in `src/superclaude/cli/review/findings.py` (RP-5 plan); a `panel` value in the `--t2-engine` line of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 3.1 and a `**Panel-mode steps` block in section 4.3a (RP-10 plan); `tests/cli/reflect/test_panel_engine.py`. Record which template each caller names today: spec-panel's loop prompt `src/superclaude/rules/prompts/document_review_loop_prompts.md` section "Review panel" passes no `--template`, so it gets the packaged default that `src/superclaude/cli/review/data/review-default.json` selects (`wonsol` on `ef96fe409`); reflect's shadow step 1 in `SKILL.md` section 4.3a passes `--template @reflect-pre`. Also record whether `ledger.merge_round` (`src/superclaude/cli/review/ledger.py`) accepts a findings-v2 block on `origin/integration` (today it parses findings-v1 only), and what form `GRADING_STATEMENT` has if it exists (prose text or structured data). State in the note whether "the same template" holds at the checked commit; if the two callers name different templates, say so plainly and send it to the coordinator as a question for RP-4/RP-10, not as something this issue resolves. Write `./artifacts/dependency-checkpoint.md` with a table (dependency, state, names found, which test legs it unlocks) and the decision: each leg of Tasks 2 and 3 either runs for real or is written as waiting, naming issue 1002 or 1007.

Acceptance criteria:
- `./artifacts/dependency-checkpoint.md` exists, carries the commit SHA it was read at, and has one row each for issues 1002, 1003, 1006 and 1007 with state taken from the `gh pr view --repo IronbellyOrg/IronClaude` output and `git grep` hits, not from this plan.
- The note names the template each caller resolves at that commit, says whether they are the same template, and says whether `merge_round` accepts findings-v2.
- The note lists every test leg as `runs for real`, `waits for issue 1002` or `waits for issue 1007`, matching the decision used by Tasks 2 and 3.

## Phase 2: The cross-caller test

## Task 2: Create the resolution legs of tests/review/test_review_cross_caller.py

Depends on: Task 1

Create `tests/review/test_review_cross_caller.py` with `from __future__ import annotations`, `CliRunner` and `from superclaude.cli.main import main`, following the helper style of `tests/review/test_review_cli.py` (`CliRunner().invoke(main, list(args))`). Make the result independent of the machine: use `monkeypatch` to unset `SUPERCLAUDE_REVIEW_ENV`, `T3Model01`, `SUPERCLAUDE_REVIEW_PANEL` and `SUPERCLAUDE_REVIEW_TIERS`, set `HOME` to a temporary folder and run from a temporary working folder with no `.superclaude/review-panel.json` (the pattern at `tests/review/test_review_default_template.py:16-21` covers part of this; extend it for the other variables). Leg A (spec-panel resolution): read the `superclaude review panel resolve ...` command out of `src/superclaude/rules/prompts/document_review_loop_prompts.md` section "Review panel" with a regular expression, so the test breaks if the prompt changes its command, fill `--run-id` with a fixed string and `--kind` with `first` (the prompt's `<first or re-review>` is a choice, and `panel_cmd.py` accepts only those two values), then run exactly those arguments through `main`. Leg B (reflect panel engine resolution): read the `superclaude review panel resolve ...` command out of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 4.3a (shadow step 1 today, the `panel` engine's step once RP-10 merges), fill `--run-id` with the same fixed string, and omit `--hard-exclude-class` as the skill itself directs when the executor class is unknown (`executor_class_source: unknown`), so every placeholder has a value and the reviewer list does not depend on an executor class. Compare the two JSON results: assert `template_sha256` is equal, and compare `tiers_sha256`, schema `review-panel-resolution/1` and, only when the two commands carry the same flags, the reviewer list. When the templates differ the leg does not pass: mark it with `pytest.mark.skip(reason="waits for the coordinator decision on the template (RP-4 / RP-10): spec-panel resolves <name>, reflect resolves <name>")` or an expected failure with a strict flag, naming both template names read from the resolution output, and never assert the difference as the expected result. Do not call `superclaude.cli.review.panel.resolve` directly from the test for either leg, and do not run one command twice under two labels. If RP-10 has not merged, mark leg B with `pytest.mark.skip(reason="waits for issue 1007 (RP-10 panel engine)")` so the report shows a skip, never a pass.

Acceptance criteria:
- `uv run pytest tests/review/test_review_cross_caller.py -q` runs leg A and passes; leg B passes only when issue 1007 is merged and the two templates are equal, otherwise it is reported as skipped or expected-failed with a reason naming issue 1007 or the two template names.
- Each leg takes its command from the caller's own instruction file, so editing either file's resolve command changes the test result; the test fails with a clear message when the command line cannot be found.
- Setting `SUPERCLAUDE_REVIEW_ENV` or placing a `.superclaude/review-panel.json` in the real home folder does not change the leg results (the test controls both).
- No file under `src/superclaude/` is modified (`git diff origin/integration --stat -- src/` prints nothing).

## Task 3: Add the shared finding-model and grading legs to the same test file

Depends on: Task 2

In `tests/review/test_review_cross_caller.py`, add leg C. Spec-panel half (runs today): build one small spec-panel reviewer report in the findings-v1 format that `src/superclaude/cli/review/findings.py` `parse_block` reads, reuse fixtures from `tests/review/fixtures/` where they fit, and push it through `superclaude review merge` (`src/superclaude/cli/review/merge_cmd.py` `command`, which calls `ledger.merge_round`) into a ledger; assert the row shape (`id`, status `open`, anchor or citations as RP-5 allows) and one merged verdict. Reflect half (runs today, separately): build one reflect reviewer report in the findings-v2 format that `src/superclaude/cli/review/findings_v2.py` `parse_block` reads (as `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` describes it), parse it with `findings_v2.parse_block` and run it through `superclaude review cluster`, the route reflect's own shadow steps use (`SKILL.md` section 4.3a step 6), and assert the same row fields that exist in both formats. Do not send the findings-v2 report through `review merge` while `ledger.merge_round` parses findings-v1 only: that joint merge into one ledger is leg C-joint, marked `pytest.mark.skip(reason="waits for issue 1002 (RP-5 shared finding model)")` until Task 1 records that `merge_round` accepts findings-v2. Leg D (grading rules): for the four boundary rules RP-5 settles (optional anchor when citations exist; prior lines refused inside findings-v2; empty findings-v2 completeness only with assigned and fully observed coverage rows, none assigned refused; `reflect_category` forcing MAJOR to be blocking), add one compact case per rule. Each case names the parser or parsers it applies to as RP-5's grading statement places it (the findings-v1 parser, the findings-v2 parser, or both) and feeds each named parser an input valid for that parser; it never feeds one input to a parser the rule does not apply to. Each case takes its expected outcome from RP-5's shipped interface recorded in Task 1: when `GRADING_STATEMENT` is structured data the case reads it; when it is prose the case asserts the named parser's behaviour and quotes the statement's sentence for that rule in its docstring. This test defines no grading policy of its own. Leg D waits for issue 1002: until `GRADING_STATEMENT` exists on integration, write leg D with `pytest.mark.skip(reason="waits for issue 1002 (RP-5 grading statement)")`. Finally add leg E, labelled STATIC in its docstring as `tests/skills/test_spec_panel_review_loop.py` does: workflow's Wave 4 invocation line in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` contains `/sc:reflect --mode pre` and no `--t2-engine`, and reflect's `SKILL.md` section 3.1 states the default engine is `legacy`; the docstring says this checks instruction text only, records issue 520 item 4 as not covered, and must be revisited if reflect's default changes.

Acceptance criteria:
- The spec-panel half and the reflect half of leg C pass against `ef96fe409` or later using the real `parse_block` functions, `merge_cmd` and the cluster command, with no hand-built finding dictionaries passed straight to `ledger.merge_round`.
- Leg C-joint and leg D have their cases (four for leg D, named after the four rules); they pass when issue 1002 is merged and otherwise show as skipped with a reason naming issue 1002. No leg D assertion repeats a rule the test author wrote; each reads or quotes the outcome from RP-5's shipped interface.
- Leg E passes and its docstring contains the words `STATIC` and `520`.
- `uv run pytest tests/review/test_review_cross_caller.py -q` ends with zero failures and zero errors, and the file is about 350 lines or less (an estimate, not a pass condition).

## Phase 3: The caller document

## Task 4: Update docs/reference/review-panel-callers.md to the shipped paths with rollback notes

Depends on: Task 1, Task 3

Edit the existing `docs/reference/review-panel-callers.md` in place (do not recreate it). Update the "Checked against" line (line 3, now `1148b90fab`) to the commit Task 1 recorded. Update the caller table rows for spec-panel, reflect and workflow to the paths that have shipped at that commit, using what `./artifacts/dependency-checkpoint.md` recorded: the reflect row describes the `panel` engine only if RP-10 merged, otherwise it keeps `legacy` and `shadow` and says `panel` is rejected; the workflow row keeps "defaults for every other flag" and states, in the owner's D2-b words, that workflow does not pass an explicit panel flag and that issue 520 item 4 is recorded as not covered until reflect's default changes. Add a short section "Cross-caller test" that names `tests/review/test_review_cross_caller.py`, lists which legs are executable and which are STATIC instruction checks (as Tasks 2 and 3 left them), and lists any leg still waiting on issue 1002 or 1007. Add a section "Rollback" with one entry per route in the caller table: how to undo this issue's change (revert the change to `docs/reference/review-panel-callers.md` and delete `tests/review/test_review_cross_caller.py`), and the existing controls the document can point to from source (for reflect the default `--t2-engine legacy`; for spec-panel the documented fallback that runs one reviewer when the `superclaude` command is not installed, described as a fallback and not as a switch). State that reverting this issue does not revert RP-5, RP-6 or RP-10 production behavior. Reword the sentence at line 5 that says the page "changes no code, skill, prompt, test, finding model or default engine" so it stays true now that this issue adds a test. Keep the glossary, the retired-surface list and the absent-command section; change a line number only after rereading its source at the checked commit. Before editing, run `git grep -n "review-panel-callers" -- tests src` and keep any text a test pins (none was found when this plan was written).

Acceptance criteria:
- The document contains the headings `Cross-caller test` and `Rollback`, the new commit SHA, and the sentence that issue 520 item 4 is not covered until reflect's default changes.
- Every `path:line` the edited rows cite matches the file at the checked commit (spot-check each cited line with a read; a mismatch is fixed or the line number is removed).
- `git diff origin/integration --stat -- docs/reference/review-panel-callers.md` lists only that file, and the sentence at line 5 no longer claims the page adds no test.

## Phase 4: Gate and hand-off

## Task 5: Run the G-A gate and write the pull request notes

Depends on: Task 3, Task 4

From the repo root, on a checkout rebased on current `origin/integration`, run in this order and save the combined output to `./artifacts/g-a.log` (the artifacts folder of this task package): `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, then `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`. Make sure `tests/cli/reflect/test_panel_contract_lint.py` is inside that pytest run (it is under `tests/cli/reflect`) and name it in the log. Run `git diff origin/integration --stat` into `./artifacts/diff-stat.log`. Write `./artifacts/pr-body-notes.md` with: what changed (the new test file and the document); the commit SHA of `origin/integration` the gate ran on; the gate result with fresh counts (never reuse the 1325 passed, 1 skipped baseline of `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` as this run's result); a table of the test legs that run for real and those that wait, each naming issue 1002 or 1007 or the coordinator template question; the D2-b record link and the line "issue 520 item 4: not covered until reflect's default changes"; the pull request target (this fork's `integration` branch, opened through `/sc:pr-submit --monitor 3`); and one line saying the coordinator posts the D2-b link, the pull request and the gate output on issue 1009.

Acceptance criteria:
- `./artifacts/g-a.log` shows `make sync-dev` and `make verify-sync` exit 0 with no drift, `make lint` clean, pytest with zero failures and zero errors, and a `grep -c` line printing at least 38; skipped legs are shown as skips with their reason and are counted in the notes.
- `./artifacts/diff-stat.log` lists only `tests/review/test_review_cross_caller.py`, `docs/reference/review-panel-callers.md` and the package under `.dev/tasks/` (the `.claude/` copies are ignored).
- `./artifacts/pr-body-notes.md` exists, names the gate commit SHA, and contains a line per waiting leg of the form `waits for issue <number>`; if no leg waits it says so.
