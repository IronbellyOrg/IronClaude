Refs #1384

## What this changes

First of two pull requests that fix the findings of the conformance review of `/sc:release-testing` (issue 1384, review of issue 1267). This one holds the script changes only, so it can merge before the text changes. The skill text, refs, templates and step files are in the second pull request, which waits for this one and for pull request 1381 (see below).

- R-15: the helpers that more than one script used are now in one file, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, instead of three copies. The shared origin check now also refuses the upstream repository (`upstream_origin`), as `scripts/release_prep.py` does.
- R-14: `promote.sh` now counts the `## [Unreleased]` lines the same way release prep and release do (`in_u && NF`).
- R-08: the cap on test issues per parent is 100, GitHub's documented limit of sub-issues per parent, and the code says so. It is a platform limit, not a size cap on the skill.
- R-19: `promote.sh` prints one `/sc:pr-submit ... --worktree <temporary checkout> --head ...` line and no `cd` line, so the monitor works in the temporary checkout.
- A-01: the escalation sentence in `record.sh` states the unit's own rule (at most 2 fix cycles, 3 passes) instead of a stale quote of the repo rule.

Tests were changed or added for each of these in `tests/skills/test_release_testing_*.py`, `tests/commands/test_release_testing_command.py` and `tests/release_prep/test_check.py`. The line numbers in `docs/testing/release/a6-baseline.md` were re-pointed after the move.

## Findings ledger (whole work, both pull requests)

The ledger is `.dev/issues/1384/findings-ledger.md` (kept in the working folder, not committed); a snapshot of it is committed with the task package at `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md` (before the package is archived: `.dev/tasks/to-do/...`). Counts of its 29 rows: FIXED 24, OWNER-GATED 5, NO-CHANGE 0. This pull request fixes R-08, R-14, R-15, R-19 and A-01.

## Items that need a person (OWNER-GATED), in plain words

- R-01: nobody has run the rehearsal on a scratch repository. A person must push `staging` and apply `.github/rulesets/protect-staging.json` on the real repository, create a scratch repository with its own `staging` branch and rule, and run the runbook `docs/testing/release/rehearsal.md` (in the second pull request). Code cannot do this because it changes GitHub settings the skill is forbidden to write. Until it has run, the unit is proven only against fakes. The effect of `--worktree` on a real promotion (R-19) is UNVERIFIED until then.
- R-09: the line-cap tests are removed by pull request 1381, which a person merges. This pull request adds no cap assertion and touches none.
- R-20: `CLAUDE.md` line 152 lists four temporary-checkout exceptions, and `promote.sh` makes a fifth. The edit to `CLAUDE.md` belongs to the issue 769 owner. The patch is waiting at `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/claudemd-promote.patch` (before the package is archived: `.dev/tasks/to-do/...`); `git apply --check` exits 0 against the current `CLAUDE.md`. No file named `CLAUDE.md` is in this pull request.
- R-21: only a server-side rule against retargeting an approved pull request closes the window between the base check and the merge call in `promote.sh`; that is a repository setting the skill must not write. The script already refuses the retargeted merge after the fact.
- R-25: the empty headings of `templates/parent-body.md` are filled in the second pull request, after pull request 1381 has merged.

## Generator-Constraint Considered

`promote.sh`, `record.sh` and `file-tests.sh` are gate and validator files: they decide what the session may do and what a record must look like. The generator side is the skill session that writes the inputs they check (the assignee file, the evidence file, the waiver comment, the record). What this pull request changes on the gate side, and why it does not tighten what a generator must produce:
- The accepted input forms are unchanged: the first line of an evidence file (`FIRST_RE` in `record.sh`), the waiver line and the assignee file are checked exactly as before.
- New refusal `upstream_origin`: it only blocks a run whose `origin` is the upstream project, a case the owner's rules already forbid; no valid run produces it.
- The row cap rises from 49 to 100, so a generator that produced a valid catalogue before still does.
- The readiness count (`in_u && NF`) now matches release prep and release, so a repository those two accept is not refused here.
- The `--worktree` line and the escalation sentence change only what the script prints.
The changes of the generator side (templates and stubs for the files the session writes) are in the second pull request.

## How to open it

```text
/sc:pr-submit --monitor 3 --head clayphi/issue-1384-a --base integration --title "fix(release-testing): shared script helpers, upstream origin refusal, row cap 100, --worktree hand-off (Refs #1384)" --body "<the text of this file>"
```

The base is `integration` and the repository is `IronbellyOrg/IronClaude`. The second pull request (`./artifacts/pr-body-text.md`) is not opened until `git log origin/integration` shows the merge commits of pull request 1381 and of this one.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
