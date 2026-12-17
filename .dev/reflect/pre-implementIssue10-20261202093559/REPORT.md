```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.75
citations_total: 66
citations_revalidated: 66
citations_dropped: 4
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): plan for issue 1009 against its spec

- Spec: `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-093316/source.md`
- Plan: `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-093316/TASK-WF-implementIssue10-20261202-093316.md` (5 tasks, 4 phases)
- Run folder: `.dev/reflect/pre-implementIssue10-20261202093559/`
- Verdict: the plan is not ready to implement as written. 4 blocking findings, 3 medium, 4 notes. All four blocking findings are Decision-type: each changes a required behaviour or acceptance check.
- Confidence: T1 card 0.63; the three Tier 2 cards 0.69, 0.64 and 0.75 (blind-calibrated by opus). `confidence_calibrated` is the highest, that of the base card (0.75). Calibrator diversity: degraded (all three Anthropic classes were reviewers). Executor class unknown, so the anti-self-confirmation guarantee is weaker than designed.
- Limits of this run, stated plainly: the adversarial merge ran at depth quick (one debate round, requested standard), scoring was reduced to debate points won plus calibrated confidence, no code or tests were run by any reviewer, codegraph index was stale so Grep, Read and git were used, and the reviewer cards persisted to disk are the orchestrator's condensed copies. Memory files were not written (the tracked `docs/memory/reflect/` path would add a diff to the issue branch).

## Blocking findings

### M1. Legs A and B can pass when the two callers resolve different templates (Blocking, Decision)
- Evidence: Task 2 line 43 lets "the documented difference" count as the expected result, so the test cannot fail on "resolve the same template" (source.md:16, :47). Spec-panel resolves `wonsol` (`src/superclaude/cli/review/data/review-default.json:1`; `src/superclaude/rules/prompts/document_review_loop_prompts.md:70` passes no `--template`). Reflect shadow passes `--template @reflect-pre` (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:340`).
- Default remediation: assert `template_sha256` equality; when the templates differ the leg waits (skip or expected-fail) and names the coordinator question for RP-4/RP-10; it never passes on the difference.
- Sources: reviewer 1 F2, reviewer 2 F1, reviewer 3 F2.

### M2. Leg C routes a findings-v2 report through a merge command that reads only findings-v1 (Blocking, Decision)
- Evidence: `review merge` calls `merge_round` (`src/superclaude/cli/review/merge_cmd.py:109`), which parses each report with the v1 parser (`src/superclaude/cli/review/ledger.py:128`; `src/superclaude/cli/review/findings.py:126` wants `findings-v1`; `src/superclaude/cli/review/findings_v2.py:24` uses `findings-v2`). [INFERRED] a reflect v2 report is therefore marked invalid and adds no rows. Reflect's real route uses `review cluster` and `verify-citations` (`SKILL.md:345`; `docs/reference/review-panel-callers.md:26`). Plan line 57 promises the check passes.
- Default remediation: merge only the spec-panel report today; run the reflect report through `findings_v2.parse_block` and reflect's cluster route; mark the joint merge as waiting for issue 1002.
- Sources: reviewer 1 F1, reviewer 2 F2, reviewer 3 F1.

### M3. Leg D asks for "the same input to both callers' parse path" for rules that exist in only one format (Blocking, Decision)
- Evidence: v1 returns prior lines (`findings.py:127`); findings-v2 refuses them and takes coverage rows (`findings_v2.py:5`, `findings_v2.py:215-225`). RP-5's final interface is "Not known yet" (source.md:39), so `GRADING_STATEMENT` may be prose and "expected outcome read from the constant" can fail.
- Default remediation: each case names the parser or parsers it applies to, as RP-5's grading statement states.
- Sources: reviewer 1 F3 (Blocking), reviewer 3 F7 (Medium). Grade taken from reviewer 1 by the debate (2 of 3 advocates); the grade stays contested.

### M4. Task 4's own check fails once other tasks have run (Blocking, Decision)
- Evidence: Task 4's check "git diff origin/integration --stat lists only docs/reference/review-panel-callers.md" (plan:73) lists more than one file once the test file or the always-staged `.dev/tasks` package exists; Task 5's own diff-stat expects `.dev/tasks` (plan:85). The words "for this task" at plan:73 leave some ambiguity.
- Default remediation: limit the command to the file path, or drop "only".
- Source: reviewer 3 F3.

## Medium findings

- M6. Leg A cannot run literally and its result depends on the environment: `--kind <first or re-review>` is not a valid value (`src/superclaude/cli/review/panel_cmd.py:40-46`), and the result depends on `SUPERCLAUDE_REVIEW_ENV`, `T3Model01`, `SUPERCLAUDE_REVIEW_PANEL`, `SUPERCLAUDE_REVIEW_TIERS` and `.superclaude/review-panel.json` (`src/superclaude/cli/review/panel.py:397-419`, `:464-480`, `:505-514`). The existing fixture at `tests/review/test_review_default_template.py:16-21` unsets only `SUPERCLAUDE_REVIEW_PANEL` and the project and home lookups, so it covers part of this. Leg B's command also has several placeholders (run id, executor class) with no values in the plan, and its reviewer list can differ for flag reasons; leg B waits for issue 1007 anyway. (Sources: reviewer 1 F4, reviewer 3 F5 and F6; the model-specific claim about `ExclusionExhausted` was dropped, see below.)
- M7. Task 4 depends only on Task 1 (plan:66) but lists which legs run or wait (plan:68), which Tasks 2 and 3 decide. Add `Depends on: Task 3`. (Reviewer 1 F5; reviewer 3 judged it acceptable.)
- M8. Task 5 writes `./artifacts/...` "from the repo root" (plan:81), which can mean the project-root `artifacts/` folder that is never staged; spell out the package artifacts path. (Reviewer 3 F8.)

## Notes

- M10. "Only two repo paths may change" (plan:19) contradicts the package files written by Tasks 1 and 5 and the `.dev/tasks` allowance at plan:85.
- M11. Task 4 calls spec-panel's one-reviewer fallback an "off-switch" (plan:68); it is a fallback for a missing command (`document_review_loop_prompts.md:70`).
- M12. The document's "Checked against" commit `1148b90fab` (`docs/reference/review-panel-callers.md:3`) differs from `ef96fe409`; Task 4 already updates it.
- M13. No file under `tests/` or `src/` pins `review-panel-callers`, so Task 4 has no pinned text to keep.

## Inferred requirements (Pass 2)

Parsed requirement ids: 0 (the spec uses RP-, G- and D2-style labels the id pattern does not match). Containment matching (threshold 0.6, script `/tmp/reflect-1009/match.py`, no model in the matcher) matched 10 of 14 valid rows: coverage_pct_union 0.7143, S_dev_density 0.2857. The four unmatched rows (INF-006, INF-013, INF-014, INF-015) are covered in the plan by reading, but the wording differs, so the string matcher misses them. Table: `artifacts/inferred-matrix.json`.

| INF id | Verbatim quote (source.md) | Match |
|---|---|---|
| INF-001 | one cross-caller test showing that spec-panel and reflect's `panel` engine resolve the same template, parse through the shared finding model and obey RP-5's grading statement (line 16) | Task 3 (0.8261) |
| INF-002 | Update the existing caller document to the paths actually shipped, with rollback notes (line 16) | Task 4 (0.8889) |
| INF-003 | workflow continues to call reflect with defaults, not an explicit panel flag; #520 AC4 remains recorded as not covered until reflect's default changes (line 16) | Task 4 (0.7778) |
| INF-004 | No production feature code belongs in this issue (line 16) | Task 4 (0.6) |
| INF-005 | do not treat mocked, skipped or text-only checks as completed cross-caller integration evidence (line 22) | Task 3 (0.6) |
| INF-006 | re-read their actual implementations before final assertions (line 22) | none (0.25); plan Task 1 covers it |
| INF-008 | the existing contract test participates; at least 38 verdict tests remain (line 43) | Task 5 (0.6667) |
| INF-009 | Do not fake them and do not build them (line 65) | Task 3 (0.75) |
| INF-010 | in the pull request body list exactly which parts of the test wait for which issue (1002 or 1007) (line 65) | Task 1 (0.6154) |
| INF-011 | Post nothing on any issue (line 65) | Task 2 (0.6667) |
| INF-013 | do not promise that reverting this PR reverses another step's production behavior (line 61) | none (0.4444); plan Task 4 covers it |
| INF-014 | Must check actual caller resolution/parsing boundaries rather than call the same helper twice under different labels (line 28) | none (0.5385); plan Task 2 covers it |
| INF-015 | RP-12 must not invent a replacement (line 31) | none (0.5); plan Task 3 leg D covers it |
| INF-016 | Update actual shipped paths and add rollback notes; do not recreate it (line 29) | Task 4 (0.875) |

Postscript: INF-007 and INF-012 were dropped at emission (the quote was not verbatim).

## Dropped by the evidence validator (citation re-read, 66 citations checked in full)

- M5 (Blocking, Safety, unverified), dropped: it claimed the plan's `gh pr view` command has no `--repo`, citing plan:33. That line only says state is "taken from `gh pr view` output"; the plan writes no command line. Original claim: Task 1 reads PR state with `gh pr view` and no `--repo IronbellyOrg/IronClaude`, which could resolve to the upstream parent. Not a report finding, but the implementer should still pass `--repo IronbellyOrg/IronClaude` on every `gh` call (project rule).
- M9 (Medium), dropped: it described an "inferred-requirement coverage matrix" omitting spans; the matrix is this run's own artifact, not in the plan or spec, and the validator was not given it. Original claim: the matrix omits requirement-bearing spans (the ordered G-A sequence, the PR destination, coordinator-only link-back, the two-file allowlist, the mock restriction, contract and Wave 4R preservation, deletion prohibitions); several are in the plan.
- M6, two claims dropped: "sonnet raises `ExclusionExhausted`, opus or haiku skip a slot" (`panel.py:546-554` does not name classes) and "`--hard-exclude-class` decides pass or fail" (no cited line). The rest of M6 stands.
- Tagged `[INFERRED]`: the consequence stated in M2 (1 claim).

## Cross-task interaction effects

Not applicable (UC-1).

## Recommendations

1. Fix the four blocking items in the plan before `/sc:implement`: M1, M2, M3 and M4, then the three medium ones (M6, M7, M8). Wave 4R of `/sc:workflow` repairs blocking findings only.
2. Re-check M2 and M3 against `origin/integration` after RP-5 (issue 1002) and RP-10 (issue 1007) merge: both depend on interfaces that do not exist yet.
