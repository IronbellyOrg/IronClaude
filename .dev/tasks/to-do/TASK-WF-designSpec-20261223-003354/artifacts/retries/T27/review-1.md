f23ccfb96779b993928c89b615d08d5b6774e94f tree=dc6eaca3b399b6cb19dd733c555ae69c7d11b8b1
T27.AC1 met tests/skills/test_handoff_protocol_skill.py:61 (also :72 :81 :86 :134-190)
T27.AC2 met .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t27-design-checks.md:5 (also :9)
T27.AC3 met src/superclaude/skills/sc-handoff-protocol/SKILL.md:1
F27.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-handoff-protocol/SKILL.md:74 anchor=src/superclaude/cli/review/handoff_cmd.py:1024 chk=n,y,n,n family=repair-failure-detail fix=pass the detail of fixmap_invalid and unexpected_text first=A1 origin=new: the skill says every other detail quotes the draft, which is false for those two.
F27.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-handoff-protocol/SKILL.md:109 anchor="on any verb failure it cannot map to the failure table it calls `publish --abort --code 2 --reason internal_usage`" chk=n,n,n,y family=publish-no-line fix=after a second run with no line use the last table row covers="on any verb failure it cannot map to the failure table it calls `publish --abort --code 2 --reason internal_usage`" first=A1 origin=new: step 6 forbids --abort without exception, so a publish that prints nothing twice gives no result line.
F27.3 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-handoff-protocol/SKILL.md:109 anchor=src/superclaude/cli/review/handoff_cmd.py:1811 chk=n,n,n,n family=publish-no-line fix=handle the published state in publish as a follow-up first=A1 origin=new: an interruption after the run is saved as published makes the rerun report failed although the document is in place.
F27.1 resolved
F27.2 resolved
