# Reviewer 2 brief (persona: qa; model class: haiku)

## T1 card excerpt

Coverage map (Step 1B.0 two passes, deterministic containment matching). Pass 1 found 0 parsed requirement IDs; Pass 2 extracted 21 quote-pinned inferred rows, so `coverage_degraded: parsed-sparse`. `coverage_pct_union = 15/21 = 0.7143`, `coverage_pct` (parsed-only) = null.

The six `none` rows are wording mismatches under the 0.6 containment rule, not necessarily gaps. By the orchestrator's reading: INF-008 is Task 7 ("byte-identical ... same executable mode"); INF-010 and INF-012 are Tasks 2, 3 and 4; INF-017 is the acceptance of Tasks 5 and 6 ("all other existing closeout tests pass" and the script-text test); INF-019 is Constraint 1 ("Scope: only the files named in the tasks"); INF-020 is Constraint 3 ("A differs result keeps escalating with why=merge_differs and writing nothing"). Confirm or refute each, and audit the matrix AGAINST the spec body in your grounding hunks: surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

## Grounding hunks

codegraph run state: index_state=unknown checked_at=2026-12-03T08:25:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1120 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1120 (codegraph lookup tools not listed; use Read, Grep and Glob only)

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/source.md:1-49

The spec body is the file at that path (49 lines, under the 400-line whole-file limit). Read it in full from disk; its line numbers are the citation basis for every INF row. The plan under review is .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md. The coverage matrix is .dev/reflect/pre-remediation-source-20261203083007/artifacts/coverage-matrix.txt.

### .dev/reflect/pre-remediation-source-20261203083007/artifacts/coverage-matrix.txt:1-23

```text
rows=21 quote_mismatch=0 items=14
INF-001 | source.md:11 | quote_found=True | match=Task 5 | ratio=0.9231 | words=13
INF-002 | source.md:12 | quote_found=True | match=Task 2 | ratio=0.7273 | words=11
INF-003 | source.md:12 | quote_found=True | match=Task 5 | ratio=0.6 | words=15
INF-004 | source.md:13 | quote_found=True | match=Task 6 | ratio=0.9091 | words=11
INF-005 | source.md:13 | quote_found=True | match=Constraint 4 | ratio=1.0 | words=11
INF-006 | source.md:13 | quote_found=True | match=Constraint 4 | ratio=1.0 | words=5
INF-007 | source.md:17 | quote_found=True | match=Constraint 2 | ratio=1.0 | words=11
INF-008 | source.md:19 | quote_found=True | match=none | ratio=0.5714 | words=7
INF-009 | source.md:21 | quote_found=True | match=Task 8 | ratio=1.0 | words=3
INF-010 | source.md:26 | quote_found=True | match=none | ratio=0.3636 | words=11
INF-011 | source.md:26 | quote_found=True | match=Task 2 | ratio=1.0 | words=2
INF-012 | source.md:26 | quote_found=True | match=none | ratio=0.5 | words=4
INF-013 | source.md:27 | quote_found=True | match=Task 1 | ratio=0.6 | words=10
INF-014 | source.md:28 | quote_found=True | match=Task 4 | ratio=1.0 | words=5
INF-015 | source.md:29 | quote_found=True | match=Task 2 | ratio=0.6667 | words=6
INF-016 | source.md:30 | quote_found=True | match=Task 2 | ratio=0.8667 | words=15
INF-017 | source.md:31 | quote_found=True | match=none | ratio=0.4 | words=5
INF-018 | source.md:32 | quote_found=True | match=Task 7 | ratio=0.9231 | words=13
INF-019 | source.md:33 | quote_found=True | match=none | ratio=0.4 | words=5
INF-020 | source.md:7 | quote_found=True | match=none | ratio=0.3636 | words=11
INF-021 | source.md:7 | quote_found=True | match=Constraint 1 | ratio=1.0 | words=12
matched=15 total=21 coverage_pct_union=0.7143
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 files_merged one net call | Task 5 | covered | source.md:11 |
| INF-002 identity helper | Task 2 | covered (also Task 5) | source.md:12 |
| INF-003 return codes 2 and 1 | Task 5 | covered | source.md:12 |
| INF-004 line 387 tie rule | Task 6 | covered | source.md:13 |
| INF-005 line 360 unchanged | Constraint 4 | covered | source.md:13 |
| INF-006 literal >= syntax error | Constraint 4 | covered | source.md:13 |
| INF-007 forbidden words | Constraint 2 | covered | source.md:17 |
| INF-008 plugin copies byte copy same mode | none | UNMAPPED by containment (0.5714); Task 7 says byte-identical | source.md:19 |
| INF-009 design doc lines | Task 8 | covered | source.md:21 |
| INF-010 four failing-first regressions, run red first | none | UNMAPPED by containment (0.3636); Tasks 2, 3, 4 | source.md:26 |
| INF-011 third regression | Task 2 | covered | source.md:26 |
| INF-012 fourth regression (equal-timestamp reopen) | none | UNMAPPED by containment (0.5); Task 3 | source.md:26 |
| INF-013 drop helper | Task 1 | covered | source.md:27 |
| INF-014 diff-tree count 8 | Task 4 | covered | source.md:28 |
| INF-015 equal-second squash case | Task 2 | covered | source.md:29 |
| INF-016 identity failure gives unchecked | Task 2 | covered | source.md:30 |
| INF-017 keep existing tests passing | none | UNMAPPED by containment (0.4); Tasks 5 and 6 acceptance | source.md:31 |
| INF-018 run pytest, sync-dev, verify-sync, lint | Task 7 | covered | source.md:32 |
| INF-019 change limited to listed files | none | UNMAPPED by containment (0.4); Constraint 1 | source.md:33 |
| INF-020 merge_differs rule stays | none | UNMAPPED by containment (0.3636); Constraint 3 | source.md:7 |
| INF-021 out of scope items | Constraint 1 | covered | source.md:7 |
