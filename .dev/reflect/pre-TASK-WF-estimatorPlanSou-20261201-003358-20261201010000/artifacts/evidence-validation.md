# Evidence Validation Report (evidence-validator, saved by the orchestrator from the agent's reply)

**Draft under validation**: .dev/reflect/pre-TASK-WF-estimatorPlanSou-20261201-003358-20261201010000/t1-card.md (the `## Findings` section). REPORT.md was not written (the Write tool refused the file name for a subagent), so the card is the draft the gate read; the report text of the final message reuses the card's citations with the corrections below.
**Row list under validation**: artifacts/inferred-rows.json (42 inferred requirement rows)
**Timestamp**: 2026-12-01T01:00:00Z
**Suggested report status**: partial (2 dropped citations in the draft; none in the row list)

| Set | Total | Verified | Dropped | Passed through |
|---|---|---|---|---|
| Draft (`## Findings`) | 110 | 106 | 2 | 2 (shell commands) |
| Row list (42 rows) | 42 | 42 | 0 | 0 |
| Combined | 152 | 148 | 2 | 2 |

## Dropped citations

| # | Location | Reason | Action taken in the report |
|---|---|---|---|
| 1 | `.dev/estimation/tools/visibility.py:10-11`, cited as documenting the dataset folder as "(committed)" | line-mismatch: the text "(committed)" is on line 9 (``- public repository: ``.dev/estimation/dataset/pending/`` (committed) or``); lines 10-11 read "anywhere under ``.dev/estimation/local/``;" and "- non-public repository: anywhere under ``.dev/estimation/local/`` only." | cited as `visibility.py:9` in the report |
| 2 | `plan:154-156` (F-N1), cited as a place where Task 11 omits `make sync-dev`, `make verify-sync` and the `src/superclaude` grep | partly false: plan:155 reads "`make sync-dev` and `make verify-sync` report no difference for `hooks/` and the installer registration."; only the `grep -rn 'src/superclaude'` step is absent from Task 11. "Only Task 15 (plan:204) runs it" is also wrong for Task 11 | F-N1 rewritten: Tasks 6 (plan:96-98), 9 (plan:131-133) and 14 (plan:189-191) omit the make steps; Task 11 omits only the grep |

## Passed-through citations (commands, no re-execution by policy)

1. `git ls-files .dev/estimation` prints 0 files (F-M2), run by the author.
2. `git status --short .dev/estimation` prints `?? .dev/estimation/` (F-M2), run by the author.

## Verified

All other citations of F-B1 to F-B4, F-M1 to F-M9, F-N2 and F-N3 match their quotes at the cited lines (106 of 110 in the draft), and all 42 rows of `inferred-rows.json` have their quote on the stated `source.md` line (INF-001 to INF-042, including the escaped quotes of INF-021). The validator re-searched the plan for `Estimate check`, `FR-19`, `FR-22`, `invariance`, `real spawn`, `pr-submit` and `always staged` and confirmed the absences that F-M3 and F-N3 rely on; the only `orca` hits are Task 14 (plan:186, plan:189).

## Notes from the validator

- Both drops are in secondary findings (F-M2, F-N1). All four Blocking findings are fully grounded in code and plan.
- plan:204 does run `make sync-dev` and `make verify-sync` but not the `src/superclaude` grep.
- `test.yml:47` names no `tests/` path; it relies on `pyproject.toml` `testpaths = ["tests"]` (confirmed).
- `claim.md:82` was read from the working tree; `git show HEAD:` was not run.
- Not checked: `artifacts/citation-checks.md` (outside `## Findings`).
- No structural assertions: no `assertions_path` was given.
