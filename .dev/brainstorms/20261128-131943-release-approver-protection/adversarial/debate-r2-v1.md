# Debate Round 2: Variant 1 (architect), rebuttal

## 1. Response to Round 1 criticisms of V1

- **"release() stays unchecked" (V2, V3): CONCEDE.** Only `cli.py` and the tests call `release()` (diff-analysis A-006). A second function protects the CLI path only and leaves a live bypass for any importer. My "seam" argument has no requester. Check inside `release()`: required keyword arguments `approvals_dir`, `issue`, `plan_hash`; stage fixed to the plan stage.
- **"No check on an existing .ok" (V3, C-006): CONCEDE.** Run the row check before the `os.open`, so a repeat call with a revoked row refuses with `approval-revoked`. Do not delete the file. Cost: two lines in the same function.
- **"No lock, so a revoke can interleave" (V3, C-004): COUNTER, see 3(b).**
- **"Empty-evidence refusal is a guess" (V2): CONCEDE.** Drop FR-2's empty-evidence clause. Refuse only on `no-row` and `revoked`; any other row state passes.
- **"Fixture audit untraced" (V2, V3): CONCEDE as a task, not a design change.** It is an implementation step, listed in the test plan below.
- **"Approvers-file-only is a behaviour change": STAND, no change.** The file must exist (`cli.py:274`). V2 itself conceded the assignee history is unreadable (`EVENTS_JQ` drops the assignee, `github.py:57-60`). FR-9 (`stage-status` pre-deploy check) stays.
- **"V1 test plan is not small enough": see 3(c).**

## 2. Updated view of the others

- **V2** withdrew its event-time rule and its legacy fallback. It is now V1 plus a guard comment edit; that comment edit still buys nothing (dual-copy byte identity, extra review, no behaviour change). Its decision record and the owner question on (c) are cheap and worth keeping.
- **V3** is right on C-002, C-006 and the end-to-end chain test. Its lock is where I still disagree. Its own limit (A-007: revoking after release does not retract) removes the reason for the lock. Its contention test, symlink case and exit-75 path are scope growth.
- V3's text is incomplete: C-004 (rest), C-005, C-006, C-010, C-012 and X-001 to X-003 were not delivered (`[OMISSION]` in `debate-r1-v3.md`). I treat V3's positions on those as the earlier-attempt text, unconfirmed.

## 3. New evidence and FINAL proposals

**New evidence on the lock.** `FileStore.lock()` (`issue_watch/record.py:380-419`) is a public method: exclusive, non-blocking (`LOCK_EX | LOCK_NB`), raising `LockHeld`. `record_show` (`approval_record.py:374-386`) takes no lock, so calling it inside a held `FileStore(dir).lock()` cannot deadlock. A revoke during the hold fails with `lock-held`, because `_Guard.__enter__` is non-blocking too (`:112-120`). So a release-side caller can take the lock today with no new public API: import `FileStore, LockError, LockHeld` in `release.py`, replicate the `_locked` precheck (directory is not a symlink and is a directory, `:101-105`), and map the three errors to closed `ReleaseError` words. About 12 lines. The minimal new public API alternative is one alias in `approval_record.py`, `approval_guard = _Guard`, which gives the error mapping for free (about 3 lines).

**(a) C-002.** Check lives in `release()` itself, keyword-only required `approvals_dir`, `issue`, `plan_hash`; no second function. Evidence: the callers are `cli.py` and tests only; a sibling function leaves the primitive importable unchecked (V2 and V3 point 1).

**(b) C-004.** Do not take the lock; record it as a limit. Evidence: V3's own A-007 says a revoke after release does not retract the release, so a revoke one microsecond before `os.open` is the same event as one a microsecond after. The lock closes no property the semantics keep. It also needs a new failure mode (`lock-held`, exit 75) and a second contention test, for a control the guard calls "Best effort, not a control" (`launch-level-guard.sh:451-454`). If the owner wants it anyway, use the `approval_guard` alias: the lock is held only over `record_show` plus `os.open`, nothing else.

**(c) C-010.** Essential groups only (four):
1. `release()` matrix: no row, recorded, instructed, acked, revoked, revoked with `.ok` already present (refused, file kept), bad approvals dir.
2. Predicate: assignee who is not in the approvers file is refused on both channels (`stage_predicates.py:180`, `:208-209`); a listed approver passes.
3. Guard end-to-end chain (V3): no row blocks, row releases.
4. Docs-marker test pinning the seatbelt wording and the approver result (mine).
Dropped: lock contention, symlink variants beyond the existing `_real_dir` tests, V2's history cases, a separate CLI-contract group beyond two lines added to group 1.

## Assumptions

- **A-002:** QUALIFY. A row is the coordinator's record after its own check; same-user forgery stays a stated limit.
- **A-003:** ACCEPT. `_real_dir` (`release.py:34`) needs store owner equal to caller; state it for (b) in the spec.
- **A-004:** QUALIFY. Caller supplies issue and hash; a stale-but-active hash passes. List it under limits, no binding.
- **A-005:** QUALIFY. File exists (`cli.py:274`), contents on the live host UNVERIFIED; the `stage-status` pre-deploy check (FR-9) is a precondition.

## Not verified
I did not run the code; the lock claim rests on reading `record.py:380-419`, `approval_record.py:101-123, 374-386` and `release.py`.
