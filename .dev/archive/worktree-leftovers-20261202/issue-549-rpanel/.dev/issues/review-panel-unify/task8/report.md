# #992 sub-issue update (2026-12-02)

Owner's go in chat, 2026-12-02: "Update all subissues of 992. Assign to ironbelly, set pipeline to full + submit and then determine the most appropriate first stage." Writes made by a subagent; it could not write this file, so the coordinator saved its report here and re-read every field independently afterwards (see "Independent read-back").

## Targets found
- Live sub-issues of #992, open: #998, #1000, #1001, #1002, #1003, #1004, #1006, #1007, #1009, #1010, #1011.
- Also listed: #550 (open, skipped by the owner's 2026-12-01 ruling that it gets no edit) and #997, #1005, #1008 (closed, skipped).
- #1040 to #1043 are not sub-issues; left alone.
- Project #2 "Ironclaude - Development" field ids re-checked live: Pipeline "Full Submit" `332fcfe9`; Status Research `5fb21885`, Spec `127a84f0`, Plan `ab35640d`, Implement `b34aef47`, Debug `4ba8e710`.

## Stage choices
| Issue | Title | Stage | Reason |
|---|---|---|---|
| #998 | RP-2 Caller map, entry-point document and "ledger" glossary | Research | Goals G1 to G3 rebuild the live call paths and the four meanings of "ledger" from code, and "Not verified" says line numbers and the cli-eval path must be re-read first. |
| #1000 | RP-3 Tasklist experiment inventory | Research | The TL;DR asks for an inventory, one row per experiment classed proven, not proven or untested, with an evidence path. |
| #1001 | RP-4 Unification plan (decision record) | Spec | G6 defines the end-state core finding format, the 7 findings-v2 fields and `ledger/2`, and Gate P is a `/sc:spec-panel` review. |
| #1002 | RP-5 One shared finding model in code | Plan | G1 to G5 touch five source files and five test files in a diff of up to 800 lines. |
| #1003 | RP-6 Spec-panel prose folds and end-to-end loop test | Implement | Proposed names two prose files and one loop test; Done-when names exact files and a pytest command. |
| #1004 | RP-7 Commit stoprule into the repo | Plan | Size L, under 3,000 lines, four pieces through an 11-contract port list. |
| #1006 | RP-9 Shared telemetry record | Implement | Optional fields in `telemetry.py`, under 300 lines, tests named. |
| #1007 | RP-10 Reflect `panel` engine, opt-in | Plan | Size L, under 900 lines, plus a G-Q1 run under D3-b before any default flip. |
| #1009 | RP-12 Cross-caller integration check and final caller document | Implement | N1: "test and document only"; D2-b drops the workflow leg. |
| #1010 | RP-13 Fold in and re-test proven designs | Research | First reads RP-3's inventory, then closes "none proven" or re-tests blind (G-Q2). |
| #1011 | RP-14 Closeout of #549 transition items | Research | G1 and Done-when ask for evidence records (Gate C `git log`, AC5, AC6, AC8, `orca worktree list`); no code. |

Choices that could reasonably go another way (subagent's note): #998 and #1011 to Implement (their files are named); #1010 to Plan.

## Writes made
All 11 were already items of Project #2 (nothing added). Pipeline went from empty to "Full Submit" on all 11. Status went from Backlog to the stage above on all 11. `ironbelly` was assigned to the 10 that had no assignee (#998 already had it). No comments, labels, bodies, closures or worktrees were touched.

## Independent read-back
Coordinator re-read all 12 (2026-12-02 05:15 UTC, GraphQL on Project #2): every target shows `ironbelly`, Pipeline "Full Submit" and the Status in the table; #550 still has no assignee, Status Backlog and no Pipeline value.

## Skipped and why
- #550: owner's 2026-12-01 ruling, no edit.
- #997, #1005, #1008: closed.
- #1040 to #1043: not sub-issues.

## Problems
- The subagent's tool refused to write this report file; the coordinator wrote it from the subagent's returned text.
- None otherwise.

## Milestone (2026-12-02 05:21 UTC)
Owner in chat: "Also add the all to milestone rel-7.0.0". Milestone rel-7.0.0 (number 1, open) set on #1000, #1001, #1002, #1003, #1004, #1006, #1007, #1009, #1010, each read back. #998 and #1011 already had it. Not set: #992, #1040 to #1043 (not part of the update just made; owner to say), #550 (no-edit ruling).
- 05:23 UTC: owner "Yes with 992 only": rel-7.0.0 set on #992, read back.
