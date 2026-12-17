### Variant 1 Advocate (sonnet alias, analyzer) — Round 2 rebuttal

## Responses to criticism

- **V2 and V3: the "upper bound is a plan invention" claim in F1 is too strong.** I concede it. `.dev/issues/954/issue-body.md:46` requires the window, and `:56` says the slack is unmeasured. The defect is the evidence rule, not the bound.
- **V2: X-002 is only a Note because stopping for evidence is allowed.** I concede that my "never reached" wording is too strong. Plan line 104 allows a "worker_done or admit time". The fixtures hold a worker-report `completedAt` of `19:39:59.732Z` (`captured-task-list.json:38`) next to the dispatch `completedAt` of `.733Z` (`captured-worker-show-3.json:27`). An executor can read that as a "worker_done time" and set a roughly 1 ms slack. That slack measures worker-report to dispatch-complete, not admit delay, so a real copy would be refused. The stop-blocked branch is therefore not guaranteed. I keep Blocking.
- **V3: V1 wrongly cleared Task 9 (X-001).** I concede. `tests/skills/test_worker_contract.py:494` pins the merge-then-remove phrase, and Task 9's own pytest check (plan line 151) would fail.
- **V3: V1 missed the gone-row (C-007/X-004) and the dependency gaps.** I concede both. My "source rows sound" note was too broad.
- **V1 missed C-003 and the missing-start branch (X-003).** I concede both. The V2 evidence at `probes.py:824-865` stands.
- **V2: V1's F1 cites `show-3.json:8`.** It points at a taskId line. That is a slip in form only.

## Grade settlements

| Point | Grade | Evidence |
|---|---|---|
| C-005 | Medium | Task 8 (plan 128) lists only Task 7, yet its test needs Task 6's skip text. Plan line 110 says the whole plan stops if Task 6 is blocked, so only an out-of-order run is hurt. |
| C-008 | Medium | `commands.py:431-451` writes the report, the JSON pair, `latest.json` and the trim. The docstring (`commands.py:7-11`) lists `_publish` as a writer. So issue line 69 and plan line 20 ("writes no file") are literally false. Task 8's checks (plan 132, 136) already carve out `.dev/sweeps/`, so no acceptance check passes wrongly. |
| C-009 | Medium | `classify.py:361-365` finishes a row on the guard-refused body with no contract. Plan line 124 names that exception itself. Line 118 and the issue's "never finished" are unqualified, but no check rests on the gap. |
| C-010 | Medium (consumer-unknown) | `WORKER-CONTRACT.md:292` says a discarded experiment is removed without merging. The plan's fixed order (line 145) merges first. The issue (`issue-body.md:33`) allows no exception, and no pinned test was found. |
| C-012 | Note | Task 10's `Depends on:` omits Tasks 4 and 8 (plan 158). Plan line 160 says "after Tasks 1 to 9", so the order is stated and only the field is incomplete. |
| C-014 | Medium | `report.py:177-187` takes blocked wait age from `contract.mtime`. A kept copy's mtime is the keep time. The wrong age is real, but no named check rests on it. I raise this from Note. |
| X-002 | Blocking (Decision) | Task 6's evidence rule can yield a worker-report gap for the `KEPT_AT_SLACK` value, and Task 10's slack check rests on that value. |
| X-003 | Blocking (Decision) | The spec (`issue-body.md:46`) skips the check only when `dispatch_ended` is absent. Plan line 104 skips when either time is absent, so a wrong implementation passes the plan's tests (line 106), because none covers a missing start. |

C-001 is the same defect as X-002, so I hold it at Blocking (Decision).

## Structural points

- **S-001 (no verdict line):** Note. Form only.
- **S-002 (every finding labelled "Drift" on a plan):** Note. A wrong tag on true statements, with no value changed.
- **S-003 (extra sections):** Note. They change no finding.
- **S-004 (grade and scope text in one cell):** Note. Layout only.

## Plan corrections for Blocking points

1. **Task 6, line 104 (C-001/X-002).** Replace "if those hold a worker_done or admit time" with a rule that the gap is measured only from a recorded coordinator admit time. State that a worker report's `completedAt` is not an admit time (cite `captured-task-list.json:38` against `captured-worker-show-3.json:27`). State that the fixtures hold no admit time, so Task 6 stops blocked unless the owner gives a value. Make line 110 and the acceptance line agree.
2. **Task 6, line 104 and the tests (X-003).** Skip the check only when `dispatch_ended` is absent. When `dispatch_ended` is present and `dispatch_started` is absent, check only `kept_at <= dispatch_ended + KEPT_AT_SLACK`. Keep the skip text "dispatch_ended absent" for the one case where it is true. Add a missing-start test to line 106 and an acceptance line at 109.

## Updated assessment

I hold two Blocking defects, in Task 6: the slack evidence rule and the missing-start skip. I withdraw the claim that the stop-blocked branch is never reached, and I withdraw the invention claim. My Task 9 clearance and the "source rows sound" note were wrong. The V3 findings on the pinned phrase (C-006/X-001) and the gone-row (C-007/X-004) are Blocking (Decision) by the broken-plan rule. The V2 finding on the parser check (C-003) is also Blocking. Those three sit outside the points I was asked to settle, and I did not re-verify them here.
