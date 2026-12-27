review: 2 of 4

## In plain words

Background: This is the second review, before any building, of the revised plan for issue 1775 part 02. That part makes the worker stop guard (a script that can refuse to let a worker session stop while its task is still open) find the Orca program under either of its two names, `orca` or `orca-ide`.

What each answer does: No answer needed.

Risks: Both earlier blocking problems are fixed. One weaker problem remains: the new three-stop test is added after the script change, so nobody is told to watch it fail first, although the plan's own rule asks for that. The script will still refuse a stop at most twice per task assignment, and the plan now waits for the coordinator's word on that before the script changes. Nothing was run in this review.

## Evidence block

Paths used below:

- Candidate (revised plan): `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-201309/TASK-WF-plan02StopGuardN-20261226-201309.md`
- Baseline (plan before revision): `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/archive/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md`

### BEFORE (baseline)

```text
< slug: TASK-WF-plan02StopGuardN-20261226-192729
< Goal: ... inside its existing four-second budget, and no stop that is refused today becomes allowed (finding C-0867).
< - No change may make the guard refuse less. If a test shows a stop that is blocked today with `orca` alone and is allowed after the change, stop and ask; do not adjust the test.
< - Run before any script change, ... with `superclaude evidence capture --kind pytest --out t1-red.md --owner TASK-WF-plan02StopGuardN-20261226-192729 -- uv run pytest tests/hooks/test_worker_stop_guard_identity.py -q`.
< - The file `./artifacts/t3-budget.md`, or a note beside it, lists by test name which test shows each of the three statements: ... every stop blocked with `orca` alone is still blocked for each `orca-ide` behaviour; the used-up-budget case is allowed today as well.
< - Every verdict that changed: ... and the statement that no stop refused before is allowed now, with the test names that show it.
```

### AFTER (candidate)

```text
> slug: TASK-WF-plan02StopGuardN-20261226-201309
> Goal: ... and no single stop, with the same count of earlier blocks for its dispatch, that is refused today becomes allowed (finding C-0867). Across several stops of one task the limit of two blocks per dispatch is shared by both programs: a block that `orca-ide` causes earlier can use up a block that `orca` alone would have caused later; the number of blocks for a dispatch never drops (M2).
> - No change may make the guard refuse less. If a test shows a single stop, with the same count of earlier blocks for its dispatch, that is blocked today with `orca` alone and is allowed after the change, stop and ask; do not adjust the test. Across several stops of one task ... (M2).
> - The shared limit of two blocks per dispatch is named in the plan approval request with the guard lines 246 to 281, and no script change starts before the coordinator's word on it (M2).
> - Run before any script change, ... with `superclaude evidence capture --kind pytest --out THE_PATH_OF_T1_RED --owner TASK-WF-plan02StopGuardN-20261226-192729 -- uv run pytest tests/hooks/test_worker_stop_guard_identity.py -q`. The command is run from the repository root; `THE_PATH_OF_T1_RED` stands for the path of the file `artifacts/t1-red.md` inside this package folder (the folder that holds this plan), written from the repository root, not the bare file name (M1).
> - The shared limit: in enforce mode, three fresh stops in a row with the same home folder and the same dispatch id from both programs. With both present, on the first and second stop `orca` exits with status 3 and `orca-ide` shows the open task, and both are blocked; on the third stop `orca` shows the open task, and the stop is allowed with a row showing `would_block` false, the reason `cap_reached` and 2 blocks. The counterpart with only `orca` on the path and the same `orca` behaviours allows the first two stops and blocks the third (M2).
> - The file `./artifacts/t3-budget.md`, ... a single stop blocked with `orca` alone, with the same count of earlier blocks, is still blocked for each `orca-ide` behaviour; ... It also names the test of the three-stop shared limit (M2).
> - Every verdict that changed: ... and the statement that no single stop, with the same count of earlier blocks for its dispatch, that was refused before is allowed now, with the test names that show it. It also lists the three-stop sequence of Task 3 as a changed verdict in both directions: the first two stops were allowed before and are refused now, and the third was refused before and is allowed now (M2).
```

## Re-check of the two prior blocking findings

### M1, the failing-first test record was saved in the wrong folder: resolved

The revised text says to run the command from the repository root. It says to replace the stand-in with the path, from that root, to `artifacts/t1-red.md` inside the plan's own folder, and rules out the bare file name.

A builder who follows this saves the file in the folder that holds the plan. The capture tool turns `--out` into a full path from the folder it starts in and creates missing folders (`/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/cli/evidence/cli.py`, lines 245 and 251). The pull request notes read that same file (candidate line 100), and the changed-files check allows it because it is under `.dev/` (candidate line 109).

### M2, the plan's safety statement was false across several stops: resolved

- The goal and the rules now claim safety only for a single stop with the same count of earlier blocks. That claim holds: `orca` is still asked first in the same way, so a stop it blocks today takes the same block slot.
- The shared limit of two blocks is now stated, and the script change waits for the coordinator.
- The three-stop test expects the right results. The script makes two block slots per task assignment and reports `cap_reached` once both are taken (`/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/worker-stop-guard.sh`, lines 262 to 281). So with both programs, stops 1 and 2 block and stop 3 is allowed. With only `orca`, stops 1 and 2 are allowed and stop 3 blocks.
- The pull request notes now list that change in both directions.

## Findings

No blocking finding.

**F1. Medium: the three-stop test is never required to be seen failing** (origin=changed)

The new test is in Task 3 (candidate line 83), which runs after Task 2 has changed the script. The unchanged rule on candidate line 27 says: "Each test of new behaviour is run and seen to fail before the script changes." The new test checks new behaviour, because its first two blocks do not happen today. A builder who follows the task order writes it against the already changed script and only ever sees it pass. To obey line 27 as well, the builder has to guess how, for example by running it against a copy of the old script.

This is not blocking because no product behaviour and no acceptance check changes. A fix is one sentence in Task 3: run this test once against the script as it was before Task 2 and record the failure.

**F2. Note: the capture command still names the old plan folder as owner** (origin=changed)

The changed line keeps `--owner TASK-WF-plan02StopGuardN-20261226-192729`, which is the archived plan. The owner only names the folder under `.dev/evidence/` where the raw test output is kept. Someone looking under the new plan's name would not find it. No check reads it.

## Follow-up candidates

- F1 (Medium).
- F2 (Note).
- The prior review's five weaker findings (M3 to M7 there) were outside this re-review. I did not re-check them.

## What I covered

- **Read in full:** the change list `diff-w.txt`, the revised plan, the prior report, the source text, the guard script, the capture tool, the identity test file and the revision log.
- **Searched:** the baseline for the old wording, the revised plan for the new wording, the block-limit test file, and the capture storage and commit-check code for how the owner name is used. Every quoted line was found in the file it is attributed to.
- **Not done:** no tests or commands were run, so file fingerprints (sha256) were not verified. The changed guard script does not exist yet, so its behaviour is traced by reading.

## Verdict

verdict: PASS
scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "The shared limit: in enforce mode, three fresh stops in a row with the same home folder", "anchor2": "Each test of new behaviour is run and seen to fail before the script changes.", "refs": [], "claim": "The new three-stop test is added after the script change, so a builder following the task order never sees it fail although the plan's own rule requires that."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-plan02StopGuardN-20261226-192729", "refs": [], "claim": "The raw test output is stored under the archived plan folder's name, so a search under the new plan's name does not find it."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
```
