# Task 6: folder-wide acceptance run

status: not run

The coordinator's log of this run has not arrived. The worker's launch guard refuses any
command that names `tests/cli/test_install_hooks.py`, and the plan forbids using the folder form
`tests/cli` to get around that, so the worker did not run it.

Command sent to the coordinator on 2026-12-26, to be run from the root of the worktree
`/home/coder/workspaces/worktrees/IronClaude/issue-1766` after Tasks 2 to 6. It is the criterion's
command with the prefix and options the plan's Constraints require for every pytest run on this machine:

```text
TAVILY_API_KEY=made-up-value-1 uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest tests/cli -k "mcp or gateway or codegraph" -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
```

A first message to the coordinator, a few minutes earlier, gave the short form
`TAVILY_API_KEY=made-up-value-1 uv run pytest tests/cli -k "mcp or gateway or codegraph" -q` and asked
in words for a throwaway HOME. The second message replaces it and asks the coordinator not to run the short form.

What was run instead by the worker: the six named files, all passing, in `./artifacts/t6-passing.md`
(237 passed). That run does not cover the other files under `tests/cli` that the `-k` filter selects.

## Added after the final review: the coordinator's log arrived

The reply reached the executor only at 13:47Z on 2026-12-26, after the final review; the text above, with its `status: not run`, is left as it was reviewed.
The coordinator ran the corrected line above exactly as written, from the worktree root, start 13:32:54Z, end 13:33:01Z, exit code 0, on head b6d0f06aa plus the uncommitted changes of Tasks 2 to 6.
Its log is copied as `./artifacts/t6-coordinator-k2.log` (12 lines, sha256 bca5479f1bd267d698c8770ea00b9f5565d7a3d3c8872753ba2f1dabfbe43b91). Its last line is `318 passed, 1 skipped, 2775 deselected, 1 warning in 6.79s`, with no FAILED and no ERROR line. The run did not name the one skipped test (no `-rs` option).
The coordinator also ran the line once at 13:28Z with the same prefix but without the `--deselect` option (same counts); that log is not used here. The short form of the first message was not run as written.
