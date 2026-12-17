## Feature Summary

Cut the start-up context that every Claude Code session on this fleet pays before its first answer. Five ranked parts were measured and brainstormed one by one. A low-risk set of changes saves about 2.4 percent of the whole token bill; a second, owner-gated set saves a further 3.6 percent (5.99 percent in total, not the sum of the per-part figures because the parts overlap).

## Problem Statement

Measured on 2026-11-24 over all 12,753 Claude Code transcripts on this host (2,177 main sessions, 10,576 subagent sessions, 299,350 real turns, 12.4 billion cost units): a session carries a median of about 75,000 tokens of start-up context (10th percentile 28,383, 90th 99,498) before it does any work, and the median session lasts only 9 turns. The start-up context is **26.3 percent of the whole bill** (28.1 percent in subagent sessions). Every 10,000 tokens removed saves about 3.6 percent of the bill. The bill that counts is every work session in every worktree, not the coordinator.

Breakdown of the start-up context (Claude models count 2.72 characters per token, other models about 4.5, so the same text is 1.5 to 1.7 times larger on Claude). The five largest parts we can change, by fleet mean tokens per session (share of the whole bill if the part were removed entirely, a ceiling and not a plan):

| Rank | Part | Mean tokens | Bill share | Owner of the change |
|---|---|---|---|---|
| 1 | Artifact tools (Artifact, ArtifactComments, ArtifactData; harness-added, median 16,219 tokens where present; only 4 direct publishes in 27 days, all from main sessions) | 7,912 | 3.15% | harness; agent frontmatter and a settings switch |
| 2 | Project `CLAUDE.md` (27,339 characters, loaded whole in 8,450 sessions) | 6,521 | 2.15% | this repo |
| 3 | Our skills and commands listing entries (capped by the harness at about 30,000 characters) | 4,952 | 1.85% | settings |
| 4 | User `~/.claude/CLAUDE.md` and the Bash inspection policy that subagents receive twice | 4,805 | 1.61% | this repo, installed template |
| 5 | Custom agent prompt bodies (subagents only; includes a 13,100-character memory block added to six agents that never use it) | 4,478 | 1.83% | this repo |

Other sizable parts, not part of this issue: Playwright plugin tools 1.46 percent, Pragmatic output style 1.55 percent, built-in core tools 1.26 percent (harness-fixed).

## User Story

As the owner paying for the fleet, I want the start-up context of every session trimmed where it can be done with little or no behavior risk, so that the same work costs fewer tokens, and so that each cut is test-pinned and can be rolled back.

## Proposed Solution

Preference stated by the owner: spend more tokens if that means less risk. So the plan is two sets. Nothing in the first set removes a rule, a tool a session needs, or a reviewer's input.

**SAFE set (about 2.38 percent of the bill; 1.99 percent if the next install of the core `CLAUDE.md` is untrimmed):**

1. Tests first: one table-driven `tests/agents/test_agent_frontmatter_policy.py` (accepts a superset in `disallowedTools`, pins agent bodies by hash in the PR diff, keeps the four existing agent-roster tests) and `tests/core/test_project_claude_md_absolute_rules.py` (sha256 pins of the five ABSOLUTE RULE sections plus the worktree section, key-phrase checks, a size ratchet).
2. One combined agent-frontmatter change in this order: (a) delete `memory: project` from `rf-qa`, `rf-qa-qualitative`, `rf-analyst`, `rf-assembler`, `rf-team-lead`, `rf-task-executor` (keep it on `rf-task-builder` and `rf-task-researcher`, the only agents that ever wrote memory); (b) ONE merged `disallowedTools` line on the 20 agents that have no `tools:` allowlist, Artifact trio first (`Artifact, ArtifactComments, ArtifactData`), and `Skill` added only after a live first-request check and never on `debate-orchestrator`, `merge-executor` or `quality-engineer`.
3. Trim the project `CLAUDE.md` in two stages with every rule untouched: stage 1 removes 7,400 characters (Core Architecture, Testing with PM Agent, Core Development Principles, MCP Server Integration, Development & Installation, Package Information, the "Required Commands" block, the plugin-system note) and archives them verbatim in `docs/developer-guide/technical-architecture.md`; stage 2 condenses a further 2,500 characters (Project Structure, Development Workflow, Plugin Override).
4. Lower the skills-listing cap with `"skillListingBudgetFraction": 0.006` in the tracked `.claude/settings.json` (IronClaude checkouts only), after a pilot in an untracked `.claude/settings.local.json` or with `claude --settings` shows the listing block falls from about 30,025 to about 18,000 characters (accept 17,000 to 19,000) with every skill name still listed. Descriptions of the 22 skills are not rewritten and `skillListingMaxDescChars` is not used; hiding flags are rejected.
5. Stop sending the Bash inspection policy twice to subagents: `freshness-subagent-start.sh` reads `agent_type` and skips its copy only when every condition holds (type is `general-purpose` or has an installed agent file; no `omitClaudeMd: true`; not Explore or Plan; `~/.claude/CLAUDE.md` contains the exact import line; the policy file is readable). Any doubt prints the full copy as today. Then trim the codegraph paragraph of `src/superclaude/core/CLAUDE.md` (about 560 bytes kept, `pgrep` warning kept) before the next install.

**GATED set (owner decision and a live test first; a further 3.61 percent):**

6. `"enableArtifact": false` at user level (after a disposable-session test; 2.91 percent after step 2b).
7. `omitClaudeMd: true` on read-only reviewers, Tier 1 (`confidence-calibrator`, `implement-retry-adviser`, `audit-scanner`, `audit-validator`, `audit-analyzer`, `audit-comparator`: 0.14 percent) after a proof run, Tier 2 (`evidence-validator`, `reflect-reviewer`, `troubleshoot-analyst`, `reuse-auditor`: 0.29 percent) only after the seeded-defect A/B below. Both tiers keep the hook's policy copy.
8. Narrow the allowlists of `rf-qa`, `rf-qa-qualitative`, `rf-analyst` (drop `Skill`, later `Agent`, `Team*`): 0.34 percent.

Full per-part positions, risk registers, cross-examination outcomes, the union calculation and the owner questions are in the sections below.

## Acceptance Criteria

- [ ] `tests/agents/test_agent_frontmatter_policy.py` and `tests/core/test_project_claude_md_absolute_rules.py` exist and pass; the four existing agent-roster tests still pass unchanged.
- [ ] A disposable subagent's first request (in its transcript) shows the three Artifact tools absent for the 20 agents and still present for a general-purpose subagent.
- [ ] The six rf agents have no `memory: project` line; `git diff -U0` shows exactly six deleted lines; rf-qa's system prompt falls by about 13,100 characters.
- [ ] The project `CLAUDE.md` median falls from about 27,270 to about 20,000 characters (stage 1) and about 17,400 (stage 2); the hash test passes; the archive contains the removed text.
- [ ] The cap pilot proves the listing block is 17,000 to 19,000 characters, every skill and command name is listed, `/sc:brainstorm` loads its protocol, and start-up tokens fall by about 4,000 on a Claude model; only then is the key committed.
- [ ] The hook prints one policy copy for listed agent types and the full copy for Explore, Plan, `omitClaudeMd` agents, unknown types, missing `agent_type` and malformed JSON.
- [ ] After release, re-running the measurement scripts on later sessions shows the fleet bill falling by 1.99 to 2.38 percent (SAFE set), with no rise in these regression counts: `git add -f` on `.claude`, `gh pr create` without `--repo`, `git worktree add`, `orca worktree create` without `--agent`, hardcoded `src/superclaude` paths.
- [ ] Each gated item ships only after its stated proof and an owner "yes" in chat.

## Out of Scope

Rewriting ABSOLUTE RULE prose; nested `CLAUDE.md` files for rules; the Playwright plugin, the Pragmatic output style and the `pragmatic-subagent.js` and Ponytail hook texts (kept out of this release); RTK and Headroom (measured at 0.07 to 0.45 percent with cache risk, not recommended); whole-conversation cache re-writes (about 3.1 percent, cause unknown, a separate read-only investigation); shorter model output; rewriting the 22 skill descriptions; any harness-fixed part.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/agents/*.md` (20 agents with no `tools:`; six rf agents with `memory: project`) and the mirror `plugins/superclaude/agents/`
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md` (project file, 27,339 characters) and `docs/developer-guide/technical-architecture.md` (archive)
- `.claude/settings.json` (tracked; the only tracked file under `.claude/`)
- `src/superclaude/hooks/scripts/freshness-subagent-start.sh` and `tests/hooks/test_freshness_subagent_start_policy.py`
- `src/superclaude/core/CLAUDE.md` and `src/superclaude/core/BASH_INSPECTION_POLICY.md`
- New tests: `tests/agents/test_agent_frontmatter_policy.py`, `tests/core/test_project_claude_md_absolute_rules.py`, `tests/skills/test_listing_invocability.py`
- Existing tests that read these files: `tests/agents/test_tavily_tool_parity.py`, `test_codegraph_rosters`, `test_workflow_reviser_readonly`, `tests/cli/reflect/test_reviewer_readonly_tools`, `test_issue_worker_agents`, `tests/unit/test_cli_install.py`, `tests/core/test_claude_md_worktree_rule.py`

## Related Issues/PRs

@@RELATED@@

## Priority

Medium: a planned feature with a measured saving of about 2.4 percent of the bill (SAFE set), no data loss and no broken gate (Priority rule set, Medium trigger "a planned feature").

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: master (rebase onto `origin/master` before pushing; the PR is opened with `/sc:pr-submit --monitor 3`, which targets the fork only).

Commands, in order: `/sc:workflow` on this issue, then `/sc:implement` per PR below, then `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."` for each. Edit under `src/superclaude/` and run `make sync-dev` and `make verify-sync`; never stage `.claude/` mirrors (only `.claude/settings.json` is tracked).

Steps, in order:

- Step 1 (PR 1, tests only): add the two new test files; confirm the existing agent tests pass.
- Step 2 (PR 2, combined agent frontmatter): delete `memory: project` on six rf agents; add one merged `disallowedTools` line on the 20 no-tools agents (Artifact trio now; `Skill` after the live first-request check); mirror in `plugins/superclaude/agents/`. Gate: a disposable subagent shows the tools gone.
- Step 3 (PR 3, project `CLAUDE.md` stage 1): move 7,400 characters verbatim to the archive doc with one pointer line.
- Step 4 (PR 4, stage 2): condense 2,500 more characters.
- Step 5 (PR 5, hook and core file): the `agent_type` hook change with tests, plus the codegraph paragraph trim; ships through the Coder template (owner decision 7).
- Step 6 (pilot, then PR 6): run the cap pilot in a disposable session; commit `skillListingBudgetFraction` to `.claude/settings.json` only on a pass.
- Step 7 (gated, one at a time, each on an owner "yes"): `enableArtifact:false` after its live test; `omitClaudeMd` Tier 1 after its proof run, Tier 2 after the A/B; rf allowlist narrowing.
- Rollback for every step: `git revert`, `make sync-dev`, reinstall; the cap is reverted by deleting the key (live reload); `enableArtifact` by deleting the key or the `/config` Artifacts row.

## Test plan

- Tests to add or change: the three new test files listed under Components Affected; extend `tests/hooks/test_freshness_subagent_start_policy.py` (general-purpose with and without the import, `omitClaudeMd: true`, Explore, Plan, unknown type, missing `agent_type`, malformed JSON, `pgrep` warning kept). Seeded-defect A/B for Tier 2 reviewers and rf-qa (design in the rank 5 section below: 7 agents, 13 runs each, 91 runs, about 15 million cost units, never Opus).
- Regression gate: `uv run pytest tests/core tests/skills tests/agents tests/hooks tests/audit tests/cli/reflect tests/unit/test_cli_install.py -q`, then the full `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies: run the hash test; `git diff -U0` on agent files shows only frontmatter lines; for each gate read the first request in a disposable session's transcript (tools absent, listing block length, one policy copy); after release re-run `s8_detail.py`, `agent_cost3.py`, `recent.py` and compare against the baseline numbers in the findings below.

