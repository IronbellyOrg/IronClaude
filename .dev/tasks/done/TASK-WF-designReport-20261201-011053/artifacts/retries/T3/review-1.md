5b6e499c4cadebff73617430c7951d2b2bf7a2b5 tree=none
(note: the reviewed tree was not pinned before the fix pass was applied; origin is unknown)

AC marks (reviewer, abridged): T3.AC1..T3.AC7 all met with citations handoff.py:525-540 and the tests of test_handoff.py named in the review.

F3.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/issue_pipeline/handoff.py:458-460 anchor="the `execution.*` keys are allowed only together with the move that the source ties to them" chk=amiss:n,false:n,harm:n,constraint:y family=exec-key-binding fix=In `_check_move`, apply the `_EXEC_WITH` loop to the `handed-off` to `settled` branch too, so any `execution.*` key is refused there with `execution-key-misplaced`. Add a test. covers="the `execution.*` keys are allowed only together with the move that the source ties to them" first=A1 origin=unknown: The `handed-off` to `settled` branch returns before the `execution.*` check. A failed or blocked record can therefore take `execution.nonce`, `execution.dispatch_id` and the other execution keys in the settling move.
