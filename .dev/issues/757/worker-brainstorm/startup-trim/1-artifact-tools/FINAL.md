# Rank 1 (Artifact tools): final position

Inline, one agent; no sub-agent. I read ranks 2 and 4 cross-examinations and the lead's synthesis (S1 to S9).

## 1. S1 to S9

- S1 agree. The table must accept a superset in `disallowedTools` (ranks 1 and 3 share one key) and pin bodies by hash.
- S2 agree, with one addition: step 3's merged line is written as one YAML key; a duplicate key is invalid. Its proof is one subagent's first request, shared with rank 3 (tools and skills listing both gone).
- S3 agree. Check: 1.62 percent x 628 to 711 of 5,167 carriers = 0.20 to 0.22 percent; I state 0.15 to 0.26 as the range.
- S4 agree (no evidence on my side; I only note the Artifact built-in skills could not be shown to leave the listing, so count them as 0).
- S5 agree with the open point: evidence-validator is Tier 2 (it re-reads citations; the freshness rules sit in the user file).
- S6 agree.
- S7 agree. The Artifact switch is its own commit and key (`enableArtifact`), never mixed with the cap keys.
- S8 agree (no overlap with my part).
- S9 agree. My figure and the others' cannot be added without per-session union data.

## Who has published? The historical calls

Method: only assistant tool-use lines in transcripts (the breakdown's 8 is an upper bound that also counts repeats inside stored requests; direct calls are 4). Fields: day, project folder, tool. No content read.

| Day | Project folder | Tool | Session kind |
|---|---|---|---|
| 2026-10-28 | -home-coder-workspaces-IronClaude | Artifact | main session |
| 2026-11-05 | -home-coder-workspaces-IronClaude | Artifact | main session |
| 2026-11-09 | -home-coder-workspaces-Coder | Artifact | main session |
| 2026-11-17 | -home-coder-workspaces-worktrees-IronClaude-brainstorm-reflect-panel | ArtifactData | main session |

All four came from main sessions started from the terminal (entrypoint `cli`, none from the SDK, none from a subagent). I cannot tell from these fields whether a person or an Orca-launched terminal started them (Orca workers also run the terminal client; my marker check was inconclusive). So: at least four publishes by main sessions in 27 days, none by subagents. Subagents never published.

## 2. Issue section (ready to paste)

**Reduce Artifact tool cost (rank 1).** Three harness tools (Artifact, ArtifactComments, ArtifactData) cost a median 16,219 tokens (p10 10,690) in every session that carries them, 3.15 percent of the bill; 4 direct publishes in 27 days, all from main sessions.

**Step 1 (do now).** Add one frontmatter line `disallowedTools: Artifact, ArtifactComments, ArtifactData` to the 20 agents in `src/superclaude/agents/` with no `tools:` line (merged with rank 3's `Skill` where that list applies), mirror in `plugins/superclaude/agents/`, `make sync-dev`, `make verify-sync`. Saving per reached subagent session 10,690 / 16,219 / 16,255 tokens; reach 628 to 711 sessions; **0.15 / 0.20 / 0.26 percent of the whole bill**. Risk: no session that publishes today changes; an agent file with a bad key is rejected (low / low).
**Gate:** one test subagent's first request (transcript) shows the three tools absent while a general-purpose subagent still has them.
**Tests:** `tests/agents/test_agent_frontmatter_policy.py` (S1); existing agent-file readers stay green (`test_tavily_tool_parity`, `test_workflow_reviser_readonly`, `tests/cli/reflect/test_reviewer_readonly_tools`, `test_issue_worker_agents`, `tests/unit/test_cli_install.py`).
**Measure:** breakdown scripts on transcripts after install; expect the 14 agent types to lose the group; fleet bill falls by 0.15 to 0.26 percent.
**Rollback:** `git revert`, `make sync-dev`, reinstall.

**Step 2 (owner decision, after a live test).** `"enableArtifact": false` in `~/.claude/settings.json` (documented off-switch; deny of the three names is the alternative). Reaches everything, including 3,723 general-purpose subagents, 730 ad-hoc agents and all main sessions: up to 3.15 percent (low about 1.6 if only one of the three definitions drops, unverified). Risk: main sessions cannot publish (certain; high if publishing is needed); rollback: delete the key or use `/config` Artifacts row. Gate: disposable session `claude --settings '{"enableArtifact":false}'` shows all three absent in its own and a subagent's first request; a normal session shows them back.

## 3. Owner decisions, ranked

1. Do you want publishing off by default in person-started sessions (switch it on with `/config` when needed)? Yes: step 2 after its live test. No: step 1 only, plus a launcher-scoped variable for worker sessions.
2. Scope of the switch: user file (all projects) or IronClaude's tracked `.claude/settings.json` (only that project, all contributors).
3. Who owns the launcher or worker start if the scoped variable is wanted.
4. Accept one prompt-cache rebuild in sessions already running when a deny or switch appears.
