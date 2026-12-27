review: coordinator

# Coordinator's changes to the part 3 plan

Source: the coordinator's task brief of 2026-12-27, checked against the code.

| id | Grade | Task | Finding and fix |
|---|---|---|---|
| K1 | Blocking (Decision): | 6 | `carryover` writes `carryover.tsv` before `clear_from` (iterplan.py:577-578). Clear from wave 1 before the write, with a test. |
| K2 | Blocking (Decision): | 6 | `ongoing` writes `ongoing.tsv` (603) and updates state only at 613; its count-failure path never does. Clear from wave 1 before the write, with a test. |
| K3 | Blocking (Decision): | 6 | `ruling add` records the ruling (369) and then unfinishes (386). Unfinish after the ruling passed its checks and before it is appended (a refused ruling still moves nothing), with a test. |
| K4 | Blocking (Decision): | 6 | Same fault, found while checking K1 to K3: `apply links` writes plan files (iterplan.py:1170) before `end_wave(4)` (1172). Outside a dry run, clear from wave 4 before the write, with a test. |
| K5 | Medium: | 6 | `lib/handoffs.py:299` reads every file under `handoff/`, and `build handoffs` deletes only `*.md`: skip `.tmp` files. |
| K6 | Medium: | 6 | Hold the lock through the `record.md` log line (iterplan.py:311). |

## Findings block

```findings-v1
{"id":"K1","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"C-0862: add one helper in `scripts/lib/state.py`","refs":["REQ-1778002"],"claim":"A stop in carryover leaves later waves ended on a new table."}
{"id":"K2","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"C-0862: add one helper in `scripts/lib/state.py`","refs":["REQ-1778002"],"claim":"A stop or a count failure in ongoing leaves waves ended on a new table."}
{"id":"K3","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"C-0862: add one helper in `scripts/lib/state.py`","refs":["REQ-1778002"],"claim":"A stop in ruling add leaves waves ended despite the new ruling."}
{"id":"K4","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"C-0862: add one helper in `scripts/lib/state.py`","refs":["REQ-1778002"],"claim":"A stop in apply links leaves wave 4 ended on half-applied links."}
{"id":"K5","severity":"MAJOR","blocking":false,"category":"other","anchor":"the temporary file ends in `.tmp`","refs":[],"claim":"A left-over temporary file under handoff/ is read."}
{"id":"K6","severity":"MAJOR","blocking":false,"category":"other","anchor":"hold it for the whole verb","refs":[],"claim":"The record line could be written after the lock is released."}
```
