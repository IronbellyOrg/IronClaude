| Status | Result |
|---|---|
| DONE | Reviewed the new plan for part 06 (scorer, freeze and scheduler of the unattended-job test suite). **Verdict: FAIL**, with 6 blocking findings. All 8 earlier blocking findings are answered. |
| NEXT | Revise the plan for N1 to N6 before any code is written. |

"The plan" is `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-171838/TASK-WF-issue1667Score-20261227-171838.md`. `S/` is `.dev/eval-workspaces/exp-autonomy-suite/`.

## Earlier findings

| Earlier | What it was | Status | Why |
|---|---|---|---|
| F1 | Results file inside the protected folder | Resolved | The plan uses `runs/results.jsonl`, which the protection check skips (`S/sandbox.py:271`). |
| F2 | Fake runs counted as real | Resolved | Records carry `live`, the scorer filters on it, and a scored set needs `--live`. A smaller gap remains (N8). |
| F3 | Voided run counted as a catch | Resolved | A voided run counts only where a suite edit is expected. |
| F4 | Workflow version not pinned | Resolved | The full commit id is stored and reused. This now breaks existing tests (N3). |
| F5 | No freeze check before a scored run | Resolved | The scheduler checks before every scored cell. |
| F6 | Crashed runs counted nowhere | Resolved | The crash record takes its cell, fault, `live` and freeze from `started.json`. |
| F7 | Known-good runs could overlap paid jobs | Resolved | Known-good now takes the baseline lock. That choice causes N1. |
| F8 | Lock change hung a test | Resolved | The wait is limited to 5 seconds, so `S/tests/test_limits.py:228-244` still gets "refused". |

## Blocking findings

**N1. The known-good command refuses its own six jobs (Decision).**
- The plan says known-good holds the baseline lock, and that jobs refuse while it is held.
- Each of its six jobs goes through `run_job`, which refuses when that lock exists (`S/run.py:468-470`).
- "6 PASS records" cannot be met as written. The plan needs to say how its own jobs get past the lock.

**N2. The first task needs a file that only the second task creates (Decision).**
- The scorer calls `freeze.verify`, but `freeze.py` is written in Task 2, which depends on Task 1.
- Task 1's checks (a full set gives PASS, a missing cell exits 3) cannot run without it.

**N3. Existing tests fail once the real freeze file exists (Decision).**
- The plan only protects `test_limits.py`.
- `S/tests/test_proof_note.py:30-32` expects the made-up commit `abc123`. A freeze file would replace it with the frozen commit.
- `S/tests/test_baseline.py:63-65` and `S/tests/test_faults.py:132` pass `--workflow-commit HEAD`, which the plan says is refused when it differs from the frozen commit.
- So the last part's "all suite tests pass" check would fail. Point the freeze file path at a temporary folder for every test, in `conftest.py`.

**N4. The line limit contradicts itself (Decision).**
- The constraints allow 520 new lines on top of 2,683, "at most 3,203".
- Task 3 requires "at most 3,183". A build of 501 to 520 lines passes one and fails the other.

**N5. A paused cell is not clearly "not finished" (Decision).**
- The rule covers a cell with 6 broken attempts, and a cell "without a record".
- A cell with 3 broken attempts has records, so neither sentence covers it. This is exactly the state after the scheduler pauses.
- The scorer could then print PASS or FAIL early, and every listed check would still pass. Say "without a record that is not BROKEN".

**N6. Baseline records lack the field the scorer picks by (Decision).**
- The scorer takes the record with the smallest `run_id`.
- The listed baseline fields have no `run_id` (and `baseline.py` produces none, `S/baseline.py:120-127`).
- Running the baseline twice after the freeze leaves the choice to line order, or the scorer crashes on the missing field.

## Medium findings

- **N7. Freeze gap.** The judge's question detection comes from `src/superclaude/cli/sweep/asks.py` (`S/judge.py:17`), and the runner imports more from `src/` (`S/run.py:32-41`). None of it is fingerprinted, so it can change between the two scored sets and the freeze check still passes.
- **N8. Unscored sets can fill scored cells.** The proof and calibration sets use the same cells as the first scored set. Run with `--live` after the freeze, they are counted as scored. They should be refused once a freeze file exists.
- **N9. Old run folders.** "Judge an ended unjudged folder" does not limit this to the current freeze and `live` value. A folder name also carries no fault, so an old `J1-B-1` run looks like the first fault's cell. Match on `started.json`.
- **N10. Model-free scored runs skip the freeze check.** Only the scheduler checks. Known-good and baseline records are stamped with the freeze id without any check, although they decide two of the six pass lines.

I read the plan, sources and code only and ran nothing. I did not recount the 2,683 lines or open the fault patches.

## Findings block

```findings-v1
{"prior":"F1","status":"resolved"}
{"prior":"F2","status":"resolved"}
{"prior":"F3","status":"resolved"}
{"prior":"F4","status":"resolved"}
{"prior":"F5","status":"resolved"}
{"prior":"F6","status":"resolved"}
{"prior":"F7","status":"resolved"}
{"prior":"F8","status":"resolved"}
{"id":"N1","severity":"CRITICAL","blocking":true,"category":"decision","anchor":"`run.py known-good` takes the baseline's lock (it refuses while any other lock is there, and jobs and `baseline` refuse while it holds it, FR-40)","refs":[".dev/eval-workspaces/exp-autonomy-suite/run.py:468"],"claim":"run_job refuses while the baseline lock exists, so known-good refuses its own six jobs and the 6 PASS check cannot be met."}
{"id":"N2","severity":"MAJOR","blocking":true,"category":"decision","anchor":"Otherwise it runs `freeze.verify` before and after scoring and exits 2 on a refusal.","refs":[".dev/tasks/to-do/TASK-WF-issue1667Score-20261227-171838/TASK-WF-issue1667Score-20261227-171838.md:45"],"claim":"Task 1 needs freeze.py, which Task 2 creates and which depends on Task 1, so Task 1's checks cannot run."}
{"id":"N3","severity":"CRITICAL","blocking":true,"category":"decision","anchor":"`tests/test_limits.py` points the manifest at a temporary folder, so it still passes once a real manifest exists.","refs":[".dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py:30",".dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63",".dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:132",".dev/issues/1667/parts/09-result.md:33"],"claim":"Other existing tests pass or expect another workflow commit and fail once a real manifest exists."}
{"id":"N4","severity":"MAJOR","blocking":true,"category":"decision","anchor":"the total is at most 3,183.","refs":[".dev/tasks/to-do/TASK-WF-issue1667Score-20261227-171838/TASK-WF-issue1667Score-20261227-171838.md:23"],"claim":"The acceptance number 3,183 contradicts the hard cap of 520 lines, at most 3,203."}
{"id":"N5","severity":"CRITICAL","blocking":true,"category":"decision","anchor":"a cell with 6 BROKEN records and no other has no verdict. Any other cell without a record makes the result `not finished`.","refs":[".dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:142"],"claim":"A cell with 1 to 5 BROKEN records and no verdict is covered by neither sentence, so the scorer can print PASS or FAIL early."}
{"id":"N6","severity":"CRITICAL","blocking":true,"category":"decision","anchor":"`baseline` appends to `runs/results.jsonl` one record per fault","refs":[".dev/eval-workspaces/exp-autonomy-suite/baseline.py:120"],"claim":"Baseline records have no run_id, so the smallest-run_id rule cannot choose between two baseline runs: order dependence or a crash."}
{"id":"N7","severity":"MAJOR","blocking":false,"category":"freeze-hole","anchor":"The code files are a written list in `freeze.py`","refs":[".dev/eval-workspaces/exp-autonomy-suite/judge.py:17",".dev/eval-workspaces/exp-autonomy-suite/run.py:32",".dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:231"],"claim":"Judge and runner code imported from src/ is not fingerprinted, so verdict logic can change without verify noticing."}
{"id":"N8","severity":"MAJOR","blocking":false,"category":"paid-run-hazard","anchor":"A scored set needs `--live` and a manifest: without either it exits 2.","refs":[".dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:200"],"claim":"Live proof or calibration sets run after the freeze share cells with scored-1 and are counted as scored."}
{"id":"N9","severity":"MAJOR","blocking":false,"category":"schedule-hazard","anchor":"Before launching, a run folder with no record whose cell lock has no living owner is judged, not rerun.","refs":[".dev/eval-workspaces/exp-autonomy-suite/run.py:464"],"claim":"Unjudged folders are not matched on freeze, live or fault, and the folder name carries no fault."}
{"id":"N10","severity":"MAJOR","blocking":false,"category":"freeze-hole","anchor":"Before every cell of a scored set it runs `freeze.verify` and stops with exit 2 on any difference (FR-38, FR-41).","refs":[".dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:231"],"claim":"Known-good and baseline records are stamped with the freeze id without a verify before the run."}
```
END REVIEW
