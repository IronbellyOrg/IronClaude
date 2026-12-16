# Diff Analysis: review card Comparison

## Metadata
- Generated: 2026-12-15T21:45:00-06:00
- Variants compared: 2
  - Variant 1 (V1): `variant-1-original.md`, copy of `reviewer-cards/reviewer-1-card.yaml` (reviewer 1, persona analyzer, model class sonnet, calibrated confidence 0.71, 11 findings). Its findings block was rejected twice by the reflect parser; the card text is still a valid input here.
  - Variant 2 (V2): `variant-2-original.md`, copy of `reviewer-cards/reviewer-2-card.yaml` (reviewer 2, persona qa, model class haiku, calibrated confidence 0.66, 8 findings).
- Input type warning: both inputs are `.yaml` files, not markdown. They were copied with trailing whitespace stripped; content is otherwise unchanged.
- Subject of both cards: pre-execution review (UC-1) of the 14-task plan `TASK-WF-planTheWorkInThe-20261215-212052.md` against `source.md`.
- Focus areas: correctness, coverage, deviation-classification.
- Total differences found: 31 (debatable points: 21)
- Categories: structural (4), content (9), contradictions (5), unique (10), shared assumptions (3 promoted)
- Finding cross-reference used below (V1 id / V2 id):
  - check 2 rejects closed stories: V1-F1 / V2-F1
  - regression checker asserts three epics: V1-F2 / V2-F4
  - Task 3 zero swill-ib search: V1-F3 / V2-F6
  - reassign-rows.tsv count and members: V1-F4 / V2-F2
  - 17 versus 18 Clay keys: V1-F5 / V2-F3
  - grep acceptance contradicts own edits: V1-F6 (Tasks 6 and 8) / V2-F7 (Task 8 only)
  - snapshot and baseline defects: V1-F7, V1-F10 / V2-F5 (different defects)
  - V1 only: F8, F9, F11; V2 only: F8

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Card body layout and presentation | Prose verdict, then one bullet per blocking defect naming the finding id in parentheses, then "I ran no commands" | Prose verdict, then a numbered "Deviations" summary of the reviewer's table with grade labels, then a Notes line | Low | L1 |
| S-002 | Finding granularity and bundling | 11 findings (7 blocking, 3 MAJOR non-blocking, 1 MINOR). Bundles the Task 6 and Task 8 grep contradictions into one finding (F6); puts the swill-ib count error inside F3 | 8 findings (7 blocking, 1 MAJOR non-blocking). Bundles the author-field grep failure and the closed-story assignee refresh into one finding (F6) | Medium | L2 |
| S-003 | Grade wording inside claims | Claims carry no grade label; the grade lives only in the severity and blocking fields | Every claim starts with a legacy grade label ("Blocking (Missing):", "Blocking (Decision):", "Medium:") on top of the severity and blocking fields | Low | L1 |
| S-004 | Card metadata presentation | Header model `claude-sonnet-5-5`; self-report line names `claude-gw-tier1b`; per-finding calibration 0.55 to 0.85 | Header model `claude-haiku-5-5`; self-report line names "OpenAI ChatGPT"; per-finding calibration 0.50 to 0.75 | Low | L1 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Level |
|---|-------|--------------------|--------------------|----------|-------|
| C-001 | Check 2 of `check-workmap.py` rejects closed stories, so Task 11 cannot reach ALL PASS (a validation rule) | F1: CRITICAL, blocking, unpassable-check. Cites lines 79-80 and says `plan-stories-live.tsv` has 28 CLOSED rows (lines 109 and 118 for #825 and #1163) | F1: MAJOR, blocking, missing-requirement. Cites lines 74-83, Task 8 (plan lines 113-118), Task 11 (149-153) and `source.md:17-19` (closed stories are kept) | Medium | L3 |
| C-002 | `check-handoff-regressions.py` asserts exactly three epic files (a guard) | F2: CRITICAL, blocking. Cites lines 37-38, plan line 140 (no E4 file) and 153 | F4: MAJOR, blocking. Same lines and plan lines 140, 149-153 | Medium | L3 |
| C-003 | Task 3 acceptance `grep -c swill-ib open-issues-raw.json` prints 0 (a validation rule) | F3: fails because two author fields (lines 10955 and 10989) must stay byte for byte; also only 5 issues, not seven, carry a swill-ib assignee | F6: fails because the author fields (cited 10984-10990) stay, and also because Task 3 writes the live assignees of the closed stories #825 and #1163, which still carry swill-ib, contradicting the zero rule and the revised check 11 | High | L3 |
| C-004 | Task 2's agreement check against `reassign-rows.tsv` | F4: file has 23 rows, not 22; lists #376 and #1261 outside the 24; lacks #313, #825, #1163. MAJOR, blocking | F2: same facts. MAJOR, blocking | Low | L2 |
| C-005 | Task 10's "17 Clay keys of Task 2" | F5: Task 2 lists 18 Clay keys; 13 stay after the five moves. MAJOR, blocking | F3: same, and adds that the 13 include a closed story the spec keeps. MAJOR, blocking | Low | L2 |
| C-006 | Grep acceptance checks that contradict their own edits (validation rule) | F6: Task 6 (split4.sh must keep swill-ib in the jq filter at line 25 and has William in comments at lines 12, 27, 31) and Task 8 (check 10 must still name William). MAJOR, blocking | F7: Task 8 only. MAJOR, blocking | Medium | L3 |
| C-007 | Adequacy of the before-state snapshots used for rollback and comparison (state) | F7: Task 1's list omits `PROCESS.md`, `apply-log.md` and the `apply-xlink.sh` outputs, so Task 13's diff against snapshot copies cannot run (blocking). F10: Task 12's reviewer gets a snapshot with no handoff `stories.json` (non-blocking) | F5: Task 9 reads `snapshots/before-william-removal-15dec/iteration-4-files/stories.json`, which does not exist, and the fallback does not name the file Task 1 creates (blocking) | Medium | L3 |
| C-008 | Task ordering and robustness of hardcoded identifiers (dependency) | F8: Task 5 depends only on Task 2 but its acceptance needs `SPLIT-ALL.tsv` after Task 6. F9: lane id E2-L13 is hardcoded though lane ids are numbered by first appearance. Both MAJOR, non-blocking | Not covered | Medium | L2 |
| C-009 | Audit of the Tier 1 coverage matrix (organization of the review itself) | Not covered (the V1 brief did not ask for it) | F8: the matrix omits requirement-bearing spans (repair preservation, E4 file removal, publish checks, no merge, writing rules, result-file contents); the plan covers them. MAJOR, non-blocking | Low | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact | Level |
|---|-------------------|--------------------|--------------------|--------|-------|
| X-001 | Severity grade of the check-2 closed-story defect | "severity":"CRITICAL" (V1-F1) | "severity":"MAJOR" (V2-F1) | Medium | L2 |
| X-002 | Severity grade of the three-epic assert defect | "severity":"CRITICAL" (V1-F2) | "severity":"MAJOR" (V2-F4) | Medium | L2 |
| X-003 | Location of the swill-ib author fields in `open-issues-raw.json` | "author fields (lines 10955, 10989)" (V1-F3) | "author fields ... (`open-issues-raw.json:10984-10990`)" (V2-F6) | Low | L2 |
| X-004 | Category of the check-2 closed-story defect | "category":"unpassable-check" (V1-F1) | "category":"missing-requirement" (V2-F1) | Low | L2 |
| X-005 | Blocking grade for consequences of the missing handoff stories in the 15 Dec before-state snapshot | Non-blocking: "that folder holds no handoff stories.json. The real baseline is the Task 1 snapshot" (V1-F10, "blocking":false) | Blocking: "the existing snapshot lacks that file ... The specified fallback does not identify the file actually created" (V2-F5, "blocking":true) | Medium | L3 |

Intra-variant note (not a cross-variant contradiction): V2's header says `model: claude-haiku-5-5` while its self-report line says "OpenAI ChatGPT; exact model identifier unavailable" (recorded under S-004).

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V1 | Task 6 grep acceptance contradicts its own edit: adding swill-ib to the jq filter (split4.sh line 25) leaves a swill-ib hit, and William comments at lines 27 and 31 are outside the header Task 6 rewrites (part of V1-F6) | High |
| U-002 | V1 | Task 1 snapshot list omits `PROCESS.md`, `apply-log.md` and `apply-xlink.sh` outputs; Task 13's diff against snapshot copies cannot run and rollback is incomplete (V1-F7) | High |
| U-003 | V1 | Task 5 depends only on Task 2 while its acceptance checks names against `SPLIT-ALL.tsv` after Task 6 (V1-F8) | Medium |
| U-004 | V1 | Lane id E2-L13 is hardcoded in Tasks 11 and 12 although `work-map.sh` numbers lanes per epic by first appearance (V1-F9) | Medium |
| U-005 | V1 | Task 12's reviewer is given `snapshots/before-william-removal-15dec/`, which has no handoff `stories.json` (V1-F10) | Medium |
| U-006 | V1 | Label errors: the script prints "ALL CHECKS PASS"; `check-workmap.py` has 16 William lines, not 15; the E1 goal names no William; `/sc:pr-submit` takes `--body`, not `--body-file` (V1-F11) | Low |
| U-007 | V1 | Only 5 issues carry a swill-ib assignee in `open-issues-raw.json`, not seven as Task 3 says (part of V1-F3) | Low |
| U-008 | V2 | Task 3 refreshes live assignees for every Task 2 key, including the closed #825 and #1163 whose live assignee is still swill-ib, so the refresh itself writes swill-ib into assignee lists and the revised check 11 would fail (part of V2-F6) | High |
| U-009 | V2 | Task 9 names `snapshots/before-william-removal-15dec/iteration-4-files/stories.json`, which the snapshot lacks, and its fallback layout differs from what Task 1 creates (V2-F5) | Medium |
| U-010 | V2 | The Tier 1 coverage matrix omits explicit requirement-bearing spans of the spec (V2-F8) | Low |

## Shared Assumptions

Agreement points scanned: both cards return FAIL; both agree on the facts behind C-001, C-002, C-004, C-005 and the Task 8 half of C-006; both read the plan's acceptance checks as written; both use the brief's grading rule (blocking when a decision, acceptance check or quoted number the plan rests on changes).

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | C-001 (both find check 2 blocks ALL PASS) | Task 11 runs `check-workmap.py` in live mode (no `--no-live` flag), so check 2 executes at all | UNSTATED | Yes |
| A-002 | C-003, C-004, C-005, C-006 (both grade wrong numbers and grep checks as blocking) | The plan's acceptance checks are read literally: a whole-file `grep -c` must print exactly the number written, and an executor may not narrow its scope or correct a quoted number on the fly | UNSTATED | Yes |
| A-003 | X-001, X-002 (both agree the defects are blocking, disagree on CRITICAL versus MAJOR) | The brief defines Blocking, MAJOR non-blocking and MINOR, but no written boundary separates CRITICAL from MAJOR; each reviewer applied its own boundary | UNSTATED | Yes |
| (A-S1) | C-001 | The spec requires keeping the closed stories #825 and #1163 ("closed ones included so counts stay whole") | STATED (V2 cites `source.md:17`) | No |
| (A-S2) | C-002 | No task of the plan edits `check-handoff-regressions.py` | STATED (both) | No |
| (A-S3) | C-007 | `snapshots/before-william-removal-15dec/` holds no handoff `stories.json` | STATED (V1-F10, V2-F5) | No |

Promoted shared-assumption points for debate:

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | Task 11's check run is live (guard: check 2 only runs when LIVE is true) | C-001 | High: if check 2 did not run, V1-F1 / V2-F1 would not block | Open for debate |
| A-002 | Acceptance checks are validation rules read literally | C-003 to C-006 | High: decides whether several findings are blocking | Open for debate |
| A-003 | Boundary between CRITICAL and MAJOR is unwritten | X-001, X-002 | Medium: decides the label_high count of the merged card | Open for debate |

## Summary
- Total structural differences: 4
- Total content differences: 9
- Total contradictions: 5
- Total unique contributions: 10
- Total shared assumptions surfaced: 6 (UNSTATED: 3, STATED: 3, CONTRADICTED: 0)
- Debatable diff points (convergence denominator, S + C + X + A): 4 + 9 + 5 + 3 = 21
- Taxonomy levels: L1 = S-001, S-003, S-004 (3); L2 = S-002, C-004, C-005, C-008, C-009, X-001, X-002, X-003, X-004 (9); L3 = C-001, C-002, C-003, C-006, C-007, X-005, A-001, A-002, A-003 (9)
- Highest-severity items: C-003 (High), U-001, U-002, U-008 (High value)
- Similarity check: 31 differences against 19 distinct findings across the two cards; well above the 10% threshold, so the debate runs.
