# CI-fix loop bound (Task 7, read-only check of fsm.py and ci.py)

Status: **unverified in code**; the documented bound is the round gate, applied by the skill prose.

What was read (live source, read only, nothing edited):

- `src/superclaude/pr_submit/ci.py:25-55` `classify_checks`, `:63-76` `expect_checks_after_push`, `:79-96` `should_arm_ci_wait` and `ci_wait_autofix`. These are pure predicates over a payload or a state. None of them holds a counter, a loop or a cap, and none calls the round gate.
- `src/superclaude/pr_submit/fsm.py:176-183` `should_halt_rounds(round_counter, max_rounds)` delegates to `loop_guard.should_halt` (`loop_guard.py:23-31`, `round_counter >= max_rounds`). Its callers in the FSM are the `S2_CLASSIFY` `findings` and `conflicting` edges (`fsm.py:830`, `:839`) and the run-skill loop (`fsm.py:1158`); the single-cycle fallback calls `loop_guard.should_halt` directly (`fsm.py:1024`). None of these is a CI-fix step.
- `fsm.py:803-898` `transition` has no edge for a CI fix; the CI wait is a skill-owned phase (`refs/ci-poll.md:25`, "Wave 8 entry (SKILL-owned, not an FSM edge)").

Where the bound is stated: `src/superclaude/skills/sc-pr-submit-protocol/refs/ci-poll.md:29` says a CI fix runs "Only while `round_counter < max_rounds`". That is prose. No code counts CI-fix cycles, so whether every CI-fix cycle consumes a round is not enforced by any code symbol I could find.

What the guard relies on instead: the ready-call bound of the design is `ready_calls <= 1 + push_count` (a second final release needs a non-sync `push_completed` after the last confirmed ready: `merge_guard.final_release_decision`, reason `redraft_without_progress`). That holds for any number of CI-fix cycles, because each cycle that reaches a final decision must have pushed. The bound scenario in `tests/pr_submit/test_merge_guard_scenarios.py` therefore tests the CI-fix path whether or not the loop is bounded in code.
