review: 2 of 4

Verdict: PASS (with notes). Prior F1, F2, F3 resolved. N1 to N4 are the second reviewer's; F4 to F7 are still open from the first review.

| Id | Grade | Task | Finding and fix | Evidence |
|---|---|---|---|---|
| F4 | Medium: | 3 | A repaired cut line counted as a finding makes a finished apply partial. Fix: print it as a notice that does not count against complete. | scripts/iterclick.py:1177-1197 |
| F5 | Medium: | 3 | A last line that lost only its newline parses and is kept, and the next append is glued to it. Fix: add the newline first; test it. | scripts/iterclick.py:776-787 |
| F6 | Medium: | 1, 4 | Task 1 allows skipping the end-to-end proof; Task 4 does not name the SKILL.md sentence that every stop prints a code. Fix: require a flow test with a current-shape story list reaching preview; name that sentence and the error table. | SKILL.md:61 |
| F7 | Medium: | 6, 7 | C-0861 is listed under fixed while noted as open. Fix: one wording in Task 7: limit documented, stronger tie not built, open. | plan lines 102, 110 |
| N1 | Medium: | 2 | The recovery stop says the task is not in the list and to use --resend, which cannot work while a same-name task with other text is there. Fix: say to rename or remove it, in the stop sentence and the SKILL.md error row. | scripts/iterclick.py:65-68, 1020-1042; SKILL.md:72 |
| N2 | Medium: | 2 | A hand-edited fixed line of the skill's own feature task stops adoption, and its current subtasks can be offered for closing. Fix: leave tasks under a same-name feature that failed the test out of the old items. | scripts/iterclick.py:463-481; scripts/lib/rollover.py:127-141 |
| N3 | Note: | 2 | The labels F1 to F3 are used in the plan without definition. | plan line 44 |
| N4 | Note: | 2 | The design document still says lost answers are matched by name. | docs/designs/sc-iteration-clickup.md:29 |

## Findings block

```findings-v1
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","anchor":"Cut it before the next append, report it as a finding","refs":[],"claim":"A repaired record makes a finished apply partial."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","anchor":"an unterminated, unparseable tail can be cut off safely","refs":[],"claim":"A tail that lost only its newline is glued to the next append."}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","anchor":"flow test or existing `previous_from_plan` callers","refs":[],"claim":"The end-to-end proof can be skipped."}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","anchor":"C-0861: limit stated, stronger tie not built","refs":[],"claim":"C-0861 gets two outcomes."}
{"id":"N1","severity":"MAJOR","blocking":false,"category":"other","anchor":"stops with `E-CLK-UNCERTAIN` if none does","refs":[],"claim":"The recovery stop advises --resend, which cannot work while a same-name task with other text is listed."}
{"id":"N2","severity":"MAJOR","blocking":false,"category":"other","anchor":"is this skill's item, anything else is not","refs":[],"claim":"A hand-edited feature task leaves its current subtasks open to being offered for closing."}
{"id":"N3","severity":"MINOR","blocking":false,"category":"other","anchor":"when a saved row lacks it (F1)","refs":[],"claim":"Finding labels are used without definition."}
{"id":"N4","severity":"MINOR","blocking":false,"category":"other","anchor":"Correct `refs/apply.md` to say so (F2).","refs":[],"claim":"The design document is not listed for an update."}
{"prior":"F1","status":"resolved"}
{"prior":"F2","status":"resolved"}
{"prior":"F3","status":"resolved"}
```
