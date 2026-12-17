# Step 3 scoring inputs for the reflect-pre-design adversarial run (Mode A, two reviewer cards)

Use the metric definitions, the 30-criterion binary rubric (6 dimensions), the CEV evidence rule and the output format of /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/adversarial/step3-rubric.md, with ONE change: replace its requirements R1-R10 by the requirements below. The artifacts compared are two review cards (variant 1 = reviewer 1, analyzer lens; variant 2 = reviewer 2, qa lens) of the same plan.

## Source requirements for a pre-execution plan review card (R1-R9)

- R1: states a PASS or FAIL verdict for the plan as an executable plan.
- R2: checks each of the three findings F1, F2, F3 of the Tier 1 card (CONFIRMED or REFUTED, with its own evidence).
- R3: audits acceptance criteria task by task against the state of the repository at that task's turn in the order.
- R4: checks coverage of the spec's deliverables, edits, tests and build steps by the tasks.
- R5: checks pinned existing tests and texts that the plan's edits could break.
- R6: every finding carries a file:line the reviewer read and the consequence if uncorrected.
- R7: every finding is graded exactly one of Blocking (with reason), Medium or Note.
- R8: states what was checked and found without defect (so zero in an area is explained).
- R9: invents no finding and states what it could not check.
