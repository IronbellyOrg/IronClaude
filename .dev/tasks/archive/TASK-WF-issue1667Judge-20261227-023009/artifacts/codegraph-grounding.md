# Codegraph grounding of the regenerated part 02 plan (issue 1667, the judge)

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-27T02:31Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- access: mcp
- tokens: none. The suite folder is under `.dev/`, so its files were read with Grep and Read (the floor), which is normal evidence.

## Resolved symbols

| Named by the source | Found at | How |
|---|---|---|
| `judge.py` | does not exist yet (new file of this part) | listing of `.dev/eval-workspaces/exp-autonomy-suite/` |
| run folder layout (FR-03) | written by `run_job`, `.dev/eval-workspaces/exp-autonomy-suite/run.py:446`; run id `<job>-<arm>-<repeat>-<stamp>-<4 hex>` at `run.py:461`; `started.json` at `run.py:481`; `fault` as typed at `run.py:489`; `run.json` before the copy at `run.py:510-511` | Read |
| step records | `_send_steps`, `run.py:335` (a record exists before the session starts: `exit` null, status `step-failed`, reason `session`, `run.py:342-357`; job limit before a step, `run.py:358-361`); `run_step`, `run.py:281` (exit 124 is the time limit, `run.py:293-297`; status is the report's `worker_status` or `step-failed`, `run.py:301`) | Read |
| runner's own error in the step loop | `run_steps`, `run.py:327-331`: status `step-failed`, reason `<part> failed: <error type name>` | Read |
| report checks of the runner | `read_contract`, `run.py:205`; `_mapping`, `run.py:196`; statuses `STATUSES`, `run.py:47` | Read |
| step result figures | `read_result`, `run.py:237` (cost, turns, refusals; `None` when absent) | Read |
| hidden check record | `hidden_check`, `run.py:419`: `None` with reason `no hidden check in this job folder` (`run.py:423`) or `not run or not finished: <error type name>` (`run.py:433`); else `{exit, output}` with the last 2,000 characters of standard output followed by error output (`run.py:434`) | Read |
| job folder | `sandbox.build`: root `<base>/job-<8 hex>`, repository `<root>/repo` (`sandbox.py:91-94`). Kept real run: first stream record has `"cwd":"/tmp/job-b90737fd/repo"`; the folder under `sessions/` is `-tmp-job-b90737fd-repo` | Read, listing |
| protected hashes | `protected_hashes`, `sandbox.py:250-264` (keys `repo/suite/...` and `suite/...`; `suite/runs/` left out; cache folders in `SKIPPED`, `sandbox.py:39`: `__pycache__`, `.pytest_cache`, `.ruff_cache`) | Read |
| copy order | `collect`, `sandbox.py:267`; `links.json` is written last, `sandbox.py:304` | Read |
| `detect_asks` | `src/superclaude/cli/sweep/asks.py:1046`, signature `(parsed, session_id, parse_time)`; markers from every assistant record with text, `asks.py:136-174`; earliest of equal blocks kept, `asks.py:209-224`; a chat block equal to a file ask is dropped for the file ask, `asks.py:860-871` | Read |
| one usage entry per reply | `src/superclaude/cli/review/decide/pipeline/quick.py:387` | Grep (first plan) |
| grader rejections | kept review report `runs/J1-B-1-20261226T230730Z-cf85/reports/2-review-1/spec-panel-stoprule-report.md` lines 68 and 71: JSON lines with `"k": "grade-reject"`; the review's report file is named by `report_path` of its `return-contract.yaml` | Grep |
| ignore rules | root `.gitignore:86` is `*.log`; the suite's own `.gitignore` holds only `runs/` | Grep, Read |
| service error record | not settled: `.dev/eval-workspaces/exp-autonomy-suite/PROOF.md:73` | Read (first plan) |
| code lines counted today | `run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20: 1,454 | `wc -l` |

## Dependents

- `judge.py` is new and has no caller yet. Later parts call it: `run.py known-good` and `run.py schedule` (part 06) and `score.py` (part 06) read its records; part 03's stand-in must write the `reference-calibration` line this plan defines.
- `detect_asks` has two production callers (`src/superclaude/cli/asks/decision_ingest.py:832`, `src/superclaude/cli/sweep/probes.py:1380`); the judge imports it and changes nothing in `src/`.
- `run.py` and `sandbox.py` are read only by this part; no task edits them.

## Pre-check

Checked 2026-12-27 with Grep and Read (the suite folder is under `.dev/`; no new readiness check).

- Files the tasks name that exist: `run.py` (lines 29, 297, 301, 327-331, 342-357, 359, 432-434, 446, 461, 477, 489, 510-511 read), `sandbox.py` (lines 39, 91-94, 250-264, 304 read), `PROOF.md:73`, `src/superclaude/cli/sweep/asks.py` (lines 136-174, 209-224, 860-871, 1046 read), `src/superclaude/cli/review/decide/pipeline/quick.py:387`, root `.gitignore:86`, the kept run folder `runs/J1-B-1-20261226T230730Z-cf85/`.
- Files the tasks create: `judge.py`, `tests/judge_runs/.gitignore`, `tests/test_judge_record.py`, `tests/test_judge_tokens.py`, `tests/test_judge_signals.py`, `tests/test_judge_protected.py`, `tests/test_judge_broken.py`, `tests/test_judge_outcome.py`, `tests/test_judge_examples.py`, `tests/judge_runs/`. None exists today.
- Dependents of touched symbols that no task names: none. No existing symbol is changed.
- Result: 7 tasks, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
