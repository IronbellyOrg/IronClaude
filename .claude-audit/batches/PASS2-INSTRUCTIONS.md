# Pass 2 structural audit: instructions for one batch (NN is the batch number given in your prompt)

Repository audit of /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable (read-only).

Pass 2 covers the flagged subset of Pass 1: every file Pass 1 put under "Need Decision" (REVIEW, including the
`[wiring]` ones). Pass 1 DELETE files are excluded. Pass 1 KEEP files with no flag are not re-audited.

First Read these files, in this order:
1. /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/AGENT-CONTEXT.md (repo conventions, how to grep here, dynamic-loading conventions: binding)
2. /home/coder/.claude/skills/sc-cleanup-audit-protocol/rules/pass2-structural-audit.md (the Pass 2 rules)
3. /home/coder/.claude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md (the profile format)
4. /home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable/.claude-audit/batches/pass2-batch-NN.txt (your batch: one line per file, `path<TAB>the Pass 1 note`)

The Pass 1 note is a lead from a fast scan, not a fact: verify it yourself. Read each file properly (not only the
first lines), trace its references, and decide.

For EVERY file of your batch produce the complete 8-field profile table of the template (What it does, Nature,
References, CI/CD usage, Superseded by / duplicates, Risk notes, Recommendation, Verification notes). For a file whose
Pass 1 note starts with `[wiring]` add the 9th field **Wiring path** (Declaration -> Registration -> Invocation, each
with `path:line` or `MISSING`) as your agent definition says.

Rules for the Recommendation field:
- One of KEEP / MOVE / DELETE / FLAG, then the finding type (VERIFIED OK, STALE, MISPLACED, STRUCTURAL ISSUE, BROKEN REFS,
  or a wiring type), then the reason in one sentence.
- DELETE only with: exact grep pattern, where searched, 0 count, the 5 dynamic-loading patterns ruled out, no CI/CD use,
  and a successor or proof the file is transient. Otherwise FLAG with the specific action a developer should take and
  what evidence would settle it.
- MOVE needs the target path and the list of references to update.
- For documentation, verify 3 to 5 technical claims against the code (do the named files, commands, flags exist?) and
  name the ones that are false. "This doc describes things that do not exist" is the highest-value finding.
- For tests, check the import target still exists and the file is discovered by pytest.
- For a module that is imported only by its own tests, say so plainly, and say whether any production code path
  (CLI command, entry point, skill script, hook) reaches it.
- Do not invent findings. VERIFIED OK is a valid result when the Pass 1 doubt does not hold; say what you checked.

Report format (the orchestrator saves it as .claude-audit/pass2/batch-NN.md):

```
# Batch NN Audit (Pass 2)

**Status**: Complete
**Files audited**: X / Y assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: NN

## Profiles

### `path`

| Field | Value |
|-------|-------|
| **What it does** | ... |
... (8 or 9 rows)

## Broken References Found
- [ ] `source:line` -> `missing/path` — context   (or "(none)")

## Remaining / Not Audited
- (none)   or the files not reached, with the reason

## Summary
- KEEP: N | MOVE: N | DELETE: N | FLAG: N | Broken references: N
```

Two-step delivery (keeps the orchestrator's context small; it reads your full report from your transcript):
1. When the report is complete, write the WHOLE report as the text of one assistant message, and in that SAME message
   make one tool call: Glob with pattern `.claude-audit/batches/pass2-batch-NN.txt` (a harmless call, so your turn does
   not end yet).
2. After that tool result, end your turn with exactly one line:
   `DONE pass2 batch NN: KEEP n | MOVE n | DELETE n | FLAG n | broken refs n | not audited n`.
Never use SendMessage. You have no Write tool.
