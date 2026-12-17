# Round 2: Variant 2 Advocate rebuttal

<!-- Persisted by the orchestrator, 2026-12-10T20:56Z; content unchanged in substance -->

### Response to criticisms
1. F3 blocking on a "none found" step: conceded on the grade, defended on the fact. merged-output.md:26 and :41 require the review; the Amendment (:61-68) does not replace them; no task carries it (plan:85-103). Fresh Grep: `reply_observed`/resolution reads only in store.py:13, 77, 94, 132-143. F3 should be MAJOR non-blocking; verdict should say two blocking findings (V2:13). Fix in V2:21 stands (record "none found").
2. "Drift" outside its mode: conceded (deviation-taxonomy.md:3; V2:11, V2:35). Block categories are right; the table column is not.
3. Table vs block: conceded (V2:19-22 vs V2:42-44); the block matches V1's F1/F2 grades.
4. Identity: conceded with a limit. V2:48 "OpenAI ChatGPT" vs `model: claude-haiku-5-5` (V2:3): heterogeneity guarantee void for this card; the diff analysis confirmed V2's F1, F2, F4 facts and F3's omission fact against code.
5. Owner's go vs Tasks 3-7: conceded as a real risk V2 missed. source.md:9 makes the design binding; merged-output.md:82 and :63; Tasks 3-7 put the exclusions and `coverage_excluded` closing into code (plan:54, :65, :87) with no gate; a refused go (plan:111) leaves code WORKER-CONTRACT.md:145 and :150 do not describe. Non-blocking; fix: ask for the go before Task 3, or a refused go keeps Tasks 3-7 unmerged.
6. F1 guard: mostly conceded. TranscriptTail has no parsed records (models.py:228-244); the positive case's `ask_coverage_excluded is True` is already the guard; the worker case has no relay command; padding before the records cures the empty `uv run --project` pass (test_asks.py:436-455). Round 1 claim that the guard rescues the negative cases withdrawn.
7. U-001, U-005, U-006 missed: conceded, all confirmed. U-001: probes.py:933 vs probes.py:927-928, classify.py:1076, :1086; plan:87 (frequency unchecked). U-005: report.py:24-25 untouched by Task 5 (plan:75). U-006: relay.py:195 passes single_run(payload); store.py:137 closes only run_id None or equal; plan:101 fixture has no scope.runs, so S9 must be stored with run_id None, which the plan does not say.

### Updated assessment of Variant 1
More complete and more reliable: exact blocking findings, fuller F1 diagnosis, five real gaps V2 missed. Remaining faults: V1:9 adherence claim, T1 anchoring (V1:20), citation roles, F3 Orca-join overstatement. V2 keeps: flagged the plan's missing step rather than running the check itself; exact F2 fix; explicit padding-layout fix.

### New evidence
- V2's counts reconcile: findings refs F1 1, F2 2, F3 1, F4 2 = 6 units (V2:28); 39 + 6 + 1 (INF-045) = 46 (V2:26-29); flaw: F3 cites INF-002 though the review is said to be absent from the matrix.
- The Amendment (merged-output.md:61-68) does not mention resolution consumers, so :26 and :41 still apply.
- relay.py:128-132 returns None unless scope.runs holds exactly one id; a Task 7 fixture per plan:101 needs S9 stored with run_id None.
- plan:26 "Edit `src/superclaude/` only" contradicts source.md:24 (tests in scope).

### Updated per-point positions
- S-001 tie [changed]; S-002 V1; S-003 V1 (counts do reconcile); S-004 V1; S-005 V1; S-006 V2; S-007 V2; S-008 V2 (layout fix, not the guard); S-009 V2 (verdict should say two).
- C-001 split: V1 diagnosis, V2 layout fix; guard cures nothing [changed]; C-002 tie; C-003 V1; C-004 V2 fact, V1 grade; C-005 V1, non-blocking [changed]; C-006 V2 (counts trace, INF-002 flaw).
- X-001 V1; X-002 V2; X-003 V1 non-blocking [changed]; X-004 V1.
- A-001 QUALIFY; A-002 QUALIFY; A-003 QUALIFY (real, non-blocking).

Not checked: U-001 frequency, V1 import-cycle claim, REPORT.md:62.
