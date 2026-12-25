02b0b9332ec9361603c088acd4922322d9f893fb
family=missing-test-cases
defect form: a test file lacks a quoted-opening case or an own-words-then-pasted-opening case
search: grep -n -e quoted_opening -e own_words_then_paste tests/sweep/test_asks.py tests/asks/test_decision_matching.py
coupled sites: the two test functions added by this task
before: (no hit)
after: tests/sweep/test_asks.py and tests/asks/test_decision_matching.py each define quoted_opening and own_words_then_paste
