# Code analysis: coordinator project scope (#1094)

## Scope and method

Static `/sc:analyze` pass, without a depth flag, following the installed command's Discover, Scan, Evaluate, Recommend and Report flow. Targets: the worker contract, routing guide, sweep discovery and the installed coordinator launch prompt. The contract and sweep discovery were also read with `git show` from `origin/integration` at `94e9ca1a98d20e246655e4d9730222e899ec665b`; checkout files are older and their line numbers are distinguished below. No code, GitHub objects, settings or running sessions were changed.

Codegraph: index_state=fresh, checked_at=2026-12-02T18:39:48Z; degraded: graph:unlisted

Readiness used the guarded CLI status and version 1.6.2. Access: cli; worktree_root=/home/coder/workspaces/worktrees/IronClaude/Coordinator. Codegraph MCP lookup tools and Auggie were unavailable in this worker's tool list. Discovery and call-path confirmation therefore used Glob, Grep and Read. Historical session counts were not re-measured.

## Findings

### Medium — project-scope instructions are missing at the listing boundary

`src/superclaude/core/WORKER-CONTRACT.md:129` on origin/integration requires a worker list and `worktree ps --agent-wait` each sweep without describing a project filter. WC-16 at :324 prohibits messaging person-started sessions; WC-18 at :330-337 preserves a narrow read-only peer-question exception and explicitly forbids cross-project supervision. These restrictions do not specify how to reject foreign rows before reading a screen or relaying a question.

The checkout routing guide's Orca coordination section (`src/superclaude/core/HOW-WE-WORK.md:367-377`) delegates to the contract and requires the sweep but gives no listing filter. `/usr/local/bin/coordinator-ensure:38-42` names the project in its prompt but does not prescribe Run or project filters. The script itself does filter coordinator discovery by repoId/worktreeId (:62-74); that is not a filter instruction given to the launched coordinator.

Impact: accidental reading and misattribution across projects is plausible. No confidentiality boundary, current incident reproduction or data loss was established by this static pass. Priority remains Medium on the issue's workaround premise; security exposure would need a separate assessment.

### Medium — the issue incorrectly describes the sweep CLI as checkout-scoped

On origin/integration, `src/superclaude/cli/sweep/probes.py:1551-1562` seeds its paths with the checkout root and then adds every canonical path in `worktree ps`, without checking repository identity or project-folder membership. `collect` at :1578 calls the unfiltered listing; :1603-1611 reads worktrees and transcripts for those paths. The older checkout has the same behavior at :1308-1319 and :1335-1368. The Run-specific worker-list call is scoped, but the entire sweep is not limited to the supplied checkout.

Call path confirmed by source: commands.run -> probes.collect -> unfiltered worktree ps -> _worktree_paths -> _read_worktree / _read_transcripts. Checkout `tests/sweep/test_readonly.py:132-144` explicitly expects one git read for every reported worktree. This is evidence of current behavior, not a demonstrated project-isolation test.

Impact: filtering only the coordinator's direct terminal and inbox loops does not establish that the sweep report is project-scoped. The issue's assumption that documentation alone establishes the desired boundary needs an explicit scope decision; this pass does not authorize changing CLI behavior.

### Low — listed related PR #1087 is unrelated

Read-only PR metadata shows #1087 is OPEN, titled `fix(commands): restore agent frontmatter and guard command headers`. Its production changes are command frontmatter and its regression test, not coordinator scope or peer questions. It should not be presented as an implementation of this issue. Scout lists no relevant PR merged after issue creation.

## Recommendations and verification plan

1. Keep the requested repository change bounded to coordinator instructions and their wording tests: define the bound Run for inbox rows and verified project identity for terminal/worktree/prompt-wait rows before any content read or relay. Preserve WC-18 discovery of a peer coordinator as an explicit exception, not a general monitoring allowance.
2. Clarify whether project isolation of the sweep CLI is part of this issue or a separate follow-up. Do not describe `--root` as a project filter. If CLI behavior is included, add two-project fixtures proving foreign worktrees and transcript paths are excluded before reads, and preserve Run filtering and unknown-identity handling.
3. Keep the launch-prompt change in Coder ownership. Record the same requirements here; do not edit the installed script as the fix.
4. Extend the existing phrase pins in `tests/skills/test_worker_contract.py:25` and add routing-guide coverage in `tests/core/test_how_we_work_routing_table.py`. Check that deleting the new clause fails the tests. Keep the routing-guide plugin mirror aligned and source/dev sync verified.

Tests were not executed: this was a read-only accuracy and static-analysis pass. Existing incident details, the reported workaround, historical counts, and other related issue descriptions were not independently reproduced or exhaustively audited. There is no measured performance regression or confirmed confidentiality breach from this pass.
