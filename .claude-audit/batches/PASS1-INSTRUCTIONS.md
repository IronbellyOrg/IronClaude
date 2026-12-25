# Pass 1 surface scan: instructions for one batch (NN is the batch number given in your prompt)

Repository audit of /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable (read-only). 69 batches in total.

First Read these three files, in this order:
1. /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/AGENT-CONTEXT.md (repo conventions, how to grep here, dynamic-loading conventions: binding)
2. /home/coder/.claude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md (the Pass 1 rules)
3. /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/batches/pass1-batch-NN.txt (your batch: up to 50 file paths relative to the repo root, one per line)

Then classify EVERY file of your batch as DELETE, REVIEW or KEEP by the 4-step protocol (read the first 20-30 lines, grep for references, check imports/loaders, categorize). Check the dynamic-loading patterns before any DELETE. Python files also get the wiring check of your agent definition (prefix `[wiring]` in Need Decision).

You have no Write tool. Your final message must be the complete batch report and nothing else, in exactly the Pass 1 output format of your agent definition (title `# Batch NN Audit (Pass 1)`, Status, Files audited X / Y assigned, Date 2026-12-25, then the sections Safe to Delete, Need Decision, Keep (verified legitimate), Add to .gitignore, Remaining / Not Audited, Summary). The orchestrator saves it as .claude-audit/pass1/batch-NN.md.

Line rules: one line per file, every file of the batch appears exactly once across Safe to Delete / Need Decision / Keep / Remaining. Each Keep line: `path` — purpose in a few words (referenced by: path:line, or the named loading convention). Each Safe to Delete line carries the exact grep pattern, where it was searched and the 0 count, plus the successor or why it is transient. Each Need Decision line says what the file is and exactly why it is uncertain (for example: stale version-pinned record, no loader found, duplicate of X, describes things that no longer exist, test whose target is gone). Keep each line under 300 characters. Do not pad; do not invent a finding; a batch with zero DELETE is valid.

Delivery: do NOT use SendMessage or any other tool to deliver the report. End your turn with the report as your plain final text. Read the first lines of every text file in your batch (not a sample); if you could not, say so in a one-line method note under Remaining / Not Audited.

Two-step delivery (this replaces "your final message must be the complete report"; it keeps the orchestrator's context small, the orchestrator reads your full report from your transcript):
1. When the report is complete, write the WHOLE report as the text of one assistant message, and in that SAME message make one tool call: Glob with pattern `.claude-audit/batches/pass1-batch-NN.txt` (a harmless call, so your turn does not end yet).
2. After that tool result, end your turn with exactly one line: `DONE batch NN: DELETE n | REVIEW n | KEEP n | not audited n`.
Never use SendMessage.
