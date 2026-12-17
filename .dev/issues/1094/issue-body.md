<!-- /sc:issue bug template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Bug Summary

Coordinators receive host-wide terminal, worktree and inbox listings without a mandatory project filter in the worker contract or coordinator launch prompt. One coordinator read another project's worker and relayed its question as its own project's.

## Environment (OS, version)

- OS: Not known yet
- Version: Not known yet

## Current Behavior

Observed 2026-12-02 (coordinator COORD-IronClaude, Run run_194a4f5c4a71):

1. `orca terminal list` has no project filter (its options are --worktree, --limit and --include-visual-layouts). It returned terminals of IronClaude and Ironeye together. The coordinator's screen monitor and sweep selected terminals by title ("issue-") only, so it read the issue 13 worker of the Ironeye project and relayed that worker's plan-approval question to the owner as if it were IronClaude's. The owner asked "Why are you getting information from a totally different project?"
2. `orca worktree ps` is host-wide as well: it lists worktrees of Coder, IronClaude, IronOrca, Ironbrain, Ironeye and others (counted 2026-12-02: Coder 4, IronClaude 21, IronOrca 1, Ironbrain 4, Ironeye 4, orchestrator-sandbox 2, 6 with no project).
3. `orca orchestration inbox` is host-wide: of the last 200 messages, 123 belonged to the coordinator's own Run and 77 to five other Runs (run_20a750dbf442 3, run_34f08f297142 5, run_3c5063203944 26, run_915328e33d9a 5, run_dd8c944cbc84 38). Every message carries a run_id field, so a filter by the bound Run is possible.
4. `orca orchestration worker-list` takes `--run <run_id>`, and `/sc:sweep` reads only the Runs and the checkout it is given, so those two are scoped. The sweep text of `src/superclaude/core/WORKER-CONTRACT.md` names one worker-list, one prompt-wait listing (`worktree ps --agent-wait`) and one stat per worker contract path, with no project filter for the prompt-wait listing, and the standing launch prompt rendered by `/usr/local/bin/coordinator-ensure` (the Coder template, Coder issue 516) says nothing about scope.
5. The rule that a coordinator does not monitor, relay for, resume or start another project's sessions exists (WC-16 person-started sessions are never messaged; WC-18 and the routing guide keep cross-project supervision unchanged) but nothing tells a coordinator how to avoid seeing them, and nothing stops it.

Workaround: the screen monitor and sweep now keep only terminals whose worktree path starts with the project's own worktree folder, and the inbox monitor keeps only messages whose run_id equals its Run. A memory note records the rule.

## Expected Behavior

Wanted: the contract and the launch prompt state a mandatory project scope for every listing a coordinator reads (terminals, worktrees, inbox, prompt-wait): filter by the coordinator's own Run (run_id) for messages and by the project's worktree folder (or repo id) for terminals and worktrees; a coordinator that sees another project's session ignores it, and the only way to ask another project anything is the read-only peer question of WC-18. Add a test that pins the wording. The launch prompt lives in the Coder template, so the Coder part is a separate change filed by the owner or the Coder coordinator; this issue records what that prompt must say.

## Steps to Reproduce

1. On a host with multiple projects, inspect the coordinator's unfiltered terminal, worktree and inbox listings and select issue-titled terminals without filtering by project.
2. Observe that a terminal from another project can be read and its question relayed as belonging to the coordinator's project, as in observation 1.

## Impact Assessment (Severity, Blast Radius)

- Severity: high — a coordinator can read and relay another project's session content and misattribute its work.
- Blast Radius: coordinators sharing a host and projects represented in its listings; actual confidentiality boundaries are not established by this pass.

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

- `src/superclaude/core/WORKER-CONTRACT.md:129` on `origin/integration` specifies the liveness sweep including the prompt-wait listing; `:322` and `:326` state WC-16 and WC-18, and `:353` applies WC-18 to issue pipeline duties. WC-18 permits a read-only peer question without cross-project supervision.
- `src/superclaude/core/HOW-WE-WORK.md:367` describes Orca coordination and its sweep.
- `tests/skills/test_worker_contract.py:25` defines `RULE_PHRASES`, a suitable pattern for pinning contractual wording.
- `src/superclaude/skills/sc-sweep-protocol/SKILL.md:15` delegates sweep reads to the CLI; `src/superclaude/cli/sweep/commands.py:64` validates checkout roots and `:87` validates Run IDs.
- `/usr/local/bin/coordinator-ensure:37` contains the Coder-owned standing prompt, which names the project but does not state listing filters.
- Codegraph: index_state=fresh, checked_at=2026-12-02T18:34:49Z; degraded: graph:unlisted. MCP lookup tools and Auggie were unavailable; this quick pass used Grep and Read. The contract was read from `origin/integration`; other files were read from the checkout.

## Related Issues

Related, not confirmed duplicates: #725 (read-only peer questions), #1091 (peer-question follow-up), #757 (external coordinator sweep), #761 and #777 (coordinator pipeline gaps), #716 (coordinator features), #980 (terminal asks), #801 (coordinator limits), #781 (contact agents). Related open pull request: #1087.

## Priority

Medium: degraded behaviour with a workaround. A coordinator can read and relay another project's sessions, but the sessions all belong to the same owner on one host and no data loss or confidentiality breach was established; the workaround (filter by the coordinator's own Run and worktree folder) is applied in the coordinator's own scripts. Assumption: project scope is an intended boundary, so if the owner treats it as a confidentiality boundary the level is Urgent (security exposure).

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Add the mandatory project-scope rule to `src/superclaude/core/WORKER-CONTRACT.md` and the Orca coordination section of `src/superclaude/core/HOW-WE-WORK.md`, outside machine-read tables. Require Run filtering for messages, project worktree folder or repo ID filtering for terminals and worktrees including prompt-wait, ignoring other-project sessions, and preserve the WC-18 peer-question exception.
- Step 2: Pin the wording in `tests/skills/test_worker_contract.py` and cover the routing guide in `tests/core/test_how_we_work_routing_table.py`; the test must fail if the scope clause is removed. Keep `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` in step with the source guide.
- Step 3: Record what the Coder launch prompt must say using the same scope requirements. The Coder change is separate and is not made in this repo issue. Edit source first, then run `make sync-dev`; never stage `.claude/`.

Assumption: wording and regression tests can establish the rule without changing the sweep CLI in this issue.

## Test plan

- Tests to add or change: wording tests in `tests/skills/test_worker_contract.py` and `tests/core/test_how_we_work_routing_table.py`; demonstrate that deleting the scope clause makes the pin fail.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync`.
- How a reviewer verifies: run the targeted test files with `uv run pytest tests/skills/test_worker_contract.py tests/core/test_how_we_work_routing_table.py`, then the regression gate; all must pass, and the removal check must fail as expected. Assumption: the test environment has the project's dependencies installed.

<!-- sc:issue:create template=issue-bug-simple -->
