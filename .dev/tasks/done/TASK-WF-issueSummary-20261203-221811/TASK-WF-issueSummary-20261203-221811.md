---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261203-221811
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Fault test for the coordinator start path: a lost worker-start reply starts nothing twice (issue 788)

Source: ./source.md
Goal: One new test file shows that, after a lost `worker-start` reply, a second coordinator wake starts no second worker for the issue, and that recovery finds the Dispatch through the adoption row and the `by-dispatch/<dispatch_id>` pointer.

## Constraints

- Test only. Add no source code unless a new test fails because of a real gap in `src/superclaude/cli/issue_pipeline/approval_record.py` or `src/superclaude/cli/issue_pipeline/handoff.py`; in that case make the smallest fix there and say so in the task's result.
- No second per-issue store: the adoption row (`adoption-<issue>-<stage>.json` in the approvals directory) stays the one record of a start attempt.
- No live Orca call. The `worker-start` reply and the `worker-list` read-back (duties H8 and H9 in `src/superclaude/core/WORKER-CONTRACT.md`, lines 433 and 434) are simulated by calling the helpers in the order the coordinator would, with a literal Dispatch id.
- Use pytest's `tmp_path` for every directory; touch no real approvals or issue folder.

## Phase 1: A lost reply blocks a second start

## Task 1: Add the lost-reply and second-wake test in a new test file

Create `tests/issue_pipeline/test_start_fault.py`, self-contained like `tests/issue_pipeline/test_handoff_crash.py` (own `T`, `H`, `NONCE` constants, own `_fields()` for a ready `full`-level handoff of issue 788 at stage `implement`, and its own cleanup-closure sets as in `RESERVE` there). Imports: `approval_record as ar` and `handoff as ho` from `superclaude.cli.issue_pipeline`, and `pytest`.

One test, `test_a_lost_worker_start_reply_blocks_a_second_start`, walks duties H6 to H8 for one issue folder and one approvals directory (`ar.init_dir`):

- `ho.create(issue_dir, _fields())` writes the handoff; `ar.adopt_create(approvals, 788, "implement", T)` returns `created`.
- `ho.mark(issue_dir, hid, 1, "start-reserved", <closure + nonce + start_intent_id>)` is written and creates `handoff/<hid>.start-intent`.
- The reply is lost: `ar.adopt_mark(approvals, 788, "implement", "uncertain", None, T)`.
- Second wake: `ar.adopt_create(approvals, 788, "implement", T)` raises `ar.ApprovalError` with reason `uncertain-launch`; `ho.create_start_intent(issue_dir, hid)` returns `False`; a second `ho.mark(issue_dir, hid, 2, "start-reserved", <the same reservation sets>)` is refused with a `ho.HandoffError`.

Acceptance criteria:
- After the second wake the handoff is still `start-reserved` at revision 2, `execution.dispatch_id` is `None`, and exactly one `*.start-intent` file exists in `handoff/`.
- After the second wake the adoption row read with `ar.adopt_show` is still `uncertain` with `dispatch_id` `None`, and the approvals directory holds exactly one `adoption-*.json` file besides `lock` (no second per-issue store).
- `handoff/by-dispatch/` does not exist yet (nothing was read back).
- `uv run pytest tests/issue_pipeline/test_start_fault.py -v` passes, and `tests/issue_pipeline/test_approval_record.py` and `tests/issue_pipeline/test_handoff.py` still pass unchanged.

## Phase 2: Recovery finds the Dispatch without a new start

## Task 2: Add recovery through the adoption row and the by-dispatch pointer

Depends on: Task 1

In `tests/issue_pipeline/test_start_fault.py` add `test_recovery_after_a_lost_reply_finds_the_dispatch_and_starts_nothing`. It repeats the setup of Task 1 through the lost reply (share it with Task 1 through one local helper function in the same file, not a copy), then walks duty H9 as written in `src/superclaude/core/WORKER-CONTRACT.md` line 434, with a literal Dispatch id `ctx_788` standing for what `worker-list` would show:

- `ar.adopt_mark(approvals, 788, "implement", "started", "ctx_788", T)` moves the row from `uncertain` to `started`.
- `ho.mark(issue_dir, hid, 2, "coordinator-agent-started", {"execution.dispatch_id": "ctx_788", "execution.run_id": "run_788"})` writes the handoff move and, through `ho.write_dispatch_pointer`, the pointer `handoff/by-dispatch/ctx_788`.
- Recovery lookup: read `handoff/by-dispatch/ctx_788`, take its one line as the handoff id, and find that record in `ho.read_all(issue_dir)`.
- Third wake: `ar.adopt_create` raises reason `already-started`, a second `ar.adopt_mark(..., "started", "ctx_788", T)` raises reason `bad-move`, and `ho.create_start_intent` still returns `False`.

Acceptance criteria:
- The pointer file `handoff/by-dispatch/ctx_788` holds only `<hid>` and a newline, and the record found through it is the handoff of issue 788 whose `execution.dispatch_id` is `ctx_788`.
- The adoption row read with `ar.adopt_show` is `started` with `dispatch_id` `ctx_788`, so the row and the pointer name the same Dispatch.
- After the third wake there is still exactly one `*.start-intent` file and exactly one `adoption-*.json` file, so no second start happened.
- `uv run pytest tests/issue_pipeline/ -v` passes, including the two new tests; any source change made for a gap found by either test is listed in the result with the failing assertion that exposed it.
