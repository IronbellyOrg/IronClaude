# A6 baseline: unscoped `gh` lines (row A6)

Row A6 checks that every `gh` call in the shipped scripts, commands and skills names its repository, so that no call can default onto the public parent of the fork. The test `tests/skills/test_release_testing_baselines.py` scans for it and fails on a line that is not on the list below. It also fails on a listed line that is no longer an unscoped `gh` line, so the list shrinks as lines are fixed or moved.

## The scan

- Scope: every `.sh` and `.md` file under `src/superclaude/`. A `.sh` file is read as command lines (comment lines skipped, backslash continuations joined, the line number is the first physical line). A `.md` file is read only inside fenced code blocks. Prose is not scanned.
- A line counts when it matches the helper `_GH_CMD` of `tests/pr_submit/test_static_grep.py`, extended with the verbs `issue` and `label`, and `_repo_scoped` of the same file is false for it. `_repo_scoped` is that file's helper, extended to accept `gh api user`.
- A line is scoped when it has a `--repo` flag, is `gh repo view` with a repository argument, is a `gh api` call with a `repos/` path or `graphql`, or is a `gh api user` call.

Most of the lines below are not calls. They are message strings that quote a command (`die "gh pr view failed"`), a regular expression, a trailing comment, or an example. Two are real unscoped calls: the `gh release create` example in `rules/core/changelog_maintenance.md` and the `gh api "users/$login"` read in `sc-closeout-protocol/scripts/settle.sh`. The scan cannot tell a message from a call, so all of them are listed here instead of being rewritten. The entry `launch-level-pre-push.sh:516` is neither: it passes git the option `credential.https://github.com.helper=!/usr/bin/gh auth git-credential` (git's own login helper, which takes no repository argument) on the one `ls-remote` lookup of the pre-push hook. When a script is edited and a line number moves, copy the new `path:line` from the failure message of the test into this list and drop the old one.

## Unscoped lines

One `path:line` per line, sorted by path and then by line number. The test reads every line of this file that is exactly `src/...:<number>`.

```text
src/superclaude/hooks/scripts/launch-level-guard.sh:76
src/superclaude/hooks/scripts/launch-level-guard.sh:81
src/superclaude/hooks/scripts/launch-level-guard.sh:88
src/superclaude/hooks/scripts/launch-level-guard.sh:855
src/superclaude/hooks/scripts/launch-level-guard.sh:899
src/superclaude/hooks/scripts/launch-level-pre-push.sh:516
src/superclaude/rules/core/changelog_maintenance.md:140
src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:124
src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:700
src/superclaude/skills/sc-issue-protocol/refs/prepare.md:51
src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:76
src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:291
src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:295
src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:301
src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:130
src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:211
src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:297
src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:334
src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:337
src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:498
src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:501
src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh:42
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:215
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:216
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:231
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:232
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:373
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:376
src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:442
```
