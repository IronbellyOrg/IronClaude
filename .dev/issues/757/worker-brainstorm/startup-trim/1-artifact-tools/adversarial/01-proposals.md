# Wave 3 step 1: three proposals (written inline by one agent)

Disclosure: `/sc:brainstorm` normally spawns three agents (models sonnet and haiku requested). The owner authorised doing this step inline. One agent wrote all three proposals in separate sections, in the persona's voice, before any critique. No sub-agent ran, and no model other than the session's own was used.

## P1 architect (persona: architect, model label sonnet): "Switch it off at the source"
Set `"enableArtifact": false` in `~/.claude/settings.json` (documented off-switch; deny of `Artifact` as the alternative). Every session, main and subagent, loses all Artifact definitions. Ceiling 3.15 percent of the bill. Rollback: delete the key; settings reload live.
Claims: simplest, biggest, one line, uses the official switch, no repository code.
Admitted weakness: main sessions can no longer publish pages; it removes a capability the owner uses.

## P2 qa/risk reviewer (persona: qa, model label haiku): "Touch only what we own and only subagents"
Add `disallowedTools: Artifact, ArtifactComments, ArtifactData` to the 20 agent files in `src/superclaude/agents/` that have no `tools:` line (and the `plugins/superclaude/agents/` mirror), then `make sync-dev` and install. Main sessions and the built-in general-purpose subagent keep publishing. Saving only on our own agents' sessions (about 700 to 1,444 of 5,167 subagent sessions that carry the tools).
Claims: no capability lost for anything that publishes today; per-agent, reversible by git revert; official frontmatter field.
Admitted weakness: reaches at most a quarter of the cost; the biggest bucket (built-in general-purpose, 3,723 sessions) is untouched.

## P3 refactorer (persona: refactorer, model label sonnet): "Scope the switch to where publishing never happens"
Use the launch environment: `CLAUDE_CODE_DISABLE_ARTIFACT=1` only for sessions started as Orca workers, headless runs and gateway/non-Claude sessions (cannot publish anyway); person-started interactive sessions keep the tools. Subagents inherit the environment, so general-purpose subagents of those sessions are covered too. Needs a change in the launcher or Orca worker start, outside this repository's agent files.
Claims: removes cost where publishing is impossible or forbidden (WC-9 forbids outward actions by workers); keeps the owner's interactive publishing.
Admitted weakness: needs a launcher change in code we may not own; share of covered sessions is not measured; a mistaken scope would silently disable publishing for a session that needs it.
