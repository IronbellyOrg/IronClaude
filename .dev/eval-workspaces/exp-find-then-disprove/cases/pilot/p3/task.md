# Task

Add `_finish_run` and use it for new and resumed runs (pure move)

In `src/superclaude/cli/swarm/commands.py` add `_finish_run(contract, output_dir, job_id, on_completion)`: it writes the `terminal` state with `_write_swarm_state` and then, when `on_completion.write_done_sentinel` is true, calls `emit_done_sentinel(contract.status, (output_dir / RESULT_CONTRACT_FILENAME).resolve())` (`src/superclaude/cli/swarm/reduce.py` line 383). Use it at the two endings that hold this code today: the new run (`run_cmd`, lines 2343 to 2365) and the resume (`_run_resume_branch`, lines 3157 to 3168). Source: section D4, design decision item 5; sub-issue item 5.

The new run has two cases the move must keep exactly: with no output folder nothing is written, and with a folder but no result (`result_contract is None`) the `terminal` state is written and no completion file. Task 2 and Task 4 later make both cases unreachable for an accepted run; this task only moves code. No test is added.

Constraints:
- Scope is deliverable D4 of the source only (findings C-0388, C-0462, C-0464). No change for any other deliverable, no new command option, and no change of an exit code other than the ones the source names (exit codes in general belong to deliverable D5).
- Old job records (rule R5): this work adds no field to the job record. `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. A record written before deliverable 03, whose rebuilt recipe is empty, still resumes (Task 5).
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).

Acceptance criteria:
- `emit_done_sentinel(` is called at one place in `commands.py` (inside `_finish_run`); `_emit_killed_done_sentinel` (line 4095) is not touched.
- Start state: none, launch path unchanged: src/superclaude/cli/swarm/commands.py:1675
