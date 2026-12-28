Coordinator additions given with the plan approval (dispatch task_49bbcabe9912, coordinator decision 20261227T211243Z-1774-part3-plan). They only make the plan stricter and bind the build:

1. Task 3: keep refusing `.claude` in any part of the report write path below the checkout root (accept only when the checkout root itself lies under a `.claude` folder), with a test. This narrows, and takes precedence over, the plan sentence saying the new rule replaces the `.claude` path-part refusal.
2. Task 1: the `has_findings`, `findings_count` and unresolved-thread test cases use bodies without the words "issue" or "finding".
3. Task 2: test `pass` and `success` as well as `ok`.
4. Pull request body: say that the validation cross-check can no longer disagree (an outdated Augment inline comment with line null now passes as clean) and how the `.claude` refusal narrows.
