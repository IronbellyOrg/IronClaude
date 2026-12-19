# Proposal, rank 1: the Artifact tool definitions

Date 2026-11-24. Brainstorm run inline by one agent (owner-authorised; no sub-agent ran). Artifacts: `seed-brief.md`, `adversarial/01-proposals.md`, `adversarial/02-debate-transcript.md`, `merged-requirements.md`, `return-contract.yaml` in this folder.

## 1. The part, its size, who pays

Three harness tools (Artifact, ArtifactComments, ArtifactData) that publish a page to claude.ai. Measured (breakdown): median 16,219 tokens per session where present (p10 10,690), fleet mean 7,912, 3.15 percent of the whole bill (1.53 main, 1.62 subagent). Present in 844 of 2,134 main sessions (all interactive) and 5,167 of 9,599 subagent sessions. Subagent carriers by agent type (from `.meta.json`): general-purpose 4,328 sessions (built-in, no file of ours), our agents without a `tools:` line about 700 (merge-executor 239, debate-orchestrator 122, technical-writer 74, system-architect 59, requirements-analyst 54, quality-engineer 51, root-cause-analyst 39, python-expert 28, backend-architect 20, refactoring-expert 17). The breakdown's 1,444 custom-agent figure is higher; the two counts are not reconciled (UNVERIFIED which is right), so the reach of option B is stated as a range. Called at most 8 times in 817,542 tool calls.

## 2. Verified mechanisms (code.claude.com, fetched this run)

- Documented off-switches: `"enableArtifact": false` in any settings file, the `/config` Artifacts row (writes the same key), `CLAUDE_CODE_DISABLE_ARTIFACT=1`, `Artifact` in `permissions.deny`. Once off through the environment variable, `--settings` or managed settings, no settings file turns it back on; `true` in a project or local file never turns it on.
- A bare tool name in `permissions.deny` removes the tool from Claude's context. If tool search is active the request's definitions do not change; otherwise the definition leaves the next request and the cache rebuilds once. This host sends every definition in full (no deferral seen), so a deny should remove it. Not tested.
- Subagent frontmatter: `tools` is an allowlist; `disallowedTools` removes tools from the inherited or listed set; with both, the denylist applies first. Example in the docs: `disallowedTools: Write, Edit`.
- Artifacts need a claude.ai login on the Anthropic API; API-key, gateway-token and cloud-provider sessions cannot publish, and `-p` runs have them off by default.

## 3. Options

| # | Option | Saving per reached session (low / mid / high tokens) | Share of whole bill | Reach |
|---|---|---|---|---|
| A | Do nothing | 0 | 0 | none |
| B | `disallowedTools` on our 20 agents without `tools:` (conservative) | 10,690 / 16,219 / 16,255 | 0.2 / 0.3 / 0.45 percent (proportional estimate: 700 to 1,444 of 5,167 carriers times the 1.62 subagent share) | our agents' sessions only |
| C | User-level switch: `"enableArtifact": false` (or deny of the three names) in `~/.claude/settings.json` | about half / 16,219 / 16,255 (low is an assumption: only one of the three definitions drops) | about 1.6 / 3.15 / 3.15 percent (ceiling) | every session on the host |
| D | Same switch in IronClaude's tracked `.claude/settings.json` | as C | about 2.0 percent (proportional estimate: 1,007 of 2,134 main and 7,443 of 9,599 subagent sessions run in this project) | sessions in IronClaude checkouts |
| E | `CLAUDE_CODE_DISABLE_ARTIFACT=1` set by the launcher for worker, headless or gateway sessions only | 16,219 per covered session | not measurable from transcripts today; at most 3.15 percent | covered sessions and their subagents |

Rejected without a table row: a custom `general-purpose.md` to override the built-in (unverified that it replaces a built-in; changes that agent's prompt); relying on tool search (no documented control for built-ins, none observed here).

### Risk register

| Option | What could break | Likelihood | Severity | Detected by | Rollback |
|---|---|---|---|---|---|
| A | nothing; 3.15 percent stays | certain | none | n/a | n/a |
| B | An agent file with a malformed field is skipped or rejected by Claude Code; an agent that someone expected to publish pages cannot | low; no agent of ours calls Artifact (grep: only the word "Artifact" in debate-orchestrator.md line 47) | low | new test below; `claude agents` shows the agent; first request of a test subagent | `git revert`, `make sync-dev`, reinstall |
| C | Nobody on the host can publish pages; if ArtifactComments or ArtifactData stay, saving is partial; running sessions rebuild their cache once when the rule appears | certain (capability), unknown (partial) | high (owner needs publishing) | an interactive session asked to publish says it cannot; first-request size in a new transcript | delete the key (reloads live); `/config` row |
| D | Same as C inside IronClaude only; the file is shared and tracked, so every contributor loses it; `local` file cannot override | certain | high in IronClaude | same | revert the commit |
| E | Wrong scope silently disables publishing for a session that needs it; env var cannot be undone inside that session; launcher is outside our repository | medium | medium | per-session check of the first request; a worker report that says "cannot publish" | remove the variable at launch; next session is normal |

## 4. Recommendation: B now, then a measured owner decision on C, D or E

Under the risk-first rule B wins: it cannot remove a capability anything uses today, uses the documented field, and is undone by git. It is small, so it is step 1 of three, not the whole answer.

**Exact change (step 1).** In each of the 20 files in `src/superclaude/agents/` that have no `tools:` line (backend-architect, business-panel-experts, debate-orchestrator, devops-architect, frontend-architect, learning-guide, merge-executor, performance-engineer, pm-agent, python-expert, quality-engineer, refactoring-expert, repo-index, requirements-analyst, root-cause-analyst, security-engineer, self-review, socratic-mentor, system-architect, technical-writer) add one frontmatter line `disallowedTools: Artifact, ArtifactComments, ArtifactData`. Then `make sync-dev`, `make verify-sync`, and mirror into `plugins/superclaude/agents/` the way the repo does it (the mirror exists; how it is generated is UNVERIFIED, check `make build-plugin` before editing by hand). Install with `superclaude install`. No installed primitive names a `src/superclaude` path; `.claude/` copies are not staged.

**Rollout.**
1. Measure first: run the baseline script on the last 7 days of transcripts for the Artifact group (breakdown `scripts/s5_measure.py`, `s13`), keep the output.
2. Land B in a branch; run the tests below; install.
3. Start one `merge-executor` or `system-architect` subagent from an interactive session; read its first `api-request-shape` entry in the transcript: the three tool names must be absent and the first-response start-up tokens must drop by about 16,000 on a Claude model (about 10,700 on others).
4. After 7 days, repeat step 1 on new transcripts; expect the 20 types' sessions to lose the group and the fleet bill to fall by 0.2 to 0.45 percent.
5. Only then take the owner decision in section 7 for C, D or E. Before C or D is adopted, prove in a disposable interactive session that `enableArtifact:false` removes all three definitions: add it through `claude --settings '{"enableArtifact":false}'` (session-only, so nothing is saved) and compare the first request with a normal session. `claude -p` cannot be the baseline because it has the tools off by default.

**Tests (none exist today that pin the Artifact tools or these agents' tool fields).** Add `tests/agents/test_artifact_tools_denied.py`: every agent file without `tools:` has `disallowedTools` naming all three tools; no agent with a `tools:` allowlist lists an Artifact tool; the `plugins/superclaude/agents/` mirror matches. Re-run the tests that read agent files so the new key does not break them: `tests/agents/test_tavily_tool_parity.py`, `tests/agents/test_workflow_reviser_readonly.py`, `tests/cli/reflect/test_reviewer_readonly_tools.py`, `tests/skills/test_issue_worker_agents.py`, `tests/audit/test_agent_regression.py`, `tests/unit/test_cli_install.py`. If C is ever shipped through the installer, `tests/cli/test_install_hooks.py` lines 968-980 and 1146-1165 pin that existing `permissions` are preserved and must gain a case for a deny entry.

**No-regression check.** `uv run pytest tests/agents tests/unit/test_cli_install.py -q`; `make verify-sync`; in an interactive session ask the main assistant to publish a trivial page and confirm it still works (B must not change this); spawn one `general-purpose` subagent and confirm it still carries the tools (proves the change stayed scoped).

## 5. Interactions with the other four parts

- Rank 2 (project CLAUDE.md) and rank 4 (user CLAUDE.md): independent files; no conflict. If D is chosen it adds a key to `.claude/settings.json`, which CLAUDE.md names as the one tracked file under `.claude/`; no CLAUDE.md text needs to change.
- Rank 3 (skills listing): the harness lists built-in skills `artifact-design`, `dataviz` and similar (1,661 tokens in the breakdown, harness-owned). Whether they leave the listing when artifacts are off is UNVERIFIED; if they do, C or D saves more than 3.15 percent, and this overlaps the harness-fixed row, not our entries.
- Rank 5 (custom agent prompt bodies): B edits the same 20 agent files only in frontmatter. A body trim of those files must be sequenced in one branch or rebased; the frontmatter line must survive any rewrite. Agents with a `tools:` allowlist (rank 5's large bodies such as rf-qa) are already free of the Artifact tools, so no overlap there.
- A shared rule across ranks: if the rank 5 owner converts an agent to an allowlist, the `disallowedTools` line becomes redundant but harmless; the test above should then accept either form.

## 6. Decisions only the owner can make

1. Is publishing pages needed in person-started sessions? If no, adopt C (3.15 percent). If yes in some project, adopt E or keep B. The scoring flips toward C if saving is weighted above publishing (30 risk / 45 saving gives C 6.9 against B 6.0).
2. Who owns the launcher or worker start (Orca configuration) that would set the variable for E.
3. Whether a tracked project key (D) is acceptable for all contributors of the fork.
4. Whether to accept one cache rebuild in running sessions when a deny or switch appears (the docs say it happens once).

## 7. UNVERIFIED

- That `enableArtifact:false`, or a deny of `Artifact`, also removes ArtifactComments and ArtifactData (the docs speak of "the Artifact tool"); an `ArtifactCheck` tool exists in the harness's own subagent exclusion text but was not in the measured three.
- That a user-level switch reaches subagents (the docs imply one process; not tested).
- That `disallowedTools` removes the definitions from a custom subagent's request (documented as removal from the tool pool; not observed in a transcript).
- The count of reached sessions for B (700 from `.meta.json` against 1,444 in the breakdown) and the proportional bill shares for B and D.
- Which host sessions are logged in to claude.ai and so could publish at all.
- How `plugins/superclaude/agents/` is generated.
- Claude Code version dependence: findings come from 2.1.331 and the current docs; a later release may change behavior.
