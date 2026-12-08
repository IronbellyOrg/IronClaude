18901b241c8fa4607d88226b6d61504e9595a1f6
Review one task for spec compliance.

Task brief: ## Task 7: Put the Full sentence in the five files

Write the single Full sentence of design spec section 6.1 (R-D1) and the one-time manual-versus-watcher difference sentence into: `src/superclaude/skills/sc-issue-protocol/SKILL.md` (line 17), the `--pipeline` row of `src/superclaude/commands/issue.md` (line 16), the "Stage chains by level" part of `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `refs/claim.md` Wave 5 step 3, and `docs/designs/issue-watcher-status-pipelines.md` (table row at line 19, Ready row at line 24, and section 14.4 beginning). Remove "one local commit" and "also implements, no commit or push" everywhere (grep `src docs`, which finds `commands/issue.md`, `SKILL.md`, `docs/designs/issue-watcher-status-pipelines.md`, `docs/designs/sc-issue-command.md`). Also fix `docs/designs/sc-issue-command.md` line 44 (owner answer S18) and the stale `commands/issue.md` line 49 text about always passing `--pipeline none`. Keep the literal pinned at `tests/skills/test_issue_protocol.py:1026` inside the sentence and do not add the sentence to `templates/launch-prompt.md`. Update `tests/commands/test_issue_command.py` (line 251 pins "always passes `--pipeline none`") and add to `tests/skills/test_issue_protocol.py` a test that the Full sentence is identical in the five files and that "one local commit" appears in none.

Acceptance criteria:
T7.AC1: The Full sentence is byte-identical in the five named files and the `--pipeline` row still passes the existing tests that pin it.
T7.AC2: `grep -rn "one local commit" src docs` and `grep -rn "also implements, no commit or push" src docs` find nothing.
T7.AC3: UNVERIFIED markers for the two open items stay in place and no text calls Full verified end to end.
T7.AC4: `uv run pytest tests/skills/test_issue_protocol.py tests/commands/test_issue_command.py` passes.
Global constraints: ## Constraints
- Design spec: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` is the authority for wording and behavior; its section numbers are cited per task. `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` is secondary context (R-D1 Full sentence, R-T1 relaunch line).
- No change to `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py`, the `END_STATUS` and `STAGE_MOVES` tables, or `orca_worktree.py`.
- Edit installed primitives at their source under `src/superclaude/` (never `.claude/`), then run `make sync-dev`. Never stage anything under `.claude/`. Primitives must not name `src/superclaude/...` paths for another primitive to read.
- Full Submit through the coordinator stays refused until amendment A5, and the ship gate is not changed. The five other out-of-date sentences go to issue 774 and are not touched here.
- The two UNVERIFIED items of the source (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED; no text may call Full verified end to end.
- Use `uv run` for every Python command. Make no commit, push or pull request in this plan; the submit step belongs to the caller.
Start sha: 18901b241c8fa4607d88226b6d61504e9595a1f6
Diff against the start snapshot: ### src/superclaude/skills/sc-issue-protocol/SKILL.md
diff --git aa/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index f4fd2e8dc..83524b136 100644
--- aa/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -14,7 +14,7 @@ mcp-servers: [litellm, auggie, codegraph]
 
 Two modes, chosen by the command (`~/.claude/commands/sc/issue.md`), which has already validated the flags:
 
-- **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write a summary cheatsheet and the next-step prompt; post two marked comments; then, unless `--pipeline none` (which creates no worktree, launches no agent and ends after the comments), create or reuse the Orca worktree `issue-<N>`, copy `.dev/issues/<N>/` into it and write one handoff record (`superclaude issue-pipeline handoff-create`) for the project's primary coordinator, which starts the one work agent there with `worker-start` at the level `--pipeline` names: `worktree` plans and waits for approval, `full` also implements without a commit or a push, `full` with `--submit` also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`. With no `--pipeline` the claim picks `full` or `worktree` from the issue (the rule is in `refs/claim.md`, Wave 5). Nothing ever merges. With `--stage research|spec|plan|implement|debug` (the watcher's prompt carries it, one stage per Project Status; `implement` runs `/sc:implement` on the issue's existing tasklist) the first step of `next-steps.md` is that stage's command and the launch prompt names it; the work agent's last step is writing `.dev/issues/<N>/result.md` (three lines: `outcome`, `artifacts`, `pull_request`), because only the coordinator writes to an issue, a label or a Project. This skill never runs a step of `next-steps.md` itself (B2).
+- **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write a summary cheatsheet and the next-step prompt; post two marked comments; then, unless `--pipeline none` (which creates no worktree, launches no agent and ends after the comments), create or reuse the Orca worktree `issue-<N>`, copy `.dev/issues/<N>/` into it and write one handoff record (`superclaude issue-pipeline handoff-create`) for the project's primary coordinator, which starts the one work agent there with `worker-start` at the level `--pipeline` names: `worktree` plans and waits for approval. `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value. With no `--pipeline` the claim picks `full` or `worktree` from the issue (the rule is in `refs/claim.md`, Wave 5). Nothing ever merges. With `--stage research|spec|plan|implement|debug` (the watcher's prompt carries it, one stage per Project Status; `implement` runs `/sc:implement` on the issue's existing tasklist) the first step of `next-steps.md` is that stage's command and the launch prompt names it; the work agent's last step is writing `.dev/issues/<N>/result.md` (three lines: `outcome`, `artifacts`, `pull_request`), because only the coordinator writes to an issue, a label or a Project. This skill never runs a step of `next-steps.md` itself (B2).
 - **`--create "<description>"`**: turn a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label, and post it. GitHub only: no ClickUp task and no self-assignment (B6).
 
 For issues filed through `/sc:issue --create`, its four templates replace the template choice of rule 10 in the distributed `CLAUDE.md` (Lite `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md`, Standard `ISSUE-STANDARD.md`, Full `ISSUE-FULL.md`); rule 10 still picks the tier by complexity and scope (`ISSUE-TIERS.md`) and governs issues filed without `/sc:issue`.

### src/superclaude/commands/issue.md
diff --git aa/src/superclaude/commands/issue.md b/src/superclaude/commands/issue.md
index 0c322b788..d1940edda 100644
--- aa/src/superclaude/commands/issue.md
+++ b/src/superclaude/commands/issue.md
@@ -13,7 +13,7 @@ argument-hint: "--claim <number|url> [--pipeline worktree|full|none] [--submit]
 
 Two modes on the repository that `origin` points at:
 
-- `--claim` takes an existing issue: assigns it to you on GitHub and, when one exists, on its ClickUp task; checks whether the issue text is still accurate against today's code and the pull requests merged since it was opened; writes a summary and a next-step prompt under `.dev/issues/<N>/`; posts two marked comments; then, unless `--pipeline none`, creates (or reuses) the Orca worktree `issue-<N>` and writes one handoff record for the project's primary coordinator, which starts the one Claude Code agent in that worktree at the `--pipeline` level (the claim itself starts no agent). Orca must be running (STOP `E-ORCA-REQUIRED` otherwise, before anything is assigned or posted). The claim first reads the issue's GitHub "blocked by" links and stops with `E-BLOCKED`, naming each open blocker, while any is open (before anything is assigned or posted); a list that cannot be read does not stop the claim, and its final output says the check could not run. The levels: `worktree` stops at a plan until a prompt whose first line is `/sc:implement` or `/task` approves the Skill call (whoever sends it; a commit or a push is never unlocked), `full` also implements without a commit or a push, `full` with `--submit` also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`, and `none` stops after the comments: it creates no worktree and launches no agent. Level `full` with `--submit` is built but refused by the coordinator until the owner approves contract amendment A5. With no `--pipeline` the claim picks `worktree` or `full` from the issue (the rule is in the skill, `refs/claim.md`). Nothing ever merges. When the launch-level guard is missing or not effective the coordinator's `enforce` step refuses the start with `W-ENFORCEMENT-ABSENT` (no agent starts); the coordinator installs the L2 pre-push hook in the clone's shared hooks directory, and when that hook is not in effect it warns with `W-L2-ABSENT` and the start continues (the IR-7 refusal arrives switched off in the separate last #441 commit, `IR7_REFUSE = False`). The ship gate is open: OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and a governed claim (`worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure). The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8.
+- `--claim` takes an existing issue: assigns it to you on GitHub and, when one exists, on its ClickUp task; checks whether the issue text is still accurate against today's code and the pull requests merged since it was opened; writes a summary and a next-step prompt under `.dev/issues/<N>/`; posts two marked comments; then, unless `--pipeline none`, creates (or reuses) the Orca worktree `issue-<N>` and writes one handoff record for the project's primary coordinator, which starts the one Claude Code agent in that worktree at the `--pipeline` level (the claim itself starts no agent). Orca must be running (STOP `E-ORCA-REQUIRED` otherwise, before anything is assigned or posted). The claim first reads the issue's GitHub "blocked by" links and stops with `E-BLOCKED`, naming each open blocker, while any is open (before anything is assigned or posted); a list that cannot be read does not stop the claim, and its final output says the check could not run. The levels: `worktree` stops at a plan until a prompt whose first line is `/sc:implement` or `/task` approves the Skill call (whoever sends it; a commit or a push is never unlocked). `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value. `none` stops after the comments: it creates no worktree and launches no agent. Level `full` with `--submit` is built but refused by the coordinator until the owner approves contract amendment A5. With no `--pipeline` the claim picks `worktree` or `full` from the issue (the rule is in the skill, `refs/claim.md`). Nothing ever merges. When the launch-level guard is missing or not effective the coordinator's `enforce` step refuses the start with `W-ENFORCEMENT-ABSENT` (no agent starts); the coordinator installs the L2 pre-push hook in the clone's shared hooks directory, and when that hook is not in effect it warns with `W-L2-ABSENT` and the start continues (the IR-7 refusal arrives switched off in the separate last #441 commit, `IR7_REFUSE = False`). The ship gate is open: OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and a governed claim (`worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure). The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8.
 - `--create` turns a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label. Before it posts, it checks the repository's existing issues (several searches, the bodies of the candidates read) and sorts each into Duplicate, Overlap, Related, Blocked by or Blocks; it never posts a Duplicate. GitHub only: no ClickUp task.
 
 Both modes post directly to GitHub; nothing is shown for approval first. The one exception is `--create`: it stops for exactly one question only when the draft contradicts your own description, instruction or flag, when an existing issue is a Duplicate of the new one, or when one overlaps it (an Overlap), and never for added material.
@@ -46,7 +46,7 @@ Explicit only: the user types `/sc:issue --claim ...` or `/sc:issue --create ...
 
 There is no repository option (the repo is always `origin`), no dry-run option and no preview option.
 
-A person who types `--claim` with no `--pipeline` gets the picked level, and an explicit `--pipeline` always wins. The issue watcher never relies on the default: it always passes `--pipeline none`. `--submit` still needs an explicit `--pipeline full`.
+A person who types `--claim` with no `--pipeline` gets the picked level, and an explicit `--pipeline` always wins. The issue watcher never relies on the default: it passes the `--pipeline` value of the issue's Pipeline field (`none`, `worktree`, `full`, or `full` with `--submit` for Full Submit), with the `--stage` of the issue's Status. `--submit` still needs an explicit `--pipeline full`.
 
 ## STOP rules (checked before Activation)
 

### src/superclaude/skills/sc-issue-protocol/refs/chains.md
diff --git aa/src/superclaude/skills/sc-issue-protocol/refs/chains.md b/src/superclaude/skills/sc-issue-protocol/refs/chains.md
index 0840066fa..6e754cf4a 100644
--- aa/src/superclaude/skills/sc-issue-protocol/refs/chains.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/chains.md
@@ -40,6 +40,8 @@ With `--stage <stage>` the claim does not use the rows above; `refs/claim.md` Wa
 
 Commands: research `/sc:research`; spec `/sc:design` (or `/sc:brainstorm` then `/sc:design`); plan `/sc:workflow`; implement `/sc:implement <tasklist path>` (path from the tasklist locator in `refs/claim.md` Wave 5); debug `/sc:troubleshoot`. Only the implement stage, and the chains that reach it at level full or full submit, run `/sc:implement`.
 
+What the levels mean: `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value.
+
 ## Goal sent to `/sc:recommend` (claim Wave 5 step 1)
 
 Without `--stage`, invoke `Skill sc-recommend` with this goal, filled from `issue-summary.md`. With `--stage` this section is not used: the claim does not invoke `Skill sc-recommend` and `recommend.md` holds only the skip line (`refs/claim.md` Wave 5).

### src/superclaude/skills/sc-issue-protocol/refs/claim.md
diff --git aa/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index cfd566b04..377b293e1 100644
--- aa/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -101,7 +101,7 @@ Load `refs/chains.md`.
 
 1. Without `--stage`: invoke `Skill sc-recommend` with the goal format of `refs/chains.md`: issue URL, type, complexity, the summary path and the default chain row for that type and complexity as the suggested route. `/sc:recommend` picks the starting chain and depth (B4). Save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`. With `--stage <stage>`: do not invoke `Skill sc-recommend` (the watcher sends `--stage` only after the issue's Project Status says where to start, so a recommended chain would be thrown away); write `<D>/recommend.md` from `templates/recommend-record.md` as the title plus the single line `Skipped: --stage <stage> sets step 1 (the Project Status names the starting command).` with `<stage>` filled in, and no goal or output block. A watcher claim of a Ready issue (`docs/designs/issue-watcher-status-pipelines.md`, section 14.11) arrives without `--stage` and takes the no-stage path of this step: `Skill sc-recommend` picks the chain.
 2. Write `<D>/next-steps.md` from `templates/next-steps.md`: the `/model` tier line first (simple -> `claude-gw-tier2`, medium and complex -> `claude-gw-tier1b`, with the note to use `claude-gw-tier2` when `claude-gw-tier1b` is not in the user's `/model` list, default D6), then the commands in order with their flags and the inputs each needs (`@.dev/issues/<N>/issue-summary.md`), the effort estimate, and, when `/sc:recommend` chose differently from the default row (never for a `--stage` claim), one line naming the default row and why it was not used (default D23). When `/sc:recommend` asks a question or finds no route, record that in `recommend.md` and use the default row, saying so (a `--stage` claim never calls it). With `--stage <stage>` (the watcher's per-Status prompt, `docs/designs/issue-watcher-status-pipelines.md`), step 1 is the stage's chain instead of the recommended chain, and the `Default row not used` line is not written. The stage commands are: `research` runs `/sc:research`, `spec` runs `/sc:design` (or `/sc:brainstorm` then `/sc:design`, by the `spec-route:` line the summary carries: `design` when the issue is well defined, else `brainstorm`, with the reason), `plan` runs `/sc:workflow` and stops at the tasklist package, `implement` runs `/sc:implement <tasklist path>` on the tasklist found by the tasklist locator below, and `debug` runs `/sc:troubleshoot` with `--fix` only at `--pipeline full` (at `worktree` without it). The level `<L>` (step 3) picks the chain: at levels `none` and `worktree` every stage runs only its own command and the run ends In review; at levels `full` and `full submit` the chains are: research alone; spec, plan, implement; plan, implement; implement alone; debug alone (the same table is in `refs/chains.md`, section "Stage chains by level"). The file also carries the lines `Stage: <stage>` and `Level: <level>` so a coordinator can read them. Only the implement stage, and the chains that reach it at level `full` or `full submit`, run `/sc:implement`; no other chain runs `/sc:implement` or `/task`. Whichever route was chosen (the `/sc:recommend` pick, the default row or a `--stage` chain), every `/sc:design` step of the final chain gets `--output <design file>` and is followed by one step that runs the `append` of `refs/chains.md` (criteria carry rule) on that file, and the planning step after it reads `<design file>`; the design file is the path the step already names, else `<brainstorm dir>/design-spec.md`, or `.dev/issues/<N>/design-spec.md` when the chain has no brainstorm step. Without `--stage` the file carries the same two lines, `Stage: <stage>` and `Level: <level>`, so a coordinator can read them and `handoff-create` has a real stage word: `<stage>` is the stage of the first step of the final chain by this closed map: `/sc:research` gives `research`; `/sc:brainstorm` and `/sc:design` give `spec`; `/sc:workflow` gives `plan`; `/sc:implement` and `/task` give `implement`; `/sc:troubleshoot` gives `debug`; any other first command gives `plan`. The `Level:` line is written as for a stage claim.
-3. Launch level rule: Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`.
+3. Launch level rule: Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`. What the levels mean: `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value.
 4. Set the plan boundary. `next-steps.md` carries the line `Plan boundary: after step <K>` under its title. `<K>` is the number of the last step before the first step whose command is `/sc:implement` or `/task` (default D7); when the first step is itself the implementation step the line reads `Plan boundary: before step 1` (so it does for the implement stage at level `worktree`). Level `worktree` stops there until a human approves; `--pipeline full` ignores the line.
 4b. Check the step list of every `--stage` claim (a claim without `--stage` is not checked: its `Stage:` word comes from the file itself). Run `superclaude issue-pipeline steps-check --next-steps <D>/next-steps.md --stage <stage> --level <L>`, with `<L>` one of `none`, `worktree`, `full` or `full-submit` (`full-submit` when `--submit` was given). It prints `ok sha256=<hex>` or `refused:<reason>` and exits 1. On `refused:<reason>`, write `<D>/next-steps.md` again from `templates/next-steps.md` and check again, once; never rewrite a file that an open handoff of this issue already holds. A second refusal is a warning, never a STOP: print `W-NEXT-STEPS-INVALID <reason>`, where `<reason>` is the code printed after `refused:` (it already starts with `next-steps-`; add no second prefix). At `--pipeline none` the claim then ends as it does today, with no Wave 7 and no Wave 8: a bad step list is reported and does not block the start. At `worktree` and `full` skip Wave 7 and write the Wave 8 handoff with `--outcome blocked --reason <reason> --worktree-status none`, and without `--path`, `--branch`, `--match-key`, `--launch-prompt`, `--next-steps` and `--issue-summary` (the form of the failed-worktree handoff in Wave 8). The coordinator's own check of every adopted record is in `~/.claude/WORKER-CONTRACT.md` (H2).
 

### docs/designs/issue-watcher-status-pipelines.md
diff --git aa/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index 64be882b8..02042fdb0 100644
--- aa/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -16,12 +16,12 @@ All six Status pipelines end at **`In review`** (owner, 2026-11-19; Implement ad
 
 | Status | Command at the stage | Runs as the coordinator's worker? (level `none`) | Level `none` | Level `worktree` | Level `full` | Level `full submit` | End Status |
 |---|---|---|---|---|---|---|---|
-| Research | `/sc:research` | Yes: `src/superclaude/commands/research.md:117` has `## Unattended mode` | worker runs it unattended and reports | agent runs it, writes the report in the issue's worktree, halts, no commit | as `worktree` plus one local commit of the report on the issue branch | as `full` plus push of that branch to `origin` and `/sc:pr-submit --monitor 3` | In review |
+| Research | `/sc:research` | Yes: `src/superclaude/commands/research.md:117` has `## Unattended mode` | worker runs it unattended and reports | agent runs it, writes the report in the issue's worktree, halts, no commit | agent runs it and writes the report in the issue's worktree: no commit, no push | as `full` plus the regression gate, one commit, push of the feature branch to `origin` and `/sc:pr-submit --monitor 3` | In review |
 | Spec | `/sc:design` when the issue is well defined, else `/sc:brainstorm` with a handoff to `/sc:design` for high complexity or scope | Yes: `design.md:117` and `brainstorm.md:148` | as above | as above | as above | as above | In review |
 | Plan | `/sc:workflow` | Yes: `workflow.md:80` | as above; stops before `/sc:implement` and `/task` | as above; stops before `/sc:implement` and `/task` | as above, then continues with the implement step of the chain (section 14.4) | as `full` | In review |
-| Implement | `/sc:implement` on the issue's existing tasklist (section 14.7) | No: `src/superclaude/commands/implement.md` has no `--unattended` mode, so level `none` ends `implement_level_none` and starts nothing (section 14.3) | none (closed reason `implement_level_none`) | agent writes `continue.md`, the coordinator sends `/sc:implement <tasklist path>` (section 14.6) | agent runs `/sc:implement` itself (alone, or after the plan step of the chain) | as `full` plus push and `/sc:pr-submit --monitor 3` | In review |
-| Debug | `/sc:troubleshoot` | Yes: `troubleshoot.md:169` | worker runs it **without `--fix`** | agent runs it **without `--fix`** (propose next steps, halt) | agent runs it **with `--fix`** (a remediation tasklist package, never an applied code change) | as `full` plus push and PR | In review |
-| Ready (issue 1057) | `/sc:recommend` picks the chain; the claim has no `--stage` | No: level `none` starts nothing | nothing (`ready_level_none`: a Pipeline is required) | as `/sc:issue --claim <N> --pipeline worktree`: the agent runs the recommended chain up to the plan boundary | as `/sc:issue --claim <N> --pipeline full`: the agent runs the whole recommended chain, no commit | as `full` plus push and `/sc:pr-submit --monitor 3` | In review; the Status moves Ready to In progress when the worker begins (section 14.11) |
+| Implement | `/sc:implement` on the issue's existing tasklist (section 14.7) | No: `src/superclaude/commands/implement.md` has no `--unattended` mode, so level `none` ends `implement_level_none` and starts nothing (section 14.3) | none (closed reason `implement_level_none`) | agent writes `continue.md`, the coordinator sends `/sc:implement <tasklist path>` (section 14.6) | agent runs `/sc:implement` itself (alone, or after the plan step of the chain) | as `full` plus the regression gate, one commit, push and `/sc:pr-submit --monitor 3` | In review |
+| Debug | `/sc:troubleshoot` | Yes: `troubleshoot.md:169` | worker runs it **without `--fix`** | agent runs it **without `--fix`** (propose next steps, halt) | agent runs it **with `--fix`** (a remediation tasklist package, never an applied code change) | as `full` plus the regression gate, one commit, push and a pull request | In review |
+| Ready (issue 1057) | `/sc:recommend` picks the chain; the claim has no `--stage` | No: level `none` starts nothing | nothing (`ready_level_none`: a Pipeline is required) | as `/sc:issue --claim <N> --pipeline worktree`: the agent runs the recommended chain up to the plan boundary | as `/sc:issue --claim <N> --pipeline full`: the agent runs the whole recommended chain, no commit and no push (the meaning of `full` is in section 14.4) | as `full` plus the regression gate, one commit, push and `/sc:pr-submit --monitor 3` | In review; the Status moves Ready to In progress when the worker begins (section 14.11) |
 
 None of the five commands is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:23`: `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:spawn`, `/sc:sweep`, `/sc:swarm-wizard`, and `/sc:pr-submit` while decision D3 holds). Research, Spec, Plan and Debug each have an `## Unattended mode` section at the line shown, so no alternative is needed for them; Implement has none, which is why level `none` ends `implement_level_none` (section 14.3). `/sc:pr-submit` is never a worker command: at level `full submit` the launched agent runs it in its own top-level session, as D3 allows.
 
@@ -184,6 +184,8 @@ Stated limits of the actor rule:
 
 Levels: none, worktree, full, full submit. Stages: research, spec, plan, implement, debug. At levels none and worktree every stage runs only its own command and the run ends `In review`. At levels full and full submit the chains are: research alone; spec, plan, implement; plan, implement; implement alone; debug alone. The Status moves Research, Spec, Plan, Implement as each step starts and ends `In review` at completion. The sentence "the stage command never runs `/sc:implement` or `/task`" now holds only for the `plan` block at levels none and worktree; the implement stage, and the chains that reach it at level full or full submit, run `/sc:implement`.
 
+What the levels mean: `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value.
+
 ### 14.5 Progress files and the coordinator's moves
 
 All progress files are inside the issue's worktree, under `.dev/issues/<N>/`.

### docs/designs/sc-issue-command.md
diff --git aa/docs/designs/sc-issue-command.md b/docs/designs/sc-issue-command.md
index f0dcd3da5..f6da98543 100644
--- aa/docs/designs/sc-issue-command.md
+++ b/docs/designs/sc-issue-command.md
@@ -41,7 +41,7 @@ Every row is binding. "Owner" is the issue author's comments of 2026-10-30; "Com
 | B14 | Brainstorm and implement work after a claim runs on T1 or T2 by complexity. | Owner, 2026-10-30 14:15 |
 | B15 | Order of work for this feature: `/sc:design`, then `/sc:workflow`, then `/sc:implement` (the issue body's "before invoking Brainstorm" is superseded). | Coordinator brief carrying the owner instruction |
 | B16 | After `next-steps.md` is written and both comments are posted, the claim creates (or reuses) an Orca worktree `issue-<N>` and copies `.dev/issues/<N>/` into it. Orca is required (`E-ORCA-REQUIRED`); every later failure is a warning and the claim stays a success. | Owner, 2026-11-05; `docs/designs/sc-issue-claim-pipeline-flag.md` |
-| B17 | Launch levels through `--pipeline`: `worktree` (default, plans and waits for approval), `full` (also implements, no commit or push), `none` (no worktree and no agent; amended 2026-11-08, it was "worktree only, no agent" before every worktree needed an agent; amended 2026-11-17, the claim still makes no worktree and no agent, and a coordinator that owns the issue may then create the worktree and start a worker, see "Coordinator handoff for `--pipeline none`" in `src/superclaude/commands/issue.md`). For `worktree` and `full` the agent starts behind the ccsession shim through `orca agent launch --surface terminal`. Amended 2026-11-18: the default is now `full` for a person who types the command, and the issue watcher always passes `--pipeline none`. Amended 2026-11-18 (second): the default is now picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; an explicit `--pipeline` always wins; the issue watcher always passes `--pipeline none`). | Owner, 2026-11-05; `docs/designs/sc-issue-claim-pipeline-flag.md` |
+| B17 | Launch levels through `--pipeline`: `worktree` (default, plans and waits for approval), `full` (also implements without a commit or a push; the full meaning is in `docs/designs/issue-watcher-status-pipelines.md`, section 14.4), `none` (no worktree and no agent; amended 2026-11-08, it was "worktree only, no agent" before every worktree needed an agent; amended 2026-11-17, the claim still makes no worktree and no agent, and a coordinator that owns the issue may then create the worktree and start a worker, see "Coordinator handoff for `--pipeline none`" in `src/superclaude/commands/issue.md`). For `worktree` and `full` the agent starts behind the ccsession shim through `orca agent launch --surface terminal`. Amended 2026-11-18: the default is now `full` for a person who types the command, and the issue watcher then passed `--pipeline none` (it now passes the Pipeline value of the issue with its `--stage`, see `src/superclaude/commands/issue.md`). Amended 2026-11-18 (second): the default is now picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; an explicit `--pipeline` always wins; the issue watcher passes the `--pipeline` value of the issue's Pipeline field with the `--stage` of its Status). | Owner, 2026-11-05; `docs/designs/sc-issue-claim-pipeline-flag.md` |
 | B18 | `--submit` (with `--pipeline full` only) turns on the commit, the push of a feature branch and `/sc:pr-submit --monitor 3`. Nothing merges at any level; humans only review and merge. | Owner, 2026-11-05; `docs/designs/sc-issue-claim-pipeline-flag.md` |
 
 ## 3. Corrections to the issue text

### tests/commands/test_issue_command.py
diff --git aa/tests/commands/test_issue_command.py b/tests/commands/test_issue_command.py
index 9593c029e..913745877 100644
--- aa/tests/commands/test_issue_command.py
+++ b/tests/commands/test_issue_command.py
@@ -248,7 +248,8 @@ def test_claim_outputs_and_examples_cover_the_new_flags():
 
 def test_default_level_is_for_a_person_and_the_watcher_stays_explicit():
     text = _text()
-    assert "always passes `--pipeline none`" in text
+    assert "always passes `--pipeline none`" not in text
+    assert "it passes the `--pipeline` value of the issue's Pipeline field" in text
     assert "/sc:issue --claim 302 --pipeline worktree" in text.splitlines()
     assert "an explicit `--pipeline` always wins" in text
     assert "`refs/claim.md`" in text

### tests/skills/test_issue_protocol.py
diff --git aa/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 164b587e5..1e05f2794 100644
--- aa/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2494,3 +2494,43 @@ def test_continue_md_is_written_only_for_a_ready_open_handoff():
         "print the stored reason and say that a person settles the record first"
         in wave8
     )
+
+
+_FULL_SENTENCE = (
+    "`full` also implements without a commit or a push: it runs every step of "
+    "`next-steps.md` through the last one, including `/sc:implement` when the chain "
+    "reaches it, ignores the `Plan boundary` line, makes no pull request and does not "
+    "waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` "
+    "and nothing else is staged; `full` with `--submit` adds the regression gate, one "
+    "commit, a push of the feature branch and a pull request through "
+    "`/sc:pr-submit --monitor 3`, and never merges."
+)
+_MANUAL_VS_WATCHER = (
+    "Manual versus watcher: the steps of a manual claim come from the recommended "
+    "chain and its level may be picked from the issue; the steps of a watcher claim "
+    "come from the stage table and its level is the Pipeline value."
+)
+_FULL_FILES = (
+    SKILL,
+    COMMANDS / "issue.md",
+    REFS / "chains.md",
+    REFS / "claim.md",
+    ROOT / "docs/designs/issue-watcher-status-pipelines.md",
+)
+
+
+def test_the_full_sentence_and_the_manual_versus_watcher_sentence_are_in_five_files():
+    for path in _FULL_FILES:
+        text = _text(path)
+        assert _FULL_SENTENCE in text, path.name
+        assert text.count(_MANUAL_VS_WATCHER) == 1, path.name
+    assert _FULL_SENTENCE.count("one local commit") == 0
+
+
+def test_the_full_sentence_is_not_in_the_launch_prompt_and_no_stale_full_text_remains():
+    # publication tokens stay in the submit block of the launch prompt only
+    assert _FULL_SENTENCE not in _text(TEMPLATES / "launch-prompt.md")
+    for stale in ("one local commit", "also implements, no commit or push"):
+        for base in (ROOT / "src", ROOT / "docs"):
+            for path in base.rglob("*.md"):
+                assert stale not in path.read_text(encoding="utf-8"), (stale, path)

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
