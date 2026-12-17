# Diff Analysis: reviewer-card comparison (reflect pre, plan for issue 881)

## Metadata
- Generated: 2026-12-03T09:41:00Z
- Variants compared: 2 (variant-1 = analyzer card, opus slot; variant-2 = qa card, haiku slot)
- Subject under review: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-092429/TASK-WF-issueSummary-20261203-092429.md against its source.md
- Total differences found: 10 content, 2 structural, 3 contradictions, 5 unique contributions, 3 shared assumptions

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Grading scale | 13 findings: 6 Blocking, 6 Medium, 1 Note | 6 findings, all Blocking | Medium |
| S-002 | Extra sections | Confirmed or refuted leads (C1-C4) | Coverage check against the spec | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity |
|---|-------|-----------|-----------|----------|
| C-001 | Task 2 (unreadable process judged by cmdline) | D11 Medium: weakens a fail-closed guard on a guess | QA-02 Blocking (decision): arguments omitting the path do not prove "outside" | High |
| C-002 | Tasks 5 and 8 (patch then restore) | D2 Blocking (safety): patch captured lossy (UTF-8 replace, textconv, ext-diff) so restore can discard edits the patch cannot reproduce | QA-01 Blocking (safety): patch is against HEAD so a separately staged version is not saved, restore resets index and tree | High |
| C-003 | Tasks 6 and 7 (symlinks, nested .git, secret scan) | D3 and D4 Blocking (safety): bundle and `.git-embedded` go to the evidence repo unscanned; D5 Medium: Task 6 has no spec anchor and rule 6 blocks nested checkouts | QA-03 Blocking (safety): accepting symlinks while the secret scan opens the link target reads outside the worktree | High |
| C-004 | Tasks 7 and 8 ("nothing to save" exits) | D1 Blocking (missing): a worktree with only tracked edits or local commits never gets a patch or bundle | not raised | High |
| C-005 | Task 3 (exit code 64) | D6 Blocking (missing): argparse exits 2 inside `parse_args`; nothing maps it to 64 | not raised | Medium |
| C-006 | Tasks 4 and 5 (ordering, purity) | D7 Medium: `rev-list --not --remotes` needed by Task 4 but added by Task 5; D8 Medium: pull request lookup cannot live in pure `_rule2` | not raised | Medium |
| C-007 | Task 10 (outside repo) | not raised | QA-04 Blocking (missing): handover text is not the required change in `run-evidence` | Medium |
| C-008 | Test coverage (test_pipeline.py) | not raised | QA-05 Blocking (missing): no task adds new pipeline cases | Low |
| C-009 | Task 8 acceptance (command log has no `rm`) | not raised | QA-06 Blocking (decision): `orca worktree rm` contains the argument `rm` | Medium |
| C-010 | Smaller items | D9 (`pr=None` folder naming), D10 (`detached` label), D12 (rename restore), D13 (open own pull request) | not raised | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Severity of the Task 2 weakness | Medium | Blocking (decision) | Medium |
| X-002 | Is Task 6 in scope? | D5: no spec anchor (source never mentions symlinks or nested repos) | QA-03 treats Task 6 as in the plan and audits it | Low |
| X-003 | Is "handover text only" for run-evidence acceptable? | silent (constraint says the outside repo cannot be edited in this pull request) | Blocking missing deliverable | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | 1 | D1 "nothing to save" exits | High |
| U-002 | 1 | D3 bundle secret scan gap | High |
| U-003 | 1 | D6 exit-code mapping | Medium |
| U-004 | 2 | QA-01 staged-version loss | High |
| U-005 | 2 | QA-06 `rm` acceptance check contradicts `orca worktree rm` | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Status |
|-------|-----------|------------------|----------------|--------|
| A-001 | The plan's line citations in the cards point at the plan as it stands now (no edits since the snapshot) | both cards cite plan lines | STATED (input snapshot hashes) | not promoted |
| A-002 | Safety findings about the restore step are decided by what `git diff --binary HEAD` captures (patch bytes), not by a pushed copy | both cards on Tasks 5 and 8 | UNSTATED | promoted |
| A-003 | A person-only `--as` (option a) is the right build while decision 1 is open | both cards leave the Constraints alone | STATED (plan Constraints) | not promoted |

## Summary
- Total structural differences: 2
- Total content differences: 10
- Total contradictions: 3
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 1, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, C-004
