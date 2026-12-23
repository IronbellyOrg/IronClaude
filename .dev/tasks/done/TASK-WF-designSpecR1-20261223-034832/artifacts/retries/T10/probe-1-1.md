47eae2a68c1ca0573dc0e2c804c9b569f7895a0b

## Family: launch-evidence-failed-run

defect form: an instruction for writing launch evidence leads to a file the same text says the reviewer must fail.

command:

```
grep -rn -o -E -e 'correct line 1[^.]*|capture --kind command[^.]*' -- src/superclaude/skills/sc-workflow-protocol src/superclaude/templates/workflow plugins/superclaude/skills/sc-workflow-protocol tests/skills/test_workflow_launch_context.py
```

before:

```
src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20:capture --kind command --keep-first 1 --out <that file> --owner <plan slug> -- <exact command>`, which adds `argv:`, `exit code:` and the summarized output under line 1, then correct line 1 if the run did not work
src/superclaude/templates/workflow/00_mdtm_template_simple_task.md:20:capture --kind command --keep-first 1 --out <that file> --owner <plan slug> -- <exact command>`, which adds `argv:`, `exit code:` and the summarized output under line 1, then correct line 1 if the run did not work
plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20:capture --kind command --keep-first 1 --out <that file> --owner <plan slug> -- <exact command>`, which adds `argv:`, `exit code:` and the summarized output under line 1, then correct line 1 if the run did not wor
tests/skills/test_workflow_launch_context.py:96:capture --kind command --keep-first 1 --out <that file> "
```

coupled sites: the three template copies and tests/skills/test_workflow_launch_context.py.
after:

```
src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20:replace the whole file with a `not run` file: line 1, `argv:`, and `#<N>` or `issue: pending coordinator`, with no `exit code:` line and no captured output
src/superclaude/templates/workflow/00_mdtm_template_simple_task.md:20:replace the whole file with a `not run` file: line 1, `argv:`, and `#<N>` or `issue: pending coordinator`, with no `exit code:` line and no captured output
plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20:replace the whole file with a `not run` file: line 1, `argv:`, and `#<N>` or `issue: pending coordinator`, with no `exit code:` line and no captured output
```
