# Outcomes, Part 2

- C-0957: fixed. The role-flag exceptions are stated alike in `sc-release-testing-protocol/SKILL.md` (two places) and `src/superclaude/commands/release-testing.md`; test `tests/commands/test_release_testing_command.py` quotes the new sentence.
- C-0838: fixed. `scripts/file-tests.sh` keeps one `Expansion` paragraph, with the sentence on when a row is for a human moved into it; the `select_rows` comment in `scripts/common.sh` no longer names a `GnnC` row. `docs/testing/release/a6-baseline.md` rows moved with the removed lines; `tests/skills/test_release_testing_baselines.py` passes.
- C-0837: fixed. `scripts/build-template.sh` reads the dispatch list again after the run scan; a run unfinished at either read stops the call, and the baseline ids come from the second read. Tests in `tests/skills/test_release_testing_build_template.py`. Known note: a build that both starts and finishes between the two reads can still be duplicated, as before.
- C-0839: fixed. `scripts/live-session.sh` refuses a `--workspace`, `--version`, `--folder` or `--terminal` value that starts with a dash or holds a control character, and limits workspace and version to plain names; tests in `tests/skills/test_release_testing_live_session.py`.
- C-0840: fixed. The header of `scripts/live-session.sh` names the provenance file and the port, and the `commit_differs` line names the file when it cannot be read; same test file.
- C-0841: fixed. The save step writes both files through new temporary names with owner-only permissions; same test file.
