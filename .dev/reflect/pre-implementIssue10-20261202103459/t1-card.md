# Tier 1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-103232/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-103232/TASK-WF-implementIssue10-20261202-103232.md
Mode: pre. Hypothesis source: inline orchestrator card (root-cause-analyst not spawned; Tier 2 is forced by coverage_degraded).

## Coverage

- Pass 1 (labeled IDs): 0 parsed rows. The spec has no R-, REQ-, SPEC- or T- IDs, so coverage_pct is null (parsed denominator 0).
- Pass 2 (inferred, quote-pinned): 17 rows (INF-001 to INF-017), each with a verbatim quote and a source.md line (artifacts/inferred-rows.json, all 17 quotes verified against their lines).
- Deterministic containment match (threshold 0.6): 14 of 17 matched, coverage_pct_union 0.8235. Unmatched: INF-003 (source.md:1, "lists worktrees and branches from read-only commands", ratio 0.4), INF-012 (source.md:30, the ban on posting to issues, ratio 0.286), INF-015 (source.md:7, "completed cleanup to record, not a new problem", ratio 0.4).
- By reading, INF-003 is covered by Task 1 and Task 4 (tasklist headings at lines 33 and 74) in different words, INF-015 by Task 4 (line 78), and INF-012 by the Constraints section (tasklist line 21) only, which is not a task. No requirement is silently dropped.
- inferred_count 17 > parsed_count 0, so coverage_degraded is parsed-sparse and the Tier 1 stop is forbidden (Step 1B.2b). S_dev_density (union) is 3/17 = 0.1765. S_scope 7 tasks. S_domains 1 to 2 (documentation under .dev, tests only run).

## Findings (each tied to a file:line)

- F1 (check that cannot be satisfied as written). Task 1 acceptance (tasklist line 42) requires `git branch -a` output to be "the same before and after the capture". RP-1 section 6 (.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md:70 to 88) records that in this shared repository other sessions change worktrees and branches during a run, so the literal equality does not hold; RP-1 replaced it with a scoped check. Consequence: an honest executor cannot pass the criterion, or will force it.
- F2 (diff check that does not see the work). Task 7 acceptance (tasklist line 130) uses `git diff --name-only origin/integration`. That command does not list untracked files, and the record and the package are untracked until staged, so the command prints nothing for the new record. The issue's own check is `git diff --cached --name-only` after staging (source.md:26 only says "Only the allowed file changed").
- F3 (record can drift from the gate). Task 2 fixes the integration commit hash in the record header (tasklist line 55) before Task 6 runs the gate (heading at line 110); if integration moves between them the record names one commit and the gate ran on another. Task 7 asks for the hash the gate used (line 126) but does not say to fix the header.
- F4 (unmatched requirement has no task). The posting ban (INF-012, source.md:30) lives only in Constraints (tasklist line 21); no task carries an acceptance bullet for it. This is acceptable because it is a prohibition, not a deliverable, but an executor reading one task at a time will not see it.

## Risks

- Blast radius is one new Markdown file under .dev/research/review-panel-unify/; nothing imports it. The regression surface is zero code; the risk is evidence accuracy and over-claiming (calling branch-only plans merged).
- Open pull requests (1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064) can merge while the plan runs; Task 1 captures their state once, so Task 5 can be stale by the time Task 7 ends.
- G-A depends on make targets sync-dev, verify-sync and lint, which exist in Makefile (lines 109, 166, 48); verified.

## Recommendations

- R1: change Task 1's last acceptance bullet to a scoped check (the four named worktrees stay absent and no ref the capture touched changed), as RP-1 section 6 did; file: the tasklist, Task 1.
- R2: change Task 7's diff bullet to `git diff --cached --name-only` after `git add`, listing the record and `.dev/tasks` only; file: the tasklist, Task 7.
- R3: add to Task 7 that the record header's integration hash is re-read with `git rev-parse origin/integration` and corrected if it moved.

confidence_self_reported: 0.80
