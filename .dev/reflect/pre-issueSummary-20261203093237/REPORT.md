# Reflect report (pre, tier 2): plan for issue 881

- Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-092429/source.md
- Tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-092429/TASK-WF-issueSummary-20261203-092429.md
- Verdict: FAIL (6 blocking findings, 11 medium, 3 notes). Status: partial (2 HIGH invariants unaddressed at depth standard, no Round 3).
- Citations: 67 of 67 re-read and verified; 0 dropped (zero-drop flag set: the validator re-checked the two claims that rest on git behaviour and found them consistent).
- Tier path: Tier 1 card calibrated 0.52, so Tier 2. Pre-filter fired: 0 parsed requirement ids against 11 inferred (coverage_degraded: parsed-sparse).
- Reviewers: 2 (opus slot claude-gw-tier1a, haiku slot claude-gw-tier2). The sonnet slot (claude-gw-tier1b), which wrote the plan, was excluded. The haiku-slot reviewer reported itself as a different model than the slot it was given (identity_mismatch_suspected).
- Merge: sc-adversarial-protocol, 2 rounds plus invariant probe, convergence 0.93.
- Memory: the tracked file docs/memory/reflect/deviation-patterns-issueSummary.md was not written, because it would add an unrelated tracked file to this issue's branch. Only this run folder was written.

## Coverage (UC-1)

11 inferred requirement rows, union coverage 0.91 (coverage-matrix.yaml). All covered except INF-007 (the outside repo change is only prepared) and INF-010 (conditional). No unmapped requirement.

## Merged findings

Full table with fixes: adversarial/merged-verdict.md (and merged-verdict.yaml). Summary:

| Id | Tasks | Grade | One line |
|---|---|---|---|
| M-01 | 7, 8 | Blocking (missing) | The reason path never saves a patch or bundle when no `.dev` file exists or an earlier saved folder already holds the files |
| M-02 | 5, 8 | Blocking (safety) | Lossy patch capture, staged version not saved, and the restore guard re-runs the same command so it cannot catch either |
| M-03 | 5, 6, 7 | Blocking (safety) | Bundle and `.git-embedded` are pushed without a secret scan; the scan must never follow a symlink |
| M-04 | 3 | Blocking (missing) | argparse exits 2, so the exit-64 acceptance cannot pass without an error override |
| M-05 | 5, 8 | Blocking (safety) | "Pushed" is judged from stale remote-tracking refs, and `git branch -d` can delete the only copy |
| M-06 | 2 | Blocking (decision) | An unreadable process is ignored on a guess; keep fail-closed unless the command name is in a named set and its command line does not name the worktree |
| M-07 to M-17 | various | Medium | Ordering of the `rev-list` shape, pure rules cannot look up a pull request, `pr=None` naming and commit message, `detached` label, renamed paths, rule-3 exit code, new git commands need cwd rules, patch and bundle size split, no rollback after restore, Task 6 anchor and rule 6, outside-repo follow-up |
| M-18 to M-20 | 8, Constraints | Note | pipeline test location, `rm` wording, small items |

## Grounding gaps and degraded components

- Codegraph index was stale (an init was running): graph:stale, Grep and Read were the evidence floor.
- Quantitative scoring of the two cards was not computed (they are findings cards, not documents); recorded in adversarial/base-selection.md.
- Not verified by any run: how git behaves with `diff.external`, textconv, `git worktree remove` on a dirty worktree, and whether `chrome-sandbox` exposes a readable command line.
