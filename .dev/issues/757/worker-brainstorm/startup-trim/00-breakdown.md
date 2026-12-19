# Start-up context of a Claude Code session on this host: measured breakdown and ranking

Date 2026-11-24. Issue 757, worker brainstorm, part "startup-trim". Read-only analysis; only sizes were stored, never message text. Scripts and raw numbers: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/scripts/`.

## Summary

- The earlier "about 50,000 unmeasured tokens" is now measured. Every transcript written by Claude Code 2.1.x on this host stores the full first request: the system prompt, every tool definition and every message block (`api-request-shape`, `api-request-blob`, `api-request` entries). Splitting that request by character count and converting with a per-model ratio reproduces the measured start-up tokens of each session to within about 1,000 tokens (median error 4 tokens; see Reconciliation).
- The largest single part is a group of three harness tools almost nobody uses: `Artifact`, `ArtifactComments` and `ArtifactData` (median 16,219 tokens per session where present; fleet mean 7,912 per session; 3.15 percent of the whole bill). They were called at most 8 times in at most 817,542 tool calls.
- The five largest parts we can change are: the Artifact tools (by a deny rule, UNVERIFIED that it removes them), the IronClaude project `CLAUDE.md`, our entries in the skills listing, the user `~/.claude/CLAUDE.md`, and our custom agent prompt bodies. Together they average 28,668 tokens per session and are 10.6 percent of the bill if removed entirely (a ceiling, not a plan: none of them can go to zero).
- Harness-fixed parts (built-in tools, built-in skills listing, system prompt, context blocks) average about 17,100 tokens per session; the built-in tools alone are 13,425 tokens and 5.9 percent of the bill.
- Token counts depend heavily on the model: Claude models use 2.72 characters per token, GPT-family models 4.6. The same start-up context is 120,662 tokens (median) in a Claude main session and 70,585 in a non-Claude main session.

## Method

1. Population. All 12,757 transcript files under `~/.claude/projects` (2,134 main and 9,599 subagent sessions usable; 998 older files have no stored request and 26 have no usage, so they are left out). A second, "recent" set is the 573 files modified in the last 3 days (396 main, 174 subagent usable). Agent type comes from each subagent's `.meta.json`.
2. Start-up tokens of a session = `input_tokens + cache_creation_input_tokens + cache_read_input_tokens` of its first assistant response. The request that produced it is found through the response's `requestRef`, then resolved to its `shape` (system blocks and tools) and its `tail` (message blobs).
3. Parts. Tools are measured as compact JSON (`name`, `description`, `input_schema`) and grouped by built-in name or MCP server. Message text is split by fixed markers: the instructions reminder is split per `Contents of <path>` file; the harness's system-role message is split at hook headers (`SessionStart`, `SubagentStart`, `UserPromptSubmit`), `# Environment`, `# Output Style:`, `Available agent types`, `# MCP Server Instructions` and `The following skills are available`. Skill and agent listings are split per entry and grouped by where the entry comes from (our skills and commands, BMad, plugins, harness built-ins). For custom subagents, the system prompt is split into the harness header and the agent's own body.
4. Characters to tokens. One ratio per model, measured on all sessions of that model (`s7-calibration-all.json`): the median of (characters in the request) / (start-up tokens). A least-squares fit with separate ratios for tool definitions and for text confirms it (Claude Sonnet, 5,011 sessions: 2.758 characters per token for tools, 2.805 for text, median error 0.46 percent).
5. Bill share. As in `m9`: a session's start-up cost = fresh + 1.25 x cache write + 0.1 x cache read of the first response + 0.1 x start-up tokens x (turns - 1). Each part gets the fraction of that cost equal to its share of the start-up tokens. Weights fresh 1.0, cache write 1.25, cache read 0.1, output 5.0 are the same assumption as VERDICT-2 (UNVERIFIED for our gateway). The total bill in this population is 11,116 million units; the start-up prefix is 26.69 percent of it (VERDICT-2 measured 26.3 percent on a slightly larger population).
6. Disk side (sizes and names only): `s9_disk.py`, `s14_verify.py`. Tool use counts: one `rg` pass over all transcripts (`s15-tool-use-counts.txt`).

## Measurements

### Start-up tokens per session (first response: fresh + cache write + cache read)

| Set | Sessions | p10 | Median | p90 | Mean |
|---|---|---|---|---|---|
| Fleet, all | 11,733 | 28,280 | 75,002 | 99,254 | 68,808 |
| Fleet, main | 2,134 | 62,592 | 75,340 | 123,358 | 90,011 |
| Fleet, subagent | 9,599 | 25,968 | 74,839 | 93,046 | 64,095 |
| Fleet, Claude model, main | 901 | 97,205 | 120,662 | 127,642 | - |
| Fleet, Claude model, subagent | 8,167 | 29,248 | 80,500 | 94,078 | - |
| Fleet, other models, main | 1,233 | 56,232 | 70,585 | 75,973 | - |
| Fleet, other models, subagent | 1,432 | 18,085 | 43,320 | 55,527 | - |
| Recent 3 days, main | 396 | 55,555 | 74,235 | 97,198 | 74,207 |
| Recent 3 days, subagent | 174 | 19,246 | 49,548 | 85,864 | 49,439 |

The fleet median (75,002) matches VERDICT-2 (75,296 on 12,753 files). The model mix matters as much as the content: 77 percent of sessions (9,068 of 11,733) ran on Claude models (Sonnet 5,011, Opus 3,758, Haiku 200, Fable 99), which turn the same characters into 1.5 to 1.7 times as many tokens as the other models (GLM, Grok, Qwen about 1.5; GPT family about 1.7).

### Characters per token, measured per model (`scripts/s7-calibration-all.txt`)

| Model | Sessions | Characters per token (median, p10-p90) | Fit: tools / text | Median fit error |
|---|---|---|---|---|
| claude-sonnet-5-5 | 5,011 | 2.727 (2.632-2.758) | 2.758 / 2.805 | 0.46% |
| claude-opus-5-5 | 3,758 | 2.721 (2.633-2.744) | 2.749 / 2.829 | 0.61% |
| claude-haiku-5-5 | 200 | 2.713 (2.641-2.731) | 2.669 / 2.899 | 1.31% |
| gpt-6.1-sol | 1,193 | 4.606 (4.281-4.684) | 4.925 / 4.507 | 0.65% |
| gpt-6-luna | 678 | 4.567 (4.520-4.645) | 4.545 / 4.865 | 0.55% |
| glm-5.3 | 378 | 4.119 (4.034-4.167) | 4.007 / 4.785 | 2.02% |
| muse-ember-1.0, gpt-6.1-terra, grok-4.7-build, qwen3.8-max | 406 | 4.03-4.25 | - | - |

The fit has an intercept of 1,575 (Sonnet) to 1,849 (Opus) tokens: fixed framing that no character count shows. Using the overall ratio spreads it over the parts in proportion to their size.

### Where each kind of block appears

- Main sessions only: the full output style text (33,771 characters), the agents listing, the MCP server instructions, the SessionStart hook text (Ponytail, freshness session context, git summary), the UserPromptSubmit session context, and the Workflow tool. DesignSync and the scheduling tools appear in all main sessions and in few subagents.
- Subagent sessions only: the SubagentStart hook text (a second copy of `BASH_INSPECTION_POLICY.md`, a 2 KB preview of the Pragmatic style with a note that the rest was saved to a file, and the Ponytail text) and, for custom agent types, the agent's own prompt body.
- Both: the instruction files (`CLAUDE.md` files and imports, memory index), the skills listing (subagents only when their tools include Skill: 6,884 of 9,599), all tool definitions, the environment block, git status and date, and the attribution line.
- No deferred-tools list was found in any first request: every tool definition is sent in full (median 63 tools, maximum 79).
- Interactive main sessions (`repl_main_thread`) carry the Artifact tools (844 of 846); main sessions started through the SDK do not (0 of 1,288). General-purpose subagents carry them (3,723 of 3,872); custom agents carry them only when the agent has no tools allowlist (1,444 of 5,677).

### Checks by difference (step 3)

1. Tool definitions. Claude-model subagents with 5 or fewer tools (1,248 sessions, start-up median 30,062) against those with 55 or more tools (4,721 sessions, median 85,842): 55,780 more tokens for 135,894 more tool characters and 20,460 more text characters. At 2.8 characters per token for the text, tool definitions cost 2.80 characters per token, the same as the regression. So the tool list is measured, not guessed.
2. Model. Same configuration, different tokenizer: Claude main sessions median 120,662 against 70,585 for other models (901 and 1,233 sessions). This, not content, explains most of the spread between p10 and p90.
3. Custom agent bodies. The system prompt of custom subagents tracks the agent file body on disk: rf-qa-qualitative 112,720 characters in transcripts (234 Claude sessions) against 102,476 on disk today; confidence-calibrator 16,278 (696) against 14,983; reflect-reviewer 14,331 (436) against 17,880. The differences are harness lines and edits since those sessions ran.
4. A folder without any `CLAUDE.md`: only 70 sessions, from mixed projects; too few and too mixed to use. Not needed, because the instruction files are measured directly.

### Tool use (how often the removable tools are actually called)

Counted over all transcripts (`scripts/s15-tool-use-counts.txt`; counts are upper bounds because stored request blobs can repeat a call): 817,542 calls in total. Artifact 6, ArtifactData 2, ArtifactComments 0; DesignSync 0; Workflow 0; ReportFindings 0; Playwright tools 30; ScheduleWakeup 20; Cron tools 172; PushNotification 101; EnterPlanMode 5, ExitPlanMode 9, EnterWorktree 3; Monitor 804; litellm tools 5,343; codegraph tools 3,872; Skill 5,474; Agent 20,055.

## Ranked table: every part of the start-up context

Ranked by fleet mean tokens per session (the average a session pays; zero where absent). "Tokens low / middle / high" is the 10th percentile, median and 90th percentile per session among sessions that carry the part, all models mixed (Claude sessions sit at the high end). "Share of whole bill" is the part's share of all cost units of the 11,733 sessions (start-up write plus re-reads on every later turn), split into the part paid by main and by subagent sessions; it is also the ceiling saving if the part were removed. "Recent" is the 3-day set (current configuration).

| Rank | Part | Tokens low / middle / high (p10 / median / p90 per session where present) | Fleet mean per session | Recent mean per session | Share of whole bill (main + sub) | Present in main / sub sessions | How obtained | Confidence | Who controls it | Loaded | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Artifact tool definitions | 10,690 / 16,219 / 16,255 | 7,912 | 5,710 | 3.15% (1.53 + 1.62) | 844 / 5,167 | measured | high (size); low (that a deny rule removes it) | harness built-in; removable only by a user-level deny rule (UNVERIFIED) or by agent `tools:` allowlists (our repo) | main (interactive sessions, not `sdk`) and subagents without a tools allowlist; always when present | Claude Code 2.1.331 built-in tools; would be `permissions.deny` in `~/.claude/settings.json` (no `permissions` key today); `tools:` lines in `src/superclaude/agents/*.md` (20 of 50 agents have none) |
| 2 | IronClaude project CLAUDE.md | 5,964 / 9,702 / 10,094 | 6,521 | 6,771 | 2.15% (0.73 + 1.42) | 1,007 / 7,443 | measured | high | our repository file | main and subagent, every session in an IronClaude checkout | `<checkout>/CLAUDE.md` (27,339 characters in the Coordinator checkout) |
| 3 | Skills listing, our entries | 3,325 / 7,802 / 8,294 | 4,952 | 3,977 | 1.85% (0.72 + 1.13) | 2,125 / 6,884 | measured | high | our repository files (skill and command frontmatter); BMad skills installed into the main checkout | main always; subagents whose tools include Skill (6,884 of 9,599) | `description:` frontmatter of `src/superclaude/skills/*/SKILL.md` -> `~/.claude/skills/`, `src/superclaude/commands/*.md` -> `~/.claude/commands/sc/`, and `/home/coder/workspaces/IronClaude/.claude/skills/` (sync-dev copies plus 47 `bmad-*`) |
| 4 | User ~/.claude/CLAUDE.md | 3,350 / 5,258 / 5,870 | 4,805 | 2,718 | 1.61% (0.55 + 1.05) | 2,128 / 9,535 | measured | high | our repository file (installed by `superclaude install`) | main and subagent, always | `~/.claude/CLAUDE.md` (10,591 characters) from `src/superclaude/core/CLAUDE.md` (13,513 characters in this checkout, not yet installed) |
| 5 | Custom agent prompt bodies | 1,492 / 5,244 / 26,735 | 4,478 | 338 | 1.83% (0.00 + 1.83) | 0 / 5,677 | measured | high | our repository files | subagents of custom types only (5,677 of 9,599) | `src/superclaude/agents/<name>.md` -> `~/.claude/agents/`; largest bodies: rf-qa-qualitative 102,476 characters, rf-qa 56,283, rf-analyst 33,488, reflect-reviewer 17,880, confidence-calibrator 14,983 |
| 6 | Playwright plugin tools (24 tools) | 4,238 / 7,071 / 7,106 | 4,077 | 4,520 | 1.46% (0.74 + 0.72) | 2,096 / 5,384 | measured | high | plugin, enabled by a user-level setting | main and subagents with all tools; always when enabled | `enabledPlugins` `playwright@claude-plugins-official` in `~/.claude/settings.json` |
| 7 | Built-in core tools | 1,234 / 4,631 / 4,641 | 3,395 | 2,409 | 1.26% (0.46 + 0.80) | 2,134 / 9,599 | measured | high | harness | every session | Claude Code built-in |
| 8 | BASH_INSPECTION_POLICY.md (twice in subagents) | 1,227 / 3,586 / 3,594 | 2,984 | 1,649 | 0.90% (0.19 + 0.71) | 2,085 / 9,574 | measured | high | our repository files | main once (import); subagents twice (import + hook) | `src/superclaude/core/BASH_INSPECTION_POLICY.md` (4,835 characters) imported by `~/.claude/CLAUDE.md`; copied again into every subagent by `src/superclaude/hooks/scripts/freshness-subagent-start.sh` |
| 9 | Output style Pragmatic | 550 / 807 / 9,294 | 2,980 | 6,343 | 1.55% (0.98 + 0.58) | 2,095 / 9,573 | measured | high | our repository file + user-level setting | main: full text; subagents: 2 KB preview only (the harness stores the 34 KB hook output in a file) | `src/superclaude/output-styles/pragmatic.md` (33,908 characters) -> `~/.claude/output-styles/`; `outputStyle` in `~/.claude/settings.json`; subagents: `src/superclaude/hooks/scripts/pragmatic-subagent.js` |
| 10 | litellm MCP tools (9 tools) | 2,513 / 3,946 / 6,624 | 2,559 | 4,132 | 0.85% (0.44 + 0.41) | 1,857 / 4,742 | measured | high | MCP server config (user-level) | main and subagents with all tools | `mcpServers.litellm` in `~/.claude.json` |
| 11 | Task prompt and @-file attachments (not overhead) | 178 / 703 / 3,488 | 2,231 | 712 | 0.80% (0.60 + 0.20) | 2,128 / 9,581 | measured | high | the caller | every session | the first user message |
| 12 | Built-in SendMessage, ListAgents | 1,841 / 2,687 / 3,109 | 2,009 | 2,173 | 0.78% (0.34 + 0.44) | 2,134 / 7,049 | measured | high | harness | main; most subagents | Claude Code built-in |
| 13 | codegraph MCP tools (7 tools) | 1,864 / 3,148 / 3,155 | 1,819 | 2,032 | 0.62% (0.31 + 0.32) | 2,039 / 5,848 | measured | high | MCP server config (user-level) | main; subagents with all tools or listed codegraph tools | `mcpServers.codegraph` in `~/.claude.json` |
| 14 | Built-in other tools | 1,662 / 1,666 / 3,471 | 1,695 | 2,290 | 0.92% (0.63 + 0.29) | 2,134 / 6,911 | measured | high | harness | varies | Claude Code built-in |
| 15 | Skills listing, harness built-in skills | 1,390 / 2,353 / 2,434 | 1,661 | 1,681 | 0.64% (0.26 + 0.38) | 2,125 / 6,884 | measured | high | harness | main; subagents with Skill | Claude Code built-in skills (claude-api, dataviz, artifact-design, ...) |
| 16 | Built-in Monitor | 1,707 / 2,859 / 2,865 | 1,621 | 990 | 0.59% (0.30 + 0.29) | 1,906 / 5,383 | measured | high | harness | main; most subagents | Claude Code built-in |
| 17 | Built-in plan/worktree tools | 1,427 / 2,395 / 2,965 | 1,562 | 2,096 | 0.74% (0.49 + 0.25) | 2,134 / 5,384 | measured | high | harness | main; subagents with all tools | Claude Code built-in |
| 18 | Retired MCP servers (older sessions only) | 4,668 / 4,678 / 20,290 | 1,558 | 0 | 0.58% (0.23 + 0.36) | 189 / 1,770 | measured | high | MCP server config (already removed) | none in the recent set | former `mcpServers` entries |
| 19 | Built-in Agent tool | 1,253 / 1,926 / 1,930 | 1,358 | 1,282 | 0.51% (0.21 + 0.31) | 2,134 / 6,846 | measured | high | harness | main; most subagents | Claude Code built-in |
| 20 | Harness context blocks | 713 / 1,258 / 1,994 | 1,312 | 826 | 0.44% (0.14 + 0.30) | 2,128 / 9,581 | measured | high | harness | every session | Claude Code built-in |
| 21 | Other repositories' instruction files | 2,693 / 2,912 / 9,673 | 1,116 | 48 | 0.24% (0.14 + 0.09) | 1,098 / 1,427 | measured | high | other repositories | sessions in other projects | other projects |
| 22 | Ponytail plugin text | 901 / 1,523 / 1,529 | 985 | 1,399 | 0.36% (0.16 + 0.20) | 1,887 / 6,545 | measured | high | plugin (user-level setting) | main (SessionStart) and subagents (SubagentStart) | `enabledPlugins` `ponytail@ironclaude`; hooks `ponytail-instructions.js` |
| 23 | Agents listing, our agents | 3,500 / 4,008 / 6,235 | 820 | 2,836 | 0.59% (0.59 + 0.00) | 2,095 / 0 | measured | high | our repository files | main only | `description:` of `src/superclaude/agents/*.md` (50 agents) |
| 24 | Built-in scheduling tools | 1,616 / 2,419 / 4,060 | 785 | 1,997 | 0.49% (0.43 + 0.06) | 2,134 / 1,391 | measured | high | harness | main; few subagents | Claude Code built-in |
| 25 | Harness system prompt | 23 / 663 / 1,599 | 731 | 1,501 | 0.35% (0.28 + 0.07) | 2,134 / 9,599 | measured | high | harness | every session | Claude Code built-in |
| 26 | Built-in DesignSync | 2,285 / 3,386 / 3,835 | 719 | 1,969 | 0.44% (0.40 + 0.04) | 2,134 / 580 | measured | high | harness | main; few subagents | Claude Code built-in |
| 27 | Dropbox and Notion auth tools | 705 / 1,069 / 1,162 | 535 | 402 | 0.21% (0.10 + 0.11) | 845 / 5,231 | measured | high | plugin (user-level setting) | main and subagents with all tools | `enabledPlugins` dropbox, notion |
| 28 | Memory index | 234 / 576 / 1,025 | 411 | 892 | 0.13% (0.05 + 0.09) | 996 / 7,774 | measured | high | user-level file | sessions of the IronClaude project | `~/.claude/projects/-home-coder-workspaces-IronClaude/memory/MEMORY.md` (3,472 characters) |
| 29 | Skills listing, other plugins | 239 / 393 / 459 | 294 | 322 | 0.11% (0.04 + 0.07) | 2,095 / 6,884 | measured | high | plugins (user-level setting) | main; subagents with Skill | `enabledPlugins` in `~/.claude/settings.json` |
| 30 | Built-in Workflow | 1,176 / 1,300 / 1,980 | 281 | 1,008 | 0.21% (0.21 + 0.00) | 2,134 / 0 | measured | high | harness | main only | Claude Code built-in |
| 31 | Agents listing, built-in and plugin | 890 / 1,115 / 1,889 | 234 | 796 | 0.20% (0.20 + 0.00) | 2,125 / 0 | measured | high | harness + plugin | main only | Claude Code built-in; understand-anything plugin |
| 32 | MCP server instructions | 484 / 1,194 / 1,999 | 223 | 938 | 0.16% (0.16 + 0.00) | 2,085 / 0 | measured | high | MCP servers (their own instruction text) | main only | codegraph and litellm server instructions |
| 33 | Our session hooks (freshness, git summary) | 9 / 14 / 165 | 50 | 133 | 0.03% (0.03 + 0.00) | 2,097 / 9,574 | measured | high | our repository files | main | `src/superclaude/hooks/scripts/freshness-session-start.sh`, `freshness-user-prompt.sh`, `session-init.sh` |
| 34 | Unclassified | 25 / 25 / 25 | 0 | 0 | 0.00% (0.00 + 0.00) | 1 / 0 | measured | high | - | - | - |
| 35 | Other MCP tools | 314 / 314 / 315 | 0 | 1 | 0.00% (0.00 + 0.00) | 4 / 0 | measured | high | MCP server config | rare | - |
| - | Residual (measured minus sum of parts) | -850 / -4 / 1,167 | 137 | -243 | -0.04% | - | derived by difference | high | - | - | - |

Sum of fleet means including the residual: 68,810 tokens = fleet mean start-up tokens (main mean 90,011 x 2,134 + subagent mean 64,095 x 9,599, divided by 11,733).

## Reconciliation

Per session, the parts (converted with that model's ratio) are subtracted from the measured start-up tokens. Residual over all 11,733 sessions: p10 -850, median -4, p90 1,167 tokens; mean 137 (0.2 percent of the mean start-up of 68,808). Main sessions: median -226 (p10 -973, p90 649). Subagent sessions: median 45 (p10 -777, p90 1,201). The residual is what one ratio per model cannot capture: the fixed framing the regression puts at about 1,600 to 1,800 tokens on Claude models (role markers, tool-schema wrapping), and the small difference between how tool JSON and prose tokenize (2.76 against 2.81 characters per token on Sonnet; 4.93 against 4.51 on gpt-6.1-sol). No unexplained block exists: every character of every first request is assigned to a part (the "Unclassified" group holds one 25-token block in one session).

The median session. The 813 sessions whose start-up is within 2 percent of the fleet median (75,002; 358 main, 455 subagent, 56 percent on Claude models) break down as follows (`scripts/s17-median-session.md`); the parts sum to their mean start-up of 74,704 tokens, and the residual is under 50 tokens:

| Part | Mean tokens in a median session |
|---|---|
| Artifact tools (Artifact, ArtifactComments, ArtifactData) | 9,585 |
| Task prompt and its attachments (not overhead) | 5,739 |
| Playwright plugin MCP tool definitions | 5,337 |
| User ~/.claude/CLAUDE.md | 4,346 |
| IronClaude project CLAUDE.md | 4,189 |
| Skills listing: our entries (sc-* protocols, sc:* commands, other ours, BMad) | 3,846 |
| Output style 'Pragmatic' (main: full; subagent: hook preview) | 3,555 |
| Built-in tools: core (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit) | 3,401 |
| litellm MCP tool definitions (augment, context7, Tavily) | 3,035 |
| BASH_INSPECTION_POLICY.md (CLAUDE.md import + SubagentStart hook copy) | 2,490 |
| Built-in tools: team/messaging (SendMessage, ListAgents) | 2,378 |
| codegraph MCP tool definitions | 2,352 |
| Built-in tools: Monitor | 2,162 |
| Custom agent definition body (subagent system prompt) | 2,140 |
| Built-in tools: plan/worktree mode (Enter/ExitPlanMode, Enter/ExitWorktree) | 2,066 |
| Other repositories' instruction files (other projects' CLAUDE.md, PROJECT_INDEX.md, AGENTS.md) | 2,020 |
| Built-in tools: other (Web*, Skill, TaskStop, ReportFindings, MCP resource, AskUserQuestion, SendFeedback, LSP) | 2,019 |
| Skills listing: harness built-in skills | 1,992 |
| Built-in tools: Agent | 1,623 |
| Agents listing: our agents (main sessions only) | 1,622 |
| Ponytail plugin (SessionStart + SubagentStart hook text, skills listing) | 1,192 |
| Harness context blocks (environment, git status + date, attribution, instruction preamble) | 1,178 |
| Harness system prompt (main, built-in agents, custom-agent header) | 1,116 |
| Built-in tools: scheduling (Cron*, ScheduleWakeup, PushNotification) | 1,078 |
| Built-in tools: DesignSync | 1,041 |
| Dropbox + Notion plugin MCP auth tools | 638 |
| Built-in tools: Workflow | 535 |
| MCP server instructions (codegraph, litellm) | 473 |
| Agents listing: built-in + plugin (understand-anything) + header | 435 |
| Retired MCP servers seen in older sessions (serena, codebase-memory-mcp, tavily, context7, gw) | 356 |
| Skills listing: other plugins (Notion, dropbox, GCS, understand-anything, typesafe, frontend-design, ...) | 343 |
| Memory index MEMORY.md | 340 |
| Our session hooks: session-context (SessionStart, UserPromptSubmit), git summary, SubagentStart header | 78 |
| All parts under 50 tokens | 3 |
| **Sum (equals the mean start-up of these sessions)** | **74,704** |

## The five largest parts we can change

Order by fleet mean tokens per session; the bill-share order is the same. "Ceiling saving" is the part's share of the whole bill, the saving if it were removed entirely. The machine-readable copy is `00-top5.json`.

1. **Artifact tool definitions** (`Artifact`, `ArtifactComments`, `ArtifactData`). Fleet mean 7,912 tokens per session; 10,690 / 16,219 / 16,255 where present; ceiling saving 3.15 percent (1.53 from main, 1.62 from subagent sessions). Paid by both: 844 of 2,134 main sessions (all interactive ones, none started through the SDK) and 5,167 of 9,599 subagents (general-purpose and custom agents without a tools allowlist). Used at most 8 times in at most 817,542 tool calls. Lever: a blanket deny of the three tool names in `~/.claude/settings.json`; the Claude Code 2.1.331 bundle contains a `filterToolsByDenyRules` step, but that it drops these definitions from the request is UNVERIFIED (not tested, as `claude` must not be run here). A narrower lever we fully control: give the 20 agents in `src/superclaude/agents/` that have no `tools:` line an allowlist; that reaches only custom subagents (part of the 1,444 custom sessions that carried the tools).
2. **IronClaude project `CLAUDE.md`**. 27,339 characters (about 10,050 Claude tokens, 5,950 GPT tokens). Fleet mean 6,521; 5,964 / 9,702 / 10,094 where present; ceiling 2.15 percent (0.73 main, 1.42 subagent). Paid by both, in every session started in an IronClaude checkout (1,007 main, 7,443 subagent sessions); two thirds of its cost is paid by subagents, which rarely need the git, PR, worktree and installation rules it holds. Source: `CLAUDE.md` at the repository root.
3. **Our entries in the skills listing** (34 `sc-*` protocol skills, 54 `sc:*` commands, 13 other skills of ours, 47 BMad skills listed by name only). Fleet mean 4,952; 3,325 / 7,802 / 8,294 where present; ceiling 1.85 percent (0.72 main, 1.13 subagent). Paid by every main session and by subagents that have the Skill tool (6,884 of 9,599). In the latest sessions the split is: `sc-*` protocols 6,549 characters, other skills of ours 4,283, `sc:*` commands 3,394, BMad 1,209. Every command that has a protocol skill is listed twice (once as `sc:<name>`, once as `sc-<name>-protocol`). Sources: `description:` frontmatter in `src/superclaude/skills/*/SKILL.md` and `src/superclaude/commands/*.md` (installed to `~/.claude/`), and `/home/coder/workspaces/IronClaude/.claude/skills/` (sync-dev copies and BMad).
4. **User `~/.claude/CLAUDE.md`**. 10,591 characters installed today (about 3,900 Claude tokens). Fleet mean 4,805 (older versions were larger; the recent mean is 2,718); 3,350 / 5,258 / 5,870 where present; ceiling 1.61 percent (0.55 main, 1.05 subagent). Paid by every session. Source: `src/superclaude/core/CLAUDE.md`, installed by `superclaude install`. The source in this checkout is 13,513 characters, so the next install grows this part by about 1,070 Claude tokens per session unless it is trimmed first.
5. **Custom agent prompt bodies**. Fleet mean 4,478 (5,474 per subagent session); 1,492 / 5,244 / 26,735 where present; ceiling 1.83 percent, all of it from subagent sessions (5,677 of 9,599 were custom types). The large bodies: rf-qa-qualitative 102,476 characters on disk (its system prompt measured 112,720 characters, about 41,400 tokens, in the median of 234 Claude sessions), rf-qa 56,283, rf-analyst 33,488, rf-task-builder 27,296, reflect-reviewer 17,880, confidence-calibrator 14,983 (727 sessions, the most-used custom type). Source: `src/superclaude/agents/*.md`. In the recent 3-day set custom agents were rare (68 of 174 subagents) and this part averaged only 338 tokens, so its weight depends on which workflows run.

Next in line: Playwright plugin tools (fleet mean 4,077, ceiling 1.46 percent, called 30 times ever; setting `enabledPlugins` `playwright@claude-plugins-official`), the Pragmatic output style (fleet mean 2,980, ceiling 1.55 percent; recent mean 6,343 and ceiling 2.50 percent because recent main sessions carry the full 33,771 characters), `BASH_INSPECTION_POLICY.md` (fleet mean 2,984, ceiling 0.90 percent; the subagent copy injected by `freshness-subagent-start.sh` is a pure duplicate of the `CLAUDE.md` import, mean 1,365 tokens per subagent), litellm MCP tools (2,559; 0.85 percent) and the agents listing of our 50 agents (main sessions only; fleet mean 820, recent 2,836).

Current configuration. In the 3-day set the order differs: project `CLAUDE.md` 6,771, output style 6,343, Artifact tools 5,710, Playwright 4,520, litellm 4,132, our skills listing 3,977, agents listing 2,836, user `CLAUDE.md` 2,718 (fleet means of that set). The recent set is mostly short main sessions (main 525 of its 565 million units), so it overweights main-only parts.

Who pays. Four of the five are paid by both kinds of session; the custom agent bodies only by subagents. Subagent sessions are 9,599 of 11,733 here (10,576 of 12,753 in VERDICT-2) but carry 48 percent of the bill (5,350 of 11,116 million units), so a cut that reaches subagents is worth roughly as much as one that reaches main sessions, and parts loaded in both are worth the most.

## The largest parts we cannot change (harness)

| Part | Fleet mean tokens per session | Ceiling share of bill |
|---|---|---|
| Built-in core tools (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit) | 3,395 | 1.26% |
| Built-in SendMessage and ListAgents | 2,009 | 0.78% |
| Built-in other tools (WebFetch, WebSearch, Skill, TaskStop, ReportFindings, MCP resource tools, AskUserQuestion, SendFeedback) | 1,695 | 0.92% |
| Harness built-in skills in the skills listing (claude-api, dataviz, artifact-design, code-review, ...) | 1,661 | 0.64% |
| Built-in Monitor | 1,621 | 0.59% |
| Built-in plan and worktree tools | 1,562 | 0.74% |
| Built-in Agent tool | 1,358 | 0.51% |
| Harness context blocks (environment, git status and date, attribution, instruction preamble) | 1,312 | 0.44% |
| Built-in scheduling tools (Cron, ScheduleWakeup, PushNotification) | 785 | 0.49% |
| Harness system prompt (main sessions, built-in agents, custom-agent header) | 731 | 0.35% |
| Built-in DesignSync | 719 | 0.44% |
| Built-in Workflow | 281 | 0.21% |

All built-in tools together: fleet mean 13,425 tokens per session, ceiling 5.93 percent. If a deny rule does remove definitions (the UNVERIFIED point under item 1), the never-used DesignSync, Workflow and ReportFindings and the rarely used scheduling and plan/worktree tools become a second tier of changeable parts; the core tools, Agent, Skill and SendMessage are needed. The task prompt itself (fleet mean 2,231) is not overhead.

## UNVERIFIED

- That a blanket `permissions.deny` entry removes a built-in tool's definition from the request (the bundle contains `filterToolsByDenyRules`; not tested). This decides whether item 1 is changeable.
- The cost weights (fresh 1.0, cache write 1.25, cache read 0.1, output 5.0) and the cache lifetime in use; and the m9 assumption that every later turn re-reads the whole prefix from cache.
- Whether the harness caps the skills listing: BMad entries appear with no description and the listing never exceeded 30,658 characters. If it is capped, trimming our entries may let other descriptions back in and save less than their size.
- How the main checkout's `.claude/skills` (BMad and others) reaches sessions in Orca worktrees, which have no `.claude/skills` of their own. Inferred from the listing contents only.
- Tool-call counts are upper bounds (stored request blobs can repeat a call).
- Per-part tokens use one ratio per model; tool JSON and prose differ by about 2 percent on Claude models and about 9 percent on gpt-6.1-sol.
- Parts are labelled by fixed text markers; a hook or listing whose heading changes would fall into a neighbouring part. Every first request was fully assigned, but the labels were checked by hand only on the current format.

## Files

- Report: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/00-breakdown.md`
- Top five as JSON: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/00-top5.json`
- Scripts (run with `uv run python`): `s1_peek.py`, `s2_shape.py`, `s3_first_request.py`, `s4_split_system_msg.py` (structure), `s5_measure.py` (per-session parts), `s6_summary.py`, `s7_calibrate.py` (characters per token), `s8_detail.py` (listings, turns, units), `s9_disk.py` and `s14_verify.py` (disk sizes and names), `s10_aggregate.py`, `s11_checks.py` (checks by difference), `s12_peek_other.py`, `s13_final.py` (grouped table), `s16_tables.py` (renders the table and the JSON), `s17_median_session.py`.
- Numbers: `s8-all.jsonl` and `s8-recent.jsonl` (per session, sizes only), `s7-calibration-all.json`, `s13-all.json`, `s13-recent.json`, `s11-checks.txt`, `s15-tool-use-counts.txt`, `s9-disk.json`, `s14-verify.txt`, `s17-median-session.md`, all under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/scripts/`.
