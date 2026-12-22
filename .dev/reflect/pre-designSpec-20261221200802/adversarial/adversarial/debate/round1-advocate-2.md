# Round 1 advocate for Variant 2 (reviewer 2, qa lens, opus class)

Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md` (called "plan"), `source.md` same folder. Every file:line below was opened by me this round.

## 1. Steelman of Variant 1 (A2) and where it is right

Strongest version: Task 10 (plan:181) lets the engine accept exactly one gh argv, `gh pr list ... --limit 100`, and `check` matches by exact token count (`src/superclaude/cli/engine/allowlist.py:55-58`), so no second argv can ever pass. Task 11 (plan:195, :198) then needs "at most 3 pages of 100" and tests for "reordered and missing pages". Two tasks of the same plan cannot both hold. It is worse than V1 says: I ran `gh pr list --help`, and it has `--limit` and no page flag at all (gh pages inside one call). So with the one template, a "second page" cannot be asked for, even in principle. V1 also correctly traces it to the spec (`source.md:119-121`), so the plan repeats a flaw instead of making it.

What V1 gets right: both findings are real, 15 of 15 citations held, and A2 is the only card finding that sees the Task 10 / Task 11 clash. V2 misses it: its Q6 and Q12 touch the same tasks but never notice the clash, and the diff sheet (X-002) shows V2 treating Task 11 as buildable once the origin read is fixed. That was wrong.

Where V1 falls short: 7 `checked` entries against about 22; calibrator C 0.74 against 0.89. Its line "12 of 15 task units fully adherent, Drift 3" (`variant-1-original.md:42`) is contradicted by Q3, Q4 and Q5 below, which V1 never looked at.

## 2. Honest weaknesses of Variant 2

- Q2 mechanism is partly wrong (section 3, C-003 and X-001). Its "postponed forever" claim and its proposed acceptance test do not hold.
- Q9 has two off-by-line cites: the Q-D1 default is at `source.md:239`, not :217 (I read :239). The 3.7 rule is at :134.
- Q1 says adding GRACE_S "touches the constants pin at :650". It does not: `tests/coord_watch/test_changes.py:651` asserts a 4-tuple of four names, and a fifth constant fails nothing. That sub-point is dropped.
- Q10's "Task 10 rejection tests pass before the change" is shaky: `check_gh` does not exist before Task 10, so such a test errors rather than passes. The finding stands on Tasks 4, 6, 7, 8, 9, 11, 12 alone.
- Q7 is labelled unverified by its own author. Q12's events/ point is speculative (calibrator).

## 3. Per-finding verdicts (C and X)

| Id | More correct / carry | Grade | Reason |
|---|---|---|---|
| C-001 | V2 (V1 is the same finding, narrower) | Blocking (Decision) | Plan:109 makes a "working" row join silently; plan:117 and :43 require `test_quiet_tick.py:300-314` and `:342-348` to pass; `NEW_ROW` is a "working" row (`test_quiet_tick.py:38`) that both tests expect to wake. `test_changes.py:84-89` and `:102` use `row()` with default cls "working" (:38). The spec clashes with itself: `source.md:88` against `:193`. |
| C-002 | Carry V1 into the merged verdict | Blocking (Decision) | V1 graded Medium. I would raise it: the two acceptance criteria (plan:184 vs :198) cannot both be met, and gh has no page selector. Fix: one `--limit` above the cap (for example 300), and a result count equal to the limit means "unscanned, unknown coverage". |
| C-003 | Carry V2, regrade | Medium | Mechanism corrected under X-001. Real gap: the spec says "like the frozen ask row" (`source.md:99`) but that row is written to baseline and snapshot (`changes.py:291`), and Task 5 (plan:111) never says where the record goes. |
| C-004 | V2 | Blocking (Decision) | `git remote get-url origin` is not in `ALLOWED_GIT` (`probes.py:99-111`), and `test_allowlist_sweep.py:24` pins `len == 4`. The only origin helper `_origin_repo` lowercases (`probes.py:1239`), so equality to mixed-case `IronbellyOrg/IronClaude` (plan:195) fails. Either route needs a choice the plan does not make. |
| C-005 | V2 | Blocking (Missing) | See X-003. Quality gate fails, and a failed gate deletes the plan (`quality-gates.md:47`). |
| C-006 | V2 | Medium | Spec asks for both runs recorded (`source.md:177`); plan has one artifact, `t1-mutation.md` (plan:42). Tasks 2, 3, 5 say "fails before" but keep no record. |
| C-007 | V2 | Medium | The spec rejects a sweep-local runner (`source.md:119`); Task 11 never names the check that guards the gh call. |
| C-008 | V2 | Medium | Plan:167 says "reuse the discovery"; `discover.py:118-121` defaults to the unfiltered `orca_runner`, while the tick passes `_isolated_orca` (`workspace.py:267-270`). A copy of the default would run Orca from the caller's cwd in a read-only command. Not run, so Medium. |
| C-009 | V2 | Medium | Verified the REQ cites: `source.md:141-142` are design bullets, `:281-282` are the criteria lines. The 33 of 48 count is the calibrator's. |
| C-010 | V2 | Medium (Q9), Medium (Q10) | Q9: Task 15 (plan:266) has no Q-D1 row, and no task covers the second half of I5 (`source.md:223`). Q10: `source.md:213` and :281 demand one pull request; no criterion in Task 13 or 15 ties them. |
| C-011 | V2 | Note, Note | Q11: plan:91 sentence is garbled. Q12: three guard gaps, one speculative. |
| C-012 | V2 | not a finding | Breadth explains the calibrator gap (C 0.89 vs 0.74). Weigh V2's claims by that, not by the label. |
| X-001 | Both partly right | see below | |
| X-002 | V1 | Blocking (Decision) | Inherited from the spec, but the plan owns the clash. V2 silent. |
| X-003 | V2 on Task 8, qualified on Task 2 | Blocking (Missing) | See below. |

### X-001: what really happens to a held record
`detect` starts the snapshot as a copy of the stored baseline (`changes.py:246-247`). A hold written to baseline at tick t is saved as state (a) (`pending.py:346`, `:423`). At a later tick the hold is copied into the snapshot, so an accepted wake does not drop it (`_accept` sets baseline to the slot snapshot, `pending.py:175`). V2's acceptance test (hold at t=0, other wake at t=300) would pass against the spec as written. The hold IS lost in two cases: (1) it is first written in the same tick as a wake, because that event's snapshot is `d.snapshot`, which lacks it; (2) it is written while a send slot is retrying, because the resend path accepts with the old slot snapshot (`pending.py:349-358`). In both the row is re-held with a new `held_at`, so I6 ("announces at 600 s at the latest", `source.md:224`) slips by one hold period per hit. It is not "forever" unless a wake coincides each time. Blocking is overgraded: Medium. Fix: write the record to both maps, as `changes.py:291` does, and test cases (1) and (2).

### X-003: Start state bullets
Gate (a) (`quality-gates.md:32`) covers "a CLI command or flag, an automation or its prompt". Task 8 changes the text and JSON output of `status_command`; Task 9, same function, already carries an opt-out bullet (plan:173), and Task 13 does too (plan:241). The author applied the gate to 9 and 13 and skipped 8, so Task 8 is firm. Task 2: the tick is the automation (cron or by hand), and the task's whole premise is a launch difference (plan:50, hand tick in an Orca terminal against cron). The opt-out "reads no runtime id at start" would be false, so it needs a real bullet: hand tick with both identity variables set, ending with a worker env that lacks both. Calibrator is right that Task 2 is softer, but the gate text lists "an automation", so I keep Blocking (Missing).

## 4. Shared assumptions
- A-001: ACCEPT. An executor reads the plan text literally, and C-001 and C-002 both rest on that.
- A-003: ACCEPT. "Pass unchanged" plainly means the test file is not edited; if fixtures may move, the plan has to say so (Q1 fix).
- A-004: QUALIFY. Q1, Q3, Q4 rest on text the calibrators reopened (38 cites). Runtime claims (Q2) are where static reading erred, so they need a test run before they are graded Blocking.
- A-006: ACCEPT. The grades bind to this plan version; any rewrite before `/sc:implement` needs a re-check.
