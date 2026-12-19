## T1 card excerpt

(Persona: qa. Slice of /home/coder/workspaces/worktrees/IronClaude/issue-818/.dev/reflect/pre-w10bsource-20261201212013/t1-card.md, "Coverage / acceptance".)

- Pass 1 parsed IDs: 0 (the spec has no R-/REQ-/SPEC-/T- labels). Pass 2 inferred rows: 27 (INF-001 to INF-027), every quote verified verbatim against its cited source.md line by script (.dev/reflect/pre-w10bsource-20261201212013/artifacts/coverage-run.json).
- Containment matching (threshold 0.6): 23 of 27 matched, coverage_pct_union 0.8519. coverage_pct (parsed-only) is null. coverage_degraded: parsed-sparse.
- Unmatched rows: INF-010, INF-012, INF-023, INF-025. INF-010, INF-012 and INF-023 are carried by plan Constraints (plan lines 21 to 22) and Task acceptance text, which the task-only matcher does not search. INF-025 is carried by Task 5 acceptance (plan line 86) in different words.
- Suspect match: INF-021 (source.md:84, "The coordinator should ask the owner to amend items 1, 2 and 5 and 6 on the issue") matched Task 2 at ratio 0.6364 by incidental word overlap. No task or constraint carries the section 7 conflict list or the amend request.
- F1 [Medium]: plan Task 2 and source.md:57 and source.md:44 call docs/designs/issue-pipeline-fu1.md:18 "the owner's quote". Line 18 is the sentence the owner is told to copy into chat, still containing "#<N>"; fu1.md:150 says the acceptance "is given in chat" and nothing in the file records that it was given.
- F2 [Medium]: source.md:80 says a grep of "second approver" finds only the R19 and FU-6 rows. Re-run today it finds nothing.
- F3 [Note]: plan line 35 says no `--settings` JSON text appears while plan line 44 must quote "--settings {...}".
- F4 [Note]: plan line 35 uses `grep -c "dangerously-skip-permissions"`, which counts lines and also matches `--allow-dangerously-skip-permissions`, which the file must contain.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T21:17Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-818 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-818

(Docs-only plan: Read, Grep and Glob are enough. The spec body and plan are on disk and unchanged during the run; Read both in full. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.)

### .dev/tasks/to-do/TASK-WF-w10BSource-20261201-211753/source.md:1-94
The full spec body (94 lines, under the 400-line whole-file limit). Read it end to end.

### .dev/tasks/to-do/TASK-WF-w10BSource-20261201-211753/TASK-WF-w10BSource-20261201-211753.md:1-86
The plan under review. Read it.

### .dev/reflect/pre-w10bsource-20261201212013/artifacts/coverage-run.json:1-200
The full machine output of the coverage matcher (27 rows, ratios, best task). Read it.

### docs/designs/issue-watcher-setup.md:621-660
Runbook section 14.1.2 and 14.2: the seven row fields (lines 627 to 635), the verdict rule (637 to 645), the `poll` row rule (647), the worker row rule (649), the pre-enable condition (660). Read it.

### docs/designs/issue-pipeline-fu1.md:14-18
```
## 2. Written acceptance the owner must give before the test

Copy this sentence into your own message, replace `<N>`, and send it before precondition a:

> I accept, for test issue #<N> only, that the plan-writing worker runs with permission checks off and with no launch-level guard (nothing blocks a commit, push, merge, GitHub write or /sc:implement), reading issue text that I wrote myself. This is separate from my 2026-11-14 acceptance of permission checks off.
```

### docs/designs/issue-pipeline-fu1.md:148-152
The record section: line 150 says the written acceptance "are given in chat"; line 152 starts `RECORDED: a argv ...`. Read it.

## Coverage slice

| Requirement | Task | Status | Grounding |
|-------------|------|--------|-----------|
| INF-001 new file docs/designs/issue-watcher-live-test.md (source.md:7) | Task 1 (best match shown as Task 2) | covered | plan:30 |
| INF-002 header: partial record, test not run, gates closed (source.md:9) | Task 1 | covered (0.7826) | plan:30 |
| INF-003 table with seven fields (source.md:10) | Task 2 | covered (1.0) | plan:44 |
| INF-004 "What was read and how" (source.md:11) | Task 1 (matcher best: Task 3) | covered | plan:30 |
| INF-005 "Launch code that sets the argv" (source.md:12) | Task 3 | covered | plan:56 |
| INF-006 "Second-approver gate" section (source.md:13) | Task 4 | covered | plan:70 |
| INF-007 "Not observed" section (source.md:14) | Task 5 | covered | plan:81 |
| INF-008 must not claim test passed or edit gate text (source.md:16) | Constraints | covered by plan:20 | plan:20 |
| INF-022 acceptance: all rows, seven fields, unobserved rows say tried and would-observe (source.md:88) | Task 2 | covered | plan:47 to 49 |
| INF-023 no secret printed (source.md:89) | Constraints | unmatched (0.4667); carried by plan:22 and Task 3 acceptance plan:62 | plan:22, 62 |
| INF-024 quoted tokens/lines/versions match a live re-read (source.md:90) | Task 2 | covered | plan:48, 60 |
| INF-025 grep live-test links resolve (source.md:91) | Task 5 | unmatched (0.5417); carried by plan:86 | plan:86 |
| INF-026 pytest and verify-sync pass (source.md:92) | Task 5 | covered | plan:86 |
| INF-027 header says test not run (source.md:93) | Task 1 | covered | plan:33 |
