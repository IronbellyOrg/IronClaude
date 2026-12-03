# Task 10: gate result and report

- `make sync-dev`, `make verify-sync` and `make lint` exit 0: see `./artifacts/t10-gate.log` (second run, after the fixes below).
- `uv run pytest` exits 0 with `31006 passed, 68 skipped, 2 xfailed`: see `./artifacts/t10-pytest.log`.
- The first full run found four failures: two real ones caused by this change and two environment ones.
  - `tests/skills/test_issue_estimate_claim_wiring.py::test_step_3_after_the_label_is_the_pinned_text_in_order` pinned the end of Wave 5 step 3 of `claim.md`; its pinned sentence list now holds the two sentences added to that step.
  - `tests/skills/test_issue_handoff_agreement.py::test_the_three_files_agree_on_the_coordinator_handoff` needs "hash mismatch" within 120 characters of "nothing starts" in the H2 text; the H2 sentence was reordered so the new `steps-check` clause follows the old sentence.
  - `tests/cli/eval/test_claude_process_adapter.py` (two tests) failed because the new worktree virtual environment had no `ruff` module; `uv pip install ruff` fixed it and the code was not changed for it.
- The real-claim check of design spec section 7 (one real watcher claim per stage, each `next-steps.md` passing `steps-check`) was NOT run: no real claim was made available. The check may refuse a real file that words a step differently from the template (it fails closed, and H2 reports it). What a real stage claim writes into `next-steps.md` stays UNVERIFIED, and the Pipeline option text on the Project board stays UNVERIFIED. Full is not called verified end to end.
- Staging: `.dev/tasks` is staged with `git add .dev/tasks`; nothing under the distributable-copy folder is staged; `cycle.py`, `record.py`, `launch.py` and `orca_worktree.py` are not changed.
