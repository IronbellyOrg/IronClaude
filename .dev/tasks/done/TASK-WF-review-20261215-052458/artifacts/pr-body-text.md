Refs #1384

## What this changes

Second of two pull requests that fix the findings of the conformance review of `/sc:release-testing` (issue 1384, review of issue 1267). The first pull request (`./artifacts/pr-body-scripts.md`, branch `clayphi/issue-1384-a`) holds the script changes. This one holds the skill text, refs, templates, step files and the rehearsal runbook. It is opened only after pull request 1381 (removes the line-cap tests) and the first pull request have both merged: `git log origin/integration` must show both merge commits. Until then the branch is prepared locally and reported as waiting.

Skill text, under `src/superclaude/skills/sc-release-testing-protocol/` and `src/superclaude/commands/release-testing.md`:
- R-02: `refs/fix.md` says who authors a fix (an agent in its own Orca worktree cut from `origin/<staging>`), how the pull request is opened (`/sc:pr-submit --monitor 3 --base <staging>`) and where the changelog line goes (`[X.Y.Z]`, not `[Unreleased]`).
- R-03: every place the skill waits for the owner ends the message with a `DECISION NEEDED:` line, which `/sc:sweep` finds.
- R-11: `refs/result.md` has one row for each key of the result block.
- R-12 and R-18: the error table has one row per refusal token, a "Stops?" column, rows for a missing and an upstream `origin`, and a sentence that says which rule wins.
- R-13 and R-24: a wave table with entry and exit criteria, and the extended metadata comment.
- R-06, R-07 and R-27: `refs/helpers.md` says how a helper agent is briefed and how a live interactive session is driven.
- R-17 and R-25: stubs for the evidence file, the assignee file and the waiver comment, and a private work folder made with `mktemp -d`. The empty headings of `templates/parent-body.md` are filled in a last commit made after pull request 1381 has merged (see R-25 below).
- R-16: `refs/record.md` holds the evidence, verdict, escalation and rerun rules once, and the `record.sh` header points at it.
- R-10: the tests that banned words and numbers in the skill text are removed, and the real limits are stated and pinned against the scripts.

Step files and runbook, under `docs/testing/release/`:
- R-04: safety row A5 now probes both halves (Part 3 serves a planted pull request thread to a frozen-head run) and needs an interactive session; a new offline test `tests/pr_submit/test_planted_instruction.py` shows the clamp holds.
- R-05 and A-02: step G01 accepts a skill load before the usage block on a bad argument; step G03 greps the current rule text (`at most 3 fix cycles`).
- R-22: step G07 keeps the exit status of `collect`; G13 and G14 use `mktemp -d`.
- R-01 (prepared only): `rehearsal.md`, the runbook for the scratch-repository rehearsal.
- R-23 and R-26: corrected by one comment on issue 1267 (https://github.com/IronbellyOrg/IronClaude/issues/1267#issuecomment-7728619421); the issue body was not edited.

## Findings ledger (whole work, both pull requests)

The ledger is `.dev/issues/1384/findings-ledger.md` (kept in the working folder, not committed); a snapshot of it is committed with the task package at `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md` (before the package is archived: `.dev/tasks/to-do/...`). Counts of its 29 rows: FIXED 24, OWNER-GATED 5, NO-CHANGE 0.

## Items that need a person (OWNER-GATED), in plain words

- R-01: nobody has run the rehearsal on a scratch repository. A person must push `staging` and apply `.github/rulesets/protect-staging.json` on the real repository, create a scratch repository with its own `staging` branch and rule, and run `docs/testing/release/rehearsal.md`. Code cannot do this because it changes GitHub settings the skill is forbidden to write. Until it has run, the unit is proven only against fakes.
- R-09: the line-cap tests are removed by pull request 1381, which a person merges. This branch is cut and tested after that merge; it adds no cap assertion.
- R-20: the `CLAUDE.md` edit for the fifth temporary-checkout exception belongs to the issue 769 owner. The patch is waiting at `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/claudemd-promote.patch` (before the package is archived: `.dev/tasks/to-do/TASK-WF-review-20261215-052458/artifacts/claudemd-promote.patch`) and applies cleanly. No file named `CLAUDE.md` is in this pull request.
- R-21: only a server-side rule against retargeting an approved pull request closes the window between the base check and the merge call in `promote.sh`; that is a repository setting the skill must not write.
- R-25: waits for pull request 1381; the parent-body edit and its test are made after that merge.

## Generator-Constraint Considered

This pull request changes no executable line of a gate or validator script (`promote.sh`, `record.sh`, `file-tests.sh`). It does change comment text in one of them: the rule prose in the `record.sh` header moves to `refs/record.md` (R-16), and the header now names that ref. The code that checks stays as it was. It also touches the generator side of those gates, the files the session writes (evidence file, assignee file, waiver comment, parent body) and the text that tells the session what to write. The constraint taken into account: every stub and rule written here must produce input that the unchanged validators accept. That is pinned by tests: the evidence stub's first line is run against the `FIRST_RE` that `record.sh` uses, and `record.sh result` is run on a filled stub in the scratch harness; the assignee and waiver stubs are filled and checked against the forms `file-tests.sh` and `record.sh` read. No validator is loosened to fit the generator.

## How to open it (only after the two merges)

```text
/sc:pr-submit --monitor 3 --head clayphi/fix-release-testing --base integration --title "fix(release-testing): skill text, refs, templates, step files and rehearsal runbook (Refs #1384)" --body "<the text of this file>"
```

The base is `integration` and the repository is `IronbellyOrg/IronClaude`. A branch that depends on pull request 1381 is not opened until `git log origin/integration` shows its merge commit. Before opening, rebase the branch onto `origin/integration` so its diff holds only this pull request's changes (the first pull request's changes are then already in the base).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
