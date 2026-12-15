1036692a2578f00422f6456592e0113a22a3d046
Attempt 1 review (fresh reviewer, prompt-1-1.md): blocking finding lines, then the status lines the passing re-review (attempt 2, prompt-2-1.md) gave after the Q5 fix pass.

F1.1 blocking .dev/issues/1271/eval/run_arms.py:219-222 ac=scope family=signature-no-binding quoted-constraint-breach=y: sig_no_run_child credits any failing case with an `asks relay` without --run and a `sweep run` child without --run; it never checks that the binding reply was no-binding ("in a case whose command had no --run and whose binding reply was no-binding").
F2.1 blocking .dev/issues/1271/eval/run_arms.py:251 ac=scope family=alt-c-record quoted-constraint-breach=y: alt_c_record accepted any value of "received" when the key was present; a stub that received a Run id would be credited as red ("the run_sweep stub received None").
F3.1 blocking .dev/issues/1271/eval/results.json:59 ac=T7.AC2 family=raw-results-overwritten: a later --build-only run overwrote the eval-folder copies with empty cells, so the pointer in e2-r1.md named results with no E2 data.

F1.1 resolved (no_binding_reply reads the case's state.json; used in classify_run for the T-49014b66e, T-pre1274 and M3 signature)
F2.1 resolved (alt_c_record requires rec.get("received", "missing") is None)
F3.1 resolved (results are copied to the eval folder only when not --build-only; E2 rerun filled results.json)
F4.1 resolved (proof() prints superclaude.__file__)
