## T1 card excerpt

Persona lens: qa (coverage and acceptance view). Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Verbatim slice of `t1-card.md`:

- Pass 1 (labeled IDs): 0 parsed. The spec uses no `R-`, `REQ-`, `SPEC-` or `T-` ids.
- Pass 2 (quote-pinned inference): 16 rows INF-001..INF-016, all quotes valid against `source.md` lines 7-26.
- Mechanical union coverage: 11 of 16 = 0.6875. Unmapped by the string rule: INF-006, INF-009, INF-011, INF-014, INF-015.
- C1. Task 3 acceptance names `uv run pytest tests/audit/test_dnsp_all_agents_fail_bypass.py -q` "still reads rf-qa and passes for it (full pass after Task 6)". Task 3 depends only on Task 1, which deletes `rf-analyst.md`; the test module builds `WRAPPER_SOURCES = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)` (test_dnsp_all_agents_fail_bypass.py:60-63) and `test_all_wrapper_sources_exist` (line 282) fails until Task 6. The check cannot pass at Task 3.
- C2. Task 14 says to remove the `/sc:explain` row of the command matrix (docs/user-guide/agents.md line 849) although `/sc:explain` still exists (`src/superclaude/commands/explain.md`); only its agent name changes.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T05:23:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1188 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1188

### .dev/tasks/to-do/TASK-WF-issueSummary-20261204-052215/source.md:1-31

```markdown
# Summary: #1188 [FEATURE] Remove six unused agents (follow-up of #572)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1188
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`). About 40 files, one subsystem (agent roster), no security or data migration. The scout first guessed complex; the work is mechanical deletion and mention cleanup, over 4h and under 16h.
- Effort estimate: 8 hours
- spec-route: design — Medium, and the issue states acceptance criteria (the test-plan grep, pytest run and `make verify-sync`).

## What the issue asks for

Delete six agents that no command, skill, core file, hook or cli code names: business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler, rf-task-researcher. Remove their plugin copies, every mention in other agents, templates, tests and docs, refresh pins, and mark the rows on the dispositions page as removed. The owner approved this on 2026-12-04. The #572 phases it waited on (PRs 1190 to 1194) have merged, so it can start now. The accuracy check found the mention lists out of date and a few steps missing.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/agents/` | Six files to delete |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/plugins/superclaude/agents/` | Plugin copies of the three persona agents |
| `src/superclaude/agents/rf-qa.md` (line 146) | Names rf-analyst; needs rewording |
| `src/superclaude/templates/documents/`, `templates/workflow/`, `templates/modularization-template-review/` | Many mentions of the rf agents |
| `tests/agents/test_agent_frontmatter_policy.py` | Name lists, `_MEMORY_PROJECT`, `_RF_WITHOUT_SKILL`, `_BODY_SHA256` pins |
| `tests/unit/test_cli_install.py`, `tests/cli/test_install_retired_files.py`, `src/superclaude/cli/install_retired_data.py` | Install listings and retired-file registry (the registry step is missing from the issue) |
| `tests/audit/test_dnsp_*.py`, `tests/skills/fixtures/review_severity_cap_edits.yaml` | Further mentions |
| `docs/developer-guide/agent-dispositions.md` | Rows and the 54 count to update |
| `docs/user-guide/agents.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` | Doc mentions outside the issue's test-plan grep |
| Prior removals #1192, #1193, #1194 | Pattern to copy |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1188/analysis/analyze-agents.md`
- Accuracy check: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1188/accuracy-check.md`
```

### tests/audit/test_dnsp_all_agents_fail_bypass.py:60-63

```python
RF_ANALYST_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-analyst.md"
RF_QA_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa.md"
RF_QA_QUAL_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa-qualitative.md"
WRAPPER_SOURCES = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)
```

### docs/user-guide/agents.md:849

```text
| `/sc:explain` | learning-guide | technical-writer, domain specialists |
```

### src/superclaude/cli/install_retired_data.py:31-35

```python
RETIRED_AGENTS = {
    "rf-task-builder": ("0da901a0c7b7985b6655a4981dc14c756005ea20f7dc81032381f284210e815d", "3c169d658b6268fe20333f5ef057f3721030cdf4c7ce3398e5ffbfeaf8e89127",),
    "rf-task-executor": ("05b222eed2e0f1996bcee01ac5bb3857f204772d6af99ab3f945daa5860760da", "b6ece787060b0a0332696804189f8fe20bf4835de1ac65314de5358ab9b21bde",),
    "rf-team-lead": ("6c66b2812a0aac92ee4ab45fbf2c1aed8d7eda2e8d75e24f615cc98b3cb9501c", "a3142091d2ebc24a11fe837a1195dedbd775b0c5566aa96dad583c2d228dc0b2",),
}
```

## Coverage slice

| Requirement (inferred row) | Quote | Mechanical match |
|---|---|---|
| INF-001 | Delete six agents that no command, skill, core file, hook or cli code names | Task 1 (0.9565) |
| INF-002 | Remove their plugin copies | Task 1 (0.6667) |
| INF-003 | every mention in other agents, templates, tests and docs | Task 8 (0.8) |
| INF-004 | refresh pins | Task 4 (1.0) |
| INF-005 | mark the rows on the dispositions page as removed | Task 13 (0.8) |
| INF-006 | The accuracy check found the mention lists out of date and a few steps missing. | none |
| INF-007 | the issue states acceptance criteria (the test-plan grep, pytest run and `make verify-sync`) | Task 17 (0.9167) |
| INF-008 | Names rf-analyst; needs rewording | Task 8 (0.8) |
| INF-009 | Install listings and retired-file registry (the registry step is missing from the issue) | none (best 0.5, Task 17) |
| INF-010 | Name lists, `_MEMORY_PROJECT`, `_RF_WITHOUT_SKILL`, `_BODY_SHA256` pins | Task 4 (0.6667) |
| INF-011 | Further mentions | none |
| INF-012 | Rows and the 54 count to update | Task 13 (1.0) |
| INF-013 | Doc mentions outside the issue's test-plan grep | Task 17 (0.625) |
| INF-014 | Many mentions of the rf agents | none (best 0.5, Task 1) |
| INF-015 | Pattern to copy | none (best 0.5, Task 1) |
| INF-016 | Six files to delete | Task 1 (1.0) |
