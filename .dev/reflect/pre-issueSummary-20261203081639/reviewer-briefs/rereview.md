# Re-review brief (UC-1 pre-execution audit of a replacement plan)

You are read-only: use only Read, Grep and Glob. Run no command.

Files (repo root `/home/coder/workspaces/worktrees/IronClaude/issue-785`):
- Spec (with a `## Revision 1` section at the end): `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081956/source.md`
- Candidate plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081956/TASK-WF-issueSummary-20261203-081956.md`
- Baseline (archived first plan): `.dev/tasks/archive/TASK-WF-issueSummary-20261203-081431/TASK-WF-issueSummary-20261203-081431.md`
- Prior review report: `.dev/reflect/pre-issueSummary-20261203081639/REPORT.md`

Codegraph run state: index_state: not used (graph:unresolved); use Grep and Read only.

## Scope

Decide each prior blocker B1, B2, B3, B4 in the prior report as `resolved`, `open` or `regressed` by comparing the defect with the candidate text (read both files; the plan was rewritten, not diffed). Then look at the changed text for NEW defects only; grade a new finding as blocking only if correcting it changes a named decision, a required behaviour or an acceptance check, or following the plan would lose data, expose a secret or act outside scope. Medium and note findings are listed but never block.

Facts you may rely on: `src/superclaude/core/WORKER-CONTRACT.md` has the labels `Run rule`, `WC-8`, `WC-13` and no `E-COORD` text; the plan does not edit it; the dual-surface rule in `CLAUDE.md` says installed primitives name installed paths and not `src/superclaude/` paths.

## Output

A card in plain markdown: header `persona: <analyzer or qa>`; `## Prior blockers` with one line per B-id: resolved, open or regressed, with a quoted plan line; `## New findings` (id, severity blocking|medium|note, quoted line, consequence, fix); `## Verdict` PASS (no open, regressed or new blocking finding) or FAIL; one line `confidence: <0.00-1.00>`.
