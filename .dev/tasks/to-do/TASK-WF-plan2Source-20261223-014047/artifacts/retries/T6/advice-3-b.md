model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

| AC | why the earlier attempt missed it (or met it) | change |
|---|---|---|
| T6.AC1 | Met (review-2.md:4). It had two weaknesses. (a) The slot count and classes were read again, separately from the resolve (attempt-2.diff:393-403, 680-685), and most tests injected both. (b) The last panel folder searched does not exist (attempt-2.diff:612, review-2.md:8). The two real-panel tests (attempt-2.diff:1226-1239, 1242-1255) hid this because they found the git-ignored installed copy. | Keep every assert and its test. The resolver returns the slot count and classes from the same files it resolved. Find the packaged folder through the package itself. Run every test with an empty home and working folder. |
| T6.AC2 | Missed (review-2.md:5, 10). The check keeps the last row per model id (attempt-2.diff:272), while the record searches the raw file again and takes the first (attempt-2.diff:462-466). The bad-result test changes one row and never adds a second (attempt-2.diff:1043-1059). Refusal of a mismatched earlier record worked (attempt-2.diff:1089-1100, 1199-1220). | The check returns the verified rows, and the record is written from those rows only. Two rows for one model id fail with exit 1. Keep the refusal code. |
| T6.AC3 | Met (review-2.md:6; attempt-2.diff:1131-1142, 1152-1162). However, a seat file with no `model:` line is skipped silently (attempt-2.diff:249-250, review-2.md:11). The requested model is also derived from a literal gateway prefix (attempt-2.diff:59, 251-256). The plan allows picker ids only in agent files, and tests/skills/test_model_alias_policy.py:52-57 and 255-270 reject that text here. Only tests/review was run (extras-2.log:2), so nobody saw it. | Read each needed seat file once. A missing or unusable `model:` line is a seat-file failure (exit 1). Derive the direct model with the seat naming rule, not the prefix. |
| T6.AC4 | Met (review-2.md:7). The help text is set from the registration file (attempt-2.diff:703-709), so `commands.py` stays untouched and F1.1 stays resolved (review-2.md:3). | Restore that mechanism unchanged. |

differs-by: The checks return the exact values that get written, so nothing is checked in one pass and then read again from the raw input for the output.

steps:
1. Restore `src/superclaude/cli/review/decide_cmd.py`, `src/superclaude/cli/review/decide/pipeline/preflight.py`, `src/superclaude/cli/review/decide/pipeline/resolve.py` and `tests/review/decide/test_preflight.py` from the checkpoint. Leave `decide_cmd.py` as restored. Do not edit `commands.py` or `contract.py`.

2. In `resolve.py`, fix the panel lookup.
   - Search the home skill folder, then the project `.claude` folder, then `Path(str(resources.files("superclaude"))) / SKILL`. `src/superclaude/cli/prompt_policy.py:10` already finds package files this way.
   - Keep the home folder in the list, because Task 9 puts its frozen panel copies there.
   - Remove the `panel_dir` parameters.

3. In `resolve.py`, make `resolve_panel(config, *, run_id, tiers_path=None)` read the panel once with `pnl.load_panel(str(path))`, which also validates it, and read the tier file once.
   - Return a small frozen dataclass `Resolved(resolution, flags, slots, classes)`.
   - Delete `slot_count` and the unused `hard_exclude_class` parameter with its flag entry.

4. In `preflight.py`, use `Resolved.slots` and `Resolved.classes` in `check_resolution`. Delete the `classes`, `expected_reviewers`, `panel_dir` and `output_dir` parameters and the second tier-file load.

5. Write `panel-resolution.json` and `preflight-record.json` with `contract._write_atomic` (`src/superclaude/cli/review/decide/contract.py:538-550`), imported and not edited. It replaces a planted link instead of following it. In `preflight_main`, turn an `OSError` from the run into a one-line message and exit 1.

6. Remove four command options.
   - Remove `--output-dir`: the existing guard checks only the request's own folder (`src/superclaude/cli/review/decide/commands.py:37-67`).
   - Remove `--panel-dir`: nothing needs it after step 2.
   - Remove `--agents-dir` and `--settings`: they let a caller get "ready" for files the session does not use.
   - Keep `agent_dirs` and `settings_files` as function parameters for tests. Keep `--request`, `--smoke-results`, `--frozen`, `--session-group` and `--tiers`.

7. Replace the separate seat-file reads with one function that reads each needed file once and returns its name, picker id, requested model and digest, plus a list of problems.
   - A missing file or a missing `model:` line is an exit-1 problem.
   - For a direct seat, take `tail = picker.removesuffix("[1m]").split("-", 2)[-1]` and accept it as the requested model only when `rs.seat_agent(tail) == name`. Otherwise report an exit-1 problem.
   - Panel seats keep the model from the resolver. Constant agents keep `None`.
   - Delete `GW_PREFIX`. Build the smoke plan and the direct digest from the returned values.

8. Change `check_smoke(plan, results)` to return `(rows, problems)`.
   - Refuse a file that is not an object holding a `calls` list of objects.
   - For each planned call, collect all rows with its picker id. Zero rows keeps the "no smoke result" message, and more than one is a new problem.
   - Treat a served model that is not a string as not served. Keep the other comparisons.
   - A passing call yields `{**call, "served_model": served}`. Use `rows` directly as the record's `calls`, and delete the `next(...)` lookup.
   - State the results-file shape in the module docstring.

9. In `_hook_text`, replace `$CLAUDE_PROJECT_DIR` and `${CLAUDE_PROJECT_DIR}` with that variable's value, or the working folder when unset. Then split with `shlex.split`, falling back to `str.split` on `ValueError`. Keep the comment that a clean scan is not proof.

10. In `test_preflight.py`, add an automatic fixture that sets `HOME` and the working folder to separate empty temporary folders. It also unsets `SUPERCLAUDE_REVIEW_TIERS`, `CLAUDE_CODE_SUBAGENT_MODEL` and `CLAUDE_PROJECT_DIR`. Make the fake resolver return `Resolved`. In the command test, copy the real `decide-*.md` files into the temporary home's `.claude/agents`.

11. Add these tests:
    - The real standard panel resolves with no installed copy, and a different panel placed in the temporary home is preferred.
    - A link planted at each of the two output names is replaced and its target is unchanged. A linked output folder exits 2 through the command.
    - Two rows for one model id, in both orders (unknown then good, good then unknown), exit 1 and write no record.
    - A seat file with no `model:` line exits 1, in direct mode and in panel mode.
    - A direct seat file naming another model exits 1.
    - A remapping hook written as `"$CLAUDE_PROJECT_DIR"/.claude/hooks/x.sh` is reported.

12. Run `uv run ruff check src/superclaude/cli/review tests/review/decide`, `uv run pytest tests/review` and `uv run pytest tests/skills/test_model_alias_policy.py`. Search the two pipeline files for `parents[`, `write_text` and `claude-gw-`, and expect no hits. Confirm that `git diff` shows no change to `commands.py` or `contract.py`.

Expected failure outside this task: `test_tier_ids_appear_only_in_allowed_paths` should still fail after step 12, because Task 5's `src/superclaude/cli/review/decide/pipeline/models.py:308` and `:313` contain the same prefix. The implementer should confirm that neither Task 6 file is listed, report the `models.py` hit to the orchestrator, and not edit it.

Not checked: I had read-only tools and ran no tests, so that failure is my reading of the code. The hook scan still does not cover plugin hooks or a settings folder moved with `CLAUDE_CONFIG_DIR` (review-2.md:12). All source paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-917`.
