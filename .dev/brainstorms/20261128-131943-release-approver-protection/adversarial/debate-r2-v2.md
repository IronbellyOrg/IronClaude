# Debate Round 2: Variant 2 (refactorer), rebuttal

## 1. Responses

**To V1's Round 2 proposals**
- **Check inside `release()`, keyword-only `approvals_dir`, `issue`, `plan_hash`: AGREE.** This is my Round 1 position. `release()` is at `release.py:38`; V1 dropped `release_with_approval`.
- **Row check before `os.open`, refuse `approval-revoked`, keep the file: AGREE** (C-006).
- **Drop the empty-evidence clause: AGREE.** I called it a guess in Round 1.
- **Skip the lock: AGREE**, with the reason below.
- **Four-group test plan: AGREE**, plus one change (see C-010).
- **"My guard comment edit buys nothing": CONCEDE.** It forces two byte-identical copies and a review for no behaviour change. I drop FR-comment-edit; the decision record and the owner question stay.

**To V3's criticisms (V3 text is truncated: C-004 rest, C-005, C-006, C-010, C-012 and X-001 to X-003 were never delivered; I answer only what is on disk).**
- "Fallback re-admits the shortcut": already conceded in Round 1. The event-time rule needs `EVENTS_JQ` (`github.py:57-60`) widened, which is a second module.

## 2. Updated view of the others

V1 is now the right base: smaller than my original, and it took my "check in `release()`" point. V3 is right on the end-to-end chain test and on C-006. Its lock fails on its own A-007 (a revoke after release does not retract). Its contention test and exit-75 path are growth.

## 3. New evidence

`FileStore.lock()` is public (`record.py:381`, interface at `:327`), but a release-side caller would still have to rebuild the `_locked` precheck and map three error types. That is about 12 lines and a new failure word for a window of microseconds that A-007 already says the semantics ignore. I confirmed `_is_allowed_actor` is the single shared policy (`stage_predicates.py:130`, called at `:180` and `:208`).

## 4. FINAL positions

**(a) C-002.** Check inside `release()` itself, required keyword arguments. One entry point, no unchecked sibling.

**(b) C-004.** I agree with V1: no lock, record it as a limit. A revoke one instant before `os.open` is the same event as one just after, because revocation after release does not retract. V3's wish for a lock is answered by writing that limit down in the docs ("revoking after release does not retract; a revoke racing the release can lose"). If the owner insists, V1's `approval_guard` alias is the cheap route.

**(c) C-010.** V1's four groups: release matrix (including revoked row with `.ok` present), predicate (non-approver assignee refused on both channels, listed approver passes), guard end-to-end chain (V3), docs-marker test. I add one line: the fixture audit (V1 named the lines in `test_stage_predicates.py`) is an implementation step, not a test group. My history cases and the lock tests are dropped.

**(d) C-003.** Approvers-file-only ships now. Part of the event-time idea should survive, but only as a recorded follow-up in the decision record and the owner-facing note, not as code. Reason: it keeps assignees working without a hand-maintained list, but it needs the widened events projection and has the legacy fallback problem (X-003).

Owner-facing choice text (two sentences): "Only people on the approvers list can approve a plan; being the issue's assignee no longer counts, because anyone with triage rights can change the assignee after the fact. If you would rather keep assignees working, a later change can check who was assigned at the time of approval, but it needs a wider GitHub events read and tests, so I have not done it here."
- Yes (approvers file only): ships as described; add your numeric id to the approvers file first.
- No (keep assignees): the event-time rule becomes a separate issue; this change would hold until it is sized.

**Assumptions**
- **A-002:** QUALIFY. A row is the coordinator's record after its own check; same-user forgery is a stated limit.
- **A-003:** ACCEPT. `_real_dir` requires store owner equal to caller; state it in the spec.
- **A-004:** QUALIFY. The helper checks only the key it is given; a stale but active hash passes; list it as a limit.
- **A-005:** QUALIFY. The file must exist (`cli.py:274`); its contents on the live host are UNVERIFIED, so the `stage-status` pre-deploy check is a precondition.

## Not verified
I did not run any code. I re-read the symbol locations above with a search only; the lock cost estimate is from V1's reading of `record.py:380-419`, not re-derived.
