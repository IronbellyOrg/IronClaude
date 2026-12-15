<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer-1, sonnet analyzer) -->
<!-- Merge date: 2026-12-08T16:50:00Z -->

# Merged reviewer verdict, UC-1 pre, plan TASK-WF-issueSummary-20261208-160723

<!-- Source: Base (original, modified) — header restructured into a merged header; verdict wording from Variant 3 and Variant 2 headers — merged per Change #1 -->

Plan = `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/TASK-WF-issueSummary-20261208-160723.md` (cited below as `plan:N`).

- Merge method: adversarial (sc-adversarial-protocol Mode A).
- Source cards: `reviewer-1-card.md` (sonnet analyzer), `reviewer-2-card.md` (haiku qa), `reviewer-3-card.md` (opus refactorer).
- Calibrated confidences: 0.80 / 0.82 / 0.77. The calibrator's class is opus, the same class as reviewer 3, so calibrator diversity is degraded for reviewer 3.
- Convergence: 1.00 on 18 diff points. Status BLOCKED_BY_INVARIANTS on INV-001 (see "Not settled by the debate").
- Base variant: reviewer-1.
- Verdict: FAIL, 3 blocking findings (MF-1, MF-2, MF-3).
- Best-practice grade: 3/5.
- Grading rule: a finding is blocking only if correcting it changes a named decision, a required deliverable is missing, or running the plan would lose data or act outside scope; otherwise it is medium (a real defect, but nothing named rests on it) or note (wording or form only).

## Findings

<!-- Source: Base (original, modified) — F1 kept; full hit list and fix options from Variant 3 F1 and Variant 2 F1 — merged per Change #2 -->
- **MF-1, blocking (Decision).** Claim: the free-gate grep for deleted helper names cannot come back clean on a correct tree, so Task 1's criterion 1 fails and plan line 31 then says to stop and not start the paid run.
  - Citations: `plan:31`, `plan:36`; `tests/paid/test_terminal_asks_real.py:152`; `tests/paid/test_harness.py:1606, 1686, 1769, 1770, 1786, 1962, 2003, 2097, 2120`; `tests/skills/test_confirmation_channels.py:125` (`relay_counts`) and `:240` (`relay_count`); binary `__pycache__` matches also come back.
  - Detail: `delivery_seconds` is a live case-notes key (`test_terminal_asks_real.py:152`) that Task 3 itself reads, and the free tests assert that the deleted names are absent (for example `assert "relay_count" not in source`). The plan's grep was re-run in the debate and these hits were confirmed.
  - Source findings: R1-F1, R2-F1, R3-F1.
  - Fix, best option first: (1) check that the deleted helpers are no longer defined or called in `tests/paid/*.py` (a definitions-and-calls check, not every occurrence of the names); (2) list the expected hits in the plan; (3) rely on the existing pin tests, with the caveat (INV-010) that they read only `test_terminal_asks_real` and do not cover `timing.py`. Warning: an executor must not "fix" `:152`, because it is a live key that Task 3 reads.

<!-- Source: Base (original, modified) — F2 kept; free-gate-stop branch from Variant 2 F2, forbidden-rerun reason from Variant 3 F2, INV-011 context and fault-finder dissent from the invariant probe — merged per Change #3 -->
- **MF-2, blocking (Decision).** Claim: Task 1's evidence criteria are unconditional, so a correct run that records a legitimate C4 FAIL, or that stops at the free gate, cannot pass Task 1, and the only way to pass would be a rerun the spec forbids.
  - Citations: `plan:23`, `plan:36`, `plan:37`, `plan:38`, `plan:46`, `plan:62`; `tests/paid/test_terminal_asks_real.py:164, 504, 508-510, 522-537, 544`; `tests/paid/harness.py:654-655`; `design-spec.md:464`.
  - Detail: `plan:37` requires `run-1.log`, `relay-messages.txt`, `titles/at-ask-*`, `titles/at-end-*` and both sweep results, with no condition. Those files are written at `test_terminal_asks_real.py:164, 508-510, 544`, after the assertions at `:504` and `:522-537`. A free-gate stop, which `plan:36` permits, leaves no `run-1.log` for Task 2 (`plan:46`) or for Task 3's seven rows (`plan:62`). Passing would need a rerun for captures, which the spec forbids (`plan:23`; `design-spec.md:464`). The same pattern applies to `plan:38` ("no transcript names Opus"), which cannot be met on a legitimate Opus stop that Task 2 records (INV-011).
  - Dissent: the fault-finder judged this finding only weakly blocking ("strictly MEDIUM unless the review loop forces a forbidden rerun"). All three advocates graded it blocking, on the scope rule (`plan:23`, `design-spec.md:464`) and because Task 2 would read a missing `run-1.log` (`plan:46`). The consensus grade stands.
  - Source findings: R1-F2, R2-F2, R3-F2.
  - Fix: make `plan:37` and `plan:38` conditional ("present, or their absence recorded with the outcome that prevented them"), and add "if halted at the free gate, Tasks 2-5 record not reached".

<!-- Source: Base (original, modified) — F4 grade raised from MAJOR (not blocking) to blocking; evidence from Variant 2 F3, Variant 3 F4 and Round 2 — merged per Change #4 -->
- **MF-3, blocking (Decision).** Claim: when C4 settles in attempt 2, its captures land in `attempt-2/` under a new Run id, but Task 3 and Task 4 read only the top-level folders, so the U3 gate would be closed as "deferred" although complete captures exist.
  - Citations: `plan:20`, `plan:46`, `plan:59`, `plan:70`; `tests/paid/test_terminal_asks_real.py:84-85, 92`; `tests/paid/harness.py:368-375, 671-672, 707-708`; `design-spec.md:367, 376`.
  - Detail: "deferred" closes U3 (`design-spec.md:367, 376`), and this run is the single rerun (`plan:20`), so a wrong "deferred" changes a named decision. A harness halt in C0-C3 skips C4 (`test_terminal_asks_real.py:84-85, 92`), so C4's only captures then land in `attempt-2/` under a new Run id (`harness.py:368-375, 671-672, 707-708`). `plan:70` never names which Run id to check. Caveat (INV-003): attempt 2 happens only after a `tests/paid` fix, so a halt caused by model behaviour has no rerun route.
  - Source findings: R1-F4, R2-F3, R3-F4.
  - Fix: read the attempt that ran C4, and name its Run id (taken from the command recorded in `sweeps/run/result.json`).

<!-- Source: Base (original, modified) — F3 grade lowered from blocking (Missing) to medium; evidence from Variant 3 F5 and Rounds 1 and 2 — merged per Change #5 -->
- **MF-4, medium.** Claim: Task 3 asks for values the harness does not save, and it has no "not recorded" fallback.
  - Citations: `plan:59`, `plan:62-64`; `tests/paid/test_terminal_asks_real.py:72, 111, 129, 131-139, 158-163, 523`; `tests/paid/harness.py:750-771`; `design-spec.md:481-482`.
  - Detail: the case notes hold `relay_message_ids`, `mailbox_seconds` and `delivery_seconds`. The ledger row's `delivery` and `receipt` appear only in assertion messages, and the ledger `asks.json` lives in a pytest temp folder (`test_terminal_asks_real.py:72, 111`), which may be rotated away. C4 saves only `push_seconds` (`:523`), not the V2 push message `type`, and V3 cannot be filled on a passing case. The push message and the transport ids can be recovered from the transcripts the harness copies (`harness.py:766-771`). It is medium, not blocking, because `plan:62-64` do not require these values and V2/V3 are UNVERIFIED items under `design-spec.md:481-482`, not gates.
  - Source findings: R1-F3, R3-F5.
  - Fix: copy `asks.json` into `./artifacts/paid-run/` straight after each attempt, or let Task 3 write "not recorded".

<!-- Source: Base (original, modified) — F5 kept; one sentence added from INV-005 — merged per Change #6 -->
- **MF-5, medium.** Claim: the plan does not say how to compute the cost per attempt and the cumulative cost.
  - Citations: `plan:59`; `tests/paid/harness.py:726-730, 752, 773-782`; `tests/paid/test_terminal_asks_real.py:90`.
  - Detail: with carried-over `IRONCLAUDE_PAID_SPENT_*`, `total_usd` in attempt 2 already includes attempt 1; the per-attempt cost is a subtraction, and the cumulative cost is the last case JSON, not a sum. In addition, a failed case skips the end-of-case budget check (`test_terminal_asks_real.py:90`) and teardown does no final check (`harness.py:773-782`), so the totals undercount (INV-005).
  - Source findings: R1-F5.
  - Fix: state both rules.

<!-- Source: Base (original, modified) — F6 kept; design inconsistency from Round 1 and INV-002 context added — merged per Change #7 -->
- **MF-6, medium.** Claim: the gate outcome set at `plan:70` is not closed over design 5.6.
  - Citations: `plan:70`; `design-spec.md:367, 376`; `tests/paid/test_terminal_asks_real.py:504, 508, 544`.
  - Detail: a complete capture where the title prefix did not survive fits none of "open", "deferred" and "not reproduced". `design-spec.md:367` and `:376` themselves differ on what a complete capture with no actionable row means. A C4 assertion FAIL deterministically gives "deferred" (INV-002); that is the design's own rule, so the finding stays medium.
  - Source findings: R1-F6.
  - Fix: add an outcome or map the case to an existing one.

<!-- Source: Variant 3 (reviewer-3), Finding F3 — merged per Change #8 -->
- **MF-7, medium.** Claim: the plan names no approver for attempt 2 and no merge route for a `tests/paid` fix, although design 8.5 lists "one paid rerun" as a decision the implementer may not change without asking.
  - Citations: `design-spec.md:499`; `plan:20`, `plan:21`, `plan:46`, `plan:50`; `source.md:11, 15`.
  - Detail: attempt 2 stays inside the one-rerun limit (`plan:20, 46`) and inside scope (`source.md:11, 15`; `plan:21, 50`). Only the approver and the merge route for a `tests/paid` fix are missing, so nothing named rests on it.
  - Source findings: R3-F3.
  - Fix: name the approver and the PR route for a `tests/paid` fix.

<!-- Source: Base (original, modified) — F7 kept; `.gitignore:256` from Variant 3 F6 and INV-009 context added — merged per Change #9 -->
- **MF-8, note.** Claim: the sweep captures write `.dev/sweeps/paid-run-default` and `.dev/sweeps/paid-run-run` under the repository, outside `./artifacts/`, and the plan never mentions it (design-acknowledged).
  - Citations: `tests/paid/harness.py:702, 715`; `.gitignore:256`.
  - Detail: `.dev/sweeps/` is gitignored (`.gitignore:256`). Attempt 2 overwrites the same report folders (INV-009); `result.json` keeps the JSON output.
  - Source findings: R1-F7, R3-F6.
  - Fix: one line in Task 1.

<!-- Source: Variant 3 (reviewer-3), Finding F7 — merged per Change #10 -->
- **MF-9, note.** Claim: `uv run pytest tests/paid --collect-only -q` lists every test in `tests/paid`, not seven; the criterion means the seven `test_terminal_asks_real.py::test_c*` items.
  - Citations: `plan:31`, `plan:36`.
  - Source findings: R3-F7.
  - Fix: name the seven `test_terminal_asks_real.py::test_c*` items in the criterion.

<!-- Source: Variant 3 (reviewer-3), Finding F8 — merged per Change #11 -->
- **MF-10, note.** Claim: Task 2's acceptance names three helper callers as if the fix will touch them, although the fix target is unknown in advance.
  - Citations: `plan:51`.
  - Source findings: R3-F8.
  - Fix: word the criterion so it does not presume which callers the fix touches.

<!-- Source: Variant 2 (reviewer-2), coverage verdict INF-007 — merged per Change #12 -->
- **MF-11, note.** Claim: Task 2's third criterion and Task 3 do not account for all four preservation obligations, particularly concurrency; this is a coverage weakness, not evidence that checks were removed.
  - Citations: `source.md:29`; `plan:51`.
  - Detail: the weakness is small, because `uv run pytest tests/paid -q` (`plan:51`) runs the pin tests; reviewer 2's advocate conceded this.
  - Source findings: R2-COV-INF-007.
  - Fix: name the four preservation obligations in Task 2's third criterion.

## Checked and found sound

<!-- Source: Base (original) -->
Line citations in the plan match the files (cases at 261, 314, 368, 408, 458, 548, 649; `delivered_within_limit` 118; `wait_relay` 622; `mailbox_arrival` timing.py:356; `DELIVERY_LIMIT_S` harness.py:52; `SPENT_*` 728-729; capture helpers 633, 659, 691). The five budget override names match `tests/paid/budget.py:45-49`; a failed-case limit of 7 or more means a recorded FAIL never halts the suite. Both switches are required for the paid run. The evidence-folder fixture reads an absolute path.

## Coverage verdicts

<!-- Source: Base (original, modified) — restructured into a table; INF-001..004 from the base, INF-001 and INF-005..008 from Variant 2, INF-002, INF-004 and INF-008 from Variant 3 — merged per Change #13 -->

| INF id | Merged verdict | Sources | Resting findings |
|--------|----------------|---------|------------------|
| INF-001 | constraint-only (the Constraints bullet; no task-level acceptance check for avoiding duplicate work) | reviewer-1, reviewer-2 | none |
| INF-002 | partial (Tasks 1 and 5; MF-1 stops the only paid run before any spend) | reviewer-1, reviewer-3 | MF-1, MF-2, MF-3 |
| INF-003 | mapped (Task 5) | reviewer-1 | MF-4 (Task 3's table), MF-2 |
| INF-004 | mapped (Constraints, Task 2 and Task 4 criteria) | reviewer-1, reviewer-3 | none |
| INF-005 | mapped | reviewer-2 | none |
| INF-006 | mapped | reviewer-2 | none |
| INF-007 | partial | reviewer-2 | MF-11 (note) |
| INF-008 | mapped | reviewer-2, reviewer-3 | none |

Union coverage: 5 mapped, 2 partial, 1 constraint-only.

Best-practice grade: 3/5. All three cards gave 3, and the debate found no reason to change it.

## Not settled by the debate

<!-- Source: Invariant probe, INV-001 (not from any card) — merged per Change #14 -->
**INV-001 (HIGH, UNADDRESSED).** The paid run at `plan:33` is assumed to run to its end with its teardown always running. The run lasts well over an hour (C3 alone takes 90 seconds plus three 300-second scans, `tests/paid/test_terminal_asks_real.py:415-430`, and C1, C2 and C4 have delivery waits of up to 600 seconds plus grace), while a foreground executor shell call is capped at 600 seconds. A killed pytest does not run the fixture's `finally` (`test_terminal_asks_real.py:77-78`) or the teardown (`tests/paid/harness.py:773-782`), which leaves the "Loop forever" coordinator (`harness.py:91`), the real C5 automation and the scratch worktree running. The plan says nothing about running the paid command in the background, about a time limit, or about a check for leftovers afterwards.

- Proposed grade: blocking (the plan would act outside its scope), proposed by the fault-finder. The advocates did not test this grade, and it is flagged for review.
- It is not counted among the surviving findings above.
- Suggested fix: add a plan line saying to run the paid command in the background, wait for it to finish, and check after the run that no `ironclaude-ask-net-c5-*` automation, scratch worktree or paid coordinator terminal remains.

## Changes not made

<!-- Source: Refactoring plan, "Changes NOT Being Made" table -->
- Reviewer 2's Drift/Authorized taxonomy labels (S-002) were not used: that taxonomy is for UC-2 post-execution reviews, and reviewer 2's advocate conceded the label is the wrong form.
- Reviewer 3's dual grade scale ("MAJOR, Medium") (S-002) was not used: it conflicts with itself, so the merged output uses only the final grade.
- Reviewer 3 F5's citation `harness.py:325` (C-004) was not used: it is the ledger path, not where the row is read; the read sites are `test_terminal_asks_real.py:111, 129`.
- Reviewer 3's "relay_counts" wording for `test_confirmation_channels.py:240` (C-001) was not used: `:240` holds `relay_count`, as corrected in MF-1.
- Raising MF-6 toward blocking (INV-002, fault-finder) was not done: "deferred" on a failed capture is the design's own rule (`design-spec.md:367`), nothing in the plan changes it, and it stays medium.
- INV-004, INV-006, INV-008 and INV-010 were not added as findings: they are LOW items from the probe and are mentioned only where they qualify a merged finding.
