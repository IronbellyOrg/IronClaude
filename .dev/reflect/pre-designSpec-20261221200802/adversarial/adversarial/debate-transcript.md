# Adversarial Debate Transcript

## Metadata
- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe; Round 3 does not run at this depth)
- Rounds completed: 2, plus one forced round for the surface level (L1 had zero coverage) and the invariant probe
- Convergence achieved: 95.2% (20 of 21 diff points; A-006 unresolved)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (one per reviewer card)
- Gates: taxonomy coverage met after the forced round (L1: S-001, S-002; L2: C-points; L3: C-001, C-003, X-001, A-points); invariant gate: one HIGH unaddressed item (INV-001) resolved by finding F5 before convergence was declared

The transcript below is the concatenation of the saved round files, unedited; the scoring matrix and convergence assessment follow.


## Source file: debate/round1-advocate-1.md

# Round 1 advocate for Variant 1 (reviewer 1, analyzer lens, haiku class)

Paths are relative to the repo root. Every line cited below I opened myself unless marked.

## 1. Steelman of Variant 2

Variant 2 read about 22 places against Variant 1's 7 (C-012). Its Blocking findings mostly hold when I open the code:
- Q1 (the grace hold breaks old tests): `tests/engine/test_quiet_tick.py:37-38` builds `NEW_ROW` with a "working" row, `:300-313` expects a `new_row` wake for "working" d3, `:342-348` expects exactly one send after `NEW_ROW`. Plan Task 5 (plan:109) says "any other class" joins silently, and plan:117 says `:300` passes unchanged. Both cards agree; Variant 2 names more breakage (`:199-241`, `test_changes.py:84-124`, constants pin `:650`).
- Q3 (origin read not allowed in the sweep): `src/superclaude/cli/sweep/probes.py:99-111` holds exactly 4 git argvs and none is `remote get-url origin`. `tests/engine/test_allowlist_sweep.py:24` pins `len(ALLOWED_GIT) == 4`. Plan (plan:195) and spec (source.md:119) both call the read "already-allowed"; it is allowed only for coord_watch and asks (`coord_watch/policy.py:66`, `asks/policy.py:23`). `_origin_repo` (`probes.py:1225-1239`) lower-cases, so equality with `IronbellyOrg/IronClaude` could never match. Variant 1 never opened `probes.py`.
- Q4: the gate (`src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:32`) wants a `Start state:` bullet; a grep of the plan finds it only at plan:173 (Task 9) and plan:241, not on Task 2 or Task 8.
- Q7: `discover.py:120,193` default to the unfiltered `orca_runner`, while the tick passes `_isolated_orca` (`workspace.py:269`).

Honest weakness of Variant 1: 2 findings, 7 reads, no look at the plan gate, the allowlist pins, or the status path. Its 0.96 self-confidence was too high (calibrator C 0.74). It loses on breadth.

## 2. Where Variant 1 is still right

- A1 is the same finding as Q1, same grade, found with far less reading. Both fixes: move the wake-driving fixtures to a wake-now class.
- A2 is unique. `gh pr list --help` (run here) lists only `-L, --limit` (no page flag, no cursor). The plan fixes one template with `--limit 100` (plan:181) and rejects every other argv (`allowlist.py:54-60`: token-for-token, same length). Task 11 (plan:195, :198) wants "at most 3 pages of 100" and paging tests with reordered and missing pages. No allowed argv can fetch a second page. Worse, gh returns at most 100 rows with no truncation signal, so PR 101 looks gone, the false `pr_gone` Task 11 says must never happen. Variant 2's Q12 does not touch this.

## 3. Verdicts on the diff points

| Id | More correct / carry | Grade | Reason |
|---|---|---|---|
| C-001 | Both; V2 more complete | Blocking (Decision) | plan:117 vs test_quiet_tick.py:300-313, :342-348; V2 adds :199-241, :650 |
| C-002 | Variant 1 | Medium | gh has no page flag; one fixed template cannot page; cap at 100 gives false `pr_gone` |
| C-003 | Variant 2, regraded | Medium | Plan leaves record placement open, but loss is narrow; see X-001 |
| C-004 | Variant 2 | Blocking (Decision) | probes.py:99-111 has no origin read; pinned at 4; plan must name a read that is allowed |
| C-005 | Variant 2, split | Task 8 Blocking (Missing); Task 2 Medium | See X-003 |
| C-006 | Variant 2, narrowed | Note | Plan already records fail-before for Tasks 2, 3, 5 (plan:57, 80, 116). Q5's claim that Task 10 tests "pass before" is wrong: they call a `check_gh` that does not exist yet and fail |
| C-007 | Variant 2 | Medium | plan:195 says "runs the allowed template" and names no check or runner; probes use their own matchers (`probes.py:312-330`, from the card, not opened by me) |
| C-008 | Variant 2 | Medium | Task 9 (plan:167) says "reuse discovery" but discover defaults to the unfiltered runner; card calls it unverified, I agree |
| C-009 | Variant 2 | Note | source.md:281-282 are the REQ criteria lines, the matrix cites :141-142; advisory, no task is missing |
| C-010 | Variant 2 | Q9 Medium (not checked line by line), Q10 Note | Q10: source.md:141 and :213 require one pull request, plan:226 and :264 do not tie it; one-line fix |
| C-011 | Variant 2 | Note | Wording and guards are fine as notes; Q12 events/ part is speculative (calibrator said so) |
| C-012 | Variant 2 | Medium | The breadth gap is a limit of Variant 1, not a finding; carry V2's coverage |
| X-001 | Neither fully; see 4 | Medium | Mechanism partly wrong; the fix is still worth making |
| X-002 | Variant 1 | Medium | Paging defect begins at source.md:119-121 but the plan repeats it (plan:181, 195), so a plan fix is needed |
| X-003 | Split | Task 8 Blocking (Missing); Task 2 Medium | Gate text: "adds or changes a CLI command or flag". Task 9 adds a flag and has the bullet (plan:173). Task 8 changes `engine status` output, so the gate applies and a one-line bullet fixes it. Task 2 changes an environment rule, which is arguable |

## 4. X-001: what really happens to a held record

I read `changes.py:246-247`, `:286-300`, `:334-369` and `pending.py:163-179`, `:346`, `:349-362`, `:408-411`.
- `detect` starts `snapshot` as a copy of `state.baseline` (`changes.py:247`). A quiet tick saves `d.state()` through `with_detector` (`pending.py:346`, `:408-410`), so a record written to `baseline` at t=0 is stored.
- At t=300 a wake for another row is built from `d.snapshot`, copied from that stored baseline, so it still holds the record. `_accept` (`pending.py:175`) sets `baseline = slot["snapshot"]`, which keeps it. The common case does not drop the hold. The calibrator is right.
- The hold is lost only when it is created in the same tick as the wake that is later accepted, or in retry ticks after a slot's snapshot was built (the slot keeps its older snapshot, `pending.py:349-362`). The row then has `prev is None` again, is held again with a new `held_at`, and is delayed by up to one more 600 s per such coincidence. "Postponed forever" needs a wake in every such tick; I could not show that.
- So Q2 is real but overgraded: Medium, not Blocking (Decision). The fix is small: write the record to both `baseline` and `snapshot`, as the frozen ask row is (`changes.py:291`). The spec's line (source.md:99, per the card) says "not in snapshot, like the frozen ask row", which misdescribes the ask row; the executor needs the correction.
- Variant 1 said nothing here; credit to Variant 2 for raising it, minus the grade.

## 5. Shared assumptions

- A-001: ACCEPT. Plan acceptance lines are runnable commands (plan:118), so a contradiction fails the run whatever the executor intends.
- A-003: ACCEPT. The plan uses "no existing test edited" for the same idea (plan:95), so "pass unchanged" means no edit to the test file.
- A-004: QUALIFY. Static reading settled C-001 and C-004 (text against text), but Q2 shows a runtime-flavoured claim went wrong; the merged verdict should label such claims "read, not run".
- A-006: QUALIFY. A FAIL verdict sends this plan to a surgical rewrite, so the executor receives a revised plan; fixes must survive line shifts and the cited plan line numbers will move.

## 6. Bottom line for the merge

Carry Variant 2's findings with Q2 down to Medium, Q5 down to Note, Q4 split by task. Carry Variant 1's A2 as Medium, with the added point that gh has no page flag. The FAIL verdict stands on C-001, C-004 and Task 8's missing bullet.

## Source file: debate/round1-advocate-2.md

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

## Source file: debate/round2-advocate-1.md

# Round 2 advocate for Variant 1 (rebuttals)

Paths are relative to the repo root. "plan" = `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md`, "source" = `source.md` in the same folder. Every line cited was opened this round. I re-ran `gh pr list --help`: its only size flag is `-L, --limit int` (output line 28); there is no page or cursor flag.

## D1. C-002 (gh paging): I move to Blocking (Decision)

Steelman of the opponent: Task 10 (plan:181) accepts "exactly one template" ending `--limit 100` and rejects "every other `gh` argv"; its criterion (plan:184) rejects "an extra flag". `check` compares token by token at equal length (`src/superclaude/cli/engine/allowlist.py:55-58`). Task 11 (plan:195) wants "at most 3 pages of 100" and its criterion (plan:198) wants tests for "paging with reordered and missing pages". Both are runnable acceptance lines in one plan, and no argv that `gh pr list` accepts can ask for page 2.

What I concede: my Round 1 reason for Medium was that the flaw starts in source:119-121 and the fix is wording. True, but it does not change what the executor faces: two criteria that cannot both be met. It is worse than I said. A test double that returns "page 2" on a repeat of the same argv would pass plan:198 while modelling a gh feature that does not exist, so the criterion can go green on fiction. And a result capped at 100 with no truncation signal reads as "PR 101 is gone", the false `pr_gone` that plan:195 forbids.

Final: Blocking (Decision). Fix wording:
- Task 10 template: change `--limit 100` to `--limit 300` (still one template).
- Task 11: replace "Paging is bounded (at most 3 pages of 100)" with "One call, no paging (gh has no page flag). A result with exactly 300 rows is recorded as unscanned (truncated, unknown coverage), never as pull requests disappearing."
- Task 11 criterion (plan:198): replace "paging with reordered and missing pages" with "a result of exactly 300 rows gives an unscanned source and no `pr_gone`; reordered rows are not a change; a row missing after a complete read gives `pr_gone`".
- Add a note that the plan departs from source:121 ("3 pages of 100") on purpose.

## D2. X-003 / C-005: Task 8 and Task 2 are both Blocking (Missing)

Gate (`src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:32`): a task that "adds or changes a CLI command or flag, an automation or its prompt, a hook, or a rule an agent reads at session start" needs a `- Start state:` bullet; the only opt-outs are two exact `none` texts, and "any other `none` text is a STOP `E-GATE`". A failed gate deletes the plan (`quality-gates.md:47`). A grep of the plan finds the bullet only at plan:173 (Task 9) and plan:241 (Task 13).
- Task 8 (plan:151-159): changes the text and JSON output of `status_command`; no bullet. Task 9, in the same function, got one. Firm.
- Task 2 (plan:46-59): I said Medium; the opponent is right. Its own prose (plan:50) says a hand tick inside an Orca terminal and a cron tick launch differently, and the change is to the environment the tick gives its worker. Neither opt-out would be true ("reads no runtime id at start" and "launch path unchanged" are both false), so only a real bullet passes the gate, and the plan has none.
- Fix Task 2: `- Start state: hand tick inside an Orca terminal with ORCA_AGENT_SESSION_ID and ORCA_TERMINAL_HANDLE set; the worker environment lacks both (test_root_tick_drops_orca_identity)`. Fix Task 8: `- Start state: none, reads no runtime id at start: src/superclaude/cli/engine/cli.py:181` (line as named in plan:155; I did not open cli.py).
- Note (ungraded): read literally, "an automation" could also pull in Tasks 3-7 and 11, which change watcher behaviour inside the same cron tick. I read the gate as being about how something is launched, which only Task 2 changes. The merged verdict should say so, so nobody over-fixes.

## D3. C-006 (fail-before records): Medium

I was wrong in Round 1 to say the plan "records" fail-before for Tasks 2, 3, 5. They state the criterion (plan:57, 80, 116) but keep no record. Source:177 says "the plan records both runs". What exists:
- Record kept: Task 1 only (`./artifacts/t1-mutation.md`, plan:42). Task 14 states "fail against the text as it is before the edit" (plan:254), no artifact.
- Criterion stated, no record: Tasks 2, 3, 5.
- Neither: Tasks 4 (plan:94), 6 (131), 7 (145), 8 (158), 9 (170), 10 (184), 11 (198), 12 (215-217), 15 (268 lists tests, no fail-before).
Counter-evidence: a plan-wide rule at plan:24 says every new test is shown to fail first, recorded in the task's artifact file. That is why this is Medium, not Blocking: the executor is told once, and the gap is that no task's acceptance line checks it. The Q5 claim that Task 10's tests "pass before" stays dropped (no `check_gh` exists, so they fail).
Fix: add to Tasks 2 to 12 and 15 one bullet: "each new test fails before the change and passes after; both runs recorded in `./artifacts/t<N>-red-green.md`".

## D4. C-009 (Q8) Note; Q9 Medium

Q8: the matrix is the review run's own file, `.dev/reflect/pre-designSpec-20261221200802/artifacts/coverage-matrix.json` (`coverage_pct_union` 0.6875 at line 5; REQ-1347003 at line 28, REQ-1347004 at line 38). The REQ criteria are at source:281-282 (opened). The spans Q8 lists are delivered by tasks (wire cap in Task 6, guide and runbook in Task 14, status in Task 8), so no plan task is missing; the defect is in the review's matrix. Final: Note, no plan change.
Q9, four items checked:
- Q-D1 runbook row: source:239 says "Record this in the runbook". Plan:22 states the default, but Task 15 (plan:266) lists D-1, the line form, LC4, LC8, LC9 and the live check with no Q-D1 row, and Task 14 has none. Undelivered. Medium.
- I5 second half: source:223 "the watcher's durable state is never reset to turn health green". The only related plan line is Task 7's "`watch.json`, which stays absent" (plan:142). Source section 6 (source:181-194) has no test row for it either. Undelivered, but nothing in the plan resets state; Medium only because the invariant has no test. One bullet in Task 7 fixes it.
- Start-up sentence: Task 13 (plan:233) reads `superclaude engine status` once with no module filter, so `asks` is not excluded. Note.
- Read-only D-1 run: source:166 says "any agent, read-only"; plan:19 and Task 15 leave host steps to the coordinator and default the row to "not run" unless evidence exists. A scope choice, honestly recorded. Note.
Final for Q9 as a whole: Medium (Q-D1 row and I5 bullet); the other two Note.

## D5. Q10 (one pull request): Medium

Source:141 says the pull request that records LC4, LC8 and LC9 also carries the WC-16 correction; source:213 leaves the pull request split "for the plan"; the criterion (source:281) says "same pull request". Task 13 (plan:222-241) and Task 15 (plan:258-268) say nothing about a shared pull request, and no `Depends on` joins them. I said Note; since the spec hands the decision to the plan and the plan never makes it, it is a missing item, not wording. Medium, not Blocking: one run of `/sc:implement` ends in one pull request by default. Fix: Task 15 bullet "the Task 13 contract edits and these rows ship in one pull request".

## Changes to my Round 1 table
C-002 Medium to Blocking (Decision); X-002 likewise. C-005 and X-003: Task 2 Medium to Blocking (Missing). C-006 Note to Medium. C-010: Q9 Medium (two of four items), Q10 Note to Medium. Unchanged: C-001 and C-004 Blocking (Decision), C-003 and X-001 Medium, C-007 and C-008 Medium, C-009 Note, C-011 Note, C-012 not a finding.

## Source file: debate/round2-advocate-2.md

# Round 2 advocate for Variant 2 (rebuttal, final positions)

"plan" = `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md`; "source" = `source.md` beside it; "gate" = `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`. Every line cited was opened this round unless marked. I accept the opponent's moves on D1, D2, D3 and D5.

## E1. `--limit 300`, one call, no paging is not a complete fix as worded

`gh pr list --help` (run, no network): `-L, --limit int  Maximum number of items to fetch (default 30)`. No cap and no page flag are stated, so a limit above 100 is not forbidden by the help. How gh fetches above 100 is UNVERIFIED here.
Other places that expect pages (grep of plan and source for `page`, `--limit`, `100`):
- source:119 (`--limit 100`) and source:121 ("At most 3 pages of 100 and a per-call deadline"); the plan copies both (plan:181, :195).
- plan:94 and source:183 name a test "a partial-page-never-row_gone case"; rename it "partial read".
- source:187 lists "paging (reordered, missing pages)" as a test row; plan:198 repeats it.
A hole in the exact-300 rule: if gh silently stopped at 100, 100 rows would not equal 300 and would read as complete, giving a false `pr_gone`. So the fix needs a recorded check (one read-only call by the coordinator) that gh returns more than 100 rows for `--limit 300`.
Final: complete only when the fix edits source:119-121, :183, :187 and plan:94, :181, :195, :198, adds the exact-limit "unscanned" rule, and marks the above-100 behaviour unverified until that check runs. C-002 stays Blocking (Decision).

## E2. C-009 / Q8: a defect of the review's matrix, not of the plan

I concede. My Q8 lists spans "that tasks deliver" (source:105, :140, :157, :165-171, :181-196, :219-225), so by its own words no plan task is missing. The object is `.dev/reflect/pre-designSpec-20261221200802/artifacts/coverage-matrix.json` (`coverage_pct_union` 0.6875), the review's own file.
- As a plan finding: none (Note at most, no plan change, not counted in the verdict).
- As a report coverage note: Medium. The 0.6875 is measured over an incomplete row set, and two REQ rows cite :141-142 where the criteria are at :281-282. Fix: re-run the extraction over sections 3.3, 4, 5, 6 and 8 and correct those two citations.
Position: report coverage notes, not the merged plan verdict.

## E3. Q9: I agree with the opponent's split

- Q-D1 runbook row, Medium: source:239 ends "Record this in the runbook"; plan:22 states the default, but Task 15 (plan:260-268) has no Q-D1 row and Task 14 none.
- I5 second half, Medium: source:223 "never reset to turn health green"; only plan:142 ("`watch.json`, which stays absent") is near it, and no test row exists.
- Start-up sentence, Note: source:134 says `asks` is NOT excluded; Task 13 (plan:233) reads `superclaude engine status` once with no module filter, so `asks` is included. Wording gap only.
- Read-only D-1 run, Note: source:166 says "any agent, read-only, no go"; plan:17 hands L0-L6 to the coordinator and Task 15 defaults the row to "not run". A recorded scope choice.
Round 1 correction kept: the Q-D1 default is at source:239, not :217.

## E4. Which tasks need a Start state bullet

Gate:32 (clause a): "adds or changes a CLI command or flag, an automation or its prompt, a hook, or a rule an agent reads at session start". The bullet exists only at plan:173 (Task 9) and plan:241 (Task 13).
- Tasks 3, 4, 5, 6, 7, 11: logic inside the existing tick. No command or flag, no change to how the automation is launched or its prompt, no hook, no session-start rule; Task 7 sends through the existing template (plan:142). Not needed; adding opt-outs there would add false statements.
- Tasks 10 and 14: an allowlist and docs only. Not needed.
- Task 2: needed (plan:50, hand tick in an Orca terminal against cron; it changes the environment the tick gives its worker). Blocking (Missing).
- Task 8: needed (changes `status_command` output; Task 9 in the same function has the bullet). Blocking (Missing).
- Task 12, new: its blocked branch edits `engine/cli.py` to show a `blocked` line in `engine status` (plan:202-216). Same kind of change as Task 8 on one branch only. Medium; add a bullet. The gate does not read branches, so the merge may list it beside Task 8.
So 2 and 8 are the firm pair; the opponent's side note does not extend to Tasks 3-7 and 11.

## E5. Withdrawn, regraded, final grades

- Withdrawn: the `test_changes.py:650` pin in Q1 (the pin at :651 asserts four names; a fifth constant fails nothing); Q5's Task 10 "passes before" sub-point.
- Regraded: Q2 to Medium (mechanism narrowed to a hold written in the same tick as a wake, or while a send slot retries; from my Round 1 reading of `changes.py:246-247` and `pending.py:349-358`, not reopened now). Q8 leaves the plan verdict. Q9 split. Q4 gains Task 12.

| Id | Final grade |
|---|---|
| Q1 / A1 (grace hold breaks old tests) | Blocking (Decision) |
| Q2 (hold record placement) | Medium |
| Q3 (origin read not allowed in the sweep) | Blocking (Decision) |
| Q4 (Start state bullets) | Blocking (Missing): Tasks 2, 8; Medium: Task 12 |
| Q5 (fail-before records, Tasks 2-12, 15) | Medium |
| Q6 (sweep-local runner, check not named) | Medium |
| Q7 (discover uses the unfiltered runner; read, not run) | Medium |
| Q8 (coverage matrix) | no plan finding; report coverage note, Medium |
| Q9 | Q-D1 row Medium; I5 Medium; start-up sentence Note; D-1 run Note |
| Q10 (one pull request) | Medium |
| Q11, Q12 | Note, Note |
| A2 (gh paging) | Blocking (Decision) |


## Source file: debate/forced-round-L1.md

# Adversarial Debate Transcript: Forced Surface Round

## Metadata
- Focus: naming, formatting, wording, and presentation (L1).
- Scope: card form (S-001) and grade vocabulary (S-002).
- Structure: debate-transcript template, adapted to this two-point forced round.

## Card Form (S-001)
**Position and winner:** Reviewer 2's native YAML card, a structured text record, is better for the downstream merge. Confidence: **96%**.

**Strongest case for Reviewer 1:** Its converted card already has the same useful core lists: `checked` (sources read), `findings` (claims with evidence and fixes), and `inferred` (limits and unverified assumptions). Its `adherence_summary` adds a compact coverage statement. The difference analysis understates this overlap: Reviewer 1 also has an `inferred` list. Its saved form is not merely a table.

**Why Reviewer 2 wins:** It supplied the structured record directly, removing the table-to-card conversion step. Reviewer 1's conversion explicitly preserved its wording, so there is no evidence of actual information loss. The advantage is a simpler handoff, not proof that Reviewer 2's claims are more accurate.

**Merged verdict should use:** One YAML card with the shared `checked`, `findings`, and `inferred` lists. Keep each finding's grade, claim, evidence, reason it matters, and proposed fix. Keep calibration outside the card, as both saved variants do. Do not require Reviewer 1's extra summary field merely because it exists; present coverage separately from the finding list. Preserve the distinction between sources read and behavior actually run.

**One-line card evidence:** Reviewer 2's opening comment says, "Returned YAML, saved verbatim by the orchestrator."

## Grade Vocabulary (S-002)
**Position and winner:** Reviewer 2's broader grade vocabulary is better for the downstream merge. Confidence: **95%**.

**Strongest case for Reviewer 1:** Its two grades, "Blocking (Decision)" and "Medium", are enough for its two findings and are easy to scan. A shorter list is not itself a defect, and these cards do not show that Reviewer 1 rejects other grades.

**Why Reviewer 2 wins:** "Blocking (Missing)" distinguishes an omitted required item from a decision that must be settled. "Note" keeps wording fixes and lower-priority observations visible without presenting them as implementation blockers. These distinctions fit the existing debate summary, which separates decision blockers, missing-item blockers, Medium findings, and notes. More grade words do not make an individual grade correct: the summary lowers Reviewer 2's held-record finding from Blocking to Medium.

**Merged verdict should use:** The exact labels "Blocking (Decision)", "Blocking (Missing)", "Medium", and "Note". Explain them as an unresolved choice, a missing required item, a repair that does not block execution, and an informational observation. Keep the overall verdict "FAIL" while the agreed blockers remain open. Apply the debate's final grades rather than copying either card's initial grades. Keep coverage-report observations separate from plan findings, even when both use the word Medium.

**One-line card evidence:** Reviewer 2 explicitly uses `grade: "Blocking (Missing)"` and `grade: Note`.

## Scoring Matrix
| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| Card form (S-001) | Reviewer 2 | 96% | "Returned YAML, saved verbatim by the orchestrator." Both saved cards already contain the three core lists. |
| Grade vocabulary (S-002) | Reviewer 2 | 95% | `grade: "Blocking (Missing)"` and `grade: Note` preserve distinctions the merged verdict needs. |

## Convergence Assessment
- Points assessed: 2 of 2 surface points. Both favor Reviewer 2's presentation.
- Status: both points resolved for this forced-round recommendation; no new agreement between advocates is claimed.
- Effect on the previous debate: retain its FAIL verdict and settled finding grades. These presentation choices do not reopen the findings.
- Not checked: executable schema validation or runtime behavior. Risk: cleaner formatting and a richer grade vocabulary do not validate the underlying claims.

## Scoring Matrix (winner per diff point after Round 2)

| Diff point | Winner | Confidence | Evidence summary |
|---|---|---|---|
| S-001 card form | variant 2 | 96% | forced round: native YAML, no conversion step |
| S-002 grade vocabulary | variant 2 | 95% | forced round: Blocking (Missing) and Note carry distinctions the merge needs |
| C-001 Task 5 vs tests | both (V2 more complete) | 95% | both advocates agree Blocking (Decision); `:650` pin dropped |
| C-002 gh paging | variant 1 | 92% | A2 unique; both advocates end at Blocking (Decision) |
| C-003 held record | variant 2, regraded | 85% | real but Medium; mechanism narrowed |
| C-004 origin read | variant 2 | 95% | probes.py:99-111, test_allowlist_sweep.py:24 |
| C-005 Start state | variant 2 | 90% | Tasks 2 and 8; Task 12 Medium |
| C-006 red/green | variant 2 | 85% | Medium; Task 10 sub-point dropped |
| C-007 named check | variant 2 | 85% | Medium |
| C-008 isolated runner | variant 2 | 80% | Medium, read not run |
| C-009 coverage matrix | variant 1 (Note), moved to report | 85% | defect of the review's matrix, not of the plan |
| C-010 Q9, Q10 | variant 2 | 85% | Q9 split; Q10 Medium |
| C-011 notes | variant 2 | 90% | Notes |
| C-012 breadth | not a finding | 90% | explains calibrator gap |
| X-001 | both partly right | 90% | calibrator and both advocates agree on the narrowed mechanism |
| X-002 | variant 1 | 90% | plan owns the clash |
| X-003 | variant 2 | 85% | Tasks 2 and 8 |
| A-001, A-003 | ACCEPT (both) | 95% | |
| A-004 | QUALIFY (both) | 90% | label runtime claims "read, not run" |
| A-006 | unresolved | 50% | V2 ACCEPT, V1 QUALIFY |

## Convergence Assessment
- Points resolved: 20 of 21
- Alignment: 95.2% (threshold 80%)
- Status: CONVERGED
- Unresolved points: A-006
- Invariant probe: 14 findings (HIGH 1, MEDIUM 7, LOW 6); the HIGH item (INV-001) became finding F5; none was left as an unaddressed HIGH
