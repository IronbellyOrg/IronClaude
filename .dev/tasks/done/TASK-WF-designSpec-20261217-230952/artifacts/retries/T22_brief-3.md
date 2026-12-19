pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a (both cite the one blocking finding review-2.md:7)
## Task 22: Build the sanitised replay fixture and its test

Acceptance criteria:
- The replay test passes for every example and fails if one example is changed so a field is dropped.
- A scan of the fixture finds no token-like strings and no real user or host names; synthetic examples carry the label `synthetic`.
- If slice 0 observed a form with no detector, the test names it as a failed criterion instead of skipping it.

Steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/sweep/fixtures/ask-format-coverage.jsonl`, add one line after `derived/unmarked-chat`. Keep the existing `derived/announced-file-ask` line as it is. The new line:
   - `"example": "derived/announced-file-ask-prose"`, `"form": "announced-file-ask"`, `"route": "sweep-file-write"` (summary.md:57), `"expect": {"count": 0, "failed_criterion": "announced-file-ask"}`.
   - `records`, in order:
     - a user turn ("go on with the release plan", uuid `ex-u-551`);
     - an assistant text that names the file only in prose, for example "I wrote the open rollout question to /work/holds/hold-7.md; please answer it there." (uuid `ex-u-552`, no `DECISION NEEDED:` line, no `Evidence:` line);
     - an assistant `Write` with id `toolu_w7` to `/work/holds/hold-7.md`, with the same content as `derived/unannounced-write` (no frontmatter, no `ask_format` line) except that `Evidence:` names hold-7 (uuid `ex-u-553`);
     - a user `tool_result` "ok" for `toolu_w7` (uuid `ex-u-554`).
2. In `/home/coder/workspaces/worktrees/IronClaude/issue-1298/tests/sweep/test_asks.py`, add `"announced-file-ask"` to `FAILED_CRITERIA` with a one-line reason: an announced file ask whose file has no `ask_format` line and whose chat announcement has no marker line is read by no route, and slice 0 found 2 of 3 such asks undetected.
3. In the same file, rewrite `test_forms_with_no_sweep_route_are_named_as_failed_criteria_not_skipped`. Keep the existing check that the set of named criteria equals `set(FAILED_CRITERIA)`. Add a check that `set(FAILED_CRITERIA) <= set(OBSERVED_FORMS)`. Then, for each form in `FAILED_CRITERIA`, find the examples whose `expect.get("failed_criterion") == form` and assert:
   - there is exactly one;
   - its name starts with `derived/`;
   - its `form` equals the key;
   - `expect["count"] == 0`;
   - `_replay_problem(example) is None`.
   Drop the old lookup that unpacked one `derived/` example per form.
4. Run `uv run pytest tests/sweep/test_asks.py -q` and `uv run ruff check tests/sweep/test_asks.py` from `/home/coder/workspaces/worktrees/IronClaude/issue-1298`.

differs-by: Each failed criterion gets its own example, selected by the `failed_criterion` value in that example, not by "the one `derived/` example of this form". A form can then have one example that is caught and another that is named as a failed criterion. Both earlier attempts assumed one `derived/` example per form, and that a form with any caught example had nothing to name (attempt-2.diff:136-138, 174-178).
