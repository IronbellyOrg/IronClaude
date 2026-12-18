# Red-then-green and mutation evidence (Task 28)

## Red run (unedited tree, before Tasks 9 to 13)

Recorded by Task 8 in `./artifacts/red-run.txt`, taken before the rule, the helper sentence and the template sections existed.

- Command: `uv run pytest tests/commands/test_plain_language_rule.py -k plain_language -q`
- Result: 22 failed (the last line of the file reads `22 failed in 28.57s`). The failing tests cover the rule heading (once, after `#### Decision requests`), the six in-set and five out-set document names, the section description and its limits, the machine-readable header rule, the helper sentence, the six templates (`issue-summary.md`, `flags-decision.md`, the reflect and troubleshoot `report-template.md` files, `closing-note.md`, `not-done-note.md`) and the reflect template header order.

## Green run (now, after Tasks 9 to 14)

- Command: `uv run pytest tests/commands/test_plain_language_rule.py -k plain_language -q`
- Result: `22 passed in 0.07s`. The same 22 tests that failed in the red run pass.

## Mutations on a scratch copy

How: a temporary folder outside the repository (`/tmp/sc-mutation-28-<random>/`, made with `shutil.copytree` of `src/` plus the two test files, `tests/conftest.py`, `tests/paid/`, `tests/fixtures/` and `pyproject.toml`), with `PYTHONPATH` pointing at its `src/` so that the copy is what the tests import (checked: `superclaude.__file__` resolved to `<scratch>/src/superclaude/__init__.py`). One mutation at a time was applied, the tests were run with `uv run --project <real tree> --no-sync pytest tests/commands/test_plain_language_rule.py tests/cli/test_ask_format.py -q`, and the file was restored before the next one. The folder was deleted at the end. Nothing was committed.

| Run | Change in the copy | Result |
|---|---|---|
| Baseline (copy, no change) | none | 75 passed |
| 1. The rule | delete the line `#### Documents a person decides on` from `src/superclaude/output-styles/pragmatic.md` | 14 failed, 61 passed |
| 2. A template | delete the line `Risks:` from the `## In plain words` section of `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md` | 1 failed, 74 passed |
| 3. The ask module | delete the T1 hard check (`if _words(question) < LIMITS["T1_words"]:` and `ids.add("T1")`) from `src/superclaude/cli/sweep/ask_format.py` | 1 failed, 74 passed |
| Restored (copy) | all three files put back | 75 passed |

Failing tests per mutation:

1. Rule heading deleted (14), all in `tests/commands/test_plain_language_rule.py`:
   - `test_plain_language_rule_heading_occurs_once_and_after_decision_requests`
   - `test_plain_language_rule_describes_the_section_and_its_limits`
   - `test_plain_language_rule_keeps_a_machine_readable_header_first`
   - `test_plain_language_rule_names_each_document_kind_it_covers` for `ask_format: 1`, `closeout comments`, `hold files`, `issue bodies`, `issue summaries`, `review reports`
   - `test_plain_language_rule_names_each_document_kind_it_leaves_out` for `JSON`, `ledgers`, `logs`, `other machine-read files`, `return contracts`
2. `Risks:` deleted from one template (1): `tests/commands/test_plain_language_rule.py::test_plain_language_template_has_the_section_once_with_its_three_lines[src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md]`
3. T1 hard check deleted (1): `tests/cli/test_ask_format.py::test_each_hard_check_fails_its_case[T1-text0]`

Every mutation made at least one named test fail, so no test had to be added. Each of these tests passes on the real tree, which shows a test that fails without the change and passes with it for the rule, a template and the ask module.

## The real tree

`git status --short` printed the same lines before and after the mutation script, and the sha256 of the three mutated files in the real tree did not change.
