18324323f378a9f01b40fbf05d944ca6952d3068
family: order-check-untested
defect form: a refusal row of the table test is refused by another rule than the one its name states, so the test passes when the named rule is removed
command: grep -n -e 'TASK\.replace' -e 'TASK + ' -e ids= -- .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py
before (the same search over the file of the reviewed tree r1-1):
52:@pytest.mark.parametrize("live", ["new line\n" + LIVE, "\n".join(LIVE.split("\n")[:351]) + "\n"], ids=["a line added above line 321", "shorter than 352 lines"])
59:@pytest.mark.parametrize("values", [("BRIEF", "CONSTRAINTS", "abc123", "DIFF"), ("", "", "", "")], ids=["marker texts", "empty texts"])
85:    ids=["one slot missing", "a slot name written twice"],
147:    [TASK.replace("Acceptance criteria:", "Criteria:"), TASK + "Acceptance criteria:\n- x\n", TASK + "Constraints:\n- y\n"],
148:    ids=["no criteria label", "the criteria label twice", "the constraints label after the criteria label"],
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py the three rows of test_a_task_text_of_another_form_is_refused (no criteria label, the criteria label twice, the constraints label after the criteria label); the rule itself at .dev/eval-workspaces/exp-find-then-disprove/ftd/arm_a_prompt.py:51 is correct and is not changed
after:
52:@pytest.mark.parametrize("live", ["new line\n" + LIVE, "\n".join(LIVE.split("\n")[:351]) + "\n"], ids=["a line added above line 321", "shorter than 352 lines"])
59:@pytest.mark.parametrize("values", [("BRIEF", "CONSTRAINTS", "abc123", "DIFF"), ("", "", "", "")], ids=["marker texts", "empty texts"])
85:    ids=["one slot missing", "a slot name written twice"],
147:    [TASK.replace("Acceptance criteria:", "Criteria:"), TASK + "Acceptance criteria:\n- x\n", TASK.replace("Constraints:\n", "") + "Constraints:\n- y\n"],
148:    ids=["no criteria label", "the criteria label twice", "the constraints label after the criteria label"],
