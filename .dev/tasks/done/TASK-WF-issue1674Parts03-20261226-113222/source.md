Issue 1674, parts 03 and 04 (one joined plan), of the finding follow-ups experiment in .dev/eval-workspaces/exp-finding-followups/. Part 03 (.dev/issues/1674/sub-issues/03-answer-packets-and-proof-check.md): prompts/answer.md, answer.py (packet builder and proof check of each answer), test_answer.py. Part 04 (.dev/issues/1674/sub-issues/04-serious-rule-joining-and-drafts.md): drafts.py (serious rule applied last, same-problem joining, draft files with secret scan), the serious word list added to pass-rule.json, test_drafts.py. Full rules: .dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md (sections 2.2, 2.3, 2.5, 2.6, 2.11; FR-6, FR-8, FR-9, FR-10, FR-11; D3, D4) and design-spec.md in the same folder (sections 2 to 4 and 6). Build on the merged parts 01 and 02 (schema.py, notes.py, issues.py in the same folder). Tests are written first and must fail before the code exists. No network and no model call anywhere; nothing is posted to GitHub; no installed command, skill, agent or hook changes. Owner answer on the size limit, chat to the coordinator, 2026-12-26 08:45 UTC: 'code only with cuts': the 2,000-line limit (NFR-1) stays and counts only code and prompt files (499 counted so far: issues.py 138, notes.py 306, schema.py 55); test files, plans and result files do not count. Cut c applies to part 04: issue drafts carry NO suggested owner and NO due date (so no owner rule, no due-date rule and no test for a landing subject without a login). Cut b is NOT applied: the proof rule of part 03 keeps all three kinds of fixed (after landing, before landing, code removed). Aim: about 270 counted lines for part 03 and about 150 for part 04; the plan states the counted lines and the total beside them. One plan covers both parts; pull request text says Refs IronbellyOrg/IronClaude#1674 (parts 03 and 04) with no closing word.

## Findings of the first review that this plan must repair

This source replaces the one of the plan package TASK-WF-issue1674Parts03-20261226-084736, whose first review failed with 10 blocking findings (report: .dev/reflect/pre-issue1674Parts03-20261226085535/REPORT.md; the agreed repair text for each plan line is in its section "Recommendations" and in .dev/reflect/pre-issue1674Parts03-20261226085535/adversarial/merged-card.md, section "Fix texts by plan line"). The new plan keeps what the first plan had right and repairs the following.

Blocking findings to fix:

- M1: a serious word must count only where it starts a word, so `hang` no longer matches inside "change" (185 of 263 raised findings were raised only that way).
- M2: the serious word list is matched against the finding's text with every `path:number` citation word and every `ac=` word removed (requirements line 112: "not its path").
- M3: the same-problem rule compares the texts with every citation word and every `ac=` word removed, so the same path alone never joins two findings (part 04 line 21).
- M4: "code removed" passes only when every cited line of at least 20 characters that are not white space is absent at the pool commit; one removed quoted line is not enough (part 03 line 23).
- M5: a serious finding with no reply becomes `needs a decision` and is listed first for a person (requirements line 114).
- M6: all findings are joined first; only then a group with a recorded source is taken out of the open problems (requirements lines 101 and 162).
- M7: for `put off`, a quote from the finding's own text counts only when the problem is something missing, shown by a `reason` that starts with `missing` (part 03 line 25).
- M8: a stage 2 finding that matches a closed stage 1 group is added to that group's source list and marked not rated (part 04 lines 22 and 46).
- M9: after a scan hit the pointer names the file the quote came from (`see <quote_path>`), or the finding (`see finding <id>`), with no line number (requirements line 251).
- M10 (safety): the returned draft row holds only redacted values, the pointer for a shortened draft and four empty fields for a blocked draft.

Text of the first plan that the new plan must not repeat (Medium findings that counted, and the stated readings):

- M11: do not say that a candidate commit "comes after landing"; say that this plan reads it as "not reachable from the landing commit" and test a merged side-branch commit.
- M12: the prompt must state the reply form the checker accepts (a `quote_path` relative to the export folder, a quote without sign and line number, the full commit hash, the word `missing`), and the text check must look for it.
- M13: the draft's title, problem, consequence and evidence all come from one source, the first rated source whose final answer is `put off`.
- M14: the 400-line check must ask for exactly 400 changed lines and pin that the limit is filled by cutting inside a commit.
- M15: the two records written after `git add` are staged by one more `git add .dev/tasks/`.
- Readings the plan must state as its own: "code removed" is tested line by line with its known limits (moved, re-indented and renamed code; no rename read is built); a group whose rated sources are all `needs a decision` gets no draft; removing the `ac=` word is the plan's reading; a pointer has no line number; the number of recorded findings is defined here and printed by part 07.

## Revision 1

- Replaces package: TASK-WF-issue1674Parts03-20261226-095839 (archived under .dev/tasks/archive/TASK-WF-issue1674Parts03-20261226-095839/)
- Review report: .dev/reflect/pre-issue1674Parts03-20261226100316/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1674Parts03-20261226-112517 (archived under .dev/tasks/archive/TASK-WF-issue1674Parts03-20261226-112517/)
- Review report: .dev/reflect/rereview-issue1674Parts03-20261226113000/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
