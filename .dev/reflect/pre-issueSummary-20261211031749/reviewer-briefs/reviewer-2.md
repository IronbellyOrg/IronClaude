## T1 card excerpt

You are reviewer 2, persona qa (coverage and acceptance lens). Mode: UC-1, a pre-execution review of a proposed tasklist against its driving spec. You are read-only: do not edit, write or run anything. Return your card as your final message (the orchestrator saves it).

Driving spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261211-031039/source.md (its whole body is in your grounding hunks)
Tasklist under review: .dev/tasks/to-do/TASK-WF-issueSummary-20261211-031039/TASK-WF-issueSummary-20261211-031039.md
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1088 (checked out at HEAD 8ba750f63, behind origin/integration)

Your job: audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check that every task's acceptance criteria are observable and can pass on a correct implementation (Read the files a criterion mentions and test the criterion against them mentally), that every REQ id appears on a Covers line, and that no requirement is silently dropped.

Grading rule for each finding (use exactly these labels): Blocking is allowed only when correcting the text would change a named decision, required behaviour, outcome or acceptance check the plan rests on, or a required step is absent, or following the text would lose data, expose a secret or act outside scope; name which one and the affected task. Medium is a real defect in substance that nothing named rests on. Note is wording, formatting, a wrong label or line number on a true statement. Never invent a finding: a zero-finding review is valid if you say what you checked.

Verbatim excerpt of the T1 card (coverage):

coverage_pct (parsed) = 5/5 = 1.00; coverage_pct_union = 9/9 = 1.00; S_scope 16, S_domains 3, S_dev_density 0.00.
Rows: REQ-1088001 to REQ-1088005 parsed and covered; INF-001 (drop --issue-open and entry-only flags), INF-002 (update skill text, design doc and tests in src and plugins), INF-003 (extra files named by the accuracy check), INF-004 (coordinate with open issue 1053) inferred and covered.
Candidate findings on acceptance criteria: Task 4 (refs/result.md:29 holds the English word "entry"), Task 6 (PROVENANCE.md:84 holds "never-as-worker entry"), Task 15 (unrelated "entry" hits at tests/skills/test_closeout_protocol.py:293-308, 1611, 4096). Confirm or reject each yourself.

Card format to return: a YAML document with keys verdict (PASS or FAIL, binary), checked (list of what you read, with paths), findings (list; each has id, grade, task, claim, citation as path:line, consequence), confidence (0.00-1.00), reviewer_model_self_report (one line stating the model you run as).

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-11T03:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1088 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1088

Use Read, Grep and Glob only (do not call codegraph tools: the index is not fresh).

### .dev/tasks/to-do/TASK-WF-issueSummary-20261211-031039/source.md:1-57 (the whole spec; Read it from disk, it is 57 lines)

The spec is the issue summary of issue 1088: closeout settles three items (issue, work report entry, worker's Orca task); the entry step calls `superclaude orchestrator report-entry`, which will never be built; the owner decided on 2026-12-02 to drop the entry step so closeout settles two items; the work is the removal of the `entry` subcommand, `--issue-open` and `--entry-key`, a two-line `check`, no entry field in the result block, updated skill text, design doc and tests, in `src/superclaude/` and the byte-identical `plugins/superclaude/` copies. Its criteria block lists REQ-1088001 to REQ-1088005 (lines 50-57).

### tests/skills/test_closeout_protocol.py:3194-3203

```python
GOOD_LINES = (
    "ISSUE settled n=12 links=closing how=closed_now note=posted\n"
    "ENTRY already_final key=acme__widgets__12 how=issue_open\n"
    "TASK none_found\n"
)

def test_check_accepts_three_good_lines() -> None:
```

### src/superclaude/skills/sc-closeout-protocol/refs/result.md:29

```text
An `escalations` entry is the fixed sentence from `refs/settle.md` for its `why` token.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-1088001 no entry subcommand, grep finds nothing | M-1 | covered by Tasks 1, 3, 5, 7, 14, 15, 16 | source.md:52 |
| REQ-1088002 two-line check, no entry field | M-2 | covered by Tasks 2, 3, 4, 14 | source.md:53 |
| REQ-1088003 `--entry-key` prints the usage block | M-3 | covered by Tasks 7, 8, 9, 13, 16 | source.md:54 |
| REQ-1088004 clean run ends complete, no ENTRY line | M-4 | covered by Tasks 4, 5, 15 | source.md:55 |
| REQ-1088005 byte-identical copies, tests pass, two items in skill and design | M-5 | covered by Tasks 5, 6, 8 to 16 | source.md:56 |
| INF-001 to INF-004 | M-6 | covered | source.md:25, 27, 44 |
