# Handoff note for issue 1414 (same-blocker stop applied by `remediate.py route`)

Nothing is committed or pushed. This note records what ran, what it showed and what a person must do next.

## 1. Command results (outputs are next to this note)

| Command | Result | Output file |
|---|---|---|
| `make sync-dev` | exit 0 | `./t14-sync-dev.log` |
| `make lint` (architecture check and `ruff check .`) | exit 0, "All checks passed!" | `./t14-lint.log` |
| `make verify-sync` | exit 0, "All components in sync." | `./t14-verify-sync.log` |
| `uv run pytest tests/skills -q`, first run, default environment | **1 failed**, 8313 passed, 17 skipped, 2 xfailed (13 min 44 s) | `./t14-tests-skills.log` |
| `uv run pytest tests/skills -q`, second run, empty user-level config folder (`XDG_CONFIG_HOME` set to a new empty folder) | **8314 passed**, 17 skipped, 2 xfailed, exit 0 (12 min 45 s) | `./t14-tests-skills-clean.log` |
| the nine read-only test files (seven reader files of section 8 of `./source.md`, `tests/agents/test_workflow_reviser_readonly.py`, `tests/review/test_review_loop_end_to_end.py`) | 224 passed, exit 0 | `./t14-readers.log` |

**The one failure of the first run is not caused by this change; it comes from this machine's user-level git settings, and the whole `tests/skills` run passes when they are left out (second run).** `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fails at its own set-up step, line 3275: its call `git add .claude/settings.local.json` inside a temporary repository exits 1, before any repository code runs. It fails the same way when run alone. This change touches none of the files that test reads. Cause, found by the Task 14 reviewer: this machine's global git ignore file (line 3 of `/home/coder/.config/git/ignore`) holds `**/.claude/settings.local.json`, so `git add` of that path fails in any temporary repository here. Run alone with an empty `XDG_CONFIG_HOME` folder the test passes (observed), which confirms the cause. It was not run on the base commit, so "already failing before this change" is an inference from where it fails, not an observed fact. In the first run all 8313 other tests of `tests/skills`, including every test in `tests/skills/test_workflow_remediation.py`, pass.

## 2. What changed

- `remediate.py`: `route()` takes `repeats` and has the new first row R0 (`escalate` when a blocking finding repeats a blocker); new helpers `_LINK_RE`, `_whole_token`, `_fence_problem`, `_card`, `_check_current_card` (rules V3 to V9), `repeat_count` (rules V10 to V13 and the counting), `_surgical_open`, `_narrow_state`; `_cmd_route` and the `route` parser take `--review <REPORT.md>`.
- Protocol text: `refs/remediation.md`, `SKILL.md`, `refs/return-contract.md` and the shared prompt file `document_review_loop_prompts.md`, each with a byte-equal plugin twin.
- Tests: `tests/skills/test_workflow_remediation.py`. The red run against the unchanged `route` is `./t1-red.log`; the old answer of the CLI is `./t6-old-decision.log`.

## 3. The strict reading was put to the owner

The strict reading of the same-blocker rule (the first review does not count, so the earliest stop is the routing of review 3, saving at most one fix cycle) was put to the owner. The answer is recorded in `./owner-confirmation.md`: "Issue 1414 - Strict".

## 4. Residual (section 9 of `./source.md`)

The stop is mechanical only for links the reviewer wrote. When review 2 has no findings block or no `repeat_of` links, the stop does not fire and the cap decides at the fourth review, one fix cycle later. A retried reviewer could delete its links to clear a refusal. That the `reflect-reviewer` writes `repeat_of` with the right `n` from the brief alone has not been run live.

## 5. Result of `./stored-cards-check.md`

34 stored cards hold a closed findings block. 11 use the older grading format and cannot be compared. Of 23 graded with `Blocking (` words, 9 match and 14 differ by a plain text count (most grade in prose, not in table rows). One real disagreement: `TASK-WF-foldDiffgate2-20261202-000932` carries the grade as `"grade": "Blocking (Decision)"` and no `"blocking": true` key. Rule V6 would refuse a call on such a card in the narrow state; the new reviewer brief asks for the findings-v1 shape, where `blocking` is a required key.

## 6. Process rule for the pull request

The pull request is opened only through the repository's PR-submit command at monitor level 3 (`/sc:pr-submit --monitor 3`), after the owner's typed go, against the `IronbellyOrg/IronClaude` fork. Its returned link must start with `https://github.com/IronbellyOrg/IronClaude/pull/`. This plan contains no step that opens a pull request.

## 7. Staged paths (taken after the last staging)

The list is appended below by the final staging step.

```text
.dev/tasks/archive/TASK-WF-designSpec-20261216-163856/TASK-WF-designSpec-20261216-163856.md
.dev/tasks/archive/TASK-WF-designSpec-20261216-163856/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-designSpec-20261216-163856/artifacts/codegraph-grounding.md
.dev/tasks/archive/TASK-WF-designSpec-20261216-163856/return-contract.yaml
.dev/tasks/archive/TASK-WF-designSpec-20261216-163856/source.md
.dev/tasks/archive/TASK-WF-designSpec-20261216-175846/TASK-WF-designSpec-20261216-175846.md
.dev/tasks/archive/TASK-WF-designSpec-20261216-175846/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-designSpec-20261216-175846/artifacts/codegraph-grounding.md
.dev/tasks/archive/TASK-WF-designSpec-20261216-175846/return-contract.yaml
.dev/tasks/archive/TASK-WF-designSpec-20261216-175846/source.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/TASK-WF-designSpec-20261216-190119.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/codegraph.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/old-plan.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/owner-confirmation.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/plan.diff
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/pr-handoff.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/prior-findings.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T1/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T1/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T10/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T10/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T11/notes.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T11/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T11/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T12/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T12/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T13/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T13/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T14/notes.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T14/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T14/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T2/notes.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T2/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T2/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T3/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T3/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T4/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T4/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T5/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T5/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T6/notes.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T6/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T6/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T7/notes.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T7/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T7/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T8/notes.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T8/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T8/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T9/notes.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T9/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/retries/T9/q0-head
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/revision-log.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/stored-cards-check.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t0-baseline.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t0-sync-dev.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t1-red.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t10-green.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t11-green.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t12-green.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t13-green.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t14-lint.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t14-readers.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t14-sync-dev.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t14-tests-skills-clean.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t14-tests-skills.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t14-verify-sync.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t5-green.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t6-green.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t6-old-decision.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t7-green.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t8-green.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t9-green.log
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/progress.md
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/return-contract.yaml
.dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/source.md
plugins/superclaude/rules/prompts/document_review_loop_prompts.md
plugins/superclaude/skills/sc-workflow-protocol/SKILL.md
plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
src/superclaude/rules/prompts/document_review_loop_prompts.md
src/superclaude/skills/sc-workflow-protocol/SKILL.md
src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
tests/skills/test_workflow_remediation.py
```

Nothing is committed or pushed. The list above was taken after the staging of the allowed files and of the task folder (gate logs and this note included); the task folder was staged once more after this list was appended.

## 8. After the archive move

The package was moved to done/ by the archive helper after the final review passed (FINAL: pass). The staged list after that move and the last staging is:

```text
.dev/tasks/archive/TASK-WF-designSpec-20261216-163856/TASK-WF-designSpec-20261216-163856.md
.dev/tasks/archive/TASK-WF-designSpec-20261216-163856/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-designSpec-20261216-163856/artifacts/codegraph-grounding.md
.dev/tasks/archive/TASK-WF-designSpec-20261216-163856/return-contract.yaml
.dev/tasks/archive/TASK-WF-designSpec-20261216-163856/source.md
.dev/tasks/archive/TASK-WF-designSpec-20261216-175846/TASK-WF-designSpec-20261216-175846.md
.dev/tasks/archive/TASK-WF-designSpec-20261216-175846/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-designSpec-20261216-175846/artifacts/codegraph-grounding.md
.dev/tasks/archive/TASK-WF-designSpec-20261216-175846/return-contract.yaml
.dev/tasks/archive/TASK-WF-designSpec-20261216-175846/source.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/TASK-WF-designSpec-20261216-190119.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/codegraph.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/old-plan.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/owner-confirmation.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/plan.diff
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/pr-handoff.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/prior-findings.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T1/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T1/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T10/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T10/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T11/notes.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T11/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T11/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T12/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T12/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T13/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T13/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T14/notes.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T14/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T14/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T2/notes.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T2/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T2/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T3/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T3/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T4/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T4/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T5/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T5/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T6/notes.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T6/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T6/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T7/notes.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T7/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T7/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T8/notes.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T8/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T8/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T9/notes.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T9/prompt-1-1.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/retries/T9/q0-head
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/revision-log.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/stored-cards-check.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t0-baseline.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t0-sync-dev.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t1-red.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t10-green.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t11-green.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t12-green.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t13-green.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t14-lint.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t14-readers.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t14-sync-dev.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t14-tests-skills-clean.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t14-tests-skills.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t14-verify-sync.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t5-green.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t6-green.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t6-old-decision.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t7-green.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t8-green.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/artifacts/t9-green.log
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/progress.md
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/return-contract.yaml
.dev/tasks/done/TASK-WF-designSpec-20261216-190119/source.md
plugins/superclaude/rules/prompts/document_review_loop_prompts.md
plugins/superclaude/skills/sc-workflow-protocol/SKILL.md
plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
src/superclaude/rules/prompts/document_review_loop_prompts.md
src/superclaude/skills/sc-workflow-protocol/SKILL.md
src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
tests/skills/test_workflow_remediation.py
```

Nothing is committed or pushed.
