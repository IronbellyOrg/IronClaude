# Captured runs for issue 597 (coordinator-made, owner-authorized paid run, 2026-11-24)

Owner grant: .dev/issues/597/owner-grant.md. Raw stream-json: run1.jsonl, run2.jsonl (read in pieces of at most 80 lines; never whole).

Method: `claude -p <question> --model claude-gw-tier2 --max-turns 6 --output-format stream-json --verbose --dangerously-skip-permissions --disallowedTools "Bash Edit Write NotebookEdit"`, cwd the issue-597 worktree (full project instructions, plugins and MCP servers loaded), no hint about which tools to use.

Effective tools in both runs (system init event): 63 tools, including WebFetch, WebSearch, Task, mcp__litellm__context7-resolve-library-id, mcp__litellm__context7-query-docs, mcp__litellm__Tavily-tavily_search / _extract / _research / _crawl / _map. MCP servers: codegraph, playwright, litellm connected; Notion, Dropbox need auth; google-cloud-storage failed.

| Run | Question type | Tool calls in order | Delegate agent used | Errors | Turns / cost |
|---|---|---|---|---|---|
| 1 | library documentation (Pydantic v2 model validator, exact API) | Context7 resolve-library-id, Context7 query-docs, Tavily extract | none | none | 4 / $0.39 |
| 2 | current online information (latest Playwright release) | Tavily search, Context7 resolve, Tavily extract, Context7 query-docs, WebFetch (npm registry), Tavily extract, Tavily search | none | none | 8 / $0.44 |

Result: in both runs the model went straight to Context7 (documentation) and Tavily (web) and used no delegate agent. The historical failure (an orchestrator delegating a research question to the claude-code-guide agent, which lacked those tools) did NOT reproduce.

Limits (mark as UNVERIFIED in any conclusion): one prompt per case; model claude-gw-tier2 only; a non-interactive -p session, not an interactive one; the incident was recorded against an older release (5.0.0), and today's checkout is 6.1.0; no run asked the model to "delegate" or named a guide agent. These runs cannot prove the old failure was fixed, only that the plain-question path currently works.
