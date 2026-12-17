### Variant 1 Advocate (opus:analyzer-card advocate), Round 1

**Position**: Variant-1 (the analyzer reviewer's card) is the stronger audit. It found every high-impact defect in the ask-net migration task (Task 12) that variant-2 missed, it graded the "pure function" contradiction more accurately, and it disclosed what it did and did not check. It also has three real flaws: one miscounted test pin, one false claim about another card's line numbers, and one blocking finding that holds only under a likely implementation choice.

**Steelman of Variant 2**:
Variant-2 found the one defect variant-1 missed: an acceptance check the plan makes impossible to pass. Task 11 orders a test to "assert `--fresh-session` is absent" (plan:173, plan:179) and then requires that a search for `fresh-session` finds nothing in `src/` or `tests/` (plan:180). Any plain negative assertion contains the forbidden text, so following the plan literally makes the search check fail. Variant-2 also independently found the Task 5 "writes nothing" contradiction with correct line ranges (plan:72-77, :87-95, :101-107). It audited the coverage matrix, a real accounting gap that variant-1 accepted without checking. Its findings are short and each is backed by the plan's own lines.

**Key strengths claimed**:
1. F1, recreating a disabled job turns it on, is real. `create_args` hard-codes `"--enabled"` (net.py:52). The test fake creates every row as enabled (test_asks.py:552). Task 12 says recreate the job yet "a disabled job stays disabled" (plan:186, :192). The plan gives no step that would make both true. Two pins exist: test_asks.py:573 and test_sentinel_pins.py:155 (`assert "--enabled" in create`).
2. F2, what a missing `reuseSession` field means, is real. Two existing tests compare the whole result dict: test_asks.py:563-566 and :596. Their fake rows have no `reuseSession` key (:552, :595). Plan:193 requires those tests to pass unchanged. The spec says the field is unverified (source.md:208). The plan never says how a missing key is read.
3. F3, adding the migration command to the ask policy, is stronger than variant-1 itself claimed. The paid test harness records a non-literal argument as the string `"<arg>"` (test_sentinel_pins.py:97), so its remove call becomes `("automations","remove","<arg>","--json")`. The house placeholder pattern is `[^-].*` (policy.py:31), and `"<arg>"` fully matches it. The policy check (callsites.py:183-201) would then admit the harness argv, which test_callsite_inventory.py:498-502 forbids. A second pin is also in the way: test_allowlist_asks.py:123 requires the control policy to refuse `["automations","remove","--id","x","--json"]`.
4. F6, overlapping answers, is backed by the spec. source.md:325 (review note M-c) asks for one stated order and gives "`unknown` before `ambiguous`" as its example. The plan's case "two connected terminals, one unmatched, no record" fits both rules at plan:72. The order test at plan:94 does not rank them.
5. F7 (the `owned --help` check is never verified) and F8 (a follow-up missing from Task 14) are real. Task 10's acceptance (plan:164-167) has no `--help` check. The follow-up at source.md:196 is absent from Task 14's content list (plan:215).
6. Every finding comes with a concrete fix, and the card says what it did not check (variant-1:17-34, :54-63, :80).

**Weaknesses identified in Variant 2**:
1. It missed all three Task 12 defects (C-001, C-002, C-003), the highest-impact problems in the plan.
2. Its severities contradict themselves. The table grades F1-F3 MEDIUM (variant-2:18-20); the findings block grades them MAJOR, with F1 and F2 blocking (:41-43).
3. It reports "14 task units, 12 adherent" with no per-task evidence (variant-2:32) and does not say which files it read.
4. Its F3 is about the coverage matrix, not the plan. It concedes "some of these are present in the plan" (variant-2:28). The upstream launch safeguards belong to the Coder repository, which the plan must not edit (source.md:3); Task 14 documents them (plan:215).
5. It gives no fix for F3.

**Concessions**:
- The third `--enabled` pin is wrong (X-005). test_allowlist_asks.py:119-121 tests that the policy rejects a malformed workspace value; it does not pin the flag. F1 still stands on the other two pins.
- Its claim that the T1 card's line numbers are wrong is itself wrong (X-003). That card cites tasklist:144, :149 and :186-193, and those lines match the plan on disk. Only one range is off by one (:163-167 vs the plan's 164-167).
- It missed the `fresh-session` search contradiction (C-005). Variant-2 is right on that point.
- F3 is conditional: it holds only if the implementer reuses the `[^-].*` pattern; a strict id pattern avoids the conflict. "Blocking" overstates it, although variant-1 labelled it as inferred.
- It never read plan lines 1-59 (Tasks 1-2). It says so at variant-1:80.

**Shared assumptions**:
- A-001 (files unchanged since the snapshot): QUALIFY. I re-read the plan (60-224), net.py, test_asks.py, test_sentinel_pins.py, test_allowlist_asks.py and test_callsite_inventory.py, and the cited lines match the disk now. Neither card states the assumption, so it holds for this snapshot only.
- A-002 (tasks run in plan order, so a forward reference is a defect): QUALIFY. Order is enforced only by "Depends on" lines. Tasks 9 and 10 both depend only on Task 7 (plan:144, :157), so plan order is not guaranteed. The `owned` reference is still a defect, because no later acceptance check ever verifies it.
- A-003 (existing tests are binding constraints): ACCEPT. The plan makes them binding itself: plan:173 ("confirm ... still pass"), plan:186 (keep the harness test true) and plan:193 (four named tests "still pass").

| Point | Superior | Evidence |
|---|---|---|
| S-001 | both-valid | Prose and table both carry a findings block. |
| S-002 | variant-1 | One fix per finding (variant-1:54-63); variant-2 F3 has none. |
| S-003 | variant-1 | Checked / held up / not checked lists versus bare counts. |
| C-001 | variant-1 | net.py:52 `--enabled`; test_asks.py:552; plan:192. |
| C-002 | variant-1 | Whole-dict compares at test_asks.py:563-566, :596; rows lack `reuseSession`. |
| C-003 | variant-1 | policy.py:31 `[^-].*` matches `"<arg>"`; inventory test :498-502; allowlist :123. |
| C-004 | both-valid | Both cite plan:72, :87, :95, :101. |
| C-005 | variant-2 | plan:173 orders a negative assertion; plan:180 bans the text in tests. |
| C-006 | variant-1 | plan:131 gives `record`/`clear` no dir options, unlike `decide` (plan:117). |
| C-007 | variant-1 | source.md:325 asks for one order; plan:94 leaves the group unordered. |
| C-008 | variant-1 | plan:149 defers the check; plan:164-167 never adds it. |
| C-009 | variant-1 | source.md:196 follow-up absent from plan:215. |
| C-010 | variant-2 | Unique audit of the matrix (an accounting gap, not a plan defect). |
| C-011 | variant-1 | Declares lines read and gaps; variant-2 gives unevidenced counts. |
| C-012 | both-valid | Both verify gate rules; no defect. |
| X-001 | variant-1 | plan:101 allows `waiting.py`, so a passing split exists: ambiguity, not a dead end. |
| X-002 | variant-1 | "Until then" leaves `owned` unverified forever (plan:164-167). |
| X-003 | variant-2 | T1 card's tasklist:144/:149/:186 match disk; variant-1's claim is false. |
| X-004 | variant-1 | Variant-2 grades MEDIUM in its table and MAJOR in its block. |
| X-005 | variant-2 | test_allowlist_asks.py:119-121 is not a pin; variant-1 overcounted. |
| X-006 | variant-1 | source.md:3 bars Coder edits; Task 14 documents the safeguards. |
| A-001 | both-valid | QUALIFY: lines re-verified on disk today. |
| A-002 | both-valid | QUALIFY: order rests only on "Depends on" lines. |
| A-003 | both-valid | ACCEPT: plan:173, :186, :193 bind the existing tests. |

Not checked: plan lines 1-59, the whole coverage matrix file, and tests/paid/harness.py line 618 directly. Nothing was run. F3's conflict depends on the placeholder pattern the implementer chooses.
