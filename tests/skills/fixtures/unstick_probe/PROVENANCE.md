# Retained trial captures of the request-loop sender

Written by `tests/skills/api_retry_hang_harness.py --unstick-probe` (issue 1264).

Source: one run of the harness on 27 December 2026, ending 08:47 UTC, started by the coordinator with
`uv run python tests/skills/api_retry_hang_harness.py --unstick-probe --out tests/skills/fixtures/unstick_probe --claude <the real Claude Code program> --report-run <the coordinator's Run id>`.
It is the second run. The first (08:32 UTC) had three harness faults and is not kept here: the slash command typed did not exist, a side request used up the one tool call, and the clearing keys were tried in an order that showed no one sequence for both kinds of request.

- CLI: Claude Code 2.1.358, started per run with `--bare --session-id <id>` (no screen-reader mode) in a terminal tab the harness created and closed, against a local scripted gateway with a dummy credential and a fresh configuration folder. No model was called.
- Seven runs, one after another: `typed`, `queued`, `lines`, `paste`, `slash`, `two-step`, `tool`.
- Home folder paths are written as `~`.

Files:

- `probe-result.json`: the observations, the time of every terminal call, and the times of one Run list and one report send.
- `probe-<run>-<label>.json`: one display read (`probe-typed-show.json` is the terminal's metadata).
- `probe-<run>.jsonl`: the session log at the end of the run.

These are evidence of one observed run on one client version, not a screen-text classifier.
