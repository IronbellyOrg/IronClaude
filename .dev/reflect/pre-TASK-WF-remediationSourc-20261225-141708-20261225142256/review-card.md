```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 34
citations_revalidated: 34
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Plan review before execution: fix for the second program name in both guards (issue 1853)

## In plain words

Background: This is a review of the work plan that closes a gap in two safety checks (the launch guard and the worktree guard). Both checks miss commands typed under the program name `orca-ide`. Two reviewers on different models read the plan against its requirements, their findings were debated and merged, and every cited line was re-read by a separate checker.
What each answer does: No answer needed. The plan fails this review with 2 blocking findings, both in the timing tests of Task 1. The planning step that called this review repairs them on a copy of the plan and has the repaired plan reviewed again.
Risks: If the plan were executed as it stands, its first task could never meet its own "must fail first" check, and its new speed test would pass without ever exercising the new code. The status is `partial` only because 1 of 34 citations was dropped by the checker; all six findings stand on their other citations.

## Verdict

FAIL. 2 blocking findings (M1, M2), 3 Medium findings (M3, M4, M5), 1 note (N1). Convergence of the debate: 1.00 (9 of 9 points agreed after round 2). Merge method: adversarial, base reviewer 1.

- Reviewed plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md`
- Requirements: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md`
- Merged review: `adversarial/merged-review.md` (same finding ids)
- Coverage: 10 of 10 labelled requirements map to a task (1.00); with the 48 inferred requirements, 48 of 58 map (0.83). The labelled set is sparse against the inferred set (`coverage_degraded: parsed-sparse`), which forced the two-reviewer pass.

Reviewer identity: reviewer 1 was pinned to and answered by `claude-sonnet-5-6`. Reviewer 2 was pinned to `claude-haiku-5-5`, but its transcript shows `gpt-6.1-sol` answered (the gateway alias `claude-gw-tier2`). The two reviewers are still two different models, so the diversity goal is met, but the pin was not honoured (`identity_mismatch_suspected: true`). The executor's model class is not known to the panel resolver, so no claim of verified independence is made. Helper replies were read from their transcripts on disk because the launch guard blocks helper messages in this session.

## Dropped citations

- M1 cited requirements line 54 (`source.md:54`). The checker found that line covers only `tests/hooks/test_launch_level_guard.py`, not the timing list. Dropped. M1 stands on plan lines 44, 50, 72 and `tests/hooks/test_launch_level_guard_worker.py:90-106`.

## Findings

### M1: Blocking (Decision). An acceptance line of Task 1 cannot be met

- **Location:** plan lines 44, 50 and 72
- **Mapped tasklist item:** Task 1
- **Spec section:** "Tests, written first", "Fail first" (`source.md:50-56`)
- **Evidence:** plan line 44 re-runs the timing list under the second name, line 50 puts those rows under "must fail today", and line 72 expects exit 0 today. All four timing rows start with `git push origin x; ` and the test asserts exit 2 (`tests/hooks/test_launch_level_guard_worker.py:90-106`), so they are refused today already.
- **Why blocking:** an acceptance check of the plan is wrong; the implementer cannot produce the required failing run.
- **Repair:** split the swapped rows into rows that newly fail and rows that already pass before and after. The swapped timing rows belong to the second group.

### M2: Blocking (Decision). The new timing row never times the new code

- **Location:** plan line 68 (and line 44 for the swapped rows)
- **Mapped tasklist item:** Task 1
- **Spec section:** one timing row with many second-name words under the same limit (`source.md:77`)
- **Evidence:** the launch guard refuses any command over 65,536 bytes and checks nothing else (`src/superclaude/hooks/scripts/launch-level-guard.sh:537-538`). The row at plan line 68 is 19 + 16 x 5,000 = 80,019 bytes. A slow new branch would still pass the test.
- **Why blocking:** the acceptance check passes without exercising the behaviour it is meant to prove.
- **Repair (together with M1):** every timing row meant to time the second name is under 65,536 bytes in the name form it uses. 3,000 repeats of the bare `status` row is 48,019 bytes; the path form fits at most 1,637 repeats. The timing rows are hand-sized new rows, not output of the name-swap helper. The existing rows under the first name keep their counts. If the timing rows are listed with the "stay refused" rows, the count "four other" in plan line 138 is corrected, or the timing rows keep their own group.

### M3: Medium. Task 2 does not require the path form of every blocked worktree command

- **Location:** plan lines 82-87 and 93-96
- **Mapped tasklist item:** Task 2
- **Spec section:** Acceptance (`source.md:104`); test list (`source.md:55`)
- **Evidence:** requirements line 104 asks for the bare and the path form of every refused list entry. The plan swaps the name in existing rows and adds one path example. Graded Medium because requirements line 55 controls what Task 2 writes and the plan matches it, and the Task 5 edit delivers the behaviour (the worktree guard compares the name after the path is stripped, `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:86`, `:141`, `:145`).
- **Repair:** Task 2 runs the swappable blocked rows in both forms, with distinct keys per form or a stated row count (the list is a dictionary keyed by row name, `tests/hooks/test_require_orca_worktree_agent.py:57`).

### M4: Medium. Task 6 lacks a dependency on Task 5

- **Location:** plan lines 162 and 170
- **Mapped tasklist item:** Task 6
- **Spec section:** n/a
- **Evidence:** Task 6 depends on Task 4 only, but its test run includes the worktree guard tests, which pass only after Task 5.
- **Repair:** add `Task 5` to the `Depends on:` line of Task 6.

### M5: Medium. Task 7 leaves stale lines in the technical reference

- **Location:** plan line 184
- **Mapped tasklist item:** Task 7
- **Spec section:** documents rows 1696 and 2044 (`source.md:45`)
- **Evidence:** lines 84, 1494, 1698, 2021 and 2033 of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` will still say the gap is open after the fix. Line 2033 goes only partly stale, because the third name (`orca-dev`) stays untested.
- **Repair:** fix those lines in Task 7 or record a follow-up.

### N1: Note. A second size limit is not timed under the second name

- **Location:** plan line 68
- **Evidence:** the send-or-ask check runs only at or under 8,192 bytes (`src/superclaude/hooks/scripts/launch-level-guard.sh:649`) and its own timing test (`tests/hooks/test_launch_level_guard_worker.py:81-87`) is not re-run under the second name. The requirements ask for one timing row only (`source.md:77`), so this is a follow-up candidate, not a plan defect.

## Checked and found sound

Checked by reading only; nothing was run, so run-time behaviour is unverified.

- The script, hook registration and test pin lines the plan names are right.
- The launch guard change only adds refusals.
- The worktree guard change loses no refusal the reviewers could trace.
- The new "version 6 is stale" test fails before the constant moves.

## Follow-up candidates

- M3, M4, M5 (Medium): repaired in the one Medium pass of the planning step once no blocker is open.
- N1 (Note): timing of the 8,192-byte check under the second name.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | the fix may not make any command allowed that either guard refuses today. | source.md:17 | unmatched |
| INF-002 | Line 10: `# launch-level-guard-version: 6` becomes `# launch-level-guard-version: 7`. | source.md:23 | tasks [4] |
| INF-003 | Line 584: add `LL_PN=orca-ide` to the assignments on the line that sets `LL_SA=0`. | source.md:24 | tasks [4] |
| INF-004 | Do not use the name `LL_SI`: the script already uses it as a word index. | source.md:24 | unmatched |
| INF-005 | Line 600: the case label `orca)` becomes `orca \| orca-ide)`. | source.md:25 | tasks [4] |
| INF-006 | Line 628: becomes `'orchestration send' \| 'orchestration ask') LL_SA=1; [ "$b" = orca ] && LL_PN=orca ;;` with its comment kept. | source.md:26 | tasks [4] |
| INF-007 | Line 645: the literal word `orca` inside the pattern `LL_RE_CALL` becomes `${LL_PN}`. | source.md:27 | tasks [4] |
| INF-008 | No other line of the launch guard changes. The count of one sed and four tr stays. | source.md:28 | tasks [4] |
| INF-009 | Line 145: the condition becomes `b == "orca" \|\| b ~ /^\$/ \|\| (b == "orca-ide" && !isorca[o])`. The body in braces does not change. | source.md:32 | tasks [5] |
| INF-010 | The refusal text is pinned by a test and stays as it is (coordinator's decision for this issue). | source.md:33 | unmatched |
| INF-011 | must be byte-for-byte equal to the source files after the change. | source.md:37 | tasks [5] |
| INF-012 | `GUARD_VERSION_LINE` becomes the version 7 line. The pre-push hook version on the next line stays 6 | source.md:41 | tasks [6] |
| INF-013 | the pinned line becomes version 7. The loop of old stamps at line 4931 gains `"6"`. | source.md:42 | tasks [3] |
| INF-014 | The test names stay as they are, including `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` | source.md:42 | unmatched |
| INF-015 | one more case is added to the same list in which the installed guard reads version 6 and the claim is refused as stale with the reinstall hint. | source.md:43 | tasks [3] |
| INF-016 | Each sentence is updated to version 7 and says what version 7 adds (the name `orca-ide`). Sentences about the pre-push hook version stay. | source.md:44 | tasks [7] |
| INF-017 | are updated to say that `orca-ide` is now seen by both guards (issue 1853) and that `orca-dev` and `orca.cmd` are still not seen. | source.md:45 | tasks [7] |
| INF-018 | account for every hit: changed, or left with a stated reason. | source.md:46 | tasks [7] |
| INF-019 | the new tests are written and run before any script line changes, and the failing run is saved as evidence under the plan's artifacts folder. | source.md:50 | unmatched |
| INF-020 | the `orca-ide` form of every call that the existing lists refuse under `orca`, in three shapes | source.md:54 | tasks [1] |
| INF-021 | Prefer a name-swapped re-run of the existing refuse lists (a helper that replaces the program word) over hand-copied rows, and assert refusal wherever the `orca` row is refused. | source.md:54 | tasks [1] |
| INF-022 | In `tests/hooks/test_require_orca_worktree_agent.py`: `orca-ide worktree create --name x`, its path form, `sudo orca-ide worktree create --name x`, and a name-swapped re-run of the existing blocked list. | source.md:55 | tasks [2] |
| INF-023 | `orca-ide orchestration send --body "orca orchestration send"`. | source.md:60 | tasks [1] |
| INF-024 | `orca-ide orchestration send --body "orca orchestration send" --subject "orca-ide orchestration send"` | source.md:63 | tasks [1] |
| INF-025 | Two calls in one command, one under each name, in both orders | source.md:64 | tasks [1] |
| INF-026 | In the worktree guard: `orca worktree create() orca-ide status`. | source.md:65 | tasks [2] |
| INF-027 | `orca-ide orchestration send --from term_1 --type heartbeat --subject alive` and the matching ask. | source.md:69 | tasks [1] |
| INF-028 | `orca orchestration send --from term_1 --type heartbeat --subject alive --body "use orca-ide orchestration send"` and the same with `orca-ide` as the program word. | source.md:70 | tasks [1] |
| INF-029 | `orca orchestration send --body "orca orchestration send"` | source.md:71 | tasks [1] |
| INF-030 | `orca-ide status`, `orca-ide worktree create --name x --agent claude --prompt t`. | source.md:72 | tasks [2] |
| INF-031 | Lookalikes: `orca-idex agent launch`, `cat notes/orca-ide.md`, `orca-idex worktree create --name x`. | source.md:73 | tasks [1] |
| INF-032 | Not pinned either way, on purpose: commands with an empty `()` between two calls that are allowed today and stay allowed | source.md:75 | unmatched |
| INF-033 | Timing: one row in `tests/hooks/test_launch_level_guard_worker.py` with many `orca-ide` words, under the same time limit as the existing rows. | source.md:77 | tasks [1] |
| INF-034 | here it is turned around: the `orca` form is allowed and the `orca-ide` form is refused. Its rewrite of `BLOCK_MESSAGE` is dropped. | source.md:79 | tasks [1] |
| INF-035 | Never staged: anything under `.claude/` (it is generated by `make sync-dev`) and anything under `.dev/issues/`. | source.md:98 | tasks [7] |
| INF-036 | Both guards refuse the `orca-ide` form, bare and with a path, of every call they refuse under `orca` in the tests' lists; `orca-ide worktree create` without `--agent` is refused. | source.md:104 | tasks [1] |
| INF-037 | shows no command that was refused and is now allowed; the comparison output is saved under the plan's artifacts folder. | source.md:106 | unmatched |
| INF-038 | The new tests failed before the script change (saved output) and pass after it. | source.md:107 | tasks [1] |
| INF-039 | `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_require_orca_worktree_agent.py tests/skills/test_issue_orca_worktree.py` passes. | source.md:108 | tasks [6] |
| INF-040 | The claim-time check accepts an installed guard at version 7 and refuses one at version 6 with the reinstall hint. | source.md:110 | tasks [6] |
| INF-041 | `make sync-dev` was run after the source edits, and `make verify-sync`, `make lint` and `make test` pass. | source.md:111 | tasks [7] |
| INF-042 | A test that fails for a reason unrelated to this change is recorded with evidence that it fails the same way on the base commit. | source.md:111 | tasks [7] |
| INF-043 | The change is limited to the files listed under Files. | source.md:112 | tasks [7] |
| INF-044 | No new lint or type errors introduced. | source.md:113 | tasks [7] |
| INF-045 | The plan's log records, for the pull request text, the notice that after the merge every machine must run `superclaude install --force` before its next supervised launch. | source.md:115 | tasks [7] |
| INF-046 | The names `orca-dev` and `orca.cmd` and any name set in the environment variable `ORCA_CLI_COMMAND` stay unseen by both guards. | source.md:119 | unmatched |
| INF-047 | pipeline_hardening_verdict: blocked | source.md:155 | unmatched |
| INF-048 | waiver_status: none | source.md:156 | unmatched |

No inferred row was dropped by the checker.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 34` = 0.00

## Recommendations

### Recommendation R-001: Split the swapped rows of Task 1 and take the timing rows out of "must fail today"

- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md`
- **Change:** in Task 1 (lines 44-50 and 72), state two groups of swapped rows, "newly fail" and "already pass before and after", and put the swapped timing rows in the second.
- **Verifier:** re-read Task 1: no timing row is under "must fail today", and the fail-first acceptance line names only rows that exit 0 today.
- **Linked finding(s):** M1
- **Priority:** P0

### Recommendation R-002: Size every second-name timing row under 65,536 bytes

- **File:** the same plan file
- **Change:** replace the 5,000-repeat row of line 68 with hand-sized rows (bare form at most 4,094 repeats of the `status` row, for example 3,000; path form at most 1,637), keep the first-name rows unchanged, and correct the count in line 138 if the grouping changes.
- **Verifier:** compute 19 plus repeat count times the repeated string length for each new row; each result is under 65,536.
- **Linked finding(s):** M2
- **Priority:** P0

### Recommendation R-003: Repair the three Medium findings in the Medium pass

- **File:** the same plan file
- **Change:** Task 2 runs blocked rows in both name forms with distinct keys; Task 6 depends on Task 5; Task 7 covers lines 84, 1494, 1698, 2021 and 2033 or records a follow-up.
- **Verifier:** the final review of the repaired plan reports no Medium finding with these ids.
- **Linked finding(s):** M3, M4, M5
- **Priority:** P1

## Findings block

```findings-v2
{"id": "M1", "anchor": "- The swapped rows of the lists named above.", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Blocking (Decision): Task 1 requires swapped timing-list rows to exit 0 today, but each starts with 'git push origin x; ' and is already refused for a bound worker, so the fail-first acceptance line cannot be met.", "refs": ["REQ-1853007", "REQ-1853008"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md", "line_start": 44, "line_end": 50}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md", "line_start": 72, "line_end": 72}]}
{"id": "M2", "anchor": "+ \"orca-ide status \" * 5000", "severity": "CRITICAL", "blocking": true, "category": "other", "lens": "reflect-pre", "claim": "Blocking (Decision): The new timing row is 80019 bytes, over the guard's 65536 BIG cutoff, so the orca-ide word scan never runs and a slow branch still passes; most swapped timing rows are also over. Repair together with M1: every orca-ide timing row stays under 65536 bytes in the name form it uses (bare status row 3000 repeats; path form at most 1637).", "refs": ["REQ-1853007"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md", "line_start": 68, "line_end": 68}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md", "line_start": 44, "line_end": 44}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md", "line_start": 77, "line_end": 77}]}
{"id": "M3", "anchor": "- The swapped rows of `BLOCKED`.", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "lens": "reflect-pre", "claim": "Medium: Task 2 swaps existing worktree rows and adds one path example, but never requires every eligible blocked row in both bare and path forms. Its acceptance checks can pass without the coverage required by source line 104.", "refs": ["REQ-1853001", "REQ-1853007"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md", "line_start": 82, "line_end": 87}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md", "line_start": 93, "line_end": 96}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md", "line_start": 104, "line_end": 104}]}
{"id": "M4", "anchor": "Depends on: Task 4", "severity": "MAJOR", "blocking": false, "category": "contradiction", "lens": "reflect-pre", "claim": "Medium: Task 6 depends only on Task 4, but its acceptance runs the worktree guard tests, which pass only after Task 5.", "refs": ["REQ-1853008"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md", "line_start": 162, "line_end": 170}]}
{"id": "M5", "anchor": "(near lines 1696 and 2044)", "severity": "MAJOR", "blocking": false, "category": "contradiction", "lens": "reflect-pre", "claim": "Medium: Updating only rows 1696 and 2044 leaves the technical reference saying orca-ide still passes or is not fixed (lines 84, 1494, 1698); lines 2021 and 2033 go stale as well.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md", "line_start": 184, "line_end": 184}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md", "line_start": 45, "line_end": 45}]}
{"id": "N1", "anchor": "under the same limit as the existing rows.", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: The send-or-ask check runs only at or under 8192 bytes and its own timing test is not re-run under orca-ide. The requirements ask for one timing row only, so this is a follow-up candidate, not a plan defect.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md", "line_start": 68, "line_end": 68}]}
```
