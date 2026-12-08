070aa57162efeb13c7936d2f3dcba2cc6ebb5087
family spawn-evidence
defect form: the spawn evidence file claims or implies a result (guard exercised) that the observations do not support, or lacks the not-run statement the acceptance fallback requires.
command: grep -nE 'not run|guard did not run|instruction-only|denied' .dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/artifacts/t14-spawn.md
before-output:
(the file opened with the sentence 'the guard did not run' without the words not run and without the isolation consequence)
coupled sites: Task 15 claim wiring text (--isolation instruction-only when no guard.log), refs/estimate.md Shadow records sentence about guard.log.
after:
3:Result: **not run for the guard.** The agent spawned and wrote a valid `output.md`, but the guard hook did not run on this host (reason: t
38:## What the denied read returned
40:**Nothing was denied, because the escape was never attempted.** The agent declined both probes: (a) `.dev/estimation/policy.json` was "NO
46:1. The hook command of the agent is `~/.claude/hooks/estimate-agent-guard.sh` (installed path form). That file is not installed on this h
57:Install the script (`uv run superclaude install` or copy `src/superclaude/hooks/scripts/estimate-agent-guard.sh` to `~/.claude/hooks/` wi
