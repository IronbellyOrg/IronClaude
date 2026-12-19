# Scope note: plan compared with issue 1474 and the model skills

Checked 2026-12-19 against the issue body, the Build small section, and `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol` (each SKILL.md read). Those four name their scripts, say what the session does and leave rules and tables in the scripts and refs; this plan does the same.

Module list: one new file, `scripts/release_prep_write.py`, with three calls (`edit`, `commit`, `commit-docs`). No second module, no config, no state file, no option beyond `--base` (which `release_prep.py check` already takes).

Test list, cut from the six tests the issue proposes to three, because Build small rule 4 asks for one small test per behaviour and rule 6 asks to cut extras: `test_writer_sets_both_versions`, `test_writer_cuts_changelog_without_losing_lines` and `test_writer_uses_retire_generator` are covered by the real `release_prep.py check` inside `test_writer_twice_passes_prep_check` (legs `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `source_tags`), plus two direct assertions for the notes link and the repeated line that the check does not count. The prep-scope and docs-scope tests stay. The only shared addition is one fixture in the existing `tests/release_prep/conftest.py`.

Removed in the plan: tests of prose that Task 5 deletes, named one by one in Task 6. Not touched: `docs/developer-guide/release-procedure.md` and `release-pipeline.md` (outside the allowed files); the pull request body says so.
