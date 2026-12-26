review: final, outside the 4-review cap

## In plain words

Background: This is the one final review of the plan for issue 1368 (keep the Coordinator branch up to date with master in every workspace) after its medium findings were repaired. One independent, read-only reviewer read the lines that pass changed.
What each answer does: No answer needed. The review fails on one blocking finding (FR-1), which is repaired on a copy of the plan in the last fix cycle the rules allow, and re-reviewed.
Risks: The reviewer ran nothing; what git does with a locally deleted file is reasoned, not tested.

Candidate: `.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-043030/TASK-WF-regenerateSource-20261225-043030.md` (sha256 fbd4791c7d568316264feb0815c318efb9c361dc3cfa93e163f35997fcaa2bbc). Baseline: `.dev/tasks/archive/TASK-WF-regenerateSource-20261225-042104/TASK-WF-regenerateSource-20261225-042104.md`. Reviewer: agent type `reflect-reviewer`; its text is recorded below as returned.

## Evidence block

Each pair is cut from the supplied diff to the changed sentences. The reviewer confirmed the key new wording is in the candidate.

**1. Interface page, existing text (line 36)**

BEFORE (baseline)
> The existing text of the page stays unchanged.

AFTER (candidate)
> The existing text of the page stays unchanged, except that the sentence "It reads files and writes only its own small state files" under `## What the verb does` is narrowed to the five existing commands (R2:F7).

**2. What the status command's fetch writes (line 42)**

BEFORE (baseline)
> which updates only the remote-tracking reference

AFTER (candidate)
> which writes `FETCH_HEAD`, any downloaded objects and, when the clone's fetch setting covers the target, the remote-tracking reference (R2:F11)

**3 and 4. Lock release and the "Limits" text (lines 43 and 45)**

BEFORE (baseline)
> and the run-ledger lock while it does, and then checks in a new process

> the run-ledger job holds its lock only for its final file write, so the lock does not keep that job out while it works;

AFTER (candidate)
> and the run-ledger lock while it does, releases the run-ledger lock (R2:F10), and then checks in a new process

> the run-ledger rebuild holds its lock only for its final file write, so the lock does not keep the rebuild out while it works (`sweep ledger --add`, the job that runs Coordinator code, holds it for its whole read and write) (R2:F10);

**5 and 6. Fetch time limit (lines 64 and 66)**

BEFORE (baseline)
> a failed fetch of `origin <target>` gives `fetch-failed` with the reason in `detail`;

AFTER (candidate)
> a failed fetch of `origin <target>`, one that exceeds its time limit included (R2:F12), gives `fetch-failed` with the reason in `detail`;

> a patched git gate that raises `subprocess.TimeoutExpired` at the fetch gives `fetch-failed` (R2:F12);

**7. The update function (line 96)**

BEFORE (baseline)
> Holding both, it reads the head commit as `from`

> When git succeeds it reads the head commit as `to`, runs the start check in a new process while still holding both locks

AFTER (candidate)
> Holding both, it first reads the current branch again through the gate; if it is no longer `Coordinator` (a detached head included) it returns `updated` false with reason and `state` `wrong-branch` and runs no update (R2:F8).

> When git succeeds it reads the head commit as `to`, releases the run-ledger lock, runs the start check in a new process while still holding the engine lock (R2:F10)

**8. New test cases (lines 103, 111, 113)**

AFTER (candidate)
> a tracked file that the update changes is deleted in the clone and not staged (R2:F9): the test records what git does by asserting the observed result (`updated` with the new file written, or `git-refused` with the file still missing);

> the clone is switched to another branch from inside a wrapper around the run-ledger lock (R2:F8): reason `wrong-branch`, that branch's head commit unchanged;

> a `start_check` that takes the run-ledger lock with a small timeout exits 0 and gives `starts` true (R2:F10);

**9 and 10. Command errors and user guide (lines 134 and 153)**

BEFORE (baseline)
> a git timeout outside the update call included (F4)

> so that it no longer says the group answers exactly one question.

AFTER (candidate)
> a git timeout outside the update call and the fetch (R2:F12) included (F4)

> so that it no longer says the group answers exactly one question or that every command of the group writes only its own small state files, and add code `6` to the section's exit-code list (R2:F7).

## Findings

### FR-1: Blocking (Decision; it also loses uncommitted local work), origin=changed

**Quoted line (103):** "asserting the observed result (`updated` with the new file written, or `git-refused` with the file still missing)"

**What is wrong:** the new test passes when the update writes back a file the user had deleted and not committed. That deletion is local work, and it is undone with a normal "updated" answer and no report.

It contradicts these:
- Line 15: the branch moves only "without touching local work".
- Line 24: the coordinator's rule is to skip when the update touches a modified file.
- Line 41: the interface page will say git refuses an update that would overwrite a modified file.
- Line 142: "local work is kept".

**Which outcome git gives:** as the reviewer understands git's fast-forward, it treats a missing file as unchanged and writes the new version, so `updated` is the likely result. Not run. The plan text is wrong either way, because it accepts that result.

**Consequence:** the builder pins `updated`, every check passes, and the page promises a refusal that does not happen. The "stop and report" rule at line 30 never fires, because the test expects either result.

**Possible correction:** require the deletion to be kept, and stop and report if git does not keep it. The plan forbids building its own list of touched files (source note INV-004), so the alternative is to state this exception on the page and put it to the owner.

### FR-2: Medium, origin=changed

**Quoted line (42):** "when the clone's fetch setting covers the target, the remote-tracking reference"

**What is wrong:** the changed sentence admits the fetch does not always refresh the local copy of the target, `origin/<target>`. Lines 64 and 96 still compare against that copy and move to it.

**Consequence:** in a clone whose fetch setting leaves out `master`, an old copy can give "already contains the target". The update is then neither made nor reported as blocked. A missing copy would surface as an internal error.

**Why Medium:** the main clone here has the standard setting, which covers every branch, and no workspace with a narrower one was found. Naming the full source and destination in the fetch would close it.

### FR-3: Medium, origin=changed

**Quoted line (36):** "The existing text of the page stays unchanged, except that the sentence"

**What is wrong:** only the "writes only its own small state files" sentence is narrowed. The same paragraph of the interface page still says "It answers one question for one project". The plan corrects that same claim in the user guide (line 153).

**Consequence:** the finished interface page states a one-question scope and then documents two commands that answer something else.

### FR-4: Medium, origin=changed

**Quoted line (96):** "it returns `updated` false with reason and `state` `wrong-branch` and runs no update"

**What is wrong:** only `reason` and `state` are reset after the second branch read. The answer still carries the first read's `branch` value, `Coordinator`, and its ahead and behind counts. `from` and `to` are not defined for this path.

**Consequence:** the printed line can say "wrong branch" and also say the branch is `Coordinator`. The test at line 111 does not catch it.

### FR-5: Note, origin=changed

**Quoted line (45):** "`sweep ledger --add`, the job that runs Coordinator code, holds it for its whole read and write"

**What is wrong:** the issue analysis records two scheduled jobs running Coordinator code, `engine tick` and `sweep ledger --add`. "The job" suggests only one does.

**Consequence:** the page may carry that wording. The statements about how long each holds the lock match the code.

## Follow-up candidates

- FR-2: make the fetch always refresh the copy it compares against.
- FR-3: narrow the "one question" sentence on the interface page too.
- FR-4: say what `branch`, `behind`, `ahead`, `from` and `to` hold when the second branch read fails.
- FR-5: say "the ledger job that runs Coordinator code".

## Coverage

**Read:** the supplied diff, the whole candidate, the source and the revision log; `src/superclaude/cli/coord_standing/commands.py`; `src/superclaude/cli/sweep/ledger.py`; `src/superclaude/cli/engine/schedule.py`, plus the lock and module-loading functions in `state.py` and `registry.py`; `docs/developer-guide/coordinator-standing-interface.md` and its test; the `coordinator-standing` section of `docs/user-guide/cli-groups.md`; `.dev/issues/1368/analysis/analyze-coordinator-ensure.md`; the fetch setting of the main clone.

**Checked and consistent:** there are still six states and eleven reasons, and the exit codes agree; the lock order, the early release of the ledger lock and the three tests for it fit together; the fetch time-limit result agrees between the function, its test and both commands; the plan stays inside its limits (nothing calls the update, no merge commit, no default target, nothing runs on the real Coordinator checkout).

**Not checked:** nothing was run, including git and the tests. `probes.py`, `worker.py`, the other test files and the live schedule were not read.

verdict: FAIL

## Findings block

```findings-v1
{"id": "FR-1", "severity": "MAJOR", "blocking": true, "category": "data-loss", "anchor": "asserting the observed result (`updated` with the new file written, or `git-refused` with the file still missing)", "anchor2": "git refuses an update that would overwrite a modified, untracked or ignored file", "refs": [], "claim": "The new test passes when the update silently restores a file the user deleted and had not committed, which discards local work and makes the page's promise of a refusal false."}
{"id": "FR-2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "when the clone's fetch setting covers the target, the remote-tracking reference", "anchor2": "behind 0 gives `contains-target`", "refs": [], "claim": "In a clone whose fetch setting omits the target, the commands compare against an old copy of the target and can report it as already contained."}
{"id": "FR-3", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "The existing text of the page stays unchanged, except that the sentence", "refs": [], "claim": "The interface page keeps saying it answers one question for one project while gaining two commands that answer something else."}
{"id": "FR-4", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "it returns `updated` false with reason and `state` `wrong-branch` and runs no update", "refs": [], "claim": "The answer after the second branch read can say wrong-branch while its branch field still says Coordinator, with from and to undefined."}
{"id": "FR-5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`sweep ledger --add`, the job that runs Coordinator code, holds it for its whole read and write", "refs": [], "claim": "The wording suggests only one scheduled job runs Coordinator code when the issue analysis records two."}
```
