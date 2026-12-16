Two corrections to this issue, found by the conformance review of `/sc:release-testing` (fix issue: #1384). The issue body is not edited; this comment is the correction.

**1. Acceptance item 5 is narrower than written.** Item 5 says the `version_not_ready` refusal names `/sc:release-prep V` and `--commit <sha>` "in its entries, tag and file-disagreement cases". By decision D3.2 of the design (`docs/designs/sc-release-testing.md`, line 79), each of the three cases names `/sc:release-prep`, and only the entries case, where prep is merged and development moved since, adds the rerun with `--commit <that sha>`. The tag case and the file-disagreement case name `/sc:release-prep` alone.

What the code does today, in `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` (function `check_version_files`):
- file-disagreement case, line 138: names `/sc:release-prep <version>`, no `--commit`;
- tag case, line 147: names `/sc:release-prep`, no `--commit`;
- entries case, line 158: names `/sc:release-prep <version>` and the rerun `/sc:release-testing --commit <that sha>`.

The tests pin the same split: `test_version_not_ready_entries_case`, `test_version_not_ready_tag_case` and `test_version_not_ready_file_case` in `tests/skills/test_release_testing_promote.py`. So item 5 should be read as: the three cases name `/sc:release-prep`, and the entries case also names `--commit <sha>`.

**2. The "Fix approach" size estimate is withdrawn.** The line "keep the diff under 4000 changed lines (an estimate)" was never a measured limit. Pull request 1357 added 71,866 lines in 265 files, and the owner's order now forbids any cap on lines, files or sizes of a skill, command or reference. Do not use that number as a check.
