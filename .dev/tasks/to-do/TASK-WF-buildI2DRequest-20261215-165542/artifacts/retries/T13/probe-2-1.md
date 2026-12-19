5b15e426e00457b66e596cfddd723e961a7b58e5
Note: this probe was written after the fix pass, not before it (a deviation recorded in the result file). The two families were found by the review r2-1.
family ledger-sections
defect form: one ledger section covers several refs where the task asks for one section each
command: grep -n -E '^## refs/' .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
before: line 292 `## refs/handoffs.md, refs/publish.md and refs/refresh.md (Task 13)` (one heading)
coupled sites: the result file table row for the three refs
after: lines 292, 311 and 328 are three headings, one per ref
family handoff-hash-fence
defect form: a rule about the fenced lines of a file that names the start and end markers but not the case of a start with no end
command: grep -n -E 'BUILT-START' src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md tests/skills/test_iteration_plan_protocol.py
before: handoffs.md:9 and the phrase in the protocol test said "the lines between a line holding `BUILT-START` and one holding `BUILT-END`"
coupled sites: the pinned phrase in tests/skills/test_iteration_plan_protocol.py (REF_PHRASES handoffs.md)
after: both say "the lines after a line holding `BUILT-START` up to the next line holding `BUILT-END`, or to the end of the file when none follows"
family live-missing-files
defect form: a refusal of a verb described as "no error code" when one of its causes carries a code
command: grep -n -E 'no error code' src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
after: the sentence names the keys.tsv case with its code and the plan-file case without one
family final-lock-stopped
defect form: a lock refusal stated without the stopped-run exception
command: grep -n -E 'E-ITER-RUN-LOCKED' src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
after: both refs state the exception
