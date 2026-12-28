review: 1 of 4

# Coordinator review of the part 4 plan

## In plain words

Background: the coordinator reviewed the plan `TASK-WF-part4Summary-20261227-212837` before approval and asked for changes.
What each answer does: No answer needed.
Risks: without the changes a broken trial report would look like an empty one, five changes would have no test that can fail, and one finding would have no allowed outcome.

verdict: FAIL

All findings below are required by the coordinator. The line numbers name scripts under `src/superclaude/skills/sc-issue-protocol/scripts/`.

### F1: Blocking (Decision)
Task 4 makes `jev_trial.store_dir` return no folder when `git` hangs or is missing, and `_report` then prints `0 of 20 recorded` and exits 0 (today it exits 1).
Repair direction: `store_dir` only gets a timeout; an expiry or a missing `git` is raised, not turned into no folder. Every caller already handles an exception: `_start` prints `skipped`, `_report` prints `report failed` and exits 1, `_arm` prints `refused` and exits 1. A nonzero `git` exit still gives no folder. Test that `report` exits 1 with a hanging fake `git` and with no `git`.

### F2: Blocking (Missing)
No check can fail for the writers at `merge_related_issues.py:207`, `fetch_candidates.py:160` and `188`, `issue_prepare.py:1499` and `eval_allowed_files.py:132`.
Repair direction: one test for every writer Task 1 changes (the estimate input and pointer, the merge output, the shortlist and group files, the index files and candidates.json, `write_out`, `write_json`) that records the helper call, or fails it, and so fails without the change.

### F3: Blocking (Decision)
"Left to an owner decision" is not an allowed outcome for C-0860. The allowed ones are fixed with the commit, or not a defect with the line that shows it.
Repair direction: record C-0860 as not a defect: `jev_trial.py:1013-1014` prints `jev trial: off` where the trial is not set up; `eval_allowed_files.py` must stay beside `issue_allowed_files.py`, which it imports (`eval_allowed_files.py:96`) and is frozen with, and its tests depend on it. Drop the owner-decision wording. Every fixed line (C-0856 to C-0859) carries a `<commit>` slot, replaced with the commit id before the pull request is opened.

### F4: Blocking (Safety)
The helper keeps "an existing target's mode", so a symlinked target gives the new file the mode of what the link points to.
Repair direction: a symlinked target is treated as new (mode from the umask, the link's target is never read for its mode).

### F5: Blocking (Safety)
The helper would replace a read-only file or a device such as `/dev/null`.
Repair direction: a read-only regular file is not replaced (raise `PermissionError`, as a plain write does today); a target that is, or links to, something that is not a regular file is written in place and never replaced. Test both.

### F6: Blocking (Missing)
The hung extract has no real test.
Repair direction: `extract_checkout` is tested with a hanging fake `git`: the call ends with `extract-failed`, the fake process is killed and no partial folder is left.

### F7: Blocking (Missing)
The done-when list requires the pull request to go through `/sc:pr-submit --monitor 3`; the plan has no such step.
Repair direction: add one Constraints bullet: after `/sc:implement` and the checks, the change is committed, the `<commit>` slots are filled, and the pull request is opened with `/sc:pr-submit --monitor 3` against `integration` with `--repo IronbellyOrg/IronClaude`. It is not a task.

### F8: Blocking (Decision)
The pull request sentence on `.dev/issues/1104/research/run.py` reads as if this change breaks that measure; it already refused after part 2 changed `build_shortlist.py`. The Task 3 test command also leaves out `fetch_candidates`.
Repair direction: say the measure already refused and this change adds differences; add `or fetch_candidates` to the Task 3 command.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "`store_dir` also returns no folder when `git` is missing", "claim": "A failed git read would make report print an empty count and exit 0."}
{"id": "F2", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "Use it for the in-place writers", "claim": "Five writer changes have no failing check."}
{"id": "F3", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "is left to an owner decision", "claim": "The outcome is not one the done-when list allows."}
{"id": "F4", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "an existing target's mode is kept", "claim": "A link's target mode would be copied."}
{"id": "F5", "severity": "CRITICAL", "blocking": true, "category": "data-loss", "anchor": "and `Path.replace` puts it in place", "claim": "A read-only file or a device would be replaced."}
{"id": "F6", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "`extract_checkout` leaves no process running and no partial folder", "claim": "No test runs a hung extract."}
{"id": "F7", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "One pull request for this part; no follow-up issues.", "claim": "The required pull request step is missing."}
{"id": "F8", "severity": "CRITICAL", "blocking": true, "category": "other", "anchor": "a measure by `.dev/issues/1104/research/run.py` refuses", "claim": "The text blames this change and one test command skips a changed script."}
```
