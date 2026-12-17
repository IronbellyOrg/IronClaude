66a6a480dace676746ad6a6c7643b683fd922396
family set-value-writes: a sentence states which writes go over a value that is already set
command: grep -nF -e "set value" -e "already set" -e "not set" -- src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
before:
src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md:39:`select` reads the rulings recorded with `ruling add`, on the next run: `include` and `move` (the approver only, with the approver's
src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md:9:- A row is never written over a value that is already set. A write row is written only when the issue still holds the value seen when 
coupled sites: refs/select.md:39 (this task); refs/apply.md:9 (Task 11); SKILL.md and the command (Task 15)
