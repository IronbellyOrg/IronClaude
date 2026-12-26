# Task 8: what the client does when a token count gets "not found" (issue 1779, part 05)

A one-time check on 2026-12-26, not a code change. This file is the only repository file the check wrote.

## Result in one line

The client asked for a token count, got 404 "not found" twice, did not retry, did not stop, and carried on: it showed its context view with an estimated figure.

## What was run

- Client program: the real program file, found the way `_claude_binary` finds it (`tests/skills/test_api_error_recovery_run.py:367`), not the wrapper. It reported version `2.1.358 (Claude Code)`.
- Made-up gateway: a throwaway server on 127.0.0.1 with a port the system chose. It answers `POST .../count_tokens` with status 404 and the body `{"error": {"type": "not_found_error"}}`, answers a message request with a short streamed "OK", and records every request.
- Environment: built as `_real_cli_env` builds it (`tests/skills/test_api_error_recovery_run.py:388`): every variable whose name ends in `_KEY`, `_TOKEN`, `_SECRET`, `_PASSWORD` or `_COOKIE` removed, the fixture's dummy key, the made-up gateway as the address, a temporary settings folder. In addition `HOME` was a temporary folder, and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` and `DISABLE_AUTOUPDATER=1` were set so that nothing but the made-up gateway is called.
- Run: interactive, in a pseudo-terminal, started with the prompt "Reply with the word OK" and the flags `--bare --tools "" --ax-screen-reader --model claude-gw-tier2 --strict-mcp-config --mcp-config {"mcpServers":{}}`, without `--disable-slash-commands`. The script answered the four first-run questions (theme, key, security notes, folder trust), waited for the first message request, then typed `/context` and Enter and watched for 30 seconds. After that it stopped the client process group it had started and nothing else, and deleted its temporary folders.
- The script and its two result files are throwaway and outside the repository (`/tmp/p05-t8/check.py`, `/tmp/p05-t8/result.json`, `/tmp/p05-t8/result-default-retries.json`).

## What the made-up gateway recorded

Run 1, with `CLAUDE_CODE_MAX_RETRIES=0` as in `_real_cli_env` (seconds since the start of the script):

| Time | Request | Model | Answer |
|---|---|---|---|
| 4.62 | POST /v1/messages | claude-gw-tier2 | 200 |
| 11.82 | POST /v1/messages/count_tokens | claude-gw-tier2 | 404 not found |
| 11.82 | POST /v1/messages/count_tokens | claude-gw-tier2 | 404 not found |

`/context` was typed at 11.81. No further request arrived in the 30 seconds after it.

Run 2, the same without `CLAUDE_CODE_MAX_RETRIES` (the client's own retry setting), to make sure run 1 did not hide a retry:

| Time | Request | Model | Answer |
|---|---|---|---|
| 4.69 | POST /v1/messages | claude-gw-tier2 | 200 |
| 11.77 | POST /v1/messages/count_tokens | claude-gw-tier2 | 404 not found |
| 11.77 | POST /v1/messages/count_tokens | claude-gw-tier2 | 404 not found |

`/context` was typed at 11.76. Again no further request in the 30 seconds after it.

## What the client did after the 404

- Carried on. In both runs the screen after `/context` showed the context view: the heading "Context usage", the model name `claude-gw-tier2`, "41/850k tokens (<0.1%)" (run 2: 40), "Estimated tokens by category", "System prompt: 41 (<0.1%)", "Free space: 817k (96%)", "Autocompact buffer: 33k (4%)", then the input prompt again.
- No retry: the two token-count requests of each run carry the same time stamp, so they are two requests made together, and none followed.
- Did not stop: the client was still running at the time limit in both runs ("time limit reached"), and no error text appeared on the screen after `/context`.
- Not shown by this check: whether the figure on the screen is the client's own estimate or would differ after a successful count. The word "Estimated" is the client's own.

## What this does not tell us (real-gateway half)

Whether the real gateway ever answers "not found" on a side path such as a token count is unknown. This check never called the real gateway, the real home folder or the running helper.

Searched for a recorded reply of that kind (a token-count request together with "not_found" or 404, within 300 characters on one line), with no match:

- `.dev/archive/` (it holds the captured gateway runs under `.dev/archive/worktree-reports-20261126/issue-597/.dev/issues/597/captured-run/`, where `count_tokens` appears in many files, none with a "not found" answer)
- `.dev/issues/392/`
- `.dev/research/`
- `tests/` (the only token-count answers are the made-up ones: `tests/skills/api_error_fake_worker.py:144` always answers 200, and the new part 05 tests in `tests/unit/test_ccsession_tiers.py` script the 404 themselves)
- `docs/`
- `src/`

Not searched: the running helper's own log in the real home folder, because the brief keeps the check away from the real home.
