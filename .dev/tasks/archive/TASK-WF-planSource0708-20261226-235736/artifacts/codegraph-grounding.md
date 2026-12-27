# Code grounding of the plan for issue 1674, parts 07 and 08

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-26T23:58Z
- worktree_root: the checkout that holds this package
- projectPath: the same checkout
- access: mcp
- Note: the experiment folder `.dev/eval-workspaces/exp-finding-followups/` was read with Grep and Read as well, because every symbol below was confirmed at its line before it is named in a task.

## Resolved symbols

All in `.dev/eval-workspaces/exp-finding-followups/`, read on 2026-12-26 at commit 6903e922f2.

- `notes.py`: `load_findings(repo, commit)` line 165; `build_cases(repo, commit)` line 242; `write_cases(repo, commit, out_path)` line 286.
- `issues.py`: `OUT_DIR` line 13 (`local/issues` in the folder); `GH_ARGS` line 15; `fetch(run)` line 21; `write_snapshot(rows, out_dir)` line 51 (refuses an existing folder, writes `snapshot.json` last); `load_snapshot(out_dir)` line 68; `shortlist(finding, issues)` line 91; `known_match(pairs, issues)` line 121 (needs 5 pairs); `main(out_dir, run)` line 131.
- `answer.py`: `PROMPT` line 17; `check_reply(repo, pool, findings, reply, issue_rows, stage)` line 173 (rows hold reply text unmasked); `build_packet(repo, pool, package, findings, issue_rows, export)` line 219.
- `drafts.py`: `RULE` line 20 (`pass-rule.json`); `serious_words(path)` line 25; `apply_serious(rows, findings, words)` line 46; `join(rows, findings)` line 93; `recorded_count(rows)` line 115; `write_drafts(groups, rows, findings, out_dir, scan)` line 149 (the folder belongs to one call).
- `collect.py`: `read_record(path)` line 19; `leak(calls, export, packet)` line 65; `collect_call(record_path, packet, export, out_dir, call_id, stage, role, model, list_key, id_key, wanted)` line 82 (the record path is an argument; the reply folder must lie below a folder named `local`); `load_reply(reply_path, record_path)` line 115.
- `readers.py`: `PROMPT` line 18; `select(rows, stage, rule)` line 22; `sections(items, rows, findings, draft_rows, issue_rows, repo, pool)` line 59; `packets(sections, export, rule)` line 99; `rating_rows(reply, sections, stage, reader, repo, pool, issue_rows)` line 117; `scan_rows(draft_rows, items, stage)` line 137; `check_packets(ratings, sections, export)` line 144; `check_row(reply, section, item_id, stage, reader, repo, pool)` line 159.
- `score.py`: `outcome(answers, ratings, cases, rule)` line 136; `ScanHit` line 155; `_write(path, text, scan, probe)` line 159 (masked text to a part file, renamed after a clean scan); `write_rows(path, kind, rows, scan)` line 185; `read_rows(path)` line 197; `write_result(out_dir, outcome, answers, ratings, usage, draft_rows, findings, cases, rule, scan)` line 320. On any failure `write_result` removes `result.json`, `result.md` and `drafts-worth-filing.md` from `out_dir` (lines 337 to 344), also when they came from an earlier good call.
- `schema.py`: `make_row(kind, /, **values)` line 43; `FIELDS` holds the field list per row kind.
- `cases.json`: 33 packages in draw order (key `packages`, each with `package`, `kept`, `order`, `role`); packages 31 to 33 are `TASK-WF-fixRound2Source-20261216-235309` (2 findings kept), `TASK-WF-designSpec-20261212-030419` (1) and `TASK-WF-buildI2BRequest-20261215-031052` (20). Stage 1 (packages 1 to 15) keeps 161 findings, stage 2 (16 to 30) keeps 169.
- `pass-rule.json`: `pool_commit` 74166bceb2780e625b227a91e27f94e844af838e, `seed`, `stage_packages` 15, `packet_size` 10, `models` (`claude-sonnet-5-6`, `gpt-6.1-sol`, `grok-4.7`).
- Helper definition files, project copy equal to the installed copy today (compared byte for byte): `decide-seat-claude-sonnet-5-6.md` (model `claude-gw-tier1b`, effort high, tools Read, Grep, Glob), `decide-seat-gpt-6-1-sol.md` (model `claude-gw-gpt-6.1-sol`, effort high), `decide-seat-grok-4-7.md` (model `claude-gw-grok-4.7`, effort high).
- Pool commit against the branch: `git diff --stat <pool commit> HEAD -- . ':!.dev'` lists 287 changed files; the pool commit is an ancestor of the branch.

## Dependents

- `score.write_result`: no caller in code; called by `test_score.py` at lines 460, 655 and 658. The test at line 650 calls it four times with the same folder (`tmp_path`): three calls that fail their scan (line 655), each leaving the folder empty, then a good call (line 658). A rule that refuses a folder that already holds result files keeps that test passing unchanged.
- `score._write`, `score.write_rows`, `score.read_rows`: used inside `score.py` and by `test_score.py`; new callers come from `steps.py`.
- `drafts.write_drafts`: no caller in code besides tests.
- `collect.collect_call`: no caller in code besides tests.
- No file outside the experiment folder imports any of these modules.

## Pre-check

Checked on 2026-12-27 with Grep and Read, no new readiness check.

- Files the tasks name that exist today: `score.py`, `test_score.py`, `collect.py`, `notes.py`, `issues.py`, `answer.py`, `drafts.py`, `readers.py`, `schema.py`, `cases.json`, `pass-rule.json`, `prompts/answer.md`, `prompts/reader.md`, `test_notes.py` (all in the experiment folder), and the three helper definition files.
- Files the tasks create: `freeze.py`, `test_freeze.py`, `steps.py`, `test_steps.py`, `PLAN.md`, `trial.json`, `freeze.json`, `result.md`, `result.json`.
- Symbols the tasks name, each confirmed at its line under "Resolved symbols": 28 of 28, plus `score.incomplete` (line 110) and `score.stop` (line 126).
- Dependents of touched symbols that no task names: none. The only touched existing symbol is `score.write_result`, and Task 3 names its test dependents.
- Not checked here: whether a helper's search tool skips git-ignored folders in a folder without git data, and the layout of a real session record of the two reader helpers; Tasks 7 and 8 measure both.
