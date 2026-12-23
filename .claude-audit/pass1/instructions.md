# Pass 1 surface scan: instructions for every batch

Repository root: `/home/coder/workspaces/worktrees/IronClaude/cleanup-audit`. Run date: 2026-12-23.
Rules: `~/.claude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md` and `dynamic-use-checklist.md`.

## Your batch file

`.claude-audit/pass1/input/batch-NN.txt` lists your 50 files (NN is your batch number) with evidence from a
mechanical index of every tracked text file:

- `live_referrers`: files outside `.dev/` that mention this file, with up to 3 `file:line (how)` citations.
  `ambiguous-path`, `basename` and `name` matches can be wrong: check the cited line before you rely on one.
- `dev_record_referrers`: mentions inside `.dev/` (historical task records). These alone do not make a file live.
- `flags`, `identical_copy` (byte-identical twin).

The index cannot see paths built at run time or directory globs. A zero count is a lead, not proof.

## What to do

For each file: Read the first 20-30 lines (skip binary files), then classify DELETE, REVIEW or KEEP.

- KEEP needs one real reference as `file:line`. A test pytest discovers counts (cite `pyproject.toml` testpaths line).
- DELETE needs your own Grep showing zero references (give the pattern and match count), all 5 dynamic-loading
  patterns checked, and a reason the file has no value or has a successor. When unsure, REVIEW.
- A Python file with a wiring indicator (see your agent definition) goes to Need Decision with `[wiring]`.
- Never copy file content that looks like a password, token or key into your report.

## Your reply

You have no Write tool: your final reply IS the batch report and is saved word for word. Return only the report,
in this shape, one line per file, under 25 words per line, every one of the 50 files listed once:

```
# Batch NN Audit (Pass 1)
**Status**: Complete
**Files audited**: X / 50
**Date**: 2026-12-23

## Safe to Delete
- [ ] `path` — reason (grep: 0 references, pattern: "x")

## Need Decision
- [ ] `path` — what it is, why uncertain

## Keep (verified legitimate)
- `path` — referrer:line

## Add to .gitignore
- `pattern` — reason

## Remaining / Not Audited
- none

## Summary
- DELETE: N | REVIEW: N | KEEP: N | .gitignore: N
```
