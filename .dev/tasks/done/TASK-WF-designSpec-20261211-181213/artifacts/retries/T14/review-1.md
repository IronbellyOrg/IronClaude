ada216daac6f92597b03598d849b8b3aed3b4f6b
Attempt 1 review (fresh reviewer, prompt-1-1.md): blocking finding lines, then the status lines the passing re-review (prompt-2-1.md) gave after the Q5 fix pass.

F1.1 blocking docs/developer-guide/lifecycle-matrix.md:19-27 ac=scope family=table-completeness quoted-constraint-breach=y: the case table had no control row, though the task asks for "the control and each of the seven rows".
F1.2 blocking docs/developer-guide/lifecycle-matrix.md:29 ac=T14.AC3 family=no-marks-claim false-claim=y: the page said no test of the shipped set carries "a reference to 1263"; the shipped test's docstring and tests/asks/test_run_discovery.py name issue 1263. The true claim is "no mark".
F1.3 blocking docs/developer-guide/lifecycle-matrix.md:49 ac=scope family=coverage-overstatement false-claim=y: the crosswalk said the shipped test "covers only the first step" of a recorded send; the shipped test stops at the sweep and records no send.

F1.1 resolved (control row added, test_explicit_run_delivers, marked not covered)
F1.2 resolved (the page now says no expected-failure mark or skip)
F1.3 resolved (the crosswalk says the shipped test covers none of the three, because it stops at the sweep)
