<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer-1, analyzer) -->
<!-- Merge date: 2026-12-25T23:34:00Z -->

# Merged review card

<!-- Source: Base (original, modified) — one-line verdict added at the top, per the plan's S-001 decision -->
Verdict: FAIL, one blocking finding (F1).

<!-- Source: Base (original) -->
## Review card: reviewer-1 (analyzer)

<!-- Source: Base (original) -->
### What I checked
- The test setup code being repaired, the research runner's file loader, and every test that makes it load `models.py`.
- Test order for the runner file alone, the three-test short run, the three-file run, and the second test file that reuses the setup code.
- The saved logs from before the fix: 2 failed and 1 passed for the short run, 9 failed and 999 passed for the three files.
- The lint and format steps in CI (the automatic checks on a pull request) and the ruff settings (ruff is the lint and format tool).
- Not checked: I ran nothing, so the formatting result below comes from the line length and how the formatter wraps lines.

<!-- Source: Base (original, modified) — three statements inserted after the Fix text, per Change #2 -->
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

<!-- Source: Debate/probe — merged per Change #2 -->
The debate added three points that complete this fix:

- The plan's wording that the test must match the source "exactly" (plan lines 61 and 64) must allow the wrapped form.
- The `ruff format --check` acceptance line must be on Task 3. Putting it only beside Task 2's lint line is not enough, because there it runs before the guard test exists (INV-003 in `invariant-probe.md`).
- Two formatter runs with ruff 0.17.7 during the debate exit 1 on the 91-character line and produce the wrapped form.

<!-- Source: Debate/probe — merged per Changes #1, #3 and #4 (container section) -->
### Notes (not blocking)

<!-- Source: Variant 2 (reviewer-2, qa), Section Findings — merged per Change #1 -->
#### F2 (minor): the coverage inventory omits the downstream closure restriction

The source requires later stages not to turn a blocked or advisory closure into an approved result at `/home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md:103`.

That requirement has no row in the inferred requirement inventory at `/home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/artifacts/reflect-pre/artifacts/inferred-rows.json:1-23`. It is therefore absent from the coverage matrix.

This does **not** leave required plan behavior missing: the plan repeats the restriction at `/home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md:90`. Adding its coverage mapping would correct the review record without changing implementation or acceptance behavior.

<!-- Source: Debate/probe — merged per Change #3 -->
#### A-001: the `git status` checks should ignore `.dev/`

The four `git status --short` acceptance lines (plan lines 38, 53, 69, 84) should apply only to paths outside `.dev/`, because new package files count as tracked changes once they are staged. Both advocates qualified this shared assumption (A-001 in `debate-transcript.md`).

<!-- Source: Debate/probe — merged per Change #4 -->
#### INV-005 and INV-009 (from `invariant-probe.md`)

- INV-005: in CI the tests run in parallel worker processes (`-n auto --dist worksteal`), so the guard test is reliable only in one process in file order. The probe says this does not affect the 0-failed or format claims.
- INV-009: the three-file run takes about 594 seconds and should run in the background or with a longer time limit.

<!-- Source: Base (original) -->
### The repair itself works (no finding)
- **Guard detects the leak:** with the restore lines removed, the last existing test in the runner file runs the panel step on a temporary folder, which loads the temporary copy of `models.py` (`tests/skills/test_issue_research_runner.py:1571-1582` and `1717`; `.dev/issues/1104/research/run.py:1694` and `581`). No later test replaces it, so the failure Task 4 expects is reachable.
- **Guard passes with the fix:** before each test the saved entry is either nothing or the real module loaded when pytest collected the files.
- **No bypass:** the runner file has no file-wide or run-wide setup code that loads `models` outside the restore.
- **Running note:** the three-file run took 594 seconds before the fix, so run it in the background to avoid a 10-minute command limit.

<!-- Source: Base (original, modified) — Variant 2's finding appended as F2, per Change #1 and the plan's findings-block rule -->
## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The guard test Task 3 requires exactly has a 91-character line, so CI's `ruff format --check` on tests/ (limit 88) would fail; the plan's only lint check, `ruff check`, ignores line length and passes.","refs":["INF-004","INF-021"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md","line_start":55,"line_end":55,"quote":"and Path(path).resolve() == ROOT / \"src/superclaude/skills/ccsession-tag/models.py\""},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md","line_start":61,"line_end":67},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md","line_start":83,"line_end":83}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The coverage inventory omits the source's downstream closure restriction. The plan preserves it verbatim, so this is a coverage-record omission, not missing implementation or acceptance behavior.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md","line_start":103,"line_end":103,"quote":"(Downstream stages must not re-green a blocked/advisory closure.)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md","line_start":90,"line_end":90,"quote":"(Downstream stages must not re-green a blocked/advisory closure.)"}]}
```
