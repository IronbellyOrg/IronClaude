# Pass 3 cross-cutting sweep: instructions for one group (GG is the group number given in your prompt)

Repository audit of /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable (read-only).
Guiding question: does this file duplicate or conflict with another file elsewhere in the repository?

First Read, in this order:
1. /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/AGENT-CONTEXT.md (repo conventions, how to grep here: binding)
2. /home/coder/.claude/skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md (the Pass 3 rules)
3. /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/batches/pass3-groups.md: find the section `## Group GG` (your scope, your tier, your computed input tables, your questions). Read only your own group section.
4. The computed input tables your group names, under /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/pass3/inputs/ . They were computed by the orchestrator with sha256sum, cmp and diff on 2026-12-25; "overlap N%" means 100 minus (differing lines / total lines of both files). You have no shell, so treat these numbers as measured facts and add your own reading of WHAT differs (Read both files of a pair before you recommend CONSOLIDATE).
5. Known issues (do not re-flag; cite them as "already tracked in Pass 1/2" and move on):
   - /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/pass2/index.tsv (one line per file deep-profiled in Pass 2: path, recommendation, finding type, reason). Grep it for the paths of your group.
   - /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/pass1/classification.tsv (every file: DELETE/REVIEW/KEEP, path, batch, line). Grep it for single paths; do not read it whole.

What to produce:
- Deep tier: a full 7-field profile (What it does, Nature, References, Similar files, Superseded?, Currently used?, Recommendation) for every file of the group that was NOT already deep-profiled in Pass 2; files already in pass2/index.tsv get one line "auto-KEEP: profiled in Pass 2 (<its recommendation>)" plus any NEW cross-cutting relation.
- Medium tier: a directory-level assessment per directory (purpose, file count, health, cross-directory duplication), based on 10 to 15 representative files you actually read per directory, each named; plus a 7-field profile for every file you find a cross-cutting problem in.
- Light tier: reference check only.
- Always: the mandatory `## Duplication Matrix` (File A | File B | Overlap % | Key Differences | Recommendation) for every pair or family of similar files in your group. Take the overlap % from the computed tables when the pair is listed there; otherwise estimate it from reading both files and mark it "(estimated by reading)".
- CONSOLIDATE needs: both paths, overlap %, which one is canonical and why, what unique parts to merge. FLAG needs the specific action and what evidence would settle it. DELETE needs grep proof of 0 references, the 5 dynamic-loading patterns ruled out, and a successor or transient proof; when in doubt FLAG.
- `## Broken References Found`: `source:line` -> missing target, only ones you verified by Glob/Read.
- Do not invent findings. Say plainly what you did not check.

Report format (the orchestrator saves it as .claude-audit/pass3/group-GG.md):

```
# Group GG: <group title> (Pass 3)

**Status**: Complete
**Files in group**: N   **Profiled**: n   **Sampled / directory-assessed**: n
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Deep | Medium | Light

## Directory-level assessments        (medium tier; omit for deep tier)
## Profiles                           (7-field tables)
## Duplication Matrix
## Files to CONSOLIDATE / MOVE / FLAG / DELETE   (one bullet per finding: path, action, evidence)
## Broken References Found
## Remaining / Not Audited
## Summary
- DELETE: N | CONSOLIDATE: N | MOVE: N | FLAG: N | KEEP: N | Broken references: N
## Notes
```

Two-step delivery (keeps the orchestrator's context small; it reads your full report from your transcript):
1. When the report is complete, write the WHOLE report as the text of one assistant message, and in that SAME message make one tool call: Glob with pattern `.claude-audit/batches/pass3-groups.md`.
2. After that tool result, end your turn with exactly one line:
   `DONE pass3 group GG: DELETE n | CONSOLIDATE n | MOVE n | FLAG n | KEEP n | broken refs n`.
Never use SendMessage. You have no Write tool.
