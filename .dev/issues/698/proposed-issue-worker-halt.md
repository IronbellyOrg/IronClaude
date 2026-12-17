# Title: Worker halts at a plan boundary or partial stage without saying why or evaluating it

(Filed by a person or the coordinator with `gh issue create --repo IronbellyOrg/IronClaude --title "<title above>" --body-file <this body, from "## What was tried" down>`. Template: `~/.claude/ISSUE-BACKLOG.md`.)

## What was tried
In issue 698 (claimed with `/sc:issue --claim 698`, level worktree) the worker ran `/sc:brainstorm` then `/sc:design`, then stopped and printed "Waiting for approval". The brainstorm ended with status `partial` (the invariant gate blocked on 2 HIGH findings, resolved in the refactor plan without a further debate round; two Round 1 advocate replies were cut off by the transport). The worker wrote `.dev/issues/698/result.md` with `outcome: succeeded`, never evaluated whether the partial brainstorm needed a rerun, and never said in its final message which rule stopped it. The owner read the stop as a failure to continue and had to ask why.

Causes, from the launch prompt and `next-steps.md`:
1. The stop was the plan boundary (`Plan boundary: after step 2`; the launch prompt forbids `/sc:implement`, `/task`, commit, push and `/sc:pr-submit` until a human runs the printed implement command). Nothing told the worker to say so as the first line of its stop message.
2. No rule says what to do when a stage returns `partial`: evaluate, rerun, or proceed and record why. The worker proceeded without recording an evaluation.
3. The result file has no way to say "succeeded, but a stage was partial"; the worker picked `succeeded`.
4. The step after the design (`/sc:workflow`) is not in `next-steps.md`, so going from spec to tasklist to implement needs a human message each time.

## Relevant files and links
- Issue 698: https://github.com/IronbellyOrg/IronClaude/issues/698
- `.dev/issues/698/launch-prompt.md`, `.dev/issues/698/next-steps.md`, `.dev/issues/698/result.md`
- `.dev/brainstorms/20261128-131943-release-approver-protection/return-contract.yaml` (status partial)
- `src/superclaude/skills/sc-issue-protocol/` (writes `next-steps.md` and the launch prompt; exact files not re-read for this proposal)

## Done when
- The launch prompt and `next-steps.md` templates say: when the worker stops, its first line names the rule that stopped it (plan boundary, blocked, failed) and the exact command that lets it continue.
- They say: a stage that returns `partial` must be evaluated by the worker, with a one-line written verdict (proceed or rerun, with the reason); one rerun is allowed without asking.
- `result.md` says `outcome: partial` when any stage ended partial, or carries an optional `notes:` line; a test pins the choice.
- `next-steps.md` lists `/sc:workflow` after the design step for Complex issues, behind the same plan boundary.

## Pick-up note
Proposed solution only; nothing built. Do not weaken the plan boundary: `/sc:implement` must still wait for a human to run it. The change is wording and the result-file contract, not new permissions. Check `docs/designs/issue-pipeline-guard-g2.md` and the coordinator's result reader before adding a line to `result.md`, because the coordinator reads exactly three lines today.
