# 597: 20 captured tests, Tier 3 and Tier 4 models (2026-11-24, owner-authorized)

| Model | Prompt | First tool | MCP calls (Context7/Tavily) | Native web (WebSearch/WebFetch) | Delegate agent | Turns | Cost USD | Error |
|---|---|---|---|---|---|---|---|---|
| Qwen3.8_max | p1 | Skill | 0 | 2 | none | 7 | 0.799 | ? |
| Qwen3.8_max | p2 | context7-resolve-library-id | 2 | 0 | none | 3 | 0.238 | ? |
| Qwen3.8_max | p3 | Tavily-tavily_extract | 4 | 0 | none | 5 | 0.325 | ? |
| Qwen3.8_max | p4 | Skill | 0 | 0 | none | 4 | 0.465 | ? |
| Qwen3.8_max | p5 | WebFetch | 0 | 3 | none | 6 | 0.393 | ? |
| claude_haiku_5_5 | p1 | WebFetch | 0 | 5 | none | 7 | 0.201 | ? |
| claude_haiku_5_5 | p2 | context7-resolve-library-id | 2 | 0 | none | 3 | 0.029 | ? |
| claude_haiku_5_5 | p3 | WebFetch | 1 | 3 | none | 5 | 0.344 | ? |
| claude_haiku_5_5 | p4 | Skill | 0 | 0 | none | 4 | 0.095 | ? |
| claude_haiku_5_5 | p5 | WebFetch | 0 | 3 | none | 5 | 0.221 | ? |
| glm_5.3 | p1 | Tavily-tavily_search | 1 | 0 | none | 2 | 0.207 | ? |
| glm_5.3 | p2 | context7-resolve-library-id | 2 | 0 | none | 3 | 0.212 | ? |
| glm_5.3 | p3 | Tavily-tavily_search | 5 | 0 | none | 6 | 0.368 | ? |
| glm_5.3 | p4 | Skill | 0 | 0 | none | 4 | 0.421 | ? |
| glm_5.3 | p5 | Tavily-tavily_extract | 1 | 0 | none | 2 | 0.276 | ? |
| gpt_6_luna | p1 | Skill | 0 | 3 | none | 6 | 0.892 | ? |
| gpt_6_luna | p2 | Skill | 3 | 0 | none | 6 | 0.408 | ? |
| gpt_6_luna | p3 | Tavily-tavily_search | 5 | 2 | none | 8 | 0.603 | ? |
| gpt_6_luna | p4 | Skill | 2 | 1 | none | 8 | 0.630 | ? |
| gpt_6_luna | p5 | Skill | 2 | 1 | none | 7 | 0.723 | ? |

Notes: "Error" column shows `?` where the result event had is_error false (a jq quirk), so no run errored. Total cost about $7.85 for 20 sessions. Each session: `--max-turns 6 --max-budget-usd 1`, no Bash/Edit/Write tools.

Prompts: p1 = the original incident question (hide thinking and tool-call details in Claude Code); p2 = Pydantic v2 before-validator docs; p3 = latest Playwright release; p4 = Anthropic Python SDK streaming docs; p5 = Claude Code status line settings.

Readout (counts from the table, not a statistical result):
- Delegate agent used: 0 of 20 (and 0 of 2 in the earlier Tier 2 runs). The delegation half of the 597 bug did not reproduce.
- Library-docs question (p2): all 4 models used Context7.
- Current-web question (p3): all 4 used Tavily; Haiku also used native WebFetch.
- Claude Code questions (p1, p5): 5 of 8 sessions used native WebFetch/WebSearch and no Context7 or Tavily (Qwen p1 and p5, Haiku p1 and p5, GPT 6 Luna p1). GLM 5.3 used Tavily on both. The native-tool preference in the issue reproduced on this question type.
- p4 (Anthropic SDK): 3 of 4 models answered after a Skill call with no search tool at all; GPT 6 Luna used Context7/Tavily and native web after a Skill call.
