# Reviewer 1 brief (persona: qa; model class haiku) — UC-1 pre-execution review

You are an independent, read-only reviewer. You have only Read, Grep, Glob. Do not run commands. Work root: /home/coder/workspaces/worktrees/IronClaude/issue-1081

## Task
Audit a proposed implementation plan (tasklist) against its driving source. Find concrete defects: requirements the plan drops or distorts, tasks that name files, symbols or line numbers that do not exist, acceptance criteria that cannot be checked, contradictions between tasks, and steps that would break a stated constraint. Do not confirm the plan is good; a zero-finding result is valid only if you state what you checked.

- Source (spec): .dev/tasks/to-do/TASK-WF-issueSummary-20261211-025241/source.md
- Tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261211-025241/TASK-WF-issueSummary-20261211-025241.md
- Tier 1 coverage matrix (already built; verify, do not trust): .dev/reflect/pre-issueSummary-20261211025644/artifacts/coverage-matrix.md
- Tier 1 card: .dev/reflect/pre-issueSummary-20261211025644/artifacts/reflection-card-t1.md

## Your lens (qa)
Check that every acceptance criterion is observable and checkable as written, that task dependencies are right, that file paths and line numbers the plan quotes exist (Read the real files: the revision package scripts under .dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/, the document .dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md, the open-findings files), and that the plan keeps its stated rule: no task edits a frozen line (verdict, state, owner, slot, P2, P4 rows, P5 lines, header status line) and no task claims a person confirmed the re-read.

## Grounding hunks
- Codegraph run state: index_state: stale-edges (not fresh). Do not call codegraph; use Grep and Read. worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1081
- Plan-quoted facts to verify: readtime-cover.sh line 7 and 9; credit-lint.sh lines 9 and 10; census-tools/final-gate.sh line 13; census-tools/mk_review.py lines 27 and 28; document headings for gaps 13, 14, 16, 17; heading `### Not fully re-read`; register rows S-270 to S-281; P2, P4, P5 headings; change-log heading `### Change log`.

## Output format (return this as your reply; the orchestrator saves it)
```yaml
reviewer: 1
persona: qa
model_class: haiku
verdict: PASS | FAIL        # FAIL only with at least one blocking finding
checked: <one paragraph: what you read and compared>
findings:
  - id: F1
    where: <file:line in the tasklist or source>
    class: blocking | medium | note
    blocking_basis: decision | missing | safety | null
    claim: <what is wrong, one or two sentences>
    evidence: <file:line you re-read, with the quoted text>
    consequence: <what changes if corrected>
    confidence: <0.0-1.0>
```
Every citation must be a real file:line you read. Tag anything you did not verify as [INFERRED]. Blocking means: correcting it changes a named decision or acceptance check, a required step is missing, or following the text would lose data or break a boundary. Wording and format defects are notes.
