review: 2 of 3

# Pre-execution review 2 of 3: TASK-WF-issueSummary-20261201-072658 (re-review of the cycle-1 repair)

Reviewer: reflect-reviewer on the opus slot (self-report: claude-gw-tier1a[1m]; unverified). Saved by the coordinator; the evidence block (the `diff -w` of the archived plan against the placed plan) is not repeated here, see `artifacts/plan.diff` of the placed package. Baseline: `.dev/tasks/archive/TASK-WF-issueSummary-20261201-052035/`. Candidate: `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-072658/`.

**Verdict: FAIL.** One new Blocking finding (F1) leaves prior blocker B1 open, and a second (F2) leaves B2 open in its fallback path. B3 is resolved. There are also three Medium findings and one Note.

## Prior blocking findings, re-checked

| Prior | Status | Why |
|---|---|---|
| B1 | **open** | Two parts are fixed: Task 2 now waits for the owner's confirmation (candidate:40), and Task 1's acceptance now accepts a confirmed-decision line (candidate:34). But the "wording not retained" branch (candidate:42) conflicts with Task 6's unchanged `Depends on: Task 2, Task 5` (candidate:87). When the wording is not retained, Task 2 never starts or finishes, so Task 6 can never start, even though the branch says Task 6 runs without the group-size column. See F1. |
| B2 | **open** (fallback path only) | For the original Run the defect is gone. The command passes `--run run_93bfa00cae2b`, `--run` exists (commands.py:224-227), and the `read` check uses the source name that probes.py:1338 really writes. The new fallback, "the owner may name another Run", has the same defect as before: the command and the check are both fixed to the original id, so the plan cannot measure the Run it allows. See F2. |
| B3 | **resolved** | Bullet 2 now applies only when a live sweep ran (candidate:93), so a correctly blocked file can pass. It agrees with bullet 1's `or a single blocked: line` (candidate:92) and with the B2 check's blocked outcome (candidate:89). A side effect of the added sentence is recorded as F3 (Medium). |

## New findings

| ID | Grade | Finding | Evidence |
|---|---|---|---|
| F1 | **Blocking (Decision).** Affects starting Task 6 when the wording is not retained. | The branch at candidate:42 says Tasks 3 and 4 are skipped and Task 6 "omits the group-size column", so Task 6 is meant to run. But Task 6 still says `Depends on: Task 2, Task 5` (candidate:87). Task 2 needs the owner's confirmation (candidate:40), so in this branch Task 2 never finishes. The branch also never says Task 2 is skipped or that Task 6 no longer depends on it. An executor that follows `Depends on:` lines never starts Task 6. The live before/after comparison, which Task 1 assigns to Task 6 as a Done-when item (candidate:30), is then never done, or the executor has to break the dependency line. **Fix:** say that Task 2 is skipped in the branch, and change Task 6's line to depend on Task 5 and on Task 2 only when the wording is retained. | candidate:30, :40, :42, :87 |
| F2 | **Blocking (Decision)**, lower end; a broken plan check. Affects the owner-named Run path in Task 6. | Candidate:89 allows "another Run" named by the owner. But the command is fixed to `--run run_93bfa00cae2b`, and the gate requires the `sources` entry named `orca worker-list run_93bfa00cae2b` to read `read`. A sweep of any other Run writes `orca worker-list <other>` (probes.py:1338), so the entry the gate names does not exist and the gate always gives `blocked:`. The path the plan allows can never produce a comparison. **Fix:** use `--run <id>` and `orca worker-list <id>`, where `<id>` is the original or the owner-named Run. | candidate:89; probes.py:1338, :1346 |
| F3 | Medium | The new sentence "A file holding only the `blocked:` line satisfies this list" (candidate:93) can be read as covering the whole acceptance list, including bullet 3 (candidate:94: no file written outside the package, no worktree or terminal closed). The B2 gate can produce a blocked-only file after a live sweep has already run. On that reading, the only check that the live run stayed read-only would be waived exactly when a run happened. The more natural reading limits the sentence to bullet 2's own items, which is why this is Medium. **Fix:** say "satisfies this bullet". | candidate:89, :93, :94 |
| F4 | Medium | The gate checks only the first-page entry `orca worker-list {run}`. Later pages are recorded under separate names (`... page N`, `... rows`, probes.py:1251, :1292-1303). A Run whose list is read only in part passes the gate, and its counts are lower bounds that get tabled against a full baseline. This is close to the prior M9, but the cause is the new gate text, so it is listed separately. | candidate:89; probes.py:1251, :1285, :1292-1304 |
| F5 | Medium | When the wording is not retained, two things are left unsaid. First, nothing says what happens if the owner picks the ninth-class alternative. Constraints line 21 forbids changing `CLASSES`, so that choice would need a new plan, and the plan does not say so. Second, the Goal (candidate:15) still promises the separate group in that branch. | candidate:15, :21, :34, :42 |
| N1 | Note | Task 1's acceptance (candidate:34) reopens Task 1 after it is finished, to add the confirmed line once the owner answers. The plan works as written, but it does not say who re-checks Task 1. | candidate:34 |

Follow-up candidates (do not block): F3, F4, F5, N1.

## What the reviewer covered

All seven changed hunks; B1 to B3 checked against the `Depends on:` lines of Tasks 2, 3, 4 and 6, Task 1's acceptance, and Task 6's acceptance bullets 1 to 3; the code behind the new `--run` command and the `sources`/`coverage` gate (commands.py, report.py `to_json`, probes.py worker-list naming). Not re-opened: M1 to M9 and N1 to N10 of the prior report. No tests or commands were run; whether Orca still lists `run_93bfa00cae2b` was not confirmed.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "if the owner does not confirm the separate group, Tasks 3 and 4 are skipped and Task 6 omits the group-size column", "claim": "In the not-retained branch Task 2 never completes, so Task 6, still `Depends on: Task 2, Task 5`, can never start and the live comparison is never done, contradicting the branch that says Task 6 runs without the group-size column."}
{"id": "F2", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "the JSON `sources` entry named `orca worker-list run_93bfa00cae2b` must have `coverage` equal to `read`", "claim": "The command and the coverage gate are fixed to run_93bfa00cae2b, so an owner-named other Run, which the plan allows, either is never swept or always fails the gate and ends blocked."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "A file holding only the `blocked:` line satisfies this list (B3).", "claim": "Read as covering the whole list, the sentence waives bullet 3's no-write and no-worktree-closed check after a live sweep that ended blocked."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "must have `coverage` equal to `read`, else write the `blocked:` outcome (B2)", "claim": "The gate checks only the first-page worker-list entry, so a partly read worker list passes and lower-bound counts are tabled against a full baseline."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "Wording not retained (B1): if the owner does not confirm the separate group", "claim": "The branch does not say that a ninth-class answer needs a new plan, and leaves the Goal promising a group that will not be built."}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Task 1 records the confirmed decision in this same file (B1).", "claim": "Task 1 is reopened after it finishes and no one is named to re-check its acceptance."}
{"prior": "B1", "status": "open"}
{"prior": "B2", "status": "open"}
{"prior": "B3", "status": "resolved"}
```

reviewer_model_self_report: claude-gw-tier1a[1m]
