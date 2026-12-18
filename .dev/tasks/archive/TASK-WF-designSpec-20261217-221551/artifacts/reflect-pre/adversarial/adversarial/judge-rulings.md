# Judge Rulings: reflect Tier 2 cards on plan TASK-WF-designSpec-20261217-221551

## Basis

- Subject: plan `/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/TASK-WF-designSpec-20261217-221551.md` ("plan") and spec `source.md` in the same folder ("spec"). Launch prompt: `/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/issues/1298/launch-prompt.md`.
- Inputs: the two cards (`../../panel/cards/reviewer-1.md`, `reviewer-2.md`), every debate file in this folder, and `debate-transcript.md`. The judge re-read the plan, spec and launch-prompt lines cited below in this run, ran `git status --short` and checked that `tests/sweep/test_report.py` and `tests/sweep/test_probes_allowlist.py` exist.
- Grading rule, applied by consequence: blocking only if correcting the text would change a named decision, required behaviour, acceptance check or quoted number the plan rests on (Decision), a required deliverable or step is absent in substance (Missing), or following the text would lose or expose data or act outside the declared scope (Safety). A reviewer's label is information, not the grade. The size of a fix does not decide whether it blocks.
- Merged groups: **M1** = R1-F1 + R2-F1 (unstable log-hash proof); **M2** = R1-F4 + R2-F4 + R1-F8 (commit boundaries, hook last and alone); **M3** = R1-F5 + R2-F5 (helper-sentence reference).

## Rulings

| Finding | Ruling (keep / drop / merge into X) | Final severity (CRITICAL/MAJOR/MINOR) | Blocking (true/false) | Blocking basis (Decision / Missing / Safety / none) | Reason with evidence |
|---|---|---|---|---|---|
| R1-F1 | keep (primary of M1) | CRITICAL | true | Decision | Task 1 freezes the 50 most recently modified large logs (plan 34), so logs still being written are in the set by construction; Variant 1 measured this session's own 13,993,883-byte log written mid-debate and 9 large logs written within 5 minutes. Task 2's criterion "the SHA-256 of every selected log is unchanged after the run" (plan 51) has no condition, so Task 2 fails its own check and Tasks 3, 4, 22, 23, 27, 29 and 30 (all downstream by "Depends on") cannot proceed; Task 4 then reports the proof blocked (plan 69, 74). Correcting it changes acceptance checks in Tasks 1, 2 and 4. Graded CRITICAL, with Variant 1 and against Variant 2's MAJOR: following the text stalls the plan's critical path at its second task with high likelihood on this machine, not merely in a rare case. Variant 2's point that this is a risk, not an observed failed run, is correct and lowers nothing that matters to the blocking flag. INV-001 and INV-003/INV-005 widen the repair (see Repairs). |
| R1-F2 | keep | MINOR | false | none | Task 20 says "add a report test" with no file (plan 259) and its criterion runs `tests/sweep/test_report.py` (plan 262), which exists but is not on the 35-path list (plan 363-397); Task 23 says "Add the tests of design section 3.2" with no file (plan 293). Allowed files (`tests/sweep/test_cli_contract.py`, `tests/sweep/test_asks.py`) can hold the tests, and running an existing file does not change it, so no acceptance check or decision changes; the risk is an executor writing to an unlisted file. Downgraded from MAJOR; both advocates' final positions agree. |
| R1-F3 | drop | MINOR | false | none | Task 9 keeps a machine-readable header first with `## In plain words` as the first prose section after it (plan 127), and Task 12 requires every existing reader test to pass (plan 165), which includes the pinned lines 8-10 check in `tests/skills/test_issue_estimate_claim_wiring.py:213-229`. Following the plan cannot leave the bad placement in place. Both advocates agree to drop. |
| R1-F4 | keep (primary of M2) | MAJOR | true | Missing | Spec 343 requires the hook "last and alone so it can be reverted with one `git revert`" and spec 317 says "One pull request, four commits"; the plan repeats the promise (Goal, plan 15; Phase 8 title, plan 299) but no task or check carries it. The plan cannot commit (launch prompt 19), and the only committing step (launch prompt 26) is a generic "Commit with `git commit`" with no slice list. A required deliverable absent in substance. Both advocates' final positions agree. INV-009, INV-011, INV-013, INV-014, INV-015 and INV-017 widen the repair. |
| R1-F5 | keep (primary of M3) | MINOR | false | none | Task 8 attributes the helper sentence to Task 9 (plan 114) but Task 10 writes it (plan 140); Task 8's green-run criterion names Tasks 9, 12, 13 only (plan 121) and Task 28's "Depends on" omits Task 10 (plan 347). The final gate depends on Task 10 (plan 359) and Task 10's own criterion runs the test (plan 145), so no decision or final check changes. |
| R1-F6 | drop | MINOR | false | none | Unverified (card calibration 0.35). Spec 304 restricts starting another Claude session and touching hooks or settings for the probe; Task 24's tests run in a temporary `HOME`. No refusal trace or matching guard rule was shown. Both advocates agree to drop. |
| R1-F7 | drop | MINOR | false | none | Spec 285-288 require reading the 50 most recent logs across all projects; plan 24 and spec DR-5 (spec 359) keep outputs in unstaged working files, with counts, short quotes and a secret scan (plan 58, 63). Not a deviation and not acting outside scope; privacy context only. Both advocates agree to drop. |
| R1-F8 | merge into R1-F4 | MAJOR (as part of M2) | true (as part of M2) | Missing (as part of M2) | Its stated ground is wrong: spec 345 orders slice 0 before both the constants and B's fixture, not the constants before the fixture. Its sound part (Task 27 edits `ask_format.py`, a slice A file, and possibly `tests/hooks/test_ask_format_check.py`, a slice C file, after Task 24; plan 337-339) is a reason the M2 repair must assign paths and hunks to commits explicitly. Not a separate finding. |
| R2-F1 | merge into R1-F1 | CRITICAL (as part of M1) | true (as part of M1) | Decision (as part of M1) | Same defect as R1-F1. Its wording "the coverage proof freezes names and hashes but rereads live originals ... no stable-byte snapshot is defined" is the better statement of the repair and is used in M1. |
| R2-F4 | merge into R1-F4 | MAJOR (as part of M2) | true (as part of M2) | Missing (as part of M2) | Same defect as R1-F4; Variant 2 graded it blocking from the start, which the judge upholds. |
| R2-F5 | merge into R1-F5 | MINOR (as part of M3) | false | none | Same defect as R1-F5; its note that the final gate depends on Task 10 is correct (plan 359). |
| R2-F8 | drop | MINOR | false | none | It cites the reflect run's own matrix (`coverage-matrix.json`, marked `parsed-sparse`) and `inferred-rows.json`, not the plan. Every contract it calls omitted has plan tasks (coverage proof Tasks 1-4; parsing and checks Tasks 5-6; command Task 7; prose Tasks 9-14; detection Tasks 17-19; report, store and relay Tasks 20-21; hook Tasks 24-26). Correcting the matrix changes no plan decision, check or number. Variant 2 conceded. Kept only as a note for the reflect instrument: INF-003 should map to Task 21, INF-006 to Task 6; INF-013 (spec 248, the hook never calls the model, Orca or the network and never edits a file) has no test in Task 24, a note-level plan gap. |
| R2-F9 | keep | MAJOR | true | Decision | Disputed; ruled with Variant 2 against Variant 1. See "Disputed finding R2-F9". |
| R2-F10 | keep | MINOR | false | none | Task 30 only writes `pr-body.md` (plan 410-417) but says "Covers: REQ-1298004" (plan 412). The submission, the owner's go and the URL check are owned outside the plan: launch prompt 21 ("The owner asked for the commit and push by passing `--submit`. This replaces the no-commit ... rule ... for the following steps only") and 29 (`/sc:pr-submit --monitor 3`), and the plan phase must not commit or submit (launch prompt 19). Adding a submission task would act outside the declared scope, so the defect is only the coverage overclaim. Downgraded from blocking (Missing); both advocates' final positions agree. |

## Disputed finding R2-F9

**Ruling: keep, MAJOR, blocking (Decision).** The two advocates did not agree on it (Variant 1: MAJOR, not blocking; Variant 2: MAJOR, blocking). The judge rules with Variant 2. Confidence 75%.

Evidence read in this run:

1. Task 29's criterion says: "every changed path is in the list above or is the task package" (plan 403). The Constraints add: "a path outside that list fails the gate" (plan 28). Neither has an exception.
2. The listing commands are `git status --short` and `git diff --name-only` (plan 361). `git status --short` lists untracked paths. Right now it lists `?? .dev/issues/1298/` and `?? .dev/brainstorms/20261217-plain-language-ask-format/` as well as the task package.
3. Tasks 1-4 must create working files under `.dev/issues/1298/coverage/` (plan 24, 34, 47, 58, 69). Those files are not on the list and are not the task package. Task 27 (plan 339) and Task 30 (plan 410) read `summary.md`, and Task 30 runs after Task 29 (plan 408). So deleting the files to pass the gate is not a valid workaround.
4. The brainstorm folder is the design's own source (spec line 7). The plan never creates it and never mentions it, yet it also fails the literal check (INV-016).
5. Plan 404 ("with any difference explained") is a separate bullet that tells the executor to save the comparison. It does not waive the condition in 403, and `/sc:implement` checks every acceptance bullet on its own.

Why Variant 1's grounds do not hold:

- "The plan gives its own way out" depends on reading 404 as a waiver. The text does not say that.
- "The second half expects the files to exist unstaged" shows the author's intent. It does not make the first half true.
- "Wording fix only" fails the rule: the correction changes an acceptance check, and the size of a fix does not decide whether it blocks.

Limits on the ruling:

- No data is exposed. The staging ban in plan 403 is present and correct, and nothing in this finding shows private files being staged. So the basis is Decision, not Safety.
- Variant 2's sub-claim that the plan lacks a `git diff --cached --name-only` listing (spec 396) is not blocking by itself. During the plan phase nothing is staged except `.dev/tasks` (launch prompt 19). The staged check only means something after the submit step stages files (launch prompt 26). INV-018 records this as ADDRESSED. The repair still names the cached listing so that REQ-1298003's exact command is carried.

## Invariants and their effect on the rulings

| Invariant | Severity | Changes a ruling? | Effect |
|---|---|---|---|
| INV-001 | HIGH | No | M1 is already blocking. Adds a required repair line: Task 1's rerun criterion, "twice on an unchanged `~/.claude/projects/`" (plan 41), can never be arranged on a machine with live sessions, and the "listing shows no file written by the script" checks (plan 41, 52) cannot be attributed. Both must be rewritten along with Tasks 2 and 4. If they are not, the M1 repair is incomplete and M1 stays blocking. |
| INV-003 | MEDIUM | No | Folded into M1: hashing a frozen prefix is a recorded clarification of spec 288 ("The SHA-256 of every selected log is recomputed after the review"), not a silent reinterpretation. It must be written in a plan artifact and stated in the pull request body so a post-execution audit sees a necessary deviation with its reason. |
| INV-005 | MEDIUM | No | Folded into M1: the boundary must also bind the readers, who read 80-line pieces of the original log (plan 58), and the settlement, so labels are defined as of the frozen boundary (INV-004 already treats this as part of the repair). |
| INV-011 | MEDIUM | No | Folded into M2: `tests/asks/test_asks.py` is edited by Task 7 (slice A, plan 102) and Task 21 (slice B, plan 269). The commit plan must split it by hunk or say which commit carries which test cases. |
| INV-013 | MEDIUM | No | Folded into M2. It strengthens the Missing basis: the committer follows launch prompt step 4 (line 26), so a hand-off sentence buried in a task is not enough. The repair must put the commit map in an artifact the submit step is told to read, named in the plan's last task and in the result the coordinator reads. |
| INV-014 | MEDIUM | No | Folded into M2: the repair must carry a check that can be run after committing (the last commit's file list equals the hook path set). A declaration alone does not deliver the requirement. |
| INV-015 | MEDIUM | No | Folded into M2: `/sc:pr-submit --monitor 3` pushes review fixes without asking (`/home/coder/workspaces/worktrees/IronClaude/issue-1298/CLAUDE.md`), and force-push is banned (launch prompt 28). A later fix to a hook file therefore lands after the hook commit. The commit plan must define the revert set by path (`git log --format=%H -- <hook paths>`) and say that a review fix to a hook file goes in its own commit touching only hook paths. |
| INV-016 | MEDIUM | No (supports the R2-F9 ruling) | Folded into R2-F9: the exception cannot name only `.dev/issues/1298/` and the task package, because the untracked `.dev/brainstorms/20261217-plain-language-ask-format/` also fails the literal check. |
| INV-012 | LOW (ADDRESSED in the probe; the only row in INV-011 to INV-016 that is not MEDIUM) | No | Covered by M2's path-based cut. |
| INV-009 | MEDIUM | No | Folded into M2: the commit count is three code commits (A, B, C) plus a decision on where the constants freeze lands (spec 302 says "in one commit after slice 0 reports"), stated explicitly. The repair must not invent a coverage-data commit (spec 343: slice 0 "nothing committed"), and the freeze commit must not contain hook paths, so the hook commit stays alone. |
| INV-007, INV-008, INV-010, INV-017 | LOW | No | INV-010 is folded into the R1-F2 repair (prefer an allowed file over growing the list). INV-017 is folded into M2 (commit messages avoid the banned words; `.dev/tasks` goes in a non-hook commit). INV-007 (zero denominators in Task 4) and INV-008 (source of the short-session and helper examples, plan 282) are noted for the plan reviser and decide no finding. |

## Repairs for merged and kept findings

- **M1 (R1-F1 + R2-F1), Repair:**
  - **Change, in the plan's Tasks 1-4 (lines 34, 41, 47, 51-52, 58, 69, 74):**
    - Task 1 records a frozen boundary per log in `selection.tsv`: the byte length cut back to the last newline, plus the line count. It hashes only those bytes.
    - Tasks 2 and 3 (extractor, readers in 80-line pieces, settlement) read only within the boundary. Labels are defined as of the boundary.
    - Tasks 2 and 4 recompute the prefix hash.
    - Task 1's rerun check is replaced with a check that rerunning against the recorded `selection.tsv` reproduces the same prefix hashes (INV-001).
    - The "listing shows no file written" checks are replaced with a check that the scripts open logs in read mode only and write only under `.dev/issues/1298/coverage/` (INV-001).
    - Add a check that every settled label cites a record inside the boundary (INV-005).
    - Record in a plan artifact, and in the Task 30 body, that spec 288's hash is read as a hash of the frozen prefix (INV-003).
  - **How to verify:** no Task 1-4 criterion depends on an unchanged `~/.claude/projects/` or on a whole-file hash of a log that may still be growing. A rerun of Task 1's script while another session writes a selected log still meets every criterion.
- **M2 (R1-F4 + R2-F4 + R1-F8), Repair:**
  - **Change, in the plan's Task 29 or Task 30 (plan 359-417):** add an artifact `./artifacts/commit-plan.md` that assigns every allowed path, and `.dev/tasks`, to exactly one commit. It must:
    - state the commit count explicitly: three code commits A, B, C, plus the stated placement of the constants freeze, with no coverage-data commit (INV-009);
    - split `tests/asks/test_asks.py` by hunk between A and B (INV-011);
    - make the last commit exactly `src/superclaude/hooks/scripts/ask-format-check.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/hooks/test_ask_format_check.py` and `tests/hooks/test_ask_format_check_registration.py`, with Task 27's edit to a hook test going into that commit (R1-F8);
    - give the after-commit check `git show --name-only --format= HEAD`, which must list exactly that set (INV-014);
    - define the revert set as `git log --format=%H -- <hook paths>` and require any review fix to a hook file to be its own hook-only commit (INV-015);
    - keep the commit messages free of the banned words (INV-017).
  - Task 30's criteria require the artifact. The plan's last step names it as the file the submit step must follow, because launch prompt step 4 is generic (INV-013).
  - **How to verify:** the artifact exists, partitions all 35 or 36 allowed paths plus `.dev/tasks` with no path in two commits except the named hunk split, and gives the hook-only check command.
- **M3 (R1-F5 + R2-F5), Repair:** in plan line 114 change "the helper sentence of Task 9" to "of Task 10"; in line 121 add Task 10 to the tasks after which the file runs green; in line 347 add Task 10 to Task 28's "Depends on". **How to verify:** grep the plan for "Task 9" near "helper sentence" and find none, and Task 28's dependency line lists Task 10.
- **R2-F9 (kept, not merged), Repair:** in plan line 403, replace "every changed path is in the list above or is the task package" with: "every changed or untracked path is in the list above, is the task package, or lies under `.dev/issues/` or `.dev/brainstorms/` (working files that are never staged, INV-016)". Add `git diff --cached --name-only` to the commands in plan line 361. Add a sentence that the submit step reruns that listing after staging and checks it against the list plus `.dev/tasks`. **How to verify:** with the current `git status --short` (three untracked entries) and the coverage working files present, the reworded criterion can pass, and the staging ban is unchanged.
- **R1-F2 (kept, MINOR), Repair:** in plan line 259 name `tests/sweep/test_cli_contract.py` as the home of the report test, and in plan line 293 name `tests/sweep/test_asks.py` for the section 3.2 tests. Prefer this to growing the list, which would change the count of 35 printed in plan 361 and spec DV-3 (INV-010). **How to verify:** every test file that Tasks 20 and 23 tell the executor to edit is on the plan 363-397 list.
- **R2-F10 (kept, MINOR), Repair:** in plan line 412 change "Covers: REQ-1298004" to say it covers the body text only, and add one sentence: "the plan stops here; the submit step runs `/sc:pr-submit --monitor 3` after the owner's go, and it checks the URL". **How to verify:** no task claims to perform the submission, and the hand-off sentence is present.

## Verdict

Where the judge ruled against the advocates:

- **R1-F1 severity:** graded CRITICAL against Variant 2's final MAJOR. This was not a consensus, so it is not a ruling against both.
- **R2-F9:** ruled blocking against Variant 1's final position. This was not a consensus either.
- No ruling goes against a point on which both advocates agreed.

Blocking set: R1-F1 (merged with R2-F1; Decision), R1-F4 (merged with R2-F4 and R1-F8; Missing), R2-F9 (Decision). Overall verdict: FAIL.
