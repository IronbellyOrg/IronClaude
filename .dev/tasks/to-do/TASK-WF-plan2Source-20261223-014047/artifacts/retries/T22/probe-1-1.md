517c1b9cd455f0ebb7aaa3297976b88ec7ec0242
family stale-test (F1.1)
defect form: a test that still expects what the builder no longer writes
search command: grep -rn -E -e "build_request|make_run_id|build_refusal" tests
before-output: tests/review/decide/test_contract_amendments.py:422 tests/asks
coupled sites: tests/asks/test_decision_decide_build.py
after: tests/review/decide/test_contract_amendments.py:422
family config-fallback (F1.2)
defect form: a value taken from a result that says no depth
search command: grep -n -E -e "config = |pipeline = " src/superclaude/cli/asks/decide_commands.py
before-output: src/superclaude/cli/asks/decide_commands.py:388 src/superclaude/cli/asks/decide_commands.py:393
coupled sites: docs/reference/decision-ledger.md
after: src/superclaude/cli/asks/decide_commands.py:388
family missing-test-case (F1.3)
defect form: a required case tested with another input
search command: grep -n -E -e "\"fact\"" tests/asks/test_decision_decide_commands.py
before-output: tests/asks/test_decision_decide_commands.py:876
coupled sites: tests/asks/test_decision_decide_commands.py
after: tests/asks/test_decision_decide_commands.py:876
