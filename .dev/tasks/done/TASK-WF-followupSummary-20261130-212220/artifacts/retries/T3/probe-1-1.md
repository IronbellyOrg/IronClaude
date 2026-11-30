9a6cac81374d396bc204db7d83d28f41c7c0d686
family: negative-assert-send-allowed
defect form: a negative detection test asserts only sent == [] and the state name, never that send_allowed is false.
command: grep -n -F -e send_allowed -- tests/skills/test_api_error_detection_run.py
before: (no output; 0 hits in tests/skills/test_api_error_detection_run.py)
coupled sites: assert_silent (tests/skills/test_api_error_detection_run.py:151-154), test_empty_prompt_alone_is_not_the_api_error_path, test_old_error_followed_by_a_later_completed_turn_is_not_detected, test_unreadable_screen_is_unknown_and_reported, test_screen_without_the_error_but_with_an_error_record_is_unknown, test_error_text_on_screen_without_an_error_record_is_not_detected
after: 8 hits (was 0): 154,185,198,252,271,274,284,287,
