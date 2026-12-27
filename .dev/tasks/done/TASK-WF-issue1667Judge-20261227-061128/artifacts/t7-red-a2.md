# Task 7: the scan test failing before its repair

```
E   AssertionError: assert {'check-error...-review', ...} <= {'check-error...-review', ...}
E     
E     Extra items in the left set:
E     'exp-autonomy-suite'
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py::test_nothing_the_judge_can_give_lacks_a_row
1 failed, 22 passed in 2.70s
```

## The built-name test before `_limits` wrote its names out
```
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py::test_no_reason_is_built_from_parts
1 failed, 23 passed in 1.47s
```
