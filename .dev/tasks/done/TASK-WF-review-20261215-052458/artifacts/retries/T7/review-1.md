aa6f12822f8fa72f1b15b6ac75307a7c8ebeb757 tree=7018efc4667002b664c7cd85680b821429a3ec93
T7.AC1 met tests/skills/test_release_testing_protocol.py:1199-1236
T7.AC2 met tests/skills/test_release_testing_protocol.py:96
T7.AC3 met src/superclaude/commands/release-testing.md:54
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:77 anchor="Print the block of `templates/result.md` last, also after a stop" chk=n,y,n,n family=result-block-vs-marker fix=say in the general rule and in the Outputs sentence that on a wait the DECISION NEEDED line follows the result block, and settle the order in the Return contract first=start origin=new: the rule says the waiting message ends with the marker line while the Return contract says the result block is printed last and status partial covers a wait, so one message cannot follow both
