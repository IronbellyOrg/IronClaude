# FINAL review brief (managed archive gate, attempt 1)

Do not trust the implementer's report. You are the one independent reviewer of the whole package. Read the real current files; the ledger's line numbers are pointers recorded at review time and a later task can move them, so a moved line number alone is never `issues`.

Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-923
Package: /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401
- Plan (all 8 tasks, their acceptance criteria and the `## Constraints`): ./TASK-WF-planSourceR3Rev1-20261201-085401.md
- Ledger: ./progress.md (8 `complete` lines, all `verdict=compliant`)
- Evidence logs: ./artifacts/*.log; per-task review inputs and notes: ./artifacts/retries/T<n>/ (prompt-1-1.md, notes.md for T2, T6, T7)
- Delivery files, current contents (read them): the files named in the `files=` fields of the ledger: `.dev/issues/923/rescore/*` (12 files), `docs/reference/complexity-rescore-evidence.md`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`.
- Source records the page copies from: `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md`, `.dev/issues/923/breadth-fix.md` (these three must be unchanged, staged new files).

Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:57:58Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-923; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-923. Call codegraph only when index_state: fresh, never to widen scope.

What to do:
1. For every task T1 to T8, verify each acceptance criterion against the real current files and the logs under ./artifacts/. Return `pass` or `issues` with `path:line` evidence per task.
2. Check every `## Constraints` item of the plan against the end state (documents only; nothing under `scripts/`, `tests/`, `src/`, `.claude/`; no em dash or en-dash range in new text; every number in new text equals the local record it comes from; the scorer-model statement limited to what the records show; issue numbers plain text; no `gh` call).
3. Read the notes files (`./artifacts/retries/T2/notes.md`, `T6/notes.md`, `T7/notes.md`) and the saved prompts `./artifacts/retries/T<n>/prompt-1-1.md`. A notes entry whose four checklist answers are all `n` is noted, not an unmet AC. Compare each saved prompt, after its first line (a start sha) and outside the seven slots, with the closed template in /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md (the code block that starts "Review one task for spec compliance."); blank-line and trailing-whitespace differences are a note, any changed, added, removed or reordered non-blank line is `issues`.
4. Apply the severity test: return `issues` only for a blocking defect at the end state, meaning an unmet acceptance criterion, a false claim in delivered text or code, a harmful write, or a violated plan constraint, each with a quote or `path:line` anchor. A defect of form only, or a real but non-blocking weakness, is a note: list it, and do not return `issues` for it.

Return: `FINAL: pass` or `FINAL: issues`, then one line per task `T<n>: met|unmet` with `path:line` evidence tokens, then your notes (non-blocking) and, for `issues`, each blocking finding with its anchor. You are read-only (Read, Grep, Glob only). Do not read /tmp scratch files.
