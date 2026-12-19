# Diff Analysis: reviewer-card Comparison

<!-- Step 1 output of sc:adversarial Mode A; produced by an analytical agent (read-only), persisted unchanged by the orchestrator 2026-12-10T20:49Z -->

## Metadata

| Field | Value |
|---|---|
| Timestamp | 2026-12-10 |
| Variants | 2 |
| Variant 1 | variant-1-original.md (analyzer, 9 findings, 2 blocking) |
| Variant 2 | variant-2-original.md (qa, 4 findings, 3 blocking) |
| Structural differences | 9 |
| Content differences | 6 |
| Contradictions | 4 |
| Unique contributions | 11 |
| Shared assumptions | 8 (3 UNSTATED and promoted, 1 CONTRADICTED, 4 STATED) |
| Verification method | Read and Grep only. |

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Tag |
|---|---|---|---|---|---|
| S-001 | Card layout | Prose, then a list of 7 checks that passed (V1:11-18), then 2 numbered blocking items (V1:22-23), then a findings-v2 block with 9 rows (V1:27-37) | Header with a verdict (V2:9-13), a 4-row deviation table (V2:17-22), an adherence summary (V2:24-31), notes, then a findings-v2 block with 4 rows (V2:41-46) | Low | L2 |
| S-002 | Reviewer identity | `model_observed: claude-gw-tier1b`; self-report agrees (V1:4, V1:39) | `model_observed: unknown (... identity_mismatch_suspected)`; self-report says "OpenAI ChatGPT" (V2:4, V2:48); heterogeneity and blind-calibration guarantees cannot be checked for this card | Medium | L3 |
| S-003 | Negative evidence | Lists 7 checks that found nothing (V1:12-18) | No list of passed checks; gives counts 46 units, 39 adherent (V2:26-28) | Medium | L2 |
| S-004 | Severity agreement inside the card | Prose and block agree: F1, F2 blocking (V1:22-23) and MAJOR blocking:true (V1:28-29) | Table marks F1-F3 MEDIUM (V2:19-21) but block marks them MAJOR blocking:true (V2:42-44); F4 Medium in table, MAJOR in block | Medium | L1 |
| S-005 | Deviation taxonomy | Labels Decision and Missing; categories unpassable-check, missing-requirement | Labels all 4 "Drift" (V2:19-22), a post-execution (UC-2) category, in a pre-execution review | Medium | L2 |
| S-006 | Anchoring on an earlier card | "I confirm the T1 card's F1 and F2 ... raised their grade to blocking" (V1:20): not independent of the T1 card | Mentions no earlier card | Medium | L2 |
| S-007 | Citation roles | Gives code and test files role:"plan" (V1:28, V1:31): mislabelled | Design and source citations role:"spec" (V2:44): consistent | Low | L1 |
| S-008 | Remediation guidance | Names a working pattern only for F1 (test_asks.py:436-455) | Concrete fix for every finding | Low | L2 |
| S-009 | Verdict line | No overall verdict | "FAIL — three blocking findings" (V2:13) | Low | L1 |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Evidence check | Severity | Tag |
|---|---|---|---|---|---|---|
| C-001 | Task 3 cut-tail test built with `_tail` plus padding | F1 MAJOR blocking; padding after the records, exact-RELAY_SEND case fails on correct code; the `uv run --project` and worker cases "would pass without testing anything" (V1:22, V1:28) | F1 MAJOR blocking (table MEDIUM); same mechanism; fix: padding before the records and assert the tail holds the command (V2:19, V2:42) | Confirmed: tests/sweep/test_asks.py:70-85 writes records then filler; plan:57 says "using the `_tail` helper (:70) with padding"; once past 256 KiB the tail holds only filler, so the two negative cases pass vacuously | High | L3 |
| C-002 | Task 5 breaks three whole-dict tests on `ask_coverage` | F2 blocking; test_report.py:768-774, 777-787, 797-801 | F2 blocking; :770-774, :783-787, :797-801 with exact fix | Confirmed: test_report.py:770, :783, :797 compare with == against 3 keys; Task 5 names only test_cli_contract.py (plan:78) yet requires `uv run pytest tests/sweep -q` (plan:81); tests/observe/test_sweepfile.py:152-156 does not compare output, so it does not break | High | L3 |
| C-003 | No check for the allowed-file limit or type errors (INF-043, INF-044) | Part of F8, MINOR, non-blocking (V1:35) | F4 MAJOR non-blocking (table MEDIUM) (V2:22, V2:45) | Confirmed: source.md:37-38; Task 7 runs only pytest and ruff (plan:103) | Medium | L2 |
| C-004 | Review of code listing resolution values (`coverage_excluded`) | V1 ran the check: no consumer outside store.py (V1:16); F8 records the missing step, MINOR (V1:35) | F3 MAJOR blocking: no task performs the review (V2:21, V2:44) | Design requires the review (merged-output.md:26, :41); plan has no step (plan:85-103); Grep finds reply_observed only in store.py and tests, so the outcome is "none found" | Medium | L2 |
| C-005 | Owner's go for Task 8 | F5 non-blocking: Tasks 3-7 ship before Task 8's go; a refused go leaves code unmatched by WORKER-CONTRACT.md:145,150,157 (V1:32) | Says tasks cover "the owner-approval stop" and "All six Amendment points have substantive task coverage" (V2:30-31) | Plan puts the go only on Task 8 (plan:111); design: "excluding them needs the contract to say so (owner's go)" (merged-output.md:82), supporting V1 | High | L3 |
| C-006 | Coverage accounting | No counts; INF rows inside findings | 46 units, 39 adherent, 6 drift units, INF-045 unverifiable (V2:26-29) | Counts cannot be checked against the card's own 4 findings | Low | L2 |

## Contradictions

| # | Opposing claims | Variant 1 text | Variant 2 text | Resolution (evidence) | Severity | Tag |
|---|---|---|---|---|---|---|
| X-001 | Is the missing resolution-consumer review blocking? | "blocking":false (F8, V1:35); own check found no consumer outside store.py (V1:16) | "blocking":true (F3, V2:44); verdict "three blocking findings" (V2:13) | V1 better supported: the grep agrees with V1:16; the design only requires the review to be done and recorded; recording "none found" is traceability, not correctness. Real gap, non-blocking. | High | L2 |
| X-002 | Does the plan follow the merged design? | "The plan follows the merged design" (V1:9) | Omitted mandatory resolution-consumer review (V2:26, V2:30) | V2 right on the fact; V1:9 overstates, and V1's own F8 concedes the omission | Medium | L1 |
| X-003 | Is the owner-go gating adequate? | "a refused go leaves shipped behaviour unmatched by WORKER-CONTRACT.md:145,150,157" (V1:32) | "direct reading confirms tasks for ... the owner-approval stop" (V2:31) | Partly opposed: V2 checks a stop exists (plan:111); V1 checks timing and scope, the real risk; V1 stands | High | L3 |
| X-004 | Severity of the type-check and file-limit gap | MINOR (V1:35) | MAJOR (V2:45) | Both non-blocking; V2 calls it "not evidence that the proposed code violates either requirement", which fits MINOR | Low | L1 |

## Unique Contributions

| # | Card | Finding | Verified | Value | Severity |
|---|---|---|---|---|---|
| U-001 | V1 F4 (V1:31) | Ask-id sid from `path.stem`, row-id sid from last record's sessionId; Task 6's session match can miss resumed or copied transcripts | Yes: probes.py:933, classify.py:1076, probes.py:924-928 | High | Medium |
| U-002 | V1 F5 (V1:32) | Tasks 3-7 change behaviour ahead of the owner's go on the contract | Yes (X-003) | High | High |
| U-003 | V1 F1 extra (V1:22) | The `uv run --project` and worker cases pass without testing anything under padding-after | Yes (C-001) | Medium | Medium |
| U-004 | V1 F3 (V1:30) | Task 4 test builders cannot set `ask_coverage_unknown` or `excluded`; `_tail_result` forces a tab-map entry | Partly: test_classify.py:176-197 tail() takes no coverage args; :1677 forces tab_map=(entry("S"),); "forces an Orca join" overstated; plan also offers the window setup at :141 (plan:68) | Medium | Medium |
| U-005 | V1 F7 (V1:34) | Module docstring report.py:23-26 still says "no assistant record", no `excluded_rows` | Yes: report.py:24-25; Task 5 fixes only :411-413 and :900-906 | Medium | Low |
| U-006 | V1 F9 (V1:36) | Task 7's first check() test needs run_id None or the payload's Run in scope | Yes: store.py:137, relay.py:195 | Medium | Low |
| U-007 | V1 F6 (V1:33) | Task 6's `observe` caller lines are stale | Yes: tests/asks/test_asks.py:163-632, tests/paid/test_terminal_asks_real.py:692,711 | Low | Low |
| U-008 | V1 (V1:12-18) | Seven checks that found nothing | test_cli_contract.py:1074 exact key set and resolution-consumer check confirmed; import cycle and REPORT.md:62 not checked | Medium | Low |
| U-009 | V2 F1 fix (V2:19) | Guard assertion that the cut tail still holds the command | n/a (proposal) | Medium | Low |
| U-010 | V2 (V2:29) | INF-045 unverifiable before execution | Yes | Low | Low |
| U-011 | V2 (V2:30-31) | Checks the 6 Amendment points against the tasks | Mostly; misses V1 F5 | Low | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status | Tag |
|---|---|---|---|---|---|
| A-001 | The implementer uses `_tail` as it is now; neither card considers a one-line helper change such as `pad_before` | V1:22, V2:19 treat the helper signature as fixed | Decides whether F1 is "unpassable as written" or a slip the executor could fix; does not change that the plan text is wrong. **Promoted.** | UNSTATED | L3 |
| A-002 | A failing acceptance check makes a plan finding blocking, even though /sc:implement's per-task QA would see pytest fail and update the dicts | V1:23, V2:20 | F2's blocking grade depends on the rubric, not the code; nothing in Task 5 forbids editing other tests. **Promoted.** | UNSTATED | L3 |
| A-003 | A missing review step is a plan defect, versus a defect only when the review's outcome would change code | V2 F3 blocking, V1 F8 minor | Source of X-001. **Promoted.** | UNSTATED | L2 |
| A-004 | The reviewer's own consumer check satisfies the design's requirement | V1:16 implies yes; V2:21 says the plan must record it | Drives X-001 | CONTRADICTED | L2 |
| A-005 | TRANSCRIPT_TAIL stays 256 KiB | V1:12; plan:21 | Both F1 analyses depend on it | STATED | L3 |
| A-006 | `excluded_rows` always present, even when empty | V2:20; plan:75 | F2 exists only because of this | STATED | L3 |
| A-007 | Pre-execution review, no diff | V2:11, V2:35 | Limits regression claims | STATED | L2 |
| A-008 | INF-043 and INF-044 need an explicit plan check; ruff alone is not enough | V1:35, V2:22, V2:45 | Both non-blocking | STATED | L2 |

## Summary

- Totals: 9 structural, 6 content, 4 contradictions, 11 unique contributions, 8 shared assumptions (3 promoted UNSTATED: A-001, A-002, A-003; 1 CONTRADICTED: A-004).
- High-severity IDs: C-001, C-002, C-005, X-001, X-003, U-002.
- Agreed real blocking findings: Task 3 `_tail` padding layout (C-001); three exact-dict tests Task 5 breaks (C-002).
- Classification ruling (analyst): V2 F3 real but over-graded, should be non-blocking (X-001); V2 "Drift" labels misuse the post-execution taxonomy (S-005); V2 table contradicts its block (S-004); V2 identity unverifiable (S-002).
- V2 missed, V1 caught: owner-go ordering (U-002/X-003), session-id source mismatch (U-001), vacuous negative cases (U-003), stale docstring report.py:23-26 (U-005), Run-scope gap in Task 7's test (U-006).
- V1 missed or overstated: "The plan follows the merged design" (X-002); `_tail_result` "forces an Orca join" (U-004); anchored on the T1 card (S-006).
- Both missed: plan constraint plan:26 says "Edit `src/superclaude/` only", yet Tasks 2-7 add or edit tests under tests/sweep/ and tests/asks/, conflicting with the file-limit requirement (INF-043); neither listed other readers of the sweep JSON (tests/observe/test_sweepfile.py:151-159 accepts and ignores `ask_coverage`, safe).
- Not checked by the analyst: V1's import-cycle claim, REPORT.md:62 measurement, readers Task 8 lists for the contract.
