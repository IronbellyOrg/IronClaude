7a4141fb9221a010dd764f9d131633321bd0afdf tree=82c681487f2b486de9feccf4b968166b26a5c6a5

T14.AC1 met tests/vcs/test_stage_plan_bulky_evidence.py:388, tests/vcs/test_stage_plan_bulky_evidence.py:391, src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:2560
T14.AC2 met tests/vcs/test_stage_plan_bulky_evidence.py:415, src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:375
T14.AC3 met tests/skills/test_implement_commit_rules.py:718, src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:147

F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:149 anchor="New text added to this plan's edited files and to the plan itself has no numbered lines" chk=n,n,n,y family=plan-text-constraint fix=Rewrite the three items at lines 149-151 as bullets or plain paragraphs with the same wording, make the same edit in the plugin copy, then run `make sync-dev` and `make verify-sync`. covers="New text added to this plan's edited files and to the plan itself has no numbered lines" first=A1 origin=new: The new bulky-evidence rule adds three lines numbered "1.", "2." and "3.", which the plan's rule for new text forbids.
