# Refactoring Plan

## Overview
- Base variant: V3 (reviewer 3, refactorer, opus), `variant-3-original.md`
- Incorporated variants: V1 (`variant-1-original.md`), V2 (`variant-2-original.md`), plus the Round 2.5 invariant probe (`invariant-probe.md`)
- Output: one merged review card, `../merged-card.md` (path relative to this folder: `.dev/reflect/pre-docsScope-20261201095932/adversarial/merged-card.md`), and `merge-log.md`
- Planned changes: 10; rejected changes: 3
- Risk: Medium (re-grading and one remedy replaced)
- Verdict line of the merged card: FAIL (4 Blocking findings)

## Planned Changes

The merged card has 13 findings, M1 to M13, in this order and with these grades. Each planned change says where the text comes from.

| # | Merged finding | Final grade | Source and action |
|---|----------------|-------------|-------------------|
| 1 | M1 Task 4 writes a picker id into the developer guide (plan line 66) against Constraints line 21 and `source.md:20`; the guide paragraph's `claude-gw-tier3` example is false; no check scans `docs/` | Blocking (Decision) | Base V3 F1. Add from V1 F2 and V2 F1 the evidence that `test_tier_ids_appear_only_in_allowed_paths` scans only `src/superclaude/{agents,commands,skills,cli,hooks,core}` (`test_model_alias_policy.py:110,251-266`). Add INV-007: the fix needs a check that the paragraph contains no `claude-gw-` string |
| 2 | M2 Task 1 acceptance count says 12 tier1b lines; the command prints 14 tier1b, 2 tier2, 2 tier2b, 2 opus, 32 inherit, and it strips file names so it cannot check the named 12 | Blocking (Decision) | Base V3 F2. Raise confidence to 0.95 (V1, V2 agree). Add V2's point (the check must compare named agents) and INV-010 (derive 14 as 12 + worker-t1 + judge-t1; recompute after the rebase) |
| 3 | M3 Task 1 drops the spec's "state only what it enforces" and lists today's facts as rules | Blocking (Missing) | Base V3 F3, scoped to Task 1 only (Round 2: Task 4 wording is Medium). Add INV-005: the test enforces `audit-scanner` (`:348`), the other 11 only an allowed form (`:152-161`) |
| 4 | M4 the test searches in Tasks 1, 3 and 4 return non-test files (`routing_refresh_cases.json:485`, `.pyc`) that pytest rejects with exit code 4 | Blocking (Decision) | Base V3 F5; evidence from the Round 2 pytest source reading (`_pytest/main.py:855-866`, `_pytest/config/__init__.py:125`); remedy `--include='*.py'` (INV-012 confirms) |
| 5 | M5 the spec's "Commit locally" has no home in the plan and the matrix row INF-013 misreads `source.md:26-28` | Medium | Base V3 F7 re-graded. Replace its remedy: a commit task cannot run (INV-001, INV-002), so the fix is plan text only: state in the Constraints that the commit is made after the executor archives the package, and correct the matrix row. Keeps V1 F4 (Medium) |
| 6 | M6 Task 1's test set misses `tests/skills/test_issue_protocol.py` and other tests that read every ref by glob (`test_issue_worker_agents.py:420`) | Medium | Base V3 F4 re-graded Medium (V1, V2 majority); add INV-004: run `tests/skills/test_issue_*.py` |
| 7 | M7 Task 5's note states a per-call model as fact while the inventory marks the calibrator argument UNVERIFIED | Medium | V1 F5 and U-003, after the Round 2 concession; add INV-008 (the `/sc:workflow` claim rests on the same missing evidence; add the `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` caveat) |
| 8 | M8 Tasks 2 and 3 acceptance and the Constraints run `uv run ruff` and `make lint` without the pinned `ruff==0.15.20` | Medium | INV-006 |
| 9 | M9 Task 4's wording lists only alias, `inherit` and a tier id; the test also allows any non-image gateway picker id | Medium | V1 F3, V3 F6 |
| 10 | M10 to M13 Notes: coverage-matrix spans missing (C-006: V2 F4, V3 F8); Task 4 rewrites two sentences, not one (V3 F9); the commit's staging list is unclear (INV-009); `source.md` does not say which copy of `/sc:implement` runs (repo copy has `--commit-tasks`, installed copy does not) | Note | V3 F8, F9; INV-009; X-003 |

## Changes NOT Being Made

| Diff point | Non-base approach | Why rejected |
|------------|-------------------|--------------|
| C-003 / X-001 | V2 F3 and the advocates' consensus: add a commit step to the plan (Blocking, Missing) | INV-001 and INV-002: the executor archives after the last task, never commits without `--commit-tasks`, and the installed skill has no such flag; a commit task would end the run uncommitted. The gap is graded Medium and fixed in text |
| S-001 | V2's Drift labels and MEDIUM table | Labels are not grades (`reflect-reviewer.md:71,122`); the merged card uses grades only |
| C-005 | V3's Blocking grade for the omitted `test_issue_protocol.py` | V1 and V2 majority (Medium): the plan names no step that fails, a test is left unrun; the non-test paths (M4) carry the Blocking part |

## Risk Summary

| Change | Risk | Impact | Rollback |
|--------|------|--------|----------|
| 5 (commit remedy replaced) | Medium | An advocate consensus is overruled by the probe | Restore V3 F7's remedy; the evidence is INV-001, INV-002 |
| 3 (scope split) | Low | Task 1 only | none needed |

## Review Status
Auto-approved (non-interactive run), 2026-12-01.
