# Reviewer 3 brief (run 2) (persona: refactorer, class: opus alias)

You audit a PLAN (tasklist) against its SOURCE, before any code is written. You are read-only: use Read, Grep and Glob (and codegraph only when the run state below says fresh). Run no commands. Do not edit anything.

Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md
Source: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/source.md
Repository root (read-only grounding root): /home/coder/workspaces/worktrees/IronClaude/issue-954

Your lens: structure and blast radius. Check the task order and every `Depends on:` line against what each task really needs from earlier tasks; check that the plan reuses what the codebase already has (helpers, constants, test fixtures) instead of duplicating it; check that no task breaks an existing module boundary (for example a module that documents "standard library only"), an existing test, or a repository rule stated in the plan's Constraints; check that a change to a shared type or function names its dependents; and look for work in the plan that the source did not ask for.

Grade each finding by what changes if the text is corrected:
- Blocking (Decision): correcting it changes a named decision, required behaviour, acceptance check or number the plan rests on, or a stated reason is false.
- Blocking (Missing): a required deliverable or step from the source is absent in substance.
- Blocking (Safety): following it would lose data, expose a secret or act outside scope.
- Medium: a real defect in substance that nothing named rests on.
- Note: wording, formatting or label only.
A label word like HIGH is information, not the grade. Report zero findings if you find none, and say what you checked. Do not invent findings.

Cite every finding as `path:line` after Reading that range. Tag any claim you did not confirm by Reading as [INFERRED].

Output: a card in markdown with sections `## Findings` (a table: id, grade, claim, citation), `## Checked and found sound` (what you verified), and `## Self-confidence` (0.00 to 1.00). End by returning the whole card text as your reply.

## What is new in this run

The plan under review is the one regeneration of an earlier plan (package TASK-WF-issueSummary-20261204-053637, archived). `source.md` now ends with a section "Revision 1: review findings to fix in the new plan" (source.md:30-67): six Blocking findings B1 to B6 and a list of Medium and Note defects M1 to M14, N1 to N6 and one advisory item that the new plan had to fix. In addition to your lens, check two things and report them as findings or as "checked and sound":
1. For each of B1 to B6: is it really fixed by the plan text (cite the task lines), or only claimed? A fix that is stated but would not hold against the real code is a finding.
2. Did the new plan introduce a NEW defect while fixing an old one (for example a rule that contradicts another task, a test that cannot pass, a dependency that is missing)?
Do not re-report a defect that the plan has fixed. Do not copy the old findings.

## T1 card excerpt

Tier 1 coverage result (verify or refute by reading the source and the plan):
- The source has no labelled requirement ids, so extraction ran in inference mode: 39 quote-pinned rows INF-001 to INF-039 (source.md:11, 17-24, 36-41, 47-67). Deterministic containment matching (threshold 0.6) matched 33 of 39 (`coverage_pct_union` 0.8462). Unmatched rows, which Tier 1 judged covered by reading the plan: INF-012 (source.md:24, dispatch and run id from Orca), INF-021 (source.md:49, Task 8 dependency), INF-022 (source.md:50, the "writes no file" reading), INF-034 (source.md:62, the route line), INF-036 (source.md:64, `--check` validates `--dispatch`), INF-038 (source.md:66, the `.dev/issues/` and `.dev/tasks/` constraint).
- Tier 1 finding F1: the fallback in Task 5 fires only when a candidate's reason is `WORKTREE_GONE_REASON`, which `_outside_reason` (src/superclaude/cli/sweep/probes.py:2004-2012) returns only when `obs.worktree_path` is known; the plan has no case for a removed worktree whose path Orca no longer reports.
- Tier 1 finding F2: Task 6 stops blocked until an owner states the slack, and Tasks 8 and 10 depend on it.

Context from the GitHub issue body (issue 954; NOT part of source.md, cannot be re-read from the repository, treat as [INFERRED] context). The issue's acceptance criteria are: a valid copy with the original gone gives "finished", labelled as a kept copy; each of changed byte, wrong dispatch id, wrong run id, a prior dispatch's copy, `source_path` not named in the brief, a symlinked copy and a folder outside the root is refused with its own reason; an original that still exists wins over a copy; a kept `failed` or `blocked` contract is never finished; Orca `failed` with a `succeeded` copy gives a conflict row; the sweep writes no file; `contract keep --check` exits non-zero on a missing copy and on a changed original; the worker instruction text says never to run `orca worktree rm` before `--check` passes; a live run on a new Run shows finished rows for workers whose worktrees were removed. Check that each of these is delivered by some task's acceptance criteria.

## Grounding

codegraph run state: index_state=fresh checked_at=2026-12-04T05:40:03Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-954 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-954

(The index reported pending reference resolution after an interrupted run, so caller rows can be missing. Treat every codegraph row as a lead, Read before citing, and never conclude "no callers" from an empty answer.)

Read the whole source (`source.md`, 67 lines) and the whole plan yourself; cite line numbers of the files as they are on disk. Useful code ranges: src/superclaude/cli/sweep/probes.py:824-865 and 2001-2058, src/superclaude/cli/sweep/classify.py:359-379 and 663-690 and 916-935, src/superclaude/cli/sweep/models.py:75-91 and 173 onward, src/superclaude/core/WORKER-CONTRACT.md:292-293, tests/skills/test_worker_contract.py:488-497.
