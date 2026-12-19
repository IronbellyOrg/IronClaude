# Round 1 statement, advocate 2 (variant 2, qa)

Root: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb. All line numbers below were Read live in this round.

## Position summary

Variant 2 is the only card that ran the dispatcher against failure inputs instead of reading it for shape. It found three runtime defects in `dispatch.py` that the other two cards miss or downgrade. I confirmed each against the live code:

- The 270 s cap is checked once per repo, before config generation, first-run and `_precheck`. `_run_child` then always passes the full 255 s (`dispatch.py:398`, `dispatch.py:411-417`, `dispatch.py:432`, `dispatch.py:316`, `dispatch.py:439`).
- A child killed by a signal never counts as "killed". `runner.py:122-130` returns `timed_out=False` with a negative return code. `dispatch.py:318` and `dispatch.py:449` only treat `timed_out` as killed.
- `since = now()` keeps fractions of a second (`dispatch.py:359`). Entry timestamps are stored through `format_utc`, which cuts to whole seconds (`predicates.py:57`, `record.py:292`). The comparison at `dispatch.py:229` can therefore miss an entry made later in the same second.

Variant 2 is wrong on one point. It missed the stale runbook (C-003), which Variant 3 found and I confirmed. Its FAIL verdict stands on D1 to D3 alone. Variant 3's runbook finding is a second, independent reason for FAIL.

## Steelman

**Variant 1 (analyzer).** It is the most honest card about what it did not read. It tags 11 rows `[INFERRED]` and states 0.6 confidence, so a reader knows how far to trust it. It was the only card to check that the guard mirror is byte-identical, using blob ids. It was the only one to spot the stale R11 row and the old ledger path in `requirements.md`. Its trace of the R36 removal is the cleanest of the three, and it correctly says R36 is authorized, not drift. Its call on T9 (the warning is suppressed when the account is excluded) is a precise code reading that the other two skipped. If the question is "did we build what the plan said", Variant 1 gives a careful, bounded answer.

**Variant 3 (refactorer).** It looked beyond the diff. It saw that the manual-fallback runbook now describes a config the loader rejects, and it asked whether the host's real config still loads. It did a full safety scan (writers, subprocess use). It noticed the contract gap in `complete.py` where `outcome:` inside the result file is ignored. It also gave the cap finding a fair operational frame: overlapping sweeps are caught by `flock -n` and the loop lock, so the failure is a skipped tick, not a double launch. That frame is the strongest argument for rating the cap issue below HIGH.

## Per-point findings

| point id | level | winner variant | confidence | evidence path:line |
|---|---|---|---|---|
| X-001 (T23 cap met?) | L3 | V2 (partial) | 85 | `dispatch.py:398` is the only deadline check and it comes before `ensure_config`/`first_run` (`:411-417`) and `_precheck` (`:432`). `:439` and `:316` start a child with a full 255 s. V1 "met" is wrong. V3 "partial" is right but sees only the overrun. |
| X-002 (T26 docs met?) | L3 | V3 | 88 | `docs/designs/issue-watcher-setup.md:77,94,137,161-163,182` still carry `issue-watch:approved`. `:721` calls those sections a valid fallback. `docs/designs/issue-watcher.md:138` still lists `labels.approval`. `cycle.py:251-253` rejects the key. V2 cites only `issue-watcher.md:944`, which is correct, but missed the setup runbook. |
| X-003 (T9 warning) | L2 | V1 (unverified, plausible) | 55 | I did not re-read `cli.py:220-224`. This is a low-impact warning. I defer to V1, which read the line. |
| X-004 (T11 spec-judgment test) | L2 | V1/V3 slightly | 60 | `tests/issue_pipeline/test_brief.py:88-95` passes the route in. `:97-106` pins the worker instruction text. The judgment is a prompt rule for a model worker, so a code test cannot run it. Plan line 194 says "a test shows", so V2's gap is real but "regression" overstates it. A fair class is Note or a Medium test gap. |
| X-005 (T28 record complete) | L1 | V1 (unverified) | 55 | I did not re-read `requirements.md:42,70`. V3 independently reads :57 as correct. Doc-hygiene only. |
| X-006 (run-all exit 1) | L1 | tie | 70 | `.../issue-watcher.md:950` documents exit 1 in the docs. This is not a defect. V1's "Note drift" is harmless and V2/V3 are also fine. |
| X-007 (severity of the cap) | L3 | V2 on HIGH, with a caveat | 70 | `dispatch.py:316,398,439`. The plan text (line 331, 336) says "total loop cap". Doc `issue-watcher.md:950` rewrote the rule to "stops starting children". That rewrite weakens the plan and no owner decision is recorded. V3 is right that a skipped tick is the result, not a double launch. HIGH is defensible because it is a spec departure that is also hidden in the docs. Medium is defensible on impact. I put it at HIGH-to-MEDIUM. |
| U-001 (signal-killed child) | L3 | V2 | 90 | `runner.py:122-130` (`timed_out=False`, negative `returncode`). `dispatch.py:318,447-450`. A negative-return child with no `launched:` line skips the store check. `test_dispatch.py:225-276` covers only `timed_out=True`. |
| U-002 (fractional `since`) | L3 | V2 | 80 | `dispatch.py:229` (`pending_at >= since`), `:359`, `record.py:292`, `predicates.py:50-57`. A fraction on `since` with a whole-second `pending_at` can mark a same-second entry as older. The test uses +10 s (`test_dispatch.py:229`) and never reaches the boundary. Impact is narrow (needs a kill in the same second). |
| U-003 (host config may not load) | L3 | V3 | 70 | `cycle.py:248-254` rejects a changed `labels.approval`. The host file was not read by anyone. The risk is real and unverified, so it needs a check, not a verdict. |
| U-004 (`outcome:` in result ignored) | L3 | V3 | 75 | `complete.py:150` checks only key names (`["outcome","artifacts","pull_request"]`). `:180-181` validates the CLI argument only. The result file's value is never compared. It fails toward a Status move only when the caller passes `succeeded`. |
| U-005 (repo name not validated, no `O_NOFOLLOW`) | L3 | V3 | 60 | `dispatch.py:251-252` opens with no `O_NOFOLLOW`. Low risk. The name comes from the local Orca registry. |
| U-006 (unrelated untracked files) | L1 | V1/V3 | 80 | This is a diff-hygiene point. Not a code defect. |
| C-002 (dispatcher defects) | L3 | V2 | 88 | See X-001, U-001, U-002. V1 found none. V3 found only the deadline. |
| C-003 (doc state) | L3 | V3 | 88 | See X-002. A fail-closed failure, but an operator who follows the runbook never gets a working approval. |

## Shared assumption responses

- **A-001: QUALIFY.** R36 is a stated owner decision, so missing value-time code is not a deviation. But the safety effect (nothing stops a Pipeline raised after approval except the closed gate) is a decision the owner has to carry forward, as V1 notes. The doc at `issue-watcher.md:966` already says so.
- **A-002: QUALIFY.** The uncommitted tree can serve as the review target only because every card read the live file. Cross-session untracked files (U-006) show the tree is not isolated, so a citation can age. This does not change any finding I confirmed.
- **A-003: REJECT.** A ledger row cannot stand in for an unread file. V1 and V3 showed this: the ledger said T26 was met, and the live runbook says otherwise. Unread tasks should be reported as unverified, not met.

## Concessions

- V2 missed the stale runbook (C-003/X-002). It cites `issue-watcher.md:944` for T26 and never opened `issue-watcher-setup.md`. The T26 "met" is wrong, and a task is "partially" until that is fixed.
- V2 raised D4 (T11) to "Regression, Blocking". The judgment is a worker prompt rule, not code, and the test at `test_brief.py:97-106` pins that rule. Medium or Note is the right class.
- U-002 needs a same-second kill to matter. HIGH for D3 is too high. Medium is better.
- V2 rated the cap HIGH without weighing that `flock -n` and the loop lock turn an overlap into a skipped tick (V3's point).
- V2 was wrong to omit the safety scan and the check of whether the host config loads. V3 is stronger on both.
- V2 did not read `cli.py:220-224` or `requirements.md`, so I defer to V1 on X-003 and X-005.
