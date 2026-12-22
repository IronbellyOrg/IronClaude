# Comparison note before approval (issue 1550, brief step 2)

Plan: `./TASK-WF-issue1550Release-20261220-180459.md` (reviewed; sha256 in `../return-contract.yaml`). Compared with issue 1550 (body and comments) and with the four model skills the issue names (`sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol`, `sc-release-protocol`, read in full or in their opening and wave sections).

## Modules

| Plan change | Asked for by the issue | Verdict |
|---|---|---|
| `common.sh`: `--tests` flag, `tests_mode`, `select_rows` (guard, safety filter, zero-row refusal) | Steps 1 and 2; "only for the mode and the rows used by the verdict" | keep |
| `file-tests.sh`: mode line at `open`, `mode_conflict` on a mismatched open, selection in `rows` with the recount | Steps 1 and 2 | keep |
| `record.sh`: selection in `build_rows`, mode read in `compute_build` | Step 2 ("record build and post, including their extra-row handling") | keep |
| Release-testing command and skill: `--fast`, one error row, fast-mode stop questions | Step 1; the error row is needed because a test requires every refusal token in the skill text | keep |
| Pipeline command, skill and `templates/result.md`: mode pick, `--tests`, `tests:` key | Step 3 ("the result block says which mode ran and why") | keep; the template is outside the allowed files (decision D1) |
| Docs, changelog, routing guide and its copy | Not asked; each keeps an existing statement true | owner decides (decision D1) |
| New script, new test file, second catalogue, row id list | Forbidden | none in the plan |

The shape matches the model skills: rules live in scripts (two helpers added to the existing `common.sh`, no new script), and the skill text says what the session does without restating script verbs. Nothing to cut.

## Tests

| Plan test | Issue test plan | Verdict |
|---|---|---|
| `test_release_testing_file_tests.py`: fast `open` writes the mode line, and `rows` on that parent with no flag files exactly `C1` | The one combined filing, saved-mode and resume test | keep |
| `test_release_testing_file_tests.py`: `mode_conflict` refusals (`open --tests full` on a fast parent; `rows` on a fast parent holding a non-safety row) | Not in the issue's list | keep on purpose: it is the only check of the guard that stops excluded rows coming back into the fast verdict (review 1 findings F5 and F6); without it that behaviour has no test |
| `test_release_testing_record.py`: fast parent builds over `C1` only, twice | The one record test | keep |
| Pipeline mode test | Asked, "after sub-issue 10 merges, in its existing script test file" | none: no pipeline script or test file exists (decision D2) |
| Existing prose tests updated (`test_release_testing_command.py`) | "Affected existing checks" | keep; no new prose test |

Total: 3 new tests, all in existing files; the issue's list has 2 plus the pipeline test that cannot exist yet.

## Decisions (2026-12-20, orchestration message msg_479fcfb9fbdd)

Coordinator decisions under Clay's standing direction; Clay did not answer these himself.

- D1: approve all 8 files (pipeline `templates/result.md`, one CHANGELOG `New:` entry, `HOW-WE-WORK.md` plus its byte copy, `docs/user-guide/commands.md` and `flags.md`, `docs/testing/release/G01-routing-help.md` and `README.md`). Keep each edit to the few lines that keep the existing statement true; nothing more.
- D2: accept. The pipeline mode pick stays in `SKILL.md` prose with no new script and no new pipeline test, matching how sub-issue 10 (PR 1556) built the pipeline. Tests cover the two release-testing scripts only.

Recorded here and in `../return-contract.yaml`, not in the plan text, so the plan keeps the sha256 its last review recorded.

## Decision during implementation (2026-12-20, orchestration message msg_208750bca033)

Coordinator decision under Clay's standing direction; Clay did not answer this himself.

- `docs/testing/release/a6-baseline.md` approved, line numbers only: it lists unscoped `gh` lines of the scripts by line number, so the edits to `common.sh`, `file-tests.sh` and `record.sh` move them. Update only the line numbers the script edits move, following the file's own rule (line 11), adding and removing no entry, and name the file in the pull request body. The same standing approval covers any other baseline whose line numbers the allowed edits move; anything beyond moved line numbers still needs a question.

## Ruling during implementation (2026-12-20, orchestration message msg_8610062eeaf8)

Coordinator ruling under Clay's standing direction; Clay did not answer this himself.

- The open Task 1 item (the protocol test needs `mode_conflict` named in the skill text) is a task-order dependency, not a defect. The one `SKILL.md` error-table row for `REFUSE mode_conflict` that the plan gives to Task 4 moves into Task 1, in the plan's wording, so the protocol test passes; Task 4 skips that row. No other Task 4 work moves.
