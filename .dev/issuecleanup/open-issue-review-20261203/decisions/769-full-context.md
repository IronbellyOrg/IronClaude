# Issue 769 full hand-off context: Trim Startup token costs

Written 2026-12-03, read-only research (nothing written to GitHub, nothing pushed, no worktree created). Repo: IronbellyOrg/IronClaude. Issue: https://github.com/IronbellyOrg/IronClaude/issues/769 (OPEN, label enhancement, assignee ironbelly, created 2026-11-24, last updated 2026-12-02). Always pass `--repo IronbellyOrg/IronClaude` to gh.

Facts checked on 2026-12-03 against `origin/integration` (head 806810a3a, PR 1117) and `origin/master` (head e20e8cce6, PR 911). The repo default branch is `integration` (checked with `gh repo view`; PR 824 merged 2026-11-24 made that so). Re-check before you cite any of it.

Note on inputs: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/relevance/769.md` does NOT exist (the relevance folder has no 769 file). The classify file exists and is summarised in section 9.

---

## 1. One-paragraph summary

Every Claude Code session on the fleet pays a start-up context (median about 75,000 tokens, 26.3 percent of the whole bill, measured over 12,753 transcripts on 2026-11-24). The issue plans a SAFE set (about 2.38 percent of the bill) and a GATED set (a further 3.61 percent). The owner answered all 12 decisions. The live pilots ran on 2026-11-25. One pull request shipped (PR 862, agent files only, merged 2026-11-26). Everything else is not done: the two policy test files, the project CLAUDE.md trim, the hook and core template trim, the installer change, and the after-release re-measurement.

---

## 2. Issue body (summary)

Body is 62,822 characters. Sections: Feature Summary, Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected, Related Issues/PRs, Priority (Medium), Fix approach, Test plan, then a long "Findings and recommendations" block in collapsed details sections (fleet measurement method, the five brainstorms, union calculation), then "Owner decisions, ranked" and "UNVERIFIED". The body text is still the 2026-11-24 original; it was never edited to reflect later decisions (for example it still says the cap goes in the tracked `.claude/settings.json`, which decision 2 and 7 superseded). Local copy of the original body: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/769/issue-body.md`.

Ranked start-up parts (fleet mean tokens per session, share of bill if removed entirely):
1. Artifact tools (Artifact, ArtifactComments, ArtifactData): 7,912 tokens, 3.15 percent.
2. Project `CLAUDE.md` (27,339 characters): 6,521 tokens, 2.15 percent.
3. Our skills and commands listing entries: 4,952 tokens, 1.85 percent.
4. User `~/.claude/CLAUDE.md` plus the Bash policy sent twice to subagents: 4,805 tokens, 1.61 percent.
5. Custom agent prompt bodies (subagents only, includes a 13,100 character memory block on six rf agents): 4,478 tokens, 1.83 percent.

Proposed solution, SAFE set:
1. Tests first: `tests/agents/test_agent_frontmatter_policy.py` (table driven, accepts a superset in `disallowedTools`, pins agent bodies by hash, keeps the four existing roster tests) and `tests/core/test_project_claude_md_absolute_rules.py` (sha256 pins of the five ABSOLUTE RULE sections plus the worktree section, key phrase checks, a size ratchet).
2. One combined agent frontmatter change: (a) delete `memory: project` on six rf agents (keep on rf-task-builder and rf-task-researcher); (b) one merged `disallowedTools` line on the 20 agents with no `tools:` list, Artifact trio first, `Skill` only after a live first-request check and never on debate-orchestrator, merge-executor or quality-engineer.
3. Trim the project CLAUDE.md in two stages with every rule untouched: stage 1 removes about 7,400 characters (Core Architecture, Testing with PM Agent, Core Development Principles, MCP Server Integration, Development & Installation, Package Information, the Required Commands block, the plugin system note) and archives them verbatim in `docs/developer-guide/technical-architecture.md`; stage 2 condenses about 2,500 more (Project Structure, Development Workflow, Plugin Override).
4. Lower the skills listing cap with `skillListingBudgetFraction: 0.006` after a pilot.
5. Stop sending the Bash inspection policy twice to subagents: `freshness-subagent-start.sh` reads `agent_type` and skips its copy only when every condition holds (type is `general-purpose` or has an installed agent file; no `omitClaudeMd: true`; not Explore or Plan; `~/.claude/CLAUDE.md` has the exact import line; policy file readable); any doubt prints the full copy. Then trim the codegraph paragraph in `src/superclaude/core/CLAUDE.md` (about 560 bytes kept, `pgrep` warning kept).

GATED set: `enableArtifact: false` at user level after a live test (2.91 percent); `omitClaudeMd: true` on read-only reviewers (Tier 1 and Tier 2); narrow rf allowlists (drop `Skill`, later `Agent`, `Team*`).

Acceptance criteria (8 checkboxes, all unchecked on the issue): the two test files exist and pass; disposable subagent first request shows the three Artifact tools absent for the 20 agents and present for general-purpose; six rf agents lack `memory: project`; project CLAUDE.md median falls to about 20,000 (stage 1) then about 17,400 (stage 2) characters with archive and hash test; cap pilot proves 17,000 to 19,000 characters and about 4,000 token saving before the key is committed; hook prints one policy copy for listed agent types and the full copy for Explore, Plan, `omitClaudeMd` agents, unknown types, missing `agent_type`, malformed JSON; after release the measurement scripts show the fleet bill falling 1.99 to 2.38 percent with no rise in regression counts (`git add -f` on `.claude`, `gh pr create` without `--repo`, `git worktree add`, `orca worktree create` without `--agent`, hardcoded `src/superclaude` paths); each gated item ships only after its proof and an owner yes in chat.

Out of scope: rewriting ABSOLUTE RULE prose, nested CLAUDE.md files, Playwright plugin, Pragmatic output style and hook texts, RTK and Headroom, whole conversation cache rewrites (about 3.1 percent, separate investigation), shorter model output, rewriting the 22 skill descriptions.

Related issues named in the body: 757, 766, 767, 575, 580.

---

## 3. All 16 comments in order (all by ironbelly)

Comment links use the prefix `https://github.com/IronbellyOrg/IronClaude/issues/769#issuecomment-`.

| # | When (UTC) | Link id | Content |
|---|---|---|---|
| 1 | 2026-11-24 19:15 | 7141833777 | Decisions 1 and 2 |
| 2 | 2026-11-24 19:16 | 7141858374 | Decision 7 |
| 3 | 2026-11-24 19:18 | 7141894180 | Decision 3 |
| 4 | 2026-11-24 19:18 | 7141908004 | Decision 4 |
| 5 | 2026-11-24 19:22 | 7142010788 | Decision 5 |
| 6 | 2026-11-24 20:18 | 7143350522 | Decision 6 and 5b |
| 7 | 2026-11-24 22:03 | 7145745982 | Backlog review (Complex, XL, P2, seven plan steps) |
| 8 | 2026-11-24 22:04 | 7145770390 | `integration` reset to master |
| 9 | 2026-11-25 03:55 | 7152361396 | Decision 8 |
| 10 | 2026-11-25 04:21 | 7152772079 | Decision 9 |
| 11 | 2026-11-25 04:40 | 7153064737 | Decision 10 |
| 12 | 2026-11-25 04:56 | 7153301423 | Pilot: SubagentStart `agent_type` |
| 13 | 2026-11-25 04:58 | 7153330439 | Pilot: Artifact removal |
| 14 | 2026-11-25 05:00 | 7153361540 | Pilot: listing cap, BMad, lazy loading |
| 15 | 2026-11-25 06:10 | 7154519960 | Pilot: reviewer before and after |
| 16 | 2026-11-26 05:10 | 7183242262 | Pointer to findings file in PR 861 |

Comment 16 points at `https://github.com/IronbellyOrg/IronClaude/blob/05ef7aac089e545ac78c7bf098df05bef6f5c8ed/.dev/issuecleanup/g7/769/findings.md` (part of PR 861; the path does not exist in the Coordinator working tree).

### Owner decisions 1 to 12, quoted from the issue comments and the local ledger

Source of the quotes: the issue comments above and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/769/decisions.md` (the ledger the agent kept; it holds the owner's exact words where the comments paraphrase).

**Decision 1, Artifacts (2026-11-24, comment 7141833777).** Owner: "No, we do not use or plan to use artifacts." Comment text: "Turning them off (`"enableArtifact": false`) is approved in principle. It ships only after a live test in a disposable session: the first request must show the three Artifact tools absent, and a normal session must show them back. The agent-file step (`disallowedTools` on the 20 agents) goes first." Memory copy: `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/no-artifacts-owner-2026-11-24.md` (its line "Decisions 2 to 12 are still open" is stale; they were all answered by 2026-11-25).

**Decision 2, settings scope (2026-11-24, comment 7141833777).** Owner: "User File". Comment: "user file (`~/.claude/settings.json`, all projects). This applies to `enableArtifact` and to the skills-listing cap `skillListingBudgetFraction`, so the cap reaches every project (about 1.07 percent standalone instead of 0.72, unverified estimate)."

**Decision 3, omitClaudeMd on read-only reviewers (2026-11-24, comment 7141894180).** Owner: "Yes, both tiers, ensure comprehensive testing is done to compare before and after for performance, quality of output and token savings." Tier 1: confidence-calibrator, implement-retry-adviser, audit-scanner, audit-validator, audit-analyzer, audit-comparator. Tier 2: evidence-validator, reflect-reviewer, troubleshoot-analyst, reuse-auditor. Pass rules: same verdict in 90 percent of pairs (100 percent where control says FAIL); every planted defect found as often as the weakest control; false positives at most control max plus 1; wall clock, turns and tool calls no worse than control plus control-against-control spread; both tiers keep the hook policy copy; a failed pair blocks that agent only; never Opus.

**Decision 4, one combined agent PR (2026-11-24, comment 7141908004).** Owner: "combined". Order: table test, then `memory: project` deleted on six rf agents, then one merged `disallowedTools` line on the 20 no-tools agents (`Skill` only after its live check), then `omitClaudeMd` last, only for agents whose pair has passed.

**Decision 5, CLAUDE.md branch text and Orca project id (2026-11-24, comment 7142010788).** Part A owner: "integration branch is still valid." Part B owner: "This is not the project's ID, github:IronbellyOrg/IronClaude is the project ID." Stage 1 must not delete the integration workflow text, and must rewrite the Orca paragraph to say the project id is `github:IronbellyOrg/IronClaude`, with the ban on Orca link flags (`--issue`, `--pr`) kept until Orca shows the fork id. The Orca misregistration became issue 780 (follow-up 2, owner: yes), now CLOSED. PRs 872 (merged 2026-11-26) and 914 (merged 2026-11-27) already edited that Orca paragraph in the project CLAUDE.md, so part B may already be done; check the current paragraph before stage 1.

**Decision 5b / follow-up 1, integration branch (2026-11-24, comment 7143350522, then 7145770390).** Owner: "Rebase integration on master, fix the PR rule and the pr-submit base." Then owner: "yes reset integration to master". Done at 22:04Z: `origin/integration` force-pushed from 141e97fec to master f2894fc44 (lease pinned). Then PR 824 (merged 2026-11-24 23:25) made `integration` the default branch and changed the CLAUDE.md PR rule and fallback base. Result file: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/769/default-branch-result.md`. So the project CLAUDE.md branch wording is now mostly resolved; its listed follow-ups (L1 guard still lists only master and main, which is issue 825; release tooling assumes master, issue 826 now closed).

**Decision 6, BMad skills (2026-11-24, comment 7143350522).** Owner: "Name only." 46 BMad skills get `skillOverrides` `"name-only"`, written by the installer. **Superseded:** the pilot showed it saves nothing and the owner then said yes to dropping it (see "Owner answers 2026-11-25 13:54" below). Lazy loading by exact name is not possible (pilot).

**Decision 7, how user-file settings get written (2026-11-24, comment 7141858374).** Owner: "installer". `superclaude install` writes `enableArtifact` and `skillListingBudgetFraction` into `~/.claude/settings.json`, ships through the Coder template, must merge keys without overwriting other settings and keep existing user values unless told otherwise. Both keys wait for their live tests. Never specified: whether the installer replaces a value the user already set, and whether there is an opt-out. THIS IS THE ONE GENUINELY OPEN DESIGN POINT.

**Decision 8, archive (2026-11-25, comment 7152361396).** Owner: "Yes". Removed stage 1 text (about 7,400 characters) moves verbatim to `docs/developer-guide/technical-architecture.md` under "Moved from CLAUDE.md", with one pointer line left in CLAUDE.md, and a test that the archive holds every removed section.

**Decision 9, install template trims (2026-11-25, comment 7152772079).** Owner: "Yes", both. Trim the codegraph paragraph of `src/superclaude/core/CLAUDE.md` to about 560 bytes (keep the `pgrep` warning and the pointer to `~/.claude/CODEGRAPH.md`) and trim the routing table cell by about 1,000 bytes, before the next install. Ships in the hook PR with a test that the `pgrep` warning stays.

**Decision 10, drop Skill from three rf agents (2026-11-25, comment 7153064737).** Owner: "yes". `rf-qa`, `rf-qa-qualitative`, `rf-analyst`, each only after passing the same before-and-after comparison. Shipped in PR 862 for all three (see section 5).

**Decision 11, who runs the live pilots.** No separate comment records an answer. The owner said "dispatch all in parallel" and the pilots were run by dispatched workers on 2026-11-25 (ledger: "pilots dispatched on the owner's go"). Treat as answered by action: pilots were run by supervised workers in disposable pilot worktrees. A new agent should not re-ask this.

**Decision 12, accept one prompt-cache rebuild.** Answered in chat 2026-11-25 13:54 UTC (ledger, recorded by COORD-IronClaude): "Decision 12, accept one prompt-cache rebuild, ship settings as one rollout: YES."

**Owner answers 2026-11-25 13:54 UTC (chat, ledger only, not a comment on the issue).** Owner's words: "769 open decisions - yes to all". Applied: (1) rerun rf-qa-qualitative with 10 more pairs: YES; (2) put the repo rules into evidence-validator, audit-validator, audit-comparator, reflect-reviewer and rerun: YES; (3) drop BMad name-only (decision 6 superseded): YES; (4) decision 12, accept one prompt-cache rebuild, ship settings as one rollout: YES. Not covered by that answer: any push, PR or GitHub post; Opus use.

So the "decisions 11 and 12 style points" the classify file calls open are in fact answered (11 by action, 12 explicitly). The only points still without an answer are in section 8.

---

## 4. Pilot results (2026-11-25, Claude Code 2.1.332, model claude-sonnet-5-5, no Opus)

Full results in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/769/`:

1. **agent_type hook** (`pilot-agent-type-hook-result.md`, comment 7153301423): PASS. `agent_type` arrives as `general-purpose`, `Explore`, `Plan`, or the agent name; payload keys: agent_id, agent_type, cwd, hook_event_name, prompt_id, session_id, transcript_path. Proposed script passes 35 of 35 tests; same tests fail exactly the 5 skip cases on today's script. Finding: under heavy load (load average 272) the real hook was cancelled for Explore and Plan (registered timeout 1 second), so for them the hook is the only source of the policy and a fragile one; whether to raise the timeout is a separate, undecided choice. The patch and test file live in the pilot worktree scratch folder `/home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook/.dev/eval-workspaces/769-pilot-agent-type-hook/` (files `subagent-start-skip-duplicate-policy.patch`, `freshness-subagent-start.new.sh`, `test_subagent_start_skip_policy.py`); check whether that worktree still exists before relying on it.
2. **Artifact switch** (`pilot-artifact-switch-result.md`, comment 7153330439): PASS, interactive only. `enableArtifact:false` removed all three tools (45,808 characters) from the main session and general-purpose subagent: 15,531 fewer first-request tokens. `disallowedTools` on a custom agent removed them from that agent only (15,766 tokens saved); general-purpose in the same session kept them. Adding `Skill` to `disallowedTools` removed the whole skills listing (30,070 characters to 0). A later session without the setting had the tools back. Headless `claude -p` never carries the three tools, so a headless check would give a false pass. Not tested: the key in the real `~/.claude/settings.json` (the pilot used `--settings`).
3. **Listing cap** (`pilot-listing-cap-result.md`, comment 7153361540): `skillListingBudgetFraction: 0.006` PASS: 30,153 to 18,155 characters (60.2 percent), 200 of 200 names kept, 20 most-called entries keep descriptions, `/sc:brainstorm` loads its protocol, first request -3,713 tokens in two pairs. Not tested: one command calling another command under the cap. BMad name-only saves nothing (10 of 47 entries had a description; globs unsupported). `user-invocable-only` and `off` both block exact-name calls, so no lazy-by-name mode exists.
4. **Reviewer before and after** (`pilot-reviewer-ab-result.md`, comment 7154519960): `omitClaudeMd` is honoured but failed the owner's pass rules for all 10 agents. Five lose quality on the one defect only CLAUDE.md defines: confidence-calibrator 5/5 to 4/5, implement-retry-adviser 5/5 to 2/5, audit-scanner 5/5 to 0/5, audit-analyzer 5/5 to 1/5, troubleshoot-analyst 5/5 to 0/5. Four keep quality but take more turns (evidence-validator, audit-validator, audit-comparator, reflect-reviewer, which doubles turns and costs 38 percent more over a run). reuse-auditor borderline. Start-up saving 18,160 to 18,169 tokens per subagent. Drop-Skill: PASS for rf-qa and rf-analyst; rf-qa-qualitative missed by 0.4 turns (later passed with 10 pairs, per PR 862). Limits: n = 5 pairs; fixtures written by Sonnet helpers; the binary was replaced mid-run; 169 valid runs, 12.8 million cost units.

Follow-up reruns (2026-11-25, owner yes to all): numbers are quoted in the PR 862 body (the report file `.dev/status-reports/20261125-769-reruns.md` named in that PR is not present in the Coordinator working tree or on origin/integration; treat PR 862's body as the record).

---

## 5. PR 862 (merged)

PR https://github.com/IronbellyOrg/IronClaude/pull/862, "perf(agents): trim agent start-up tokens (Refs #769)". Branch `feat/769-agent-frontmatter-trim`, base `integration`. Merged 2026-11-26 11:16:04Z, merge commit ad9e5f4c4bbdba59bfb641d3cbd1a70d865e6840. 49 files: 18 plugin mirror agent files, 30 `src/superclaude/agents/` files, and `tests/skills/test_worker_contract.py` (+48 lines).

What it changed:
- rf-qa, rf-analyst, rf-qa-qualitative: dropped the `Skill` tool (about 11,500 fewer first-request tokens each; no control run ever called Skill).
- evidence-validator, audit-validator, audit-comparator: added a 3 rule "Repo Rules" block plus `omitClaudeMd: true` (5 pairs each, PASS; first request about 57 to 63 percent smaller; cost per run -19 to -33 percent).
- Deleted the unused `memory: project` line on rf-qa, rf-qa-qualitative, rf-analyst, rf-assembler, rf-team-lead, rf-task-executor (kept on rf-task-builder and rf-task-researcher; confirmed still true on origin/integration).
- Added `disallowedTools: Artifact, ArtifactComments, ArtifactData` to the 20 agents with no `tools:` line (backend-architect, business-panel-experts, debate-orchestrator, devops-architect, frontend-architect, learning-guide, merge-executor, performance-engineer, pm-agent, python-expert, quality-engineer, refactoring-expert, repo-index, requirements-analyst, root-cause-analyst, security-engineer, self-review, socratic-mentor, system-architect, technical-writer), mirrored into `plugins/superclaude/agents/` (the plugin mirror diff shows 18 of the 20 files, not debate-orchestrator or merge-executor; check whether those two have no plugin copy or were missed).
- `tests/skills/test_worker_contract.py`: six new lines classified read-only, because the Repo Rules prose names `git add` and `gh pr create` in order to forbid them.

Left out on purpose: reflect-reviewer unchanged (with rules plus omitClaudeMd it failed on performance only: turns 2.2 to 3.0 versus limit +0.33, tool calls 5.2 to 5.4 versus limit +0; owner has not accepted the extra turns). confidence-calibrator, implement-retry-adviser, audit-scanner, audit-analyzer, troubleshoot-analyst, reuse-auditor get no `omitClaudeMd`.

Limits stated in the PR: only 5 of the 10 requested new rf-qa-qualitative pairs ran; controls for the three omitClaudeMd agents are the pilot's same-day controls; fixtures were written by Sonnet helpers; the Repo Rules block names `src/superclaude/` (rule 3) so a grep for `src/superclaude` in agent files now hits it.

Other PRs found for "769": PR 911 (release merge integration into master, merged 2026-11-26), PR 872 and PR 914 (docs(claude-md) Orca project id, refs #780, merged 2026-11-26 and 2026-11-27), PR 824 (default branch to integration, merged 2026-11-24). Open PRs with "Refs #769": none. Other issues mentioning 769: 825 (L1 guard does not protect integration, OPEN), 780 (CLOSED), 826 (release path from integration to master, CLOSED), 916 (explicit model line on agent files, CLOSED; touches the same agent files), 572 (evaluate all rf and other agents, OPEN; overlaps the rf allowlist work), 1030, 1103, 801, 716, 647, 354 (not material).

---

## 6. Branch state

- `git branch -a --list '*769*'` shows only `remotes/origin/feat/769-agent-frontmatter-trim`. There is no local branch.
- `git log origin/feat/769-agent-frontmatter-trim`: d2316eda2 "fix(agents): tighten rules 2 and 3 of the Repo Rules block (Refs #769)"; c0ef9d308 "fix(agents): keep the static-reference exception in the Repo Rules block (Refs #769)"; aa94db67a "fix(agents): mirror the Artifact disallowedTools line into the plugin agent copies (Refs #769)"; 125e03473 "perf(agents): trim agent start-up tokens (Refs #769)"; then base 6011aaa18 (PR 851 merge).
- The branch is fully merged: it is an ancestor of both `origin/integration` and `origin/master` (master got it through release PR 911). Nothing is ahead of integration. Do not reuse this branch; new work needs a fresh branch from `origin/integration`.
- Branch names follow `<login>/issue-<N>[-<words>]`, 24 characters max (see project CLAUDE.md "Names").

---

## 7. Files under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/769/`

| File | Purpose |
|---|---|
| `decisions.md` | The owner decision ledger (decisions 1 to 10, follow-ups, integration reset, pilot summary, the 2026-11-25 13:54 "yes to all" answers). Read this first. |
| `issue-body.md` | The 62,824 byte issue body as created (original, never updated). |
| `head.md`, `tail.md` | Body parts used by `build_body.py` (header and tail of the issue text). |
| `build_body.py` | Script that assembled `issue-body.md` from `head.md`, the findings and `tail.md`. |
| `description.md` | The description given to `/sc:issue --create` (owner's command and the measurement summary). |
| `flags.md` | Flags decision: mode feature, type core, issue type Feature, complexity Simple, quick depth. |
| `complexity-field.json` | Complexity field payload (Simple); the backlog review later set Complex. |
| `draft-notes.md` | Draft notes (no new material, no contradictions). |
| `scout.md` | issue-worker-t3 scout report with possible duplicates (767, 590, 766, 765, 757, 575, 580). |
| `comment.md` | Text of the integration reset comment (comment 8). |
| `default-branch-result.md` | Result of the default branch change to integration (PR 824), with deviations and follow-ups. |
| `pilot-agent-type-hook-result.md` | Pilot result: SubagentStart `agent_type` and the 35 test matrix. |
| `pilot-artifact-switch-result.md` | Pilot result: `enableArtifact:false` and `disallowedTools`. |
| `pilot-listing-cap-result.md` | Pilot result: listing cap, BMad name-only, lazy loading. |
| `pilot-reviewer-ab-result.md` | Pilot result: omitClaudeMd and drop-Skill before and after comparison. |

Related folders (not under 769): fleet measurements and brainstorm sources are in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/` (including `2-project-claude-md/union_savings.py` and `scripts/s8_detail.py`, `agent_cost3.py`, `recent.py` named as the re-measurement scripts); the review files are in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/` (classify, decisions, evidence, edits, issue-matrix.tsv).

---

## 8. What is DONE and what is NOT DONE (checked on origin/integration 2026-12-03)

### DONE (shipped, with evidence)
- Six `memory: project` lines deleted on rf-qa, rf-qa-qualitative, rf-analyst, rf-assembler, rf-team-lead, rf-task-executor. Evidence: PR 862; `git grep 'memory: project'` on origin/integration lists only rf-task-builder.md and rf-task-researcher.md.
- `disallowedTools: Artifact, ArtifactComments, ArtifactData` on 20 agents (src and plugin mirror), PR 862. The exact first-request transcript check for all 20 agents was not repeated per agent (the pilot proved the mechanism on one custom agent); this is the classify file's "partly".
- `Skill` dropped from rf-qa, rf-analyst, rf-qa-qualitative (PR 862, owner decision 10).
- `omitClaudeMd: true` plus Repo Rules block on evidence-validator, audit-validator, audit-comparator (PR 862; `git grep omitClaudeMd` on origin/integration lists exactly those three).
- All four pilots done and posted (comments 12 to 15).
- `integration` reset to master and made the default branch (PR 824); CLAUDE.md PR rule and pre-PR checks now base on `integration`; Orca project id paragraph reworked by PRs 872 and 914 (issue 780 closed).
- Owner decisions 1 to 12 all recorded (see section 3).

### NOT DONE (each with the files to touch)
1. **Two policy test files** (nothing exists on origin/integration or master):
   - `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/agents/test_agent_frontmatter_policy.py`: table driven; each agent's required `disallowedTools` superset, which agents may carry `memory: project` (only rf-task-builder, rf-task-researcher), which carry `omitClaudeMd` (only the three) and that the Repo Rules block stays on those; pins agent bodies by hash; the four existing roster tests must still pass unchanged (`tests/agents/test_tavily_tool_parity.py`, `test_codegraph_rosters`, `test_workflow_reviser_readonly`, `tests/cli/reflect/test_reviewer_readonly_tools`, `test_issue_worker_agents`). Agents changed after PR 862 (issue 916 added model lines) must be accounted for.
   - `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/core/test_project_claude_md_absolute_rules.py`: sha256 pins of the five ABSOLUTE RULE sections plus the worktree section of the project CLAUDE.md, key phrase checks, and a size ratchet. Pin current text (the Orca paragraph was edited by PR 872 and 914). An existing related test is `tests/core/test_claude_md_worktree_rule.py`.
   - This needs no live run and is the safe next PR (the classify file's next_action).
2. **Project CLAUDE.md trim in two stages with verbatim archive.** File: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md` (29,163 bytes on origin/integration, 28,919 on master; the target is about 20,000 characters after stage 1 and about 17,400 after stage 2). Archive: `docs/developer-guide/technical-architecture.md` exists but has no "Moved from CLAUDE.md" section yet (grep found none), so append there. Stage 1 sections to move verbatim: Core Architecture, Testing with PM Agent, Core Development Principles, MCP Server Integration, Development & Installation, Package Information, the Required Commands block, the plugin system note; leave one pointer line; add a test that the archive holds every removed section (decision 8). Stage 1 must keep the integration Git Workflow text and keep the ban on Orca link flags. Stage 2 condenses Project Structure, Development Workflow, Plugin Override. The CLAUDE.md has grown since the baseline (rules added), so re-measure first. This file is read by every session in this repo, so the trim needs the owner's proof gates and an owner yes; the archive and hash test come first. Stage 1 should also pair with the rule in memory "Rebase on master before PR": rebase onto the current base before pushing.
3. **Hook `agent_type` change** in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/freshness-subagent-start.sh` (no `agent_type` handling there today; it only has `POLICY_FILE="$HOME/.claude/BASH_INSPECTION_POLICY.md"`), with tests in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/hooks/test_freshness_subagent_start_policy.py` (exists). Start from the pilot patch and its 35 tests (section 4). Open sub-choice: the hook timeout of 1 second was cancelled under load for Explore and Plan; not decided whether to raise it. Hook registration changes also touch the plugin mirror and `src/superclaude/cli/install_hooks.py` pin tests.
4. **Codegraph paragraph trim and routing table cell trim** in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/CLAUDE.md` (14,320 bytes; the codegraph paragraph is the block between `SUPERCLAUDE_CODEGRAPH_BEGIN` and `SUPERCLAUDE_CODEGRAPH_END` at about line 29; the routing table cell is the codegraph row near line 133). Cut to about 560 bytes, keep the `pgrep -f 'codegraph\.js (init|index)'` warning and the pointer to `~/.claude/CODEGRAPH.md`; add a test that the `pgrep` warning stays. Ships in the hook PR (decision 9). Possible conflict: the codegraph paragraph is a marker-delimited managed block, so check the installer code that rewrites that block and its tests (`tests/unit/test_cli_install.py`) before editing.
5. **Installer PR** (decisions 2, 7, 12): make `superclaude install` merge into `~/.claude/settings.json` the key `skillListingBudgetFraction: 0.006` (pilot passed; one still-untested point is a command calling another command under the cap) and `enableArtifact: false` (pilot passed with `--settings`; the real user-file test and the owner's interactive "first request shows tools absent, normal session shows them back" check is still to be done in a disposable interactive session). BMad name-only is DROPPED (owner yes 2026-11-25), so no `skillOverrides` write. Files: `src/superclaude/cli/install_hooks.py` already does an additive atomic merge into `~/.claude/settings.json` with a backup (`settings.json.bak.<ISO-8601>`) and refuses a malformed file; reuse that pattern rather than writing a new one. Tests in `tests/unit/test_cli_install.py` and `tests/cli/test_install_hooks.py`. Ships through the Coder template (memory "IronClaude updates via Coder": template-only). Settle first the two open design points: does the installer replace a value the user already set (decision 7 says keep existing user values unless told otherwise, which is the default reading) and is there an opt-out. Nothing of this exists in src, tests or `.claude/settings.json` today.
6. **Remaining omitClaudeMd tiers after paired tests.** Not added and currently blocked: confidence-calibrator, implement-retry-adviser, audit-scanner, audit-analyzer, troubleshoot-analyst (lose quality), reflect-reviewer (turns over limit), reuse-auditor (borderline). Only worth doing if the owner wants a Repo Rules block put into more agents and a rerun of the paired harness (the pilot harness is in the pilot worktrees and the eval workspace folders under `.dev/eval-workspaces/`; models never Opus unless the owner or a pipeline calls for it). Each agent ships only on its own pass and an owner yes. Expected value is small (the 0.43 percent union estimate fell out of the plan).
7. **rf allowlist narrowing beyond Skill** (drop `Agent`, `Team*`): gated, 0.34 percent, not started; overlaps issue 572.
8. **Post-release re-measurement.** Re-run `s8_detail.py`, `agent_cost3.py`, `recent.py` and `union_savings.py` (under `.dev/issues/757/worker-brainstorm/startup-trim/`) on sessions after the release and compare with the baselines in the issue body; check the regression counts named in the acceptance criteria. Needs real later sessions; the latest release is the merge in PR 911, so enough data may exist now for the agent file part; the settings part waits for the installer PR.
9. **Issue housekeeping:** the issue body still shows the original plan and unchecked boxes; the `Skill` first-request check and the full 20 agent transcript check are not documented. Any edit to the issue or a comment is a GitHub write and needs the owner.

### Owner decisions still open
- Decision 7 sub-points: replace-or-keep an existing user value, and an opt-out for the installer. Not answered anywhere.
- Hook timeout (1 second) for Explore and Plan: raise or not.
- Whether to put a Repo Rules block plus `omitClaudeMd` on reflect-reviewer anyway (owner has not accepted the extra turns) and whether to run more paired tests for the other six agents.
- Approval of each gated item (`enableArtifact:false` write, omitClaudeMd per agent) as an explicit owner "yes" in chat, after its proof. The in-principle approval for Artifacts exists (decision 1) but the "shipping" yes waits for the real-file live test.
- Decisions 11 and 12 are NOT open (see section 3). Decision 6 (BMad) is superseded by the 2026-11-25 yes.

---

## 9. Classify file (summary)

`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/classify/769.md`: progress `partly_merged`, size L, kinds code, tests, docs, live_evidence, owner_decision, live_evidence_only no. Criteria: test files not delivered; Artifact removal for 20 agents partly (PR 862; Sonnet only); six rf agents no memory line delivered; project CLAUDE.md trim not delivered (29,163 bytes); cap pilot partly (pilot done, key not written); hook `agent_type` not delivered; after-release measurement live evidence needed; gated items partly (PR 862 shipped three omitClaudeMd agents and Skill drops; enableArtifact false, BMad name-only, installer merge not shipped). Its `next_action`: open the next PR for the two test files and project CLAUDE.md trim stage 1, which need no live run. My check agrees with it. The "blockers: decisions 11 and 12 open" line is out of date; both are answered (section 3). Its "BMad name-only not shipped" is correct but that step is now dropped, not pending.

---

## 10. Constraints for the resuming agent

- Never stage `.claude/` mirrors. Edit `src/superclaude/...` (and the `plugins/superclaude/` mirror where the repo keeps one), run `make sync-dev` then `make verify-sync`. The only tracked `.claude/` file is `.claude/settings.json`. If `git add` needs `-f` on a `.claude/` path, stop.
- Installed primitives must not tell agents to read `src/superclaude/...` paths. Note PR 862's Repo Rules block names `src/superclaude/` only to forbid it. Run `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` and justify each hit.
- The project CLAUDE.md is read by every session in this repo (and its ABSOLUTE RULE sections are load-bearing). A trim needs the proof gates in the issue: the hash test and the archive test first, then the owner's yes. Keep every ABSOLUTE RULE section byte-identical; the stage 1 Orca paragraph and Git Workflow need care (decision 5).
- UV only: `uv run pytest`, never bare `python`. Regression gate from the issue: `uv run pytest tests/core tests/skills tests/agents tests/hooks tests/audit tests/cli/reflect tests/unit/test_cli_install.py -q`, then full `uv run pytest`, `make lint`, `make verify-sync`. Known unrelated failures: two tests in `tests/cli/eval/test_claude_process_adapter.py` when `ruff` is missing from the venv.
- PRs: open only through `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."`, always against `IronbellyOrg/IronClaude`, base `integration`. Verify the returned URL is `https://github.com/IronbellyOrg/IronClaude/pull/N`. Never touch SuperClaude-Org upstream. Never pass Orca `--issue` or `--pr` flags. Never merge (owner merges). Memory "PR after implement, standing": after `/sc:implement` finishes and the scope check passes, push with `/sc:pr-submit --monitor 3`.
- `.dev/tasks/` is always staged (`git add .dev/tasks`); the project root `artifacts/` is never staged.
- Worktrees only through Orca with an agent (`orca worktree create --name issue-769-<words> --base-branch origin/integration --agent claude --prompt "..."`), never raw `git worktree add`, never the EnterWorktree tool. Branch `<login>/issue-769[-words]`, 24 characters max.
- Never Opus as a silent default (memory "Never default to Opus"); pilots ran Sonnet only. Live model runs that are part of an approved plan need no cost go (memory "Live model runs in a plan are approved"); flips and gated settings still need an owner yes.
- Owner approvals are given in chat or by dashboard, never by file. Do not post to GitHub (issue or PR comment) without the owner's go.
- Settings key rollout: owner decision 12 says ship `skillListingBudgetFraction` and `enableArtifact` as one rollout (one cache rebuild accepted). The "No Artifacts" memory says do not publish artifacts in this fleet; this very hand-off must stay a plain file.
- Suggested PR order: (1) the two test files (plus the archive test once stage 1 exists); (2) project CLAUDE.md stage 1 with archive; (3) hook `agent_type` change plus codegraph and routing cell trim; (4) installer PR for the two settings keys after a real-file live test in a disposable interactive session; (5) CLAUDE.md stage 2; (6) optional further omitClaudeMd and allowlist work; (7) re-measurement report.
