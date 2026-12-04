# Reviewer card 1 (persona: analyzer; requested class: sonnet; reviewer_model_self_report: claude-gw-tier1b)

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222116/TASK-WF-issueSummary-20261203-222116.md` (plan line numbers below refer to it).

## Findings

| id | grade | label | location (file:line) | claim | consequence if corrected |
|---|---|---|---|---|---|
| F1 | Blocking (Decision) | HIGH | plan:20 and plan:92; docs/designs/issue-watcher-live-test.md:112-114 | The gate for Tasks 6 to 9 is "the live-test record holds a result line for each of U5, U9 and U11". The record already has `U5: NOT RUN`, `U9: NOT RUN` and `U11: NOT RUN` at lines 112-114, and Task 6 (line 92) lists "NOT RUN" as a result to copy, so the gate is already satisfied. | The gate should require a PASS, FAIL or NOT OBSERVED line for U5, U9 and U11, or an owner chat go to proceed with them still NOT RUN. As written Tasks 6 to 9 may start today, which defeats the source's "after the live test is finished". |
| F2 | Blocking (Decision) | HIGH | plan:106; docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1077, :1743, :1991 | Task 7 says these three lines "name the runbook only by path" and leaves them unchanged. They cite the runbook by line number and quote it (line 1077 cites `issue-watcher-setup.md:5`, `:202`, `:282` and the "`enabled` stays false until an owner-run live test" claim; line 1743 cites `:5,202,282`; line 1991 cites `:384`, section 8.5). Tasks 2, 3 and 5 rewrite section 0 and section 8.5, so those citations become untrue. | The stated reason for leaving these files alone is false, and Task 7's check (plan:109) covers only section numbers and anchors. Task 7 must name these lines for update or for an explicit "dated snapshot, left as is" ruling. |
| F3 | Medium | MEDIUM | plan:98; docs/designs/issue-watcher-live-test.md:101-134 | Task 6's last acceptance bullet requires "every real captured step the owner needs to switch a repository on and off is present once in the runbook, with the command as it ran". The record holds only retry live-test steps and permission-mode rows; no captured run-all, first-run or kill-switch run. The plan forbids inventing results (plan:20). | Reword the bullet to name which record steps count, or drop it. |
| F4 | Medium | MEDIUM | plan:68 and plan:22; src/superclaude/cli/issue_watch/first_run.py:157 and :196 | Under option (b), Task 4 refuses to enable "until the live-test record records what the owner decision requires"; the plan never says what that is, and the Scope constraint (plan:22) excludes `src/` and `tests/issue_watch/test_first_run.py` changes. | Option (b) cannot be built without an unstated rule; fix both before it is selectable. |
| F5 | Medium (consumer-unknown) | MEDIUM | source.md:21; .dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:569; plan:18-22 | SPEC line 569 gates "PR E" on the `docs/designs/orchestrator.md` amendment merging; the plan's Constraints never mention it. Whether it still binds is unverified. | A gate the source names is absent from the plan. |
| F6 | Note | LOW | plan:33 and plan:35 | Task 1's first bullet requires the owner's own words, the third says the decision 2 entry says "option (a)" or "option (b)" and nothing else. | Wording only: add a separate machine line. |
| F7 | Note | LOW | plan:79; docs/designs/issue-watcher-setup.md:797 and :825 | Task 5 names lines 760, 838, 384, 390; lines 797 and 825 also conflict with the automatic path. The Task 5 acceptance bullet at plan:83 covers them. | Name them in Task 5. |
| F8 | Note | LOW | plan:102, :106, :109, :43, :77 | "five documents" versus "seven files"; Task 5 depends on Tasks 2 and 4 only though its acceptance covers section 16 (Task 3). | Cosmetic. |

## Coverage verdict

- INF-001 covered in substance (Tasks 2, 3, 5, 6; caveat F3).
- INF-002 covered (Tasks 4, 5; caveats F4, F7).
- INF-003 covered in substance (Task 8, plan:117-122); it names the open PR rather than a merged one.
- INF-004 partly covered: Constraints plan:18-20 and Task 1 handle the decisions; the live-test gate is vacuous (F1); the SPEC:569 gate is missing (F5).

## Scope checked

Whole plan and source.md; runbook lines 1-40, 336-399, 645-665, 750-927; live-test record 1-12, 95-151; first_run.py 140-229; test_auto_retry_gate.py and test_watcher_docs_wording.py; citations of `issue-watcher-setup` across docs; requirements.md 103-108; SPEC.md 69 and 566-571. Not verified: issue 774 text, the SPEC 569 amendment status.
