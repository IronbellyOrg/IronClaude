3199d6aabc31132e3d38dfe631dd6a08995fb9c9
family smoke-constant-agents (F1.1)
defect form: the arm does less, or more, or says other than the rule it builds from
search command: grep -n -F -e "requested_model" src/superclaude/cli/review/decide/eval/decide_arm.py
before-output: 446 494
family frozen-value-check (F1.2)
defect form: the arm does less, or more, or says other than the rule it builds from
search command: grep -n -E -e "resolved|check_frozen" src/superclaude/cli/review/decide/eval/decide_arm.py
before-output: 138 210
family infra-retry (F1.3)
defect form: the arm does less, or more, or says other than the rule it builds from
search command: grep -n -F -e "retry = " src/superclaude/cli/review/decide/eval/decide_arm.py
before-output: 609 647
family tool-list (F1.4)
defect form: the arm does less, or more, or says other than the rule it builds from
search command: grep -n -E -e "BASH_ALLOW|TOOLS|wc -l" src/superclaude/cli/review/decide/eval/decide_arm.py
before-output: 57 58 61 192 555
family cost-claim (F1.5)
defect form: the arm does less, or more, or says other than the rule it builds from
search command: grep -n -F -e "cost" src/superclaude/cli/review/decide/eval/decide_arm.py
before-output: 16
family generated-seat (F1.6)
defect form: the arm does less, or more, or says other than the rule it builds from
search command: grep -n -F -e "description" src/superclaude/cli/review/decide/eval/decide_arm.py
before-output: 
coupled sites: preflight_record, _smoke, _attempt, build_profile and the docstring of the same file; tests/review/decide/test_decide_arm.py
after: grep -n -F -e "requested_model" -> 492 493 547 
after: grep -n -E -e "resolved|check_frozen" -> 148 222 441 444 455 463 
after: grep -n -F -e "retry = " -> 671 709 
after: grep -n -E -e "BASH_ALLOW|TOOLS|wc -l" -> 62 63 202 612 
after: grep -n -F -e "cost" -> 16 
after: grep -n -F -e "description" -> 236 237 
