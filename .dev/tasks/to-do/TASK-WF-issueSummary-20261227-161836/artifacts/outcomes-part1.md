# Outcomes, Part 1

- C-0712: fixed. `sc-cleanup-audit-protocol/scripts/repo-inventory.sh` lists and filters paths relative to the target; tests in `tests/skills/test_repo_inventory_batches.py` (outside repository, dot folder, failing file listing).
- C-0713: fixed. Same script, test rule before extension rules; test `test_test_files_and_top_level_folders_are_classified`.
- C-0714: fixed. Same script, batch loop reads a here-document; test `test_batches_are_numbered_once_across_domains`.
- C-0786: fixed. Same script, header states the EXCLUDE form and blank patterns are dropped; test `test_blank_exclude_line_does_not_empty_the_list`.
- C-0787: fixed. Same script classifies the list once; test `test_test_files_and_top_level_folders_are_classified` covers the single-pass output.
- C-0733: fixed. `sc-release-testing-protocol/scripts/common.sh` filters by author with a 10000 limit and keeps standard error out of the JSON; tests `test_open_finds_the_parent_among_more_than_500_open_issues` and `test_open_ignores_a_warning_gh_prints_on_standard_error` in `tests/skills/test_release_testing_file_tests.py`.
- C-0939: fixed. `sc-cleanup-audit-protocol/SKILL.md` and `commands/cleanup-audit.md` take the file count and types from `repo-inventory.sh`; wording change, no new test.
- C-0940: fixed. `sc-cleanup-audit-protocol/templates/pass-summary.md` has a REVIEW row; wording change, no new test.
- C-1225: fixed. `sc-cleanup-audit-protocol/__init__.py` removed; test `test_removed_skill_package_marker_not_packaged` in `tests/unit/test_cli_install.py`. Reference search: `artifacts/t4-reference-search.md`.
- C-1228: fixed. `sc-release-split-protocol/__init__.py` removed; same test.
- C-1327: fixed. `sc-cleanup-audit-protocol/templates/finding-profile.md` removed; its field lists stay in the rules files and audit agents; test `test_removed_finding_profile_template_not_packaged` in `tests/unit/test_cli_install.py`.
- C-1341: fixed. Same removal, and its entry left the installed-file list in `tests/unit/test_cli_install.py`; same test.

The pull request for this part is opened with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`.
