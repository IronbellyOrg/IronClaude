# Task 3: pins read and pins changed

## Existing pins read before the edit

- `tests/skills/test_spec_panel_stoprule.py`: `BASE_SHA256` (the 472-line base fixture of the command file), `RUBRIC_SHA12` (the rubric), the text pins of the command file, `test_no_new_src_superclaude_paths`, and `test_skill_uses_the_uv_no_project_form_and_installs_standalone` (the skill holds the `uv run --no-project python "<skill base>/scripts/stoprule.py"` form).
- `tests/skills/test_spec_panel_stoprule_unattended.py`: `SKILL_PHRASES` (sentences of the skill's `## Unattended mode (worker run)` section), the worker status table checks, and `test_mirror_parity` (the plugin copies of the command file, the skill text and the script are byte-identical to the source).

## Existing pins changed

None. No pinned sentence was edited: rows S5 and S9 of the "Who runs which step" table held no pinned text, and the unattended section, the failure table (row "grader reply invalid twice") and the worker status table are unchanged.

## Pins added (in `tests/skills/test_spec_panel_stoprule.py`, dictionary `ROW_PHRASES`)

Row S5 (apply-grades):
- "a reason of more than 25 words does not reject the reply"
- "stores its first 25 words and marks the grade record `why_cut`"

Row S9 (finalize):
- "read the served model id from each grader call's own result or transcript"
- "every grader call of the review shows the same served model id" (ordered by the coordinator on 2026-12-26, not plan text)
- "a requested model, an alias or a setting is never passed"
- "otherwise the option is left out and the record says `unknown`"
- "It never names a model that was not checked"

The same check fails when the text `--grader-model sonnet` is anywhere in the skill text. Tests: `test_skill_rows_state_the_cut_reason_and_the_unknown_grader_model`, `test_row_phrase_check_fails_when_a_phrase_is_dropped` (one case per phrase) and `test_row_phrase_check_fails_when_the_sonnet_example_returns`.
