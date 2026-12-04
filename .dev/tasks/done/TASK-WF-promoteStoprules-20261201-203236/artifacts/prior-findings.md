```yaml
contract_version: 1.9.0
status: partial                      # convergence 0.625 < 0.75 and INV-008 open at the gate (Section "Run notes")
mode: pre
tier_reached: 2
confidence_calibrated: 0.85          # merged base card (reviewer 2); T1 card 0.60; reviewer 1 card 0.52
citations_total: 36
citations_revalidated: 36            # the validator re-read every distinct citation
citations_dropped: 7                 # repaired below (see Run notes); the repaired uses are no longer claimed at those lines
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report (UC-1, pre-execution): plan for the Stoprule promotion, issue 877

Spec: `.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-200120/source.md` (37 lines)
Plan: `.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-200120/TASK-WF-promoteStoprules-20261201-200120.md` (127 lines)
Merged review card: `.dev/reflect/pre-promoteStoprules-20261201200318/adversarial/merged-verdict.md`

## Verdict

**FAIL: 3 Blocking, 7 Medium, 4 Note.** The plan covers every source requirement in substance, but three acceptance checks cannot do their job. Fixing them is small and local to the plan text. Nothing was run; this is a read-only audit.

## Blocking findings (full text in the merged card)

### F1 (Missing): the #520-conflict record has no task and no check
source.md:19 says to record the accepted conflict, its owner and its end condition; plan:21 sends it to the pull request body, but no task writes or drafts one and the goal stops at the commit (plan:15). Task 6 writes its evidence file to `.dev/issues/877/stoprule-test-evidence.md` (plan:126); that folder shows as untracked in `git status` at the start of this run, and plan:127 stages only `.dev/tasks`, so no commit or pull request carries that file and it cannot hold the record either. Fix: write the statement and the Task 2 and Task 4 pass counts to `./artifacts/pr-body.md` in the plan package (staged) and have Task 6 grep it for `review-ledger/1`, `#549`, the owner and the pass counts.

### F2 (Decision): Task 3's checks are a subset check
plan:81 requires that the diff against the archived command "shows only the hunks ... listed above and no other line". That catches an extra line, not a leftover or a missing one. A leftover `[--report-dir <dir>]` sits inside the added usage line of hunk 2 (src/superclaude/commands/spec-panel.md:23; banned by source.md:22), and an omitted hunk 3, 5 or 6 passes too. Plan:80 counts only `--unattended`. Task 4 then writes the test expectations to match (plan:88). Fix: add a `--report-dir` count of 0 (worded to ignore exit status, because `grep -c` exits 1 when it prints 0) and a `diff` against today's command that may show only stoprule's own differences. Grading note: both debate advocates graded this below Blocking; the judge grades it Blocking on the fault-finder's evidence (INV-008). Dissent is recorded in the debate transcript.

### F3 (Decision): the `git status --short` checks cannot pass on correct work
plan:41 expects the individual new paths from `git status --short`, but git prints a new folder as one line; plan:125's scope check (no path outside the 22 manifest paths and `.dev/`) is weakened by the same collapsing, because a stray file inside a collapsed new folder is not listed. plan:19 and source.md:31 forbid marking a failing check invalid. Fix: `git status --short --untracked-files=all`.

## Medium findings (one line each; full text in the merged card)

- M1 The copied command test is never run unedited first (source.md:23; plan:57, :88-91).
- M2 The "Stoprule proposed test matrix" named at source.md:10 is neither written nor recorded as deferred.
- M3 plan:21 cites the findings' recommendations; the real authority for OQ-11, OQ-12, the hunk answers and the examples path is the owner brief (source.md:16); findings.md:708 lists them as open.
- M4 No stop rule if today's command changed since the diff was made (plan:66; findings.md:715).
- M5 plan:121 does not say how the temporary `origin/integration` checkout is made; the project rule forbids raw `git worktree add` for this case (CLAUDE.md:311, exceptions at :314); use `git archive origin/integration | tar -x -C "$T"`.
- M6 One hand-reverted hunk cannot show all six adopted hunks are pinned (plan:92).
- M7 The plan does not say whether the restored second usage line is renamed to `/sc:spec-panel-stoprule` (plan:67).

An earlier draft listed a further Medium finding (a "must print 0" check can fail because `grep -c` exits 1). The validator showed plan:80 contains no such check, so it was dropped as a finding; the exit-status point is kept only as wording advice inside the F2 fix.

## Notes

N1 plan:88 points test edits at "position constants at about lines 54 to 61"; in the archived test those are base-fixture line numbers (archive tests/skills/test_spec_panel_stoprule.py:39-61, "in the pinned base fixture") and never shift, so the edits belong in the expected-lines logic. N2 "on both sides" wording at plan:105 (Task 5 depends only on Task 2, plan:99). N3 hunk 3 placement wording (plan:69). N4 four LOW fault-finder items folded.

## Inferred requirements (Pass 2)

No requirement carries a labelled ID (`R-`, `REQ-`, `SPEC-`, `T-`), so Pass 1 found 0. Pass 2 inferred 18 rows, quote-pinned to source.md. Mechanical containment matching (`artifacts/coverage-matrix.json`, threshold 0.6) matched 10 of 18; the eight it did not match are covered in substance by the plan's Constraints or named tasks as noted.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | keep-and-commit; `stoprule.py` (2,050 lines) is kept whole and byte-identical. | source.md:18 | Task 1 (0.71) |
| INF-002 | accept the #520 conflict; the #549 plan owner owns it; | source.md:19 | none by matcher; Constraints; record has no task: see F1 |
| INF-003 | the hard-gate part of hunk 4 stays blocked (not copied). | source.md:20 | none by matcher; Task 3 hunk 4 bullet |
| INF-004 | both design-document rows land under `docs/designs/`. | source.md:21 | Task 2 (0.67) |
| INF-005 | Do NOT add `## Unattended mode`, `--unattended` or `--report-dir` | source.md:22 | Task 3 (0.63); check gap: see F2 |
| INF-006 | A failing copied test stops this promotion: write the failure to `.dev/issues/877/blocker.md`. | source.md:23 | Task 2 (0.80); not applied to the command test: see M1 |
| INF-007 | leave as inherited (option a). | source.md:24 | none by matcher; Constraints |
| INF-008 | Nine hunks (field 4): 1 restore `mcp-servers: [litellm, context7]` | source.md:25 | Task 3 (0.86) |
| INF-009 | 9 promote without `## Unattended mode`. | source.md:25 | Task 3 (1.00) |
| INF-010 | byte-identical copy, hash checked again after. | source.md:29 | Task 1 (0.60) |
| INF-011 | are EXISTING: not copied; re-apply the archive's change as a reviewed edit | source.md:29 | Task 5 (0.70) |
| INF-012 | its test is not edited. | source.md:29 | none by matcher; Tasks 1 and 4 |
| INF-013 | `uv run pytest tests/skills/test_stoprule_script.py tests/skills/test_spec_panel_stoprule.py tests/recommend/test_routing_refresh.py` | source.md:33 | Task 6 (0.78) |
| INF-014 | `make lint`, `make sync-dev` then `make verify-sync` | source.md:33 | none by matcher; Task 6 |
| INF-015 | Never stage `.claude/` contents | source.md:33 | none by matcher; Constraints |
| INF-016 | PR target is the fork `IronbellyOrg/IronClaude`, base `integration`. | source.md:33 | none by matcher; Constraints |
| INF-017 | No Diffgate work, no ledger/ponytail/armb files | source.md:37 | none by matcher; Constraints |
| INF-018 | with test expectation edits in the same change set. | source.md:29 | Task 4 (0.69) |
Postscript (dropped row): reviewer 2 surfaced one more requirement-bearing span, source.md:10 (the "Stoprule proposed test matrix" pointer), as INF-019. The evidence validator dropped the row because its quote carried "(14 cases)", which is not in source.md:10 (that count is from findings.md). The row is removed from the union; the underlying gap is reported as M2, whose citation of source.md:10 for the matrix name stays valid. The dropped row counts in `citations_dropped`.

Coverage (union, 18 surviving rows): 10 matched, 8 not matched by the matcher: `coverage_pct_union` 0.5556; `S_dev_density` 0.4444; `coverage_pct` (parsed-only) null; `unmapped_requirements_union` INF-002, INF-003, INF-007, INF-012, INF-014, INF-015, INF-016, INF-017.

## Recommendations

### Recommendation R-001: Replace the pull-request-body record with a staged file
- **File:** `.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-200120/TASK-WF-promoteStoprules-20261201-200120.md` (Task 6 and the Constraints line at plan:21)
- **Change:** write the conflict statement and the Task 2 and 4 pass counts to `./artifacts/pr-body.md` and add a Task 6 bullet that greps it for `review-ledger/1`, `#549` and the owner.
- **Verifier:** the Task 6 acceptance bullet exits 0; re-Read plan:126-127 shows the file is under the staged package.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Add content checks to Task 3
- **File:** the same plan, Task 3 acceptance (plan:78-82)
- **Change:** add "count of `--report-dir` in the new command is 0 (exit status ignored)" and "`diff` against `src/superclaude/commands/spec-panel.md` shows only stoprule's own differences: name, description, title, Activation, disclaimer, usage rename, the two dropped flags, hunk 4, FR-8/FR-9, examples rename, no Unattended mode"; state whether the restored second usage line is renamed (M7); word the new count check to ignore exit status.
- **Verifier:** an executor leaving `[--report-dir <dir>]` or skipping hunk 3 fails a named bullet.
- **Linked deviation(s):** F2, M7
- **Priority:** P0

### Recommendation R-003: Use uncollapsed git status in both checks
- **File:** the same plan, plan:41 and plan:125
- **Change:** `git status --short --untracked-files=all`; add a `find` over the two new skill folders for the exact file list.
- **Verifier:** on a correct copy the check lists all five Task 1 paths.
- **Linked deviation(s):** F3
- **Priority:** P0

### Recommendation R-004: Fix the Medium items in the same plan pass
- **File:** the same plan
- **Change:** M1 run the copied command test unedited first and record it; M3 cite the owner brief; M4 add "write `blocker.md` and stop" if a hunk is new; M5 name `git archive ... | tar -x -C "$T"`; M6 revert each of the six hunks and record six failures; M2 record the proposed test matrix as deferred to a follow-up issue.
- **Verifier:** each item has a named bullet in the plan.
- **Linked deviation(s):** M1-M6
- **Priority:** P1

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: 0 / citations_total = 0.00

## Run notes (deviations from the full protocol)

- Tier 2 forced by the parse-density guard (parsed 0, inferred 18) and `S_dev_density` 0.4444 > 0.20; also `C` 0.60 < 0.85. Reviewer pool: haiku and opus; the executor class (sonnet) was excluded; calibrator sonnet (disjoint from reviewers, same class as the executor, so `calibrator_diversity: degraded`). `t2_vendor_diversity: single`.
- Adversarial merge: convergence 0.625 (10 of 16), NOT_CONVERGED, one HIGH invariant (INV-008) unaddressed at the gate; round 3 not run (depth standard). `merge_method: adversarial`.
- Position-bias dual pass not run as two independent passes; qualitative rubric applied at dimension level (base-selection.md).
- No tests, hashes or commands were run by any reviewer. Codegraph index was stale; Grep/Read floor used.
- Memory write (`docs/memory/reflect/deviation-patterns-*.md`) skipped: it would change a tracked repository file outside this change set's manifest rows.
- Wave 7 promotion does not apply (UC-1).
- Evidence validator (haiku, read-only, re-read all 36 distinct citations): dropped 7 uses. Dispositions: plan:126-127 (F1, claim about untracked state rests on `git status`, not those lines), plan:125 (F3, it is a scope check, not an individual-path check), plan:121 (M5, the prohibition is CLAUDE.md:311), plan:80 (M7, no such check; finding dropped), plan:88 (N1, basis is test:39-61), plan:99 (N2, the wording is at plan:105), source.md:10 (INF-019 quote, row dropped). Claims and citations were repaired or removed above; the validator was not re-run on the repaired text. `input_drift_detected: false` (all four input hashes matched at Wave 5).
- Counts after repair: 3 Blocking, 7 Medium, 4 Note. The merged card (`adversarial/merged-verdict.md`) was updated to the same counts.
