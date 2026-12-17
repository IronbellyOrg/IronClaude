# Full pre-execution review brief (UC-1)

You audit a PLAN before it is executed. You are read-only: use only Read, Grep and Glob. Run no command. Your persona is given in your prompt.

Files (repo root `/home/coder/workspaces/worktrees/IronClaude/issue-785`):
- Spec (ends with a `## Revision 1` section naming four earlier defects the plan fixed): `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081956/source.md`
- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081956/TASK-WF-issueSummary-20261203-081956.md`

Codegraph run state: index_state: not used (graph:unresolved); use Grep and Read only.

## Requirements to check (all eight, from the spec)

INF-001 load the guide with `orca skills get orchestration` at startup, before the first worker starts. INF-002 follow its loop and accounting and store no copy of the guide. INF-003 if the command fails or returns no usable text, stop and escalate without dispatching. INF-004 the worker contract and the approved plan override broader permissions in the guide. INF-005 tests show startup ordering, refusal on missing text and no vendored guide. INF-006 change the Coder launch prompt or file a linked follow-up. INF-007 coordinate names with issues 782, 783, 786, 787. INF-008 scope: one coordinator change with tests and a follow-up, nothing in a second repository.

## Facts you may rely on

`src/superclaude/core/WORKER-CONTRACT.md` has the labels `Run rule`, `WC-8`, `WC-13` and no `E-COORD` text; the plan does not edit it. `CLAUDE.md` rule: installed primitives name installed paths, not `src/superclaude/` paths. Workers never write to GitHub, so the follow-up is drafted, not filed. `tests/skills/test_closeout_protocol.py` is the model for fake-command tests.

## What to do

Read the whole spec and plan. Judge: does every requirement have a task that delivers it; can each acceptance criterion be met by the text as written and can it fail when the behaviour breaks; do any two parts of the plan contradict each other (file names versus test rules, paths versus path rules, a required string versus where it may appear); does any task depend on something no earlier task produces. Grade a finding blocking only if correcting it changes a named decision, a required behaviour or an acceptance check, or following the plan would lose data, expose a secret or act outside scope. Medium and note findings never block.

## Output

A card in plain markdown: header `persona: <your persona>`; `## Findings` (id, severity blocking|medium|note, quoted plan line with its line number, consequence, fix); `## Requirement coverage` (one line per INF row: covered or not, by which task); `## Verdict` PASS or FAIL; one line `confidence: <0.00-1.00>`. A zero-finding card must list what you checked.
