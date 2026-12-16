# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals) plus Round 2.5 (invariant probe); Round 3 not run (depth standard)
- Convergence achieved: 100% (24 of 24 points agreed after Round 2; Round 1 alone was 17 of 24 = 70.8%)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (variant-1 advocate: opus class; variant-2 advocate: sonnet class)
- Taxonomy coverage gate: L1 (S-001, X-003, X-004), L2 (13 points) and L3 (8 points) all addressed in Round 1; no forced round was needed
- Invariant probe gate: 13 findings, 0 HIGH UNADDRESSED, so convergence is not blocked; 10 MEDIUM UNADDRESSED are carried as warnings into the refactor plan
- Shared-assumption responses: both advocates answered A-001 QUALIFY, A-002 QUALIFY, A-003 ACCEPT; no omission flagged

## Round 1: Advocate Statements

The two full statements are saved beside this file and reproduced here by reference (verbatim text in the files):

- Variant 1 advocate: `round1-advocate-1.md`
- Variant 2 advocate: `round1-advocate-2.md`

Round 1 per-point agreement (24 debate points): 17 agreed, 7 disputed (C-004, C-008, C-009, X-001, X-002, X-003, X-006).

## Round 2: Rebuttals

- Variant 1 rebuttal: `round2-rebuttal-1.md` (conceded C-005 as valid and blocking; accepted its own F3 as non-blocking MAJOR; conceded X-003 and X-005; moved X-006 to both-valid)
- Variant 2 rebuttal: `round2-rebuttal-2.md` (conceded X-001 is not blocking and its own F2 is MAJOR; conceded X-004, the thin per-task evidence and the missed Task 12)

Round 2 per-point agreement: all 24 agreed.

## Round 2.5: Invariant Probe

Fault-finder output assembled in `invariant-probe.md` (13 findings: 11 UNADDRESSED of which 10 MEDIUM and 1 LOW, 2 ADDRESSED LOW; 0 HIGH).

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | both-valid | 85% | Prose with recommendations vs table plus details; both end in the findings block |
| S-002 | Variant 1 | 92% | Per-finding recommendations naming a target; variant-2 F3 has no next action (both advocates agree) |
| S-003 | Variant 1 | 90% | Checked / held up / not checked disclosure vs an unevidenced 12-of-14 count |
| C-001 | Variant 1 | 94% | net.py:52 hard-codes `--enabled`; test_asks.py:552; plan:173 and :192 (both advocates verified) |
| C-002 | Variant 1 | 94% | test_asks.py:563-566 and :596 compare the whole dict; rows have no `reuseSession` key |
| C-003 | Variant 1 | 88% | Harness inventory test and test_allowlist_asks.py:123; non-blocking MAJOR after Round 2 |
| C-004 | both-valid | 90% | Plan wording contradicts itself (plan:72, :87, :95, :101) but a passing split exists; MAJOR not blocking |
| C-005 | Variant 2 | 95% | plan:173 negative assertion vs plan:180 repo search; variant-1 conceded it is valid and blocking |
| C-006 | Variant 1 | 85% | Task 8 lists fewer options than `decide` (plan:131 vs :117) |
| C-007 | Variant 1 | 85% | No order for two overlapping no-record rules; source.md:325 asks for one |
| C-008 | Variant 1 | 88% | Promise at plan:149 never backed by Task 10 acceptance; minor |
| C-009 | Variant 1 | 80% | Follow-up absent from Task 14 (plan:215); low value |
| C-010 | Variant 2 | 90% | Coverage matrix is parsed-sparse with five unmapped inferred rows; accounting defect only |
| C-011 | Variant 1 | 85% | Variant-1 discloses Tasks 1 and 2 were not read; variant-2 gives counts without evidence |
| C-012 | both-valid | 95% | Both verified the gate rules; no defect |
| X-001 | Variant 1 | 90% | Not blocking: Task 6 allows `waiting.py` (plan:101); both advocates agree after Round 2 |
| X-002 | Variant 1 | 88% | The deferral is a minor defect (Task 10 acceptance has no `--help` check) |
| X-003 | Variant 2 | 95% | The T1 card's line numbers match the plan on disk; variant-1's statement is false |
| X-004 | Variant 1 | 92% | Variant-2's table says MEDIUM, its findings block says MAJOR; conceded |
| X-005 | Variant 2 | 95% | test_allowlist_asks.py:119-121 feeds `--enabled` as a bad workspace value; not a pin |
| X-006 | both-valid | 85% | Variant-2's F3 is matrix accounting; no breach of source.md:3 |
| A-001 | both-valid | 90% | QUALIFY: re-read lines before relying on them; the fault-finder re-verified them |
| A-002 | both-valid | 88% | QUALIFY: order rests on "Depends on" lines only |
| A-003 | both-valid | 92% | ACCEPT: plan:173, :186, :193 bind existing tests |

Debate points won: variant-1 13, variant-2 4, both-valid 7 (recorded in `debate-wins.json`).

## Convergence Assessment
- Points resolved: 24 of 24
- Alignment: 100%
- Threshold: 80%
- Status: CONVERGED
- Unresolved points: none
- Invariant gate: not blocked (0 HIGH UNADDRESSED); 10 MEDIUM warnings listed in `invariant-probe.md`

## Appendix A: Full Round 1 statements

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


### Variant 2 Advocate (sonnet:qa-card advocate), Round 1

**Position**: Variant-2 is thinner. It misses everything wrong with Task 12 and its severity labels are inconsistent. Even so, it found the one defect no other card caught, and that defect makes an acceptance check impossible to pass (C-005). It is also the only card that audited the coverage matrix (C-010), and it correctly marks the Task 5 write-free promise as blocking (X-001). The advocate ran nothing and only read files.

**Steelman of Variant 1**:
Variant-1 read all of the plan from line 60 on and all of `source.md`, then checked the repo to see how the plan's instructions collide with the code and tests that exist today. Verified: `create_args` hard-codes `"--enabled"` (net.py:52); `FakeOrca` makes every created row `enabled: True` (test_asks.py:552); the plan says a recreated job must stay disabled (plan:173, :192) and nothing handles that, so C-001 is real. The existing tests compare the whole dict (`{"status":"exists","enabled":True}` at test_asks.py:563-566, `{... False}` at :596) on fake rows with no `reuseSession` key, while plan:193 requires them to pass unchanged and never says what a missing key means, so C-002 is real. The harness test (tests/engine/test_callsite_inventory.py:496-502) requires that no policy except `control` admits a harness argv and that `control` admits only `automations list --json`; a `control` entry for `automations remove` would break it, and tests/engine/test_allowlist_asks.py:123 explicitly requires `CONTROL` to refuse `["automations","remove",...]`, which variant-1 did not cite, so C-003 is real and stronger than stated. C-006 and C-007 are real gaps. It listed what it checked, what held up and what it skipped (S-003), and gave a fix per finding (S-002).

**Key strengths claimed**:
1. C-005 is real, unique and hard to pass. Plan:173 requires asserting `--fresh-session` is absent, and plan:180 requires a repo search that finds nothing for `fresh-session` in `src/` or `tests/`. A direct negative assertion contains that text, so it would fail the search. Grep of `src` and `tests`: the only hits today are net.py:44 and test_asks.py:573; any new assertion adds a hit. Variant-1 cited these exact lines and still missed the conflict. Variant-2 also offered two ways out: separate production uses from test references, or assert the complete expected argv.
2. C-004 and X-001: the Task 5 write-free promise is blocking. Plan:87 says "A pure function: it writes nothing"; plan:95 asserts no file write; plan:72 and :77 have the same function write the record; plan:101-107 add `waiting_since` and `last_alert` writes for `wait` and `ambiguous`, which are the idle-branch answers; plan:106 tests persistence for an `ambiguous` host. Task 9 runs the whole `tests/cli/` folder (plan:150), so Task 5's check would be re-run after Task 6 lands. Variant-1's own F4 says "Task 5's check can fail once Task 6 lands" yet marks it non-blocking, which is the definition of an unpassable check. Plan:101 allows a `waiting.py` that decide.py imports, which is the fix both cards want, but the plan never says the write-free function stays separate.
3. C-010: the coverage matrix is checked, and it is thin. artifacts/coverage-matrix.json reports `coverage_pct: 1.0` but also `coverage_degraded: "parsed-sparse"` and `coverage_pct_union: 0.8718`. Five inferred rows (INF-002, 003, 004, 012, 031) are unmapped. No row has a `line` in 133-160; in 175-199 the only rows are 203 and 208-209 neighbours; lines 323, 324, 326 and 328 have no row, while 325 and 327 do. Variant-2's F3 says plainly that this is a matrix accounting defect, not proof the plan lacks those behaviours. Variant-1 never looked at the matrix.
4. X-005: variant-2 avoids an overclaim. tests/engine/test_allowlist_asks.py:119-122 calls `net.create_args("--enabled")` as a bad workspace value; it is a malformed-input test, not a pin of the flag. `test_sentinel_pins.py:155` does pin `"--enabled" in create`, and so does test_asks.py:573. So variant-1's "three tests pin it" is really two. F1 still stands.
5. C-012 and C-008 are handled calmly. Both cards verified the gate rules. On the Task 9 to Task 10 `--help` deferral, variant-2 read plan:149 ("until then the check covers the four of this phase") and judged it explicit, not a failure.

**Weaknesses identified in Variant 1**:
1. It missed C-005. Its "What held up" section lists the exact `fresh-session` lines it should have tested against plan:180.
2. F4 is graded non-blocking while its own claim is that a check "can fail" (X-001).
3. F1 overstates: one of the three claimed pins (test_allowlist_asks.py:120) is not a pin (X-005). F3 is also partly inferred, and the card says it did not read `harness_orca_argvs` or `shape_ok`.
4. It read the plan from line 60 only and skipped Tasks 1 and 2 (C-011). It also says the T1 card's line numbers don't match, then uses the same numbers itself (X-003).
5. F8 may misread `source.md:196`: "listed as a follow-up in the report" most likely means this review's report, not the Task 14 interface document. F7 is a residual gap of low value.
6. All three blocking findings sit in Task 12; nothing else in the plan is graded blocking, so its confidence in the rest is thin.

**Concessions**:
- It missed Task 12 entirely. C-001, C-002 and C-003 are all real. Its "12 of 14 adherent" count treats Task 12 as fine.
- X-004 is confirmed. The table grades F1, F2 and F3 MEDIUM (card lines 18-20); the findings block grades them MAJOR, with blocking true for F1 and F2 (lines 41-43). The table cells also say "Blocking" next to a MEDIUM label.
- X-006 overreaches in wording. Variant-2's F3 lists "upstream launch safeguards" as omitted. Task 14 (plan:215) covers them and `source.md:3` bars Coder-repo edits. Its hedge keeps this from being a true conflict.
- Per-task evidence is thin: no per-task files read, no "not checked" list (S-003). F3 gives no next action and there is no recommendations section (S-002). The `plan` role on a coverage-matrix citation is also loose.
- Two blocking findings is too few. Variant-1 has three blocking findings variant-2 never saw.

**Shared assumptions**:
- A-001: QUALIFY. Every plan, net.py and test_asks line checked matched the cards. But the worktree is dirty (plan and artifacts are untracked), and variant-1 itself says the T1 card's plan line numbers do not match the file. Treat citations as valid only if re-read before any edit.
- A-002: QUALIFY. A forward reference is a defect only when no later check ever closes it. Task 9's "until then" scoping is fine on its face; the real gap is that Task 10 never re-checks (C-008). Order does matter for X-001, because earlier tasks' tests are re-run in later tasks (plan:150).
- A-003: ACCEPT. Plan:193 and :186 explicitly say "keep passing" and "keeping ... true". That makes test_asks.py:563-566, test_callsite_inventory.py:496-502 and test_allowlist_asks.py:123 binding. The exception is a test the plan itself orders changed (test_asks.py:573).

| Point | Superior | Evidence |
|---|---|---|
| S-001 | both-valid | Prose vs table; both end in the findings block. |
| S-002 | variant-1 | Recommendations per finding; variant-2's F3 has no next action. |
| S-003 | variant-1 | Checked / held up / not checked list vs a bare 12-of-14 count. |
| C-001 | variant-1 | net.py:52 `--enabled`, test_asks.py:552, plan:173 and :192. |
| C-002 | variant-1 | test_asks.py:563-566 and :596 exact dicts, no `reuseSession` key. |
| C-003 | variant-1 | test_callsite_inventory.py:496-502; test_allowlist_asks.py:123 makes it stronger. |
| C-004 | variant-2 | Plan:72, :87, :95, :101 and :150; unpassable once Task 6 lands, so blocking. |
| C-005 | variant-2 | Plan:173 and :180 conflict; grep shows only net.py:44 and test_asks.py:573 today. |
| C-006 | variant-1 | Plan:131 lists fewer options than `decide`. |
| C-007 | variant-1 | Plan:72 and :94 give no order for the two overlapping no-record rules. |
| C-008 | both-valid | Plan:149 scopes the check explicitly; Task 10's acceptance still has no re-check. |
| C-009 | both-valid | `source.md:196` "the report" is ambiguous; low value. |
| C-010 | variant-2 | The matrix is `parsed-sparse` with 5 unmapped rows; spans 133-160 and 175-199 have no rows. |
| C-011 | variant-1 | It disclosed that Tasks 1-2 were not read; variant-2 gives counts without evidence. |
| C-012 | both-valid | Both verified; no defect. |
| X-001 | variant-2 | Variant-1's F4 says the check "can fail" yet marks it non-blocking. |
| X-002 | both-valid | Plan:149 scoping is explicit; Task 10 gap is minor. |
| X-003 | both-valid | A card-internal wording quirk; no effect on the plan. |
| X-004 | variant-1 | Table says MEDIUM, findings block says MAJOR and blocking; variant-2 is inconsistent. |
| X-005 | variant-2 | test_allowlist_asks.py:119-122 tests a malformed workspace, not a pin; variant-1 overcounts. |
| X-006 | both-valid | Task 14 (plan:215) covers the safeguards; variant-2's point is only about matrix accounting. |
| A-001 | both-valid | QUALIFY: re-read lines before relying on them. |
| A-002 | both-valid | QUALIFY: a forward reference is a defect only when never closed. |
| A-003 | both-valid | ACCEPT: existing tests bind, except where the plan orders an edit. |

Not checked: `harness_orca_argvs` and `shape_ok` (so C-003's exact admit/refuse behaviour rests on the test asserts, not the matcher), Tasks 1 and 2, and whether Task 13's contract text mentions `fresh-session` in a way that would hit the plan:180 search.

## Appendix B: Full Round 2 rebuttals

### Variant 1 Rebuttal (Round 2)

**1. Answers to variant-2's criticisms of variant-1**

- Variant-1 missed the `fresh-session` search conflict (C-005): conceded. Task 11 tells the implementer to "assert `--fresh-session` is absent" (plan:173); its acceptance requires a search of `src/` and `tests/` to find no `fresh-session` text (plan:180). The obvious test `assert "--fresh-session" not in argv` fails the search. Valid and blocking. Fixing it means rewording the check at plan:180, for example limiting it to `src/` or allowing the negative test.
- Variant-1's F4 "says it can fail, so it should be blocking": rejected, see C-004 below. The wording "can fail" invited that reading.
- Variant-1's F1 overcounted the tests that pin `--enabled`: conceded. test_allowlist_asks.py:119-121 feeds `"--enabled"` in as a bad workspace value. F1 still stands on test_asks.py:573 and test_sentinel_pins.py:155.
- Variant-1's F3 is inferred: conceded; see section 4.
- Variant-1 did not read Tasks 1 and 2: already disclosed at variant-1:80.
- Variant-1's claim about the T1 card's line numbers is false: conceded; see X-003.
- "All three blocking findings sit in Task 12": that is where the defects are; it is not a weakness of the review.

**2. The seven disputed points**

- C-004 (the defect itself): both-valid. X-001 (is it blocking): variant-1.
  - Read plan:68-110. The plain text does contradict itself. Task 4 has "the same answer function" write the record on a first-seen `keep` (plan:72, :77). Task 5 calls that same function "A pure function: it writes nothing" (plan:87) and asserts no write (plan:95).
  - A single implementer can still pass every check after Task 6 lands: Task 5's test (`test_coordinator_standing_decide_idle.py`, plan:92) only feeds inputs where no terminal is connected, and the first-seen write needs a connected terminal, so it never fires there. Task 6 offers "a small `waiting.py` it imports" (plan:101); putting the `waiting_since` and `last_alert` writes there keeps the idle test true when Task 9 re-runs `tests/cli/` (plan:150).
  - So this is an unstated design boundary, not a check nobody can pass. Same class as F5 and F6, which both cards treat as non-blocking. The difference from C-005: there the obvious implementation fails and the plan offers no way out; here the plan itself names the way out.
  - Grade: MAJOR, should be fixed before execution, not blocking.
- C-008 and X-002 (the `owned --help` check): variant-1, low value. Plan:149 promises "Task 10 extends it". Task 10's acceptance (plan:163-167) contains no `--help` check. The only later `--help` check is plan:220, and it covers `decide --help` only. The plan makes a promise it never keeps. Scoping the Task 9 check to four commands "until then" is fine; leaving the promise unbacked is a minor defect: Task 10's own test exercises `owned`.
- C-009 (the case-sensitive title follow-up): variant-1, low value. source.md:196 says the follow-up is "listed as a follow-up in the report". New evidence: no section of source.md is a report or a follow-up list (headings grepped). The other follow-ups aimed at the Coder side (source.md:75, the resume-by-id launch; source.md:76, the deploy order) are routed into Task 14 (plan:215). The plan has no report task; Task 14 is its only channel to the Coder coordinator, and this follow-up is missing from it. Real but minor.
- X-003 (do the T1 card's line numbers match the plan): variant-2. T1 card line 21 cites tasklist:144, :149 and :163-167, and line 32 cites :186-193. On disk plan:144 is "Depends on: Task 7", plan:149 is the `--help` check, plan:163 is the "Acceptance criteria:" heading with the bullets at 164-167, and plan:186-193 is Task 12's body and acceptance. All match. Variant-1's statement at variant-1:13 is false.
- X-006 (does variant-2's F3 cross the spec's boundary on editing the Coder repository): both-valid; "variant-1" withdrawn. Variant-2's F3 (variant-2:20, :28) says it is "a coverage-accounting defect, not evidence that all those behaviours are absent from the plan". The spans it names, source.md:193-199, are requirements on the interface document, which Task 14 must carry. A coverage-matrix row pointing them to Task 14 would not edit the Coder repo, so source.md:3 is not breached.

**3. New evidence**

- source.md has no "report" or follow-up section. Coder-facing follow-ups are listed at :75-76 and carried into Task 14.
- The T1 card's citations, checked one by one against plan lines 144, 149, 163-167 and 186-193.
- plan:220 checks only `decide --help`.
- test_allowlist_asks.py:123 requires the control policy to refuse `["automations","remove","--id","x","--json"]`. If Orca's real removal command takes `--id`, adding it to the control policy breaks that test whatever placeholder pattern is used. Task 12's list of tests to keep true (plan:186) does not mention it. This matters for F3 below.

**4. F3 and C-005**

- F3 (the migration command in the control policy): accepted as non-blocking, graded MAJOR. The paid harness removes the job with a positional id (`automations remove <id>`, harness.py:618). A control-policy entry with a strict id pattern, instead of `[^-].*` (policy.py:31), would not admit the harness's recorded argv `"<arg>"`; it also would not admit the `--id` form refused at test_allowlist_asks.py:123. Both instructions at plan:186 can then hold. The conflict depends on the command's real shape, which source.md:208 says is unverified. The plan should still name test_allowlist_asks.py:123 among the tests to keep true.
- C-005: valid and blocking, as conceded in section 1.

**Updated scorecard:** C-004 both-valid; X-001 variant-1; C-008 variant-1; X-002 variant-1; C-009 variant-1; X-003 variant-2; X-006 both-valid.

Not checked: whether `test_coordinator_standing_owned.py` calls `owned` through the top-level command line or the group alone, or whether `orca automations remove` actually takes `--id`. Nothing was run.


### Variant 2 Rebuttal (Round 2, final)

**1. Answer on C-004 and X-001.** Conceded: X-001 is not blocking, MAJOR. A careful implementer can pass every check (plan lines 68-110 and 141-170 re-read).

- The contradiction in the plan's text is real. Task 4 (plan:72, :77) has the "same answer function" write the record on a first-seen `keep`. Task 5 (plan:87) calls that same function "A pure function: it writes nothing". Task 5's test asserts "no file write" (plan:95).
- Task 5's own cases are satisfiable. The first-seen record write needs a connected terminal, and Task 5 covers only the branch with no connected terminal, where the answer function writes nothing today.
- Task 6 is where the trouble starts. It says "Extend the decision step in decide.py (or a small waiting.py it imports)" (plan:101). If the `waiting_since` and `last_alert` writes go inside the answer function, most Task 5 cases fail (they end in `wait` or `ambiguous`, which write state under Task 6), and Task 9 re-runs all of `tests/cli/` (plan:150), so the Task 5 test would fail then. If the writes sit in a wrapper or in `waiting.py`, every check passes.
- So there is a way out, and the plan names it as an option. "Unpassable" was wrong. The right description: the plan's literal path ("extend the decision step") breaks Task 5's test, and an unstated design choice rescues it. The fix is one sentence in Task 5 or 6: the answer function stays write-free except the first-seen record, and the waiting state is written by a separate step.
- The same-function wording in Task 4 is still a plain contradiction. C-004 as a defect stands: both-valid.

**2. The 7 disputed points.**

| Point | Position | Decisive evidence |
|---|---|---|
| C-004 | both-valid | The wording contradicts itself (plan:72, :87, :95, :101). Variant-1 had the severity wording wrong in F4's phrasing; variant-2 had it wrong in grading it blocking. |
| X-001 | variant-1 | Task 5's idle-branch test is passable, and plan:101 names `waiting.py` as the escape. MAJOR, not blocking. |
| C-008 | variant-1 | Plan:149 says "Task 10 extends it", but Task 10's acceptance (plan:163-167) has no `--help` check. "Explicit, not a failure" was too generous: the promise is unbacked. Minor. |
| X-002 | variant-1 | Same evidence as C-008. Only plan:220 checks `--help`, and only for `decide`. |
| C-009 | variant-1 | No report section in source.md. The Coder-side follow-ups at :75-76 are routed to Task 14 (plan:215). The `COORD-Ironclaude-2` title follow-up is not in Task 14's line 215. Real but low value. (Line 196 itself was truncated in the advocate's grep and not re-read.) |
| X-003 | variant-2 | Variant-1 already conceded this. Its statement that the T1 card's line numbers don't match was false. |
| X-006 | both-valid | F3 is a coverage-accounting point, not a claim that behaviours are missing. A matrix row pointing to Task 14 would not edit the Coder repo, so source.md:3 is not breached. The wording "upstream launch safeguards" overreached. |

**3. Concessions about variant-2.**

- X-004: the grading is inconsistent. The table says MEDIUM while the findings block says MAJOR with blocking true. F2 was marked blocking on the unpassable-check reasoning now withdrawn.
- Per-task evidence is thin: no per-task files read, nothing under "not checked", and F3 has no next action.
- Variant-2 missed all of Task 12. C-001, C-002 and C-003 are real, and variant-1 found them.
- Two blocking findings is too few. After this round only C-005 survives as blocking from variant-2.
- X-005 stands in variant-2's favour: test_allowlist_asks.py:119-121 feeds `--enabled` as a bad workspace value, so it is not a pin. Variant-1 accepted this.
- Variant-1's F3 point about test_allowlist_asks.py:123 refusing `automations remove --id` matches variant-2's own earlier reading. It strengthens F3 and is not a variant-2 error.

**4. Final blocking grades.**

Variant-1 findings:

| id | Blocking | Reason |
|---|---|---|
| F1 | yes | The `--enabled` hard-code (net.py:52) conflicts with the plan's "stays disabled" rule (plan:173, :192). It still stands on test_asks.py:573 and test_sentinel_pins.py:155. |
| F2 | yes | Existing tests compare whole dicts with no `reuseSession` key (test_asks.py:563-566, :596). Plan:193 says they must pass unchanged and never defines a missing key. |
| F3 | no (MAJOR) | A control-policy entry with a strict id pattern can satisfy both instructions. The conflict depends on the command's real shape, which source.md:208 says is unverified. Task 12 should name test_allowlist_asks.py:123. |
| F4 | no (MAJOR) | The Task 5 write-free contradiction. A single implementer can pass every check. |
| F5 | no | Task 8 lists fewer options than `decide` (C-006) (carried). |
| F6 | no | No order is given for the two overlapping no-record rules (C-007) (carried). |
| F7 | no | Residual gap of low value (carried). |
| F8 | no | The `COORD-Ironclaude-2` follow-up is missing from Task 14. Real, low value. |

Variant-2 findings:

| id | Blocking | Reason |
|---|---|---|
| F1 | yes | C-005. Plan:173 asks to assert `--fresh-session` is absent. Plan:180 requires a search of `src/` and `tests/` to find no such text. The obvious assertion fails the search. |
| F2 | no (MAJOR) | The Task 5 write-free contradiction, downgraded from blocking as explained in section 1. |
| F3 | no | Coverage-matrix accounting (`parsed-sparse`, five unmapped inferred rows). Not evidence of missing behaviour. |

Not checked by this advocate: source.md line 196, the two card files themselves in this round, and the repo test files. Nothing was run.

## Appendix C: Round 2.5 invariant probe (full table)

# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | interaction_effects | The fix for variant-1 F1 (stop `create_args` always passing `--enabled`, then update the pins) changes only the argv pins | UNADDRESSED | MEDIUM | `ASK_CONTROL` takes its only create template from `net.create_args("<workspace>")` (policy.py:29-32); tests/engine/test_allowlist_asks.py:106-108 asserts exactly one create template, so a second disabled create shape breaks `tests/engine/` (required at plan:193) |
| INV-002 | interaction_effects | The other F1 option, "add a disable step after the recreate", keeps a disabled job disabled | UNADDRESSED | MEDIUM | Recreate goes through `create_args` ending in `--enabled` (net.py:52), trigger `*/5 * * * *` (net.py:18); the job can fire before the disable call; a failed disable leaves it on, against source.md:209; the disable verb is unverified (source.md:208) |
| INV-003 | interaction_effects | Changing the default output of `create_args` only affects `install-net` | UNADDRESSED | MEDIUM | The paid harness builds its automation from `net.create_args(...)` (tests/paid/harness.py:571); tests/asks/test_sentinel_pins.py:155 pins `--enabled` on that shape; "update the pins" would silence the safeguard; a parameter whose default stays enabled avoids it |
| INV-004 | interaction_effects | Fixing the Task 11 search rule (variant-2 F1) only needs Task 11's own negative test allowed | UNADDRESSED | LOW | grep finds `fresh-session` only at net.py:44 and test_asks.py:573 today; limiting to `src/` still covers src/superclaude/core/WORKER-CONTRACT.md which Task 13 (plan:202) edits; a fuzzy pattern would hit tests/asks/test_run_discovery.py:380 and tests/lifecycle/test_launch_paths.py:281 |
| INV-005 | state_variables | The agreed F2 fix (a missing `reuseSession` key keeps `exists`, byte-equal dict) makes Task 12 correct | UNADDRESSED | MEDIUM | source.md:208 leaves the field name unverified; plan:186 only reads `orca automations --help` for verbs; if the real list reply has no `reuseSession`, every real job reports `exists`, the migration never fires and tests pass while the requirement is unmet |
| INV-006 | collection_boundaries | A job's `enabled` value is always present when `--migrate` preserves it | UNADDRESSED | MEDIUM | `install_net` returns `existing.get("enabled")`, which can be None (net.py:88); tests/asks/test_asks.py:609 uses a row with no `enabled` key; plan:192 does not say what happens with a missing `enabled` or non-boolean `reuseSession` |
| INV-007 | guard_conditions | "Recreate the job" is one safe operation and the removal verb exists | UNADDRESSED | MEDIUM | Recreate is remove then create, not atomic; a failed create after the remove deletes the safety net; `find_net` matches by name only (net.py:73-74); `automations remove` needs an id the harness takes from the create reply (harness.py:618) while FakeOrca rows have none (test_asks.py:552); the plan's fallback (plan:186) makes plan:192 unpassable |
| INV-008 | guard_conditions | Variant-1 F3 is safely non-blocking because a strict id pattern lets both instructions hold | UNADDRESSED | MEDIUM | The pattern `[^-].*` (policy.py:31) admits the harness token `<arg>` because `shape_ok` uses `re.fullmatch` (tests/engine/callsites.py:197), breaking tests/engine/test_callsite_inventory.py:498-502; if Orca's remove takes `--id`, test_allowlist_asks.py:123 refuses `["automations","remove","--id","x","--json"]` and any id pattern accepting `x` fails it; Orca's id format is unchecked |
| INV-009 | count_divergence | The merged verdict's "3 blocking" agrees with the machine-readable findings records | UNADDRESSED | MEDIUM | The original findings blocks carry `blocking:true` five times (variant-1 F1, F2, F3; variant-2 F1, F2); variant-1 F1's claim still says "pinned by 3 tests" though X-005 conceded two; variant-2's table says MEDIUM where its block says MAJOR; a merge that copies blocks unchanged would count 5 |
| INV-010 | count_divergence | The convergence and finding counts are consistent | ADDRESSED | LOW | L1 = 3, L2 = 13, L3 = 8, total 24 matches diff-analysis.md; findings 8 + 3 = 11 raw, 10 unique after merging variant-1 F4 with variant-2 F2; 3 blocking + 5 MAJOR + 2 MINOR = 10 |
| INV-011 | guard_conditions | The consensus applies one blocking rule to every finding | UNADDRESSED | MEDIUM | F3 and F4 were downgraded because a way out exists (round2-rebuttal-1), while variant-1 F1 and variant-2 F1 also have a way out and stay blocking; the labels are not principled, though the plan fails either way |
| INV-012 | state_variables | The agreed remedy for the Task 5 "writes nothing" conflict is a single fix | UNADDRESSED | MEDIUM | Variant-1 recommends moving both the record write and the waiting-state writes out of the answer function; rebuttal 2 keeps the first-seen record write inside and moves only the waiting state; the two remedies change Task 4's checks (plan:77, :81) and Task 10's "every answer case" test (plan:165) differently |
| INV-013 | collection_boundaries | The three blocking findings each rest on one card with low calibrated confidence, so they could be wrong | ADDRESSED | LOW | The fault-finder re-read net.py:52, tests/asks/test_asks.py:552, :563-566, :596 and plan:173, :180; all three hold; the plan lines cited match the file on disk |

Sufficiency challenge (category sufficiency_challenge, folded into the rows above; no branch-trace.md artifact exists in this run): the claim "fixing the three blocking findings makes the plan passable" is falsified by INV-001 (only one create template is allowed by test_allowlist_asks.py:106-108), INV-008 (the removal argv conflicts with test_allowlist_asks.py:123 or test_callsite_inventory.py:498-502 if Orca's verb takes `--id` or ids have no fixed format) and INV-005 (tests pass but the requirement is unmet in production).

## Summary

- **Total findings**: 13
- **ADDRESSED**: 2
- **UNADDRESSED**: 11
  - HIGH: 0
  - MEDIUM: 10
  - LOW: 1

Gate result: no HIGH-severity UNADDRESSED invariant, so convergence is not blocked. WARNING: 10 MEDIUM-severity UNADDRESSED invariants (INV-001, INV-002, INV-003, INV-005, INV-006, INV-007, INV-008, INV-009, INV-011, INV-012) do not block convergence and are carried into the refactor plan as required statements of the merged verdict.
