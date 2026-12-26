# Sub-issue 08 of issue 1775: Ordinary sessions skip the job identity Python start

## In plain words

Background: Every Bash call in every session starts Python through one hook, even in ordinary sessions that have no launch record. This sub-issue lets such sessions skip that start.

What each answer does: No answer needed.

Risks: The hook input must reach Python unchanged in every case where the hook does not exit early; a mistake there would break governed sessions.

## Issue text

Parent: issue 1775 (the audit follow-up on the hook scripts). Deliverable D8 of `.dev/issues/1775/design-spec.md`. Hook paths are under `src/superclaude/hooks/scripts/` unless a full path is shown.

- **Delivers:** a Bash call in a session with no launch record starts neither `uv` nor Python.
- **Findings:** C-0753 (FR-16).
- **Files:** `launch-job-identity.sh`, `tests/hooks/test_launch_job_identity.py`, and the plugin copy of the script.
- **Extra files:**
  - The plugin copy of `launch-job-identity.sh`: an equality test requires it to match.
- **What changes:**
  - In hook mode only, the early check reads the hook input once into a variable and uses `jq` to get the session id. It exits 0 when the id is valid and no file or link of that name exists in `sessions/`. That is the same early exit the Python code takes at lines 453-461.
  - In every case where it does not exit (no `jq`, a parse error, an invalid id, an existing record or link), it feeds exactly the bytes it read to Python.
  - The branch for a missing `uv` (lines 25-54), which reads the same input, keeps its exit code.
  - The direct modes with arguments read no input early.
  - The changed script is copied unchanged over its plugin copy.
- **Failing-first test:** with a launch store present and no record for the session, a fake `uv` on the path is never called.
- **Tests that must pass before and after:** a governed event still returns the wrapped command byte for byte. With `uv` missing, a governed event still exits as today. With a record, or a broken link in its place, `uv` is called.
- **Acceptance checks:** all existing identity tests pass unchanged, including damaged records, links and duplicate fields. The plugin equality test passes.
- **Known limits to record:** governed sessions still pay for the Python start. What Claude Code does when the hook runs out of time was not tested.
- **Needs first:** nothing. **Parallel with:** all except D12. **Estimate:** 2 hours.
- **Stop and ask:** none.

## Rules that apply to this sub-issue

- No change may make a guard refuse less. If one seems needed, stop and ask.
- Each test of new behaviour is run and seen to fail before the fix.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No test is deleted, loosened or skipped to let a change through.
- Only the files named above change. A further file needs a new line under "Extra files" first.
- No installed hook and no real settings file is touched, and nothing under `.claude/` is staged.
- `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit.
- The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed. Its body names this sub-issue on one line with "Refs".

## Revision 1

- Replaces package: TASK-WF-plan08JobIdentit-20261225-235526 (archived under .dev/tasks/archive/TASK-WF-plan08JobIdentit-20261225-235526/)
- Review report: .dev/reflect/pre-plan08JobIdentit-20261226000059/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan08JobIdentit-20261226-003804 (archived under .dev/tasks/archive/TASK-WF-plan08JobIdentit-20261226-003804/)
- Review report: .dev/reflect/rereview-plan08JobIdentit-20261226-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
