# Rule trace: made-up examples through the current scanner and the planned rule

Made by the debate orchestrator on 2026-12-24, before the debate, as shared evidence for both advocates.

- "Old scanner" is the real `assignment` pattern, imported from `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` (lines 26 to 29).
- "Planned rule" is the old pattern plus a throwaway prototype of the plan's text (Task 1, plan lines 30 to 35; Task 2, plan lines 55 to 57). It is ONE reading of the plan. No plan, source or test file was changed. The prototype is not the finished code and a different reading of the text could behave differently.
- All examples are made up. No text of a saved issue is shown.

| case | old scanner | planned rule | change |
|---|---|---|---|
| R1-F1 quoted name + is: `` The "token" is required `` | quiet | flag | NEW FLAG |
| R1-F1 underscore name + is: `` the access_token is expired `` | quiet | flag | NEW FLAG |
| control: bare name + is, long word: `` the token is required `` | flag | flag | none |
| control: bare name + is, short word: `` the token is set `` | quiet | quiet | none |
| R1-F2 field list inside a code span: `` `token: id,name` `` | quiet | flag | NEW FLAG |
| R1-F2 same, bold: `` **token: id,name** `` | quiet | flag | NEW FLAG |
| control: field list, no span: `` token: id,name `` | quiet | quiet | none |
| control: field list, 4+ letter first field: `` token: name,id `` | flag | flag | none |
| R1-F3 grouped number, colon: `` max token: 128,000 `` | quiet | flag | NEW FLAG |
| R1-F3 grouped number, is: `` token is 4,096 `` | quiet | flag | NEW FLAG |
| control: ungrouped number: `` max token: 128000 `` | flag | flag | none |
| R2-F1 list, 2-letter first field, digit in second: `` token: id,sha256 `` | quiet | flag | NEW FLAG |
| R2-F1 same, quoted: `` token: "id,sha256" `` | quiet | flag | NEW FLAG |
| R1-F4 command in a code span: `` token is `gh auth token` `` | quiet | flag | NEW FLAG |
| R1-F4 JSON null, quoted name: `` "token": null `` | quiet | flag | NEW FLAG |
| R1-F4 None, underscore name: `` next_token = None `` | quiet | flag | NEW FLAG |
| control: bare name null: `` token: null `` | flag | flag | none |
| R1-F5 underscore name, value starts with a dollar sign and a capital, then more text | quiet | quiet | none (still missed) |
| R1-F5 variant: bare name, value starts with a dollar sign and a capital, then an early comma | quiet | quiet | none (still missed) |
| control: whole value is one reference: `` DB_PASSWORD="$DB_PASS" `` | quiet | quiet | none |

Saved issues, `assignment` kind only: 687 issues, held 9 by the old scanner and 9 by the planned rule; 51239 lines, held 11 and 11. The plan author's own figures (10 and 10, 15 and 15, in `t1-card.md`) are higher; the likely reason is that they count every kind, but this was not checked.

What the trace shows and does not show: each card's examples behave as the card says under this reading. It does not decide how serious any of them is.
