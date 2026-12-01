review: 3 of 3

## Verdict

**PASS (with notes).** N1 is resolved. The edits add no new blocking finding: two Medium and two Note.

## Evidence block

Source: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261201-011127/artifacts/rereview-1/diff-w.txt. I read all 4 hunks.

BEFORE (baseline)
```
< slug: TASK-WF-ownerDecisionC-20261130-213517
< The executor runs no checksum command and does not work around the launch-level guard: the coordinator, which is not guard-bound, takes the before reading (before `/sc:implement` is sent) and the after reading (after the worker reports done) of the two owner files and records both in `./artifacts/t2-external-checksums.md` with a `date -u` timestamp each. Do not run `superclaude install` at any point of this plan; `make sync-dev` writes only inside the repository `.claude/` folder, not `~/.claude`.
< - `cmd_launch` (line 1739), `enforcement_preflight` (line 998) and `read_settings` (line 957) have no diff in this task, `git diff --name-only` for the whole change does not list `src/superclaude/skills/ccsession-tag/ccsession-orca`, and the coordinator's before and after readings in `./artifacts/t2-external-checksums.md` show identical `sha256sum` output for the two owner files, so a change to either makes the check fail.
< - `./artifacts/t2-external-checksums.md` holds the coordinator's before and after readings (Task 2) and they are identical, so no task of this plan changed either owner file; the executor runs no checksum command.
```

AFTER (candidate)
```
> slug: TASK-WF-ownerDecisionC-20261201-011127
> The executor runs no checksum command and does not work around the launch-level guard: the coordinator, which is not guard-bound, takes the before reading of the two owner files before `/sc:implement` is sent and records it in `./artifacts/t2-external-checksums.md` with a `date -u` timestamp; the coordinator takes the after reading after the worker reports done and records it in the same file, outside the plan's checks (N1). Do not run `superclaude install` at any point of this plan; `make sync-dev` writes only inside the repository `.claude/` folder, not `~/.claude`.
> - `cmd_launch` (line 1739), `enforcement_preflight` (line 998) and `read_settings` (line 957) have no diff in this task, `git diff --name-only` for the whole change lists neither `~/.claude/settings.json` nor `src/superclaude/skills/ccsession-tag/ccsession-orca`, and the before reading file `./artifacts/t2-external-checksums.md` exists; the executor checks only these two points, and the after reading and its comparison are the coordinator's, outside the plan's checks (N1).
> - `./artifacts/t2-external-checksums.md` exists (Task 2); the executor checks only that, and runs no checksum command. The after reading and the comparison are the coordinator's, taken after the worker reports done, outside the plan's checks (N1).
```

Role check, done by reading:
- **Candidate:** each AFTER line is in the candidate plan, at lines 6, 67, 73 and 167.
- **Baseline:** each BEFORE line is in the baseline plan at the same line numbers.
- The roles are not swapped.

## Prior blocker N1

**Resolved.** Line 73 (AFTER) now reads "the before reading file `./artifacts/t2-external-checksums.md` exists; the executor checks only these two points, and the after reading and its comparison are the coordinator's". Line 167 (AFTER) reads "`./artifacts/t2-external-checksums.md` exists (Task 2); the executor checks only that".

- **Readings in the right order:** line 67 has the coordinator write the before reading before `/sc:implement` is sent. That matches Constraint line 19, where the coordinator relays the owner's approval before `/sc:implement` runs. So the file exists before the executor reaches Task 2 or Task 7.
- **Checks can now pass:** no executor check depends on a reading taken after done. The existence check in Task 2 and Task 7 can be run, and it fails if the coordinator skipped the before reading.
- **Not regressed:** neither the executor nor the coordinator is asked to work around the guard, and the executor still runs no checksum command.

## New findings

### F1 (Medium): the new `~/.claude/settings.json` clause in the `git diff` check can never fail

- **Where:** line 73 says "`git diff --name-only` for the whole change lists neither `~/.claude/settings.json` nor ...".
- **Why it cannot work:** `git diff` lists only paths inside the repository. The home folder `~/.claude/` is outside this worktree, and git never prints a `~` path. The spec says the same thing in source.md line 30: "since `git diff --name-only` lists repository paths only".
- **Wrong outcome:** the executor can report this clause as checked even when `~/.claude/settings.json` was edited. The clause catches nothing it claims to catch.
- **Why Medium, not Blocking:** the plan does not rest on this clause. The real proof required by MF-02 is the coordinator's before and after readings, and lines 67 and 73 still record those.
- **Fix:** drop `~/.claude/settings.json` from the `git diff` clause, or say plainly that only the checksum readings cover it.

### F2 (Medium): the coordinator's comparison has no consequence if the readings differ

- **Where:** line 67 only says the coordinator "records it in the same file". Lines 73 and 167 say the comparison is "the coordinator's, outside the plan's checks". No line says what happens when the two readings differ, for example that the coordinator does not accept the work and reports it to the owner.
- **Conflict with Constraints:** line 20 still says "Task 2 proves this with a checksum taken before and after the change". Task 2 now hands that proof to a step outside the plan, with no stated way to fail.
- **Wrong outcome:** an owner file could change and the mismatch could be written down and then ignored. The MF-02 reading would exist, but nothing would act on it.
- **Why Medium, not Blocking:** MF-02 asks only that the change be observable, and it still is, because both readings are recorded. The spec names no gate.
- **Fix:** add one clause to line 67: "a mismatch means the coordinator does not accept the work and reports it to the owner".

### F3 (Note): line 73 lists three checks, then says "these two points"

Line 73 names three checks:
1. no diff in the three functions;
2. the `git diff --name-only` clause;
3. the before-reading file exists.

It then says "the executor checks only these two points". Read literally, the executor could skip the first check, the one that the three functions have no diff. That check protects the issue 949 overlap described in Constraint line 24. Saying "these three points" fixes it.

### F4 (Note): the after reading loses its timestamp

The baseline line 67 gave both readings "a `date -u` timestamp each". The candidate gives a timestamp only to the before reading. The after reading is just "record[ed] ... in the same file". Without a timestamp, the file cannot show that the after reading was taken after the worker reported done. MF-02 does not ask for timestamps, so nothing rests on this. Also, the "(N1)" tags in lines 67, 73 and 167 point to a review ID the executor has no context for. That is form only.

## Follow-up candidates

- **F1:** take `~/.claude/settings.json` out of the `git diff` clause on line 73.
- **F2:** add the coordinator's action on a mismatch to line 67, and reword Constraint line 20 so it says the coordinator's readings prove it rather than Task 2.
- **F3:** at line 73, change "these two points" to "these three points".
- **F4:** add "with a `date -u` timestamp" to the after reading on line 67, and drop the "(N1)" tags.

## What I covered

- **The diff:** read in full, with every hunk checked against the full candidate plan and against baseline lines 1-21, 66-73 and 163-169.
- **The prior card:** read in full. Only N1 was re-decided; N2 and N3 were not rechecked, as instructed.
- **The spec:** source.md MF-02 at line 30.
- **Agreement between the edited lines:** checked lines 67, 73 and 167 against each other, against Constraints lines 19-20 and against the rest of Task 7. They agree, apart from F2 (line 20) and F3.
- **Can each remaining executor check run and fail:** checked for every executor check in Task 2 (line 73) and Task 7 (line 167). All of them can, except the clause in F1.
- **Not checked:** how `/sc:implement` records an acceptance criterion that the plan marks as outside its checks. I ran nothing.

## Findings block

```findings-v1
{"id": "F1", "severity": "Medium", "blocking": false, "category": "vacuous-check", "anchor": "`git diff --name-only` for the whole change lists neither `~/.claude/settings.json` nor", "refs": ["TASK-WF-ownerDecisionC-20261201-011127.md:73", "source.md:30"], "claim": "git diff --name-only lists only repository paths, so the clause that it does not list ~/.claude/settings.json can never fail and catches no edit to the owner file."}
{"id": "F2", "severity": "Medium", "blocking": false, "category": "missing-consequence", "anchor": "the after reading and its comparison are the coordinator's, outside the plan's checks (N1)", "refs": ["TASK-WF-ownerDecisionC-20261201-011127.md:20", "TASK-WF-ownerDecisionC-20261201-011127.md:67", "TASK-WF-ownerDecisionC-20261201-011127.md:73", "TASK-WF-ownerDecisionC-20261201-011127.md:167"], "claim": "No line says what the coordinator does when the before and after readings differ, and Constraint line 20 still says Task 2 proves the owner files are unchanged, so a mismatch can be recorded and ignored."}
{"id": "F3", "severity": "Note", "blocking": false, "category": "contradiction", "anchor": "the executor checks only these two points", "refs": ["TASK-WF-ownerDecisionC-20261201-011127.md:73", "TASK-WF-ownerDecisionC-20261201-011127.md:24"], "claim": "Line 73 lists three executor checks and then says two, which can be read as dropping the no-diff check on cmd_launch, enforcement_preflight and read_settings."}
{"id": "F4", "severity": "Note", "blocking": false, "category": "other", "anchor": "the coordinator takes the after reading after the worker reports done and records it in the same file", "refs": ["TASK-WF-ownerDecisionC-20261201-011127.md:67"], "claim": "The after reading lost its date -u timestamp, so the file cannot show it was taken after done; the (N1) tags point to a review ID the executor cannot see."}
{"prior": "N1", "status": "resolved"}
```

I did not check how `/sc:implement` handles a criterion marked as outside the plan's checks, and I ran nothing. Neither Medium finding blocks, but F2 means a changed owner file would be noticed and not acted on until the plan says what the coordinator does on a mismatch.
