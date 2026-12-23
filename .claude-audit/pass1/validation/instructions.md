# Spot-check instructions

Repository root: `/home/coder/workspaces/worktrees/IronClaude/cleanup-audit`. Run date: 2026-12-23.

Your sample file `.claude-audit/pass1/validation/sample-N.md` lists findings from a Pass 1 surface scan. Verify every
one from scratch: read the file and run your own Grep. Do not trust `.claude-audit/pass1/input/` or the batch reports.
Mentions under `.dev/` and `.claude-audit/` do not make a file live.

- KEEP is wrong if the cited line does not exist or does not show that the file is used or is deliberately kept, and
  you find no other real use.
- DELETE is wrong if anything outside `.dev/` uses the file, or could load it (globs, built paths, registries, packaging).
- REVIEW is wrong if a stated fact is false.
- A right classification with a wrong citation line is a DISCREPANCY of type INCOMPLETE; say the right line.

## Your reply

You have no Write tool: your final reply is saved word for word. Return only this, one line per finding:

```
# Validation sample N
- `path` — CONFIRMED
- `path` — DISCREPANCY (FALSE NEGATIVE | FALSE POSITIVE | LAZY | MISCLASSIFICATION | INCOMPLETE): what is wrong, with file:line

## Summary
- checked: N | confirmed: N | discrepancies: N | wrong classification: N
```
