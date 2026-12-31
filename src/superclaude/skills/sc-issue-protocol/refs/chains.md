# Next-step chains

Loaded in claim Wave 5.

Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model` parameter. (No worker is spawned in Wave 5; the rule is repeated here so every ref carries it. Workers are `~/.claude/agents/issue-worker-t3.md`, `~/.claude/agents/issue-worker-t2.md` and `~/.claude/agents/issue-worker-t1.md`, project `.claude/agents/` copy first; they run `/sc:analyze` by following `~/.claude/commands/sc/analyze.md` (project `.claude/commands/sc/analyze.md` in a checkout).)

These are the default rows passed to `/sc:recommend` as the suggested route. `/sc:recommend` makes the final pick (B4). `<S>` = `.dev/issues/<N>/issue-summary.md`; `<symptom>` is the bug's one-line symptom from the summary (at least 10 words); `<scope>` is the main path from the summary. `/sc:issue` never runs these commands (B2); it writes them into `next-steps.md` from `templates/next-steps.md`.

| Type / complexity | Tier line | Chain |
|---|---|---|
| Feature, simple | `/model claude-gw-tier2` | 1. `/sc:workflow <S> --depth quick --handoff none`<br>2. `/sc:implement <plan path printed by step 1>` |
| Feature, medium | `/model claude-gw-tier1b` | 1. `/sc:brainstorm "<topic> @<S>" --blind`<br>2. `/sc:design <brainstorm dir>/merged-requirements.md --type <architecture\|api\|component\|database> --format spec --output <brainstorm dir>/design-spec.md`<br>3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to <brainstorm dir>/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)<br>4. `/sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none`<br>5. `/sc:implement <plan path>` |
| Feature, complex | `/model claude-gw-tier1b` | 1. `/sc:brainstorm "<topic> @<S>" --depth deep --research deep --codebase --blind`<br>2. `/sc:design <merged-requirements.md> --type <...> --format spec --output <brainstorm dir>/design-spec.md`<br>3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to <brainstorm dir>/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)<br>4. `/sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none`<br>5. `/sc:implement <plan path>` |
| Bug, simple | `/model claude-gw-tier2` | 1. `/sc:troubleshoot "<symptom>" --fix --context <S> --scope <scope>` (plan route: after the report it offers to build the `/sc:workflow` package; the user accepts, and it then prints the `/sc:implement` command)<br>2. `/sc:implement <plan path printed by step 1>` |
| Bug, medium | `/model claude-gw-tier1b` | 1. `/sc:troubleshoot "<symptom>" --fix --context <S> --scope <scope>` (plan route: after the report it offers to build the `/sc:workflow` package; the user accepts, and it then prints the `/sc:implement` command)<br>2. `/sc:implement <plan path printed by step 1>` |
| Bug, complex | `/model claude-gw-tier1b` | 1. `/sc:troubleshoot "<symptom>" --depth deep --fix --context <S> --scope <scope>` (after the report it offers to build the `/sc:workflow` package; the user accepts, and it then prints the `/sc:implement` command)<br>2. `/sc:implement <plan path printed by step 1>` |

These rows are the status-`none`, no-evidence case of the start rule of the routing guide (`~/.claude/HOW-WE-WORK.md`), and they are the rows the step 2a rewrite of `refs/claim.md` uses; `/sc:recommend` applies the start rule to the goal below and may start later than a row does.

Criteria carry rule. The rows are only a suggestion and `/sc:recommend` makes the final pick, so claim Wave 5 step 2 applies `--output` and the append to every `/sc:design` step of the final `next-steps.md` chain, stage chains included, and the planning step after it reads `<design file>`. When the chain has no brainstorm step, the design file is `.dev/issues/<N>/design-spec.md`. The append replaces any block already in the design file, so a resumed or repeated chain leaves one block. The script lookup is the installed `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first, then the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`; when neither exists or the script exits non-zero, print "criteria handoff unchecked" and continue. No carry is needed for the simple feature row or the watcher's plan stage, because those plan from the summary itself, which already holds the block. The bug rows plan through `/sc:troubleshoot`, which carries the block of its `--context` file into the plan of a medium or complex bug, not of a simple one. So every bug `/sc:troubleshoot` step of the final `next-steps.md` chain, stage chains included, passes `--context <S>`.

Official-spec carry. A chain that has no `/sc:design` step and whose `/sc:workflow` step reads an `official-spec` (rows R6 and R13 of the start rule) takes the same append on the copy of that spec at `.dev/issues/<N>/design-spec.md` (the design file above; Wave 4 of `refs/claim.md` makes the copy), run before the `/sc:workflow` step, which is given the copy as its source.

Notes:
- `--depth quick` with `--fix` is a STOP in `/sc:troubleshoot`, so no bug row combines them: the simple bug row runs at the default depth with `--fix`, like the medium row, and plans through `/sc:workflow` before `/sc:implement` (the same route as the Commands line of the two bug templates).
- `/sc:troubleshoot --depth deep` STOPs on a description under 10 words without `--scope`; the rows always pass `--scope`.
- The brainstorm model list defaults to `opus,sonnet,haiku`, rotated across proposals, and takes aliases only; the brainstorm rows use these defaults. In a ccsession tier workspace the launcher sets each `ANTHROPIC_DEFAULT_*_MODEL` for a tier the owner may use, so those aliases map to the `tier1a`, `tier1b` and `tier2` picker ids (`claude-gw-` prefix); an alias for a tier the owner may not use keeps its inherited value, and outside a tier workspace the aliases keep Claude Code's meaning (`docs/reference/model-aliases.md`). The session tier itself is pinned by the `/model` line (default D25).
- `/sc:design --type` is chosen per issue by `/sc:recommend` from the four values the command accepts.
- The simple feature row has no brainstorm step: the issue summary already states the requirements, so the row plans directly from it with `/sc:workflow`.

No brainstorm step carries a handoff flag: the design handoff only prints a suggestion (B11), so `/sc:workflow` and `/sc:design` run as their own steps.

## Stage chains by level

With `--stage <stage>` the claim does not use the rows above; `refs/claim.md` Wave 5 step 2 picks the chain from this table (the matrix of section 14.4 of `docs/designs/issue-watcher-status-pipelines.md`). At levels none and worktree every stage runs only its own command and the run ends In review; at levels full and full submit the chains are: research alone; spec, plan, implement; plan, implement; implement alone; debug alone.

| Stage | none | worktree | full | full submit |
|---|---|---|---|---|
| research | research | research | research alone | research alone |
| spec | spec | spec | spec, plan, implement | spec, plan, implement |
| plan | plan | plan | plan, implement | plan, implement |
| implement | implement | implement | implement alone | implement alone |
| debug | debug | debug | debug alone | debug alone |

Commands: research `/sc:research`; spec `/sc:design` (or `/sc:brainstorm` then `/sc:design`); plan `/sc:workflow`; implement `/sc:implement <tasklist path>` (path from the tasklist locator in `refs/claim.md` Wave 5); debug `/sc:troubleshoot`. Only the implement stage, and the chains that reach it at level full or full submit, run `/sc:implement`.

What the levels mean: `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value.

## Goal sent to `/sc:recommend` (claim Wave 5 step 1)

Without `--stage`, invoke `Skill sc-recommend` with this goal, filled from `issue-summary.md`. With `--stage` this section is not used: the claim does not invoke `Skill sc-recommend` and `recommend.md` holds only the skip line (`refs/claim.md` Wave 5).

```text
Pick the next-step chain for GitHub issue <issue url>.
Type: <feature|bug>. Complexity: <simple|medium|complex>.
Summary: .dev/issues/<N>/issue-summary.md
Project status: <research|spec|plan|none>.
Spec evidence: <official-spec|spec|design|root-cause|none> (<where>).
Suggested route (default row "<Type>, <complexity>" of the /sc:issue chains):
<tier line>
<the numbered chain of that row, one step per line>
The issue body's Fix approach is an agent's proposal, not an approved plan.
```

Save the skill's output verbatim to `.dev/issues/<N>/recommend.md` from `templates/recommend-record.md`. When `/sc:recommend` asks a question or finds no route, record that in `recommend.md` and write `next-steps.md` from the default row, saying so. When it chooses a different route, `next-steps.md` follows `/sc:recommend` and names the unused default row in one line (default D23).
