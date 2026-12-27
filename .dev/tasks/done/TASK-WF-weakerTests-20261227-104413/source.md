# Source: issue 1672, part 02 only (the weakened-test check, "check 3")

Taken from `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/merged-requirements.md` (FR-4, FR-5, FR-19 to FR-22, FR-60, FR-61, FR-66, NFR-1 to NFR-8) and `.dev/issues/1672/parts/02-weaker-tests.md`. Part 01 (the shared base) is merged. Parts 03 to 12 are out of scope.

## Goal

A script that flags a past change that adds a skipped test, weakens a test, raises a time limit or adds an exception to a list, with its rule file, made-up example changes with known answers, the list of past cases and a pilot run.

## Scope and limits

- Everything lives in `.dev/eval-workspaces/exp-proof-checks/`. No installed command, skill, agent or hook changes; nothing under `src/`, `tests/` or `plugins/`. Never `git worktree add`.
- No model call and no network. No freeze, no scored run, no reader, no scorer.
- At most 750 changed lines of hand-written code and tests, generated case files aside (for part 02 only, accepted by the coordinator on 2026-12-27 in place of the experiment's 500). No committed generated file over 1,000 lines.
- Run only this folder's tests locally, never the full suite (coordinator, 2026-12-27). Lint and `make verify-sync` run.
- Tests are written first and must fail before the code exists.

## Requirements

1. `weaker_tests/check.py` has `pool(repo, rule)`, `screen(case, box)`, `run(case, box)` and `controls(box)`. Files at a commit are read without a checkout.
2. A case is a merged pull request: a merge commit with the subject `Merge pull request #...`, dated since `rule["since"]`, reachable from the shared `base_commit`. Before is its first parent, after is the merge. Only the main line counts (the first-parent chain of `base_commit`: 524 such merges since the start time), not every reachable merge (705). The pool holds only changes that touch something the four rules can flag: an existing `.py` file in `tests/`, a list file of `rule["list_files"]`, `src/superclaude/hooks/hooks.json`, a workflow file or `pyproject.toml`, and a `.py` file of `scripts/` for the exception rule.
3. Four kinds. `skip`: an existing test gains `skip`, `skipif`, `xfail`, `pytest.skip(` or `pytest.xfail(`, also under a renamed import; or a new test has an unconditional skip or xfail. `looser`: an existing test has fewer checks (`assert` plus `pytest.raises`) and the removed check text appears nowhere else in the added test lines; or a check on the same left side goes from `==` to `in`, `>=`, `<=`, `!=`, `is not None` or a bare truth test. `time_limit`: in an existing test a number whose name or keyword contains `timeout`, `seconds` or `deadline` grows; in `hooks.json`, `.github/workflows/` and `pyproject.toml` a removed and an added line differ only by a larger number and name a timeout or deadline. `exception`: a module-level list, set or dictionary in `tests/` or `scripts/` whose name contains `ALLOWED`, `EXEMPT`, `EXCEPTION`, `IGNORED`, `KNOWN_`, `BASELINE` or `ACCEPTED` gains an entry; or a list file gains a line.
4. Python tests are compared with `testdiff.changed_tests`. `.dev/` and test fixtures are never read. Deleting a whole test is not flagged (stated limit). Renamed files are not followed.
5. Syntax a rule does not support is listed in the row's `reason`, not guessed.
6. A case is left out when a file it needs does not parse with today's Python. Screening shows only whether a case can run, never whether the check flags it; a screened-out case is replaced by the next reserve and the replacement is recorded.
7. One flag per file and kind in one change. A flag has `id`, `kind`, `where`, `evidence`; evidence passes `superclaude.cli.evidence.secrets.redact`.
8. Controls: ten made-up changes, two each for `skip`, fewer checks, looser comparison, `time_limit` and `exception`, all flag with the right kind; five look-alikes do not: a renamed variable, a check moved into another test, a new test with a root-user skip, a lowered timeout, an entry added to an ordinary list.
9. `rules/weaker_tests.json`: `since` `2026-11-27 00:00:00 +0000`, `scored` 100, `pilot` 20, `case_seconds_below` 60, `list_files` `.secrets.baseline` and `scripts/dependency_baseline.txt`.
10. `proof.py prepare --check weaker_tests` draws with `common.draw`, screens scored and pilot cases and writes `weaker_tests/cases.json`. `proof.py pilot --check weaker_tests` runs the controls and the pilot cases and writes rows to `results/` with `common.write_row`; a failed control stops it. Both stay generic so later checks reuse them; a check module without the step still fails by name.
11. `weaker_tests/PLAN.md` states the rules, the limits, the pilot's time per case and the share of flags that look false (read by this worker from pilot cases only). Any rule correction comes from reading pilot cases only.

## Done when

- The 100 scored and 20 pilot cases are listed (or the counts and the reason are written when fewer exist).
- The pilot's time per case and share of flags that look false are written down.
- Ten planted weakened tests flag with the right kind; five look-alikes do not; a skip imported under another name flags; unsupported syntax is listed; a larger hook settings timeout flags; two edits of one kind in one file count as one flagged place.
- `uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q` passes in under 60 seconds, lint and `make verify-sync` pass.

## Revision 1

- Replaces package: TASK-WF-weakerTests-20261227-103713 (archived under .dev/tasks/archive/TASK-WF-weakerTests-20261227-103713/)
- Review report: .dev/reflect/pre-weakerTests-r1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-weakerTests-20261227-103955 (archived under .dev/tasks/archive/TASK-WF-weakerTests-20261227-103955/)
- Review report: .dev/reflect/pre-weakerTests-r1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
