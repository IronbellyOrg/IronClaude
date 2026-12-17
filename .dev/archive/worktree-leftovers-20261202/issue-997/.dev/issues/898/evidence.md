# Issue 898 evidence: which depth does reflect receive from /sc:workflow --depth quick?

Date: 2026-12-01. Worktree: issue-898, branch from origin/integration at 2eba2d81f.

## Scratch run

- Prompt: `Add a --verbose flag to the superclaude doctor CLI command that prints each health check name before its result, with one test.` with `--depth quick`.
- Workflow package: `.dev/tasks/to-do/TASK-WF-addAVerboseFlagT-20261201-040459/` (plan frontmatter says `depth: quick`).
- Wave 4 reflect call, as `src/superclaude/skills/sc-workflow-protocol/SKILL.md` line 91 writes it: `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md`, "defaults for every other flag". No `--depth` is passed.
- Reflect run directory: `.dev/reflect/pre-TASK-WF-addAVerboseFlagT-20261201-040459-20261201040608/`.

## What reflect received

- `audit.log` row for Wave 0 step 1 records the arguments: no `--depth`, no `--tier`.
- `artifacts/tier_decision.yaml`: `received_flags.depth: null`, `depth_effective: standard` (reflect's default per `~/.claude/commands/sc/reflect.md` line 97), `coverage_degraded: parsed-sparse`, `selected_tier: 2`.
- Why Tier 2: the one-line source has no `R-`/`REQ-`/`SPEC-`/`T-` IDs (parsed 0) and Pass 2 inferred 2 requirement rows, so the Step 1B.2b guard forbids the Tier 1 stop. Nothing pinned the tier, so nothing overrode it.

## Conclusion

Quick does NOT reach reflect today: the workflow's depth is dropped at the Wave 4 call, reflect runs at `standard`, and a sparsely labelled source goes to Tier 2. This matches the recorded cost in issue 898's comment (the issue 915 plan review ended in Tier 2 with `parsed-sparse`). A change is needed.

## Limits of this evidence

- The scratch reflect run was stopped after Wave 2 (see `run-notes.md` in the reflect directory): calibrated confidence was never measured and Waves 3 to 7 did not run. The tier decision is fixed at Wave 2, so the conclusion does not depend on them.
- What happens with `--depth quick` passed (Tier 1 stop, loud warning naming the overridden flag) is read from `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 5.1 and Step 1B.2b, not observed in a run. The pull request's regression check pins the call text, not reflect's behaviour.
