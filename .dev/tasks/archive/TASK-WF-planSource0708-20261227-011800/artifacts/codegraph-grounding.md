# Code grounding of the rebuilt plan for issue 1674, parts 07 and 08

## Run state

- index_state: fresh at the one readiness check of this workflow run (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-26T23:58Z (the check of the first plan of this run; not repeated for the rebuilt plan, by the rule of one check per run)
- worktree_root: the checkout that holds this package
- projectPath: the same checkout
- access: mcp for the first plan; the rebuilt plan was grounded with Grep and Read only (the floor), because no code changed since the check (commit 6903e922f2, nothing committed or staged after it)
- The full list of resolved symbols of the first plan is in the archived package `TASK-WF-planSource0708-20261226-235736`, file `artifacts/codegraph-grounding.md`. It still holds; that archived folder must stay where it is.

## Resolved symbols

Added for the rebuilt plan, all in `.dev/eval-workspaces/exp-finding-followups/`, read on 2026-12-27 at commit 6903e922f2 by this session or by the citation checker of the first review (`.dev/reflect/pre-planSource0708-20261227000400/artifacts/evidence-validator-reply.md`).

- `score.py`: `incomplete(answers, ratings, cases, rule, stage)` line 110; `stop(answers, ratings, rule)` line 126; `outcome(answers, ratings, cases, rule)` line 136 (runs both); `_write(path, text, scan, probe=False)` line 159; `_blocks(...)` line 220 returns eight blocks; `write_result(out_dir, outcome, answers, ratings, usage, draft_rows, findings, cases, rule, scan=drafts.run_scan)` line 320 writes `result.json` with `indent=1` (line 333).
- `collect.py`: `collect_call` line 82 writes the reply file for every reply that is not empty (line 101) and returns `None` for a rejected reply (line 112).
- `drafts.py`: `join(rows, findings)` line 93 builds groups only from the rows it is given.
- `readers.py`: `READERS` line 17; `rating_rows` line 117 reads `reply["ratings"]` with no guard (line 121); `check_packets(ratings, sections, export)` line 144 returns per packet `item_id`, `reader` (the reader who did not raise the concern, line 155) and `text`; `check_row(reply, section, item_id, stage, reader, repo, pool)` line 159.
- `pass-rule.json` line 12: `models` holds `answer`, `reader-1` and `reader-2` only.
- `test_score.py`: `test_result_files_of_a_complete_run` fixes the eight block titles (line 419) and compares them with `result.json` (line 476); `test_result_files_are_all_written_or_none` line 650.
- `src/superclaude/cli/evidence/cli.py`: the form `--staged` exists (line 530), exactly one form may be given (line 549), the form `--range` reads commits only (line 563). Read by the citation checker.

## Dependents

- `score.write_result`: no caller in code; called by `test_score.py` at lines 460, 655 and 658. Task 3 changes it twice: the refusal of a folder that already holds result files, and an optional argument `voided` whose default leaves the eight blocks unchanged, so the three existing tests named in Task 3 keep passing unchanged.
- `score._write`, `score.write_rows`, `score.read_rows`, `score.incomplete`, `score.stop`, `drafts.join`, `drafts.write_drafts`, `collect.collect_call`, `readers.*`: unchanged; new callers come from `steps.py`.
- No file outside the experiment folder imports any of these modules.

## Pre-check

Checked on 2026-12-27 with Grep and Read, no new readiness check.

- Files the tasks name that exist today: `score.py`, `test_score.py`, `collect.py`, `notes.py`, `issues.py`, `answer.py`, `drafts.py`, `readers.py`, `schema.py`, `cases.json`, `pass-rule.json`, `prompts/answer.md`, `prompts/reader.md`, `test_notes.py` (all in the experiment folder).
- Files the tasks create: `freeze.py`, `test_freeze.py`, `steps.py`, `test_steps.py`, `PLAN.md`, `trial.json`, `freeze.json`, `result.md`, `result.json`.
- Symbols the tasks name: those of the first plan (28 of 28 confirmed there) plus the lines listed above. New names that do not exist yet and are created by the tasks: `freeze.build_export`, `freeze.make_freeze`, `freeze.check`, `freeze.void`, `freeze.voids`, and the thirteen step functions of `steps.py`.
- Dependents of touched symbols that no task names: none.
- Not checked here: whether a helper's search tool skips git-ignored folders in a folder without git data, the layout of a real session record of the two reader helpers, and whether `collect.collect_call` accepts a reply file that already exists when a call is collected again; Tasks 4, 7 and 8 settle these.
