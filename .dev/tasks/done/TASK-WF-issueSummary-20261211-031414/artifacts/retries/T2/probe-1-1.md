17796612c4369f105fb51b180d25f8f30aa80f88
family: order-exceptions-count
defect form: a sentence that states a count of the order exceptions of the merge check (for example "two named exceptions") and so disagrees with the four-place list in refs/settle.md section 2
command: grep -nE -e "two named exceptions" -e "differs in four places" -- src/superclaude/skills/sc-closeout-protocol/SKILL.md src/superclaude/skills/sc-closeout-protocol/refs/settle.md
before-output: src/superclaude/skills/sc-closeout-protocol/SKILL.md:63 (two named exceptions) and src/superclaude/skills/sc-closeout-protocol/refs/settle.md:36 (differs in four places)
coupled sites: the settle.sh header comment (Task 3) and the design paragraph at docs/designs/sc-closeout.md:187 (Task 4) will carry the same kind of sentence; they must name the exceptions without a count that disagrees with refs/settle.md section 2
after: src/superclaude/skills/sc-closeout-protocol/refs/settle.md:36 (differs in four places) only; SKILL.md:63 no longer states a count of exceptions
