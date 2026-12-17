## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue). The recorded environment and one RULES.md line citation have moved; the routing problem itself is not shown to be fixed.

### Summary

The issue reports that documentation and web research questions skip the Context7 and Tavily tools. In one recorded case the lookup went to an agent without those tools. It asks for a narrow routing rule: use those tools directly, or delegate only to an agent that has them, and keep native tools as a fallback.

- **Effort estimate:** 3 hours
- **Complexity:** simple
- **Type:** bug
- **First next step:** `/sc:troubleshoot "Research questions skip the Context7 and Tavily MCP tools: ..." --type bug --depth quick --context .dev/issues/597/issue-summary.md --scope src/superclaude/core`

### Files

- Summary: `.dev/issues/597/issue-summary.md`
- Next steps: `.dev/issues/597/next-steps.md`
- Analysis: `.dev/issues/597/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
