/model claude-gw-tier2

# Next steps for #1004

Plan boundary: after step 1
Stage: plan
Level: full submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:workflow "Implement issue 1004 (RP-7, commit stoprule into the repo) as scoped in @.dev/issues/1004/issue-summary.md: merged pull request 1035 already ported the stoprule command, skill, script, grader agent, refs, mirror, fixtures and tests, so the work that remains is verification: run the G2 stoprule tests and the G-A gate on current integration, justify the one src/superclaude grep hit, and record the output. Change no product file unless a test fails." --depth quick --handoff none`
   - Input: `@.dev/issues/1004/issue-summary.md` and `@.dev/issues/1004/accuracy-check.md`
2. `/sc:implement <plan path printed by step 1>`
   - Input: the actual printed plan `.dev/tasks/to-do/<id>/<id>.md`
   - Run `uv run pytest tests/skills/test_spec_panel_stoprule.py tests/skills/test_stoprule_script.py -q` and the G-A gate in the order of the issue's Done when list, and keep the output in the plan package's artifacts. If a stoprule test fails, stop, put the failing test ids in the pull request body and change no product file.
3. Post nothing on any issue; the coordinator posts the closing comment. Nothing on 550, 877, 733, 734 or 890. Delete no worktree or branch.

- Effort estimate: 2 hours
- Owner note (2026-12-02): the owner lifted the rule that a step waits for the one before it to close; this claim started when pull request 1070 for issue 1003 was open.
