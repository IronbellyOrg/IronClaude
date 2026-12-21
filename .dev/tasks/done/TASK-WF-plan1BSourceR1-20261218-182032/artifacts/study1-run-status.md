# Task 18 run status: baseline arm calls (LR-4), run on study owner30-s4

Numbers, arm ids and opaque case ids only. The plan text says `owner30-s1`; this run used `owner30-s4` under the `T17: Ruling:` line of `progress.md` that records the substitution (owner words "917 b", 2026-12-20). Study: 15 cases (`c01` to `c15`), 3 repeats, 5 arms, `proxy_slots` 3, freeze root prefix `e7f284a62f28...`.

## Command and result

`uv run superclaude review decide eval run --study .dev/decide-eval/studies/owner30-s4` (one run, never restarted, no second run started).
- Exit code 0; last line `run ok freeze_root=e7f284a62f28...`. Raw output: `restart-20261220/s4-run.out` and `restart-20261220/s4-run.err` (start and end lines with call ids only).
- Started 2026-12-20T20:23:23Z, ended 2026-12-20T21:10:46Z: 47 min 23 s. Task 12 projection: about 3.3 h without retries and 4.3 h with them for 624 calls (`lr0-smoke.md`); the pilot note (`pilot-mechanics.md:91`) plans about 3.5 h for 585 calls. The run took about 23 percent of the 3.5 h plan because the real calls were shorter than the case-sized p90 used for the projection (call time per arm, seconds: `panel-small2` mean 27.0, p90 44, max 387; `panel-small3` 13.3, 29, 88; `panel-wonsol` 5.1, 9, 15; `v0-t1b` 5.0, 6, 7; `v0-t3` 24.4, 35, 108).

## Calls per arm

Planned per case and repeat: `v0-t1b` 1, `v0-t3` 1, `panel-wonsol` 4, `panel-small3` 4, `panel-small2` 3 (13 in all; 15 cases x 3 repeats = 45 cells per arm; 585 planned).

| Arm | Planned | Run | VALID | INVALID | Failed | Timed out | Retries | Not run (stop rule) | INVALID rate |
|---|---|---|---|---|---|---|---|---|---|
| `v0-t1b` | 45 | 45 | 45 | 0 | 0 | 0 | 0 | 0 | 0 percent |
| `v0-t3` | 45 | 45 | 45 | 0 | 0 | 0 | 0 | 0 | 0 percent |
| `panel-wonsol` | 180 | 180 | 180 | 0 | 0 | 0 | 0 | 0 | 0 percent |
| `panel-small3` | 180 | 178 | 178 | 0 | 0 | 0 | 0 | 2 | 0 percent |
| `panel-small2` | 135 | 130 | 130 | 0 | 0 | 0 | 0 | 5 | 0 percent |
| Total | 585 | 578 | 578 | 0 | 0 | 0 | 0 | 7 | 0 percent |

578 plus 7 equals the 585 planned. `run-state.json` lists 578 arm calls, all `complete-valid` on attempt 1. No arm was stopped under the 10 percent rule (the run exited 0, not `E-ARM-INVALID`).

## The 7 calls not run

Seven panel cells had a seat whose reply was not one JSON object with a decisions list, so that seat ended `PARTIAL` (exit 20) and the chair was not run, as the plan allows ("chairs not run after a failed seat"): `panel-small2` `c04` run 2, `c06` run 2, `c10` run 2, `c12` run 2, `c13` run 3 (one failed seat each, chair not run, 5 calls); `panel-small3` `c11` run 1 and `c15` run 1 (one failed seat each, chair not run, 2 calls). The calls themselves were VALID for the harness; the failure is the model's reply form, and scoring treats such a cell as a failed decision.
Cells ending `PARTIAL` besides those: `v0-t1b` 2 of 45 cells (a reply that was not one JSON object with a decisions list; the call was VALID, so the cell counts as a failed decision at scoring). All other cells ended `READY`: `v0-t3` 45 of 45, `panel-wonsol` 45 of 45, `panel-small3` 43 of 45, `panel-small2` 40 of 45, `v0-t1b` 43 of 45.

## Interrupted cells

None. No call was killed, interrupted or resumed; `departures.md` in the private root has no entry after the LR-0 lines of 2026-12-19. No retry attempt exists (every call is attempt 1).

## Checks after the run

- `eval verify --study .dev/decide-eval/studies/owner30-s4 --require-committed`: exit 0, `verify ok root=e7f284a62f28...` (only the repository head changed, reported and never a gate).
- Folder contents: 218 of the 225 `runs/<arm>/<case>/run-<i>/out/` folders hold exactly `request.json`, `result.json` and `models.jsonl`. The 7 panel cells of the section above hold `request.json` and `result.json` only: there is no cell-level `models.jsonl` because the chair did not run; each of their seat folders (`seats/seat-<k>/out/`) holds the three files (360 of 360 seat folders do). This differs from the "exactly three files in every out folder" clause of T18.AC2 for those 7 cells and is disclosed here, not changed.
- Nothing frozen, committed or prompted was edited during the run: no source, test or prompt file, and nothing under `.dev/decide-eval/studies/owner30-s4/`.
