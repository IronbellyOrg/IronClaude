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
