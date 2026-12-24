# Run notes: issue 1438 grader study (not part of the freeze)

## Claude Code version

The coordinator runs the freeze and the stages gold, h1 and h2 with a fixed private copy of Claude Code 2.1.357 in `/home/coder/.cache/eval-claude`, because the shared copy reinstalled itself during earlier runs and calls failed (coordinator message of 2026-12-23). All 13 calls of the passing preflight report `"claude_code_version":"2.1.357"` in their stream files under `.dev/evals/grader-eval-1438/grader-eval-1438-1/preflight/calls/*/effort-high/run-*/`. The runner starts `claude` by name (`src/superclaude/cli/pipeline/process.py:141`), so the copy on `PATH` is the one used. The freeze does not record the version.

## Preflight

The repeated preflight served all 13 models (`preflight.md`). The first one, with the runner faults, is kept as `preflight-run1.md`.

## Grok name pair

Accepting `grok-4.7-build` as `grok-4.7`, with the raw served name kept in the rows, is the coordinator's decision (messages of 2026-12-23). The coordinator says the panel study of 2026-11-11 treated the pair the same way; the worker did not check that study.

## Study 1 stopped, study 2 replaces it

The coordinator stopped h2 of study `grader-eval-1438-1` on 2026-12-23 at 17:57 UTC on the owner's words "remove glm 5.4 from all testing" (`tests/review/grader_eval/record-grader-eval-1438-1/departures.md`). Study `grader-eval-1438-2` has 12 models and 54 arms; its files go to `tests/review/grader_eval/studies/grader-eval-1438-2/`. A new preflight is not required by the plan's model checks: the 12 remaining models all passed the last one, on the same runner.

## Edit stop

From the start of the study 2 freeze the worker edits no file until the coordinator says the stages are done. After that: write `gold-summary.md`, `h1-summary.md` and `h2-summary.md` from the results, add the ledger records for Tasks 9 to 12, then continue with Task 13.
