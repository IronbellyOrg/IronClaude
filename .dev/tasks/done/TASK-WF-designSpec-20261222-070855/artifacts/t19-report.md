# Task 19: the final report of the work (issue 1169)

## In plain words

Background: the launch guard used to refuse a forced add of an ignored file by reading the shape of the `git add` command, and that missed quoted separators, ANSI-C quoting, process substitution, intent-to-add, stdin feeding and plumbing commands. The pre-push hook (now version 5) checks the paths the pushed commits carry against the ignore rules instead.
What each answer does: no answer is needed to ship this; the five owner choices are built at their defaults (part three), and a non-default is a separate change.
Risks: protection applies only where the claim reports the version 5 hook as owned; the residuals are listed in the acceptance statement and below the owner choices.

## Part 1: probe results

Source: `./artifacts/t4-probe-decisions.md` (host git 2.47.3, bash 5.2.37). Pytest summary line of the probe module after the corrections: `20 passed in 1.40s` (final run, `./artifacts/t18-final-suites.md`).

| # | Probe | First run | Fallback every later task followed |
|---|---|---|---|
| 1 | git path and discovery | pass | none |
| 3 | parent-directory patterns | pass | none |
| 4 | process substitution, mapfile, wait | pass | none |
| 5 | combined diff filter A | pass | none |
| 6 | log -z empty records | pass | none |
| 7 | check-ignore exit codes | pass | none |
| 8 | diff -U0 shape | pass | none |
| 9 | untracked rules listing | pass | none |
| 10 | lower precedence cannot unignore | pass | none |
| 11 | grafts and replace | FAIL | `GIT_NO_REPLACE_OBJECTS=1` does not disable `info/grafts`: the hook refuses `L2-PATHS-UNKNOWN` (why `history grafts present`) when `<git-common-dir>/info/grafts` exists |
| 12 | glob magic with literal pathspecs | FAIL | the runner carries no `--literal-pathspecs`; only the allowance `ls-tree` passes it; rule files of a tip are listed with `diff --raw` against the empty tree |
| 13 | lazy fetch variable | pass | none |
| 14 | SECONDS import | pass | none (the stage's `SECONDS=0` is required in practice) |
| 15 | symlink, submodule, colon names | FAIL (2 of 3 parts) | `check-ignore` rejects `--literal-pathspecs`, so candidates are fed as `./<path>` with one `./` stripped; a path inside a submodule is judged as an ordinary path (only the gitlink is listed); a path below a symlink exits 128 and refuses `L2-PATHS-UNKNOWN` |
| 16 | apply -N of an ignored file | pass | none |
| 17 | ls-tree exact entry | pass | none |
| 18 | cat-file batch-check missing | pass | none |

Probe 2 (the version 4 hook publishes a force-added file) is carried by Task 6: all six end-to-end tests failed against the version 4 hook because the push exited 0 and the remote branch gained a commit (`./artifacts/t6-v4-evidence.md`).

Two findings after the probes, fixed in the hook: a `color.ui=always` setting could hide the rule-change diff markers (`--no-color` added), and `log.showRoot=false` or `diff.ignoreSubmodules=all` in the person's git config hid a root-commit or gitlink add (both failed open on the old runner; the runner now pins `log.showRoot=true` and `diff.ignoreSubmodules=none`).

## Part 2: the acceptance statement

- Protected: in a worktree whose claim reports the version 5 hook as owned, a governed push that newly adds a file the ignore rules match is refused, however the file was staged or committed; ignored files already in the remote branch stay allowed; file contents are not scanned.
- Partly protected: the first push of a new branch is checked only against the clone's own remote-tracking refs, which a session can forge; closing that needs the first owner choice.
- Protected, with a cost: weakened tracked ignore rules refuse; a negation or a newly tracked ignored file merged in from integration refuses once per branch and a person pushes that merge; rules removed from personal or global exclude files are not protected.
- Not protected: ordinary and unknown actors, worktrees with an old, foreign or missing hook, and pushes that skip hooks stay outside this protection until the rollout step is done and the follow-ups land.
- Not protected: this is not server enforcement and does not cover API or MCP writes; when the hook cannot inspect a push it refuses, and that does not close every route for publishing a secret.

## Part 3: the five owner choices at their defaults

1. New-ref route: the first push of a branch is checked against remote-tracking refs; the forged-ref residual is named above.
2. Unknown actors: unchanged (they run no path check; the unknown-boundary test documents it).
3. Stale hook replacement: a manual rollout step with the printed `rm` command; the claim never replaces a hook.
4. A `.gitignore` negation for issue logs: none (a new issue evidence log under the `*.log` rule refuses until a person decides).
5. Residual sentences: accepted as written in the source.

Named residuals found while building, for the coordinator: an untracked `sub/.gitignore` that lists its own name is skipped by the untracked-rule listing although git still reads it, and a rule file that is on disk but absent from every pushed tip, or a line in the clone's `info/exclude`, is read by `check-ignore` without being checked; a `submodule.<name>.ignore=all` entry in the repository's own config was not tested; an old test guide `docs/testing/master-51f0c9a1/sysop/E06-launch-level-guard.md` still mentions hook version 3.

## Part 4: text for the pull request body

Summary: the launch-level pre-push hook is bumped from version 4 to version 5. For a governed push it runs one new read-only path stage (`l2_paths`): it checks that the object ids exist, that the ignore rules on disk equal the rules in the pushed tips, that the push does not weaken the rules, and that no pushed commit newly adds a path the ignore rules match; any failure refuses the whole push with `L2-IGNORED`, `L2-IGNORE-RULES` or `L2-PATHS-UNKNOWN`. The runner clears the git environment, never uses the network and writes no file. Tests cover the five staging shapes of the issue plus a plumbing commit, history and merge cases, rule-trust cases, runner and byte-safety cases, rollout and publication contract.

Acceptance statement and owner choices: as in parts two and three above.

Evidence: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/` (baseline, probe decisions, version 4 evidence, final suites).

The issue line of the pull request body is chosen by the submit step, not here.
