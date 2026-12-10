# Codebase context: observer real-traffic validation

Source: one `mcp__litellm__augment_code-augment_code_search` query on `IronbellyOrg/IronClaude` branch `integration` (quality_tier: primary), plus the deep analysis already on disk at `.dev/issues/1172/analysis/analyze-observe.md` (read, not repeated here).

## How the observer can be driven for evidence

- `superclaude observe` options (`src/superclaude/cli/observe/commands.py:505-561`): `--once`, `--width`, `--ascii`, `--fixture`, `--run`, `--snapshot`, `--questions`, `--sweep-dir`, `--sweep-max-age`. `--questions` needs `--run` and a live source.
- Live mode polls every 15 s (`collector.py:41`), each cycle bounded at 15 s, backoff up to 60 s; the questions read is one message call per cycle plus up to 4 worker-list pages (`collector.py:45-47`).
- `snapshot.json` is written atomically after each new cycle in live mode, or once with `--once --snapshot` (prior record `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/Q22/question.md`, citing `observe/export.py:26` and `commands.py`). The question text is shown on screen only and "not written to the record or snapshot" (`commands.py:509-514`), which satisfies the #781 rule for any evidence capture built on the snapshot.
- The interactive loop needs a terminal (`commands.py:402-404`, `NO_TERMINAL_TEXT`, exit 2); an agent without a TTY must use `--once --snapshot` or a PTY.
- The `e` key exports a record (`commands.py:365-371`, `record_path`, `record_text`).

## Question retention facts

- `src/superclaude/cli/observe/questions.py:1-24`: keyed by (Run, `message.id`); nothing is ever closed; a question missing from a later read stays, marked `no longer in source window`; bound 1,000; `WINDOW_ROWS = 100`; `window_full` flags a read that returned exactly 100 rows, which is the only in-product signal of possible loss.
- `adapter.read_questions` (`adapter.py:469-487`): one call, no paging; `consumer_fenced` and `no_active_terminal` get their own codes.

## Workflow context

- `docs/user-guide/orchestrator-mode.md:28-40,103-108`: the person opens `superclaude observe --questions --run <runId>` beside the coordinator; questions are answered through the coordinator, never through the observer; `/sc:sweep` gives the written report.
