# Task 3: docstring sentence

The module docstring of `tests/paid/test_terminal_asks_real.py` did not say that the suite proves delivery rather than the model's own behaviour (lines 3 to 8 say delivery to the coordinator's mailbox and "not that a person saw it"; the "not that a model repeats it" meaning existed only as the comment at `tests/paid/harness.py` line 115). One sentence was added as new text after line 8, outside every existing sentence.

Added sentence (new lines 9 and 10 of `tests/paid/test_terminal_asks_real.py`):

> A pass is evidence of delivery by the relay path, not of what the model wrote or would write on its own: the suite proves delivery, not the model's own behaviour.

Changed lines: 9 and 10 (added). No other line changed: no assertion, helper, constant or test, and nothing in `tests/paid/harness.py`. The two phrases the free test `test_the_module_docstring_states_what_a_pass_proves_and_the_tail_is_gone` (`tests/paid/test_harness.py` lines 2067 to 2074) asserts, "coordinator's mailbox" (line 6) and "not that a person saw it" (line 6), are unchanged. The edit was made after the paid run, so the run used unchanged code.

Checks run after the edit: `git diff --stat` shows that one file with 2 insertions; `uv run ruff check tests/paid/test_terminal_asks_real.py` passes; the guard test above passes (`1 passed`).
