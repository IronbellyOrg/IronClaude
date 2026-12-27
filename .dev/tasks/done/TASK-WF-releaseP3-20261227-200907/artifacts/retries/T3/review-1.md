F1.1 ac=scope sev=blocking at=src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:836 anchor=src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:858 chk=n,y,n,n family=not-done-date-typo fix=restore the space in `jq -r '...'` and assert the merge date in a not-done note test: every not-done note posted "on unknown".

F1.2 ac=scope sev=blocking at=docs/testing/release/a6-baseline.md:25 chk=n,n,n,y family=a6-baseline-rows fix=change `branch-landed.sh:121` to `:124` and `settle.sh:693` to `:700`.

F1.3 ac=scope sev=minor at=.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md:9 chk=n,n,n,y family=outcome-lines-test fix=name the test on the C-0854, C-0788 and C-0850 lines.

F1.4 ac=scope sev=minor at=src/superclaude/skills/sc-closeout-protocol/refs/settle.md:164 chk=n,y,n,n family=title-rule-docs fix=qualify the title clause in refs/settle.md section 6 and SKILL.md:53.

T3.AC1 to T3.AC5 met.

Fix pass (all four fixed). Family probe for F1.1: searched the skill scripts for a jq flag joined to its filter; only line 836 matched.
