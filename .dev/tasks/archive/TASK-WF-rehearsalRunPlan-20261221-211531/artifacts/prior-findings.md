```yaml
contract_version: 1.9.0
status: partial                      # forced: evidence-validator dropped 2 citations; convergence blocked by invariants
mode: pre
tier_reached: 2
confidence_calibrated: 0.76          # mean of the two blind-calibrated reviewer cards (0.76, 0.76); T1 card 0.56
citations_total: 85
citations_revalidated: 85            # every citation was re-read (83 kept, 2 dropped)
citations_dropped: 2                 # N-09 WS:9 (contradicted the claim), N-13 P:53 (supported nothing the claim states); both re-cited in the text
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (pre), review 2: issue 1476 run plan, regenerated

Plan reviewed: .dev/tasks/to-do/TASK-WF-rehearsalRunPlan-20261221-203651/TASK-WF-rehearsalRunPlan-20261221-203651.md (replaces TASK-WF-issue1476Rehears-20261221-194330, archived). Source: the same folder's source.md (the original prompt plus Revision 1). Output folder: .dev/reflect/pre-rehearsalRunPlan-20261221203841. Merged review: .dev/reflect/pre-rehearsalRunPlan-20261221203841/adversarial/merged-output.md. Engine: legacy reviewer rotation (gateway environment, rule D4). Reviewers: haiku (analyzer) and opus (qa); the executor class sonnet was excluded; calibrator sonnet.

## In plain words

Background: This is the second review of the run plan for issue 1476 (rehearse the release pipeline on a scratch copy of IronClaude). The first plan had 8 blocking findings and was replaced by this one; two reviewers on different model classes checked the replacement, a debate settled their differences, and an independent check re-read every citation.
What each answer does: No answer needed from a person for the report itself. Two decisions stay open with the coordinator: whether this machine may hold the `ironbelly` approver login, and whether this worker may start the pipeline session; the plan stops and prints `DECISION NEEDED:` at those points.
Risks: Run as written, the plan would still stop: its Tests check cannot pass after the name swap (N-01), its Task 4 check cannot pass (N-02), the pipeline skill reads a stale Coder Dockerfile path on the first start (N-03, a defect of the product), the scratch repository has no published v6.5.0 release (N-04), and the session folder has no .claude level (N-05).

## Inferred requirements (Pass 2)

The source labels no requirement, so 30 requirement-shaped rows were inferred (the original 8 steps and 3 constraints, and the 19 findings of Revision 1), each with a verbatim quote and its source line. Containment match against the 10 tasks: 25 matched, 5 unmatched (coverage_pct_union 0.8333; coverage_pct null because parsed rows are 0).

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | check the newest CHANGELOG version is tagged and merged back | source.md:1 | Task 8 (1.0) |
| INF-002 | create a PRIVATE scratch repo in IronbellyOrg holding a full copy of IronClaude with all release tags, with the repo name swapped only where the pipeline stages name IronbellyOrg/IronClaude, and make sure the session run in the scratch clone cannot touch the real repo (installed ~/.claude skills win over project ones; use a separate config dir or equivalent) | source.md:1 | none (0.5116) |
| INF-003 | create its integration, staging and master branches and the staging ruleset, CODEOWNERS with the approver placeholder | source.md:1 | Task 2 (0.6) |
| INF-004 | update docs/testing/release/rehearsal.md to say the rehearsal uses a full copy with tags and ends after the scripted tests | source.md:1 | Task 8 (0.875) |
| INF-005 | run /sc:release-pipeline from the version pick through prep, prep PR, promotion, test issues and scripted tests, with a second login merging and approving; stop and resume once at W1 and once at W2 and check nothing is done twice and the resume table picks the right stage | source.md:1 | Task 5 (0.7647) |
| INF-006 | record the rehearsal (timings, stops, findings) in one file | source.md:1 | Task 7 (0.7143) |
| INF-007 | fix only defects the rehearsal finds | source.md:1 | Task 9 (0.75) |
| INF-008 | one PR via /sc:pr-submit --monitor 3 | source.md:1 | Task 5 (1.0) |
| INF-009 | Never merge on IronClaude. | source.md:1 | Task 1 (0.6667) |
| INF-010 | Build small, no over-engineering; no new tests unless a fix needs one. | source.md:1 | none (0.5) |
| INF-011 | Rehearsal only now (the real release waits for the coordinator). | source.md:1 | Task 10 (0.8333) |
| INF-012 | set the CODER_REPO default in the config folder's copy of the testing skill to the scratch repository so the dispatch fails safe, make the session read that copy, and check that no run appears in IronbellyOrg/Coder. | source.md:16 | Task 4 (0.8333) |
| INF-013 | state public, give the reason, record the decision, check visibility is PUBLIC. | source.md:17 | none (0.5556) |
| INF-014 | swap case-insensitively, update the pinned test line in the scratch copy, check that release.sh state 6.5.0 prints CHECK origin pass with the scratch origin, and check that Tests is green on the scratch integration before the run. | source.md:18 | Task 2 (0.6897) |
| INF-015 | leave CODEOWNERS as copied, use ironbelly as the approver, check the approver's permission on the scratch repository. | source.md:19 | Task 3 (0.8333) |
| INF-016 | check the checkout while the prep pull request is open, and its removal after the merge. | source.md:20 | Task 5 (0.9) |
| INF-017 | stage the runbook, its test file and every fix, then check the pull request's file list. | source.md:21 | Task 6 (0.75) |
| INF-018 | a person turns on the Project's Auto-add to project workflow for the scratch repository once (the API cannot) and the Iteration field gets an iteration that contains today; check both before the run. | source.md:22 | Task 3 (0.8261) |
| INF-019 | give the scratch repository a closed parent issue and re-point the v6.5.0 tag message to it, or stop and record it as a finding. | source.md:23 | Task 3 (0.6875) |
| INF-020 | the runbook task's checks must test the runbook text and scope the deletion (rehearsal_problems rules that pin no seed text stay; the SEED damage case goes). | source.md:26 | Task 8 (0.85) |
| INF-021 | the session must read the swapped copies: set HOME for the session (the skills name ~/.claude/...) and keep the approver's GH_CONFIG_DIR out of the session. | source.md:27 | Task 4 (0.7778) |
| INF-022 | the testing stage has no stop after the scripted tests: it enters the Wave 3 fix loop; the plan must name where the run is stopped. | source.md:28 | Task 6 (0.625) |
| INF-023 | promote.sh merges the promotion pull request itself once the review reads APPROVED; the approver approves, the script merges. | source.md:29 | Task 6 (0.9333) |
| INF-024 | forcing --tests fast skips the pipeline's own mode pick; keep it for the rehearsal only with the pick the pipeline would make and the reason recorded. | source.md:30 | Task 5 (0.8125) |
| INF-025 | source step 7 (fix only defects the rehearsal finds) needs a task of its own. | source.md:31 | Task 9 (0.7) |
| INF-026 | the candidate issue is found by the title prefix "[RELEASE TEST] candidate ", not by a word search. | source.md:32 | Task 6 (1.0) |
| INF-027 | red CI sends the prep pull request into a pr-submit fix loop; the green Tests check before the run removes it. | source.md:33 | Task 5 (0.6875) |
| INF-028 | the issue and all its comments must be read, and the plan is a run, not a build (a task of its own). | source.md:34 | none (0.5556) |
| INF-029 | the sentence about Refs and Fixes must be plain. | source.md:35 | none (0.4) |
| INF-030 | put the venv first on the session's PATH; write the record in the issue worktree; check the promote.sh check guards release_not_contained and staging_differs. | source.md:36 | Task 7 (0.7368) |

Postscript: none of the 30 rows was dropped by the validator. INF-002 (the old PRIVATE step) is unmatched on purpose: Revision 1 replaces it with PUBLIC. INF-013, INF-028 and INF-029 are covered by Tasks 2, 1 and 10 in other words.

## Findings (merged review of the two reviewers)

Grades follow the review rule: Blocking only for a Decision, Missing or Safety consequence; Medium for a real weakness nothing named rests on; Note for form. Full text, fix directions and citations: merged-output.md.

| ID | Grade | Label | Headline | Affected action |
|---|---|---|---|---|
| N-01 | Blocking (Decision) | HIGH | The Tests check cannot pass after the name swap (tests pin the real name in many places) | Task 2 |
| N-02 | Blocking (Decision) | HIGH | Task 4's Grep for IronbellyOrg/Coder cannot return no match (the pipeline's pin steps name Coder) | Task 4 |
| N-03 | Blocking (Decision) | HIGH | The pipeline skill reads the Coder pin from a stale Dockerfile path; the first start stops (product defect) | Task 5 first start |
| N-04 | Blocking (Missing) | HIGH | The scratch repository has no published v6.5.0 release; the entry check fails | Task 3, first start |
| N-05 | Blocking (Decision) | HIGH | The session folder has no .claude level; helper scripts are not found; sign-in and identity not checked | Task 4 |
| N-06 | Blocking (Decision) | MEDIUM | Task 3 checks the local tag; the pipeline reads the remote tag | Task 3 |
| N-07 | Blocking (Decision) | MEDIUM | Task 6's check forbids the merge that promote.sh makes | Task 6 |
| N-08 | Blocking (Decision) | MEDIUM | The pull request's file list differs between Tasks 8, 9 and 10 | Tasks 8 to 10 |
| N-09 to N-14 | Medium | | Iteration check shape, predicted effect of the Coder fix, re-run checks, an open decision before Task 5, a missing read-only Coder pin check, gates not shown to pass | see merged-output.md |
| N-15, N-16 | Note | | a missing --repo, four small gaps | see merged-output.md |

Convergence: 17 of 17 diff points matched after Round 2 (Round 1: 13 of 17). Invariant gate: BLOCKED_BY_INVARIANTS (6 HIGH rows; orchestrator checks: INV-001, INV-005 and INV-007 confirmed real, INV-006 is a missing check because Coder PR 702 is merged). Scores: reviewer 2's card 0.8590 against reviewer 1's card 0.6905 (validated scoring record). The sufficiency challenge falsified the claim that repairing the debate's points alone makes the plan safe and complete.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 85` = 0.01

## Recommendations

### Recommendation R-001: Fix the stale Coder Dockerfile path in the pipeline skill before the run
- **File:** src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md (line 68), and the same edit in the scratch clone and the session copy
- **Change:** replace `templates/VSCode-AIDev02/Dockerfile.coder` with `templates/VSCode-AIDev02/image/Dockerfile.coder`.
- **Verifier:** `grep -n "Dockerfile.coder" src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md` names the `image/` path, and `gh api "repos/IronbellyOrg/Coder/contents/templates/VSCode-AIDev02/image/Dockerfile.coder" -H "Accept: application/vnd.github.raw" | grep -n "ARG IRONCLAUDE_GIT_SHA"` prints the pin line.
- **Linked deviation(s):** N-03
- **Priority:** P0

### Recommendation R-002: Give the scratch repository a stub Tests workflow and a published release
- **File:** the plan, Tasks 2 and 3
- **Change:** replace the scratch `.github/workflows/test.yml` with a one-job workflow named `Tests`, drop the test edit, create the GitHub release v6.5.0 on the scratch repository, and check the remote tag message.
- **Verifier:** the latest `Tests` run on scratch `integration` has conclusion `success`; `gh release view v6.5.0 --repo IronbellyOrg/rehearsal-release-pipeline-20261221` prints the tag; `git ls-remote origin refs/tags/v6.5.0` shows the re-pointed tag.
- **Linked deviation(s):** N-01, N-04, N-06
- **Priority:** P0

### Recommendation R-003: Rebuild the session folder as a HOME and fix the Task 4 checks
- **File:** the plan, Task 4
- **Change:** build `<HOME>/.claude/{skills,commands,agents}`, limit the Coder Grep to the `CODER_REPO` default row, and check the helper script lookup, the `gh` login and the git identity.
- **Verifier:** `ls <HOME>/.claude/skills/sc-release-testing-protocol/scripts/record.sh` exists and `gh api user -q .login` prints the person's login.
- **Linked deviation(s):** N-02, N-05
- **Priority:** P0

### Recommendation R-004: Make the acceptance checks of Tasks 6, 8, 9 and 10 agree
- **File:** the plan, Tasks 6, 8, 9 and 10
- **Change:** say the session approved nothing and merged only through promote.sh, and use one file list for the pull request in all three tasks.
- **Verifier:** the pull request's file list matches that one list.
- **Linked deviation(s):** N-07, N-08
- **Priority:** P0

### Recommendation R-005: Repair the Medium findings in one pass
- **File:** the plan, Tasks 3, 5 and 6
- **Change:** read iterations through GraphQL, state the expected effect of the Coder fix on the live rows, add the "exactly one" checks, make Task 5 start only on the recorded answer, add a read-only check of the Coder pin request before Task 5, and add one check per gate the probe lists.
- **Verifier:** a re-review reports no Medium finding from this list.
- **Linked deviation(s):** N-09 to N-14
- **Priority:** P1

### Recommendation R-006: Close the notes when convenient
- **File:** the plan, Task 6
- **Change:** add `--repo` to the `gh pr list` call and settle the four small gaps.
- **Verifier:** re-read the task.
- **Linked deviation(s):** N-15, N-16
- **Priority:** P2
