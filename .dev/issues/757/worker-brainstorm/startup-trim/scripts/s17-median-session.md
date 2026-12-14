fleet median 75002; sessions within 2%: 813 (main 358, sub 455); Claude-model share 56%; mean start-up 74704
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
