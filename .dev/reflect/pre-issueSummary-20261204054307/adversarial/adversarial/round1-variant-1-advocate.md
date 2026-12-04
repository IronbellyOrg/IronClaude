### Variant 1 Advocate (sonnet alias, analyzer) — Round 1

## Position summary

Variant 1 (analyzer) has the most reliable evidence of the three. Its two Blocking findings, F1 and F2, hold up when I re-Read the code. Its "checked and found sound" list is specific enough to re-check. Variant 1 is not complete. It wrongly cleared Task 9 (X-001), it never examined the leftover "worktree removed: contract gone" row beside an accepted copy (X-004), and it missed the dependency-graph gaps. My honest count is that Variant 3 finds the most real Blocking defects: the pinned phrase, the gone-row, and the `_contract_for` defect. Variant 1 has the best grounded and most complete treatment of Task 6 and of the `_contract_for` / `_rule_finished` fix.

## Steelman

**Variant 2 (qa).** Its strongest case is that a plan's acceptance checks can pass while the stated behaviour is missing. That is the right lens for a pre-execution audit. QA-3 is correct that `_yaml_top` returns `{}` for bad YAML (`probes.py:824-836`) and `_contract_from_text` still returns a record (`probes.py:839-865`). So "parses as a mapping through `_contract_from_text`" enforces nothing. Task 5's test list also omits the malformed-copy and status-mismatch cases that the issue's test plan names (`issue-body.md:131`). It is the only reviewer that found the saved issue body, and it raised the routing conflict between `/sc:design` (`source.md:7`) and `/sc:workflow` (`issue-body.md:119`). Its weakness is that it did not test Tasks 6, 7 and 9 against real code, so it called Tasks 7 and 9 sound.

**Variant 3 (refactorer).** It found the three defects that a careful implementer would hit first. First, `test_worker_contract.py:494` pins the phrase "the coordinator merges the child branch into the feature branch, then removes the child", and Task 9's reorder breaks it. Second, an accepted copy can sit beside a `worktree removed: contract gone` row, and `_source_flags` (`classify.py:930-934`) turns that row into could-not-determine. Third, Task 8's and Task 10's `Depends on:` lines leave out the tasks whose output they use. It also adds a `partial` gap and labels `consumer-unknown` correctly. Its weakness is that F1 rests on a fixture it admits it did not fully read.

## Verified points

| Point | What I Read | Winner | Grade |
|---|---|---|---|
| C-001 | `captured-task-list.json:38,40` (.732Z vs .733Z); `captured-worker-show-3.json:27`; task_38990284224c has equal `.258Z` times (`show-1.json:27`; `task-list.json:55`) | V1 | Blocking (Decision): Task 6 constant, Task 10 slack check |
| C-002 | `classify.py:676-690` (`under`), `359-379` (no `kept_dispatch` compare) | V1 and V3 tie; V1's fix is fuller | Blocking (Decision): dispatch-id lookup rule |
| C-003 | `probes.py:824-865`; plan 90-97 | V2 | Medium: a null or garbage copy cannot reach finished (`_rule_finished` needs a settled status); a missing test, not a hole |
| C-004 | `probes.py:484-492` (non-string gives None); plan 46, 104 | V1 and V3 tie | Medium: fails loudly at Task 10 |
| C-005 | Plan 128 vs 102-110, 132 | V3 | Medium: matters only under out-of-order runs (A-001) |
| C-006 | `test_worker_contract.py:494`; `WORKER-CONTRACT.md:292`; plan 145, 151 | V3 | Blocking (Decision) via the broken-plan-check rule: Task 9's own pytest check fails as written |
| C-007 | `probes.py:2039-2052`; `classify.py:931`; plan 88-97 | V3 | Blocking (Decision): Task 5 checks pass while "valid copy gives finished" fails |
| C-008 | `test_readonly.py:386-457` (the sweep writes its report under `.dev/sweeps`); plan 20, 132-136 | V2, on wording only | Medium: Task 8's checks are tight on `.dev/run-contracts/` |
| C-009 | `classify.py:361-365`; plan 118 vs 124 | V1 | Medium: the plan's own line 124 names the exception |
| C-010 | `WORKER-CONTRACT.md:292`; plan 145 | V3 | Medium (consumer-unknown): the issue states the gate with no exception |
| C-011 | `WORKER-CONTRACT.md:93,367` contain "bound to" | V3 | Medium: that phrase check proves nothing |
| C-012 | Plan 69, 143, 158 | V3 | Medium: only Task 3 and Task 4 order matters |
| C-013 | `source.md:7`; `issue-body.md:119` | V2 | Note |
| C-014 | `report.py:177-187` | V1 | Note |
| C-015 | `.gitignore:83-85` | V1 and V3 tie | Note |
| X-001 | `test_worker_contract.py:494`; `WORKER-CONTRACT.md:292` | V3; V1 is wrong | Blocking (Decision), as C-006 |
| X-002 | Fixtures hold no "worker_done" or "admit" string (grep count 0), yet the worker report time equals `completedAt` | V1 on the mechanism; V3 on "no admit time" | Blocking (Decision), as C-001 |
| X-003 | Plan 104 vs `issue-body.md:46` | None | Medium: V2 is too high and V3 too low. The plan deliberately skips when the start time is missing, but its exact text says "dispatch_ended absent" and no test covers it. |
| X-004 | `classify.py:916-935`; `probes.py:2048-2052` | V3; V1 and V2 are wrong | Blocking (Decision), as C-007 |

## Strengths claimed

- **F1 is the only finding with numeric evidence.** The worker report time and `dispatch.completedAt` differ by 1 ms (`captured-task-list.json:38,40`) or are identical (`.258Z`). So a measured "gap" would say nothing about admit delay. A grep confirms no fixture holds an admit or `worker_done` time.
- **F2's fix is the most complete.** It excludes kept copies from the folder, path and `under` logic, and it compares `kept_dispatch` in `_rule_finished`. V3's F5 gives only the first half.
- **F3 and F4 are correct and grounded.** PyYAML reads an unquoted ISO timestamp as a datetime. The guard-refused branch is at `classify.py:361-365`.
- **The "checked and found sound" list can be re-checked.** It covers the `FORBIDDEN_VERBS` test, the `_read_contracts` callers, and the frozen dataclass default.

## Weaknesses identified in other variants

- **V2:** Its S-002 labels every finding "Drift" although the plan is not code. QA-1 and QA-3 are graded Blocking on paths I found to be safe or only wording. It declared Tasks 7 and 9 sound, so it missed two Blocking defects.
- **V3:** F1's Blocking grade depends on out-of-order execution (A-001) and on a fixture it did not read. F9 asks the plan to carve out an exception that the issue does not allow. F5's trigger case is one worker, though the mechanism is real.

## Concessions

- X-001 is a plain error in V1. It said no test pins the Task 9 text, and `test_worker_contract.py:494` does. Task 9 will fail its own check.
- V1 never checked the leftover gone-row, so its "source rows sound" note is too broad.
- V1 missed the dependency-graph gaps (C-005, C-012) and the vacuous "bound to" phrase.
- V1 said the saved issue body could not be read, but `.dev/issues/954/issue-body.md` exists.
- F1 overstates one point. The issue itself requires the window and says the slack is unmeasured (`issue-body.md:46,56`). So "upper bound is a plan invention" is too strong. The defect is the evidence, not the bound.
- V1 gives no verdict line, and F5 is oddly labelled.
- V1's `show-3.json:8` citation points at a taskId line, which is a minor slip.

## Shared assumptions

- **A-001: QUALIFY.** Numeric order is a reasonable default, but the plan does not state it. The `Depends on:` lines are the stated contract, so a missing edge is a real defect even if it rarely bites.
- **A-002: QUALIFY.** The sweep does write its report under `.dev/sweeps/` (`test_readonly.py:386-457`), so Task 8's carve-out is accurate. The constraint at plan line 20 should say "no file except its own report".
- **A-003: ACCEPT.** Every plan line number I re-Read matches the cited content. I could not check file mtimes with these tools.
