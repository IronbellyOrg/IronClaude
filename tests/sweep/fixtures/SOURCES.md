# Captured Orca fixtures: sources and sanitize rules

All files here were copied from the step 1.0a read-only capture (item 7.16) and then sanitized. Source of record: `.dev/tasks/to-do/TASK-RF-sweep-phase1-20261108-072653/artifacts/readonly-probe.md` (capture date 2026-11-11, Orca `1.4.245-aidev02.9cfecdd30b2a`, Run `run_a4723d345399`). The section numbers below are that file's `## N.` headings. Hand-made fixtures carry `synthetic` in the file name, except `captured-worker-list-concise.json` (shaped by hand, see its row); the only ones are the three transcripts `synthetic-ask-c1-marker.jsonl`, `synthetic-ask-c2-selection.jsonl` and `synthetic-ask-c3-grey.jsonl` of issue 980, listed in the second table below.

## Sanitize rules applied (every file)

1. Home paths: the capture machine's home directory prefix is replaced by `/home/user`.
2. User names: the capture machine's account name, as a whole word, is replaced by `user`.
3. Session ids, pane keys, terminal handles and every other UUID (worktree, instance, runtime and request ids included): each distinct UUID is replaced by a stable fake UUID of the same shape, `00000000-0000-4000-8000-<12 digits>`, numbered in first-seen order across all files of this folder. The same real UUID gets the same fake value in every file, so the joins hold: a `captured-worker-show-<n>.json` `dispatch.assigneePaneKey` (`<tabId>:<leafId>`) matches the `file_name` of its `captured-tab-map-<n>.json` entry (`<tabId>+<leafId>`), and `dispatch.assigneeHandle` (`term_<uuid>`) matches the third item of that entry's `lines`. Checked for all 5 workers.
4. Orca Run, Dispatch, Task, message and resource ids (`run_...`, `ctx_...`, `task_...`, `msg_...`, `wtr_...`) are kept as captured: they carry no personal data and the id regexes in the design are written from their shape.
5. Free text that could carry other sessions' conversation or task wording is replaced by the string `<text removed>` (the value stays a string; a dict or list value becomes `{}` or `[]`): the keys `spec`, `prompt`, `lastAssistantMessage`, `toolInput`, `taskTitle`, `comment`, and `preview` (except in the `worker-show` files, where the 266-300 character terminal preview is a short startup banner and is kept after rules 1 to 3). In `captured-task-list.json` the `result` value is a JSON string; its inner string values longer than 80 characters are replaced the same way and its keys are kept.
6. Field names and value types are unchanged everywhere. Two arrays are cut and one count follows the cut: `worktrees[]` in `captured-worktree-ps.json` and `captured-worktree-list.json` keeps only 3 and 2 entries (this worktree first, then other worktrees under the capture machine's workspaces folder), and `result.totalCount` is set to the kept count. The captured `totalCount` was 28 and `truncated` false.

## Files

| File | readonly-probe section | Template (command as issued) | Exit | Rules beyond 1 to 3 |
|---|---|---|---|---|
| `captured-run-current.json` | 1 (capture item 1) | `orca-ide orchestration run-current` | 0 | The captured stdout is plain text, not JSON (the no-binding shape: one sentence), so it is wrapped: `{command, exit_code, stdout_format, stdout}`; `stdout` is the captured text byte for byte. |
| `captured-worker-list.json` | 3 (and 0, the first read of the same call) | `orca-ide orchestration worker-list --run run_a4723d345399 --json` | 0 | None. 5 worker rows. |
| `captured-worker-list-concise.json` | not in the step 1.0a probe | `orca orchestration worker-list --run <run> --json` | n/a | Shaped by hand from issue 1614 fact F2 (concise rows: top-level `workspace` string, no `resource`, no `projection`), not captured live: the launch-level guard blocked Orca calls in the worker session. Replace it with a real sanitized capture. Fake ids numbered 62 to 67. |
| `captured-worker-show-1.json` | 4 | `orca-ide orchestration worker-show --dispatch ctx_4e3237d227c3 --json` | 0 | Rule 5 except `terminal.preview` kept. |
| `captured-worker-show-2.json` | 4 | `orca-ide orchestration worker-show --dispatch ctx_6a0e3e3baaee --json` | 0 | Same. |
| `captured-worker-show-3.json` | 4 | `orca-ide orchestration worker-show --dispatch ctx_7c86fffa9716 --json` | 0 | Same. |
| `captured-worker-show-4.json` | 4 | `orca-ide orchestration worker-show --dispatch ctx_9a3728b21883 --json` | 0 | Same. |
| `captured-worker-show-5.json` | 4 | `orca-ide orchestration worker-show --dispatch ctx_dad78c5c1332 --json` | 0 | Same. |
| `captured-worker-show-running.json` | not in the step 1.0a probe | `orca-ide orchestration worker-show --dispatch ctx_6c922cf310da --json` (second Q24 read-only capture, 2026-11-16; a worker that was running: `dispatch.status` `dispatched`, `projection.outcome` `in_progress`, `projection.liveness.verdict` `live`, `agentWait` null on both `terminal` and `observation`) | 0 | Rules 1 to 3 and 5 (the `title` and `preview` text was already omitted in the source capture and reads `<text removed>`); the 7 UUIDs are numbered 55 to 61, after the highest number used above. Only a null `agentWait` was seen; a non-null value was never captured (UNVERIFIED). |
| `live-worker-show-concise.json` | not in the step 1.0a probe | `orca-ide orchestration worker-show --dispatch ctx_ba5b603a7377 --json` (live capture of 2026-12-23 on Orca `1.4.295-aidev02.0e2feed56eb0`, kept in `.dev/issues/1599/live/worker-show-1099.json`; the concise reply: `result.{dispatchId, taskId, runId, state, stage, liveness, activity, lastActivity, terminal, terminalState, workspace}`, with `liveness` a string and `workspace` as `<id>::<path>`) | 0 | A byte copy of the capture. Not sanitized by rules 1 to 3: it keeps the capture machine's worktree path and UUIDs; read for secrets on 2026-12-23, none (ids, a path, state words). |
| `live-worker-show-full.json` | not in the step 1.0a probe | `orca-ide orchestration worker-show --dispatch ctx_ba5b603a7377 --json --full` (the same Dispatch, from `.dev/issues/1599/live/worker-show-1099-full.json`; the nested shape with `dispatch`, `worker`, `projection`, `terminal` and `observation`) | 0 | Only `result.terminal.preview` is replaced by `preview removed`; every other byte equals the capture. Same note on paths, UUIDs and the secret read as the concise show row. |
| `live-worker-list-concise.json` | not in the step 1.0a probe | `orca-ide orchestration worker-list --run run_194a4f5c4a71 --json` (live capture of 2026-12-23, `.dev/issues/1599/live/worker-list.json`; 100 rows of 128 Dispatches) | 0 | Cut to 3 rows (`ctx_ba5b603a7377`, then the first two other rows in file order); `ok`, `result.scope`, `result.warnings` and `result.nextCursor` are as captured. The real concise reply has no `result.page` object, which the hand-shaped `captured-worker-list-concise.json` has; both files are kept, because two tests read the hand-shaped one. Same note on paths, UUIDs and the secret read as the concise show row. |
| `captured-task-list-ready.json` | 5 | `orca-ide orchestration task-list --ready --run run_a4723d345399 --json` | 0 | None. Empty `tasks` list. |
| `captured-task-list.json` | 5 | `orca-ide orchestration task-list --run run_a4723d345399 --json` | 0 | Rule 5 (`spec` and long `result` text removed). 5 tasks. |
| `captured-worktree-ps.json` | 6 | `orca-ide worktree ps --json` | 0 | Rules 5 and 6 (3 of 28 worktrees kept). |
| `captured-worktree-list.json` | 7 | `orca-ide worktree list --json` | 0 | Rules 5 and 6 (2 of 28 worktrees kept). |
| `captured-worktree-current.json` | 7 | `orca-ide worktree current --json` | 0 | Rule 5. |
| `captured-worker-list-unknown-run.json` | 8 | `orca-ide orchestration worker-list --run run_000000000000 --json` | 0 | None. Empty list, not an error. |
| `captured-task-list-unknown-run.json` | 8 | `orca-ide orchestration task-list --run run_000000000000 --json` | 1 | None. Error body `run_not_found`; this read is Deviation D1 in the probe file. |
| `captured-tab-map-1.json` | 13 | file read inside `~/.local/state/ccsession/orca-tabs/` (worker `ctx_4e3237d227c3`, file `00000000-0000-4000-8000-000000000015+00000000-0000-4000-8000-000000000016`) | n/a | The captured file is plain text (3 lines: session id, launch folder, Orca terminal handle), not JSON, so it is wrapped: `{source, file_format, file_name, lines}`; `file_name` is the fake pane key with `+`, `lines` are the 3 lines. |
| `captured-tab-map-2.json` | 13 | same folder (worker `ctx_6a0e3e3baaee`, file `00000000-0000-4000-8000-000000000019+00000000-0000-4000-8000-000000000020`) | n/a | Same wrapper. |
| `captured-tab-map-3.json` | 13 | same folder (worker `ctx_7c86fffa9716`, file `00000000-0000-4000-8000-000000000023+00000000-0000-4000-8000-000000000024`) | n/a | Same wrapper. |
| `captured-tab-map-4.json` | 13 | same folder (worker `ctx_9a3728b21883`, file `00000000-0000-4000-8000-000000000027+00000000-0000-4000-8000-000000000028`) | n/a | Same wrapper. |
| `captured-tab-map-5.json` | 13 | same folder (worker `ctx_dad78c5c1332`, file `00000000-0000-4000-8000-000000000031+00000000-0000-4000-8000-000000000032`) | n/a | Same wrapper. |

## Live rows of 2026-12-23 (`live-20261223/`, issue 1599)

| File | Source | Holds | Rules |
|---|---|---|---|
| `worker-shows.json` | `orca orchestration worker-show --dispatch <id> --json --full` for the ten Dispatches whose sessions were writing at the sweep of 2026-12-23T05:32:38Z, captured by the coordinator at about 06:43Z | only the fields `parse_worker_show` reads | rules 1 to 3 (fake UUIDs from number 200). The replies are later than the sweep, so `liveness.verdict`, `outcome` and `dispatch.status` hold the values of that sweep's report, `agentWait` is null and the one then-unsettled Dispatch has no close time |
| `record-times.json` | the transcripts of those ten sessions and of two sessions with no Orca row (the coordinator's own and one whose pane had moved on) | times only, in seconds relative to the sweep's `observed_at`; no record text | session ids are fake UUIDs |

## Notes

- Items 1 and 13 of the capture are plain text, not JSON. Each is stored as a small JSON wrapper that holds the captured text unchanged, so every fixture here is a `captured-*.json` file (21 files, one of them hand-shaped) and the folder also holds `ask-format-coverage.jsonl`, the synthetic transcripts below and this file. A first version stored them as `.txt` and plain tab-map files; the item 7.20 check on this folder allows only `captured-*.json` and `SOURCES.md`, so they were converted (logged in `### Phase 7 Findings`).
- All five workers in the step 1.0a capture (`captured-worker-show-1.json` to `-5.json`) had exited (`liveness.verdict` `exited`, `dispatch.status` `completed`). Only `captured-worker-show-running.json` shows a live worker. No fixture shows a `failed` or `circuit_broken` row, a bound `run-current`, a second `worker-list` page or the Orca-unavailable shape; those stay UNVERIFIED (`phase-outputs/discovery/1.0a-facts.md`).
- `captured-worktree-current.json` and `captured-worktree-list.json` are kept as capture evidence (only a load test in `test_captured_fixtures.py` reads them). Their project id is the value from before the override, and the audit of issue 1772 reserves their deletion for the owner.
- The sanitized UUID numbering is stable only for the file set above; regenerating from a new capture renumbers them.

## Synthetic transcripts for terminal asks (issue 980, Task 8)

These three files are hand-built, not captured from a real transcript. Only the record shape comes from real transcripts: the record types (`permission-mode`, `user`, `assistant`, `api-request-blob`, `attachment`, `last-prompt`), the keys (`uuid`, `parentUuid`, `sessionId`, `timestamp`, `message.content` blocks, `stop_reason`) and the `AskUserQuestion` input shape (`questions[].question`, `header`, `multiSelect`, `options[].label`, `description`) were read, keys only, from the real transcripts named in `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/enrichment/transcript-evidence.md` (read 2026-12-02). Every text, id and timestamp below is invented; no real conversation content was copied.

| File | Case | Origin | What it holds |
|---|---|---|---|
| `synthetic-ask-c1-marker.jsonl` | C1: no Dispatch, plain ask | hand-built | A person prompt, then an assistant text that ends in a `DECISION NEEDED:` line with two option lines; no later record. |
| `synthetic-ask-c2-selection.jsonl` | C2: pending interactive selection | hand-built | An `AskUserQuestion` tool use "Push merge?" with options Yes, No, chat, an `api-request-blob` copy of it (no uuid) and an attachment record; no tool result. |
| `synthetic-ask-c3-grey.jsonl` | C3: grey suggestion only | hand-built | An assistant text ending in a plain statement that holds the phrase "merge the pull request", and a `last-prompt` record with the same phrase; no marker, no tool use. |
