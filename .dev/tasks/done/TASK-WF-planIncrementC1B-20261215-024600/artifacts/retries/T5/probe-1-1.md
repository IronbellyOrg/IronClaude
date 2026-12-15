7a48e9acbacc63d1c5eb0c6085a30ef2831a78ce
family lead-sentence-locator: defect form: a check searches a whole section for a phrase when the plan says to find the phrase in one named rule.
command: grep -n -F -e "at any stop" -- tests/skills/test_iteration_clickup_protocol.py src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
coupled sites: check_lead_sentence and its three failing tests in tests/skills/test_iteration_clickup_protocol.py; the Rules bullet in src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
before:
tests/skills/test_iteration_clickup_protocol.py:266:    """The rule for a stop opens `## Error handling`; the Rules and the Files table name refs/errors.md at any stop."""
tests/skills/test_iteration_clickup_protocol.py:269:    assert "`refs/errors.md` at any stop" in _section(text, "## Rules"), (
tests/skills/test_iteration_clickup_protocol.py:270:        "the Rules do not name refs/errors.md at any stop"
tests/skills/test_iteration_clickup_protocol.py:842:    _edit(copy / "SKILL.md", ", and `refs/errors.md` at any stop", "")
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:51:- Read a ref only when its step starts, and `refs/errors.md` at any stop.
after: tests/skills/test_iteration_clickup_protocol.py:266:    """The rule for a stop opens `## Error handling`; the Rules and the Files table name refs/errors.md at any stop."""
after: tests/skills/test_iteration_clickup_protocol.py:277:    assert "`refs/errors.md` at any stop" in bullet, (
after: tests/skills/test_iteration_clickup_protocol.py:278:        "the Rules do not name refs/errors.md at any stop"
after: tests/skills/test_iteration_clickup_protocol.py:850:    _edit(copy / "SKILL.md", ", and `refs/errors.md` at any stop", "")
after: tests/skills/test_iteration_clickup_protocol.py:856:    _edit(copy / "SKILL.md", ", and `refs/errors.md` at any stop", "")
after: tests/skills/test_iteration_clickup_protocol.py:860:        "- Read `refs/errors.md` at any stop. Never print, store or pass",
after: src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:51:- Read a ref only when its step starts, and `refs/errors.md` at any stop.
