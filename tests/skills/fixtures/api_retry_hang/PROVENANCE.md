# Retained API retry hang captures

Written by `tests/skills/api_retry_hang_harness.py` (issue 1264). The detection tests that will parse these logs are added by a later task of that issue; `tests/skills/test_api_retry_hang_harness.py` tests the harness itself and does not read them.

Source: one run of the harness on 25 December 2026, 05:41 to 06:21 UTC, started by the coordinator with
`uv run python tests/skills/api_retry_hang_harness.py --out tests/skills/fixtures/api_retry_hang --claude <the real Claude Code program>`.
It is the second run; it replaced the captures of a first run made the same day with two harness faults.

- CLI: Claude Code 2.1.358, started per scenario with `--bare --ax-screen-reader --session-id <id>` in a pseudo-terminal the harness owns, against a local scripted gateway with a dummy credential and a fresh configuration folder. No model was called; the answers are scripted.
- Three scenarios ran side by side, each with its own gateway and session: `error` (every request gets HTTP 500), `silent` (every request is accepted and never answered) and `slow` (one HTTP 500, then a valid answer sent in small pieces over 20 minutes).
- No first-retry copy exists for any scenario: no session log gained a retry record (`type: system`, `subtype: api_error`).

Files, per hang scenario (`error`, `silent`):

- `<scenario>-1-before.pty`: raw terminal bytes before the request was typed.
- `<scenario>-2-hang.pty`: raw terminal bytes 40 minutes after the request.
- `<scenario>-3-after-escape.pty`: raw terminal bytes after the Escape bytes had settled (one Escape in `error`, whose session was already idle; two in `silent`, 5 seconds apart: the harness of this run sent the second because it waited for a log record that Escape never writes, although the first had already ended the busy state; the harness now decides from the terminal's status line).
- `<scenario>-4-after-resume.pty`: raw terminal bytes after the gateway was switched to `answer` and the resume prompt was typed.
- `<scenario>-session.jsonl`: the session log at the hang mark. This is the log the detection tests parse.
- `<scenario>-after-escape.jsonl`: the session log after the Escape bytes (byte-identical to `<scenario>-session.jsonl` in both scenarios: Escape wrote no record).
- `<scenario>-final.jsonl`: the session log after the resume prompt was answered.
- `<scenario>-result.json`: the harness's measurements.

Files of the `slow` scenario: `slow-1-before.pty`, `slow-2-after-reply.pty` (terminal bytes after the slow answer ended), `slow-session.jsonl` and `slow-result.json`.

`run.json` holds the CLI version, the end time of the run and the three results together.

The terminal files hold every byte since the session started, and later frames erase earlier ones with escape sequences. CLI wording and record kinds differ between versions: these files are evidence of one observed run, not a screen-text classifier. The findings read from them are in the task package of issue 1264, file `artifacts/t1-escape-reaction.md`.
