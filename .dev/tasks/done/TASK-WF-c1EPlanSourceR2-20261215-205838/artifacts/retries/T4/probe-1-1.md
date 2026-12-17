361eb0ffdea4185b10cede570d49b60d3015b924
# probe-1-1
## family table-sentence-overreach
- defect form: a sentence that says every verb with --run can stop with a code that only some of them raise
- command: grep -n -E 'Every verb|every verb|any later verb' src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md src/superclaude/skills/sc-iteration-clickup-protocol/refs/*.md
- coupled sites: the sentence under the Error handling table, row 108 of that table ("any later verb that loads the run's copy of the team file")
- before:
34:| `scripts/iterclick.py` | the one driver, run for every verb |
50:- A verb with `--run` takes the folder `<state root>/<key>/runs/<run id>`; the state root is the `state_root` of the team file (`refs/intake.md`). After `intake`, `run
108:| Setup is refused at S0 | `E-CLK-CONFIG-MISSING`, `E-CLK-CONFIG-INVALID`, `E-CLK-NO-TOKEN`, `E-CLK-NEEDS-PLAN-SKILL`, `E-CLK-WRITER`, `E-CLK-LIST`, `E-CLK-NO-DUE-DAT
117:Every verb that takes `--run` can also stop with `E-CLK-RUN-NOT-FOUND`, `E-CLK-CONFIG-MISSING`, `E-CLK-CONFIG-INVALID` and, in a run that the cause `install-changed` 
