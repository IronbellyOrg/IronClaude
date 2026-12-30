# Reference Documentation

This folder holds reference material: troubleshooting guides, diagnostic procedures, and format contracts. It does not tell you which command to use for a job; for that, read [How We Work](../user-guide/how-we-work.md), or run `/sc:recommend "<what you want to do>"`. For the syntax of each command, see the [Commands Reference](../user-guide/commands.md).

## Troubleshooting

| Document | Use it when |
|---|---|
| [common-issues.md](./common-issues.md) | You hit a frequent problem and want the quick fix |
| [troubleshooting.md](./troubleshooting.md) | The quick fixes did not work and you need a step-by-step diagnosis |
| [diagnostic-reference.md](./diagnostic-reference.md) | You need to check installed context files and configuration by hand |
| [mcp-server-guide.md](./mcp-server-guide.md) | An MCP server will not start, connect, or respond |

## Contracts and design notes

| Document | What it defines |
|---|---|
| [pm-agent-autonomous-reflection.md](./pm-agent-autonomous-reflection.md) | How the PM agent reflects on its own work and saves tokens (historical design, 2025-10-17) |
| [claude-code-history-management.md](./claude-code-history-management.md) | How Claude Code stores conversation history and how to rotate it |
| [model-aliases.md](./model-aliases.md) | How `opus`, `sonnet` and `haiku` map to ccsession tiers, and the allow-list of the model-alias policy test |
| [complexity-framework.md](./complexity-framework.md) | How complexity is scored: seven factors from 0 to 3, the area rule, the bands, the labelled examples, the consumers and the tier rule for issue templates (the tier rule ships as the core file `ISSUE-TIERS.md`; no other consumer reads a score yet) |
| [complexity-evaluator-evaluation.md](./complexity-evaluator-evaluation.md) | Where the complexity evaluator should live (Review Panel, skill or script library) and how to compare a script baseline, a small model and Jev |
| [complexity-rescore-evidence.md](./complexity-rescore-evidence.md) | The evidence of the blind re-scores of the complexity framework: 5 fit items by the same model family and all 12 holdout items by another model family, with the figures and the proxy-log lines |
| [complexity-rating-disagreement-diagnosis.md](./complexity-rating-disagreement-diagnosis.md) | Why the complexity ratings given at filing and at claim disagree with the level judged from the finished work, with counts (issue 1630) |
| [Complexity test set and scorer comparison: protocol](./complexity-test-set-design.md) | How the answer set is built, how scorers are compared, and how the final confirmation works; design only |
| [complexity-test-set-counts.md](./complexity-test-set-counts.md) | The method and counts of the complexity test set so far: version 2 ratings, the sealed final set and their limits |
| [review-panel-callers.md](./review-panel-callers.md) | How the four callers (spec-panel, reflect, workflow, cli-eval) reach the shared review helpers in `src/superclaude/cli/review/`, and who decides the verdict |
| [review-panel-live7.md](./review-panel-live7.md) | The shape of the live 7-reviewer panel (`@live7`), its `tier2b` model list and how to switch it on (issue 346) |
