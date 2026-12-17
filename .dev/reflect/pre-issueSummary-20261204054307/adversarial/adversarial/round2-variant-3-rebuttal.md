### Variant 3 Advocate (opus alias, refactorer) — Round 2 rebuttal

## Responses to criticism

- **V1 and V2 say F1/C-005 depends on out-of-order runs (A-001).** I concede this. Plan line 110 stops the whole run when Task 6 is blocked. The missing `Depends on:` edge (plan line 128) only matters if tasks run out of order. I move it to Medium.
- **V1 says F9 asks for an exception the issue does not allow.** I concede the fix but not the finding. The issue states the gate with no exception (issue-body.md:33, :71). So the plan must not carve one out. Instead it should flag the clash with WORKER-CONTRACT.md:292, which says "a discarded experiment is removed without merging". Keeping happens at admit (issue-body.md:32). A child that was never admitted has no kept copy, so `--check` can never pass for it.
- **V2 says C-010 confuses skipping the merge with skipping the check.** I disagree, for the reason above: `--check` needs a copy, and a copy exists only after admit. The grade stays Medium (consumer-unknown).
- **V1 says F5's trigger case covers only one worker.** I hold the finding. 12 of 162 worktrees held workers from more than one Run (issue-body.md:54). The `under` fallback also collects every copy in the Coordinator checkout.
- **V2 says C-008 is not wording only.** I partly concede and raise it from Note to Medium (see below).
- **V2 says I understated QA-2 (X-003).** I already conceded this in Round 1.
- **V1 and V2 grade C-012 as Note.** I concede. Plan line 160 already says the live check runs "after Tasks 1 to 9".
- **C-006 label.** It was Missing in my card and Missing in V2's. Under the broken-plan rule it is Decision. The pin is confirmed at test_worker_contract.py:494.

## Grade settlements

| Point | Grade | Evidence |
|---|---|---|
| C-005 | Medium | Plan line 110 halts the whole run if Task 6 is blocked, so the missing edge at line 128 bites only if tasks run out of order. |
| C-008 | Medium | The sweep writes its report, the JSON pair, `latest.json` and the history trim (commands.py:7-11, 431-451). Task 8's checks (plan lines 132, 136) already allow exactly those files under `.dev/sweeps/`. So no acceptance check passes wrongly, and V1 is right on the checks. But plan line 20 repeats the issue's literal "writes no file" (issue-body.md:69), and no sweep run can meet that wording. V2 is right that the plan must disclose its reading. |
| C-009 | Blocking (Decision) | classify.py:361-365 returns finished on a guard-refused body before it looks at the contract at all. Plan line 124 names that branch only as an exception to "no finish from Orca without a contract". Plan line 118 never says whether the kept failed/blocked rule overrides it. The tests at line 120 have no guard-refused case. So Task 7 can pass while issue acceptance item :67 fails. I change my Round 1 grade. |
| C-010 | Medium (consumer-unknown) | WORKER-CONTRACT.md:292 lets a discarded child be removed with no admit, so it never gets a kept copy. Plan line 145 adds an unconditional `--check` gate. No test or check rests on this. |
| C-012 | Note | Plan line 160 states the order. Only the `Depends on:` field at line 158 is incomplete. |
| C-014 | Medium | report.py:179-180 takes the wait age from `contract.mtime`. A kept copy's mtime is the time it was kept (plan line 90), so the age is wrong, but no named check rests on it. |
| X-002 | Blocking (Decision) | Plan line 104 accepts a "worker_done" time, and the fixtures hold a worker-report time about 1 ms from `completedAt`. That would yield a slack that measures nothing, and Task 10's live check (line 160) relies on that slack. |
| X-003 | Blocking (Decision) | The issue skips the window check only when `dispatch_ended` is absent (issue-body.md:46). Plan line 104 also skips it when only the start time is missing, and no test at line 106 covers that case. |

**What plan line 20 should say for C-008:** "The sweep writes no file except its existing reports under `.dev/sweeps/` (the report, its JSON pair, `latest.json`, and the history trim). The new fallback writes nothing. Issue acceptance item 'The sweep writes no file' is read this way; flag the reading for the owner."

## Structural points

- **S-001 (verdict line):** Note. The verdict line is form only.
- **S-002 ("Drift" label on every plan finding):** Note. It is a wrong tag on true statements.
- **S-003 (extra sections):** Note. My correctness-gaps table and V2's adherence count change no grade.
- **S-004 (what goes in the grade cell):** Note. My `consumer-unknown` tag follows the rule. Putting scope text in the grade cell is layout only.

## Plan corrections for Blocking points

1. **C-001/X-002 (Task 6, line 104):** Measure the slack only from a recorded coordinator admit time, and state that a worker report's `completedAt` is not an admit time. The fixtures hold no admit time, so Task 6 stops blocked unless the owner gives a value. Make lines 104, 110 and the Task 6 acceptance line agree.
2. **X-003 (lines 104, 106, 109):** Skip the check only when `dispatch_ended` is absent. When only the start time is absent, enforce `kept_at <= dispatch_ended + KEPT_AT_SLACK`. Add a missing-start test and an acceptance line for it.
3. **C-009 (lines 118, 120, 124):** State that a kept `failed` or `blocked` copy is not finished even when the body is guard-refused. That means placing the kept-copy test before classify.py:361, or else recording the exception as an owner question. Add a guard-refused test with a kept `blocked` copy.
4. **C-002 (line 118):** Remove kept copies from the folder, path and `under` fallbacks, and compare `kept_dispatch` with `orca.dispatch` inside `_rule_finished`.
5. **C-003 (lines 90, 92):** Require the copy to load as a real mapping with a string `worker_status`, and add the malformed-copy and status-mismatch tests (issue-body.md:131).
6. **C-007 (lines 88, 95):** When a copy is accepted, do not add the `worktree removed: contract gone` row, and add that as an acceptance check.
7. **C-006/X-001 (lines 145-151):** Name the pinned phrase at test_worker_contract.py:494 and update that entry within Task 9.

## Updated assessment

The plan should still FAIL. I hold seven Blocking defects: C-001/X-002, X-003, C-002, C-003, C-006/X-001, C-007/X-004 and C-009. I moved C-005 down to Medium and C-012 down to Note. I moved C-008 up to Medium and C-009 up to Blocking.

Not re-checked this round: the fixtures and the probes.py line numbers.
