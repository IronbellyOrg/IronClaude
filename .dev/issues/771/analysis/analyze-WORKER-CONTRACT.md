# Code analysis: issue 771 remaining worker settlement

## Scope and method

Followed `/sc:analyze` at standard depth (no `--depth` argument), using its Discover, Scan, Evaluate, Recommend and Report steps. Target: `src/superclaude/core/WORKER-CONTRACT.md`, with coordinator closeout rules, the closeout/worktrees interfaces, pipeline submit authorization and their tests as dependencies. Baseline: fetched `origin/integration` at `6edf3355ef6b5769af343df9517d9745208374a4`, inspected with `git show` and scoped `git grep`; the Coordinator checkout is not substituted for that branch.

Codegraph: index_state=fresh, checked_at=2026-12-04T05:41:43Z; degraded: graph:unlisted

Access: CLI readiness only; version 1.6.2, no indexing process detected, status reported up to date for `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. Codegraph lookup MCP and Augment tools are unavailable in this worker. The graph indexes the checkout, not the fetched branch; no graph lookup was used. Source discovery used Glob and integration tree inspection; source and test inspection used Read plus read-only git searches. The analyze command specifies report contents but no report-file template.

## Delivered behavior

The original five acceptance criteria have a rule-and-test implementation. PRs #978 and #987 established and revised the design; #1012 installed the post-merge duty and changed the worktrees permission boundary; #1125 enabled A5, so a full-submit agent can supply the pull request number. #1149 removed stale A5 wording. This is not a request to rebuild the watcher or invent a new merge event service.

The current contract at `src/superclaude/core/WORKER-CONTRACT.md:446-451` contains:

- Durable pull request number storage before completion renames the result file, with `result.done` fallback and per-pull-request marks.
- A green-check notice and a once-per-wake merge check. Only `MERGED` produces the closeout question; closed without merge is reported, not settled.
- A not-done result copied immediately into the run note and sent by file to the existing idle worktree agent, followed by workflow and implement under the narrowly recorded approval.
- Lessons and pin checks, read-only listing, a question naming archive and delete, then archive and retire only after the person's yes. Archive failure stops removal; `left_open` never enters cleanup.

#1133 added fresh hand-back branches, a clean tracked-files check, and named stops. Do not release this agent merely because its earlier Task completed: it can still receive remaining work.

## Findings

### Medium: terminal settlement is still absent

The scope added from closed issue #800 is not in the duty. Scoped integration searches of the contract, coordinator protocol, pipeline and coordinator CLI find no `worker-release` or `worker-retain` rule or call. The duty ends at worktree cleanup. The existing contract tests at `tests/skills/test_worker_contract.py:5222-5469` cover saved numbers, merge tokens, hand-back, approvals, cleanup order and negative mutations, but do not add terminal release/retain checks.

The outstanding requirement, recorded on #771 in comments 7373769903 and 7377607603 and on #800 in comment 7373760685, is to release the issue's worker after closeout reports the issue done, or deliberately retain it with a reason, and inspect the project's Run for workers left reclaimable (finished but still holding a terminal). Never settle it while a hand-back may still be sent; never substitute stop or abandon.

Impact: a completed Task can leave terminal ownership unaccounted for. No incident of lost work or a security exploit was established in this review. This is a coordinator lifecycle rule gap, not a missing closeout issue-settlement feature.

### Decision needed: whether terminal settlement needs the owner's yes

#800 decision 2 was explicitly transferred to #771 and remains unresolved in the issue discussion. Options recorded there are the same yes as post-merge finish, or an explicit exemption for terminal accounting. Do not infer an exemption from the 2026-12-03 standing order for small low-risk actions. `WORKER-CONTRACT.md:312` reserves destructive or otherwise unordered outward actions; #800 explicitly left this question open.

The design should distinguish releasing a terminal from removing the worktree, state what to do if no cleanup yes is given, and bound the reclaimable check to the project's Run and the coordinator's own project rows. Deliberate retention needs a reason and a defined check outcome, rather than a false claim that every retained row disappeared.

### Low: planning documents are no longer the whole current policy

`docs/designs/issue-closeout-coordinator-route.md` still describes its historical baseline and says nothing is implemented, even though its route was delivered by #1012. The later coordinator protocol `refs/closeout.md` is explicitly scaffolding and describes hand-back needing re-approval, while the contract's specific Not-done duty records a narrow exception. Do not use those historical/placeholder sentences to undo the existing route. Reconcile any text touched by the remaining settlement rule with the current authoritative contract; the wider coordinator wave implementation remains outside this issue's narrow remainder.

#1165 also records standing order O5: for the owner's own pull requests only, the coordinator may merge and close out under its stated CI/review conditions. The original issue's blanket ban on every coordinator merge is therefore stale. Full Submit itself still grants no merge, and this remaining work grants none.

## Recommendations

1. Resolve the inherited release-permission choice during design, without treating issue text or this analysis as consent.
2. Extend the existing Post-merge finish duty with one terminal-settlement step and persistent run-note outcome. Reuse its issue/Dispatch identity and Run rule; do not add terminal control to closeout, a new watcher, or a new general lifecycle engine.
3. Keep the step after a definite done outcome, never on `left_open`, a pending hand-back, partial/escalated or stopped closeout. Define repeat behavior and failure reporting before implementing it.
4. Preserve closeout's terminal boundary: `src/superclaude/commands/closeout.md` forbids release, stop, abandon and worker messages; design D15 likewise keeps Dispatch settlement outside the skill.

## Verification plan

Extend the existing contract rule tests and their phrase-deletion/mutation pattern. Cover: done plus release; deliberate retain with reason; project-and-Run scoping; no remaining reclaimable row except an explicitly accounted retained result; unresolved/no permission performs no release; not-done/pending hand-back never releases; repeated wake does not settle twice; failed worker lookup/release is reported, not silently passed; stop/abandon are never fallbacks. Retain the existing merge-token, worktree confirmation and hand-back tests.

Suggested test scope: `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py` if its reference changes, and the existing `tests/commands/test_worktrees_command.py` regression checks. Sync/verification must be performed by the implementation session, not by this read-only review. A finished fixture or authorized live Run should demonstrate the final accounting, but static phrase checks alone are not live proof.

## Metrics and limits

Eight scout PRs checked individually, including their changed-file inventories; the scout's broader PR search is capped at 200 and is not exhaustive. No measured performance bottleneck, new security vulnerability or data migration requirement was found in this narrow pass. Runtime behavior, actual scheduled automation enablement, installed Orca subcommand options and live reclaimable rows are Not known yet. No tests, source edits, sync/build, closeout, terminal action, GitHub write or worktree removal ran. Assumption for sizing: the remainder is contract/design wording and regression tests in one coordinator lifecycle area, using existing Orca operations; a new executable subsystem would require re-estimation.
