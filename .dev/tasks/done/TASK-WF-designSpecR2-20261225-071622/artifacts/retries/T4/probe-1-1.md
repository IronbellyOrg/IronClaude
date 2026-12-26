807b0f9940c626755732263aca5dfc2aefa80b90
family: two-scans-skill
defect form: a check of a part of SKILL searches for the nine strings with its own loop and does not search for the letters glm, so only one of "the two scans" exists for that part.
command: grep -n -e 'assert_two_scans' -e 'for s in NINE_STRINGS' tests/commands/test_auggie_review_engine.py
before:
83:def assert_two_scans(text: str, name: str) -> None:
85:    for s in NINE_STRINGS:
104:    assert_two_scans(PROMPTS, "PROMPTS")
175:    for s in NINE_STRINGS:
712:    for s in NINE_STRINGS:
coupled sites: line 712 (the Wave 2 check of this task, the flagged site); line 175 (the check of the SKILL part up to Wave 0, same form, same file). Lines 83 to 88 are the helper itself and line 104 already uses it.
after:
83:def assert_two_scans(text: str, name: str) -> None:
85:    for s in NINE_STRINGS:
104:    assert_two_scans(PROMPTS, "PROMPTS")
175:    assert_two_scans(SKILL_HEAD, "SKILL up to Wave 1")
711:    assert_two_scans(WAVE2, "SKILL Wave 2")
