# Refactoring Plan

## Overview
- Base variant: Variant 3 (reviewer-3, opus:refactorer), at adversarial/variant-3-original.md.
- Incorporated variants:
  - Variant 2: F2.
  - Variant 1: F1, F3, F4, F5.
  - Fault-finder: INV-006, INV-007, INV-010.
- Output: /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/reflect/pre-issueSummary-20261203080302/merged-review-card.md
- Planned changes: 14. Overall risk: Medium, because the change restructures the base into the caller's required section order.
- Review status: auto-approved (non-interactive), 2026-12-03.

## Caller's required shape of the merged card (binding)

1. A header: plan path, spec path, the three reviewers with calibrated confidence (R1 0.77, R2 0.79 with its identity unverified, R3 0.84), and the grading rule with its three reasons, (a), (b) and (c).
2. `## Earlier blockers`: M1 to M6, each with its settled status (resolved, open or regressed) and evidence.
3. `## Findings`: one unified list in the cards' per-finding shape. Each entry has:
   - id, grade, where, spec, claim, consequence;
   - evidence, with the ORIGINAL file:line citations copied VERBATIM from the raising cards' evidence fields (debate or fault-finder evidence follows after "debate:" or "fault-finder:");
   - raised by;
   - final grade and a one-line reason. For a Blocking finding, the reason names (a), (b) or (c).
4. `## Checked and found sound`.
5. `## Rejected findings`: every refuted finding or sub-claim, with the evidence that refutes it.
6. `## Unresolved disagreements`: "None", plus the recorded minority dissent.
7. `## Debate grade changes`.
8. A final line, exactly: `Counts: Blocking 2 / Medium 9 / Note 4`.
   - M1 is open and counts as one Blocking item, through finding F1.
   - The second Blocking item is F2.

Add the provenance header and `<!-- Source: ... -->` tags per the protocol.

## Planned Changes

### Change 1: Earlier blockers section (restructure; risk Medium)
Source: the debate (debate-transcript.md, Round 2 tally) and the three cards' "Earlier blockers" sections. Settled statuses:

- **M1: OPEN.** It counts as one Blocking item, entered as finding F1 below.
  - Resolved part: plan:62 has both conditions, the 120 s margin, id pairing and FAIL for an undecided outcome. This matches timing.py:185-202, store.py:197 and commands.py:18-19,52.
  - Open part: the earlier M1 also required the unit tests of the comparison (earlier merged card, M1 consequence: "Rewrite the four unit tests"). Those tests cannot reach the judgment the plan places inline in paid-only C5 (test_terminal_asks_real.py:38 `pytestmark = pytest.mark.paid_real`; plan:62,64,67).
  - All three cards first said "resolved". All three advocates settled on OPEN in Round 2.
  - Not regressed: nothing M1 had was dropped.
- **M2: resolved.** plan:60 sets BUSY_SLEEP_S = 540, an explicit 600000 ms Bash timeout, and the constant as the needle. That is the fix source.md:36 prescribes ("about 540 s").
  - Residual: F3, Medium. The stated reason is false (300 + 231 + 120 = 651 > 540). The pass share is probabilistic.
  - R2 said open, then withdrew in Round 1.
- **M3: resolved.** plan:30 cuts to the first line before the fold and keeps `_strip_marker` and the same-exchange rule (asks.py:136,142,213,234,346). Residuals: F5 and F13.
- **M4: resolved.** plan:111 makes ADMIT_USD and ADMIT_CALLS overridable; budget.py:153,158; harness.py:547-548. Residuals: F6 and F12.
- **M5: resolved.** plan:128 uses the recorded id through remove_net() or a global search for `ironclaude-ask-net-c5-*`; harness.py:441,489-491; test_harness.py:275. Residual: F15.
- **M6: resolved.** plan:123 raises the failed-case limit to at least 7 and adds a rerun with carried spend (harness.py:526-530). plan:126 requires PASS or FAIL. test_terminal_asks_real.py:84-89 counts only AssertionError. Residuals: F4, F8 and F11.

### Change 2: F1 = M1 open (keep the base's V3-F1 and recount it; risk Low)
Based on V3-F1, verbatim evidence. Debate evidence: plan:64,67; source.md:35; merged card M1 text.

- Grade: Blocking, reason (b). A required item is missing: a pure verdict function in tests/paid/timing.py that C5 calls and the five unit tests exercise (window, `delivered_at`, arrival and margin in; busy or not busy with a reason out).
- Reason (a) also applies: plan:67's acceptance "reported as not busy" cannot be met by anything the plan names.
- Fault-finder (INV-003) adds: read the ledger row with `.get`, and treat an `uncertain` row with no `delivered_at` as undecided, which means FAIL with a reason.
- Raised by: R3 (Blocking). Confirmed by R1 and R2 in Round 1. Counted as M1, not as a new finding.

### Change 3: F2 (insert V2-F2; risk Medium)
Copy V2-F2's claim, consequence and evidence VERBATIM.

- Debate evidence:
  - harness.py:550-571: save() copies only `<case>.json`, the screens and the transcripts.
  - test_terminal_asks_real.py:62,100-101: the ledger is in `suite.work`, which is outside the evidence folder, so `delivered_at` cannot be recovered after a failure.
  - plan:126 allows a C5 FAIL.
  - plan:127 has a FAIL escape for C1 only.
- Fault-finder (INV-004): collect the values in a try/finally around the C5 body after the sleep is detected. The other early exits are :138, :126-128 and :384. Use a C5-only hook, because `delivered_within_limit` is shared by C1-C4 and C6.
- Grade: Blocking, reason (a). The named acceptance checks plan:69 and plan:127 cannot be met on an outcome the plan allows. The cause is a missing step.
- Raised by: R2 (Blocking). R3 conceded in Round 1 and R1 in Round 2.

### Change 4: F3 (merge V2-F1, V1-F2 and V3-F3; base V3-F3 modified; risk Medium)
Evidence VERBATIM from all three cards' evidence fields.

- Claim: the parenthetical "longer than 300 s plus the worker lag plus the 120 s margin" is false at the plan's own 231 s lag.
- Corrected condition (fault-finder INV-001): w + U + e + 120 < 540, where:
  - w is the lag from the sleep start to the ask;
  - U is the wait for the next */5 tick, between 0 and 300 s;
  - e is the automation's delay from the tick to the `delivered_at` of the send. It includes the precheck, which has a 120 s limit (net.py:20) and a sweep of up to 110 s (relay.py:27), plus the agent start.
- So a C5 margin FAIL is possible on a working relay whenever w + e > 120.
- Correction to V3-F3: the delivery limit does not bound the sleep. Delivery is S − w + r (timing.py:60-65; test_terminal_asks_real.py:122-128), so the ceiling is about 600 + w − r, under the 600 s Bash cap. Raising S gains only a few percent.
- Consequence:
  - Correct the reasoning.
  - Have Task 8 record w, the tick phase and `delivered_at` on a margin FAIL, and classify that FAIL as a design limit.
  - Optionally note the spec's alternative ordering (start the sleep after the marker ask appears) as the only way to remove w.
- Grade: Medium. Correcting the reasoning changes no quoted number, decision or acceptance check; 540 stays (source.md:36 "about 540 s").
- Raised by: R2 (Blocking, withdrawn in Round 1), R1 (Medium), R3 (Medium).

### Change 5: F4 (base V3-F2, regraded; risk Low)
Keep V3-F2's evidence VERBATIM.

- Grade: Medium, down from Blocking.
- Reason it is not (c):
  - Transcripts are copied by session id (harness.py:568-571) and survive.
  - Skipped cases never save (test_terminal_asks_real.py:74-75,90-91).
  - What is overwritten is the earlier attempt's `<case>.json`, its screens and overlay-hashes.json (harness.py:553,561,280). That is superseded diagnostic evidence.
- Fault-finder (INV-008): each rerun repeats the full setup (harness.py:247-304).
- Raised by: R3 (Blocking, withdrawn in Round 1).

### Change 6: F5 (merge V1-F1 and V3-F10; base V3-F10 upgraded; risk Low)
Evidence VERBATIM from V1-F1 and V3-F10. Debate: asks.py:85 is the only lowercasing in the file.

- Grade: Medium, up from R3's Note.
- R3 held Blocking at about 60 percent in Round 2. The majority holds Medium, because source.md states no case rule. The clause is the plan's own, and it is fixed by adding a test.
- Raised by: R1 (Medium), R3 (Note).

### Change 7: F6 (merge V1-F3 and V3-F6; risk Low)
Evidence VERBATIM from both cards. Fault-finder INV-011.

- Grade: Medium.
- Raised by: R1 (Medium), R3 (Medium). R2's rejection of lead L3 covered only the call sites.

### Change 8: F7 (base V3-F4; risk Low)
Keep the evidence VERBATIM.

- Debate: source.md:44's own end-only rule would accept `echo sleep 240`, so some start boundary is forced, and the plan's start boundary is a forced deviation. It is still incomplete: allow a `timeout N` prefix.
- Fault-finder (INV-005): `sleep 540s`, a doubled space, `bash -c 'sleep 540'` and `(sleep 540)` also miss. Each miss is a recorded C5 FAIL, never a false PASS.
- Grade: Medium.
- Raised by: R3 (Medium). R1 and R2 had judged Task 2 sound and withdrew that.

### Change 9: F8 (base V3-F5; risk Low)
Grade: Medium (weak). R1 and R2 moved up from Note in Round 2. Raised by: R3 (Medium).

### Change 10: F9 (merge V3-F7 and V1-F5; base V3-F7 downgraded; risk Low)
Grade: Note, down from R3's Medium. The test is stated in acceptance plan:105, and only the task body at plan:101 lists fewer tests. A stub suite is feasible, because `delivered_within_limit` takes the suite as a parameter (test_terminal_asks_real.py:108-110). Raised by: R3 (Medium), R1 (Note).

### Change 11: F10 (insert V1-F4), F11 (base V3-F8), F12 (base V3-F9); risk Low
Each is a Note. Keep the evidence VERBATIM.

### Change 12: F13, F14, F15 (insert the fault-finder items; risk Medium)
Each is marked "fault-finder-raised", and each has a verified file:line.

- **F13 (INV-006), Medium.**
  - Where: plan:30 (Task 1); spec source.md:37.
  - Claim: cutting the Bash question to its first line BEFORE the strip loses a question whose first line is only "DECISION NEEDED:". `_QUESTION_ARG` accepts a quoted multi-line value (src/superclaude/cli/sweep/asks.py:213). The first line strips to "", and `not q` at asks.py:346 skips it, so a duplicate `rec:` ask appears. The current whole-text strip (asks.py:339, asks.py:234-236) handles this form.
  - Consequence: strip the prefix, then cut to the first non-empty line; add a test.
  - Reason it is Medium: an edge form; no named check rests on it.
- **F14 (INV-007), Medium.**
  - Where: plan:123 (Task 8, per-attempt and cumulative totals; carry-over).
  - Claim: `check_budget()` runs after the `yield` only when the case succeeds (tests/paid/test_terminal_asks_real.py:77-80), and save() records `total_usd` from the last check (tests/paid/harness.py:552). A failed or halting last case, or a rerun of C5 alone, therefore leaves the evidence totals and the IRONCLAUDE_PAID_SPENT_* carry-over understated. C5's adopted automation sessions are counted only at the next admission (:393-395, :78).
  - Consequence: compute the per-attempt and cumulative totals from the copied transcripts, or run one final check_budget, before results.md and before the carry-over.
  - Reason it is Medium: nothing named rests on the exact totals, and the caps are lifted.
- **F15 (INV-010), Medium.**
  - Where: plan:128 (Task 8 cleanup acceptance).
  - Claim: when the create reply has no id, `install_real_net` raises before it sets `self.net_id` (tests/paid/harness.py:448-453). Then `remove_net()` returns True vacuously (harness.py:481-482), so `notes["automation_removed"]` is true while an automation may exist.
  - Consequence: make the global-list search by name mandatory when no id was recorded.
  - Reason it is Medium: the plan's second branch already covers it, and this is a harness-error edge.

### Change 13: Checked and found sound (union; risk Low)
Union of the three cards' sound lists, plus INV-002, INV-003 (timestamps comparable), INV-008, INV-012, A-001 and A-002:

- A-001: if the model omits the Bash timeout, the result is a diagnosable "not busy" FAIL, never a false PASS, because plan:69 records the sleep end.
- A-002: commands.py:18-19 and same-host clocks.

Remove refuted items: R1's and R2's "M1 resolved", and R1's and R2's "Task 2 boundary rule sound".

### Change 14: Rejected findings, Unresolved disagreements, Debate grade changes, Counts (risk Low)

**Rejected:**
- V1-F6, Task 3 size. Its own consequence is "none", and all three advocates refuted it as a finding.
- V2 "M2: open" and V2-F1's Blocking grade.
  - Refuted: 651 s is a worst case that no schedule within the 600 s Bash cap can meet.
  - Correcting the parenthetical changes no number or check.
  - The remedy "a valid bounded schedule" does not exist as stated.
  - V2 withdrew.
- V3-F2's reason "Blocking (Safety, loses paid-run evidence)": transcripts survive (harness.py:568-571).
- V3-F3's sub-claim "the number cannot grow much because the 600 s delivery limit bounds it": delivery is S − w + r (timing.py:60-65); V3 conceded.
- All three cards' "M1: resolved": refuted by X-002, and all three conceded.
- R1's and R2's "Task 2 checked sound": refuted by F7.
- V3's Round 2 Blocking reading of F5: not adopted, by a 2-to-1 majority.
- The Round 1 consensus wording "always passes for d <= 100-120 s": corrected by INV-001.
- V1's "60-90 percent" and V3's "about 90 percent" pass-share figures: unsupported without a measured e.

**Unresolved disagreements:** None. Recorded dissent: on F5, R3 holds Blocking at about 60 percent.

**Debate grade changes** (each against the raising card):
- F2/V3-F2: Blocking to Medium (this is F4 in the merged list).
- F3/V2-F1: Blocking to Medium.
- F5/V3-F10: Note to Medium.
- F9/V3-F7: Medium to Note.
- V1-F6: Note to Rejected.

**Earlier-blocker status changes:**
- M1: resolved (R1, R2, R3) to OPEN.
- M2: open (R2) to resolved.

**Counts line:** `Counts: Blocking 2 / Medium 9 / Note 4`
- Blocking: M1 through F1, and F2.
- Medium: F3, F4, F5, F6, F7, F8, F13, F14, F15.
- Note: F9, F10, F11, F12.

## Changes NOT Being Made
| Diff point | Non-base approach | Rationale |
|---|---|---|
| X-001 | V2: M2 open, Blocking | The debate refuted it unanimously, and V2 withdrew. |
| X-003 | V1/V2 did not raise it | Kept from the base at Medium. |
| C-001 | V3 Round 2: Blocking | The majority holds Medium. |
| A-001 | V2/V3 Round 1: Medium | All settled on Note in Round 2. Not promoted as a finding. |

## Risk Summary
| Change | Risk | Impact | Rollback |
|---|---|---|---|
| 1 | Medium | It sets the blocker accounting. | Revert to the cards' statuses. |
| 3, 4, 12 | Medium | New and merged findings with debate evidence. | Drop the inserted entries. |
| others | Low | Grades and wording. | Restore the base entries. |
