---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-exploreRecorderG-20261227-070122
version: "1"
priority: High
created_date: "2026-12-27"
---

# Explore why the recorder's token sums differ from the client's running total

Source: ./source.md

Goal: three saved sessions compared per token kind, the cause of each gap named with numbers behind it, and one proposed pass rule sent to the coordinator before any freeze.

## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/` or `.claude/`.
- Saved session files are read where they are. Keep no message text and no command text; write only field names, record type names, model names, ids, numbers and timestamps. Copy no session file into the repository.
- The counting rules of `expcost/sessions.py` and `expcost/record.py` are not changed. A counting fault found here is reported as a cause, with the change it would need, and is not made.
- No eligibility walk over packages, no choice of the 12, no freeze and no verdict. No pass rule takes effect in this plan.
- The proposed rule follows from named causes. A gap with no named cause is reported as unexplained with its size, and no tolerance is widened to cover it.
- No paid model call, except the one resume call of Task 2 and only when the coordinator has said so in a message.

## Phase 1: Comparison

## Task 1: Add a command that compares a session's reply sums with its running total

New module `.dev/eval-workspaces/exp-cost-recording/expcost/explore.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_explore.py`, built from `tests/builders.py`. It reuses `sessions.replies`, `sessions.merge_replies`, `sessions.running_totals`, `sessions.records`, `sessions.helper_files` and `record._by_requested`. The run is `python -m expcost.explore <session file> [<session file> ...]`, started through `uv run`. The tests are written first and shown failing.

For each session it prints one JSON object: the session id; the number of running totals and the line of the last one; per model and per token kind (`tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`) the client's total, the main file's sum, the main plus helper files' sum, and the difference of each from the total; and these facts, as counts and sums per model and token kind: replies whose last line is after the last running total; helper files and their sums; reply ids found in more than one file; lines skipped because their model is `<synthetic>`; models present only in the total; models present only in the replies; times one running total is lower than the one before.

Acceptance criteria:
- A test with a made-up session whose sums equal its total gets a difference of 0 for every model and token kind.
- One test per fact: a reply after the last total, a helper file, a reply id in two files, a synthetic line, a model only in the total, a model only in the replies, a falling total. Each fails before the module exists.
- A session with no running total prints its id and a count of 0 totals, and no differences.
- A test checks that no text of a made-up message or command appears in the output.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t1-tests.md`), and `./artifacts/t1-red.md` shows the new tests failing before the module.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/survey.py:26

## Phase 2: Exploration and rule

## Task 2: Compare three sessions outside the 12 and name the cause of each gap

Depends on: Task 1

Choose three sessions by a fixed rule, newest first from `survey.session_paths`: the session has at least one running total; no call in it or its helper files writes any `progress.md`, finished package or not (`sessions.tool_calls` gives no `record_path`) (F2), so it can never be part of one of the 12; it is not the running session. Helper files that `survey.session_paths` returns are filtered out (F6). Skip any session in whose file any recorded `cwd` equals, contains or lies under the `/proc/<pid>/cwd` of a process named `claude` (R1:F7), and any session file written in the last hour (F6). At least one of the three has helper files. Run the command of Task 1 on the three and write `./artifacts/exploration.md`: the three session ids with the sha256 of each main file at the time of reading, the rule that chose them, one table per session of differences per token kind, and for every difference that is not 0 either a named cause or the word unexplained with its size. A cause is named only when a count the command printed, or a further read-only count made from the same files, accounts for the difference; state how much of the difference it accounts for.

Resume check: when the coordinator has said to make the call, check both skips again right before the resume, resume once one of the three that still passes them, with tools off, by `claude -p --resume <session id> --tools "" --strict-mcp-config --disable-slash-commands "Reply with the single word ok and do nothing else."` run in the first `cwd` recorded in that session's file (F6, R1:F7), run the command again on it, and record whether the new running total is at least the old one in every model and token kind, and how the difference changed. Without that word, record the check as not run.

Acceptance criteria:
- `./artifacts/exploration.md` names three sessions that each meet the rule, and at least one with helper files. None is a helper file, and none was skipped by the running-process or last-hour check (F6).
- Every non-zero difference has a named cause with the number it accounts for, or is marked unexplained with its size; the parts add up to the difference.
- The resume check is recorded as run, with the totals before and after, or as not run with the reason. A run check states that both skips passed again right before it and that the stated command, with tools off, made it (F6).
- The file holds no message text and no command text, and is under 1000 lines.

## Task 3: Propose one pass rule with the gap per token kind

Depends on: Task 2

Add to `./artifacts/exploration.md` a section `## Proposed rule`: one rule, stated so that a scorer could apply it without judgement, saying what is compared, for which token kinds, what counts as pass, and how a total of 0 is treated; the observed gap per token kind for the three sessions beside it; which named causes the rule relies on and what it leaves unexplained; and the two questions of the source (the check per token kind, and what is frozen when), each with a recommendation. When a cause shows a counting fault in the recorder, say so and put the fix ahead of the freeze as a separate piece of work.

Acceptance criteria:
- The section holds exactly one proposed rule and a table of observed gap per token kind.
- Every tolerance above 0 in the rule is tied to a named cause in the same file.
- The section says that nothing is frozen and no pass rule is in effect.
- The proposed rule and the gap per token kind are sent to the coordinator before any freeze (F1).
