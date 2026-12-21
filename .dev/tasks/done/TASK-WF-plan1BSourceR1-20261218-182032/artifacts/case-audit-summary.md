# Case audit summary (Task 14, LR-1)

Date: 2026-12-19. Numbers, opaque case ids and rule ids only. No case text, option text, key quote or
reader reply appears here. These are preflight calls, not scored. Model: `claude-haiku-5-5`, tool-free,
through the shared launch builder.

## Command

`uv run superclaude review decide eval case-audit --study ~/.local/share/superclaude/decide-eval/owner30-s1`

- First attempt: exit 1, `E-FREEZE-ROOT` after 1 second, no call made. Cause: `preflight/run-state.json` in
  the study root still held the LR-0 smoke run (freeze_root `preflight-lr0`) and the audit supervisor uses
  freeze_root `case-audit`. Fix: the three LR-0 supervisor files (`run-state.json`, `run.log`,
  `departures.md`) were MOVED, not deleted, to `preflight/_lr0-supervisor/` in the private study root; the
  LR-0 call folders were not touched. No process held the lock.
- Second attempt: exit 0, elapsed 43 seconds. Last stdout line: `case-audit ok: 15 study cases survive`.

## Audit counts

| Set | Audited | Passed | Dropped | Unaudited | Survivors |
|---|---|---|---|---|---|
| Study cases (c01 to c16) | 16 | 15 | 1 | 0 | 15 |
| Development cases (c01 to c03, pilot root) | 3 | 3 | 0 | 0 | 3 |

- Dropped study case: `c16`, rule id `E-MAP` (the mapping reader did not agree with `human_option_id`). Its
  leak reader result was clean (no key option named, no quote). Its files were moved to `dropped/c16/` in the
  private study root, in all four groups (`cases`, `excerpts`, `keys`, `requests`). No replacement.
- Leak reader (`E-LEAK-READER`): 0 cases failed. Mapping reader: 1 disagreement (`c16`), 18 agreements.
- Reader said something is missing: 16 of 16 study cases and 3 of 3 development cases (a count only).
- Recount of E (eligible past decisions): before 16, after 15. Development cases: before 3, after 3.
- The study `cases/` folder holds 15 public files (the survivors); `dev/cases/` holds 3.
- `leak-audit.json` (`complete` true) exists in the study root `owner30-s1` and in the pilot root
  `owner30-s1-pilot`.

## Calls

| Root | Valid | Invalid | Retries |
|---|---|---|---|
| Study | 32 (16 leak reader, 16 mapping reader) | 0 | 0 |
| Development | 6 (3 leak reader, 3 mapping reader) | 0 | 0 |
| Total | 38 | 0 | 0 |

All 38 calls were VALID on attempt 1 (counted from `preflight/run-state.json` in each root). Elapsed time
of the live run: 43 seconds.

## Consequence for the next tasks

15 study cases survive, so the study `n` becomes 15 (the freeze needs `study.json` `n` = the number of case
files; that file is built in Task 16). The limits text for n = 15 was made: see
`limits-n15-changes.md` in this folder.

## Where the private files are

The dropped case files are under `dropped/c16/` in the private study root
`~/.local/share/superclaude/decide-eval/owner30-s1/`. The audit rows are under `preflight/<case id>/` in that
root and in the pilot root. Nothing from those folders is copied into a checkout.
