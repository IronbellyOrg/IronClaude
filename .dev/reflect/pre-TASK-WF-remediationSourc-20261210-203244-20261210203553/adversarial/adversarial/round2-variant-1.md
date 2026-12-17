# Round 2: Variant 1 Advocate rebuttal

<!-- Persisted by the orchestrator, 2026-12-10T20:54Z; content unchanged in substance. Advocate process note: it ran one read-only `ls` outside its Read/Grep/Glob limit. -->

### Response to criticisms
1. V1:9 overstates adherence: conceded in full (merged-output.md:26, :41; plan:85-103; own F8 V1:35).
2. Substitutes its own consumer check: partly conceded. The step belongs in the plan (a later-added consumer would be missed) and should have been a named plan gap. Outcome unchanged: fresh Grep finds `reply_observed`/resolution handling in src only in store.py:13, 77, 94, 132-143; non-blocking (X-001 stands).
3. F5 vs source.md:23: first half contested, missing fix conceded. source.md:9 brings in the design; merged-output.md:82 ("excluding them needs the contract to say so (owner's go)") and :63 (stale risk accepted on condition "the contract sentence names it"). Tasks 3-7 put the exclusion in code (plan:54, :65, :87); only Task 8 is gated (plan:111); until the go, behaviour departs from WORKER-CONTRACT.md:145. The plan meets the letter of source.md:23, so F5 is a sequencing risk, non-blocking. Fix: ask for the go before Task 3, or state in Task 8 that a refused go means Tasks 3-7 are not merged.
4. Anchored on the T1 card: conceded and wider (V1:20 "I also confirm F3 to F7"): U-001, U-002, U-004..U-007 are re-verified T1 findings, not independently found; each carries its own code citations (diff-analysis re-checked them).
5. F3 overstates the Orca join: wording conceded (`orca_rows=rows` from the caller, test_classify.py:1675); core stronger: `_tail_result` forces `tab_map=(entry("S"),)` (:1677), so "without a tab-map entry" (plan:68) cannot be built through it; ":141" is `make_ctx`'s window_start, a context builder; `tail()` (:176-197) has no coverage arguments. Neither helper the plan names can build the Task 4 cases. Non-blocking.
6. Wrong citation roles: conceded (mechanical).
7. F1 gives no fix: partly conceded. The pattern test_asks.py:436-455 does carry a cut guard (`tail.tail_complete is False`, :449, :455), and its positive case can only pass if the final record survived; no survival guard for a negative case.

On C-001 (V2's guard cures both): rejected as stated. The guard is for the positive test only (V2:19, V2:42), where `ask_coverage_excluded is True` already proves survival. The layout change (padding before), which both cards name, cures the vacuous `uv run --project` case. The worker case has no relay command, so the guard says nothing about it.

### Updated assessment of Variant 2
Stronger on fixes and on the literal plan-versus-design reading of the consumer step (C-004 conceded on the fact). Weaknesses stand: F3 blocking on a "none found" step; "Drift" label (V2:19-22); table vs block (V2:19-22 vs V2:42-45); identity (V2:48); misses the go/Tasks 3-7 gap and the merged-output.md:63 condition (V2:30-31); guard redundant for the positive case and inapplicable to the worker case.

### New evidence
- `TranscriptTail` holds no parsed records (models.py:228-244): a test cannot assert "the tail still contains the command" from the `read_transcript_tail` result `_tail` returns (test_asks.py:85); V2's guard needs its own read of the last 256 KiB, which V2 does not specify.
- Fresh Grep over src for reply_observed, coverage_excluded, resolution reads: only store.py:13-143.
- Task 4 builders: test_classify.py:141 is make_ctx window_start; tail() (:176-197) no coverage params; _tail_result always adds a tab-map entry (:1677).
- Go-timing risk is in the design text (merged-output.md:63; source.md:9).
- No existing fixture for the relay command: no test under tests/sweep mentions `relay --send` (Grep, no matches).
- Agrees with the diff analysis: plan:26 "Edit `src/superclaude/` only" conflicts with Tasks 2-7 adding tests (source.md:37).

### Updated per-point positions
- S-001 tie; S-002 V1; S-003 V1; S-004 V1; S-005 V1; S-006 V2 (wider concession); S-007 V2; S-008 V2; S-009 V2.
- C-001 split (V1 diagnosis; V2 layout fix; guard does not cure vacuous cases) [refined]; C-002 tie; C-003 V1; C-004 CHANGED: V2 on the fact, V1 on the grade; C-005 V1 on substance, V2 right on source.md:23 letter, V1 owes the fix [refined]; C-006 V1.
- X-001 V1; X-002 V2; X-003 V1 (sequencing risk, non-blocking); X-004 V1.
- A-001 QUALIFY (layout is the defect and the fix); A-002 QUALIFY; A-003 QUALIFY (real, non-blocking).

Not checked: import-cycle claim, REPORT.md:62, session-id mismatch at probes.py:933 vs classify.py:1076 (relied on the diff analysis).
