---
topic: "Reduce the start-up token cost of the Artifact tool definitions (Artifact, ArtifactComments, ArtifactData) in Claude Code sessions on this host without breaking the sessions that publish pages; weigh risks first, accept more tokens for less risk"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-11-24
run_mode: unattended, inline (one agent played every role; no sub-agent was spawned)
---

# Seed Brief: artifact-tools start-up cost

Socratic dialogue was answered from the best available context (no person present; `--unattended`). Two batches (clarify, validate), written as question and answer.

## Problem Statement
Three harness tool definitions (Artifact, ArtifactComments, ArtifactData) are sent in full in the first request of most sessions. Measured: median 16,219 tokens where present (p10 10,690), fleet mean 7,912 per session, 3.15 percent of the whole bill (1.53 main + 1.62 subagent). They were called at most 8 times in at most 817,542 tool calls. Source: `.dev/issues/757/worker-brainstorm/startup-trim/00-breakdown.md`.

## Known Context (verified this run)
- Claude Code on this host: 2.1.331 (`claude --version`).
- `~/.claude/settings.json` has no `permissions` key; keys present: agentPushNotifEnabled, alwaysThinkingEnabled, claudeMdExcludes, effortLevel, enabledPlugins, env, extraKnownMarketplaces, hooks, model, modelSettings, outputStyle, skipDangerousModePermissionPrompt, statusLine, teammateMode, theme, verbose.
- Official docs (code.claude.com, fetched 2026-11-24) name four documented off-switches: `"enableArtifact": false` in a settings file (the `/config` Artifacts row writes it), `CLAUDE_CODE_DISABLE_ARTIFACT=1`, `Artifact` in `permissions.deny`, and the deprecated `"disableArtifact": true`. A bare tool name in `permissions.deny` "removes the tool from Claude's context entirely"; when tool search is active the definitions do not change, otherwise the definition is removed from the next request.
- Subagent frontmatter `disallowedTools` "removes tools from the inherited or specified set"; `tools` is an allowlist; if omitted the subagent inherits every tool.
- No deferred-tools list appears in any first request on this host (breakdown), so tool search is not deferring built-in tools here.
- 20 agents in `src/superclaude/agents/` have no `tools:` line (README.md excluded). Subagent transcripts by type: general-purpose 4,328 (a built-in, no file we own), our no-allowlist agents about 700 (merge-executor 239, debate-orchestrator 122, technical-writer 74, system-architect 59, requirements-analyst 54, quality-engineer 51, root-cause-analyst 39, python-expert 28, backend-architect 20, refactoring-expert 17, others fewer).
- Artifacts require a claude.ai login and the Anthropic API; sessions on API key, gateway token or cloud provider cannot publish (docs, Availability). Which host sessions are logged in is UNVERIFIED.

## Constraints
- Owner rule: risk first; fewer tokens only if risk is not higher.
- No silent loss of a safety guard, ABSOLUTE RULE, permission rule or verification step.
- Edit sources in `src/superclaude` then `make sync-dev`; installed primitives never name `src/superclaude` paths; `.claude/` copies never staged.
- Read-only for this run: no edits outside this folder.

## Success Criteria
- A ranked option set with saving per session and share of bill, risk register, rollback.
- One recommended path with exact files, tests and measurement.
- Owner decisions and UNVERIFIED items listed.

## Open Questions
- Does `enableArtifact:false` or `Artifact` in deny drop ArtifactComments and ArtifactData as well? (UNVERIFIED)
- Do subagents of a session honor a user-level switch? (docs imply in-process, UNVERIFIED)
- Which sessions on this host really publish pages? (owner knowledge; transcripts show 8 calls ever)
