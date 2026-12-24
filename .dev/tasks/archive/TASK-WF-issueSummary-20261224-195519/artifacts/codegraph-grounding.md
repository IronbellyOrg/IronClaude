# Codegraph grounding

## Run state

- index_state: error
- token: graph:parse_failed (the status answer said "Changes since index: unknown" and listed pending files)
- checked_at: 2026-12-24T19:19:40Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1700
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1700
- access: none (Grep and Read floor)

## Resolved symbols

Read with Grep and Read at integration commit 8fdfc4e95.

| Symbol | Where |
|---|---|
| `_is_human_reply` | src/superclaude/cli/sweep/asks.py:89-98 |
| `_ORCA_ASK`, `_PENDING_RESULT` | src/superclaude/cli/sweep/asks.py:269-275 |
| `_SENT`, `_ORCA_NOTICES`, `_reply_ids` | src/superclaude/cli/sweep/asks.py:357-404 |
| `_bash_answers` | src/superclaude/cli/sweep/asks.py:407-469 |
| `_file_asks` (person replies at line 611) | src/superclaude/cli/sweep/asks.py:592-665 |
| `_dedupe_announcements` (person replies at line 692) | src/superclaude/cli/sweep/asks.py:672-738 |
| `detect_asks`, `is_copy` task-notice exception at 878-884 | src/superclaude/cli/sweep/asks.py:839-897 |
| `_all_asks` | src/superclaude/cli/asks/decision_ingest.py:808-825 |
| `_repeats_pending` (person reply check at line 913) | src/superclaude/cli/asks/decision_ingest.py:891-923 |
| `_settled_by` | src/superclaude/cli/asks/decision_ingest.py:926-949 |

Record shapes seen in local transcripts (local read-only scan, not copied here): a background job's start result names its output file; its completion notice is a user record starting `<task-notification>` that holds `<tool-use-id>`, `<output-file>` and `<status>`; a Read of that file is line-numbered and holds `{"_keepalive":...}` lines, the job's output and an `[exited with code 0]` trailer; an answered `ask --resume` result is the answer text itself; an unanswered `--json` one is an error result with `"answer": null` and `"timedOut": true`.

## Dependents

| Symbol | Dependents |
|---|---|
| `_bash_answers` | `_dispatch_all` (sweep/asks.py:480), `_settled_by` (decision_ingest.py:929) |
| `_dedupe_announcements` | `detect_asks` (sweep/asks.py:893); reference-loop test tests/sweep/test_asks.py:2048 |
| `detect_asks` | sweep/probes.py:1110, `_all_asks` (decision_ingest.py:825) |
| `_all_asks` | `ForwardReader._one` (decision_ingest.py:1151) |
| `ForwardReader` | src/superclaude/cli/asks/module.py:306 |
| `_is_human_reply` (not changed) | decision_commands.py:848 and 1042, decision_ingest.py, sweep/asks.py |

## Pre-check

5 tasks: every named file exists, every named symbol resolved by Read; `_file_asks` has one caller, `detect_asks` (sweep/asks.py:891); dependents no task names: 0.

Added at the repair: a whole Read of a finished job's output ends `[exited with code 0]` and then one empty numbered line; a command that printed nothing is recorded as `(Bash completed with no output)`; a local scan found 66 asks that returned an answer and 46 later check results with a reply, with no answer delivered twice.
