Issue 1476: Rehearse the release pipeline on a scratch repository, then run the first pipeline release. A RUN plan, not a build; read gh issue 1476 on IronbellyOrg/IronClaude with all comments (the Correction comments win over the body) and .dev/issues/1476/worker-status.md. Rehearsal only now (the real release waits for the coordinator). Steps: (1) check the newest CHANGELOG version is tagged and merged back; (2) create a PRIVATE scratch repo in IronbellyOrg holding a full copy of IronClaude with all release tags, with the repo name swapped only where the pipeline stages name IronbellyOrg/IronClaude, and make sure the session run in the scratch clone cannot touch the real repo (installed ~/.claude skills win over project ones; use a separate config dir or equivalent); (3) create its integration, staging and master branches and the staging ruleset, CODEOWNERS with the approver placeholder; (4) update docs/testing/release/rehearsal.md to say the rehearsal uses a full copy with tags and ends after the scripted tests; (5) run /sc:release-pipeline from the version pick through prep, prep PR, promotion, test issues and scripted tests, with a second login merging and approving; stop and resume once at W1 and once at W2 and check nothing is done twice and the resume table picks the right stage; (6) record the rehearsal (timings, stops, findings) in one file; (7) fix only defects the rehearsal finds; (8) one PR via /sc:pr-submit --monitor 3. Never merge on IronClaude. Build small, no over-engineering; no new tests unless a fix needs one.

## Revision 1: facts and review findings (21 Dec, reflect pre of the first plan)

This section replaces the parts of the prompt above that it contradicts. The first plan, TASK-WF-issue1476Rehears-20261221-194330, had 8 blocking findings and is replaced.

Facts verified on 21 Dec (cite them, do not re-argue them):
- IronbellyOrg/IronClaude is PUBLIC and the organization is on the free plan, where a ruleset needs a public repository. The scratch repository is therefore PUBLIC, not private (a decision recorded in .dev/issues/1476/worker-status.md; a person may overrule it).
- The scratch repository IronbellyOrg/rehearsal-release-pipeline-20261221 already exists. It holds the branches integration, staging and master as on origin, the nine release tags, and one name-swap commit (c60ce1d96) that replaced only the exact text IronbellyOrg/IronClaude in three release stage files and in CLAUDE.md. The ruleset protect-staging is applied. Project 9 (a copy of the organization template Project 5) is linked to it.
- The account ironbelly has admin permission on the scratch repository, and the real .github/CODEOWNERS names @ironbelly as owner of /.github/issue-watch-approvers/ and /.github/CODEOWNERS. The approver of the rehearsal is ironbelly; whether this machine can hold that login is an open decision of the coordinator.
- The real Coder pin pull request for v6.5.0 (IronbellyOrg/Coder 702) is merged.
- The scratch clone is /tmp/rehearsal-1476/clone with origin set to the scratch repository; a config folder /tmp/rehearsal-1476/home holds swapped copies of skills, commands and agents; a venv /tmp/rehearsal-1476/venv holds superclaude 6.5.0 (the installed one is 6.4.1).
- Every task must be safe to run again: when its state already holds, it confirms it and changes nothing.

Blocking findings the new plan must fix (cite the finding id on the task that fixes it):
- M-01 (Safety): after the promotion the testing stage runs build-template.sh, which dispatches a workflow in the repository CODER_REPO names; CODER_REPO defaults to IronbellyOrg/Coder in sc-release-testing-protocol/SKILL.md:60, a file the name swap never touches, and the pipeline cannot pass a Coder option. Fix: set the CODER_REPO default in the config folder's copy of the testing skill to the scratch repository so the dispatch fails safe, make the session read that copy, and check that no run appears in IronbellyOrg/Coder.
- M-02 (Decision): the old plan checked the scratch repository was private, which cannot hold with the staging rule on the free plan. Fix: state public, give the reason, record the decision, check visibility is PUBLIC.
- M-03 (Decision): the name swap missed the lower-case name in release.sh line 38 (FORK_LC), so release.sh stops with fetch_url_not_fork once origin is the scratch repository; and the swap changes the line of release.sh that tests/skills/test_release_protocol.py:2407-2409 pins exactly, so the Tests workflow is red, promote.sh refuses checks_not_green before it waits for approval, and the prep pull request enters a pr-submit fix loop. Fix: swap case-insensitively, update the pinned test line in the scratch copy, check that release.sh state 6.5.0 prints CHECK origin pass with the scratch origin, and check that Tests is green on the scratch integration before the run.
- M-04 (Missing): the old plan replaced CODEOWNERS on no named branch. Fix: leave CODEOWNERS as copied, use ironbelly as the approver, check the approver's permission on the scratch repository.
- M-05 (Decision): the old Task 5 expected a release-prep checkout after the prep merge removed it. Fix: check the checkout while the prep pull request is open, and its removal after the merge.
- M-06 (Missing): the old Task 9 staged only .dev paths. Fix: stage the runbook, its test file and every fix, then check the pull request's file list.
- M-07 (Missing): filing the test issues stops on UNSET because nothing adds repository issues to Project 9 (issue_prepare.py only re-reads membership) and the Iteration field has no iteration. Fix: a person turns on the Project's Auto-add to project workflow for the scratch repository once (the API cannot) and the Iteration field gets an iteration that contains today; check both before the run.
- M-08 (Missing): a fresh start reads the parent issue named by the latest release tag message (v6.5.0 says parent issue #1466), which does not exist in the scratch repository, and stops. Fix: give the scratch repository a closed parent issue and re-point the v6.5.0 tag message to it, or stop and record it as a finding.

Defects the new plan must not repeat (Medium and Note findings of the same review):
- M-09 the runbook task's checks must test the runbook text and scope the deletion (rehearsal_problems rules that pin no seed text stay; the SEED damage case goes).
- M-10 the session must read the swapped copies: set HOME for the session (the skills name ~/.claude/...) and keep the approver's GH_CONFIG_DIR out of the session.
- M-11 the testing stage has no stop after the scripted tests: it enters the Wave 3 fix loop; the plan must name where the run is stopped.
- M-12 promote.sh merges the promotion pull request itself once the review reads APPROVED; the approver approves, the script merges.
- M-13 forcing --tests fast skips the pipeline's own mode pick; keep it for the rehearsal only with the pick the pipeline would make and the reason recorded.
- M-14 source step 7 (fix only defects the rehearsal finds) needs a task of its own.
- M-15 the candidate issue is found by the title prefix "[RELEASE TEST] candidate ", not by a word search.
- M-16 red CI sends the prep pull request into a pr-submit fix loop; the green Tests check before the run removes it.
- M-17 the issue and all its comments must be read, and the plan is a run, not a build (a task of its own).
- M-18 the sentence about Refs and Fixes must be plain.
- M-19 put the venv first on the session's PATH; write the record in the issue worktree; check the promote.sh check guards release_not_contained and staging_differs.

## Revision 2

- Replaces package: TASK-WF-rehearsalRunPlan-20261221-203651 (archived under .dev/tasks/archive/TASK-WF-rehearsalRunPlan-20261221-203651/)
- Review report: .dev/reflect/pre-rehearsalRunPlan-20261221203841/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-rehearsalRunPlan-20261221-211531 (archived under .dev/tasks/archive/TASK-WF-rehearsalRunPlan-20261221-211531/)
- Review report: .dev/reflect/pre-rehearsalRunPlan-20261221203841/re-review-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
