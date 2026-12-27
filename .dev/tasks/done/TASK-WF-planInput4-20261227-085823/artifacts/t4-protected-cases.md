# Task 4: the test behind each protected state of P6

Tests are in `tests/unstick/test_proof.py` unless named otherwise. "both" means the test runs for a worker row and for a row of unknown kind.

| State | `worker` rows | `unknown` rows |
|---|---|---|
| Waits on a person | `test_p6_a_row_that_waits_on_a_person` (both) | same |
| Permission prompt | `test_p6_a_worker_at_a_permission_prompt` | excluded by P5 at the acting step: Task 5, `tests/unstick/test_act.py`, the `permission-prompt.json` case |
| Open ask | `test_p6_a_session_that_holds_an_open_ask`, `test_p6_an_open_ask_cannot_be_ruled_out` (both) | same |
| Settled attempt | `test_p6_a_worker_that_is_not_running` | `test_p6_a_row_not_known_to_be_current` stands in: a log row has no attempt; see the open limit below |
| Replaced attempt | `test_p6_a_replaced_worker_attempt`, `test_p6_a_row_not_known_to_be_current` | `test_p6_a_row_not_known_to_be_current` |
| Declared wait or sleep | `test_p6_a_declared_wait_or_sleep_ends_the_run` (both) | same |

Open limit (Task 3): a worker session resumed in another terminal pane is a log row and can read as not replaced, also when its attempt is settled. No test or clause excludes it.
