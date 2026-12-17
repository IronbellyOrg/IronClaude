a9df20bbbcb94d0ddfca0b651ab80791ee92b078
family f8-design-baseline
defect form: a sentence that says an amend with no changed value stops the run without the condition that a worker wave has recorded a baseline
command: grep -rn "moves no baseline" docs/designs/sc-iteration-plan.md .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md src/superclaude/commands/iteration-plan.md docs/user-guide/commands.md
before-output: the design copies line 516 and 518 (unconditional), command line 38 and guide line 489 (conditional)
coupled sites: the --resume row of the command and guide (F1.3)
