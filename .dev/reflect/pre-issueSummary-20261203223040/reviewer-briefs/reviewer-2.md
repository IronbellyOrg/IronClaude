# Reviewer 2 brief (persona: qa; model class: haiku alias)

You audit a PLAN against its SPEC before any code is written (UC-1, pre-execution). You are read-only: use only Read, Grep and Glob. Run no shell, no git, edit nothing. Audit the hunks below and what you can Read from the repository root `/home/coder/workspaces/worktrees/IronClaude/issue-820`.

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222150/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222150/TASK-WF-issueSummary-20261203-222150.md`. Read both in full first.

Your lens (qa): coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Check that every task has acceptance criteria that an executor can observe, that every file, symbol and test name the plan cites exists in the repository (Grep and Read to confirm), and that no spec requirement is silently dropped.

Return ONE markdown card in your final message (the orchestrator saves it). Required shape:

1. `## Verdict` one line: PASS or FAIL for the plan as it stands, with one sentence why.
2. `## Deviations` a table with columns: id (D-1...), location (file:line, plan or repo), claim (one sentence), label (HIGH, MEDIUM or LOW), grade, evidence (a short verbatim quote with its file:line), fix (one sentence).
   Grade each row exactly as one of: `Blocking (Decision)`, `Blocking (Missing)`, `Blocking (Safety)`, `Medium:` or `Note:`. A row is Blocking only when correcting it would change a named decision, required behaviour or acceptance check the plan rests on (Decision), a required deliverable or step named by the spec is absent in substance (Missing), or following the plan would lose or expose data or break a safety boundary (Safety); say which and name the affected task. A real weakness nothing named rests on is `Medium:`; wording, formatting or a wrong label on a true statement is `Note:`. The label (HIGH/MEDIUM/LOW) is information, not the grade.
3. `## Checked, no defect` a bullet list of what you checked and found sound (a zero-finding area is valid; say what you checked).
4. `## Self-reported confidence` a number 0.00 to 1.00, then the line `reviewer_model_self_report: <the model you are running as>`.

Rules: every citation is `file:line` and must be re-read by you before you quote it; tag any claim you cannot cite as `[INFERRED]` at the start of the line; findings you cannot tag either way are dropped. Do not invent requirements. A review that finds nothing must say what it checked.

## T1 card excerpt

### Coverage / acceptance (qa slice)

Pass 1 (labeled IDs) found 0 requirement IDs in the spec. Pass 2 inferred 7 rows, all on source.md:11 (the spec's one requirement paragraph). The deterministic containment matcher (threshold 0.6, single task item) matched 4 of 7 (artifacts/coverage-matrix.yaml: coverage_pct_union 0.5714, S_dev_density 0.4286). The 3 rows it did not match are, on a manual read, spread over several tasks, so they are matcher misses and not necessarily plan gaps:

| Row | Requirement (source.md:11) | Matcher | Manual read |
|---|---|---|---|
| INF-001 | slo_numbers has no caller; a small reader (status field or command) must be built | none (0.455) | covered by plan Task 5 (cycle.slo_report) and Task 7 (slo verb), plan lines 78-119 |
| INF-002 | reach audit.jsonl.2 to .4 | Task 2 (0.875; a false hit, the real owner is Task 3) | covered by Task 3 (plan line 52) |
| INF-003 | bigger read budget | none (0.5) | covered by Task 3 (plan line 56) |
| INF-004 | handle-identity guard (DC-1) first | Task 1 | covered by Task 1 (plan line 28) |
| INF-005 | review recorded as issue comment or ledger line; owner decides in chat | Task 10 | covered by Task 10 (plan line 145) |
| INF-006 | three owner decisions are still open | Task 9 | covered by the Constraints section (plan line 19-24) and Tasks 9 and 10 |
| INF-007 | someone must run the four numbers and review them with the owner | none (0.353) | NOT done by the plan: the Constraints section (plan line 19) excludes the review itself because the watcher is not live; the plan only delivers the reader and the runbook |

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:21:50Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-820 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-820

(index_state is not fresh: do not call codegraph; use Read, Grep and Glob only.)

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222150/source.md:1-28

```markdown
# Summary: #820 [FEATURE] Issue watcher W12: Seven-day service-level review after the first live enable (FU-10)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/820
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex issues always go to brainstorm, which hands off to `/sc:design`; the owner decisions (who posts, where the reader lives, enable date) are still open.

## What the issue asks for

After the issue watcher has been live for seven days, someone must run the four service-level numbers (p95 approval-to-launch, exit-0 share, claimed share, stale count) and review them with the owner. The function that computes them, `slo_numbers`, has no caller today, so a small reader (a `status` field or a command) must be built first. That reader must reach the older audit files `audit.jsonl.2` to `.4`, use a bigger read budget, and first get the handle-identity guard (DC-1). The review is recorded as an issue comment or ledger line; the owner gives the keep-or-switch-off decision in chat. Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/cycle.py` | `SloNumbers` (line 2323) and `slo_numbers` (line 2343) on `origin/integration`; no caller |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/audit.py` | `AuditLog.read_tail` opens only `audit.jsonl` and `.1`; `STATUS_TAIL_BYTES` (256 KiB) and `ROTATE_BYTES` (5 MiB); needs the DC-1 guard before a larger budget |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/cli.py` | Where a status field or new command would be registered |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_watch/test_slo_helper.py` | Existing fixture test for `slo_numbers` (only user besides the manual snippet) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher.md` | Section 10.3 "SLO helper" (line 750) with design constraint DC-1; FU-10 at line 869 |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-setup.md` | Manual snippet calling `cycle.slo_numbers` (line 468) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-live-test.md` | Live test record; U5, U9, U11 still NOT RUN, so the first live enable date is not set |
| Issue #717 and sister issues #821, #822, #823 | Umbrella issue and sibling items (W13 to W15); coordinate with #822 only for the order of first live enable |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
```

### tests/issue_watch/test_audit_reader.py:133-135

```python
def test_status_tail_bytes_is_below_the_rotation_size():
    assert STATUS_TAIL_BYTES == 256 * 1024
    assert STATUS_TAIL_BYTES < audit.ROTATE_BYTES
```

## Coverage slice

All 7 rows of `artifacts/coverage-matrix.yaml` (see the T1 card excerpt above). The deterministic matrix: parsed_count 0, inferred_count 7, matched_union 4, coverage_pct null, coverage_pct_union 0.5714.
