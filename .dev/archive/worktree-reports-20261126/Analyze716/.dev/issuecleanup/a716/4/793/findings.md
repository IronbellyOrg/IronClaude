# Findings for #793 (C12): Playbook for unsticking a worker and answering its questions

Checked against master `f2894fc44` (origin/master, 2026-11-24). Evidence run: `/sc:analyze src/superclaude/cli/issue_pipeline --focus architecture --depth quick` (`.dev/issuecleanup/a716/4/analyze/analyze-report.md`). Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`.

## Relevancy

The content already exists on master as contract text; only the skill file is missing.

- `src/superclaude/core/WORKER-CONTRACT.md:117-130` holds the state table S0 to S11 with a response per state; `:149-156` the ladder L0 to L5 with caps; `:162-166` the nudge text; `:141-145` the typed copy; `:183-193` "Never on silence". S4 says "never answer the prompt" (`:123`). A grep of the file for "approve" finds only plan approval (WC-17, `:59`, and the issue-pipeline duties, `:300`), no permission-prompt approval.
- `tests/skills/test_worker_contract.py:~200-235` pins the liveness text, including the S9, S10 and S11 rows.
- Not built: the coordinator skill and its `refs/` (no `sc-coordinator-protocol`; `ls src/superclaude/skills`). SPEC.md:178 lists the skill NOT BUILT.
- Real open need inside the item: the restart rule is written two ways. `WORKER-CONTRACT.md:155` and `:158` allow a restart on Orca's stall proof within a budget; `:303` says "Never: ... relaunch a dead worker by itself (WC-6 and the person decide)". Clay raised this on #716 (comment of 2026-11-24).
- The playbook text of Clay's spec (FR-23 of his design) is not on master (SPEC.md Appendix B); UNVERIFIED which entries approve prompts.

## Value

- Gives the coordinator skill one entry point for "worker stuck" and "worker asks", with a test that no row approves a permission prompt or interrupts a worker.
- Depends on it: nothing in the build order; C10 (#791) and C25 (#806) share its template test.
- Without it: the coordinator follows the contract tables directly, which are complete; what stays worse is the unresolved restart wording, which is the part with real value and is also tracked at #774.

## Contradictions

- Restart rule: `WORKER-CONTRACT.md:155, 158` versus `:303`. The playbook cannot state one rule until the owner picks it; Clay's suggestion (restart with a small budget) would change `:303`. WC-6 also requires a new Task and, for a live attempt, the person's directed cancellation (`:81`).
- The item's state names "stalled, errored" do not match the contract: "stalled" is never a state, only Orca's stall proofs authorize L4 (`WORKER-CONTRACT.md:158`, `:46`). A row named "stalled" that maps to restart would contradict WC-10.
- "Typed copy" is allowed only to a positively idle prompt (`WORKER-CONTRACT.md:136-138`); the playbook must repeat that condition.
- Approval rows must be absent: D15 VERDICT.md:98, SPEC.md:242 (FR-40), DECISIONS.md:603. The item already says so; no conflict.
- S14-F14 (record the named state in the issue's entry) depends on the report entry (C14, #795), which the #716 closing review parks until #720.
- Copying the S0-S11 table into a second file would create two sources for one rule; the test should check that each row points at the contract section.

## Conflicts with other open issues

(checked `gh issue list --state open`)

- #782 (C1, skill layout, file-table test): blocked by; the refs folder and its table come from C1.
- #774 (docs refresh, one contradiction in the worker contract): overlap; the restart-rule contradiction is the same one.
- #791 (C10, check-in template) and #806 (C25, template tests): overlap; S07-F4 asks for the same template and test.
- #795 (C14, report entry): blocks the named-state recording of S14-F14.
- #725 (ask the peer coordinator read-only before a human): overlap; the playbook's "when to escalate" must include that step.
- #794 (C13, Orca decision gates) and #771 (closeout and "not done" result): related; escalation destinations.
- #757 (sweep outside the session) and #766 (read workers show Could not Determine; body not read, UNVERIFIED): related; they change how states are detected.

## Recommended priority

P3: the states, ladder and no-approval rule already stand in the contract and its test; the one urgent piece, the restart wording, belongs to #774.

## Recommended complexity and size

simple, S: one refs file that points at the contract rows, plus a test that every S0-S11 state has a row and none approves or interrupts, after the owner settles the restart rule.

## Suggested action

keep open with changes: (1) make the playbook a thin ref that points at `WORKER-CONTRACT.md` rows, not a copy; (2) settle the restart rule at #774 first and state it once; (3) use the contract's state names, not "stalled"; (4) drop S07-F4 (duplicate of #791 and #806) and defer S14-F14's entry recording to C14; (5) add the peer-coordinator-first step from #725 to the escalation rule.
