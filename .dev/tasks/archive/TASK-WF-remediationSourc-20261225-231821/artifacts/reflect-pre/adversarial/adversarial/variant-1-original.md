persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6
reviewer_id: t5a-1
attempt_id: 1
received_at: 2026-12-25T23:24:40Z
---
| Status | Result |
|---|---|
| DONE | Reviewed the plan against its source and the real code: one blocking finding. |
| NEXT | Fix the new test's over-long line and add a format check to the plan. |

A launch guard blocked my attempt to send this card to `team-lead` with SendMessage, so this final text is the only copy. I did not try another way to send it.

## Review card: reviewer-1 (analyzer)

### What I checked
- The test setup code being repaired, the research runner's file loader, and every test that makes it load `models.py`.
- Test order for the runner file alone, the three-test short run, the three-file run, and the second test file that reuses the setup code.
- The saved logs from before the fix: 2 failed and 1 passed for the short run, 9 failed and 999 passed for the three files.
- The lint and format steps in CI (the automatic checks on a pull request) and the ruff settings (ruff is the lint and format tool).
- Not checked: I ran nothing, so the formatting result below comes from the line length and how the formatter wraps lines.

### Finding F1 (blocking): the required code would fail the CI formatting check
Task 3 says the new test must match the source's second code block exactly (plan lines 61 and 64). Line 55 of the source is this, and it is 91 characters long:

`        and Path(path).resolve() == ROOT / "src/superclaude/skills/ccsession-tag/models.py"`

- The limit is 88 (`pyproject.toml:170`), and `tests/skills/` is not excluded from formatting.
- CI runs `scripts/ruff.sh format --check src/ tests/` (`.github/workflows/test.yml:239-241`).
- A check that runs at commit time would also rewrite the file (`.pre-commit-config.yaml:129-134`).
- The plan's only lint check is `ruff check` (plan line 67), which ignores line length (`pyproject.toml:196`).

So every task can pass and the pull request still fails CI. The source treats `ruff check` as the whole lint check (`source.md:83`) and misses the separate format step.

**Fix:** write the assertion this way in the required code:

```python
    assert leaked is None or (
        path is not None
        and Path(path).resolve()
        == ROOT / "src/superclaude/skills/ccsession-tag/models.py"
    )
```

Also add `scripts/ruff.sh format --check tests/skills/test_issue_research_runner.py` to Task 3's acceptance criteria.

### The repair itself works (no finding)
- **Guard detects the leak:** with the restore lines removed, the last existing test in the runner file runs the panel step on a temporary folder, which loads the temporary copy of `models.py` (`tests/skills/test_issue_research_runner.py:1571-1582` and `1717`; `.dev/issues/1104/research/run.py:1694` and `581`). No later test replaces it, so the failure Task 4 expects is reachable.
- **Guard passes with the fix:** before each test the saved entry is either nothing or the real module loaded when pytest collected the files.
- **No bypass:** the runner file has no file-wide or run-wide setup code that loads `models` outside the restore.
- **Running note:** the three-file run took 594 seconds before the fix, so run it in the background to avoid a 10-minute command limit.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The guard test Task 3 requires exactly has a 91-character line, so CI's `ruff format --check` on tests/ (limit 88) would fail; the plan's only lint check, `ruff check`, ignores line length and passes.","refs":["INF-004","INF-021"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md","line_start":55,"line_end":55,"quote":"and Path(path).resolve() == ROOT / \"src/superclaude/skills/ccsession-tag/models.py\""},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md","line_start":61,"line_end":67},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md","line_start":83,"line_end":83}]}
```

reviewer_model_self_report: Claude Fable 5.2 (served to me as claude-gw-tier1b[1m]).

## Calibration (confidence-calibrator, blind)

citation_grounding: 0.95
coverage_completeness: 0.70
deviation_classification_clarity: 0.80
risk_surface_coverage: 0.70
recommendation_actionability: 0.80
C: 0.79
per_finding: {F1: 0.91}
