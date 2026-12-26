# Code grounding of the plan TASK-WF-planSource0506-20261226-182451

This package replaces `TASK-WF-planSource0506-20261226-165943` in the same workflow run (regenerate route after the first review). The run's one readiness check is the one recorded below; no second check was run.

## Run state

- index_state: fresh at the run's one check (0 added, 0 modified, 0 removed since the index; 7064 files)
- checked_at: 2026-12-26T17:00:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- access: for this package Grep and Read only (the permanent floor)
- tokens: graph:stale. Reason: the coordinator fast-forwarded the checkout from 656bc3a01 to eb9e8aec5 at 17:56 UTC, after the check, so the index may lag the files. The 15 incoming commits change no file under `.dev/eval-workspaces/exp-finding-followups/`; every line number below was read again from the files on disk at eb9e8aec5.

## Resolved symbols

All in `.dev/eval-workspaces/exp-finding-followups/`. Read with the Read tool and Grep on 2026-12-26 at commit eb9e8aec5.

| Symbol | Where | Used by this plan for |
|---|---|---|
| `schema.make_row`, `RATING_FIELDS`, `USAGE_FIELDS`, `DRAFT_FIELDS`, `ANSWER_FIELDS`, `FIELDS` | `schema.py:6-55` (`RATING_FIELDS` 21, `USAGE_FIELDS` 27, `FIELDS` 33, `make_row` 43) | every new row; the rating row has no field for a check's path |
| `issues.quote_ok(quote, issue)` | `issues.py:107-112` | every quote check; it reads the issue's title and body only (`issues._text`, `issues.py:72-73`) |
| `issues.write_snapshot` | `issues.py:51-65` | the three top lines of an issue file (`# number: title`, `state:`, `url:`) are written at `issues.py:59` and are not part of the quote text |
| `issues.shortlist(finding, issues)` | `issues.py:91-104` | the issue shortlist of a reader item: at most 5 entries, body cut to 500 characters |
| `answer.data_block(label, text)` | `answer.py:23-25` | every outside text in a reader packet; each data line starts with `| ` |
| `answer.code_window(repo, pool, path, lines)` | `answer.py:59-68` | today's code around an item; each line carries its line number |
| `answer._in_pool_file(repo, pool, item)` | `answer.py:167-170` | a reader quote against a named file at the pool commit; takes `quote_path` and `quote`; never accepts an empty path, a path that starts with `/` or one that holds `..` |
| `answer._file(repo, commit, path)` | `answer.py:28-35` | `None` for an empty path, a path that is no file at the commit, or a file that is not UTF-8 text |
| `answer._quoted` | `answer.py:121-123` | the quote rule against any text |
| `answer.check_reply` | `answer.py:173-216` | writes one answer row per finding, also when there is no reply (`unanswered`, line 194) |
| `drafts.apply_serious` | `drafts.py:46-56` | raises a row to `needs a decision` and leaves its `issue_number` (line 55) |
| `drafts.join(rows, findings)` | `drafts.py:93-112` | sets `group_id` on each row; a group's id is its first source (`drafts.py:103-107`) |
| `drafts.recorded_count(rows)` | `drafts.py:115-117` | counts `put off` rows that hold an issue number |
| `drafts.draft_fields` | `drafts.py:120-130` | the shape of title, problem and consequence (lines 128-129); the `quote` field reads `quoted from ...:` or `see ...` (line 126) |
| `drafts.write_drafts`, `drafts.run_scan`, `drafts._key`, `drafts.serious_words` | `drafts.py:149-185`, `143-146`, `35-39`, `25-27` | draft rows, the scan of a file, the id order, the word list |
| `redact` | `src/superclaude/cli/evidence/secrets.py`, imported at `drafts.py:17` | every text a script of this plan writes |
| `prompts/answer.md` | lines 7 to 9, 28 to 30, 38 and 43 | the wording of the reading rules, the quote rules and "one JSON object and nothing else" that the reader prompt repeats |
| `notes.SEED`, `notes.POOL_COMMIT`, `notes.STAGE_SIZE` | `notes.py:16-20` | the values `pass-rule.json` repeats |
| `cases.json` | keys `packages` (each with `package`, `role` of `stage1`, `stage2` or `pilot`, `kept`, `not_assessed`, `skipped` with `dispute` and `superseded`, `unparsed`), `seed`, `pool_commit`, `removed_by_floor`, `age_groups`, `stage_grade_counts`, `line_check`, `unparsed_all` | the denominators and the printed counts |
| `pass-rule.json` | one key today, `serious_words` (7 lines) | extended by Task 3 |
| Test helpers `T0`, `git`, `save` | `test_notes.py:163`, `167`, `182` | made-up repositories in the new tests |

Session record layout, read for the first package from two real records of this worktree's session (folder `subagents/` of the session, files `agent-aimpl03-t7-rev-1-1-e2354cc1abe743c0.jsonl`, served by `claude-sonnet-5-6`, and `agent-arefl03-r2-595c93e3b7d2ac4e.jsonl`, served by `gpt-6.1-sol`). Only key names and counts were printed, no text.

- One JSON object per line. Line types seen: `user`, `assistant`, `attachment`, `api-request`, `api-request-shape`, `api-request-blob`.
- An `assistant` line holds `timestamp` (for example `2026-12-26T13:11:31.699Z`), `requestedModel` (a gateway name, not a model name) and `message` with `id`, `model` (the served model), `stop_reason`, `usage` and `content`.
- `message.usage` holds `input_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens` and `output_tokens` among other keys.
- `message.content` is a list with one block per line: `thinking`, `text` or `tool_use`. One message id is spread over several lines, and every line of one id carried the same usage numbers in both records.
- A `tool_use` block holds `name` and `input`. `Read` has `input.file_path`; `Grep` has `input.pattern` (the search text) and `input.path`; `Glob` has `input.pattern` and `input.path`.
- New for this package: a `Grep` call carries its file filter in `input.glob`. A search of the session's `subagents/` folder for a `Grep` block whose input holds the key `glob` found 273 such blocks in 71 records (counted, no text printed).
- `api-request-blob` lines repeat `tool_use` blocks under their own `message` key, so only `assistant` lines may be read for tool calls.
- No record served by Grok 4.7 exists in this session. The served name `grok-4.7` is a reading, not a measurement.

## Dependents

- `pass-rule.json` is read by `drafts.serious_words` (`drafts.py:25-27`), called at `test_drafts.py:10`. Task 3 keeps the key `serious_words` and its 25 words, so both keep working.
- `answer.py` and `drafts.py` are imported by their own test files only. No task of the plan edits `schema.py`, `notes.py`, `issues.py`, `answer.py` or `drafts.py`, so no caller changes.
- The new files `collect.py`, `readers.py` and `score.py` have no callers yet; part 07 adds the step scripts that call them.

## Pre-check

Run on 2026-12-26 at 18:32 UTC, read-only, with Grep, Read and a file listing (token graph:stale, see Run state). No new readiness check.

- Files the tasks name as existing: 13 of 13 exist (`schema.py`, `notes.py`, `issues.py`, `answer.py`, `drafts.py`, `prompts/answer.md`, `pass-rule.json`, `cases.json`, `test_notes.py`, the two sub-issue files 05 and 06, `merged-requirements.md`, `design-spec.md`).
- Files the tasks create: 7 of 7 are absent today (`collect.py`, `test_collect.py`, `prompts/reader.md`, `readers.py`, `test_readers.py`, `score.py`, `test_score.py`).
- Symbols and lines the tasks name: 20 of 20 hold on disk (`issues.quote_ok` 107, `issues.shortlist` 91, `answer.data_block` 23, `answer.code_window` 59, `answer._in_pool_file` 167, `drafts.serious_words` 25, `drafts._key` 35, `drafts.join` 93, `drafts.recorded_count` 115, `drafts.py:126`, `drafts.py:128-129`, `drafts.run_scan` 143, `drafts.write_drafts` 149-158, the `redact` import at `drafts.py:17`, `schema.make_row` 43, `schema.USAGE_FIELDS` 27, `schema.FIELDS` 33, `notes.SEED` 17, and the test helpers `git` 167 and `save` 182 of `test_notes.py`).
- Requirement lines the plan cites: 9 of 9 hold what the plan says (merged requirements lines 117, 118, 129, 130, 137, 148, 430, 438 and 450).
- Dependents: the one changed file, `pass-rule.json`, has one reader, `drafts.serious_words`; no dependent of a touched symbol is missing from the tasks.
- Notes for the builder, none of them a change to the plan: `answer._in_pool_file(repo, pool, item)` takes a dictionary with the keys `quote_path` and `quote`, so Task 5 passes a reader's path and quote under those two names. The `seed` of `cases.json` is the text `"1674"`, as is `notes.SEED`. `cases.json` holds 15 `stage1`, 15 `stage2` and 3 `pilot` packages. The repository has no top-level folder `issues/`, so a check reply that names an issue file of the export never passes the quote test.
- Count: 49 of 49 named files, symbols and cited lines confirmed, 0 missing, 0 unnamed dependents.
