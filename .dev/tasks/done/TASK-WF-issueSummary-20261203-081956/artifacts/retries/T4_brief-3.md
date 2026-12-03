pick: advice-3-c.md; runner-up: none; reason: critique adviser
## Task 4: Test startup ordering, precedence and the absence of a vendored guide
Acceptance criteria:
T4.AC1: `uv run pytest tests/skills/test_coordinator_startup_contract.py -v` passes, and its mutation cases fail the matching check when Wave 0 and Wave 1 are swapped in a copy, when `E-COORD-NO-GUIDE` is removed from the reference copy, when a file containing `Handoff owner` is added to the copy, and when a `src/superclaude/` path is added to a copy.
T4.AC2: `uv run pytest tests/skills -q` passes with the two new files added, and `uv run pytest tests/skills/test_worker_contract.py -q` still passes unchanged.
Steps:
1. The revert removes `tests/skills/test_coordinator_startup_contract.py`. Rebuild it from the full text of the failed attempt, which `artifacts/retries/T4/attempt-2.diff` holds (every added line is the file), so every check function and mutation case is kept.
2. Change only `test_a_label_that_is_not_a_contract_rule_label_fails_the_precedence_check`. Its body becomes: `skill = _copy(tmp_path)`; `contract = Path(shutil.copy(CONTRACT, tmp_path / "WORKER-CONTRACT.md"))`; `text = contract.read_text()`; `assert "- **WC-13." in text`; `contract.write_text(text.replace("- **WC-13.", "- WC-13.", 1))`; then `with pytest.raises(AssertionError): check_precedence(skill, contract)`.
3. Search the file for `SKILL_DIR`. It must appear only in the constant, in `_copy` and in `test_real_skill_passes_every_check`.
4. Run `uv run pytest tests/skills/test_coordinator_startup_contract.py -v`; all tests pass.
5. Run `uv run pytest tests/skills -q` and `uv run pytest tests/skills/test_worker_contract.py -q`; both pass.
6. Run `uv run ruff check` and `uv run ruff format --check` on the test file.
differs-by: The contract-label mutation no longer uses a hand-written stand-in contract or the real `SKILL_DIR`. It starts from a `shutil.copytree` copy of the skill and a copy of the real `WORKER-CONTRACT.md`, and makes exactly one edit, which demotes the `- **WC-13.` label, so it follows the same copy, one edit, expect a failure pattern as every other mutation case.
