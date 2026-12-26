argv: uv run pytest -p no:cacheprovider tests/review/test_review_handoff_safety.py -q -rf
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=244 of=252 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/t1-red-20261226T160906Z-8ade11db.log sha256=8ade11dbeb80516067b551889f39aaeb6a2ab49ad7d3c9dd2ac9232e96716c95 bytes=16923 lines=252 redactions=0
@@ raw 3-212 sha256=18a443723c8ae1d5439b64915756a4dbd56df4f619a4898638d8f62f47a8c92c
=================================== FAILURES ===================================
________________________ test_cases_cover_every_pattern ________________________
tests/review/test_review_handoff_safety.py:70: in test_cases_cover_every_pattern
    both = [*safety._PATTERNS, *safety._LAST_PASS_PATTERNS]
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'superclaude.cli.review.handoff.safety' has no attribute '_LAST_PASS_PATTERNS'
__ test_every_pattern_redacts_and_reports_no_matched_text[secret_assignment] ___
tests/review/test_review_handoff_safety.py:80: in test_every_pattern_redacts_and_reports_no_matched_text
    assert secret_part not in result.text
E   AssertionError: assert 'fDPOiprEFje...ffR63vKOKl8U' not in 'note secret...3vKOKl8U end'
E     
E     'fDPOiprEFjeZF0CNbjEJpO2mCRhZffR63vKOKl8U' is contained here:
E       note secret=fDPOiprEFjeZF0CNbjEJpO2mCRhZffR63vKOKl8U end
_________ test_json_key_deny_list_replaces_the_whole_value[passphrase] _________
tests/review/test_review_handoff_safety.py:258: in test_json_key_deny_list_replaces_the_whole_value
    assert parsed[key] == REDACTION_MARKER
E   AssertionError: assert {'nested': ['harmless words', 12]} == '[REDACTED]'
___________ test_json_key_deny_list_replaces_the_whole_value[passwd] ___________
tests/review/test_review_handoff_safety.py:258: in test_json_key_deny_list_replaces_the_whole_value
    assert parsed[key] == REDACTION_MARKER
E   AssertionError: assert {'nested': ['harmless words', 12]} == '[REDACTED]'
____________ test_json_key_deny_list_replaces_the_whole_value[PWD] _____________
tests/review/test_review_handoff_safety.py:258: in test_json_key_deny_list_replaces_the_whole_value
    assert parsed[key] == REDACTION_MARKER
E   AssertionError: assert {'nested': ['harmless words', 12]} == '[REDACTED]'
___________ test_json_key_deny_list_replaces_the_whole_value[apikey] ___________
tests/review/test_review_handoff_safety.py:258: in test_json_key_deny_list_replaces_the_whole_value
    assert parsed[key] == REDACTION_MARKER
E   AssertionError: assert {'nested': ['harmless words', 12]} == '[REDACTED]'
__________ test_json_key_deny_list_replaces_the_whole_value[api-key] ___________
tests/review/test_review_handoff_safety.py:258: in test_json_key_deny_list_replaces_the_whole_value
    assert parsed[key] == REDACTION_MARKER
E   AssertionError: assert {'nested': ['harmless words', 12]} == '[REDACTED]'
___________ test_each_reported_form_loses_its_value[api_key = "{v}"] ___________
tests/review/test_review_handoff_safety.py:672: in test_each_reported_form_loses_its_value
    assert v not in result.text
E   assert 'n6F3gk548Z6...eiGLGqpRRPn4' not in 'api_key = "...iGLGqpRRPn4"'
E     
E     'n6F3gk548Z6Xw60xCgUE0C6PCf9DeiGLGqpRRPn4' is contained here:
E       api_key = "n6F3gk548Z6Xw60xCgUE0C6PCf9DeiGLGqpRRPn4"
__________ test_each_reported_form_loses_its_value["api_key": "{v}"] ___________
tests/review/test_review_handoff_safety.py:672: in test_each_reported_form_loses_its_value
    assert v not in result.text
E   assert 'nCwzt1hJe3k...cqmFxuE46jQd' not in '"api_key": ...qmFxuE46jQd"'
E     
E     'nCwzt1hJe3kjSNkJBBva2rZwOdeUcqmFxuE46jQd' is contained here:
E       "api_key": "nCwzt1hJe3kjSNkJBBva2rZwOdeUcqmFxuE46jQd"
______ test_each_reported_form_loses_its_value[AWS_SECRET_ACCESS_KEY={v}] ______
tests/review/test_review_handoff_safety.py:672: in test_each_reported_form_loses_its_value
    assert v not in result.text
E   AssertionError: assert 'jN3QJuT5Y4T...lRJ13rnvDhqz' not in 'AWS_SECRET_...lRJ13rnvDhqz'
E     
E     'jN3QJuT5Y4TJ5QFPx0zIX5R5eFcJlRJ13rnvDhqz' is contained here:
E       AWS_SECRET_ACCESS_KEY=jN3QJuT5Y4TJ5QFPx0zIX5R5eFcJlRJ13rnvDhqz
_____________ test_each_reported_form_loses_its_value[secret={v}] ______________
tests/review/test_review_handoff_safety.py:672: in test_each_reported_form_loses_its_value
    assert v not in result.text
E   AssertionError: assert '8lRcKFcBFLn...3v6jUZny71g5' not in 'secret=8lRc...3v6jUZny71g5'
E     
E     '8lRcKFcBFLnlHVQakYYBUkVCQbtP3v6jUZny71g5' is contained here:
E       secret=8lRcKFcBFLnlHVQakYYBUkVCQbtP3v6jUZny71g5
___________ test_each_reported_form_loses_its_value[passphrase={v}] ____________
tests/review/test_review_handoff_safety.py:672: in test_each_reported_form_loses_its_value
    assert v not in result.text
E   AssertionError: assert 'iYao1Y4ZMQ2...srD7ET4M3ca4' not in 'passphrase=...srD7ET4M3ca4'
E     
E     'iYao1Y4ZMQ2D11FfLD74jXqx2O3JsrD7ET4M3ca4' is contained here:
E       passphrase=iYao1Y4ZMQ2D11FfLD74jXqx2O3JsrD7ET4M3ca4
____________ test_each_reported_form_loses_its_value[token: "{v}"] _____________
tests/review/test_review_handoff_safety.py:672: in test_each_reported_form_loses_its_value
    assert v not in result.text
E   assert 'rmm2hSXnoja...xg5ZlKMbNrUb' not in 'token: "rmm...g5ZlKMbNrUb"'
E     
E     'rmm2hSXnojaTBx6W0c2hcqSGkrOJxg5ZlKMbNrUb' is contained here:
E       token: "rmm2hSXnojaTBx6W0c2hcqSGkrOJxg5ZlKMbNrUb"
___________________ test_the_variations_all_lose_their_value ___________________
tests/review/test_review_handoff_safety.py:683: in test_the_variations_all_lose_their_value
    assert missed == []
E   assert [14, 15, 16, 17, 18, 19, ...] == []
E     
E     Left contains 360 more items, first extra item: 14
E     Use -v to get more diff
_____________ test_the_values_each_rule_removes[_joined_prefixes] ______________
tests/review/test_review_handoff_safety.py:702: in test_the_values_each_rule_removes
    _check(case)
tests/review/test_review_handoff_safety.py:382: in _check
    assert all(v not in result.text for v in values)
E   assert False
E    +  where False = all(<generator object _check.<locals>.<genexpr> at 0x7f94eeeba8e0>)
_____________ test_the_values_each_rule_removes[_short_value_rule] _____________
tests/review/test_review_handoff_safety.py:702: in test_the_values_each_rule_removes
    _check(case)
tests/review/test_review_handoff_safety.py:382: in _check
    assert all(v not in result.text for v in values)
E   assert False
E    +  where False = all(<generator object _check.<locals>.<genexpr> at 0x7f94ef424a00>)
_____________ test_the_values_each_rule_removes[_quote_characters] _____________
tests/review/test_review_handoff_safety.py:702: in test_the_values_each_rule_removes
    _check(case)
tests/review/test_review_handoff_safety.py:382: in _check
    assert all(v not in result.text for v in values)
E   assert False
E    +  where False = all(<generator object _check.<locals>.<genexpr> at 0x7f94ef424930>)
________________ test_the_values_each_rule_removes[_neighbours] ________________
tests/review/test_review_handoff_safety.py:702: in test_the_values_each_rule_removes
    _check(case)
tests/review/test_review_handoff_safety.py:382: in _check
    assert all(v not in result.text for v in values)
E   assert False
E    +  where False = all(<generator object _check.<locals>.<genexpr> at 0x7f94ef425150>)
___________ test_the_values_each_rule_removes[_signs_after_a_colon] ____________
tests/review/test_review_handoff_safety.py:702: in test_the_values_each_rule_removes
    _check(case)
tests/review/test_review_handoff_safety.py:382: in _check
    assert all(v not in result.text for v in values)
E   assert False
E    +  where False = all(<generator object _check.<locals>.<genexpr> at 0x7f94ef4241e0>)
_________________ test_the_values_each_rule_removes[_markers] __________________
tests/review/test_review_handoff_safety.py:702: in test_the_values_each_rule_removes
    _check(case)
tests/review/test_review_handoff_safety.py:382: in _check
    assert all(v not in result.text for v in values)
E   assert False
E    +  where False = all(<generator object _check.<locals>.<genexpr> at 0x7f94ef4264d0>)
______________ test_the_values_each_rule_removes[_over_removals] _______________
tests/review/test_review_handoff_safety.py:702: in test_the_values_each_rule_removes
    _check(case)
tests/review/test_review_handoff_safety.py:384: in _check
    assert result.hits == {NEW: 1}
E   AssertionError: assert Counter() == {'secret_assignment': 1}
E     
E     Right contains 1 more item:
E     {'secret_assignment': 1}
E     Use -v to get more diff
________ test_the_values_each_rule_removes[_values_after_a_placeholder] ________
tests/review/test_review_handoff_safety.py:702: in test_the_values_each_rule_removes
    _check(case)
tests/review/test_review_handoff_safety.py:382: in _check
    assert all(v not in result.text for v in values)
E   assert False
E    +  where False = all(<generator object _check.<locals>.<genexpr> at 0x7f94ef413ac0>)
____ test_a_limit_that_keeps_a_part_removes_only_the_part_before_the_quote _____
tests/review/test_review_handoff_safety.py:718: in test_a_limit_that_keeps_a_part_removes_only_the_part_before_the_quote
    assert result.hits == {NEW: 1}
E   AssertionError: assert Counter() == {'secret_assignment': 1}
E     
E     Right contains 1 more item:
E     {'secret_assignment': 1}
E     Use -v to get more diff
____ test_a_closing_quote_read_as_an_opening_quote_is_accepted_over_removal ____
tests/review/test_review_handoff_safety.py:734: in test_a_closing_quote_read_as_an_opening_quote_is_accepted_over_removal
    assert result.hits == {NEW: 1}
E   AssertionError: assert Counter() == {'secret_assignment': 1}
E     
E     Right contains 1 more item:
E     {'secret_assignment': 1}
E     Use -v to get more diff
___________ test_a_single_quoted_value_may_run_across_double_quotes ____________
tests/review/test_review_handoff_safety.py:741: in test_a_single_quoted_value_may_run_across_double_quotes
    assert result.hits == {NEW: 1}
E   AssertionError: assert Counter() == {'secret_assignment': 1}
E     
E     Right contains 1 more item:
E     {'secret_assignment': 1}
E     Use -v to get more diff
_ test_a_placeholder_before_a_json_line_break_escape_and_a_long_word_is_removed _
tests/review/test_review_handoff_safety.py:752: in test_a_placeholder_before_a_json_line_break_escape_and_a_long_word_is_removed
    assert clean(_json_escape_text(rand(7, LOWER))).hits == {NEW: 1}
E   AssertionError: assert Counter() == {'secret_assignment': 1}
E     
E     Right contains 1 more item:
E     {'secret_assignment': 1}
E     Use -v to get more diff
_______________________ test_c2_a_cleaned_text_is_stable _______________________
tests/review/test_review_handoff_safety.py:767: in test_c2_a_cleaned_text_is_stable
    assert result.hits == {NEW: 1, "generic_password": 1}
E   AssertionError: assert Counter() == {'secret_assi..._password': 1}
E     
E     Right contains 2 more items:
E     {'generic_password': 1, 'secret_assignment': 1}
E     Use -v to get more diff
___________ test_a_last_pass_that_never_settles_becomes_unscannable ____________
tests/review/test_review_handoff_safety.py:799: in test_a_last_pass_that_never_settles_becomes_unscannable
    safety, "_LAST_PASS_PATTERNS", [*safety._LAST_PASS_PATTERNS, stuck]
                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'superclaude.cli.review.handoff.safety' has no attribute '_LAST_PASS_PATTERNS'
_ test_c6_todays_cleaner_runs_again_only_after_a_last_pass_hit[secret={v}-12-2] _
tests/review/test_review_handoff_safety.py:816: in test_c6_todays_cleaner_runs_again_only_after_a_last_pass_hit
    assert len(calls) == runs
E   assert 1 == 2
E    +  where 1 = len([1])
_________________ test_raw_json_text_is_cleaned_as_plain_text __________________
tests/review/test_review_handoff_safety.py:858: in test_raw_json_text_is_cleaned_as_plain_text
    assert v not in clean(raw).text
E   assert '5BvVGxcAc4S...CIzWzuMsr4Xs' not in '{"note": "a...uMsr4Xs\\""}'
E     
E     '5BvVGxcAc4SUXhAMbLTGqSGHCzJfCIzWzuMsr4Xs' is contained here:
E       {"note": "api_key = \"5BvVGxcAc4SUXhAMbLTGqSGHCzJfCIzWzuMsr4Xs\""}
_______________ test_the_json_record_path_runs_the_last_pass_too _______________
tests/review/test_review_handoff_safety.py:867: in test_the_json_record_path_runs_the_last_pass_too
    assert v not in result.text
E   assert 'F7lp9onmKNC...pcvF3prY4eIL' not in '{"note":"se...vF3prY4eIL"}'
E     
E     'F7lp9onmKNCwBWCLjBGaRFIOmq16pcvF3prY4eIL' is contained here:
E       {"note":"secret=F7lp9onmKNCwBWCLjBGaRFIOmq16pcvF3prY4eIL"}
_____________ test_c6_the_last_pass_pattern_is_fast_on_long_lines ______________
tests/review/test_review_handoff_safety.py:889: in test_c6_the_last_pass_pattern_is_fast_on_long_lines
    (pattern,) = [p for name, p, _t in safety._LAST_PASS_PATTERNS if name == NEW]
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'superclaude.cli.review.handoff.safety' has no attribute '_LAST_PASS_PATTERNS'
@@ raw 219-252 sha256=f60074b42c397b3c7c421c286e27f890b8db72fb217885d4958eb91452addb93
=========================== short test summary info ============================
FAILED tests/review/test_review_handoff_safety.py::test_cases_cover_every_pattern
FAILED tests/review/test_review_handoff_safety.py::test_every_pattern_redacts_and_reports_no_matched_text[secret_assignment]
FAILED tests/review/test_review_handoff_safety.py::test_json_key_deny_list_replaces_the_whole_value[passphrase]
FAILED tests/review/test_review_handoff_safety.py::test_json_key_deny_list_replaces_the_whole_value[passwd]
FAILED tests/review/test_review_handoff_safety.py::test_json_key_deny_list_replaces_the_whole_value[PWD]
FAILED tests/review/test_review_handoff_safety.py::test_json_key_deny_list_replaces_the_whole_value[apikey]
FAILED tests/review/test_review_handoff_safety.py::test_json_key_deny_list_replaces_the_whole_value[api-key]
FAILED tests/review/test_review_handoff_safety.py::test_each_reported_form_loses_its_value[api_key = "{v}"]
FAILED tests/review/test_review_handoff_safety.py::test_each_reported_form_loses_its_value["api_key": "{v}"]
FAILED tests/review/test_review_handoff_safety.py::test_each_reported_form_loses_its_value[AWS_SECRET_ACCESS_KEY={v}]
FAILED tests/review/test_review_handoff_safety.py::test_each_reported_form_loses_its_value[secret={v}]
FAILED tests/review/test_review_handoff_safety.py::test_each_reported_form_loses_its_value[passphrase={v}]
FAILED tests/review/test_review_handoff_safety.py::test_each_reported_form_loses_its_value[token: "{v}"]
FAILED tests/review/test_review_handoff_safety.py::test_the_variations_all_lose_their_value
FAILED tests/review/test_review_handoff_safety.py::test_the_values_each_rule_removes[_joined_prefixes]
FAILED tests/review/test_review_handoff_safety.py::test_the_values_each_rule_removes[_short_value_rule]
FAILED tests/review/test_review_handoff_safety.py::test_the_values_each_rule_removes[_quote_characters]
FAILED tests/review/test_review_handoff_safety.py::test_the_values_each_rule_removes[_neighbours]
FAILED tests/review/test_review_handoff_safety.py::test_the_values_each_rule_removes[_signs_after_a_colon]
FAILED tests/review/test_review_handoff_safety.py::test_the_values_each_rule_removes[_markers]
FAILED tests/review/test_review_handoff_safety.py::test_the_values_each_rule_removes[_over_removals]
FAILED tests/review/test_review_handoff_safety.py::test_the_values_each_rule_removes[_values_after_a_placeholder]
FAILED tests/review/test_review_handoff_safety.py::test_a_limit_that_keeps_a_part_removes_only_the_part_before_the_quote
FAILED tests/review/test_review_handoff_safety.py::test_a_closing_quote_read_as_an_opening_quote_is_accepted_over_removal
FAILED tests/review/test_review_handoff_safety.py::test_a_single_quoted_value_may_run_across_double_quotes
FAILED tests/review/test_review_handoff_safety.py::test_a_placeholder_before_a_json_line_break_escape_and_a_long_word_is_removed
FAILED tests/review/test_review_handoff_safety.py::test_c2_a_cleaned_text_is_stable
FAILED tests/review/test_review_handoff_safety.py::test_a_last_pass_that_never_settles_becomes_unscannable
FAILED tests/review/test_review_handoff_safety.py::test_c6_todays_cleaner_runs_again_only_after_a_last_pass_hit[secret={v}-12-2]
FAILED tests/review/test_review_handoff_safety.py::test_raw_json_text_is_cleaned_as_plain_text
FAILED tests/review/test_review_handoff_safety.py::test_the_json_record_path_runs_the_last_pass_too
FAILED tests/review/test_review_handoff_safety.py::test_c6_the_last_pass_pattern_is_fast_on_long_lines
32 failed, 111 passed, 1 warning in 2.84s
