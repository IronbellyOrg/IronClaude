# Re-review 1 of TASK-WF-designSpecRegen-20261210-192102

- Reviewer: `reflect-reviewer` (sonnet class), read-only, fresh context, 2026-12-10. Shortened Wave 4 path per the owner's "yes shorten" ruling of 2026-12-10 (one re-review instead of a full panel).
- Plan: `.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-192102/TASK-WF-designSpecRegen-20261210-192102.md`; source: `./source.md` (section 16 lists M1 to M6).
- Verdict: **FAIL**
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 6, "note": 1}

## Prior blocking findings

- M1 RESOLVED: gate at plan line 25 (`test -s` draft, `! grep -q` canary in draft, `! grep -rq` canary in `$E`), `--body-file` of the same draft, failure means no post and no commit; applied to #706 and #954 (line 138), fix issue, #726 and #727 (line 154), bug issues (line 167), #1172 (line 180).
- M2 RESOLVED: line 24 dependency rule; line 67 (G1 No to Task 8); line 124 (G2 Not now and Cannot); line 94 (failed P2); line 154 (B3 rerun question). Tasks 8, 10 and 11 reachable on every path.
- M3 RESOLVED: line 23 stop rules; line 38 preflight wait-or-end question.
- M4 RESOLVED: line 22 wrapper, `<cmd>` with no own redirect, `<out>` `/dev/null` for observe reads; Tasks 5 and 6 read `check --all` from `$T/<step>.out`.
- M5 RESOLVED: line 26 `$T/actions.log`; "Action ledger" heading in Task 1 (line 38); four classes in Task 11 (line 180).
- M6 RESOLVED: Task 6 (line 108) pause after each burst read; acceptance line 114.

## New findings

| Id | Grade | Summary | Evidence | Fix |
|---|---|---|---|---|
| R1 | Blocking (Decision) | Task 11 requires quoting the leak-gate commands (and procedure commands) in the record, but they contain the canary string, so the gate's own `grep -rq Q1172-SYNTHETIC-CANARY $E` matches the record and the final gate, the #1172 post and the commit can never pass. | plan:184 "its two commands and results are quoted in the record"; plan:25 and plan:180 contain `Q1172-SYNTHETIC-CANARY`; plan:180 procedure steps "with command". | Quote gate and send commands in the record with the token replaced by a placeholder such as `<canary prefix>`, and say so in Task 11 and its acceptance line. |
| R2 | Blocking (Decision) | The `git status --porcelain` acceptance check cannot pass: untracked `.dev/reflect/` review folders exist. | plan:187; session start git status shows `?? .dev/reflect/pre-designSpec-20261210133925/`; merged-requirements NFR-007 names only `git diff --name-only origin/integration...HEAD`. | Drop the `git status --porcelain` clause or allow `.dev/reflect/`, keeping the NFR-007 diff check. |
| R3 | Medium | `gh issue create` has no `--title` and no issue-template step. | plan:154, plan:167 | Add a text-free `--title`; drafts follow the issue template. |
| R4 | Medium | Wrapper not directly usable for commands with double quotes or loops. | plan:80 `--objective "t1172 steady"` inside `--text "..."`; plan:108 bursts need a loop. | Inner quotes single or escaped; give one loop form with one `.out` and `.rc`. |
| R5 | Medium | `terminal create`, `send`, `close` are Orca writes not in the allowed list or ledger; preflight reads unlogged. | plan:21, plan:22, plan:80, plan:180 | Add them to the allowed verbs and a ledger class; log preflight reads. |
| R6 | Medium | Done-status rules incomplete (G1 No and unavailable owner at G3 to "blocked"; no rule choosing among three statuses). | source sections 5 and 14; plan:67-72, plan:154, plan:180 | One rule mapping each "not done" cause to the done status. |
| R7 | Medium | No task posts the #1172 comment or removes `$T`; removal line would be an uncommitted edit. | plan:180 | Final step posting #1172 through the gate and `rm -rf $T`; record states the planned removal before commit. |
| R8 | Medium | B3 rerun offered even without a go or test terminal or room under the ceiling. | plan:154, plan:21 | Offer rerun only when a go and terminal exist and it fits under the ceiling. |
| R9 | Note | `delivered_at` asked at R0 before the fresh id is sent (inherited from source section 7). | plan:94 | Say R0 value is "absent before send". |

## Checked

Plan and source in full; `src/superclaude/cli/observe/export.py:128-220` (extract key whitelist carries no text field); merged-requirements FR-002, FR-012, NFR-007 and the ledger; failure routing through Tasks 3, 5, 7, 9, 10 and 11; M1 to M9 and N1; the `.dev/issues/` rule. No task writes under `.dev/issues/`; every GitHub write goes through a draft, the gate and `--body-file`.
