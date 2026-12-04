## T1 card excerpt

Persona lens: analyzer (root cause and deviation view). Verbatim slice of `t1-card.md`:

- C1. Task 3 acceptance names `uv run pytest tests/audit/test_dnsp_all_agents_fail_bypass.py -q` "still reads rf-qa and passes for it (full pass after Task 6)". Task 3 depends only on Task 1, which deletes `rf-analyst.md`; the test module builds `WRAPPER_SOURCES = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)` (test_dnsp_all_agents_fail_bypass.py:60-63) and `test_all_wrapper_sources_exist` (line 282) fails until Task 6. The check cannot pass at Task 3.
- C3. Task 11 lets the executor re-assign rf-analyst slots in the quality-gate agent-count tables to rf-qa and rf-qa-qualitative; this changes a documented gate rule that the spec never asked to change.
- C4. After Task 8 the analysis agent template may have no covering agent; the plan does not say whether the template stays.
- C5. Several tasks cite line numbers of files that earlier tasks edit; the numbers can shift.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T05:23:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1188 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1188

### tests/audit/test_dnsp_all_agents_fail_bypass.py:60-63

```python
RF_ANALYST_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-analyst.md"
RF_QA_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa.md"
RF_QA_QUAL_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa-qualitative.md"
WRAPPER_SOURCES = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)
```

### tests/agents/test_agent_frontmatter_policy.py:171-178

```python
@pytest.mark.parametrize(("root", "name"), _CASES)
def test_memory_project_only_on_rf_task_researcher(root: str, name: str) -> None:
    text = _read(root, name)
    assert text is not None
    assert _has_memory_project(text) == (name in _MEMORY_PROJECT), (
        f"{root} {name}: `memory: project` belongs only on {sorted(_MEMORY_PROJECT)}; "
        f"{_OWNER_YES}"
    )
```

### src/superclaude/cli/install_retired_data.py:31-35

```python
RETIRED_AGENTS = {
    "rf-task-builder": ("0da901a0c7b7985b6655a4981dc14c756005ea20f7dc81032381f284210e815d", "3c169d658b6268fe20333f5ef057f3721030cdf4c7ce3398e5ffbfeaf8e89127",),
    "rf-task-executor": ("05b222eed2e0f1996bcee01ac5bb3857f204772d6af99ab3f945daa5860760da", "b6ece787060b0a0332696804189f8fe20bf4835de1ac65314de5358ab9b21bde",),
    "rf-team-lead": ("6c66b2812a0aac92ee4ab45fbf2c1aed8d7eda2e8d75e24f615cc98b3cb9501c", "a3142091d2ebc24a11fe837a1195dedbd775b0c5566aa96dad583c2d228dc0b2",),
}
```

### tests/skills/test_review_severity_rule.py:297-305

```python
def test_ej_fixtures_are_byte_copies_of_the_plan_tables():
    for fixture, source in (
        ("review_severity_cap_edits.yaml", "cap-edits.yaml"),
        ("review_severity_sweep_edits.yaml", "sweep-edits.yaml"),
    ):
        plan_copy = _REPO / ".dev/review-severity-rule" / source
        if not plan_copy.exists():
            pytest.skip(f"{plan_copy} not present in this checkout")
        assert (_FIXTURES / fixture).read_bytes() == plan_copy.read_bytes(), fixture
```

## Coverage slice

| Requirement (inferred row) | Mechanical match | Orchestrator reading |
|---|---|---|
| INF-006 "The accuracy check found the mention lists out of date and a few steps missing." | none | meta sentence, not a requirement |
| INF-008 "Names rf-analyst; needs rewording" | Task 8 (ratio 0.8) | belongs to Task 3 (rf-qa line 146) |
| INF-009 "Install listings and retired-file registry (the registry step is missing from the issue)" | none (best 0.5, Task 17) | Task 2 |
| INF-011 "Further mentions" | none | Tasks 6 and 7 |
| INF-013 "Doc mentions outside the issue's test-plan grep" | Task 17 (0.625) | Tasks 14 and 15 |
| INF-014 "Many mentions of the rf agents" | none (best 0.5, Task 1) | Tasks 8 to 12 |
| INF-015 "Pattern to copy" | none (best 0.5, Task 1) | Tasks 2, 4, 16 |
