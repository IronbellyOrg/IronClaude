f7a7bdb30fe3067acc75f7c1d6a20d899f58af98
## review r1-1 (A1): blocking family wait-prints-block (F1.2)
defect form: the set of stops that print no block holds two codes, so a wait code prints a block and no DECISION NEEDED line
command: grep -rn -E 'NO_BLOCK|prints_block|DECISION NEEDED' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py tests/skills/test_iteration_plan_return_contract.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:20:NO_BLOCK = ("E-ITER-NOT-A-PERSON-SESSION", "E-ITER-USAGE")
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:28:def prints_block(code: str | None) -> bool:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:30:    return code not in NO_BLOCK
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:8:Every verb prints exactly one `ITERPLAN <verb> <status> key=value ...` line (a wait, exit 5, adds one `DECISION NEEDED:` line
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:82:    wait: str = ""                                # exit 5: the one DECISION NEEDED line
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1143:    """A refusal of `brief` or `ruling approve`: exit 5 is a wait with its one DECISION NEEDED line, anything else a stop or 
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1184:                  wait=f"DECISION NEEDED: the approver reads approval-brief.md and answers with exactly `{line}` (optionally 
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1278:    if a.stop and not closeout.prints_block(a.stop):
tests/skills/test_iteration_plan_return_contract.py:169:    assert closeout.prints_block("E-ITER-CONFIG-MISSING") and not closeout.prints_block("E-ITER-USAGE") and not closeout.prints_block("E-ITER-NO
coupled sites: closeout.NO_BLOCK and prints_block, the stop branch of iterplan._status, the test of the stops that print no block
after:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:20:NO_BLOCK = ("E-ITER-NOT-A-PERSON-SESSION", "E-ITER-USAGE")
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:30:WAIT_CODES = tuple(code for code, entry in CODES.items() if entry["exit"] == 5)        # the waits that carry a c
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:33:def prints_block(code: str | None) -> bool:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:35:    return code not in NO_BLOCK and code not in WAIT_CODES
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:38:def wait_line(code: str) -> str:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1278:    if a.stop in closeout.WAIT_CODES:                                                       # a wait prints no bloc
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1279:        return Result("wait", 5, {"code": a.stop}, wait=closeout.wait_line(a.stop))
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1280:    if a.stop and not closeout.prints_block(a.stop):
tests/skills/test_iteration_plan_return_contract.py:169:    assert closeout.prints_block("E-ITER-CONFIG-MISSING") and not closeout.prints_block("E-ITER-USAGE") and not closeout.prints_block(
tests/skills/test_iteration_plan_return_contract.py:182:    assert closeout.WAIT_CODES == ("E-ITER-ROLE-UNRESOLVED", "E-ITER-REVIEW-CAP") and not closeout.prints_block("E-ITER-REVIEW-CAP")
tests/skills/test_iteration_plan_return_contract.py:183:    assert closeout.prints_block("E-ITER-GH-AUTH")                                           # a stop that is not a wait still prints 
