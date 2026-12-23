---
mode: pre
tier_reached: 1
status: partial
contract_version: "1.9.0"
coverage_degraded: parsed-sparse
reflect_run_at: 2026-12-22T21:00:12Z
---

# Reflect pre-execution review: TASK-WF-remediationSourc-20261222-205726

## In plain words

Background: this is the advisory pre-check of the plan that changes three mode tests (issue 1639). It maps every requirement of `source.md` to a task of the plan and looks for gaps before any code is written.
What each answer does: No answer needed. The plan can be implemented as written; one wording fix is recommended (see finding F1).
Risks: the check ran as a single reviewer (Tier 1). The rubric asked for the multi-reviewer pass (Tier 2) because the source labels only 3 of its many requirements; that pass was not run (see Grounding Gaps).

## Coverage map (UC-1, two-pass extraction)

Pass 1 (labeled IDs, from `./source.md` lines 31-33): REQ-1639001, REQ-1639002, REQ-1639003. Pass 2 (inferred, quote-pinned, source lines as in `./source.md`):

| Row | Source span (quote) | Source | Plan task | Result |
|-----|---------------------|--------|-----------|--------|
| REQ-1639001 | "The three tests pass in a checkout made under umask 077 and still fail when git stores the file as 100644 or the owner cannot execute it." | parsed | Tasks 1 to 5 (each with a `Covers:` line) | mapped |
| REQ-1639002 | "Any other test that compares a tracked file's exact mode is listed and changed the same way." | parsed | Task 6 | mapped |
| REQ-1639003 | "`make test` passes in a new worktree with no manual `chmod`." | parsed | Task 6 (declared as owner-run after the pull request) | partial, see F1 |
| INF-001 | "replace the exact `== 0o755` assertion; keep `os.access(HOOK, os.X_OK)`" (ask-format test) | inferred | Task 3 | mapped |
| INF-002 | "replace the exact `== 0o755` assertion; keep `SCRIPT.is_file()` and `os.access`" (registration test) | inferred | Task 4 | mapped |
| INF-003 | "keep the `#!/bin/bash\n` first-line check, the `bash -n` syntax check, and the test-only replacement-script setting" | inferred | Task 5 | mapped |
| INF-004 | "One new shared helper module ... with its own test file for the regression cases below." | inferred | Tasks 1 and 2 | mapped |
| INF-005 | "Do not change: tests that create or install their own files ..." | inferred | Constraints section | mapped |
| INF-006 | "Read the stored mode with `git ls-files -s -- <path>` ... require `100755`." | inferred | Task 1 | mapped |
| INF-007 | "Require the owner execute bit on disk" | inferred | Task 1 | mapped |
| INF-008 | "When the repository root is not a git work tree ... skip with an explicit reason; never pass silently." | inferred | Task 1 | mapped |
| INF-009 | "Fail with a message that names the path, the stored mode and the missing permission." | inferred | Task 1 | mapped |
| INF-010 | "No source script and no file mode changes." | inferred | Constraints section | mapped |

Counts: parsed 3, inferred 10, union 13. `coverage_pct` (parsed) = 1.00 with REQ-1639003 counted as mapped; `coverage_pct_union` = 12/13 fully mapped plus 1 partial (0.92 to 1.00 depending on how F1 is read). No unmapped requirement.

Inferred count (10) is greater than parsed count (3), so `coverage_degraded: parsed-sparse` applies and the rubric forbids stopping at Tier 1.

## Findings

- F1, Medium: Task 6 carries `Covers: REQ-1639002, REQ-1639003`, but nothing in the plan delivers REQ-1639003 (`make test` in a fresh worktree without `chmod`); Task 6 itself says the owner runs it after the pull request. A `Covers:` line claims delivery, so it overstates what the plan does. The consequence is on the "Fixes or Refs" decision of the pull request, which must not rest on a plan that claims REQ-1639003. Fix: keep `Covers: REQ-1639002` only on Task 6 and say in its text that REQ-1639003 is verified by the owner after the pull request and is not delivered by this plan. This is a real defect in substance that no named decision rests on, so it is Medium and not blocking.
- F2, Note: the Task 2 criterion "including when the whole run is started under `umask 077`" gives no command. Wording only.

No Blocking finding. Regression candidates: none (a pre-execution plan has no diff).

## Tier decision

Rubric inputs: tasks 6, files touched 6, domains 1 (tests), `S_dev_density` 0. Pre-filter `coverage_degraded: parsed-sparse` forbids every STOP row, so the rubric result is ESCALATE to Tier 2. No explicit pin (`--tier 1`, `--depth quick`, `--no-escalate`) was given.

## Grounding Gaps

- Tier 2 was not run: the worker brief of this session forbids starting helper agents, and the Tier 2 pass needs several reviewer agents and a debate. This review is therefore one reviewer, with the coverage map and the rubric computed inline. Treat it as less independent than a full Tier 2 result.
- Confidence calibration is the inline fallback (no calibrator agent): calibrated confidence 0.86 (citation grounding 0.9, coverage 0.9, classification clarity 0.85, risk surface 0.8, actionability 0.85).
- Evidence validation is the inline fallback: each source quote above was matched by the orchestrator against `./source.md`, and the helper facts (`SCRIPTS_DIR`, the three function names and lines, `tests/hooks/__init__.py`) against the files in this run; zero citations dropped.
- Codegraph index was not fresh (graph:stale); lookups used Grep, Glob and Read.
