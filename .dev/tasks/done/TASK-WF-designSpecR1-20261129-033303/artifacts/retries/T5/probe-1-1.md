3431429f07be6e6c91eeb3971ca1dfa8471b555b
family create-time-complexity
defect form: create_time_complexity never filled
search: grep -n -E "create_time_complexity|issue_field" tools/records.py tools/test_records.py
before:
tools/records.py:36:    "create_time_complexity", "claim_complexity", "claim_estimate_hours", "claim_estimate_source",
tools/records.py:275:        "issue_type": (issue.get("type") or {}).get("name"), "create_time_complexity": None,
coupled sites: FIELDS tuple, build_record dict, test fixtures issue() helper, flag names
after:
tools/records.py:36:    "create_time_complexity", "claim_complexity", "claim_estimate_hours", "claim_estimate_source",
tools/records.py:266:    field_complexity = complexity_field(issue)
tools/records.py:269:        if any(e.get("event") == "issue_field_changed" for e in timeline):
tools/records.py:281:        "issue_type": (issue.get("type") or {}).get("name"), "create_time_complexity": field_complexity,
tools/records.py:297:def complexity_field(issue):
tools/records.py:303:    for value in issue.get("issue_field_values") or []:
tools/records.py:304:        if value.get("issue_field_name") == "Complexity":
tools/test_records.py:275:    return {**i, "issue_field_values": [{"issue_field_name": "Priority", "single_select_option": {"name": "High"}},
tools/test_records.py:276:                                        {"issue_field_name": "Complexity", "single_select_option": {"name": name}}]}
tools/test_records.py:279:def test_create_time_complexity_is_the_stored_field_value_with_a_flag(tmp_path):
tools/test_records.py:282:    assert rec["create_time_complexity"] == "medium"
tools/test_records.py:287:def test_a_changed_complexity_field_is_flagged(tmp_path):
tools/test_records.py:288:    timeline = {1: [{"event": "issue_field_changed"}]}
tools/test_records.py:290:    assert rec["create_time_complexity"] == "complex" and "complexity-field-changed" in rec["quality_flags"]
tools/test_records.py:293:def test_no_complexity_field_leaves_it_null_without_a_flag(tmp_path):
tools/test_records.py:295:    assert rec["create_time_complexity"] is None
