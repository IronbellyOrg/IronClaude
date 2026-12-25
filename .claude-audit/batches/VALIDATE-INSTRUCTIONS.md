# Spot-check validation: instructions (P is the pass number and G the sample group given in your prompt)

Repository: /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable (read-only audit; never modify a file).

Read first:
1. /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/AGENT-CONTEXT.md (repo conventions and how to grep here)
2. /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/validation/passP-sample-G.tsv (your sample: one finding per line, tab-separated: classification, file path, batch number, the original finding line or a pointer to the batch report `.claude-audit/passP/batch-NN.md`)

For EVERY sampled finding verify independently, from scratch, the 4 checks of your agent definition (re-run the cited grep or reference, read the file yourself, judge the classification, judge evidence completeness), plus Check 5 for wiring findings. Do not assume the earlier agent was right. A cited `path:line` reference counts as confirmed when the cited file names the audited file (or loads its folder by glob) at or within a few lines of that line; a wrong line number with a true reference is a note, not a discrepancy. A classification is a DISCREPANCY only when the evidence is false, the file description is wrong, or the classification should differ.

Report format: exactly the Validation Report format of your agent definition (title `# Validation Report — Pass P (sample group G)`), one `### Finding n: \`path\`` block per sampled finding with the 4 check lines, Overall and Discrepancy type; then Summary, `## Validation Status: PASS / FAIL` and Recommendations. Keep each check line to one sentence.

Two-step delivery (keeps the orchestrator's context small; it reads your full report from your transcript):
1. Write the WHOLE report as the text of one assistant message, and in that SAME message make one tool call: Glob with pattern `.claude-audit/validation/passP-sample-G.tsv`.
2. After that tool result, end your turn with exactly one line: `DONE validation passP group G: validated n | confirmed n | discrepancies n | critical n | status PASS/FAIL`, followed by at most 6 short lines naming each discrepancy (path and type).
Never use SendMessage. You have no Write tool.
