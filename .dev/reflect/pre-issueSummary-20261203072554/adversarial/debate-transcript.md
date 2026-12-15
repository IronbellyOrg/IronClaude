# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe)
- Convergence achieved: 100% (18 of 18 points; status CONVERGED after invariant reconciliation)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (one per card; read-only audit-validator agents on the orchestrator's model, Mode A default)
- Debate points: 18 (S-001..S-002, C-001..C-007, X-001..X-006, A-001..A-003); U-001..U-005 are tracked per finding

## Round 1: Advocate Statements

### Variant 1 Advocate (analyzer card)

**Position summary.** Variant 1 has the right set of defects but grades two too low: the admission ceiling (F3) and the cleanup check (F7) should be Blocking. Variant 3 has the most complete and best-graded card. Variant 2 is accurate on its three findings but too narrow.

**Steelman of Variant 2.** Only Blocking items, all three hold in the code: the Task 3 busy check uses a read time; `ADMIT_USD`/`ADMIT_CALLS` gate admission (`budget.py:153`, `:158`), not the caps (`record` at `:146`, `:148`); `install-net-c5-*` can never match `NET_NAME` (`net.py:17`) plus `-c5-<hex>` (`harness.py:441`). It graded the split items Blocking correctly. Weakness is coverage, not accuracy.

**Steelman of Variant 3.** The only card that finds downstream consequences: the `*/5` trigger timing (`net.py:18`) and `MAX_FAILED_CASES` halting the suite (`budget.py:165`). Grades as the contract requires. `store.py:197` is the only `delivered_at` write, a real ledger timestamp.

**Strengths claimed.**
1. F2 confirmed: `asks.py:136` builds the marker body from marker line plus option lines; `:142` stores it as `question`. Whole-question equality never matches a one-line Bash question; the old substring test at `:346` prevents the duplicate today. A regression.
2. F1 confirmed: `timing.py:185-202` returns a tool-result time; a coordinator inside `sleep 240` produces no check result until the sleep returns.
3. F3: `budget.py:32`, `:34` are the ceilings; `harness.py:548` calls `admit`.
4. F7: `harness.py:489-491` uses the global list and returns `gone`; `test_terminal_asks_real.py:396-397` asserts it; the "list command does not exist" lead is rejected (`net.py:60`).
5. Unique U-003 and U-004: plan:107 contradicts itself; `./artifacts/` resolves against the repo root because the evidence path is used verbatim.

**Weaknesses in other variants.** Variant 2 misses C-007 and calls Task 1 sound (wrong given `asks.py:136`); its F1 fix "correct the event" is not actionable; its F3 misses the "in the scratch worktree" error (`harness.py:490`). Variant 3 F2 depends on the unconfirmed Bash default timeout; overlap of trigger and window is plausible but speculative. Variant 3 F6: "OPEN BLOCKER" is written into Task 8's own row format (plan:117), a plan-internal choice and arguably a spec mismatch.

**Concessions.** Ceiling and cleanup graded Medium were wrong (Task 7 acceptance and plan:122 are false as written). Missed U-001, U-002, U-005. F4's regex fix overrides a deliberate exact-match choice. Self-rated 0.85 is above calibrated 0.78.

| Point | Better | Grade | Reason |
|---|---|---|---|
| S-001 | tie | Note | Form only |
| S-002 | 3 | Note | Fuller card carries real Medium defects |
| C-001 | 3 | Blocking (decision) | `timing.py:185-202` read time; `store.py:197` concrete |
| C-002 | 2,3 | Blocking (decision) | `budget.py:153`, `:158` use ADMIT |
| C-003 | 3 | Blocking (decision) | name never matches (`harness.py:441`); list global (`:490`) |
| C-004 | 3 | Note | deliberate choice; Task 2 states negative cases |
| C-005 | 3 | Medium | plan:22 pre-sets; Task 5 does not change the push body (`harness.py:71-72`) |
| C-006 | 3 | Medium | `take_retry` only in `test_budget.py:70`; totals reset `harness.py:526` |
| C-007 | 1,3 | Blocking (decision) | `asks.py:136`, `:142` |
| X-001 | 3 | Blocking | see C-002 |
| X-002 | 3 | Blocking | see C-003 |
| X-003 | 3 | Note | robustness concern only |
| X-004 | 3 | Medium | defect with no named dependent |
| X-005 | 1,3 | Blocking | see C-007 |
| X-006 | 3 | Blocking (decision) | Goal says PASS or FAIL; plan:117 admits OPEN BLOCKER |
| U-001 | 3 | Medium | timeout and trigger phase unproven |
| U-002 | 3 | Blocking (missing) | `budget.py:165` |
| U-003 | 1 | Medium | plan:107 self-contradictory |
| U-004 | 1 | Medium | path not under the package |
| U-005 | 3 | Note | wording |

A-001 ACCEPT (sequential tool use; nudge at `:366` asks to finish the sleep). A-002 QUALIFY (binds only if spend reaches 22 USD/540 calls; defect stands because the lift has no effect on admission). A-003 ACCEPT.

### Variant 2 Advocate (qa card)

**Position summary.** Variant 2's three Blocking findings (C-001, C-002, C-003) hold. Its "Task 1 and Task 2 sound" verdict is half wrong: Task 1 has the multi-line-marker defect; Task 2 brittleness is only a Note. It is too thin: it dropped U-002 and several Medium items.

**Steelman of Variant 1.** Checks Task 1 against the real marker shape; alone catches U-003 and U-004. Its Medium grades are defensible in one respect: C5 already asserts `notes["automation_removed"]` (`test_terminal_asks_real.py:397`) and the ceiling bites late.

**Steelman of Variant 3.** Most complete; names the correct comparison for C-001 (`store.py:197`), the whole cleanup defect, and the OPEN BLOCKER gap against source.md:11.

**Strengths claimed.** C-001 (`timing.py:185-202`); C-002 (`budget.py:153-161`, `harness.py:547-548`; required item missing from Task 7); C-003 (`net.py:17`, `harness.py:441`; acceptance passes vacuously); rejected the false `automations list` lead (`net.py:57-60`, `harness.py:489-491`).

**Weaknesses in other variants.** Variant 1 F3 Medium is wrong (admit at each case start, `harness.py:548`). Variant 1 F7 misses the name mismatch. Variant 1 F1 fix (worker ask time, `test_terminal_asks_real.py:379`) precedes the relay and does not show the relay arrived during the sleep; Variant 3's `delivered_at` is correct. Variant 1 F4 overgrades: the plan copies `analyze-paid.md:12`; the prompt at `:366` names one command. Variant 3 F2 graded Blocking on an unconfirmed premise.

**Concessions.** Task 1 is not sound (`asks.py:136`; `tests/sweep/test_asks.py:91-97` shows `"Merge PR 12?\n- A: yes\n- B: no"`; existing copy tests at `:209-210`, `:418-419` are one-line). Blocking. Missed the OPEN BLOCKER gap (plan:117,120 vs source.md:11; `budget.py:165-166`; `test_terminal_asks_real.py:74-75`). No Mediums or Notes. 0.94 self-confidence vs 0.75 calibrated. C-001 fix named no replacement.

| Point | Superior | Grade | Reason |
|---|---|---|---|
| S-001 | tie | Note | labelling |
| S-002 | 3 | Note | Blocking-only scope hid U-002 and C-007 |
| C-001 | 3 | Blocking (decision) | read time vs `store.py:197` send time |
| C-002 | 2,3 | Blocking (missing item) | `budget.py:153-161`, `harness.py:548` |
| C-003 | 3 | Blocking (acceptance check) | `net.py:17`, `harness.py:441`, `:489-491` |
| C-004 | 3 | Note | follows `analyze-paid.md:12`; recoverable false negative |
| C-005 | 3 | Medium | analysis option a puts the line in the push body; Task 5 edits only the brief |
| C-006 | 3 | Medium | rerun mechanism unnamed; `harness.py:526-530` |
| C-007 | 1,3 | Blocking (decision) | `asks.py:136`, `test_asks.py:97` |
| X-001 | 3 | Blocking | as C-002 |
| X-002 | 3 | Blocking | acceptance vacuous; `:397` is a separate assert |
| X-003 | 3 | Note | V1 Medium overgrades |
| X-004 | 3 | Medium | vague; suite halts at `budget.py:165` |
| X-005 | 1,3 | Blocking | V2 wrong |
| X-006 | 3 | Blocking | source.md:11 PASS or FAIL vs plan:120 |
| U-001 | 3 | Medium | Bash default timeout unconfirmed |
| U-002 | 3 | Blocking (acceptance check) | `budget.py:35,165`, source.md:11 |
| U-003 | 1 | Medium | test cannot be written as stated |
| U-004 | 1 | Medium | `test_terminal_asks_real.py:58-61` verbatim |
| U-005 | 3 | Note | `harness.py:517-521` 720 s; wording |

A-001 ACCEPT. A-002 QUALIFY (not shown statically; Task 7 still ineffective for admission). A-003 ACCEPT (holds U-002 as the weakest Blocking because OPEN BLOCKER is the suite's own word, `test_terminal_asks_real.py:75`).

### Variant 3 Advocate (refactorer card)

**Position summary.** F1, F3, F4, F5, F6 stand as Blocking; F2 is over-graded and should be Medium. Variant 3 is strongest on correctness and on which event Task 3 should measure; Variant 1 best on form defects; Variant 2 accurate but thin.

**Steelman of Variant 1.** Broadest card; F2 finds the multi-line regression; F6 and F8 are real. Its Medium grades have an argument: no plan text quotes 22 USD; `test_terminal_asks_real.py:397` already asserts `automation_removed`.

**Steelman of Variant 2.** Short and correct; "Missing" is the right reason for F2; F3 pins the real name (`harness.py:441`).

**Strengths claimed.** F1: `timing.py:185-188` is a read time; the right event is `delivered_at` (`store.py:197`, set in `finish_relay`); Variant 1's ask-time fix precedes the 5-minute tick. F3: `asks.py:136,142`; test line 91 shows multi-line markers are a normal form; the plan's tests are one-line so acceptance stays green while the regression ships. F4: `budget.py:32,34,153,158`; `harness.py:548`. F5: name (`net.py:17`, `harness.py:441`) and global list (`net.py:60`). F6: source.md:11 and the Goal say PASS or FAIL; `budget.py:165`; `test_terminal_asks_real.py:74-75`; C1 is a known failure. F8: `take_retry` only in `test_budget.py:70`; carry-over variables at `harness.py:528-529` unnamed. F7: brief already holds the rule that failed. F9: `wait_relay` waits 720 s (`harness.py:50,53,520`).

**Weaknesses in other variants.** Variant 2 Task 1 "sound" is wrong; 0.94 unearned. Variant 2 F1 fix names nothing; Variant 1 F1 fix compares the wrong event. Variant 1 ceiling Medium wrong: Task 7's purpose rests on it. Variant 1 cleanup Medium wrong: acceptance bullet is vacuous. Variant 1 "spec coverage complete" misses X-006.

**Concessions.** F2 over-graded: a tick outside the window is probabilistic; Task 3 records an honest FAIL; the Bash default timeout is unconfirmed. Medium. Missed U-003, U-004. F10 Note understates a real false-failure risk (now Medium). F5 overlaps the suite's existing assert; Blocking only because the plan's own acceptance check is wrong.

| Point | Superior | Grade | Reason |
|---|---|---|---|
| S-001 | tie | Note | label placement |
| S-002 | 3 | Note | V2 coverage gap |
| C-001 | 3 | Blocking (decision) | read time; `store.py:197` |
| C-002 | 3 | Blocking (missing) | `budget.py:32,34,153` |
| C-003 | 3 | Blocking (acceptance check) | `net.py:17`, `harness.py:441`, `net.py:60` |
| C-004 | 1 | Medium | `&& echo done` gives a false not-busy |
| C-005 | 3 | Medium | `harness.py:70-71` already has the rule |
| C-006 | 3 | Medium | `take_retry` no caller (`test_budget.py:70`) |
| C-007 | 3 (V1 equal) | Blocking (decision) | `asks.py:136,346` |
| X-001 | 3 | Blocking | C-002 |
| X-002 | 3 | Blocking | C-003 |
| X-003 | 1 | Medium | exact match brittle |
| X-004 | 3 | Medium | C-006 |
| X-005 | 1,3 | Blocking | `asks.py:136` |
| X-006 | 3 | Blocking (required behaviour) | spec PASS or FAIL vs plan:117 |
| U-001 | 3 | Medium | probabilistic; honest FAIL recorded |
| U-002 | 3 | Blocking (required behaviour) | `budget.py:165`; `:74-75` |
| U-003 | 1 | Medium | plan:107 |
| U-004 | 1 | Medium | `test_terminal_asks_real.py:59` |
| U-005 | 3 | Note | wording |

A-001 ACCEPT (`outstanding_bash`, `timing.py:205`, rests on it). A-002 QUALIFY (`EXPECTED_USD` sums to about 10 USD, `harness.py:56-64`; estimate table deliberately high, `budget.py:62`; may bind only on reruns; Task 7 still Blocking by purpose). A-003 ACCEPT (a defect counts only when it changes the check's outcome).

### Round 1 tally (orchestrator)
- Unanimous after Round 1: S-001 tie/Note; S-002 V3; C-001 V3 Blocking; C-002 Blocking; C-003 V3 Blocking; C-005 Medium; C-006 Medium; C-007 Blocking; X-001, X-002, X-005, X-006 Blocking; X-004 Medium; U-001 Medium; U-002 Blocking; U-003, U-004 Medium; U-005 Note; A-001 ACCEPT x3; A-002 QUALIFY x3; A-003 ACCEPT x3.
- Open: C-004 / X-003 (Advocates 1 and 2: Note; Advocate 3: Medium).

## Round 2: Rebuttals

(SendMessage to the Round 1 agents was blocked by the session's launch-level hook; each Round 2 advocate is a fresh read-only agent for the same variant that read the full Round 1 transcript above. Sequential order: 1, 2, 3.)

### Variant 1 Advocate, Round 2

1. (a) F1 fix: conceded. `store.finish_relay` (store.py:185-199) writes `delivered_at` only when `ok` is true. But the timestamp is not taken when the send returns: `commands.py:52` takes `now = _now()` once at command start, before the sweep (which can run up to 110 s, relay.py:27-28), and `relay.send` passes that same `now` to `begin_relay` (relay.py:233) and `finish_relay` (relay.py:241). So `delivered_at` is the start of the relay pass, rounded to the second. The test can read it: `ledger(suite)[ask_id]["delivered_at"]` (test_terminal_asks_real.py:100-101). The worker ask time `when` (line 379) precedes the relay and cannot show the relay landed during the sleep. Merged fix: compare `delivered_at` with the sleep's tool-use and tool-result times, treating it as a lower bound on arrival (early by sweep plus send time), with a margin; keep `timing.mailbox_arrival` (already read at line 112) as a cross-check. (Orchestrator verified commands.py:52, relay.py:27-28, :233, :241.)
   (b) F3, F7: conceded Blocking (`budget.py:153`, `:158`; `harness.py:441`, `net.py:17`).
   (c) F4: partly conceded; not a defect in the plan's own checks, but the false-negative risk is real.
2. C-004 / X-003 final grade **Medium**. Today `needle in c` matches `sleep 240 && echo done`; after Task 2's whole-command equality, a suffix, `timeout` or `cd` makes `outstanding_bash` return None and line 378 fails "the coordinator did not start its long Bash step": a false C5 FAIL on a paid case that also counts toward `MAX_FAILED_CASES` (`budget.py:165`). It changes a check's outcome, so it is more than form; nothing named rests on the loose match (Task 2 acceptance, plan:49-50, is met either way), so not Blocking. Suggested fix: match `sleep 240` followed by end, whitespace, `&&` or `;`, still rejecting `echo sleep 240` and `sleep 2400`.
3. Updated: C-001 fix text to `delivered_at` with the pass-start caveat; C-002, C-003 Blocking; C-004 / X-003 Note to Medium; else no change.

### Variant 2 Advocate, Round 2

1. (a) Conceded: Task 1 not sound (`asks.py:136`; the plan's one-line tests stay green). Task 2 sound as written but carries the Medium defect below. (b) Conceded: "correct the event" names no replacement (see 3). (c) Conceded: the Blocking-only scope hid U-002, C-007 and the Medium items C-005, C-006, X-004, U-001, U-003, U-004. (d) Conceded: 0.94 unearned; accepts 0.75.
2. C-004 / X-003 final grade **Medium** (Note to Medium). `test_terminal_asks_real.py:371-378` gates C5 on `outstanding_bash(..., "sleep 240")`; the prompt at `:366` does not fix the exact text; Task 2's whole-command match (plan:44-50) turns a valid `&& echo done` / `timeout` / `cd` run into a false paid FAIL. Changes a check's outcome, so not form; nothing named rests on the loose match, so not Blocking. Same fix as Advocate 1.
3. C-001 event: `mailbox_arrival` is the coordinator's read time (`timing.py:185-202`), so the plan's assert can never hold for a working busy case. `delivered_at` is the pass start (`commands.py:52`; `relay.py:233`, `:241`); landing lies between `delivered_at` and `delivered_at` plus sweep and send (sweep up to 110 s, `relay.py:27-28`). The merged card should require both: (i) `delivered_at` at or after the sleep's tool-use time and `delivered_at` plus a margin (about 120 s) before the sleep's tool-result time, recording "indeterminate", not PASS, if the margin does not fit; (ii) `mailbox_arrival` at or after the sleep's tool-result time. Task 3's four unit tests are rewritten around this pair; `delivered_at` read via `ledger(suite)[ask_id]["delivered_at"]` (`test_terminal_asks_real.py:100-101`).
4. Updated: C-004 / X-003 Note to Medium; C-001 Blocking with the two-condition fix; self-confidence 0.75; else no change. (Tool note: its Grep failed with an `rg` permission error; it relied on transcript citations for `timing.py` and `commands.py`, which the orchestrator had verified.)

### Variant 3 Advocate, Round 2

1. (a) See 2: new computation moves the grade. (b) F6 partly conceded: OPEN BLOCKER is the suite's skip word (`test_terminal_asks_real.py:75`), but source.md:11 requires "a recorded PASS or FAIL" and plan:117 admits OPEN BLOCKER as a third outcome, emitted exactly when `halted` is set, which `budget.py:165` causes after two failed cases. Blocking holds on the spec mismatch; agreed it is the weakest Blocking. (c) F5 partial overlap conceded: `:397` asserts `notes["automation_removed"]`, but plan:122 is a separate acceptance bullet that can never match (`net.py:17`, `harness.py:441`), so the plan's check is vacuous; Blocking stays. (d) F1 fix conceded: replaced by Advocate 2's two-condition form; Blocking unchanged.
2. U-001 computation. T0 = sleep tool-use time; worker marker at T0 + d; relay only on a `*/5` tick (`net.py:18`) whose phase is unrelated to T0. d = `start_worker` 6 s + `_first_run_prompts` (4-8 s typically, up to 45 s) + marker wait (up to 180 s, `:137`): roughly 25-90 s typically, about 231 s worst. Under the two-condition check the usable span is 120 - d of every 300 s: about 10-30 % typical, 0 % when d >= 120 s. Without the margin, 240 - d of 300: about 50-70 %; a tick before the ask exists sends nothing, and the next is 300 s later, after the sleep. So C5 fails or is indeterminate roughly 70-90 % of runs on a working system, from test design. Grade **Blocking, conditional on the merged C-001 fix**: Task 3's design (plan:58) and heading only work if a sleep window can contain the relay; the fix changes the busy step (start the sleep after the marker, or make it longer than 300 s plus d with an explicit timeout of at most 600000 ms), a named design decision. Medium only if the margin-free check were adopted. Bash default timeout not verified.
3. C-004 / X-003 **Medium** (agrees with Advocates 1 and 2).
4. Updated: F1 fix text to the two-condition check (Blocking); F2 Medium to Blocking (conditional); F10 Note to Medium; F5, F6 grades unchanged with narrowed reasons; F3, F4, F7, F8, F9 no change; self-confidence 0.78.

### Post-Round-2 tally (orchestrator)
- All 18 debate points agreed (C-004 and X-003 now unanimous Medium; every other point unanimous since Round 1).
- One finding-level split remains: U-001 (Advocates 1 and 2 Medium in Round 1, Advocate 3 Blocking in Round 2 with a computation neither other advocate has answered). Referred to the Round 2.5 fault-finder for a sufficiency check from the code.

## Round 2.5: Invariant Probe

The full table is in `invariant-probe.md`. It has 12 items, of which 4 are HIGH and UNADDRESSED against the plan: INV-001, INV-002, INV-004 and INV-009. Each one is carried as a Blocking finding in the merged card, so after reconciliation no HIGH item is left outside the consensus.

U-001 verdict: **Blocking**. With the two-condition check, about 35 s of each 300 s tick cycle is usable, so about 10-15 % of working runs pass. If the Bash default timeout cuts the sleep, the window is about 120 s and the check can never hold. The 600000 ms text at harness.py:67-70 covers the check command, not the sleep. Medium would apply only if the margin were dropped, and even then about 50 % or less of runs pass. This settles the last split. U-001 is Blocking by evidence, against the Round 1 majority of Medium. That majority rested on "unconfirmed timing", and the probe's computation from the code answers it.

Round 3 was skipped: depth=standard.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 | L1 | tie | 90% | All three advocates: labelling placement only (form). |
| S-002 | L2 | Variant 3 | 92% | The fuller card carried real Medium defects. Advocate 2 conceded that its Blocking-only scope hid U-002 and C-007. |
| C-001 | L3 | Variant 3 | 85% | All agree on Blocking. Variant 3 named the closest event (`delivered_at`, store.py:197), refined in Round 2 to a pass-start lower bound (commands.py:52). Advocates 1 and 2 conceded their fixes. |
| C-002 | L3 | Variants 2 and 3 | 95% | budget.py:153,158 use ADMIT_*. Advocate 1 conceded Medium was wrong. |
| C-003 | L3 | Variant 3 | 95% | Both the name (harness.py:441, test_harness.py:275) and the global list (net.py:60). Advocate 1 conceded. |
| C-004 | L3 | Variant 1 | 88% | Medium after Round 2, unanimous. A suffix gives a false FAIL at test_terminal_asks_real.py:378. Not form only. |
| C-005 | L2 | Variant 3 | 85% | Unanimous Medium. Variant 3 adds that Task 5 restates the rule that failed (harness.py:71-72). |
| C-006 | L2 | Variant 3 | 85% | Unanimous Medium. `take_retry` has no suite caller (test_budget.py:70 only). |
| C-007 | L3 | Variants 1 and 3 | 95% | asks.py:136,142. Advocate 2 conceded Task 1 is not sound. |
| X-001 | L3 | Variants 2 and 3 | 95% | As C-002. |
| X-002 | L3 | Variant 3 | 95% | As C-003. |
| X-003 | L3 | Variant 1 | 88% | As C-004. Variant 2's "sound" and Variant 3's Note were withdrawn. |
| X-004 | L2 | Variant 3 | 85% | Medium. Variant 1 did not contest it. |
| X-005 | L3 | Variants 1 and 3 | 95% | As C-007. |
| X-006 | L2 | Variant 3 | 80% | Blocking (required behaviour). source.md:11 says "PASS or FAIL" and plan:117 says OPEN BLOCKER. The weakest Blocking, by agreement. |
| A-001 | L3 | ACCEPT (all) | 95% | Sequential tool use. outstanding_bash (timing.py:205) rests on it. |
| A-002 | L3 | QUALIFY (all) | 90% | EXPECTED_USD totals about 10 USD (harness.py:56-64), so it is not proven to bind on one run. The defect stands by construction. |
| A-003 | L2 | ACCEPT (all) | 92% | Acceptance bullets and the Goal line are named items. A defect counts when it changes a check's outcome. |

Finding-level outcomes outside the denominator: U-001 is Blocking (fault-finder, overruling the Round 1 majority on evidence). U-002 is Blocking. U-003 and U-004 are Medium. U-005 is a Note.

## Convergence Assessment

- Points resolved: 18 of 18
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 1, L2 6, L3 11. All levels are covered.
- Invariant gate: 4 HIGH items were UNADDRESSED against the plan. All 4 are carried as Blocking findings in the consensus, so after reconciliation none is HIGH plus UNADDRESSED. MEDIUM warnings: INV-006, INV-010.
- Status: CONVERGED
- Unresolved points: none
