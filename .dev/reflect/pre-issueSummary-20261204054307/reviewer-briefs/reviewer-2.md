# Reviewer 2 brief (persona: qa, class: haiku alias)

You audit a PLAN (tasklist) against its SOURCE, before any code is written. You are read-only: use Read, Grep and Glob (and codegraph only when the run state below says fresh). Run no commands. Do not edit anything.

Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/TASK-WF-issueSummary-20261204-053637.md
Source: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/source.md
Repository root (read-only grounding root): /home/coder/workspaces/worktrees/IronClaude/issue-954

Your lens: coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check each task's `Acceptance criteria:` for a check that cannot fail when the behaviour is wrong, a check that names a command or file that does not exist, a requirement the source states that no task delivers, and a task that does more than the source asked.

Grade each finding by what changes if the text is corrected:
- Blocking (Decision): correcting it changes a named decision, required behaviour, acceptance check or number the plan rests on, or a stated reason is false.
- Blocking (Missing): a required deliverable or step from the source is absent in substance.
- Blocking (Safety): following it would lose data, expose a secret or act outside scope.
- Medium: a real defect in substance that nothing named rests on.
- Note: wording, formatting or label only.
A label word like HIGH is information, not the grade. Report zero findings if you find none, and say what you checked. Do not invent findings.

Cite every finding as `path:line` after Reading that range. Tag any claim you did not confirm by Reading as [INFERRED].

Output: a card in markdown with sections `## Findings` (a table: id, grade, claim, citation), `## Checked and found sound` (what you verified), and `## Self-confidence` (0.00 to 1.00). End by returning the whole card text as your reply.

## T1 card excerpt

Tier 1 coverage result (verify or refute by reading the spec body below and the plan):
- The spec has no labelled requirement ids, so extraction ran in inference mode: 12 quote-pinned rows INF-001 to INF-012 (source.md:11 and 17-24). Deterministic containment matching (threshold 0.6) matched 11 of 12 (`coverage_pct_union` 0.9167). INF-008 (source.md:20) matched none at 0.5; Tier 1 judged it covered by Tasks 1, 7 and 8. INF-010 (source.md:22, the `.gitignore` rule) was matched by the word-overlap matcher to Task 1; the task that actually carries it is Task 4.
- F2 (Tier 1): Task 8 asserts the skipped-window text produced by Task 6 but lists `Depends on: Task 7` only.
- F4 (Tier 1): Task 10 needs live Orca operations that the plan executor may not be permitted to run; the plan says to stop as blocked.

Context from the GitHub issue body (issue 954; NOT part of source.md, cannot be re-read from the repository, treat as [INFERRED] context). The issue's acceptance criteria are: a valid copy with the original gone gives "finished", labelled as a kept copy; each of changed byte, wrong dispatch id, wrong run id, a prior dispatch's copy, `source_path` not named in the brief, a symlinked copy and a folder outside the root is refused with its own reason; an original that still exists wins over a copy; a kept `failed` or `blocked` contract is never finished; Orca `failed` with a `succeeded` copy gives a conflict row; the sweep writes no file; `contract keep --check` exits non-zero on a missing copy and on a changed original; the worker instruction text says never to run `orca worktree rm` before `--check` passes; a live run on a new Run shows finished rows for workers whose worktrees were removed. Check that each of these is delivered by some task's acceptance criteria.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T05:40:03Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-954 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-954

(The index reported pending reference resolution after an interrupted run, so caller rows can be missing. Treat every codegraph row as a lead, Read before citing, and never conclude "no callers" from an empty answer.)

### .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/source.md:1-28

```markdown
# Summary: #954 [FEATURE] Keep each worker's return contract before its worktree is removed (superclaude contract keep)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/954
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex (new CLI group, trust validation across sweep modules, coordinator protocol change), so it hands off to `/sc:design`; the issue does state acceptance criteria.

## What the issue asks for

`superclaude sweep run` can only call a worker finished when it reads that worker's `return-contract.yaml`, and the worktree holding it is later removed. The issue asks for a new `superclaude contract keep` command that the coordinator runs at admit to copy the contract (with a receipt) into `.dev/run-contracts/<dispatch id>/` in the Coordinator checkout, a `--check` gate that must pass before `orca worktree rm`, and a read-only sweep fallback that reads the kept copy by dispatch id after strict trust checks. Orca's outcome alone must never finish a row. The accuracy check found the issue still current.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/main.py | Register the new `contract` group (none exists). |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/ (new `contract.py`, assumed) | Writer, receipt and `--check`. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py | `_read_contracts` skips absent candidates; `WORKTREE_GONE_REASON` exists at line 2001 but only for out-of-root paths. Fallback goes here. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/models.py, classify.py, report.py | Carry dispatch identity, enforce failed/blocked/conflict rules, show kept-copy source. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md | Add keep-at-admit and the pre-removal gate (removal rule at line 292). |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/.gitignore | No `.dev/run-contracts/` rule yet. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/ and tests/cli/ | Extend sweep tests; add `tests/cli/test_contract_keep.py` (proposed). |
| Orca (worker-list, worktree rm, Run binding) | Source of dispatch id and run id; Run binding risk (#755, #786). |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
```

### src/superclaude/core/WORKER-CONTRACT.md:292-293

```markdown
- After a child's result is admitted, the coordinator merges the child branch into the feature branch, then removes the child with `orca worktree rm` and deletes its branch; a discarded experiment is removed without merging; a merge conflict is stopped and reported, never resolved automatically.
- It never removes a worktree or branch that holds unmerged commits, an open PR, uncommitted changes, an unfinished `/sc:implement` ledger, or a report it has not read, without the user's instruction. It never runs one managed package in two worktrees at once.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 new `contract keep` command copies contract and receipt into `.dev/run-contracts/<dispatch id>/` (source.md:11) | Task 2 (matcher: Task 9, 0.8333) | covered | plan line 40 |
| INF-002 `--check` gate before `orca worktree rm` (source.md:11) | Task 3, Task 9 (matcher: Task 9, 0.8571) | covered | plan line 55, 141 |
| INF-003 read-only sweep fallback by dispatch id with strict trust checks (source.md:11) | Task 5, Task 6 (matcher: Task 5, 0.9167) | covered | plan line 82, 100 |
| INF-004 Orca outcome alone must never finish a row (source.md:11) | Task 7 (matcher: Task 7, 0.8571) | covered | plan line 114 |
| INF-005 register the new `contract` group (source.md:17) | Task 4 (matcher: Task 4, 0.6667) | covered | plan line 67 |
| INF-006 writer, receipt and `--check` (source.md:18) | Task 2, Task 3 (matcher: Task 2, 1.0) | covered | plan line 40, 55 |
| INF-007 `_read_contracts` and `WORKTREE_GONE_REASON` fallback in probes.py (source.md:19) | Task 5 (matcher: Task 5, 0.625) | covered | plan line 82 |
| INF-008 carry dispatch identity, enforce failed/blocked/conflict rules, show kept-copy source (source.md:20) | Task 1, Task 7, Task 8 (matcher: none, best 0.5 Task 6) | covered by reading | plan line 29, 114, 126 |
| INF-009 add keep-at-admit and the pre-removal gate to WORKER-CONTRACT.md (source.md:21) | Task 9 (matcher: Task 9, 1.0) | covered | plan line 141 |
| INF-010 add a `.dev/run-contracts/` ignore rule (source.md:22) | Task 4 (matcher: Task 1, 1.0, matcher error) | covered | plan line 67 |
| INF-011 extend sweep tests and add tests/cli/test_contract_keep.py (source.md:23) | Tasks 2 to 8 (matcher: Task 4, 0.9) | covered | plan line 40-140 |
| INF-012 Orca as the source of dispatch id and run id; Run binding risk (source.md:24) | Task 5, Task 9, Task 10 (matcher: Task 10, 0.625) | covered | plan line 82, 141, 156 |
