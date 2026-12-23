e537d98106c9a86cb115eddba01d9986de90a7ac
family exit-scan-gaps (F1.1)
defect form: a form of exit the scan does not see
search command: grep -n -E -e _exit_values|SHELL_EXIT|add_a_tool tests/skills/test_decide_pipeline_suite.py
before-output: tests/skills/test_decide_pipeline_suite.py:549 tests/skills/test_decide_pipeline_suite.py:552 tests/skills/test_decide_pipeline_suite.py:574 tests/skills/test_decide_pipeline_suite.py:577 tests/skills/test_decide_pipeline_suite.py:583 tests/skills/test_decide_pipeline_suite.py:591
coupled sites: tests/skills/decide/fixtures/counterexample.json
after: tests/skills/test_decide_pipeline_suite.py:568 tests/skills/test_decide_pipeline_suite.py:571 tests/skills/test_decide_pipeline_suite.py:600 tests/skills/test_decide_pipeline_suite.py:603 tests/skills/test_decide_pipeline_suite.py:634 tests/skills/test_decide_pipeline_suite.py:642
family vacuous-verifier-step (F1.2)
defect form: a test step that covers nothing
search command: grep -n -E -e check_claims tests/skills/test_decide_pipeline_suite.py
before-output: tests/skills/test_decide_pipeline_suite.py:42 tests/skills/test_decide_pipeline_suite.py:153 tests/skills/test_decide_pipeline_suite.py:201 tests/skills/test_decide_pipeline_suite.py:311 tests/skills/test_decide_pipeline_suite.py:328 tests/skills/test_decide_pipeline_suite.py:336 tests/skills/test_decide_pipeline_suite.py:485 tests/skills/test_decide_pipeline_suite.py:618 tests/skills/test_decide_pipeline_suite.py:628
coupled sites: tests/skills/decide/fixtures/counterexample.json
after: tests/skills/test_decide_pipeline_suite.py:44 tests/skills/test_decide_pipeline_suite.py:156 tests/skills/test_decide_pipeline_suite.py:204 tests/skills/test_decide_pipeline_suite.py:318 tests/skills/test_decide_pipeline_suite.py:339 tests/skills/test_decide_pipeline_suite.py:347 tests/skills/test_decide_pipeline_suite.py:497 tests/skills/test_decide_pipeline_suite.py:672 tests/skills/test_decide_pipeline_suite.py:682
family field-deletion-top-level-only (F1.3)
defect form: nested fields never removed
search command: grep -n -E -e cards.template|def field_deletion tests/skills/test_decide_pipeline_suite.py
before-output: tests/skills/test_decide_pipeline_suite.py:265 tests/skills/test_decide_pipeline_suite.py:267
coupled sites: tests/skills/decide/fixtures/counterexample.json
after: tests/skills/test_decide_pipeline_suite.py:268
family unasserted-spec-outcome (F1.4)
defect form: an outcome the spec names and no test asserts
search command: grep -n -E -e premises|BLOCKED|EXIT_MISMATCH tests/skills/test_decide_pipeline_suite.py tests/skills/decide/fixtures/counterexample.json
before-output: tests/skills/test_decide_pipeline_suite.py:205 tests/skills/test_decide_pipeline_suite.py:307 tests/skills/test_decide_pipeline_suite.py:414 tests/skills/test_decide_pipeline_suite.py:419 tests/skills/test_decide_pipeline_suite.py:525 tests/skills/test_decide_pipeline_suite.py:538 tests/skills/test_decide_pipeline_suite.py:593 tests/skills/test_decide_pipeline_suite.py:596 tests/skills/test_decide_pipeline_suite.py:615 tests/skills/decide/fixtures/counterexample.json:17 tests/skills/decide/fixtures/counterexample.json:54
coupled sites: tests/skills/decide/fixtures/counterexample.json
after: tests/skills/test_decide_pipeline_suite.py:208 tests/skills/test_decide_pipeline_suite.py:315 tests/skills/test_decide_pipeline_suite.py:425 tests/skills/test_decide_pipeline_suite.py:431 tests/skills/test_decide_pipeline_suite.py:540 tests/skills/test_decide_pipeline_suite.py:556 tests/skills/test_decide_pipeline_suite.py:644 tests/skills/test_decide_pipeline_suite.py:647 tests/skills/test_decide_pipeline_suite.py:669 tests/skills/decide/fixtures/counterexample.json:17 tests/skills/decide/fixtures/counterexample.json:54 tests/skills/decide/fixtures/counterexample.json:58
