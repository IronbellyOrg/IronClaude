# Owner decisions for issue 769 (given in chat, recorded by the agent)

## 2026-11-24, decision 1: Artifacts

Owner answer: "No, we do not use or plan to use artifacts."

Meaning: publishing pages is off for person-started and worker sessions. Step 6 of the plan (`"enableArtifact": false` at user level) is approved in principle. It still ships only after its live test in a disposable session (the first request must show all three Artifact tools absent, and a normal session must show them back). Step 2b (`disallowedTools` on the 20 agents) goes ahead as the first, lower-risk step.

Decisions 2 to 12 are still open.

## 2026-11-24, decision 2: settings scope

Owner answer: "User File". The settings keys go in `~/.claude/settings.json` (all projects), not the tracked project `.claude/settings.json`. Effect: the skills-listing cap reaches every project (about 1.07 percent standalone instead of 0.72, UNVERIFIED model) and `enableArtifact: false` sits in the same file. Because `~/.claude/settings.json` is not in the repo, these keys ship through the installer or by hand on the owner's machine, not by a PR to `.claude/settings.json`. How the installer would write them is still open (decision 7).

Decisions 3 to 12 are still open.

## 2026-11-24, decision 7: how the user-file settings get written

Owner answer: "installer". `superclaude install` writes `enableArtifact` and `skillListingBudgetFraction` into `~/.claude/settings.json`, and the change ships through the Coder template. It needs a small, tested installer change (merge the keys, never overwrite other settings, keep existing user values unless told otherwise). Both keys still wait for their live tests before the installer writes them. Not yet specified: whether the installer overwrites a key the user already set, and whether it supports a way to opt out.

Decisions 3 to 6 and 8 to 12 are still open.

## 2026-11-24, decision 3: omitClaudeMd on read-only reviewers

Owner answer: "Yes, both tiers, ensure comprehensive testing is done to compare before and after for performance, quality of output and token savings."

Approved in principle: Tier 1 (confidence-calibrator, implement-retry-adviser, audit-scanner, audit-validator, audit-analyzer, audit-comparator) and Tier 2 (evidence-validator, reflect-reviewer, troubleshoot-analyst, reuse-auditor). Condition set by the owner: a before-and-after comparison on three measures, performance, quality of output and token savings. This replaces the earlier plan of a proof run for Tier 1 and a seeded-defect test for Tier 2 only: both tiers get the full comparison, and neither ships until it passes.

Test design (to be built into the plan, not yet run):
- Arms: control (today's agent file) against variant (same body, only `omitClaudeMd: true` added), paired copies named `ab-<agent>-ctl` and `ab-<agent>-var` in a scratch checkout; the real agents stay untouched.
- All 10 agents, not 7. Fixtures: 3 planted defects and 1 clean decoy per agent (a rule violation only a CLAUDE.md defines, a wrong citation among 8 file:line claims, a spec deviation with one authorised expansion). Audit agents get matching audit fixtures.
- Repetitions: 5 per arm plus 3 control-against-control for noise, 13 runs per agent, 130 runs. Never Opus; both arms on the same model, same hour; drop pairs served by different models.
- Quality: same verdict in 90 percent of rep pairs and 100 percent where control says FAIL; every planted defect found as often as the weakest control run; false positives at most control maximum plus 1; a rule-violation defect the control finds 5 of 5 is found 5 of 5.
- Performance: wall-clock time, turn count and tool-call count per run, variant no worse than control plus noise (control-against-control spread).
- Token savings: first-request start-up tokens and total cost units per run from the transcripts, using the fleet measurement scripts; expected drop 7,700 to 13,900 tokens per session.
- Both tiers keep the hook's policy copy. Any failed pair blocks that agent only; the others may ship.

Decisions 4 to 6 and 8 to 12 are still open.

## 2026-11-24, decision 4: one combined agent-frontmatter PR

Owner answer: "combined". All agent-file changes go in one pull request, in the agreed order: the table test first, then `memory: project` deleted on six rf agents, then one merged `disallowedTools` line on the 20 no-tools agents (Artifact trio now; `Skill` only after its live check), and `omitClaudeMd` last. Because `omitClaudeMd` is gated on its own per-agent comparison (decision 3), the combined PR carries the first parts and the `omitClaudeMd` lines are added to it only for agents whose pair has passed, or in a follow-up PR if the comparison finishes after the merge.

Decisions 5, 6 and 8 to 12 are still open.

## 2026-11-24, decision 5: CLAUDE.md branch text and Orca project id

Owner answers:
- Part A: "integration branch is still valid." The Git Workflow text (lines 290 to 297 and the Orca worktree examples at 335 and 341 of the project CLAUDE.md) stays. Stage 1 does not delete it. Open follow-up: the same file's pull request rule bases on `master` (and says rebase on `origin/master`), while the Git Workflow section says branch from and merge to `integration`. The two need one agreed wording. Evidence at 2026-11-24: origin/integration is 2 commits ahead and 33 behind master; the last pull request merged into it on 2026-11-19; the last five merged to master on 2026-11-24.
- Part B: "This is not the project's ID, github:IronbellyOrg/IronClaude is the project ID." My earlier recommendation to keep the paragraph "because it is true today" was wrong: I had checked only that Orca still prints `github:superclaude-org/superclaude_framework` in `orca worktree current --json` (confirmed again on 2026-11-24), not that it is the project's identity. That output is Orca's wrong registration, not the project id. Stage 1 therefore rewrites the paragraph instead of keeping or deleting it: the project id is `github:IronbellyOrg/IronClaude`; Orca currently registers this checkout under the upstream id (a registration fault, not the project's identity); the ban on Orca link flags (`--issue`, `--pr`) stays until Orca shows the fork's id. Not decided: whether to file the Orca misregistration as its own issue.

Decisions 6 and 8 to 12 are still open.

## 2026-11-24, follow-up 2 (owner: yes)

Orca misregistration filed as issue 780.

## 2026-11-24, decision 6: BMad skills

Owner answer: "Name only." The 46 BMad skills get `skillOverrides` value `"name-only"` (names stay listed, descriptions leave the listing). Estimated saving about 400 tokens per session, 0.15 percent, probably less once the listing cap is lowered. Written to the user settings file by the installer (decisions 2 and 7). Per the Claude Code docs, plugin skills are not affected by `skillOverrides`.

Owner question: can the skills be loaded lazily, callable when asked for but costing no tokens until used? Answer (docs page https://code.claude.com/docs/en/skills, first 100,000 of 121,231 characters read): skill bodies are already lazy (only the rendered SKILL.md enters the conversation on invocation). Only the listing costs tokens. No documented mode gives zero listing and model-callable by name: `name-only` keeps the name; `user-invocable-only` and `disable-model-invocation: true` remove Claude's entry, and `off` blocks even full-name invocation. Skills below a subdirectory are not listed until Claude touches files there (nested skills). Whether `user-invocable-only` also blocks a Skill-tool call by exact name is UNVERIFIED; a disposable-session test settles it.

## 2026-11-24, follow-up 1: integration branch

Owner answer: "Rebase integration on master, fix the PR rule and the pr-submit base." Meaning: feature work goes through `integration`; the PR rule in the project CLAUDE.md and the base in `/sc:pr-submit` change from `master` to `integration`.

Attempt, 2026-11-24, read-only (nothing pushed): `origin/integration` is `141e97fec7bc0cc5cfe9995bd2e328f428fccf4d`; it is 2 commits ahead of master (the 6.1.0 release merge `f7dcf031d` and `141e97fec`, pull request 667 "post-release sync", which is not in master as the same patch) and 33 behind. Replaying 667 onto `origin/master` conflicts in three files: `CHANGELOG.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/user-guide/agents.md`. No push was made. Open pull request 762 has base master; no open pull request has base integration; `integration` is not protected.

## 2026-11-24, integration reset (owner: "yes reset integration to master")

Done at 22:04Z: `origin/integration` force-pushed from `141e97fec7bc0cc5cfe9995bd2e328f428fccf4d` to `origin/master` `f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9`, with a lease pinned to the old id (the branch was unchanged, no open pull request targeted it). It is now 0 ahead and 0 behind master. The dropped commit (pull request 667 "post-release sync") stays reachable through that pull request's merge record; its head commit is `e02fd8337ffaa28ab063af2fdc23861b8b94e0cc`. Still to do: change the PR rule in the project CLAUDE.md and the base in `/sc:pr-submit` to `integration` (one pull request, not started).

## 2026-11-25, decision 8: archive for removed CLAUDE.md text

Owner answer: "Yes". Text removed from the project CLAUDE.md in stage 1 (about 7,400 characters) is moved verbatim to `docs/developer-guide/technical-architecture.md` under a heading "Moved from CLAUDE.md", with one pointer line left in CLAUDE.md. A test checks the archive contains every removed section.

Decisions 9 to 12 are still open: 9 (codegraph paragraph and routing-table cell trims), 10 (drop Skill from rf-qa, rf-qa-qualitative, rf-analyst), 11 (who runs the live pilots), 12 (accept one prompt-cache rebuild).

## 2026-11-25, decision 9: install-template trims

Owner answer: "Yes", both. Trim the codegraph paragraph of `src/superclaude/core/CLAUDE.md` to about 560 bytes (keep the `pgrep` warning and the pointer to `~/.claude/CODEGRAPH.md`) and trim the routing-table cell by about 1,000 bytes, before the next install. Ships in the hook pull request with a test that the `pgrep` warning stays.

Decisions 10 to 12 are still open.

## 2026-11-25, decision 10: drop Skill from three rf agents

Owner answer: "yes". Drop the `Skill` tool (and with it the skills listing) from `rf-qa`, `rf-qa-qualitative` and `rf-analyst`. Gated: it joins the combined agent PR for an agent only after that agent passes the same before-and-after comparison (quality, speed, tokens) as decision 3. Saving about 6,600 to 11,000 tokens per session, about 0.3 percent of the bill (overlaps the listing cap).

Decisions 11 and 12 are still open.

## 2026-11-25, pilot results (agents dispatched on the owner's go, "dispatch all in parallel")

- pilot-agent-type-hook: PASS (general-purpose arrives as `general-purpose`; patch and 35 tests). Finding: hook cancelled for Explore and Plan under load (timeout 1 second).
- pilot-artifact-switch: PASS (interactive only; headless `claude -p` never carries the tools). `enableArtifact:false` saves 15,531 tokens per main session; `disallowedTools` on a custom agent saves 15,766; adding Skill removes the 30,070-character listing.
- pilot-listing-cap: cap 0.006 PASS (30,153 to 18,155 characters, -3,713 tokens); BMad name-only saves nothing (recommend dropping, owner to confirm); `user-invocable-only` and `off` block exact-name calls, so no lazy-by-name mode exists.
- pilot-reviewer-ab (decisions 3 and 10, owner's condition: comprehensive before-and-after testing): `omitClaudeMd` is honoured, but FAILS the owner's pass rules for all 10 agents. Five lose quality on the one defect only CLAUDE.md defines (confidence-calibrator, implement-retry-adviser, audit-scanner, audit-analyzer, troubleshoot-analyst); four keep quality but take more turns (evidence-validator, reflect-reviewer, audit-validator, audit-comparator); reuse-auditor is borderline. Drop-Skill: PASS for rf-qa and rf-analyst, performance-only miss (0.4 turns) for rf-qa-qualitative. Consequence under decision 3's condition: `omitClaudeMd` is NOT added to any of the 10 agents; each failed pair blocks only that agent.

## Owner answers 2026-11-25 13:54 UTC (chat, recorded by COORD-IronClaude from that message)
- Owner's words: "769 open decisions - yes to all".
- Applied: (1) rerun rf-qa-qualitative with 10 more pairs: YES; (2) put the repo rules into evidence-validator, audit-validator, audit-comparator, reflect-reviewer and rerun: YES; (3) drop BMad name-only (decision 6 superseded): YES; (4) decision 12, accept one prompt-cache rebuild, ship settings as one rollout: YES.
- Not covered: any push, PR or GitHub post; Opus use.
