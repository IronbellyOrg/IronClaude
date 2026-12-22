```yaml
contract_version: 1.9.0
status: partial                      # forced: citations_dropped 1 (see Citation validation)
mode: pre
tier_reached: 2
confidence_calibrated: 0.82          # mean of the two calibrated reviewer cards (0.79, 0.84) rounded; the Tier 1 card was 0.81
citations_total: 73
citations_revalidated: 66
citations_dropped: 1
citations_inferred: 6
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, run 2): regenerated plan TASK-WF-designSpec-20261222-074708 against its spec

Run folder: `/home/coder/workspaces/worktrees/IronClaude/issue-1453/.dev/reflect/pre-designSpec-20261222075058/`
Spec (SPEC): `/home/coder/workspaces/worktrees/IronClaude/issue-1453/.dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/source.md`
Plan (PLAN): `/home/coder/workspaces/worktrees/IronClaude/issue-1453/.dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md`
Earlier review (run 1, of the plan this one replaces): `.dev/reflect/pre-designSpec-20261222070435/REPORT.md`

## In plain words

Background: this re-checks the regenerated plan for issue 1453 against its design, after the first plan was rejected for 5 blocking problems. All 14 blocking and medium problems of the first review are fixed in the new plan. The review found 2 new blocking problems, 6 medium problems and 6 wording points that the repair introduced or the first review missed.
What each answer does: No answer needed from a person. The plan-repair step that follows fixes the 2 blocking problems on a copy of the plan and reviews it again (Yes: one more repair round; No change: the plan goes to implementation with a test that cannot pass as written).
Risks: the first blocking problem is that Task 3's two-checkout test expects the estimate preflight to say "run" but gives it no fake home or `jq`, so on a clean machine it answers "guard hook not installed". The reviewers could not run any test; every "would fail" statement comes from reading the code.

## Tier decision

Tier 2 (rule 4, S_domains 3; the table-wide pre-filter `coverage_degraded: parsed-sparse` also barred any Tier 1 stop; C 0.81 is below 0.85 as well). S_scope 7, S_dev_density 0.1923, `coverage_pct` 1.0 (parsed), `coverage_pct_union` 0.8077. Record: `artifacts/tier_decision.yaml`.

Ensemble: engine requested `panel`, effective `legacy` (rule D4, gateway: the aliases resolve to `claude-gw-tier1a`, `claude-gw-tier1b`, `claude-gw-tier2`). Reviewers: haiku alias (analyzer) and opus alias (qa); calibrator sonnet class, disjoint from both. Executor class unresolved (`executor_class_resolved: false`); `t2_model_class_diversity: degraded`; `t2_vendor_diversity: single` by alias heuristic (reviewer 1 again reported itself as an "OpenAI" model, unverified). Merge: `sc-adversarial-protocol` Mode A, standard depth, base variant 2 (0.9146 against 0.7539), 12 of 13 diff points agreed (convergence 0.92), invariant probe 10 findings with 1 HIGH unaddressed (INV-002, verified and adopted as B-02).

## Inferred requirements (Pass 2)

Only the 3 issue criteria parse (REQ-1453001 to REQ-1453003, all matched exactly: 1453001 to Tasks 4, 5, 6; 1453002 to Task 7; 1453003 to Tasks 1, 2, 3). Pass 2 added 23 rows (13 from the first spec, 10 from section 10); each quote was checked verbatim at its line when the row was emitted; none was dropped. Unmatched by the lexical matcher: INF-001, 003, 004, 006, 009 (the same five as run 1, each covered in substance by the plan). Rows INF-005 and INF-007 to INF-023 matched a task by containment (0.625 to 1.0); INF-002 matched Task 1.

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | Rows 2 and 3 run outside the `try:`. | SPEC:55 | none (0.50); in substance PLAN:37 to 39 |
| INF-002 | Both sides are resolved before the comparison, so a symlink alias of the root equals the root | SPEC:56 | Task 1 (0.625) |
| INF-003 | Nothing is written (pinned by `test_preflight_writes_nothing`, `tests/skills/test_issue_estimate_preflight.py:259`). | SPEC:57 | none (0.556); in substance PLAN:39 |
| INF-004 | Row 1 stays first so both pinned `guard hook not installed` tests (`:241`, `:253`) do not depend on the working folder. | SPEC:58 | none (0.571); in substance PLAN:39, 44 |
| INF-005 | No `cwd` parameter (one caller, no in-process test). | SPEC:39 | Task 1 (1.0) |
| INF-006 | no step reads another repository, runs `gh` against another repository, edits an issue body after creation, posts a comment on another repository's issue, or writes a native cross-repository dependency (FR-19) | SPEC:90 | none (0.571); in substance PLAN:22 |
| INF-007 | The skill computes no completion, pending or mismatch state. | SPEC:142 | Task 4 (1.0) |
| INF-008 | If the count would pass 200, drop in this order and say so in the plan | SPEC:167 | Task 6 (0.714) |
| INF-009 | Never drop T1, T2, T10 or T11. | SPEC:167 | none (0.333); in substance PLAN:27 |
| INF-010 | `.claude/` mirrors are produced by `make sync-dev` and are never staged. | SPEC:169 | Task 6 (0.75); now also in the plan (PLAN:21) |
| INF-011 | are not edited and must pass unchanged | SPEC:201 | Task 3 (1.0) |
| INF-012 | no cause of K or a wrong start ever stops the claim. | SPEC:231 | Task 1 (0.714) |
| INF-013 | For part 1: a split never stops a claim or a create; every failure is a printed warning. | SPEC:231 | Task 4 (0.8) |
| INF-014 | The P4 print goes on its own new line or sentence so line 115 stays byte-identical | SPEC:303 | Task 6 (0.818) |
| INF-015 | `make lint` exits 0 and `make test` is run once, alone | SPEC:304 | Task 6 (1.0) |
| INF-016 | the plan must record the manual runs behind AC-4 and AC-5 as evidence | SPEC:305 | Task 7 (0.889) |
| INF-017 | the back-link command is printed and never run | SPEC:306 | Task 6 (1.0) |
| INF-018 | the claim-side split paragraph must carry the exclusion of section 3.3 | SPEC:307 | Task 4 (0.625) |
| INF-019 | contain no write verb of the registry in `tests/skills/test_worker_contract.py` | SPEC:316 | Task 2 (0.875) |
| INF-020 | the companion trigger reads the first non-heading line of the frozen `<D>/description.md`, not the `@file` | SPEC:317 | Task 5 (1.0) |
| INF-021 | skip visibly with a reason when `jq`, GNU `realpath -m`, `find` or `timeout` is missing | SPEC:318 | Task 3 (1.0) |
| INF-022 | record a running changed-line count after each of the first six tasks | SPEC:320 | Task 6 (0.778) |
| INF-023 | is `.dev/issues/<N>/back-link.md`, written by create step 8 with one line naming the new issue URL | SPEC:321 | Task 6 (1.0) |

## Resolution of the first review

All 14 Blocking and Medium findings (M-01 to M-14 of run 1) and the Note N-05 are resolved in the plan text, by both reviewers independently (lines named in the cards: M-01 PLAN:23, 128; M-02 PLAN:135-137; M-03 PLAN:151, 156; M-04 PLAN:134; M-05 PLAN:90, 92; M-06 PLAN:74; M-07 PLAN:57, 59; M-08 PLAN:21; M-09 PLAN:23; M-10 PLAN:109; M-11 PLAN:74, 78; M-12 PLAN:90, 149; M-13 PLAN:27; M-14 PLAN:25, 128). "Resolved" means specified in the plan; nothing was run.

## Findings

Full text with every evidence line: `adversarial/adversarial/merged-output.md`. Classes: B-01 and B-02 Regression (a plan check cannot pass as written), the rest Drift.

| Id | Grade | Label | Location | What diverged (one line) | Repair (one line) |
|----|-------|-------|----------|--------------------------|--------------------|
| B-01 | Blocking (Decision) | HIGH | PLAN:95 against PLAN:90 | the claim acceptance check wants a split file "for each other repository named", but the task writes files only for `none` or `pending` links and allowed targets (SPEC:129, 221) | restrict PLAN:95 to eligible targets and say what happens to the others |
| B-02 | Blocking (Decision) | HIGH | PLAN:74 | Task 3's chain test expects the preflight to return `run: true`, but the wiring tests' `_script` passes no `--jq` and no `--home` and no wiring fixture builds a home, hook or jq copy, so it answers `guard hook not installed` | build the fake home, hook, jq and agent copy as `World` does (`test_issue_estimate_preflight.py:37-89`), pass `--home` and `--jq`, count the lines in the budget |
| M-01 | Medium | MEDIUM | PLAN:109, 128 | "first non-heading line" lands on the blank line 2 of `templates/description.md`; a companion run is never detected (copied from SPEC:317) | "first non-blank line after the heading", also at SPEC:317 |
| M-02 | Medium | MEDIUM | PLAN:25, 90, 128 | the printed handoff `"@<path>"` and back-link `--body-file .dev/issues/<N>/back-link.md` are relative paths that exist only in another checkout (SPEC:84-85, 321) | print absolute paths or state a copy step, also at SPEC:321 |
| M-03 | Medium | MEDIUM | PLAN:20, 27, 78 | the 200-line budget is defined two ways (PLAN:27 `git diff --stat` of six files; PLAN:20 and PLAN:137 add the `./artifacts/` evidence); the third drop trims the chain test while PLAN:78 still needs its `guard.log` and pointer clauses; no rule if the count stays over 200 | one definition; waive PLAN:78's clauses if the test is trimmed and record it |
| M-04 | Medium | MEDIUM | PLAN:20, 23, 133 | "the integration branch" is not one baseline: HEAD `75529f1ef` is 4 commits behind `origin/integration` (70 files differ, including `tests/skills/test_worker_contract.py`, +8 lines) | name HEAD or the merge-base as the baseline of every "byte-identical" and "no change" check |
| M-05 | Medium | MEDIUM | PLAN:23, 128 | "on its own new line or sentence" permits appending inside `refs/create.md` line 115, which breaks the registry key | say "on its own new separate line" |
| M-06 | Medium | MEDIUM | PLAN:136 | "fails identically on a clean copy of `origin/integration`": no permitted way to build the copy is named, and that copy is 4 commits ahead of HEAD | say `git archive` of the merge-base into a temporary folder, or name failing tests as unrelated by path |
| N-01 | Note | LOW | PLAN:90, 109 | FR-20 (a split file is overwritten in place on a repeat) is not stated | add the sentence |
| N-02 | Note | LOW | PLAN:74 | the `git diff` restore check has nothing to compare with (nothing is committed between tasks) | copy the script outside the repository first and confirm with `cmp` |
| N-03 | Note | LOW | PLAN:136 | the `make test` criterion says it passes and allows a failure | "passes, or each remaining failure fails identically on the baseline and is named" |
| N-04 | Note | LOW | PLAN:25, 128 | P2 keeps the literal `<file>` while Task 6 fills in the path; the pin target is not said | say the pin matches the placeholder |
| N-05 | Note | LOW | PLAN:25, 90 | two lines naming one pair overwrite one file; names are compared case-sensitively although GitHub's are not | compare case-folded; one file per pair |
| N-06 | Note | LOW | PLAN:23 | the verb list omits `git update-ref` and `git -C <path> <verb>`, which the registry regex matches | complete the list |

```findings-v2
{"id":"B-01","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"The claim acceptance check requires a split file for each other repository named, but the task writes files only for none or pending links and allowed targets.","refs":["REQ-1453001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":95,"line_end":95,"quote":"for each other repository named on a `Cross-repository:` line"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/source.md","line_start":129,"line_end":129}]}
{"id":"B-02","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 3's chain test expects the preflight to return run true but the wiring tests pass no --jq or --home and build no fake home, hook or jq copy, so it answers guard hook not installed.","refs":["REQ-1453003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":74,"line_end":74,"quote":"run the preflight with working folder B"}]}
{"id":"M-01","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The companion trigger reads the first non-heading line of the frozen description, but line 2 of the template is blank, so a companion run is never detected.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":109,"line_end":109,"quote":"a description whose first non-heading line starts `Split from `"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/source.md","line_start":317,"line_end":317}]}
{"id":"M-02","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"The printed handoff and back-link lines name relative paths that exist only in another checkout.","refs":["REQ-1453001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":25,"line_end":25,"quote":"`<file>` is `.dev/issues/<N>/back-link.md`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/source.md","line_start":321,"line_end":321}]}
{"id":"M-03","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The 200-line budget is defined two ways and the third drop conflicts with the guard.log and pointer clauses of the chain test; nothing says what to do if the count stays over 200.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":27,"line_end":27,"quote":"from `git diff --stat` of the six named files"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/source.md","line_start":167,"line_end":167}]}
{"id":"M-04","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The integration branch is not one baseline: HEAD is 4 commits behind origin/integration and 70 files differ, so the byte-identical and no-change checks need a named baseline.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":20,"line_end":20,"quote":"The guard script stays byte-identical to the integration branch."}]}
{"id":"M-05","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"On its own new line or sentence permits appending inside create.md line 115, which changes the registry key.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":23,"line_end":23,"quote":"on its own new line or sentence"}]}
{"id":"M-06","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"The criterion shows a remaining make test failure identically on a clean copy of origin/integration but names no permitted way to build the copy, and that copy is 4 commits ahead of HEAD.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":136,"line_end":136,"quote":"a remaining failure is shown to fail identically on a clean copy of `origin/integration`"}]}
{"id":"N-01","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The spec rule that a split file is overwritten in place on a repeat is not stated in the plan.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":90,"line_end":90}]}
{"id":"N-02","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The git diff restore check in Task 3 has nothing to compare with because nothing is committed between tasks.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":74,"line_end":74,"quote":"confirm with `git diff` that the restored file equals the Task 1 version"}]}
{"id":"N-03","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The make test criterion says it passes and in the same sentence allows a remaining failure.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":136,"line_end":136}]}
{"id":"N-04","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The printed back-link line keeps the literal file placeholder while Task 6 fills in the path; the plan does not say which one the pin matches.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":25,"line_end":25}]}
{"id":"N-05","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Two lines naming one pair overwrite one file and names are compared case-sensitively although GitHub names are not.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":25,"line_end":25}]}
{"id":"N-06","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The write-verb list omits git update-ref and the git -C form that the registry regex matches.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md","line_start":23,"line_end":23}]}
```

## Citation validation

> **Citation budget: sampled mode**
> - `citations_revalidated: 66` of 73 (the validator marked 3 of those weak; 7 are not checkable with Read: the git-history facts and probe-only claims).
> - `citations_dropped: 1`: `PLAN:137` as a repair site of M-04 (it holds no baseline check; the baseline wording is at PLAN:20, 23, 26, 79, 80, 133). Removed.
> - Corrected, not dropped: B-02 now cites `test_issue_estimate_preflight.py:37-89` (the fake home, hook, jq and agent copy are built at :50-68 and passed at :70-89); M-02 `<D>` is `.dev/issues/draft-<stamp>-<slug>/` until the rename and relative either way; M-03 has two definitions, not three; M-06's `git stash` ban is not in the project CLAUDE.md (only the raw `git worktree add` ban at CLAUDE.md:149), so only that half stays.
> - Independently checked by the orchestrator with read-only git: HEAD `75529f1ef` is 4 commits behind `origin/integration` (0 ahead), the merge-base is `75529f1ef`, 70 files differ, and `tests/skills/test_worker_contract.py` has 8 added lines there. The probe's claim of a distinct local `integration` branch is dropped (`git rev-parse integration` fails).
> - `citations_dropped_extrapolated: 1`.

Zero-drop flag: not applicable. All 23 inferred spec rows were verified verbatim when emitted; none dropped.

## Inferred-claim audit

- `citations_inferred: 6` (the validator's count of claims marked inferred).
- Inferred-fraction: `6 / 73` = 0.08.

## Recommendations

### Recommendation R-1: Make Task 3's chain test buildable
- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261222-074708/TASK-WF-designSpec-20261222-074708.md` (Task 3, PLAN:74)
- **Change:** require a fake home, hook, jq copy and agent copy as `World` builds them, pass `--home` and `--jq`, and count those lines in the budget.
- **Verifier:** the Task 3 body names `--home` and `--jq`; re-read PLAN:74.
- **Linked deviation(s):** B-02, M-03
- **Priority:** P0

### Recommendation R-2: Make the claim acceptance check match the claim task
- **File:** same plan (Task 4, PLAN:95)
- **Change:** restrict the file requirement to eligible targets and say what happens to the others.
- **Verifier:** PLAN:95 and PLAN:90 name the same conditions.
- **Linked deviation(s):** B-01
- **Priority:** P0

### Recommendation R-3: Resolve the Medium findings in one pass
- **File:** same plan, and the spec lines 317 and 321 in `source.md`
- **Change:** apply the one-line repairs of M-01 to M-06 in the table.
- **Verifier:** the final review reports no Blocking finding and each Medium id closed.
- **Linked deviation(s):** M-01 to M-06
- **Priority:** P1

### Recommendation R-4: Wording points
- **File:** same plan
- **Change:** N-01 to N-06 as listed; none blocks.
- **Verifier:** none required.
- **Linked deviation(s):** N-01 to N-06
- **Priority:** P2
