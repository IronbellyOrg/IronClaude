1c6a3be4781ba939d0bb5bedabb03599ce46d32a
family: audit-sentence-count
defect form: the audit hand-back sentence has no slot for the remaining count, while the text around it (refs/settle.md line 74, the plan task) says the count is filled in and named.
command: grep -n -F -e "criteria that are not delivered" -e "count filled in" -e "number filled in" -e "number and the count" -- src/superclaude/skills/sc-closeout-protocol/refs/settle.md src/superclaude/skills/sc-closeout-protocol/refs/result.md src/superclaude/skills/sc-closeout-protocol/SKILL.md tests/skills/test_closeout_protocol.py
before:
src/superclaude/skills/sc-closeout-protocol/refs/settle.md:74 (promises the issue number and the count filled in)
src/superclaude/skills/sc-closeout-protocol/refs/settle.md:76 (the sentence; has only the issue number slot)
src/superclaude/skills/sc-closeout-protocol/refs/result.md:50 (the left_open sentence: issue number only; unchanged on purpose)
src/superclaude/skills/sc-closeout-protocol/refs/result.md:52 (says the audit sentence has the issue number filled in; no count)
tests/skills/test_closeout_protocol.py:3820 (AUDIT_SENTENCE constant, must equal the sentence of settle.md:76)
coupled sites: refs/settle.md section 3 sentence at line 76, the AUDIT_SENTENCE constant of tests/skills/test_closeout_protocol.py, refs/result.md line 52, and SKILL.md wave 3 (does not point at the flagged hand-back, a note-level wiring gap).
after:
src/superclaude/skills/sc-closeout-protocol/refs/settle.md:28:The audit step prints its own line, `AUDIT <stat
src/superclaude/skills/sc-closeout-protocol/refs/settle.md:66:A `not_done` run is not an escalation, so its se
src/superclaude/skills/sc-closeout-protocol/refs/settle.md:74:When the `audit` field of the result is `flagged
src/superclaude/skills/sc-closeout-protocol/refs/settle.md:76:This pull request names the issue with a closing
src/superclaude/skills/sc-closeout-protocol/refs/result.md:50:- `issue.handback_text` is the hand-back sentenc
src/superclaude/skills/sc-closeout-protocol/refs/result.md:52:A `flagged` audit hands back too, when the issue
tests/skills/test_closeout_protocol.py:3820:    "lists <k> criteria that are not delivered. Closeout reopened 
(after the fix: settle.md:76 and the AUDIT_SENTENCE constant carry <k>; result.md:52 names the count)
