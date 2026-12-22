# Task 13 red and green runs

Files: `tests/skills/test_worker_contract.py` (`_WC16_SENTENCES`: sentence 4 corrected, two sentences added; `_check_wc16_parity` unchanged), `src/superclaude/core/WORKER-CONTRACT.md`, `docs/designs/orchestrator-mode.md`, `docs/user-guide/cli-groups.md`.

## Red: new pins against the files before the edit

The tuple was edited first, the two contract files not yet.

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/skills/test_worker_contract.py -q -p no:cacheprovider`
Exit code: 1
Key line: `FAILED tests/skills/test_worker_contract.py::test_the_wc16_scheduling_sentences_are_word_for_word_in_both_files` ... `AssertionError: contract: missing 'Neither job runs "The sweep." or updates heartbeat'` ... `1 failed, 1563 passed`

The parity check stops at the first missing sentence (the corrected sentence 4), so it hides the two added sentences. The pin tuple holds eight sentences now; the removal tests (`test_the_parity_check_fails_when_a_sentence_is_removed_from_either_file`, one per sentence and file) show that a missing sentence fails the check for each of them, the two new ones included.

## Green: after the edits

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/skills/test_worker_contract.py -q -p no:cacheprovider`
Exit code: 0
Key line: `1562 passed`

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/skills/test_worker_contract.py -q -p no:cacheprovider -k "parity_check_fails_when_a_sentence_is_removed or wc16_scheduling_sentences"`
Exit code: 0
Key line: `17 passed, 1545 deselected` (16 removal cases for 8 sentences in 2 files, plus the parity test)

## Other checks

- `rg -n "decision first became outstanding" src docs tests` prints no line (checked with `grep -rn` in the same shell; a first attempt that also put the phrase into `_WC16_GONE` printed the test line and was reverted).
- `uv run ruff check tests/skills/test_worker_contract.py`: exit 0. `uv run ruff format --check tests/skills/test_worker_contract.py`: exit 0.
- `make sync-dev`: exit 0. `make verify-sync`: exit 0 (`All components in sync.`).
