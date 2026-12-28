# Pre-review of the part 6 plan

## In plain words

Background: a plan to stop the pr-submit documents pasting branch names into shell commands was checked before any code change.
What each answer does: No answer needed.
Risks: one reviewer only, with no separate calibration or citation-check helper, so this is weaker than a full panel.

verdict: FAIL (3 blocking)

Plan: `.dev/tasks/to-do/TASK-WF-part6Source-20261228-014100/TASK-WF-part6Source-20261228-014100.md`
Reviewer: `reflect-reviewer`, read-only. SKILL = `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`.

## Findings

- B1 Blocking (Decision): the planned scan over every document cannot pass. `src/superclaude/commands/pr-submit.md` lines 53-54 are flag-table rows with `--base <branch>` and `--head <branch>`, which the plan's scan refuses, while the source says the table stays and the constraints forbid editing that file. Fix: exempt a span that is exactly one flag and its placeholder on a flag-table row, nothing wider.
- B2 Blocking (Missing): `refs/merge-guard.md` lines 95-98 tells the agent, in words, to run a pull request list call with the head branch; no task covers it. Fix: write that call with `HEAD_BRANCH` read in the same call and passed as `--head "${HEAD_BRANCH:?}"`, and add one general sentence in SKILL that any command composed with a branch name, described in words included, follows the same rule.
- B3 Blocking (Missing): the source requires every command that uses a name variable to assign it in its block or to point at the reading lines; the plan checks fenced blocks only, so a one-line bullet command using `"${HEAD_BRANCH}"` with no read passes and expands to nothing. Fix: check backtick commands too, accepting a line that names the block or section holding the reading lines (as the validation-mode paragraph does).
- M1 Medium: each line of `git config --get-regexp` is a key and a value, so reading the line into `NAME` adds no `--exclude`. Fix: `while read -r _ NAME`, fed without a pipe, tested under bash and zsh.
- M2 Medium: branch names also go into Python calls (SKILL lines 352, 363, 364; `refs/conflict-mechanical.md` lines 70, 111, 170, 194). Fix: pass them as environment variables read inside Python, or list them as not covered.
- M3 Medium: the assignment check must also match the `${X:?}` form, and the self-check must cover it.
- M4 Medium: the level 0 rebase (SKILL line 346) still has no safe command. Fix: the read lines followed by `git rebase "origin/${BASE:?}"`.
- M5 Medium: `tests/pr_submit/test_static_grep.py` lines 1171-1180 needs the Wave bullets on consecutive lines, so new blocks cannot go between bullets. Fix: put the blocks in one separate commands section that the bullets name.
- N1 Note: `<merge_base>` in `refs/conflict-intent.md` is a commit id and must be an exception of the scan.
- N2 Note: the source says the protected names come from `git show`; the plan uses `git config --blob`, which is the better way.

## Findings block

finding_counts: blocking 3, label_high 0, medium 5, note 2
