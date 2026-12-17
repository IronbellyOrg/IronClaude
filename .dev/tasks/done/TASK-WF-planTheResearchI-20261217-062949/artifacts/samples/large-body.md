## Summary

Fixes issue 1423 (the first live rehearsal of /sc:release-testing, issue 1267).

- F6 (Blocking): `record.sh build` and `post` stopped with `jq: Argument list too long` because the 47 row issue bodies (156,408 bytes) passed one command-line argument (131,072 bytes on Linux). The row bodies, the parsed results, the carry decisions and the waivers now reach jq through files (`--slurpfile`). `file-tests.sh propose` reads the rows and the human list the same way, and `common.sh append_row` reads the criteria text with `--rawfile`. Refusal tokens, messages and JSON shapes are unchanged.
- F1 to F5 and F3 (runbook `docs/testing/release/rehearsal.md`): update the `superclaude` package first (F2), register the scratch clone in Orca (F4), add the parent issue to the Project by hand when `open` stops with `issue is not in the Project` (F1), say that the stub seed proves only `C1` and `R1` (F5), paginate the first probe (F3).

## Tests

- Failing-first tests: row bodies, parsed results and waivers above 131,072 bytes (build and post), a proposal and a row filing above the limit. Each fails on the old scripts with `Argument list too long` (logs in the plan package).
- jq wrapper tests keep each refusal reachable.
- A static test fails when a growing value is given to jq as `--arg` or `--argjson` again (checked with the old defects put back on a copy).
- The runbook check and its damage tests pin each added sentence, tie `worktree_same_repo` and `W-ORCA-LIST-FAILED` to the code, and tie the catalogue ids to the seed paragraph.
- Full suite: 5 failures. One was caused by this change (line numbers of six `file-tests.sh` entries in `docs/testing/release/a6-baseline.md`; updated and passing). Three fail the same way on a clean `origin/integration` (`tests/cli/eval/test_claude_process_adapter.py` x2, `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`). One wall-clock test (`tests/swarm/test_imm3_parallel.py`) passes alone.

## Deviations to know

- `docs/testing/release/a6-baseline.md` was changed (not in the plan's file list) only to follow six moved line numbers.
- The runbook names the Tier C rows G01C to G15C and G17C (G16 and G18 have no Tier C step).
- The runbook does not say that the script adds each row to the Project: no script does (unverified).

## Generator-Constraint Considered

This PR adds a static check (a test) and extends an existing runbook check; it adds no gate or validator that generates or constrains agent output. The only constraint the new static test places on a writer is that a value that grows must not be given to jq as one argument, which the scripts already satisfy.

Plan package: `.dev/tasks/done/TASK-WF-issueBody-20261216-215139`. Closes #1423.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
