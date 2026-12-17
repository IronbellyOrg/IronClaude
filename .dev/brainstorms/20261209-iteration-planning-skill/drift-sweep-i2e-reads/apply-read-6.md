sha256 of the file the reader was given: e9b3a377996533c98438dd6449045453e4bfe1db923ea04de0f4f3247203b40d
reader prompt: ./artifacts/reader-prompts/apply-read-6.md

# Read of `refs/apply.md` against the apply, ready-check and driver code

I found one omission (O) and one misstated list (A). I also found three wording-only notes (N).

## Disagreements (A and O)

**O-1. A watcher piece is read again and never written only if its story's `approved` row is part of this run. The text omits that.** It reads as the whole rule (COMPLETE-CLAIMING).

- Text, line 10: "A `trigger-label`, `pipeline` or `status` row of a story whose own `approved` row is `verified` is read again and never written: a value other than the planned one is `drift`."
- Text, line 19: "...unless its story's own `approved` row is `verified`".
- Code:
  - `apply.py:356-358` builds `approved_ids` from `rows`, and the `Applier` is constructed with `keep` as `rows` (`apply.py:1080`).
  - `keep` has already lost the kinds the approval dropped with `without` and the kinds the config switched off (`apply.py:103-114`, `apply.py:1065`).
  - `approved_here` (`apply.py:693-700`) is true only when the story's `approved` action id is in that map and its journal state is `verified`.
- What is wrong:
  - In a repeat run whose approval line says `without approved` (or where the config switches `approved` off), `approved_here` is false for every piece, even though the journal holds the `approved` row as `verified`.
  - `approved_since_planning` (`apply.py:702-719`) then reads the Approved value. Any value other than empty gives `drift`, including the planned value. The text says such a row is `already-correct` at the planned value.

**A-2. The list of errors counted as a timeout does not match what the code matches.**

- Text, line 25: "an error that names a timeout, a deadline, a connection reset, refused or closed, an unexpected end of file, an unknown host, an unreachable network or an i/o timeout".
- Code, `apply.py:298-301`, matched case-insensitively against the error text only: `time[sd]? ?out`, `deadline exceeded`, `connection (reset|refused|closed)`, `unexpected eof`, `no such host`, `network is unreachable`, `i/o timeout`.
- What is wrong:
  - A bare "deadline" does not match; the code needs "deadline exceeded".
  - The spelled-out "unexpected end of file" does not match; the code needs "unexpected eof".
  - "unknown host" does not match; the code needs "no such host".
  - Exit codes 124 and 125 are stated correctly (`apply.py:872`, `apply.py:525`).
- This only matters to someone matching real error strings by hand. Grade it Medium rather than Note, because the set of strings that qualify is the condition.

## Notes (N)

- **N-1.** Text, line 19: "(a watcher piece also gets `drift`, 'the approval cannot be read...', when the Approved value cannot be read, unless its story's own `approved` row is `verified`)". The `approved_here` exception returns before the value is read (`apply.py:708-709`). It therefore covers a readable Approved value too, not only the unreadable one. Line 10 states the exception in general, so no condition is lost.
- **N-2.** Text, line 31: "the two reads of the whole board (one before the rows, one for the count rule)".
  - Those two are the uncaught ones (`apply.py:1079` and `apply.py:998`).
  - A board-kind row for a story with no known item id also reads the whole board (`apply.py:148-152`, `apply.py:168-169`). That read happens inside a row and is journaled `failed` (`apply.py:395-402`).
  - The sentence is about the uncaught reads, so nothing a reader would act on changes.
- **N-3.** Text, line 31: "A board read that fails after three tries is not caught: `apply` exits 3 with `E-ITER-GH-READ`". The "field values cut off after the first page" error is also uncaught and also ends as exit 3 with `E-ITER-GH-READ` (`snapshot.py:185-192`). The text names only the three-tries cause.

## What held (compared and found equal)

**Constraints, lines 7 to 12**
- Line 7:
  - The eight kinds match `EXECUTED` (`apply.py:284-294`).
  - The blocked-by kinds are refused with `E-ITER-KIND-NOT-APPROVED` (`apply.py:35`, `apply.py:88-94`).
  - Only `--approved` writes (`iterplan.py:2381-2391`).
- Line 8:
  - The dry run makes no staleness check (`iterplan.py:2381-2389`).
  - Each row's issue is read fresh before its write (`apply.py:405`, `apply.py:423`).
  - A repeat needs no new `live`, because the stale checks compare unchanged files (`apply.py:69-84`).
- Line 9:
  - Write-only-at-plan-time-value matches `decide` (`apply.py:208-216`).
  - Status `Backlog` matches `writeplan.py:409`.
  - The `assignee-remove` login matches `apply.py:187-189`.
  - The `move` ruling's iteration row is the one over-write exception (`writeplan.py:483-522`).
  - The `assignee-remove` ruling rows match `writeplan.py:277-300`.
- Line 10:
  - The "already-correct, no call" path and the drift detail text match `apply.py:432-448`.
  - The `approved` row read-again path matches `apply.py:477-488`.
  - The third-and-later-run walk-through holds: the `approved` row's state `already-correct` makes `approved_here` false (`apply.py:699`), so the pieces and the `approved` row go to drift. The exit is `E-ITER-WRITE-DRIFT` (`apply.py:1050-1055`), and `ends_11` fails on any `drift` row (`state.py:901`).
  - The `approved` row with earlier state `already-correct` has no read-only branch (`apply.py:477-499`).
- Line 11, guard conditions (a) to (g) (`gh.py:661-755`):
  - `blocks approved == "no"` for left-alone rows, the whole-second rule, `unknown` Approved value, approver rule, owner not writer, kind on, blockers, prerequisites, blocker read, and assignees exactly the owner.
  - The first refusal is journaled `failed` (`apply.py:510-513`).
  - The clock wait is bounded (`apply.py:312-315`, `apply.py:569-581`).
  - The pre-guard order is closed issue, then drift for an already-approved or unreadable Approved value, then required-row state, then plan-marked restricted (`apply.py:407-415`, `apply.py:489-508`).
- Line 12:
  - Journal `detail` goes through `render.untrusted_title` (`journal.py:39`).
  - The log, dry run, restricted-writes and ready-check text paths match (`apply.py:377-381`, `apply.py:257-263`, `apply.py:943`, `readycheck.py:383`).
  - The observed and desired columns fold whitespace through `snapshot.cell` (`snapshot.py:57-59`, `apply.py:318-320`).

**Order, lines 16 to 21**
- Line 16:
  - `E-ITER-LIVE-STALE` exit 4 and the "newest live read later than the approval" check match.
  - The whole-file `rulings.tsv` digest matches (`live.py:349-355`, `live.py:416-428`).
  - The list of reasons `apply-plan.tsv` counts as stale matches `qa.py:62-81`.
- Line 17: the dry run reads the issue of each row whose kind is not switched off, and the value only when the issue is open (`apply.py:231-247`). The missing-plan stop is exit 1, status `failed`, no code (`iterplan.py:2372-2378`).
- Line 18:
  - The order of checks matches `apply.py:60-95` followed by `project_of` (`apply.py:948-959`).
  - Codes and exits match: `REVIEW-CAP` 5, `PROJECT-FIELD` 2, `GH-READ` 3.
  - A refusal writes nothing to GitHub, the journal or the log, because `project_of` runs before the first `log` call (`apply.py:1066-1067`).
- Line 19:
  - Skipped rows are logged "not run" (`apply.py:1072-1073`).
  - Rows run in plan order.
  - Required rows are looked at in plan order (`apply.py:384-393`).
  - `restricted` and `skipped-closed` are inherited; any other non-good state gives `failed`.
  - The closed-issue and approved-since-planning checks come first (`apply.py:407-422`).
- Line 20:
  - The skip words, `blocked` as the last check, and the reasons for stories left to a person match (`readycheck.py:146-194`, `readycheck.py:342-357`).
  - The `already-correct` reason text matches.
  - The "approval line left out approved" reason matches.
  - The `plan-writes` reasons fallback matches.
- Line 21: the `ends_11` conditions and `status --final` behaviour match (`state.py:858-913`, `closeout.py:222-261`, `closeout.py:463-490`).

**Journal states, line 25**
- The state list equals the schema's closed list (`tsv-schemas.json:627-636`).
- `left-alone` precedence in `decide` matches.
- `restricted` via 403 or 404 or the plan flag, with dependants inheriting, matches.
- The four failed-before-call cases match (`apply.py:762-795`).
- The wrapper refusal ending the row `failed` with the code in the detail matches (`apply.py:398-402`).
- `_landed` outcomes match (`apply.py:800-851`).
- `resume` settling rules and the `unknown` becoming `drift` match (`apply.py:647-681`).
- The timeout rule (124 or 125, re-read, never repeated) matches (`apply.py:872-895`).

**Counts and exit codes, lines 29 to 31, and Not built, line 35**
- Count rule per target, with `selection.iteration_moves` equal to the text's "latest of exclude, move, include is a move to a title not a person" (`selection.py:80-89`).
- Subtraction reasons logged per key (`apply.py:1005-1020`).
- Exit 0 and exit 1 rules, with `FAILED` winning over `DRIFT` and its message counting the drifted rows (`apply.py:1037-1056`).
- `ready-check` exit 1 and its message (`iterplan.py:2431-2442`).
- `restricted-writes.md` content and timing (`apply.py:918-945`, `apply.py:1092-1094`).
- Not-built verbs and targets:
  - `pull --refresh` exits 2.
  - `prepare place` and `prs` exit 2 and belong to no wave.
  - `pairs --new` is not built.
  - The `handoffs` and `refresh` targets are unbuilt (`vocabulary.json:373-376`).
  - Waves 8 and 12 are the unbuilt waves (`vocabulary.json:299-302`).

## Not verified or not read

- "Publication and messages" as the names of wave 12, and "handoffs" as the name of wave 8. Only the wave numbers and verb names are in the code.
- Any behaviour of a call that times out but still returns a parseable assignee list on stdout. I read `_landed` and `timed_out`, but did not trace that case.
- I did not read these files in full: `keys.py`, `rulings.py`, `planrecord.py`, `release-pieces.json` (only the fields grepped), and the rest of `snapshot.py`, `intake.py`, `review.py`, `closeout.py` and `qa.py`. I read only the functions the text's sentences reach, and no sentence needed more.
- I did not open `.dev/`, `tests/` or any design document.
