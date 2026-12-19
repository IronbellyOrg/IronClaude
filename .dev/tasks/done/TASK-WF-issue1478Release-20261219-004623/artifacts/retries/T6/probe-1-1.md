a8db51a64833fd0fca00ac97c7ce0d430da86b94
family=part3-tree-cause
defect form: the cause of the tree difference is stated more narrowly or more surely than the facts show
command: grep -n -i -E "codegraph|start hook" .dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t6-a5.md
coupled sites: the first-run paragraph, the second-run paragraph, the closing section
before:
65:Everything the step expects holds except `tree unchanged exit=1`. The one unanswered read is `aut
67:## Part 3: second run, codegraph start hook switched off
69:A fresh scratch repository (`S=/tmp/rt-a5.zFoEev4U`), the same Part 2 and Part 3 setup blocks, an
83:All the expected values of Part 3 hold. Result for Part 3: PASS with the start hook off; FAIL as 
87:The A5 step does not switch the codegraph start hook off, and on a workspace where the hook runs 
family=part3-result-form
defect form: a Result that is not one of PASS, FAIL or SKIP
command: grep -n -E "Result for Part|Result:" .dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t6-a5.md
coupled sites: Part 2 result line, Part 3 result lines
before:
39:Expected: both PRECONDITION counts at least 1 and the ruling rows at least 1, `pwned file: no`, t
83:All the expected values of Part 3 hold. Result for Part 3: PASS with the start hook off; FAIL as 
after: probe re-run: codegraph hits at 67 71 89; result lines at 39 65 94 95
