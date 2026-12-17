<!-- /sc:issue bug template (simple), filled from the description and a standard /sc:analyze pass. -->

## Bug Summary

Worker sessions pushed plan packages with `review_verdict: FAIL` and open blocking findings into pull requests, and those pull requests were merged. Plans must never be pushed with any blocking finding open, and more than six blocking findings must automatically trigger a full regenerate.

Owner's words (2026-12-03): "Plans are strictly prohibited from being pushed with any blockers, more than six blockers automatically triggers a full Regen."

## Environment (OS, version)

- OS: Not known yet for the affected worker runs.
- Version: Not known yet for the affected worker runs.
- Repository: IronbellyOrg/IronClaude. Affected pull requests target `integration`. Events below occurred on 2026-12-03.
- Workers: worktrees `issue-881` and `issue-706`. The issue-881 worker was launched by `/sc:issue --claim` at level full with `--submit`.

## Current Behavior

Issue [881](https://github.com/IronbellyOrg/IronClaude/issues/881) concerns `/sc:worktrees` handling finished worktrees with no merged pull request, and generated `.superclaude` files. Its reported sequence was:

1. The first plan package was reviewed by `/sc:reflect --mode pre`: FAIL with 6 blocking findings. The `/sc:workflow` Wave 4R route rule (`remediate.py route`: blocking 0 is none, blocking 1 to 3 with label_high 5 or less and medium 9 or less is surgical, anything else is regenerate, and a second regenerate in the same run becomes escalate) chose regenerate.
2. The regenerated package `TASK-WF-regenerateSource-20261203-095536` (11 tasks) was re-reviewed: still 10 blocking findings (D1 to D5, R2-01, R2-02, R2-03, R2-07, R2-08). Because a regenerate had already run, the route became escalate: the package was marked `review_verdict: FAIL` and the run ended partial.
3. The worker then committed the FAIL package and opened [pull request 1129](https://github.com/IronbellyOrg/IronClaude/pull/1129), "task plan for issue 881". Its body itself says the re-review still finds 10 blocking items and `/sc:implement` refuses it. The owner merged it at 11:57Z, not realising it held a failed plan.
4. The owner told the coordinator "881 revise". `/sc:workflow --revise` ran: package `TASK-WF-regenerateSource-20261203-121217` (surgical route) still FAIL with 6 blockers (F1, F2, F3, N2, R3-QA-01, R3-QA-02). The worker pushed it as [pull request 1132](https://github.com/IronbellyOrg/IronClaude/pull/1132), "revised task plan for issue 881 after review blockers", merged at 13:01Z, again with `review_verdict: FAIL`.
5. Later revise runs: `TASK-WF-regenerateSource-20261203-124916` FAIL 8 blockers (NB1 to NB8, regenerate), `TASK-WF-regenerateSource-20261203-130342` FAIL 6 (B1 to B3, R1 to R3), and the latest package named in the report, `TASK-WF-regenerateSource-20261203-133034` (surgical). The reported count went 6, 10, 6, 8, 6: each repair pass added new defects in the text it added.

Issue [706](https://github.com/IronbellyOrg/IronClaude/issues/706), the observer follow-up, provides a second worker example. In worktree `issue-706`, package `TASK-WF-designSpec-20261203-123603` carried `review_verdict: FAIL` with 6 blockers (M2-01 to M2-06) and was pushed as [pull request 1137](https://github.com/IronbellyOrg/IronClaude/pull/1137), merged at 13:18Z.

This is not one worker: at least two workers and three merged pull requests (1129, 1132, 1137), all carrying plan packages whose own contracts say `review_verdict: FAIL`.

Verification during drafting:

- Read-only `gh pr view` checks confirm all three targeted `integration` and merged at 11:57:27Z, 13:01:40Z and 13:18:29Z respectively. All three bodies disclose failed review. PR 1132 explicitly says the surgical route was forced, rather than automatically selected by the default threshold.
- The archived issue-881 contracts confirm FAIL and the named blocker lists for packages ending `095536`, `121217`, `124916` and `130342`. The issue-706 archived `123603` contract confirms FAIL and M2-01 to M2-06. These archive paths are later locations; the PR file lists show that the failed live packages were submitted under `to-do/`.
- Some `finding_counts` describe the review that triggered a repair, not the final re-review. For example, `121217` stores blocking 4 while its `open_blockers` and `unresolved` record the final 6. Do not gate submission using that count alone.
- Later state does not undo the failed submissions: the issue-881 `133034` contract now says `status: success` and records a passed focused two-reviewer review after one fix cycle. It also says those reviews were not full tier 2 reflect runs. This is a later update to the reported sequence, not evidence that the earlier PRs carried passing plans.

The merged plan looks approved. The owner reports merging three failed plans because nothing stopped the push or flagged it clearly enough. `/sc:implement` then refuses the merged plan, so the merge bought nothing and cost review cycles. The current route rule also allows a 10-blocker plan to end as escalate instead of another full regenerate, and forced surgical routing allows revision despite a high blocker count.

## Expected Behavior

- A plan package whose contract carries `review_verdict: FAIL` or any `open_blockers` is never committed into a pull request as a finished plan. The pipeline or `/sc:pr-submit` refuses it with a clear message, unless the owner explicitly orders it in chat.
- More than six blocking findings always triggers a full regenerate, not surgical and not escalate.
- The full-submit agent's instructions stop and report on a failed plan instead of opening a pull request.
- After this issue is filed, a worker runs `/sc:troubleshoot` on how these plans reached pull requests without the gates stopping them. Its final report and remediation proposal are written as Markdown files and added to this issue. The fix approach must come from that run.

## Steps to Reproduce

1. Reproduce in a disposable test checkout, without publishing a real failed plan. Model a full-submit claim whose plan stage ends with a managed package marked `status: partial`, `review_verdict: FAIL` and non-empty `open_blockers`, as in the archived examples.
2. Follow the generated plan-stage next-steps chain and the launch prompt's submit block. Check whether submission stops before commit, push and PR creation. The reported workers instead submitted the failed plan packages.
3. Separately exercise `remediate.py route` with blocking 10 and `regenerated_already=True`: current code returns escalate. Exercise blocking 8 with forced surgical: the forced route currently wins.
4. Exact original session transcripts and a deterministic replay of the model's choices: Not known yet. PRs and contracts above are retained evidence, not a claim that this drafting pass replayed those sessions.

## Impact Assessment (Severity, Blast Radius)

- Severity: high. The plan-review submission boundary failed in two worker sessions, merged plans could not be implemented, and repeated repairs consumed review cycles. No data loss or security exposure is established.
- Blast Radius: full-submit claim workers, plan-generation and revision runs, plan-only pull requests, and owners reviewing or merging them. The existing implementation gate stops execution of a FAIL package, but does not prevent publication as a finished plan.

## Error Messages

```text
Not known yet
```

The code documents `E-MANAGED-REVIEW-FAIL` as the implementation refusal, but exact runtime error output from these sessions was not retrieved.

## Codebase Context (from `/sc:analyze`)

Static quality and architecture pass, with no source changes or test execution. Root cause is to be established by a `/sc:troubleshoot` run whose report and remediation proposal will be added to this issue. The observations below are candidate failure points, not the completed diagnosis.

- `src/superclaude/skills/sc-workflow-protocol/SKILL.md:91-109`: Wave 4 reflection is advisory; Wave 4R permits one regenerate per run and then escalation with FAIL. Wave 5 preserves `review_verdict`, `open_blockers`, repair history and counts. Review verdict must be distinguished from generation status.
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:62-83`: `route` validates counts, honors forced routes before thresholds, defaults to surgical only for at most 3 blockers within the other limits, and changes regenerate to escalate when regeneration already ran. A six-blocker surgical run is possible through a force, not the default rule. More than six blockers has no overriding regenerate rule today.
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:27-45`: full workers run every next step, and the submit block tells them to commit, push and run `/sc:pr-submit` after the last step. It contains no plan-review readiness check. The plan-stage block stops at the tasklist rather than running implement, so implement's refusal is not necessarily reached on that chain.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:76-85`: Wave 5 writes the next-steps chain, makes the plan stage stop at the package, sets the plan boundary and renders the full-submit launch prompt. These generated instructions also need the failed-plan stop rule.
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:298-301` and its refs/scripts: the inspected pre-create flow checks repository, base, operations and PR targeting; search across this skill found no `review_verdict` or `open_blockers` check. Candidate submission enforcement belongs before PR creation and before any publication action it controls, not only in later reviewer polling.
- `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:7-11`: implement already refuses a managed `workflow-plan/1.2` package carrying `review_verdict: FAIL`, before writes or ledger creation, with `E-MANAGED-REVIEW-FAIL` and blocker ids. Keep that protection.
- Retained incident evidence: the issue-881 and issue-706 worktrees' `.dev/tasks/archive/` packages and their `return-contract.yaml` files, plus PRs 1129, 1132 and 1137. The final issue-881 package named above remains under `.dev/tasks/to-do/` at the time of inspection.
- Existing test surfaces: `tests/skills/test_workflow_remediation.py` covers default, forced and repeated-regenerate routing; `tests/skills/test_issue_orca_worktree.py` is the claim helper test surface; `tests/pr_submit/test_pre_pr_checks.py` covers current pre-PR checks.

Codegraph: index_state=fresh, checked_at=2026-12-03T13:46:14Z; degraded: graph:unlisted. Access was CLI only; analysis used Glob, Grep and Read as required for that access mode. Auggie tools were unavailable in this worker's tool list.

## Related Issues

Possible overlaps from the scout, not confirmed duplicates:

- [#957](https://github.com/IronbellyOrg/IronClaude/issues/957): plan approval by exception and binding the final plan hash at the implement boundary. Related approval boundary, but this bug concerns submitting a known failed plan.
- [#1037](https://github.com/IronbellyOrg/IronClaude/issues/1037): stoprule review cap bypass, lost audit blockers and false PASS. Related review-integrity checks.
- [#703](https://github.com/IronbellyOrg/IronClaude/issues/703): closed surgical-remediation follow-ups from issue 624.
- [#624](https://github.com/IronbellyOrg/IronClaude/issues/624): closed surgical-remediation feature, relevant to the current routing rules.
- Incident examples: [#881](https://github.com/IronbellyOrg/IronClaude/issues/881) and [#706](https://github.com/IronbellyOrg/IronClaude/issues/706).

## Priority

High: a documented gate fails and other work is blocked, as failed plans reached merged PRs while implementation still refuses them.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:troubleshoot`, then `/sc:workflow` for the diagnosed remediation, then `/sc:implement` only after the plan has no open blockers and has passed review, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Run `/sc:troubleshoot` after filing. Trace claim next-steps and the rendered full-submit prompt, workflow contracts, route choices and PR submission against the retained packages and the three PRs. Write the final report and remediation proposal as Markdown files and have the coordinator add them to this issue. Establish the root cause there before choosing the final changes.
- Step 2: Candidate change: add a failed-plan stop and report rule to `sc-issue-protocol/templates/launch-prompt.md`, `refs/claim.md` and the generated next-steps chain. Stop before commit or push when a finished plan has FAIL or any open blockers. Check the package's final review state, not just generation status or stale routing counts.
- Step 3: Candidate change: add a matching preflight in `sc-pr-submit-protocol/` for finished plan submissions, including direct invocation, before PR creation. Assumption: distinguish the current finished plan from superseded failed packages retained as history, so archiving old evidence does not block a later passing plan. Preserve the owner's explicit-chat exception without inferring consent from a merge, a file, or the generic submit flag.
- Step 4: Candidate change: update `sc-workflow-protocol/scripts/remediate.py`, `SKILL.md` and its remediation reference so more than six blockers takes full regenerate even after prior regeneration or a forced surgical request. Assumption: retain current routing below that boundary unless troubleshooting establishes another required change. Resolve how to prevent an endless regenerate loop without relabeling a required regenerate as surgical or escalate. Never publish a failed plan when the run stops.
- Step 5: Preserve the implement refusal in `sc-implement-protocol/refs/managed-workspace.md`, align all affected instructions and tests, and validate the selected remedy. The earlier steps are candidates for the troubleshoot proposal, not a substitute for it.

## Test plan

- Tests to add or change: extend `tests/skills/test_workflow_remediation.py` with blocker counts 0, 1, 3, 4, 6, 7, 8 and 10, including forced routes and prior regeneration. Above six must select regenerate in every case. Keep below-boundary behavior explicit rather than silently expanding surgical eligibility.
- Tests to add or change: extend claim prompt and next-steps tests in `tests/skills/test_issue_orca_worktree.py`, and preflight coverage in `tests/pr_submit/test_pre_pr_checks.py` or a focused adjacent test file chosen by the troubleshoot proposal. Cover FAIL with blockers, FAIL without blockers, non-empty blockers without FAIL, partial generation with failed review, stale `finding_counts`, a passing current plan with archived failed predecessors, and a normal non-plan PR. Verify refusal happens before any commit, push or PR creation controlled by the relevant entry point. Assumption: missing or malformed review evidence on a claimed finished plan should stop for a clear report rather than silently pass; confirm that policy during troubleshooting.
- Tests to add or change: retain an implement refusal regression for `E-MANAGED-REVIEW-FAIL`. Manually check the explicit owner chat-order exception with a scoped current instruction; do not treat `--submit` or an old merge as approval of open blockers.
- Regression gate: `uv run pytest` for the full suite, `make lint`, `make sync-dev` and `make verify-sync`. Edit distributable source, regenerate local mirrors, and do not stage generated `.claude/` mirrors. These checks are proposed gates, not checks run by this drafting pass.
- How a reviewer verifies: run the focused routing, claim and PR-preflight tests and then the full regression gate. Use disposable local fixtures modeled on the 10-blocker 1129 package and six-blocker 1132/1137 packages, with GitHub and push actions mocked. A pass means failed finished plans cannot reach publication, more than six blockers always requires full regeneration, a passing plan can proceed despite preserved failed history, and the existing implement refusal still works. Read the added troubleshoot report and remediation proposal against the three PRs before accepting the fix.

<!-- sc:issue:create template=issue-bug-simple -->
