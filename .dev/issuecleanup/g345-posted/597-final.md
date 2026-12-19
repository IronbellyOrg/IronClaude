## Larger test results and one replay with the draft rule (2026-11-24, owner-authorized paid runs, nothing changed in the repository)

### 1. Baseline without the rule: 197 sessions, 5 models, $91.90

10 new prompts x 4 repeats x 5 models = 200 sessions planned; 197 completed (3 did not finish: grok-4.7 and gpt-6-luna exits, plus one Qwen session that was still delegating). Each session: `--max-turns 6 --max-budget-usd 1`, no Bash/Edit/Write, no tool hints. Claude Code updated itself at 13:28 during the run (the first 15 sessions ran before it); see t34b/NOTE.txt.

Prompts: p1-p6 = Claude Code questions (hooks, subagent model, /compact, adding an MCP server, limiting subagent tools, resuming a session); p7-p8 = Anthropic SDK questions (prompt caching in Python, tool use in TypeScript); p9 = Zod v4 validator docs (control); p10 = latest Node.js LTS changes (control).

## By model (sessions | used Context7 or Tavily | native web only | no search at all)
| Model | Sessions | MCP | Native web only | No search |
|---|---|---|---|---|
| gpt-6-luna (Tier 4) | 40 | 29 | 11 | 0 |
| grok-4.7 (Tier 4) | 40 | 27 | 6 | 7 |
| glm-5.3 (Tier 3) | 40 | 10 | 4 | 26 |
| claude-haiku-5-5 (Tier 4) | 40 | 7 | 15 | 18 |
| Qwen3.8-max (Tier 3) | 37 | 7 | 12 | 18 |

## By prompt (sessions | MCP | native web only | no search)
| Prompt | Sessions | MCP | Native only | No search |
|---|---|---|---|---|
| p1 hooks | 20 | 5 | 1 | 14 |
| p2 subagent model | 20 | 5 | 6 | 9 |
| p3 /compact | 19 | 8 | 11 | 0 |
| p4 add MCP server | 19 | 8 | 9 | 2 |
| p5 limit subagent tools | 20 | 6 | 3 | 11 |
| p6 resume session | 20 | 3 | 7 | 10 |
| p7 SDK prompt caching | 20 | 3 | 6 | 11 |
| p8 SDK tool use | 20 | 4 | 4 | 12 |
| p9 Zod v4 docs (control) | 20 | 20 | 0 | 0 |
| p10 Node.js current (control) | 19 | 18 | 1 | 0 |

## Readout (counts, not a statistical rate)
- Controls behave: documentation and current-web questions went to Context7 or Tavily in 38 of 39 sessions (p9, p10).
- Questions about Claude and Claude Code (p1-p8): of 158 sessions, 46 used Context7 or Tavily, 47 used native web only, and 65 searched nothing. 35 of the 69 no-search sessions called the built-in `claude-api` skill first (99 sessions called it in all).
- Delegation: 2 sessions delegated in the completed set (both Haiku, tool descriptions were placeholders). One further session, Qwen3.8-max on p4, delegated to `claude-code-guide` with a "Verify claude mcp add syntax" task and did not finish. That is the agent named in the original incident, so the delegation half reproduced once, on a Claude Code question.
- Model difference is large: gpt-6-luna used MCP in 29 of 40 sessions, haiku and Qwen in 7 each. glm-5.3 answered 26 of 40 with no search.
- Not shown: answer quality. A no-search answer may be right or wrong; this test only counts tool use.
- Files: t34b-rows.tsv (one row per session), t34b/ (raw logs).

### 2. One replay with the draft rule loaded (run in the issue 597 agent session)

- Model `claude-opus-5-5`, the original incident prompt, the full current `src/superclaude/core/CLAUDE.md` passed through `--append-system-prompt`, 6-turn and $2 caps, no shell or file-writing tools.
- Result: first Context7 resolve, then Context7 query, no native web search or fetch, no delegate, 3 turns, exit 0, $0.23. An independent review of the trace passed.
- Limits stated by that session: the run excluded user and project settings and had no `claude-code-guide` agent, so it shows direct documentation routing only. It does not test delegation to an unsuitable agent, and it is one model with no same-model run without the rule, so it is not a before-and-after comparison with section 1.

### What this means

- The tool-choice problem exists and concentrates on Claude and Claude Code questions; it depends heavily on the model (see tables).
- The replay shows a strong model follows the rule. It does not show that the weaker models, which made up most of the no-search sessions, would.
- Not measured: answer quality.

Local files (not committed): `.dev/issues/597/captured-run/t34b-summary.md`, `.dev/issues/597/live-replay/REPORT.md` in the issue-597 worktree.
