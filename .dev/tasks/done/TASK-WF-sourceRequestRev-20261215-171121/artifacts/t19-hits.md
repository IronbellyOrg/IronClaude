# Task 19: every hit of the cap search, and why it stays

The search is the one of the plan (`git ls-files -z | xargs -0 grep -n -E "<patterns>"`, log `t19-capsearch.log`, 1768 hits in 843 files). Every hit is in one group below; the groups add up to 1768. A file-by-file list (path, hit count, group) is in `t19-hits-files.tsv` next to this file. No hit in this skill's files, its command, its tests, the user guide or the design page states a size limit for a file.

## Hits in the live text of the iteration planning skill (group A)

| Path and line | Kind | Reason |
|---|---|---|
| `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:145` | real product limit on data | the error row of `E-ITER-THEME-TOO-LARGE`: "a theme exceeds the size limit". It limits the number of issues in one theme (`link_slice_size` of `data/thresholds.json`), not the size of a file; the number is not written in the text |
| `src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json:153` | real product limit on data | the same cell in the data file; equal to the table (`t16-errors.log`) |
| `src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md:14` | real product limit on data | the text of the same stop: a block of more than the slice size is `E-ITER-THEME-TOO-LARGE` and is split into parts; a limit on a theme, not on a file |
| `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/themes.py:70` | real product limit on data | the problem line `a theme size limit: <n> issues`, printed by `check buckets`; the code of the limit above, with the number read from the data file |
| `docs/designs/sc-iteration-plan.md:76` | says there is no limit | decision DV14, "No size limit": the old line limits for the command and `SKILL.md` are void |
| `docs/designs/sc-iteration-plan.md:96` | says there is no limit | the row of the departure table for DV14 |

## Hits outside `.dev/` that belong to other skills, tools and documents (group B)

All 34 hits (24 files) are the own limits, tests or documents of other skills and tools. None names the iteration planning skill, its command, its tests, the user guide section of `/sc:iteration-plan` or its design page. Kind: another skill's own real limit or test (they are not limits on a file of this skill).

| Path | Hits | What the hit is |
|---|---|---|
| `tests/skills/test_coordinator_protocol.py` | 4 | the coordinator skill's own test constants (`MAX_REF_LINES`, `MAX_SKILL_LINES`); that skill's real tests |
| `tests/skills/test_git_protocol.py` | 1 | a heading of the git skill's size-limit tests |
| `tests/hooks/test_launch_level_guard.py`, `tests/observe/test_deep_nesting.py` | 1 + 1 | comments that say no size limit is implied, or that a recursion handler is not a size cap |
| `src/superclaude/skills/sc-git-protocol/refs/safety.md` and `plugins/superclaude/skills/sc-git-protocol/refs/safety.md` | 1 + 1 | the git skill's own hook-failed rule: a file over its size limit |
| `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md` and the plugin copy | 1 + 1 | the implement skill's hook classes: a file over a size limit |
| `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh` | 1 | a limit of the GitHub platform (sub-issues per parent), said not to be a cap on that skill |
| `src/superclaude/cli/audit/batch_decomposer.py`, `src/superclaude/cli/audit/escalation.py` | 1 + 2 | the audit command's configurable batch size and its default line limit |
| `src/superclaude/cli/contract.py`, `src/superclaude/cli/estimate/acquire.py`, `src/superclaude/cli/sweep/probes.py` | 1 + 1 + 1 | real size limits on data those commands read (a kept file, a fetched page) |
| `src/superclaude/pr_submit/fsm.py` | 2 | `TRIVIAL_FIX_MAX_LINES`, the size of a change that counts as a trivial fix |
| `src/superclaude/core/ISSUE-FULL.md` | 1 | the issue template's own guardrail wording |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` | 2 | the identity hook's envelope size limit and a review record |
| `docs/designs/issue-watcher-setup.md`, `docs/designs/sc-closeout.md`, `docs/designs/sc-issue-launch-level-hook.md`, `docs/designs/spec-panel-review-loop.md` | 4 + 1 + 2 + 1 | other skills' design pages: a cron-log line limit, a closeout test row, a hook input limit, a size limit on revisions that is out of scope there |
| `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, `docs/user-guide/commands.md` (line 859, the sweep command) | 1 + 1 | the sweep command's own read limits |
| `scripts/merged_pr_log_orca_automation.md` | 1 | the merged pull request log script's rate limit text |

## Hits under `.dev/` (groups C to G)

Kind of all of them: frozen history. None is live text of the skill; the folders hold dated records of how the work was planned, reviewed or built, and the plan packages of the I-1 and I-2 builds and this plan package record how the size limits were written and removed.

| Group | Folder | Hits | Files | Reason it stays |
|---|---|---|---|---|
| C | `.dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/` | 40 | 6 | this plan package's own text (the plan, its source, its old plan versions and its working notes); they quote the old limits to remove them |
| D | the rest of `.dev/tasks/` (`done/`, `archive/` and other `to-do/` packages) | 995 | 474 | plan packages and builder notes of earlier builds, including the I-1 and I-2 builds of this skill, and research and comparison packages of other work; frozen records |
| E | `.dev/brainstorms/20261209-iteration-planning-skill/` | 208 | 47 | the first design and the review rounds of this skill; the design page `docs/designs/sc-iteration-plan.md` replaces them, and DV14 there voids the old limits |
| F | `.dev/brainstorms/20261215-pr1326-strip/` | 59 | 7 | the evidence, the audit and the patch of this strip work; they record how the mistake happened |
| G | every other folder of `.dev/` (research, experiments, evals, reviews, releases, reflect runs, issues, iterations, benchmarks, test fixtures and other brainstorms) | 426 | 280 | dated records of other work; `.dev/iterations/iteration-4/` hits are about a log rotation size of another system, not about this skill |

The sum of the groups: 6 (A) + 34 (B) + 40 + 995 + 208 + 59 + 426 = 1768, the number of lines of `t19-capsearch.log`.

## Checks that no live text was missed

- `t19-capsearch-wider.log` is a second search of the live files of the skill (`SKILL.md`, every ref, the command, the worker agent, the design page and the three tests of the skill and its command) for other wording of a size limit (line, size, length, word or character limit, cap, ceiling, budget or maximum; "at most N lines"; "N lines"). It finds only the group A hits above and the design page sentence "No line limit applies to any of these files" (design row D13, kind: says there is no limit).
- The user guide section of `/sc:iteration-plan` (`docs/user-guide/commands.md`, from its heading to the next command) holds no size limit.
- The plan's pattern list does not search the `.claude/` copies: they are untracked sync output of `src/`, and `make sync-dev` makes them equal (see `t19-sync.log`).
- The search was made before this file and its log were staged, so none of them is in the 1768 hits.
