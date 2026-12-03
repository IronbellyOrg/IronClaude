---
persona: qa
model_class: opus
self_reported_confidence: 0.72
---
# Reviewer 2 card (qa, opus class), saved by the orchestrator from the agent's reply

Plan = .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/TASK-WF-issueSummary-20261203-222101.md

## Findings

R2-1 | Blocking (Missing) | Task 11's Form A changes protect-master.json and protect-integration.json but leaves out tests/docs/test_branch_protection_rulesets.py, which requires other-repos/protect-main.json to equal protect-master.json apart from name and ref and pins `required_approving_review_count == 0`. Turning on `require_code_owner_review`, or raising the count to 1, fails that test; fixing it means changing other owners' repository rulesets, which no task plans or gates. Task 11's acceptance runs only `tests/org_rulesets`. | tests/docs/test_branch_protection_rulesets.py:140-144 `expected = _load("protect-master") ... assert data == expected, name`; :98 `assert pr["parameters"]["required_approving_review_count"] == 0`; docs/developer-guide/branch-protection.md:204 "Changing a ruleset means changing its JSON, this page and that test together"; plan:158.

R2-2 | Blocking (Safety) | Task 4 lets `approvers_source` name any repo that passes `valid_repo` and any plain branch, so the same local user can edit the config to point at a repo or unprotected branch they control. The plan's stated reason (plan:22) is wrong: the stale limit bounds only the cache, not the config. The audit records only `approvers_commit`, not which repo or branch was read. Pinning the repo to `github.REPO` is cheap; pinning the branch is harder because `cycle` may not import `defaults`. | source.md:11; plan:73; plan:22; tests/issue_watch/test_module_boundaries.py:67-73.

R2-3 | Blocking (Safety) | Task 9 deletes generate.py:211-219, including the rule that the launch account never approves from a generated list, and puts nothing in its place. At runtime the static list is checked before the launch-account refusal, so a listed launch account is accepted; Task 10 deliberately puts 7361222 in both shared lists. Whether 7361222 is the launch account on any host is unverified. | generate.py:217-219 `approvers.discard(account)  # the launch account never approves from a generated file`; predicates.py:273-276; plan:131; plan:144.

R2-4 | Medium | The plan conflicts with the watcher's no-GitHub-text rule: Task 3's query asks for the blob `text`, which the no-text scan flags (the scan covers a fixed builder list with a pinned count), and Task 6 writes the raw fetched text, including free-text `#` comment lines, into the state directory. | tests/issue_watch/test_no_text.py:7-11, :137, :831; plan:59; plan:94.

R2-5 | Medium | Task 12's acceptance depends on issue 900's "Done when" list, which is in neither source.md nor the plan, so it cannot be checked from the package. | plan:172; source.md:9-15.

R2-6 | Medium | The exit code of `approvers_unreadable` in the read-only commands is undefined: Task 5 gives it exit 3, but `check-config` reports every `ConfigError` through `_config_exit`, which exits 2, and Task 8's check covers only `approvers_invalid` exit 2. | cli.py:84-88; plan:81; plan:120.

R2-7 | Note | Task 5's pin reference: count 77 is right, but the pin starts at test_audit.py:254, and EXPECTED_NAMES (line 42) and EXPECTED_TABLE (line 123) also need the new rows. | test_audit.py:254, :258; plan:84.

R2-8 | Note | Task 5's check says "`resolve_exit` ... return 3 for `approvers_unreadable`", but `resolve_exit` takes a set of exit codes. | cycle.py:631; plan:86.

R2-9 | Note | Task 11's Form B test list misses `test_plan_bodies_does_not_repeat_a_branch`. | test_render.py:87-89; plan:155.

R2-10 | Note | Three spec spans have no matrix row (related-issue limits, check-config, apply script); all covered in substance. | source.md:31, :26, :28.

## Verdict on the card

Coverage statement accurate as far as it goes (10 of 11 mapped, INF-006 covered by plan:20 and plan:94; INF-001 and INF-010 matches loose), but the card misses R2-1, R2-2, R2-3 and R2-4, so its implied "covered" judgement is too generous.

## Self-assessed confidence

0.72. Not checked: the issue text and the local approvers files; first_run.py and the issue_pipeline callers at their cited lines.
