# Merge Log

- Base: variant-2-original.md (reviewer 2, qa lens). Plan: refactor-plan.md (18 changes, applied in order).
- Output: /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/artifacts/reflect-pre/adversarial/merged-reviewer-card.md
- Merge date: 2026-12-18 (the date the task gave; the session environment date is 2026-12-19).
- Result: 18 of 18 changes applied, 0 skipped. Counts Blocking 2, Medium 12, Note 10 (24 findings).

## Changes

| # | Status | Before (base) | After (merged) | Provenance tag |
|---|---|---|---|---|
| 1 | applied | no finding on the Task 1 "two asks" test | M1 Blocking (Decision), inserted first, label "inherited specification contradiction" | Variant 1, F1, merged per Change #1 |
| 2 | applied | V2 F3 Blocking mixed proposal and split notice; V1 F2 labelled Drift | M2 Blocking (Missing), proposal only, V2's wider evidence | Variant 1 F2 merged with Variant 2 F3 (proposal part), per Change #2 |
| 3 | applied | split notice inside V2 F3 Blocking | M3 Medium; seven-outside-files claim withdrawn; phase numbering stated | Variant 2 F3 (split-notice part) with INV-008, per Change #3 |
| 4 | applied | V2 F1 Blocking (no diff measure) | M4 Medium, plus INV-007 (400 against "passes 400", what counts) | Variant 2 F1 regraded, with INV-007, per Change #4 |
| 5 | applied | V2 F2 Blocking (full checks only in Task 5) | M5 Medium, plus INV-015; "nothing runs the full suite" withdrawn | Variant 2 F2 regraded, with INV-015, per Change #5 |
| 6 | applied | V2 F4 Medium | M6 Medium, copied | Variant 2 F4, per Change #6 |
| 7 | applied | V2 F5 Medium | M7 Medium, copied | Variant 2 F5, per Change #7 |
| 8 | applied | none | M8 Medium (INV-001), marked unverified lead | Probe INV-001, per Change #8 |
| 9 | applied | none | M9 Medium (INV-002), unverified lead | Probe INV-002, per Change #9 |
| 10 | applied | none | M10 Medium (INV-003), partly confirmed | Probe INV-003, per Change #10 |
| 11 | applied | none | M11 Medium (INV-004), unverified lead | Probe INV-004, per Change #11 |
| 12 | applied | none | M12 Medium (INV-005), confirmed by the orchestrator | Probe INV-005, per Change #12 |
| 13 | applied | none | M13 Medium (INV-006) | Probe INV-006, per Change #13 |
| 14 | applied | none | M14 Medium (INV-014), unverified lead | Probe INV-014, per Change #14 |
| 15 | applied | V2 F6, F7, F8, F9 Notes; probe INV-010 to INV-013; T1 card F3, F4 | M15 (F6), M16 (F8), M17 (F7 qualified), M18 (F9), M19 to M22 (INV-010 to INV-013), M23 (T1 F3), M24 (T1 F4), all Notes | one provenance line per finding (Variant 2, probe, or Tier 1 card) per Change #15 |
| 16 | applied | F7 said the plan carries everything except line 7 | M17 says spec line 11 is carried by plan line 29 in a form that cannot pass (M1) | Variant 2 F7 qualified, base claim replaced with Variant 1 F1, per Change #16 |
| 17 | applied | base grade labels; "Drift" in V1 text | grading rule applied to all 24 grades; "Drift" dropped from M1 and M2 (M1 text says "not Drift"); basis Decision or Missing on the two Blocking findings only | per Change #17 |
| 18 | applied | no limitations statement | `limitations` bullet in the card header: nothing run; INV-001 to INV-004, INV-007, INV-010 to INV-015 are unverified leads | Variant 1 `limitations`, per Change #18 |

"Changes NOT Being Made" were respected: repo-relative evidence paths (S-003), no C-004 claim, INV-009, INV-016 and INV-017 left out.

## Things the merge did that the plan does not spell out (reported, not hidden)

1. Provenance comments are written as `# <!-- Source: ... -->` lines inside the YAML block, because a bare HTML comment inside a YAML list is a parse error. The three document-level HTML comments are at the top of the file, as asked.
2. The `limitations` statement is a header bullet, not a YAML key, because the block holds only the findings list.
3. The plan gives content for M1 to M13 and the Note sources, but not a "consequence" sentence for every finding. Consequences for M8, M9, M11, M14, M19 to M24 and the Task 1 addition in M5 were written from the probe's own remedy text or the base finding's consequence, in the form "task, change". M22's consequence adds that spec line 13 carries the same `payload_hash` fallback wording.
4. `verified_by_orchestrator` is true only for M1 (Change #1 rationale) and M12 (Change #12), partly for M10; all others are false because the sources record no orchestrator re-read. The merge executor's own re-read is in check (d).
5. M2's claim keeps the base sentence that the Tier 1 card graded this Medium (from variant 2 F3).

## Post-merge validation

(a) Ids M1 to M24 contiguous and in order: PASS (parsed the YAML block; 24 entries, M1 to M24, no gap).

(b) Every finding has all nine fields (id, grade, basis, claim, evidence, consequence, source, verified_by_orchestrator, unverified_lead): PASS. `basis` is Decision or Missing for M1 and M2 and null for the other 22. Every claim is 3 sentences or fewer. 24 provenance comments present. One yaml block only.

(c) Counts match 2/12/10: PASS (Blocking M1 to M2, Medium M3 to M14, Note M15 to M24). The plan's grades are unchanged.

(d) Cited file:line were re-read: PASS WITH FOUR UNCONFIRMED. Re-read in this run with Read or sed and matched the claim: the plan, the spec, rulings.md (all lines cited), .dev/issues/1452/launch-prompt.md:24, artifacts/codegraph-grounding.md:31, .dev/issues/1452/worker-debug/troubleshoot/REPORT.md:42, src/superclaude/cli/sweep/asks.py (83-92, 108, 128, 270-273, 624-629, 642-662), ask_format.py (47, 210-211), probes.py:121-124, classify.py (943-946, 1046-1067, 1075-1101), src/superclaude/cli/asks/decision_ingest.py (331-356, 633-661, 749-766, 818-826, 1055-1063), relay.py (126-136, 171-188, 414-442, 489-513), store.py (120-133, 174-202, 220-256), tests/sweep/test_asks.py (612-627, 1397-1398, 1599-1606), tests/sweep/test_relay_contract.py (46-97, 254-273), tests/asks/test_decision_matching.py:296 and :1191, tests/asks/test_decision_rollup.py:902, and Makefile:180, :212, :238 (the three headings of `verify-sync`). A script also checked that all 110 repo-relative citations lie inside their files. Not confirmed, marked unverified in the card (header and M4 evidence): `~/.claude/skills/sc-implement-protocol/SKILL.md:111` and `:135` (the installed copy is outside the read scope; the repo copy has the same text at :114 and :138, so the numbers may differ by 3), and `~/.claude/skills/sc-implement-protocol/refs/qa.md:52` and `refs/managed-workspace.md:55` (matched only in the repo copy at the same line numbers). Two further limits: INV-003's parser path (whether `_KEY_LINE` meets the raw line in `ask_format.parse`) was not read through, as the plan says; and the code lines behind the unverified leads were read, but the leads' runtime claims (tail-window slide, two writers, daily wake) were not traced.

(e) No two findings contradict each other: PASS, with one tension noted. Pairs checked: M1 and M13 and M17 (all keep merge at sweep level, two asks at ledger level); M4 and M5 (both treat Task 5 as the task that may be split off; M5 withdraws the claim that nothing runs the full suite, M4 says the final review checks acceptance, not totals); M2 and M3 (M2 lists the seven outside files as a description duty, M3 says they are already covered by plan line 21, so they are not a missing item); M3 and M7 (both read Task 5 as Phase 4); M9 and M1 (both place two asks at the decision-ledger level). The tension: M22 drops the `payload_hash` fallback in Task 5 while spec line 13 states it, so the spec wording would change too (stated in M22).
