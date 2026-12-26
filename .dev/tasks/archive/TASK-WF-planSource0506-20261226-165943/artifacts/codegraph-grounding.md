# Code grounding of the plan TASK-WF-planSource0506-20261226-165943

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; 7064 files)
- checked_at: 2026-12-26T17:00:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- access: the codegraph status tool and `codegraph_node`; the experiment folder's files were also read in full with the Read tool
- tokens: none

## Resolved symbols

All in `.dev/eval-workspaces/exp-finding-followups/`. Line numbers were read on 2026-12-26 at commit 656bc3a01.

| Symbol | Where | Used by this plan for |
|---|---|---|
| `schema.make_row`, `RATING_FIELDS`, `USAGE_FIELDS`, `DRAFT_FIELDS`, `ANSWER_FIELDS` | `schema.py:5-55` | every new row |
| `issues.quote_ok(quote, issue)` | `issues.py:107-112` | every quote check |
| `issues.shortlist(finding, issues)` | `issues.py:91-104` | the issue shortlist of a reader item |
| `answer.data_block(label, text)` | `answer.py:23-25` | every outside text in a reader packet |
| `answer.code_window(repo, pool, path, lines)` | `answer.py:59-68` | today's code around an item |
| `answer._in_pool_file(repo, pool, item)` | `answer.py:167-170` | a reader quote against a named file at the pool commit |
| `answer._file(repo, commit, path)` | `answer.py:28-35` | the text of an item's cited file at the pool commit |
| `drafts.join(rows, findings)` | `drafts.py:93-112` | sets `group_id` on each row; a group's id is its first source (`drafts.py:103-107`) |
| `drafts.recorded_count(rows)` | `drafts.py:115-117` | the recorded-findings number of the result |
| `drafts.draft_fields` | `drafts.py:120-130` | the shape of title, problem and consequence that non-draft items copy |
| `drafts.write_drafts`, `drafts.run_scan`, `drafts._key`, `drafts.serious_words` | `drafts.py:149-185`, `143-146`, `35-39`, `25-27` | draft rows, the scan of a file, the id order, the word list |
| `redact` | `src/superclaude/cli/evidence/secrets.py`, imported at `drafts.py:17` | every text written outside `local/` |
| `notes.SEED`, `notes.POOL_COMMIT`, `notes.STAGE_SIZE` | `notes.py:16-20` | the values `pass-rule.json` repeats |
| `cases.json` | keys `packages` (each with `package`, `role` of `stage1`, `stage2` or `pilot`, `kept`, `not_assessed`, `unparsed`), `seed`, `pool_commit`, `removed_by_floor`, `age_groups`, `stage_grade_counts`, `unparsed_all` | the denominators and the printed counts |
| `pass-rule.json` | one key today, `serious_words` | extended by Task 3 |
| Test helpers `git`, `save`, `T0` | `test_notes.py:167-200` | made-up repositories in the new tests |

Session record layout, read from two real records of this worktree's session (folder `subagents/` of the session, files `agent-aimpl03-t7-rev-1-1-e2354cc1abe743c0.jsonl`, served by `claude-sonnet-5-6`, and `agent-arefl03-r2-595c93e3b7d2ac4e.jsonl`, served by `gpt-6.1-sol`). Only key names and counts were printed, no text.

- One JSON object per line. Line types seen: `user`, `assistant`, `attachment`, `api-request`, `api-request-shape`, `api-request-blob`.
- An `assistant` line holds `timestamp` (for example `2026-12-26T13:11:31.699Z`), `requestedModel` (a gateway name such as `claude-gw-tier1b[1m]`, not a model name) and `message` with `id`, `model` (the served model), `stop_reason`, `usage` and `content`.
- `message.usage` holds `input_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens` and `output_tokens` among other keys.
- `message.content` is a list with one block per line: `thinking`, `text` or `tool_use`. One message id is spread over several lines (13 ids on 35 lines in the first record, up to 5 lines per id; 9 ids on 32 lines in the second, up to 10 lines per id), and every line of one id carried the same usage numbers in both records.
- A `tool_use` block holds `name` and `input`. `Read` has `input.file_path`; `Grep` has `input.pattern` and `input.path`; `Glob` has `input.pattern` and `input.path`.
- `api-request-blob` lines repeat `tool_use` blocks under their own `message` key, so only `assistant` lines may be read for tool calls.
- The last `assistant` line of both records holds one `text` block and `stop_reason` `end_turn`.
- No record served by Grok 4.7 exists in this session. The helper file `decide-seat-grok-4-7.md` names the model `claude-gw-grok-4.7`; the helper `decide-seat-gpt-6-1-sol.md` names `claude-gw-gpt-6.1-sol` and is served as `gpt-6.1-sol`. The served name `grok-4.7` is therefore a reading, not a measurement.

## Dependents

- `pass-rule.json` is read by `drafts.serious_words` (`drafts.py:25-27`), called at `test_drafts.py:10`. Task 3 keeps the key `serious_words` and its 25 words, so both keep working.
- `answer.py` and `drafts.py` are imported by their own test files only. No task of the plan edits `schema.py`, `notes.py`, `issues.py`, `answer.py` or `drafts.py`, so no caller changes.
- The new files `collect.py`, `readers.py` and `score.py` have no callers yet; part 07 adds the step scripts that call them.

## Pre-check

Run on 2026-12-26 at 17:15 UTC, read-only, with `codegraph_node` (file outlines of `drafts.py`, `answer.py` and `issues.py`), Grep and Read. No new readiness check.

- Files the tasks name as existing: 13 of 13 exist (`schema.py`, `notes.py`, `issues.py`, `answer.py`, `drafts.py`, `prompts/answer.md`, `pass-rule.json`, `cases.json`, `test_notes.py`, the two sub-issue files 05 and 06, `merged-requirements.md`, `design-spec.md`).
- Files the tasks create: 7 of 7 are absent today (`collect.py`, `test_collect.py`, `prompts/reader.md`, `readers.py`, `test_readers.py`, `score.py`, `test_score.py`).
- Symbols the tasks name: 19 of 19 resolve at the lines the plan gives (`issues.quote_ok` 107, `issues.shortlist` 91, `answer.data_block` 23, `answer.code_window` 59, `answer._in_pool_file` 167, `drafts.serious_words` 25, `drafts._key` 35, `drafts.join` 93, `drafts.recorded_count` 115, `drafts.py:128-129`, `drafts.run_scan` 143, `drafts.write_drafts` 149-158, the `redact` import at `drafts.py:17`, `schema.make_row` 43, `schema.USAGE_FIELDS` 27, `schema.FIELDS` 33, `notes.SEED` 17, and the test helpers `git` 167 and `save` 182 of `test_notes.py`).
- Dependents: the one changed file, `pass-rule.json`, has one reader, `drafts.serious_words`; no dependent of a touched symbol is missing from the tasks.
- Notes for the builder, none of them a change to the plan: `answer._in_pool_file(repo, pool, item)` takes a dictionary with the keys `quote_path` and `quote`, so Task 5 passes the reader's path and quote under those two names. The `seed` of `cases.json` is the text `"1674"`, as is `notes.SEED`, so the `seed` of `pass-rule.json` must be that text for the equality check of Task 3 to pass. `cases.json` holds 15 `stage1`, 15 `stage2` and 3 `pilot` packages.
- Count: 39 of 39 named files and symbols confirmed, 0 missing, 0 unnamed dependents.
