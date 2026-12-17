# Pilot result: do the two Artifact-removal levers remove the three tools? (issue 769)

Pilot: pilot-artifact-switch. Date 2026-11-25. Claude Code 2.1.332. Scratch folder: `/home/coder/workspaces/worktrees/IronClaude/pilot-artifact-switch/.dev/eval-workspaces/769-pilot-artifact-switch/` (raw outputs in `raw/`, scripts in `scripts/`).

## Outcome

| Criterion | Result |
|---|---|
| A. Baseline has all three tools in the first request | PASS, but only in an interactive session. In `claude -p` (headless) the three tools are NOT present even without any setting (see Surprises). |
| B. `enableArtifact:false` removes them from the main session | PASS (interactive). |
| B. ...and from a general-purpose subagent started by that session | PASS (59 tools, none of the three). The baseline comparison for this subagent is in C (62 tools, three present). |
| C. `disallowedTools: Artifact, ArtifactComments, ArtifactData` removes them from that custom subagent only | PASS. ab-noartifact: none of the three. General-purpose subagent in the same session: all three present. |
| C. Adding `Skill` to `disallowedTools` removes the skills listing from the subagent | PASS. Listing 30,070 characters before, 0 after. |
| D. A normal session started afterwards shows the three tools again | PASS (two later sessions without the setting: C main and D main). |

Overall: PASS for B, C and D as stated, with the condition that the tests must be run interactively, not with `claude -p`.

## Evidence

Model: every run used `--model sonnet`, which this host maps to `claude-gw-tier1b[1m]`; each transcript records `claude-sonnet-5-5` as served. No Opus anywhere.

Sizes of the three tools in a first request: Artifact 24,842 + ArtifactComments 8,381 + ArtifactData 12,585 = 45,808 characters (about 16,600 to 16,800 tokens at 2.73 to 2.76 characters per token).

| Session | Tools | Three present | First-request tokens | Transcript (under `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-pilot-artifact-switch--dev-eval-workspaces-769-pilot-artifact-switch/`) |
|---|---|---|---|---|
| A interactive baseline | 77 | yes | 121,680 | `70e2951d-1bc8-4be4-8f30-492c30b56f9d.jsonl` |
| A headless baseline (`-p`) | 66 | NO | 99,750 | `c47bc203-e7a8-419e-bc22-b52fc171df93.jsonl` |
| B main, `enableArtifact:false` | 74 | no | 106,149 | `b686a053-3490-4646-954a-9396272ec655.jsonl` |
| B general-purpose subagent | 59 | no | 68,771 | `b686a053-.../subagents/agent-a3b4065762612bb92.jsonl` |
| C main, no setting | 77 | yes | 121,675 | `ce3de524-fb09-493f-8305-32a37b4f3115.jsonl` |
| C ab-noartifact subagent | 59 | no | 68,382 | `ce3de524-.../subagents/agent-a9c2a8f63ccfd4146.jsonl` |
| C general-purpose subagent, same session | 62 | yes | 84,148 | `ce3de524-.../subagents/agent-ad9f76b79f72da9fb.jsonl` |
| C ab-noskill subagent | 33 | no | 49,676 | `04bfab38-ac6b-4c28-9fd2-2a5eaab38705/subagents/agent-a2cdaeac0dd044db9.jsonl` |
| D main, no setting, started after B | 52 | yes | 114,654 | `04bfab38-ac6b-4c28-9fd2-2a5eaab38705.jsonl` |

Saving per session (first-request tokens, API usage):
- B, main session: 121,680 to 106,149 = 15,531 tokens (the 45,808 characters are exactly the tool-definition drop: 187,507 to 141,699).
- C, custom subagent: 84,148 to 68,382 = 15,766 tokens.
- Both are within 5 percent of the 16,219 median in the breakdown (the three tools cost about 16,600 by character count; the API figure is a little lower).
- Skill removal (ab-noskill vs ab-noartifact): listing 30,070 to 0 characters (about 11,000 tokens at 2.73 characters per token). The API token difference (68,382 to 49,676 = 18,706) is NOT a clean measure: the two sessions loaded different numbers of tools (59 vs 33; see Surprises), so trust the 30,070-character listing figure only.

## Commands

- Measure script (sizes and names only): `scripts/measure.py <transcript.jsonl>` run as `uv run python scripts/measure.py ...`.
- Headless runs: `echo 'Reply with the single word: ok' | claude -p --model sonnet --output-format json` (baseline), same with `--settings '{"enableArtifact":false}'`. Outputs: `raw/A-baseline.json`, `raw/B-main.json`.
- Interactive runs: `scripts/itest.sh <label> '<prompt>' [claude args]` starts `claude --model sonnet '<prompt>'` in a tmux window, waits, then sends `/exit`. Labels: Ibase (A), IB (B, with `--settings <file>` where the file `settings-noartifact.json` holds `{"enableArtifact":false}`), IC (C), IC2 (noskill and D). Screens in `raw/I*.screen.txt`.
- Scratch agents: `.claude/agents/ab-noartifact.md` (`disallowedTools: Artifact, ArtifactComments, ArtifactData`, no `tools:` line) and `.claude/agents/ab-noskill.md` (same plus `Skill`).
- Per-session measurements: `raw/*measure*.json`, `raw/C-sub-*.json`.

## Surprises

1. `claude -p` sessions never carry the three tools (entrypoint `sdk-cli`), with or without the setting. The breakdown already says SDK main sessions carry 0 of 1,288. So the specified headless test A cannot show them; all real tests had to be interactive (tmux). Headless B would have shown a false pass.
2. `--settings` was passed as a file path holding the same JSON, not an inline string (shell quoting inside tmux). Same key, same setting.
3. The tool count of a main session varies between sessions without the setting: 77 (A, C) vs 52 (D). The three Artifact tools were present in all of them, but the other differences (probably MCP tool loading) make cross-session token comparisons noisy. Compare tool names and characters, not just token totals.
4. Subagents in the interactive session ran in the background. My first C run was cut off while the general-purpose subagent was still running, so the ab-noskill agent was tested in a separate session (IC2). Its first request is stored, so the measurement stands; the cut-off general-purpose agent also had its first request stored.
5. `uv run` created `.venv/` in the worktree root (gitignored). Nothing else outside the scratch folder and this result file was written; no settings, agents, hooks or src files were edited; no commit, push or PR.
6. Single runs, no repetition: counts and character sizes are deterministic, token totals are one sample each.

## Recommendation

Ship both levers. `"enableArtifact": false` in `~/.claude/settings.json` removes the three tools from main sessions and general-purpose subagents (about 15,500 tokens per session). The `disallowedTools` line on the 20 no-tools agents removes them from those agents only (about 15,800 tokens). Adding `Skill` also removes the skills listing from an agent (about 30,000 characters). One required change to the plan: the live tests for this setting must be interactive, never `claude -p`. Also check that the user-level file location works (this pilot passed the setting with `--settings`, not through `~/.claude/settings.json`, which the rules forbade).
