/model <claude-gw-tier2 for simple work | claude-gw-tier1b for medium and complex work; use claude-gw-tier2 when tier1b is not in your /model list>

# Next steps for #<N>

Plan boundary: after step <K>
<The two lines "Stage: <research|spec|plan|implement|debug>" and "Level: <none|worktree|full|full --submit>" are always written. Without --stage the stage is the stage of the first step of the final chain (`refs/claim.md` Wave 5 step 2). Only with --stage: the steps are then the stage's chain for the level (`refs/claim.md` Wave 5): at levels none and worktree only the stage's own command; at levels full and full submit research alone; spec, plan, implement; plan, implement; implement alone; debug alone. The implement step is `/sc:implement <tasklist path>` with the path from the tasklist locator (`refs/claim.md` Wave 5)>
<Only without --stage: the line "Route floor: <held | applied, /sc:recommend started at <command> | not applicable>", written by the route floor step 2a of `refs/claim.md` Wave 5>

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `<command with its flags>`
   - Input: `@.dev/issues/<N>/issue-summary.md`
2. `<command with its flags, using the path printed by step 1>`

- Effort estimate: <hours> hours
- <Only without --stage, and only when `/sc:recommend` chose a different route: "Default row not used: <type, complexity> (<reason>).">
