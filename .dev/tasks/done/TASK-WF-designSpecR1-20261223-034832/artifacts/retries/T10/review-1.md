47eae2a68c1ca0573dc0e2c804c9b569f7895a0b tree=1257b78d493373fb22f2d1703986d3f800628655

T10.AC1 met `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:19`, `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:22`, `tests/skills/test_workflow_launch_context.py:209`
T10.AC2 met `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20`
T10.AC3 met `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20`, `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:22`

F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20 anchor=src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20 chk=n,y,n,n family=launch-evidence-failed-run fix=Replace "then correct line 1 if the run did not work" with an instruction that gives a valid file for a failed run, for example "if the run did not work, replace the whole file with a `not run` file: line 1, `argv:`, and `#<N>` or `issue: pending coordinator`, with no `exit code:` line or captured output". Copy the change to the plugin copy and the `src/superclaude/templates/workflow/` copy. first=A1 origin=new: The new capture recipe cannot be followed for a command that fails.

F1.1 resolved
