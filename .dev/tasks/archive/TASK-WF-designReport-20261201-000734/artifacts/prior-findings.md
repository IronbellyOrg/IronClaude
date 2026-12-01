# Reflect report: UC-1 pre-execution audit of the regenerated issue-949 workflow plan (second review)

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.84
citations_total: 41
citations_revalidated: 41
citations_dropped: 1
citations_inferred: 1
citation_budget_policy: full
coverage_degraded: parsed-sparse
```

## Summary
The regenerated plan for issue 949 (one primary coordinator owns all active work in the new issue worktree after a watcher claim) still has **7 Blocking findings**, 7 Medium and 2 Note, so this review's verdict is **FAIL**. The regeneration fixed the seven Blocking findings of the first review. The new seven are different: tests and a plugin file the plan's own acceptance checks need but its edit list does not cover (M-F1, M-F2, M-F5), a command that cannot carry facts the spec requires (M-F4, M-F7), a check that points at a later task (M-F6), and an acceptance check whose reachable form is not stated (M-F3). Each is an edit to the plan, not a design change. Three independent reviewer cards (analyzer, qa, refactorer) were debated and merged through `sc-adversarial-protocol`: convergence 1.00, base card V2. Limits: nothing was run (no test, no live Orca), and the calibrator diversity was degraded (all three reviewer classes in use).

Merged review card: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-2/nested/adversarial-1/merged-review-card.md`

## Findings
| id | finding | grade | named affected action |
|---|---|---|---|
| M-F1 | Existing tests pin the old claim and contract wording (test_issue_protocol.py:574,585-601,722,926,1362-1393; test_worker_contract.py:3710); no task updates them | Blocking (Missing) | Task 12, 13, 15 checkpoints and the Task 19 whole-suite gate |
| M-F2 | The plugin mirror of the guard must stay byte-identical (test_launch_level_guard_l2_tokens.py:149-151); Constraints allow `src/` only (plan:21,239) | Blocking (Decision) | Task 17 edit and the Task 19 gate |
| M-F3 | Task 4 acceptance 1 (AC-10) is ambiguous: the plan does not say which call reaches `intent-exists` (plan:63,69,78,81-83) | Blocking (Decision) | Task 4 acceptance 1 and Task 15 step H7 |
| M-F4 | `handoff-create` has no flags for worktree status, first_tab and warnings (plan:35,94,178) | Blocking (Missing) | Recording the real Wave 7 result (`first_tab: left`) |
| M-F5 | Task 13's edit list leaves SKILL.md lines 3,17,162,187,191 that say the claim launches (plan:190,194) | Blocking (Decision) | Task 13 acceptance 2 and the Task 18 text test |
| M-F6 | Task 13 acceptance 1 depends on Task 18's later test (plan:188,193,248,250) | Blocking (Decision) | Task 13's own checkpoint |
| M-F7 | Task 1 requires a non-empty `worktree_key` for ready, but a created worktree has a null match key (orca_worktree.py:549,745; plan:35,94) | Blocking (Decision) | `handoff-create --outcome ready` after a normal creation |
| M-F8 | INV-015 (stored Dispatch id equals Orca's row) has no observation line (plan:85,178,215) | Medium | none named (closeout keeps its read-back) |
| M-F9 | Failed-record ids may collide (plan:35,94) | Medium | none named |
| M-F10 | Closed vocabularies for `reason` and `error_code` never listed (plan:35,94) | Medium | none named |
| M-F11 | No settle path for a record stuck at `handed-off` after `adopt-create` or at `start-reserved` (plan:63,67; source.md:239-242) | Medium | none named |
| M-F12 | Contract liveness text keys on `Command:` lines a governed agent lacks (WORKER-CONTRACT.md:168,182,197; plan:228) [INFERRED] | Medium | none named |
| M-F13 | Task 6 omits `lock-held` (plan:114; test_approval_concurrency.py:15-24,76) | Medium | none named |
| M-F14 | Governed brief head lines and the "one boolean" claim (worker-brief.txt:13,16; plan:263) | Medium | none named |
| M-F15 | Form: Task 15 lacks `Depends on: Task 8`; helper cited as a test (plan:102,213) | Note | none |
| M-F16 | Adoption row blocks a second governed start; follows the source (approval_record.py:126-129,247-253; source.md:239) | Note | none |

## Dropped citations and validator notes
- Dropped (1): the "(not a defect)" row citing plan:155,215,250. Those lines are Task 10, 15 and 18 text; no `INF-` id appears in the plan, so they cannot show carriers for INF-003 to INF-068. Dropped, not downgraded.
- Corrected: M-F5 lost the SKILL.md:131-132 output-field lines; M-F15 gained plan:102 and lost an unverifiable claim about the first review card.
- Tagged inferred: M-F12.
- Details: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-2/artifacts/evidence-validator-result.json`

## Coverage (UC-1)
- Inferred requirements: 74 rows; matched 59; `coverage_pct_union` 0.7973; `coverage_degraded: parsed-sparse` (the source has no parsed requirement table, so there is no `coverage_pct`).
- Unmapped by the word matcher (15): INF-003, INF-008, INF-022, INF-023, INF-028, INF-029, INF-031, INF-033, INF-038, INF-039, INF-056, INF-061, INF-065, INF-066, INF-068. Tier 1 and all three reviewers read these as matcher false negatives with real carriers in the plan (for example INF-008 in Task 10, INF-029 in Task 15), except INF-065, whose INV-015 half is M-F8. This is a sampled check, not a proof for every row.
- Matrix: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-2/artifacts/coverage-matrix.yaml`

## Tier 2 process
Tier 1 card calibrated 0.83 and found 5 Blocking; the rubric chose Tier 2 (rule 4, plus the sparse-coverage pre-filter). Three reviewer cards (sonnet, haiku and sonnet classes) were calibrated blind at 0.83, 0.84 and 0.85. The adversarial merge ran Round 1 (three advocates), Round 2 (three rebuttals) and a probe with no unaddressed HIGH item; combined scores V1 0.7854, V2 0.9079, V3 0.9062; tiebreak on points won picked V2. In Round 2 all three advocates withdrew two overstated claims ("AC-10 cannot pass" and "INV-015 is Blocking") and V1 and V3 accepted the null-key finding that only V2 had found. Artifacts: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-2/nested/adversarial-1/adversarial/`.

## Recommendations
1. M-F1: name each pinned test and its rewrite inside Tasks 12, 13 and 15, and require `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py` to pass at those checkpoints.
2. M-F2: allow `plugins/superclaude/hooks/scripts/launch-level-guard.sh` in the Constraints and in Task 17, with a `cmp` of the two guard files.
3. M-F3: give the second mark's revision and `sets` in Task 4 acceptance 1, or move AC-10 to the crash case.
4. M-F4: add `--first-tab`, `--worktree-status` and a repeatable `--warning` to Task 5, with a CLI round-trip check.
5. M-F5: extend Task 13's edit list to SKILL.md lines 3, 17, 162, 187 and 191.
6. M-F6: make Task 13 acceptance 1 independent of Task 18, or move the check into Task 18.
7. M-F7: allow a null `worktree_key` for a created worktree or name the fallback, with a fixture for the success case.
8. Medium items (M-F8 to M-F14) are warnings: add the INV-015 observation line, list the closed vocabularies, say how a stuck record is settled, and say whether Task 6 results are counted before or after its retry.
