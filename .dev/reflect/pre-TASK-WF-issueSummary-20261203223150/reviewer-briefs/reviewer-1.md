# Reviewer 1 brief (persona: analyzer, UC-1 pre-execution)

You audit a PROPOSED plan against its driving spec BEFORE any work is done. Read-only: never edit or run anything. Return one markdown card. Use Read, Grep and Glob to check claims against the real repo (worktree root `/home/coder/workspaces/worktrees/IronClaude/issue-572`).

Spec (driving): `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221804/source.md`
Plan (under review): `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221804/TASK-WF-issueSummary-20261203-221804.md`

Card format: for each finding give `id`, `claim` (one or two sentences), `grade`, `citations` (repo-relative `file:line` ranges you actually Read), and `tag` (`Grounded` or `[INFERRED]`). Grade each finding by what changes if the flaw is corrected:
- `Blocking (decision|missing|safety)`: correcting it changes a named decision, acceptance check, required behaviour or quoted number the plan rests on (Decision); a required deliverable, step or behaviour named by the spec is absent in substance (Missing); or following the plan would lose or expose data or act outside the declared scope (Safety). Name the affected action and the evidence.
- `Medium:` a real weakness that nothing named rests on.
- `Note:` wording or form only.
End with `confidence: <0-1>` and a line `reviewer_model_self_report: <the model you run as>`. A card with zero findings must say what you checked. Do not invent findings to avoid a zero.

Your lens (analyzer): look for defects in the plan's concrete claims. Check that every file, line number, symbol and test the tasks name exists and says what the task claims, and that every acceptance criterion could actually pass given the repo as it is.

## T1 card excerpt

Findings from the Tier 1 inline pass (verbatim from `reflection-card.yaml`):
- F1: Acceptance criteria of Tasks 3, 4 and 5 say `git grep -n -w "<agent>" -- src tests plugins` prints nothing, but tests/audit/test_hidden_input_guard.py (6 hits) and fixtures under tests/audit/fixtures/execution_context/ and tests/audit/fixtures/hidden_input_guard/ (8 hits) also name rf-task-builder / rf-team-lead / rf-task-executor, and no task edits them; tests/skills/fixtures/review_severity_cap_edits.yaml (11 hits) is only "checked" in Task 5.
- F2: Task 2 (rf-qa.md:308) and Task 5 both change rf-qa's body, so its body pin is refreshed twice; the owner gate (issue 769) is named in Constraints.
- F4: Task 7 passes `--tag v6.1.0`; the data module was generated from v5.0.0 and v6.0.0 only.
- F5: Task 1 proposes "remove later" for six agents with no command or skill caller; labelled a proposal.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:20:37Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-572 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-572

### tests/agents/test_agent_frontmatter_policy.py:47-47
```python
_MEMORY_PROJECT = frozenset({"rf-task-builder", "rf-task-researcher"})
```

### tests/audit/test_dnsp_all_agents_fail_bypass.py:59-59
```python
RF_TEAM_LEAD_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-team-lead.md"
```

### tests/audit/test_dnsp_all_agents_fail_bypass.py:320-327
```python
    def test_rf_team_lead_fix_cycles_pointer_present_at_every_site(
        self, wrapper_texts: Dict[Path, str]
    ):
        for p, txt in wrapper_texts.items():
            assert "rf-team-lead's Fix Cycles rule" in txt, (
                f"{p.name} no longer names rf-team-lead's Fix Cycles "
                "rule — Path A destination pointer lost"
            )
```

### src/superclaude/agents/rf-qa.md:308-308
```text
**When:** After task file creation (A.8 in tech-research), to verify the task file is well-formed.
```

### src/superclaude/agents/rf-qa.md:419-419
```text
This protocol is part of zero-trust QA. The guards strengthen the gate strictly -- they never loosen it. The existing 2-cycle hard cap at `rf-team-lead's Fix Cycles rule` remains as the fourth-precedence backstop after regression -> monotonicity.
```

### src/superclaude/cli/install_retired_data.py:31-31
```python
RETIRED_AGENTS = {}
```

### tests/cli/test_install_retired_files.py:181-181
```python
    assert sorted(data.RETIRED_AGENTS) == sorted(_REMOVED_IN_6_1_0_AGENTS)
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 disposition per agent file with reason and user | Task 1 | covered | plan Task 1 |
| INF-002 search includes skill refs/ folders | Task 1 | covered | plan Task 1 |
| INF-003 each removal own PR and worktree off integration | none (containment 0.556) | partial | plan Constraints, Tasks 3-5 |
| INF-004 breaking change in release notes | Task 6 | covered | plan Task 6 |
| INF-005 removed from existing installs by the retire step | Task 7 (matcher chose Task 6) | covered | plan Task 7 |
| INF-006 plugins mirror must match | Task 4 (matcher) | partial | plan Constraints |
