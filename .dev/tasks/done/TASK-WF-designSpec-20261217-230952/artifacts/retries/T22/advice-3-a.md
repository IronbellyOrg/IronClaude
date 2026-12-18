model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

T22.AC1: The earlier attempts did not miss this one. The reviewer marked it met (review-2.md:4), and all 101 tests passed (extras-2.log:2). The risk now comes from the AC3 fix. If a second example of the form announced-file-ask (a question written to a file and announced in chat) is added, the failed-criterion test breaks. That test unpacks exactly one `derived/` example per form (attempt-2.diff:174-178), and two such examples would make it error. change: The new example expects `count: 0` and has no `question_has` list. The replay test therefore passes on it (attempt-2.diff:110-112), and the dropped-field test skips it (attempt-2.diff:119-120). Keep the existing examples and the dropped-field test exactly as they are.

T22.AC2: The earlier attempts did not miss this one either. The reviewer marked it met (review-2.md:5). change: The new example must still pass the scan for secret-like text and real names (attempt-2.diff:60-64, 185-189). Use only `/work/holds/...` paths, `ex-` ids and the `toolu_w7` tool id. Do not add an `ask_format` line. Without that line, `_is_synthetic` does not count it as a made-up example (attempt-2.diff:103-107), and the rule that no `derived/` example may hold the opt-in line still passes (attempt-2.diff:139-144).

T22.AC3: Attempt 2 tied failed criteria to whole forms, not to the shapes that were actually missed. Its list of failed criteria names only unmarked-chat and unannounced-write (attempt-2.diff:56-59). Its only `derived/` example of announced-file-ask has a `DECISION NEEDED:` line in chat, so the marker route catches it (attempt-2.diff:11). The shape the slice 0 review (the first coverage review, over 50 session logs) counted as missed never appears, even though that review found 2 of 3 such asks undetected and lists the form as a failed criterion (summary.md:20, summary.md:57, summary.md:66, summary.md:166). The reviewer's blocking finding says exactly this (review-2.md:7). change: Add a `derived/` example that matches the missed shape. Its chat text mentions the file only in prose, with no marker line and no `Evidence:` line, and its file write has no `ask_format` line. Expect count 0, and add announced-file-ask to the list of failed criteria. The new file write has the same content shape as `derived/unannounced-write`, which already returns 0 asks and passes (attempt-2.diff:12, extras-2.log:2). So the expectation of 0 holds without guessing.

differs-by: Each failed criterion gets its own example, selected by the `failed_criterion` value in that example, not by "the one `derived/` example of this form". A form can then have one example that is caught and another that is named as a failed criterion. Both earlier attempts assumed one `derived/` example per form, and that a form with any caught example had nothing to name (attempt-2.diff:136-138, 174-178).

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

I did not cite `/home/coder/workspaces/worktrees/IronClaude/issue-1298/src/superclaude/cli/sweep/asks.py` (the code that finds asks in session logs). Git shows it as modified, and I could not confirm it is unchanged since this task started. Its file route (lines 412-438), as I read it, catches a file only when it has an `ask_format` line or the old `needs_human_decision` form. The expected count of 0 rests on `derived/unannounced-write` already passing. One risk is left: the slice 0 review also lists a dispatch failed criterion, 2 asks sent by a Bash command that lose their options (summary.md:165). Dispatch has its own detector, so that falls outside this criterion, which covers forms with no detector, and I left it out.
