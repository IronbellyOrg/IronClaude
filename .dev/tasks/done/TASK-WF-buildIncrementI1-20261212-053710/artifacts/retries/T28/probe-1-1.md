1b5ece8bed6b33645722de7a5388cf123368dd88
## review r1-1 (A1): blocking family base-case (F1.1)
defect form: a test in the protocol test asserts that --base is absent from refs/publish.md, a case about a publish call naming --base that the task forbids
command: grep -n -- '--base' tests/skills/test_iteration_plan_protocol.py src/superclaude/skills/sc-iteration-plan-protocol/refs/*.md src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
before-output:
tests/skills/test_iteration_plan_protocol.py:436:    assert "--base" not in (SKILL_DIR / "refs" / "publish.md").read_text(encoding="utf-8")
coupled sites: none (no ref or router names --base; no other test reads it)
after:
(no match)
