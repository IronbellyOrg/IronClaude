# Guide evidence (issue 1582)

Counting rule: README.md and `__init__.py` are excluded from every file count, and a skill is a folder that holds a SKILL.md.

This file is never linked from the guide. Claim classes: A counts and value sets, B rules a test pins, C Claude Code behaviour, D repository paths, E commands and make targets, F worker-contract rules. Result is `OK`, `FIXED` or `REMOVED`.

## Part 1: Claim ledger

| Guide heading | Short quote | Class | Evidence | Verifier | Result |
|---|---|---|---|---|---|

## Part 2: Corrections table

(columns: number, old guide lines, old sentence, correct statement, evidence file and line, replacement heading, status VERIFIED or LEAD)

## Part 3: Run log

- Task 1: `git rev-parse HEAD` = 7959bdb7adda115c5ca85c070387ddb54ad5e8ff
- Task 1: the old guide (`git show HEAD:docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`) is saved under /tmp/ic1582-oldguide.csVU6YMq/docs/developer-guide/ ; `POST_RELEASE_DOCS_ROOT=/tmp/ic1582-oldguide.csVU6YMq` points the block at it.
- Task 1: `uv run pytest tests/docs/test_post_release_docs.py -q` after adding the helpers and `test_guide_example_extraction_handles_boundaries`: 19 passed (18 existing plus the new boundary test); `uv run ruff check tests/docs/test_post_release_docs.py`: All checks passed!; `git diff --numstat` of that file: 162 lines added, 0 deleted.
- Task 2: run against the current (old) guide, `uv run pytest tests/docs/test_post_release_docs.py -k test_guide_ -q`: `test_guide_inbound_anchors_still_resolve` passed, `test_guide_never_as_worker_phrase_rules_hold` passed, `test_guide_never_as_worker_line_matches_the_contract` failed (line 992 of the guide lacks `/sc:iteration-plan`), `test_guide_toc_targets_exist` failed (appendices A to E have no table-of-contents entry). No test was changed to force an outcome.
- Task 2: the two pinned tests (`test_developer_guide_never_as_worker_list_names_post_release`, `test_developer_guide_names_closeout_on_the_never_as_worker_list`) pass: 2 passed.
- Task 3: run against the current (old) guide, `uv run pytest tests/docs/test_post_release_docs.py -k test_guide_ -q` fails these functions (their messages name heading, line and text): `test_guide_has_no_drifting_counts_or_tag_fact_base` (prose lines 415, 419, 981, 986, 987, 1000, 1002, 1154; line 278 sits inside a fence and is not read), `test_guide_has_no_typical_size_ranges` (lines 53 to 55, 786, 1212, 1240, 1287), `test_guide_old_wrong_sentences_are_gone` (lines 59, 75, 307, 370, 592, 1215), `test_guide_allowed_tools_is_described_as_preapproval` (section 5 names neither `disallowed-tools` nor the skills page URL). Together with Task 2 the run shows 6 failed, 3 passed (anchors, phrase rules, boundaries).
- Task 3: the two pinned tests still pass (2 passed).
