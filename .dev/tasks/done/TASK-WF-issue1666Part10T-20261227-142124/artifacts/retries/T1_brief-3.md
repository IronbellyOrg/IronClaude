pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 1: Write the script that builds the result file

Acceptance criteria:
- A test each, on made-up input, for: a missing verdict file, a session absent from the verdict, a quoted pass-rule line with no outcome, a "not run" with no reason, a changed frozen file, a missing and an extra copy, a failing test summary; each exits non-zero and leaves no output file.
- One test builds a complete made-up study and checks the recorder outcome, the five "not run" outcomes, the spread and both figures of the 1% line (B1), and that each left-out package and session is listed with its reason (B3); no message or command text of the made-up sessions appears in the output. With a round and a review present, its seconds equal the sums over the task rows alone (B2).
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t1-tests.md`), and `./artifacts/t1-red.md` shows the new tests failing before the module.
- `uv run ruff check .dev/eval-workspaces/exp-cost-recording` passes (`./artifacts/t1-lint.md`) (M8).
- No existing module of `expcost` and no existing test changes.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/verdict.py:1

Steps:
1. Restore expcost/result.py and tests/test_result.py from tree fec616b0a5634b8ca3779a5eaf5bd6b27226691c.
2. In the test, give made-up package 12 a total of (4, 100, 0, 4), and assert the whole 1% section and the whole limit line as exact text.
3. Replace the limit sentence with: looked into on three earlier sessions only; every gap found there stayed unexplained; not examined on these 12 packages.
4. Run the experiment tests and ruff and save both summaries.
differs-by: the cause sentence names no cause at all.
