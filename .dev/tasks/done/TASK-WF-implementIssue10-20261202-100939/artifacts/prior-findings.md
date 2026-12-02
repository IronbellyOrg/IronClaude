```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.75
citations_total: 34
citations_revalidated: 34
citations_dropped: 1
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, second review): regenerated plan for issue 1009

- Spec: `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-095012/source.md`
- Plan: `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-095012/TASK-WF-implementIssue10-20261202-095012.md` (5 tasks, 4 phases; replaces the archived `TASK-WF-implementIssue10-20261202-093316`)
- Run folder: `.dev/reflect/pre-implementIssue10-20261202095144/`; first review: `.dev/reflect/pre-implementIssue10-20261202093559/REPORT.md`
- Verdict: the four blocking findings of the first review (M1 to M4) are resolved, confirmed by all three reviewers. One new blocking finding and four medium findings remain, plus four notes.
- Confidence: T1 card 0.50; Tier 2 cards 0.72, 0.68 and 0.75 (blind-calibrated by opus); `confidence_calibrated` is the base card's 0.75. Convergence 1.0 (11 of 11 points). Same limits as the first run: the adversarial merge ran at depth quick, scoring was reduced, no reviewer ran code, codegraph was stale, saved reviewer cards are condensed copies, executor class unknown, calibrator diversity degraded, memory files not written.

## Prior blockers

- M1 (template equality): resolved. M2 (merge route for findings-v2): resolved. M3 (leg D per-parser): resolved. M4 (Task 4 diff check): resolved.

## Blocking finding

### M1. Task 5's "lists only" diff-stat check fails once `.dev/tasks/` is staged (Blocking, Decision)
- Evidence: plan line 87 says the diff lists "only" the test file, the document and "the package under `.dev/tasks/`". The archived first-plan package `.dev/tasks/archive/TASK-WF-implementIssue10-20261202-093316/` also exists untracked, and the project rule is that `.dev/tasks/` is always staged (plan line 19; `CLAUDE.md:35-37`), so `git diff origin/integration --stat` lists it too. [INFERRED] from the staging rule. (The validator dropped one supporting citation, plan:83, which says nothing about staging.)
- Default remediation: allow every path under `.dev/tasks/` in the check, or limit the command to `-- tests docs src`.
- Source: reviewer 3 F1. Grade debated: advocates for variants 1 and 2 called it Medium or an acceptance ambiguity; kept Blocking because the acceptance check's own text must change.

## Medium findings

- M2. The Task 5 pytest command uses `-q`, which cancels the configured `-v` (`pyproject.toml:112-116`) and gives no skipped-test summary (`_pytest/terminal.py:181-207`), so the skip reasons the acceptance check requires (plan lines 47, 60, 83-86) do not appear. [INFERRED] Fix: add `-rs`. (Reviewer 2 F1; graded Medium because the check stays and a command change satisfies it.)
- M3. Leg C's reflect half says "run it through `superclaude review cluster`" without naming its inputs: a folder of `*.md` cards with a `## Findings block`, a required `--snapshot` YAML with `file_list`, `--out` (`src/superclaude/cli/review/cluster_cmd.py:3-4`, `:97-104`, `:138-140`), and `--coverage` for cards with no findings (`:117`); the command writes `clusters.json` and no ledger rows (`:175-184`), so "the same row fields that exist in both formats" has no target in its output. Fix: name the inputs, assert row fields on `parse_block` output, and assert card validity and cluster membership on the cluster step; copy the pattern at `tests/review/test_review_cluster_cmd.py:14-71`. (Reviewers 3 F2 and 1 F1.)
- M4. Leg B's skip or expected-failure written as decorators cannot include template names read at run time, and a strict-xfail decorator would hide "command line cannot be found" (plan lines 44, 48). Fix: use a runtime `pytest.skip` or `pytest.xfail` after the comparison. (Reviewers 3 F3 and 1 F2.)
- M5. The inferred-requirement matrix (this run's own artifact) is not an exhaustive inventory of the spec's requirement-bearing spans; the plan covers the work. Not a plan defect. (Reviewer 2 F2.)

## Notes

- M6. The Rollback section covers reflect and spec-panel; cli-eval reaches the panel only through spec-panel, so say that entry suffices (plan line 70; `docs/reference/review-panel-callers.md:28`).
- M7. `git diff --stat` omits untracked files, so the log does not prove the test file is part of the change if it is never staged (plan line 87).
- M8. Leg E's "Wave 4 invocation line" is not pinned: `/sc:reflect --mode pre` appears on lines 40, 91 and 115 of `src/superclaude/skills/sc-workflow-protocol/SKILL.md`.
- M9. Leg A alone is not a cross-caller comparison; only leg B compares, and it will skip while the templates differ. The plan reports that honestly.

## Inferred requirements (Pass 2)

Parsed ids: 0. Containment matching (threshold 0.6, script) matched 9 of 14 valid rows: coverage_pct_union 0.6429, S_dev_density 0.3571. Table: `artifacts/inferred-matrix.json`. Unmatched rows INF-006, INF-009, INF-013, INF-014 and INF-015 are covered in the plan by reading (Task 1, Constraints, Task 4, Task 2 and Task 3 respectively). INF-007 and INF-012 were dropped at emission (quote not verbatim). The quotes are the same as in the first report.

## Dropped by the evidence validator (34 citations re-read in full)

- M1, `plan:83`: the line is the G-A command instruction and says nothing about staging `.dev/tasks/`; the rule itself holds at `plan:19` and `CLAUDE.md:35-37`, which M1 now cites.
- Doubtful, not dropped: M3's quoted phrase is not verbatim (`plan:56` reads "run it through `superclaude review cluster`"); the matrix file has 138 lines, not 137.

## Recommendations

1. Repair M1 on a copy (surgical route: one blocking finding). Medium findings M2 to M5 and the notes are listed here as follow-up candidates and start no fix pass.
