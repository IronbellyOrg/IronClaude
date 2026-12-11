# Adversarial Debate Transcript

## Metadata
- Depth: quick
- Rounds completed: 1 (Round 2 skipped: depth=quick; Round 2.5 invariant probe skipped: --depth quick; Round 3 skipped: depth=quick)
- Convergence achieved: 57%
- Convergence threshold: 80%
- Focus areas: correctness, risk, test-coverage
- Advocate count: 2 (troubleshoot-analyst read-only profile, lens "advocate")
- Taxonomy coverage: L1 (S-001), L2 (C-003, C-004), L3 (C-001, C-002, X-001, A-001) — all levels covered

## Round 1: Advocate Statements

### Variant 1 Advocate (Fix 1)

**Position**: keep the ledger-closing rule and the sweep JSON unchanged; Variant 2's `keep` guard re-creates the stuck gate on this host because every pending ask has run_id None and `send()` cannot deliver it ("no single Run to send to", relay.py:238-241), while excluded rows never become included again (classify.py:1075 only ages).
**Steelman of V2**: closing an excluded row's unseen ask as `reply_observed` (store.py:143) records an answer that never happened (WORKER-CONTRACT.md:150); exact matching fails safe; publishing excluded rows aids visibility.
**Strengths**: same-call close of the 5aea13b8 row (relay.py:189-196 before :213); existing test tests/asks/test_asks.py:173-187 untouched; schema tests/sweep/test_cli_contract.py:1051-1055 untouched; one shared RELAY_SEND constant (net.py:22-25); classify-level tests for stale/fresh/Orca-joined (classify.py:1057 vs :1090).
**Weaknesses of V2**: keep → indefinite exit 0; protection only covers asks that scrolled out (report.py:331-336 still detects asks in excluded rows); row_id/sanitize join unverified (report.py:908, store.py:115); exact match treats the paid-suite sender (tests/paid/test_terminal_asks_real.py:285; harness.py:490) as a worker.
**Concessions**: substring match is unsafe (N12) — use an anchored match around the shared constant; closing as `reply_observed` misstates the event — record a distinct non-reply resolution (e.g. `coverage_excluded`) instead; no negative test for a session that only mentions the command; >2 MB relay transcripts unmeasured.
**A-001**: QUALIFY — apply the stale exclusion only to unjoined rows with no open tab-map entry (classify.py:1071 computes `entries`), so an open idle terminal stays strict.
**Sufficiency**: conditionally yes; remaining gates: fresh reply-less unjoined sessions (including the coordinator's own), strict Orca-joined rows, unscanned sources, sweep timeout (relay.py:28-30, 50-51, 209-210), newly detected no-Run asks (issue 1263), >2 MB relay transcripts.

### Variant 2 Advocate (Fix 2)

**Position**: exact match and the keep guard are both right; the added surface is one JSON key and one argument; ids are built by the same `sanitize(r.row.row_id)` at report.py:908 and :1005.
**Steelman of V1**: smaller, contract-stable; shared constant removes drift (U-001); clears the stuck ask in one call; better classify tests.
**Strengths**: exact match 147/147 (N12), fails open; keep guard enforces WORKER-CONTRACT.md:148, :150 (elapsed time settles nothing); guard's reach is narrow (asks in tail stay seen, store.py:139); existing test passes with keep defaulting empty.
**Weaknesses of V1**: accepts a contract violation (its own Risks); substring fails unsafe; no record of excluded rows.
**Concessions**: keep + undeliverable no-Run ask on an excluded row holds --check at 0 until 1263 lands — "the same run-every-five-minutes waste this fix is meant to end"; changes behaviour pinned by test_asks.py:173-187; should adopt V1's shared constant; missing classify and net.PROMPT tests.
**A-001**: QUALIFY — narrow exposure; safe for unjoined rows with the guard and strict Orca-joined rows.
**Sufficiency**: yes under the premise; open items: 5aea13b8 row must not be excluded (parent N13: its tail holds a human record → not excluded), two detected 91622ea9 asks (other Run), relay transcripts > 2 MB (parent N13: the three such files are person-taken-over sessions; none matches the exact form, so they keep normal coverage), strict Orca-joined rows, sweep failure.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 | L1 | Variant 2 | 60% | Both advocates; V2 names schema impact |
| C-001 | L3 | Variant 2 (with V1's shared constant) | 85% | Both advocates; exact form 147/147 (N12), fails open; V1 conceded |
| C-002 | L3 | unresolved (hybrid proposed) | 50% | V1: keep re-creates the stuck gate (relay.py:238-241); V2: closing as reply_observed violates :150. Both conceded the other's core point |
| C-003 | L2 | unresolved | 50% | V2: needed for C-002 and visibility; V1: no gate benefit, contract churn |
| C-004 | L2 | Variant 1 (merge both) | 60% | Both advocates rank V1's classify tests higher; both say merge |
| X-001 | L3 | unresolved (hybrid proposed) | 55% | V1: gate must reach 1, fix the label; V2: hold pending |
| A-001 | L3 | agreed QUALIFY | 80% | Both QUALIFY; V1's open-tab-entry refinement uncontested |

## Convergence Assessment
- Points resolved: 4 of 7 (S-001, C-001, C-004, A-001)
- Alignment: 57%
- Threshold: 80%
- Status: NOT_CONVERGED (max rounds for depth=quick reached) → force-select by score per FR-006; flag for review
- Unresolved points: C-002, C-003, X-001
- Common ground offered by both advocates' concessions on C-002/X-001: the gate must be able to reach 1 (V2 conceded the stuck-gate cost) AND the ledger must not record a reply that never happened (V1 conceded the label) → a distinct non-reply resolution for excluded rows. This requires excluded rows to be known to `observe` (C-003 → V2's `excluded_rows`).
