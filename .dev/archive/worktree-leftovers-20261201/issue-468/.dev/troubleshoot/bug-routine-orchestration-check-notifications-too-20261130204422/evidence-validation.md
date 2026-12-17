# Evidence Validation Report (first validation, persisted by the orchestrator on receipt)

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/REPORT.md.draft
**Timestamp**: 2026-11-30T21:05:15Z
**Total citations**: 13 Evidence items (9 file:line items, 4 command items), plus 5 body-only file:line citations
**Verified**: 9 of 9 Evidence file:line items; the body-only citations read also matched
**Dropped**: 0
**Passed through (command, no reexec)**: 4 (items 9 to 12), checked for consistency by reading
**Suggested report status**: partial. Structural result FAIL on A6 (needs orchestrator repair and revalidation before publication). Not blocked (A8 did not fire). Never `success`.

## Verified citations

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line | src/superclaude/core/WORKER-CONTRACT.md:104 | verified, wait command verbatim |
| 2 | file:line | WORKER-CONTRACT.md:106, :107 | verified |
| 3 | file:line | WORKER-CONTRACT.md:108, :111 | verified; the `heartbeat` quote sits inside the :111 per-type bullet |
| 4 | file:line | WORKER-CONTRACT.md:113, range 102-117 | verified; lines 98-119 read, no heartbeat-only-batch rule and no re-arm rule, absence claim holds |
| 5 | file:line | src/superclaude/output-styles/pragmatic.md:22, :25 | verified, verbatim |
| 6 | file:line | /home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:64 | verified (`if (consumers.length === 0) {`; :58-63 and :65-69 support the parenthetical); older checkout already flagged |
| 7 | file:line | transcript f4243508-....jsonl:2762 and :2758 | verified: :2762 is a Bash tool_use with `run_in_background:true` running an armed all-nine wait inside `seq 1 24`; :2758 is the background `check --peek --json` logger every 60 s |
| 8 | file:line | transcript :2021, :2424 | verified: both are `queue-operation` Monitor notifications with the quoted labels; shows only the labels, the Monitor filters were not read |
| 13 | file:line | IronOrca mailbox-pointer-delivery.ts:42, :71, :82, :87, :93-95 | verified; :42 is `if (leaf.lastAgentStatus !== 'idle' || ...) { return }`. In wait-log.jsonl line 1 the heartbeats were created 20:01:26, 20:01:48 and 20:02:33 with `delivered_at:null` and the wait returned at 20:02:42; "without a prompt" is not shown by that line and rests on the prompt list ending at 20:01:18 (O4); the report never shows the agent was non-idle |

Body-only citations also read and matching: CHANGELOG.md:177 and :184; tests/commands/test_sweep_command.py:559-568; tests/skills/test_worker_contract.py:918-933; src/superclaude/hooks/scripts/pragmatic-subagent.js:7; src/superclaude/skills/sc-sweep-protocol/SKILL.md:33-35. Not checked: src/superclaude/cli/observe/questions.py, issues 716-718, the docs refs.

## Dropped citations

none. No citation failed on file, line or snippet.

## Passed-through citations (command, allow_command_reexec=false)

| # | Note |
|---|------|
| 9 | Not re-run. A Grep over wait-log.jsonl finds exactly 22 distinct `deliveryId` values; line 1 is the mixed delivery (3 heartbeats, 2 worker_done, 1 question); 11 + 3 = 14 distinct heartbeats, matching O1 and O2. |
| 10 | Not re-run. The transcript has entries at all five owner-turn times (lines 2797-2800, 2818-2819, 3225-3228, 3542-3545, 3588-3591); "why is 766 sitting idle" is at line 2797; the five wait-log returns exist at the stated times and their ids match O7. ONE NUMBER IS WRONG: the reported gap "4 to 18 s" is not what the times give (20:42:46 to 20:42:47.469 is about 1 s; 20:03:13 to 20:03:10.003 is about 3 s); the gaps are roughly 1 to 18 s. The claim that each delivery sits next to an owner turn is unaffected. |
| 11 | Not re-run. Rates are arithmetically consistent (36 / 65.2 = 0.55; 20 / 41.1 = 0.49); the transcript has 3886 lines; tables not recounted. |
| 12 | Not re-run. All 16 listed lines contain "You have N orchestration message(s)"; the 10 readable and 6 unreadable rows reconcile with the type breakdown. The count of 16 cannot be reproduced by reading: other prompt-text lines exist (for example a queue-operation enqueue at line 1671, 19:28:32, "You have 2 orchestration messages", and lines 1004-1008); most look like `last-prompt` echoes, but 1671 may be a prompt not in the 16. The 16 comes from SUMMARY.md and was not cross-checked against it. |

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | none | none | the Diagnosis headline is UNDETERMINED with no enum token; max calibrated 0.58 (tier1, RCA), QE and SA 0.30 |
| A2 | skipped | none | none | input absent: diff_path (null) |
| A3 | no | none | none | report Date 21:04:22Z is earlier than the draft mtime 21:05:13Z and not T00:00:00Z; the system-architect Timestamp 21:10:00Z was already flagged in the report |
| A4 | no | none | none | "Pipeline hardening not applicable" is not_applicable, in the contract set |
| A5 | yes | `consensus_on_unobserved` | partial | candidate-fixes.md says "consensus on an unobserved variable (assertion A5)"; Wave 4 not invoked; the system-architect card is `source_static` and makes a dynamic claim, with Reference-context `true` from O7; the draft is already `partial` and keeps the variable as pending measurements |
| A6 | yes | `reference_value_not_literal` | FAIL: the orchestrator must repair and revalidate before publication; status suggestion stays partial | tier1-hypothesis.md:74 read `n/a (first instrumented run, and O7 did not separate owner turns)`; tier2-quality-engineer-hypothesis.md:76 read `n/a (first instrumented run).`; neither was exact `n/a` and `first_instrumented_run` was unknown, so the first-run exemption did not apply. Borderline, not counted: tier2-system-architect-hypothesis.md:92 (`true (observed pre-change: ...)`) and tier2-root-cause-analyst-hypothesis.md:77 (`false. The reference arm is window 2 ...`) put prose after the literal |
| A7 | no | none | none | producers.md has producer-count=0 and execution-locus.md names a concrete RUN-SITE |
| A8 | no | none | none | execution-locus.md is artifact-file and names no CI arm |
| A9 | no | none | none | no separate reference-arm capture identified; the remaining literals conflict (SA `true`, RCA `false`); the only observation, O7, is a failing-arm, time-matched capture later withdrawn as confounded; the report carries no outcome table for these probes; no control certified |
| A10 | no | none | none | verdict is partial, not blocked; diagnosability-tasklist.md shows usable-capture-routes: 2 |

## Notes

- Dropped citations: none; every file:line and snippet matched on first read.
- A6 repair: the Reference-context values in tier1-hypothesis.md:74 and tier2-quality-engineer-hypothesis.md:76 must become one literal or an evidenced exact `n/a`; the report draft does not quote these lines, so the report text needs no change for A6.
- Report text corrections the validator named (it does not rewrite): item 10 and the Diagnosis M3 line say "4 to 18 s", the correct range is about 1 to 18 s; the Summary and Detailed explanation say the 20 armed-window tables are covered by "8 human turns, 8 Monitor events and 3 agent notifications" and no Evidence item supports 8, 8 and 3 (item 10 covers only 5 owner turns); "16 prompts" (Summary, M2, Task 1) is taken from SUMMARY.md and is not reproduced by any Evidence item.
- Evidence limits: item 8 supports only the Monitor labels, not that heartbeats are excluded by the filter; the mailbox-pointer-delivery.ts early return at :42 shows a code path, not that the coordinator was non-idle.
- Test pins :559-568 and :918-933 matched when read; :552, :622, :385 were not read by the validator.
- Input gaps: no `assertion_skipped` beyond A2 (diff_path null); `first_instrumented_run` was unknown, so the A6 first-run exemption was denied.
