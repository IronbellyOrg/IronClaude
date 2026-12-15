# Tier 1 reflection card (UC-1, pre-execution)

hypothesis_source: inline-fallback
spec: ./source.md (conformance review of /sc:release-testing, 27 findings R-01 to R-27, recommended change list of 12 items)
tasklist: ./TASK-WF-review-20261215-045516.md (22 tasks, 5 phases)
index_state: fresh (checked_at 2026-12-15T04:55:31Z); the unit is shell and Markdown, so grounding used Grep, Glob and Read

## Coverage / acceptance

- Parsed requirement ids: R-01 to R-27 (27). Every one appears on a `Findings:` line of at least one task (checked with grep on 2026-12-15). Parsed coverage 27 of 27 = 1.00.
- Inferred requirement rows (Pass 2, from the change list): INF-001 to INF-012, one per change-list item. Mapped: item 1 to Task 14 and the ledger line for R-09; item 2 to the Constraints decision on file count; item 3 to Task 7; item 4 to Task 6; item 5 to Task 15; item 6 to Tasks 18 and 4; item 7 to Tasks 8 to 12; item 8 to Task 3; item 9 to Task 2; item 10 to Tasks 1 and 13; item 11 to Tasks 16 and 17; item 12 to Tasks 19, 20 and 21. Unmapped: 0. S_dev_density 0.00 on the union.
- The plan adds two ids the spec does not hold (A-01, A-02). They come from the accuracy check of the claim (pull request 1378 moved the repo review-loop cap) and are listed as extra ledger rows, not as scope in the spec.
- Owner-gated findings (R-01, R-09, R-20, R-21) have a task or a ledger line that states what a person must do; none is silently dropped.

## Root cause / deviation

- Each task names real files and lines read on this checkout (promote.sh 196 to 249 and 440 to 649, record.sh 1 to 330, release_prep.py 470 to 519, release.sh 405 to 434, pr-submit.md 20 to 64, the test files and step files). Dependents were named where the index allowed (the join test of release_prep) and by Grep otherwise.
- Known soft spots: Task 1 is the largest change (a new shared script file, three scripts re-sourced) and rests on the 1,410-test suite as its safety net; Task 9 introduces `E-FOREIGN-REPO` without a stated detection rule; Tasks 6 to 14 all edit `SK/SKILL.md`, so the order matters and is expressed with `Depends on:` lines.
- Pull request 1381 is still open: Tasks 7 to 14 add text that the existing cap assertions would reject; the Constraints and Task 22 say the second pull request waits for it.

## Structural

- Five phases, 22 tasks, dependencies only on lower numbers. Task 15 creates the step-file test module that Tasks 16 to 18 extend.
- No checkbox or numbered lines; no absolute paths in operational fields; no output path under the distributable folders.
