1724104ae9b668358d028078f5adb00429884f54
family leg-d-stubs: defect form: a waiting case whose helper always ends in pytest.skip, so it can never pass; command: grep -n -e _wait_for_issue_1002 -e pytest.skip -- tests/review/test_review_cross_caller.py
before:
94:        pytest.skip(
259:def _wait_for_issue_1002(what: str):
261:        pytest.skip(
264:    pytest.skip(
271:    _wait_for_issue_1002(
280:    _wait_for_issue_1002(f"grading rule {rule}")
coupled sites: the helper _wait_for_issue_1002 and its two callers (test_leg_c_joint_..., test_leg_d_grading_rule)
family row-shape: defect form: ledger row asserted without id and anchor; command: grep -n -e 'rows\[0\]' -- tests/review/test_review_cross_caller.py
before:
217:    assert rows[0]["status"] == "open" and rows[0]["blocking"] is True
218:    assert rows[0]["claim"] == "wrong" and rows[0]["refs"] == ["FR-3"]
coupled sites: the module constant A_S1 and the v1 finding anchor
after: (family leg-d-stubs)
94:        pytest.skip(
253:def _wait_for_issue_1002(what: str):
256:        pytest.skip(
263:    _wait_for_issue_1002(
351:    _wait_for_issue_1002(f"grading rule {rule}")
after: (family row-shape)
217:    assert rows[0]["lid"] == "L1" and rows[0]["anchor"] == A_S1
218:    assert rows[0]["status"] == "open" and rows[0]["blocking"] is True
219:    assert rows[0]["claim"] == "wrong" and rows[0]["refs"] == ["FR-3"]
