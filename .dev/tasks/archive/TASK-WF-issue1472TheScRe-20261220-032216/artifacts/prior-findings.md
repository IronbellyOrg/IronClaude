```yaml
contract_version: 1.9.0
mode: pre
tier_reached: 2
coverage_degraded: parsed-sparse
status: success
confidence_calibrated: 0.70
citations_total: 50
citations_revalidated: 50
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
finding_counts: {"blocking": 3, "label_high": 0, "medium": 1, "note": 0}
```

## In plain words
Background: The review found three plan gaps in the prep and Coder waits.
What each answer does: No answer needed.
Risks: A repeated approval could cause constant polling. A wrong repository or a workflow without a pull request could report a false success or wait forever.

## Inferred requirements (Pass 2)
All references to source.md point to .dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-013359/source.md.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | Issue 1472: The /sc:release-pipeline skill and command. | source.md:1 | Task 1 |
| INF-002 | Read gh issue 1472 on IronbellyOrg/IronClaude, including comments and correction corr-10. | source.md:1 | none (intake) |
| INF-003 | Use merged release.sh wait but require actual prep merge. | source.md:1 | Task 1 |
| INF-004 | Resume safely through the final Coder pin wait. | source.md:1 | Task 1 |
| INF-005 | Include required routing plugin mirror per issue accuracy check. | source.md:1 | none (Task 3 names the actual file) |
| INF-006 | No extra scope, no live release or workflow dispatch. | source.md:1 | none (Constraints) |
| INF-007 | Tier 0 inherited agents only. | source.md:1 | none (Constraints) |

### Issue detail cross-check

The seven rows above measure word overlap with the inline source, not full issue coverage. The scope check below uses the issue sections and correction separately. The coordinator clarified that nested roles use their normal models.

| Issue 1472 requirement | Plan coverage |
|---|---|
| Single personal invocation, no arguments | Tasks 1 and 2 |
| Three shared stage names and Skill calls | Task 1 |
| Automatic temporary checkout and version choice, preserve refusals and dirty work | Task 1 |
| Only a merge starts testing, background waits and lasting stops | Task 1 |
| Ordered first match and no state file | Task 1 and Constraints |
| Verified GO starts release immediately | Task 1 |
| Coder dispatch after close, wait through pin merge, resume during discovery | Task 1 |
| One result including remaining work in words | Task 1 |
| Standalone commands and no activation stop or fast path | Constraints and Task 3 |
| Whole release path, command guide and plugin copy | Task 3 |
| Catalogue, step headings and regression gate | Task 4 |
| Reuse, limited scope and no prose tests | Constraints, Tasks 1 and 4 |
| Prerequisites and four reference skills | Intake, recorded in worker-status.md |
| Rehearsal separate from this change and one pull request with counts | Constraints |

## Deviations

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|----------|----------|---------------|----------------------|----------|
| F1 | Drift | plan:31 | Blocking (Decision): the plan reruns `release.sh wait` "after approval" with "a 30-second interval", but on an open, approved prep pull request each call returns `ended=approved` before its sleep, so the rerun polls with no interval until the merge; the plan's own interval check fails for a correct follower (broken plan check, `reflect-reviewer.md:124`); affected action: the prep-merge wait before testing | `release.sh:686-692`, `release.sh:704`, plan:31 | MEDIUM |
| F2 | Drift | plan:32 | Blocking (Decision): the plan names no reader for the Coder pin; `release.sh` takes digits only and reads IronbellyOrg/IronClaude, and `branch-landed.sh` reads origin, so a bare Coder number is read as an IronClaude pull request, nothing refuses, the correction's fallback never fires, and "Complete only on merged pin" can pass on the wrong repository; affected action: the final pin wait and the pin named in the result | `release.sh:37`, `release.sh:1127`, `branch-landed.sh:78`, `branch-landed.sh:90-100`, `branch-landed.sh:110-112`, plan:25, plan:32, brief:150 | MEDIUM |
| F3 | Drift | plan:32 | Blocking (Missing): a dispatched pin run can end with exit 0 and no matching request, and the plan stops only "on closure or failed workflow", so the wait never ends; the other waits stop on a missing request (brief:100) and the correction says the pin wait works "like the other waits" (brief:150); affected action: the pin wait's stop set | plan:32, brief:100, brief:150, `/home/coder/workspaces/Coder/.github/workflows/ironclaude-upstream-monitor.yml:116-125` (skip when a tracking request or the branch exists), `:374-377` (no upstream advance), `:41-70` (neutral exit) | MEDIUM |

<!-- Source: Base (original, modified) - reviewer-2 F2 (lines 19, 34) and Notes (line 27) re-classed as an advisory correctness gap per Change #5 (C-006, A-001; grading-rule correction round) -->
## Correctness gaps (advisory - non-gating)

| # | Correctness gap | Location | Sibling disagreement | Evidence (file:line) |
|---|-----------------|----------|----------------------|----------------------|
| F4 | hands-off claim depends on sub-issue 8 | plan:56 (Task 3 guides), plan:15 (goal) | the guides ship with this issue and say personal use goes "through the merged Coder pin, not a template activation", while the testing stage still says a person activates the template version until issue 1479 merges, and 1479 waits for this issue | plan:56, plan:19, src/superclaude/skills/sc-release-testing-protocol/SKILL.md:104, brief:151 |



- Citation key: `plan:N` is line N of `.dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-013359/TASK-WF-issue1472TheScRe-20261220-013359.md`; `brief:N` is line N of `.dev/reflect/pre-issue-1472-20261220014358/reviewer-briefs/reviewer-2.md` (a copy of the spec and correction that matches the files on disk); `release.sh` is `src/superclaude/skills/sc-release-protocol/scripts/release.sh`; `branch-landed.sh` is `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh`; `TRACKER.md` is `/home/coder/workspaces/IronFlow/.dev/specs/release-pipeline-issues/TRACKER.md`; "Coder workflow" is `/home/coder/workspaces/Coder/.github/workflows/ironclaude-upstream-monitor.yml`. Write the testing skill path in full (`src/superclaude/skills/sc-release-testing-protocol/SKILL.md`), never bare `SKILL.md`.
- F1 fix: keep `release.sh wait` (source.md:1; TRACKER.md:26 "must reuse it, not write a third wait loop") with `RELEASE_WAIT_SECONDS=30`; after each `ended=approved`, pause 30 seconds before calling it again; go on only on `ended=merged`; report one final line for the whole wait (INV-011). Inherited, matching the spec's list: `gh_failed` and `bad_json` are retried without end (INV-004).
- F2 fix: name the `gh pr view <n> --repo IronbellyOrg/Coder --json state` loop every 30 seconds (correction item 1, brief:150); give it the same stops as the other waits: closed, missing, and lasting read failure (INV-012); on restart find the request again by its branch name, preferring merged, then open, when more than one request has that name (INV-007).
- F3 fix: once this session's dispatched run (not the daily scheduled run, INV-008) has ended and no merged or open request matches (read merged first, INV-003), stop with one line that names the run link; treat a Coder pin already equal to the released head as done (INV-002); a draft request opened after a failed install proof is human work in the result; cut 7 characters from the full 40-character head (INV-005); a run queued on an offline self-hosted runner has no bound in the plan (INV-013).
- F4 fix: one clause in the plan's Task 1 and Task 3 text, not in the shipped guides (INV-014), naming issue 1479 as the dependency of the no-activation claim; no check and no build here (spec rule 6, brief:134); until 1479 merges, the result names the testing stage's activation step as human work.
- The testing instruction is at `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:104`; keep its repair outside this issue.
- Order of sibling issues (A-001): the start gate holds (TRACKER.md:20 lists 1470, 1471 and 1469 as the gate; TRACKER.md:13, 16 and 19 show each merged); issue 1479 waits for this issue (TRACKER.md:18); rehearsal 1476 waits for 1472, 1549 and 1550, and the real release also for 1479 (TRACKER.md:21).
- Not verified: live GitHub and Coder state, the Coder-side live behaviour, and what IronClaude number 702 is. No files changed, no tests ran, no live actions.



## Inferred-claim audit
citations_inferred: 0. Inferred fraction: 0/50 = 0.00. See artifacts/validation.md.

## Recommendations
Apply the three blocking fixes to the plan first, then address the separate testing dependency. Verify each change by independent re-review.

## Findings block
```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Plan line 31 reruns release.sh wait after approval, but on an open, approved prep pull request it returns ended=approved before its sleep, so the rerun polls with no 30-second interval until merge. Blocking (Decision): prep-merge wait.","refs":["INF-003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-013359/TASK-WF-issue1472TheScRe-20261220-013359.md","line_start":31,"line_end":31,"quote":"wait again after approval and proceed only on actual merge"},{"role":"spec","path":"src/superclaude/skills/sc-release-protocol/scripts/release.sh","line_start":686,"line_end":692,"quote":"ended=approved"},{"role":"spec","path":"src/superclaude/skills/sc-release-protocol/scripts/release.sh","line_start":704,"line_end":704}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"Plan line 32 names no reader for the Coder pin. release.sh takes digits only and reads IronClaude, and branch-landed.sh reads origin, so a bare Coder number reads an IronClaude pull request and can pass Complete only on merged pin. Blocking (Decision): pin wait.","refs":["INF-004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-013359/TASK-WF-issue1472TheScRe-20261220-013359.md","line_start":32,"line_end":32},{"role":"spec","path":"src/superclaude/skills/sc-release-protocol/scripts/release.sh","line_start":37,"line_end":37,"quote":"REPO=\"IronbellyOrg/IronClaude\""},{"role":"spec","path":"src/superclaude/skills/sc-release-protocol/scripts/release.sh","line_start":1127,"line_end":1127},{"role":"spec","path":"src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh","line_start":90,"line_end":112},{"role":"spec","path":".dev/reflect/pre-issue-1472-20261220014358/reviewer-briefs/reviewer-2.md","line_start":150,"line_end":150}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"A dispatched pin run can end with exit 0 and no matching request (branch exists, no upstream advance, neutral fetch), and plan line 32 stops only on closure or a failed workflow, so the wait never ends. Blocking (Missing): pin wait stop set.","refs":["INF-004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-013359/TASK-WF-issue1472TheScRe-20261220-013359.md","line_start":32,"line_end":32,"quote":"Stop on closure or failed workflow."},{"role":"spec","path":".dev/reflect/pre-issue-1472-20261220014358/reviewer-briefs/reviewer-2.md","line_start":100,"line_end":100},{"role":"spec","path":".dev/reflect/pre-issue-1472-20261220014358/reviewer-briefs/reviewer-2.md","line_start":150,"line_end":150}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Advisory: the plan rightly builds no activation step, but its Task 3 guides claim a path without template activation while the testing stage still gives activation to a person until sub-issue 8 (issue 1479) merges, after this issue.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-013359/TASK-WF-issue1472TheScRe-20261220-013359.md","line_start":56,"line_end":56},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-013359/TASK-WF-issue1472TheScRe-20261220-013359.md","line_start":19,"line_end":19},{"role":"spec","path":"src/superclaude/skills/sc-release-testing-protocol/SKILL.md","line_start":104,"line_end":104},{"role":"spec","path":".dev/reflect/pre-issue-1472-20261220014358/reviewer-briefs/reviewer-2.md","line_start":151,"line_end":151}]}
```

