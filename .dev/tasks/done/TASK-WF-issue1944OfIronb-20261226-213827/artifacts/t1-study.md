# Task 1: effect on the finished grader study grader-eval-1438-2

For the coordinator. Written after the change of `stoprule.py` in Task 1. No study file and no study test was edited.

## The rule

The finished study `grader-eval-1438-2` was scored with the old script. Its saved results stand as they are and must never be scored again with the changed script. Owner rule of 2026-12-12, as the coordinator's order of 21:43 UTC 2026-12-26 gives it: a changed scorer means a new run, never a rescoring.

## What now mismatches

- The stored hash of the script. `tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json` line 31 holds `4ec51161bd70655b7e0c4190c5880195babfbfa20944024e91f0833cc3a198d4` for `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`. After Task 1 the file's sha256 is `5ce208f36cf0d82c13635c7ff7ca8f23c0d1c94d869d443804eaefe17c71a3e0`. Task 2 changes the file again, so the hash at the end of the build is a third value; the stored one stays the old one.
- The study's full `verify` (`src/superclaude/cli/review/grader_eval/freeze.py`, function `verify`, line 234) compares every frozen scorer file, the script among them (`SCORER_FILES`, line 52), and raises `FreezeMismatch` on the first item that differs. It will name the script, unless an earlier frozen file already differs (not checked).
- A further `run` stage is refused: `run_stage` in `src/superclaude/cli/review/grader_eval/runner.py` calls the full `verify` first (lines 397 to 400) and stops with `E-NOT-FROZEN`.
- The valid-reply figures of the study were measured with the old rule. The run stage checked every reply with the script's `parse_grader_reply` and `evaluate_reply` (`runner.py` lines 168 to 175, `batches.py` line 138), so a reply whose only fault was a reason over 25 words counted as invalid there. Under the new rule the same reply would count as valid.

## Nothing mechanical stops a rescoring

The `score` command (`src/superclaude/cli/review/grader_eval_cmd.py`, lines 219 to 233) runs the light check `verify_ci` and `_require_frozen_score_files`. Neither hashes the script: `SCORE_FILES` (lines 173 to 183) does not list `stoprule.py`, and `verify_ci` says in its own text "no scorer source is hashed" (`freeze.py` line 259). So `score` still runs after this change and nothing in the code refuses it. The saved result rows already hold the verdicts that the run stage computed with the old script, and `score` reads those rows; whether its numbers would change was not tested, because the study is not to be scored again.

This is a follow-up candidate (a check that refuses `score` when the frozen script differs). No issue was created for it.

## The study test

`uv run pytest tests/review/test_grader_evaluation.py -q` was run unedited after the change: 92 passed. Summary: `./artifacts/t1-study-test.md`.
