<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (variant-2-original.md, fix-2: a shared read-only publish gate) -->
<!-- Merge date: 2026-12-03T15:20:21Z -->

# Fix proposal for issue 1147: stop worker sessions from publishing plan packages whose review failed

<!-- Source: Base (original, modified) — title kept from Variant 2 in substance; widened to name both the gate and the route rule per refactor-plan Overview -->

## Status of this proposal

<!-- Source: Base (original, modified) — new section; carries the refactor-plan Overview (debate status) and the honest limit; Variant 2 "Risks" sentence on "stops inadvertent publication" per Change 4 and Base weaknesses table -->

- The debate that produced this text did not converge. It reached agreement on 11 of 21 points (52%) at depth quick. Ten points stayed open: S-002, C-001, C-004, C-005, C-008, C-009, X-002, X-003, A-003 and A-004. Where a change below rests on an open point, the text says so.
- Honest limit. The gate reads a contract file that the worker itself writes (`mark --review-fail`). It stops inadvertent publication. It does not stop a determined agent. The five steps in the change set below are all run by the agent. Only the optional pre-push hook would run outside the agent, and that hook is open decision 6c.
- Overall risk: medium. The parser and the route rule can be tested by script. The text steps and the Wave 0 check depend on an agent running them.

## Problem

<!-- Source: Base (original) — Variant 2 "Problem statement" -->

Worker sessions committed, pushed and opened pull requests 1129, 1132 and 1137 for plan packages whose `return-contract.yaml` says `review_verdict: FAIL`. Nothing on the publish path reads that contract. The launch-prompt submit block, the Full Submit grant, `/sc:pr-submit` and the push hook never look at `review_verdict` or `open_blockers`. Both workers ran `git push` before `/sc:pr-submit`. Two of the three pushes were driven by coordinator-relayed orders that had no stop condition. One was driven by the launch-prompt submit block. The workers knew the verdict, but nothing told them that FAIL means stop.

<!-- Source: Variant 1 (variant-1-original.md), "Problem statement" — merged per Change #3 (supporting evidence only) -->

The transcripts show the same thing from the workers' side. Worker 881 wrote "review FAIL" before committing, and worker 706 put "review verdict FAIL" in its PR title. Both treated the `/sc:implement` refusal as the only consequence of FAIL. When a relayed order did say "if the re-review fails, stop and report", the worker stopped and pushed nothing (706 transcript L6695 and L7116).

<!-- Source: Base (original) — Variant 2 "Documented constraints" re-frame paragraph -->

This is a gap in the documents, not a bug in the documented route. The documented behaviour matches what happened. No MUST or NEVER clause in the searched files forbids publishing a FAIL plan, and none says what a worker does after an `escalate`. Two consequences follow. Any fix must change the condition on the Full Submit grant, not only the launch prompt. And `remediation.md:84` says "report to the user", but a launched worker has no user to stop for.

## The change set, in rollout order

<!-- Source: Variant 1 (variant-1-original.md), "Proposed change" — sequencing per Change #7 (clamp lands as its own commit and test group); structure from Base -->

The work lands in one pull request as three commits, in this order. Putting the route rule last lets the owner revert it without touching the gate if the cap decision is slow. The text amendments for the route rule (step 3 below) must be in the same pull request as the route rule.

1. Commit 1: the gate script and its tests (step 1 below).
2. Commit 2: the call sites and text layers (steps 2, 3, 4 and 7 below).
3. Commit 3: the route rule, the regeneration counter and the three amended sentences (steps 5 and 6 below).

The numbered steps below are described in the order of the commits.

### Step 1. The read-only gate script

<!-- Source: Base (original, modified) — Variant 2 "Proposed change" steps 1 to 4, expanded per Change #4 (quality-engineer card, cases A1 to A22) -->

Add a new subcommand, `remediate.py gate --root <checkout> [--base <ref>]`, in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. It is read-only and uses only the standard library. It is the one parser used by every caller. The rules are all required and the gate fails closed:

1. Read only `<root>/.dev/tasks/{to-do,done}/<id>/return-contract.yaml`, one level deep. Never read `artifacts/`: nested reflect contracts there carry `review_verdict: FAIL` with `open_blockers: [F1]`.
2. Check only the ids the branch touches (a diff against the base plus working-tree changes). Skip an id whose directory no longer exists; a repair that archives the FAIL predecessor shows the path as deleted.
3. Read top-level keys only, reusing the `_key_idx` rule (`^key:(\s|$)`). An indented `  review_verdict: FAIL` inside a nested map is ignored.
4. Refuse when `review_verdict` is anything other than an absent key or exactly `PASS`, after stripping quotes, comments and case (so `FAIL`, `fail`, `"FAIL" # note` and `PARTIAL` are refused). Refuse when `open_blockers` has any element: inline `[a]` or `["a"]`, or a `- ` block list under a bare `open_blockers:`. FAIL with an empty list, and blockers without FAIL, are both refused.
5. Refuse on a duplicated key, a missing contract on a touched live package, a scalar `open_blockers` other than `[]`, `null` or `~`, and a symlinked contract.
6. Never read `finding_counts`. It is stale in archived contracts: package 121217 stores blocking 4 beside six open ids.
7. Print JSON. Exit 1 with `E-PLAN-REVIEW-FAIL` or `E-PLAN-CONTRACT`. These codes are distinct from `E-MANAGED-REVIEW-FAIL`.

The refusal must name the package and the key. Tests go in `tests/skills/test_plan_gate.py`; see the test plan.

Risk: medium. A fail-closed parser can block a push on an odd contract shape. Mitigation: the refusal names the package and key so the cause is fixable. Likelihood: medium. Rollback: remove the subcommand and its call sites together; the call sites must not outlive the script.

### Step 2. The submit-block step before the commit

<!-- Source: Base (original, modified) — Variant 2 call site (a), plus Variant 1 pattern-fit point (write it in the shape of steps 1 and 2), per Change #5a -->

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, block `submit` (lines 44-54 today; steps 1 and 2 already say "stop and report" and "do not commit or push"), insert a new step between step 2 and the commit (step 4). It runs `remediate.py gate --root .` and, on a refusal, applies the stop definition in step 4 below: no commit and no push. Write it in the same shape as steps 1 and 2. Renumber the later steps and the tests that pin them. A template change alters the rendered prompt, so check for a template digest or pin test before editing.

### Step 3. The `/sc:pr-submit` Wave 0 check

<!-- Source: Base (original, modified) — Variant 2 call site (b), qualified per Change #5b and the Base weaknesses table (Wave 0 may be prose-executed; ordering after an earlier push) -->

In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (Wave 0, lines 282 and 298) and `src/superclaude/pr_submit/fsm.py`, add a `plan_gate_ok` helper that fails closed (a refusal or malformed JSON is not ok). Place it beside `pr_head_ok` (`fsm.py:620`) and run it before `gh pr create`.

Verify before implementing: Wave 0 is written as shell prose that the agent runs (`SKILL.md:298`). If the `fsm.py` helpers are only described there, Wave 0 is run by the agent and the agent can skip it. In that case do not call the check deterministic in the final text. Say plainly that Wave 0 comes after any earlier `git push`: in the 881 run the push (L1543) came before the `/sc:pr-submit` call (L1570). The step 2 check and the step 4 grant condition cover the bare push. Wave 0 covers the pull-request step.

### Step 4. The stop definition and the Full Submit grant condition

<!-- Source: Variant 1 (variant-1-original.md), "Proposed change" paragraph 1 — merged per Change #3 (C-006, X-004, U-001; won by V1 at confidence 95); grant condition from Base call site (c), per Change #5c -->

One definition of "stop", used by reference in `remediation.md` (the `escalate` rule at `:84` and the mark rule at `:91`), in the submit-block step (step 2 above) and in the grant. When the gate refuses, or `route` ends blocked at the cap, the worker does not commit, push or run `/sc:pr-submit`. It writes `.dev/issues/<N>/result.md` with outcome `partial`, ends its final message with a `DECISION NEEDED:` line naming the blocker ids, and stops. `partial` and `blocked` are both valid outcomes (`launch-prompt.md:88`).

<!-- Source: Base (original, modified) — reconciles Variant 2's `blocked` outcome with Variant 1's `partial` per Change #3 (X-004) -->

Reconciliation with the base. The base said the outcome is `blocked` but not how the block is reported. This proposal uses `partial` for `result.md`, which matches the surgical-remediation design decision D2 ("under `--unattended` an escalation ends `partial`", from the doc-context evidence). `blocked` stays as the name of the run state and of the gate's refusal, not as the `result.md` outcome. The coordinator must not read `partial` as success; today it reads it as "not succeeded" (`launch-prompt.md:88`).

<!-- Source: Base (original, modified) — format constraint found during merge planning, Change #3 -->

Format constraint. `launch-prompt.md:80-84` says the final `result.md` has "exactly these three lines and nothing else" (`outcome`, `artifacts`, `pull_request`). So `result.md` cannot carry the blocker ids as extra lines. The blocker ids go in the `DECISION NEEDED:` line of the final message and in the gate's JSON. The gate JSON is saved under `.dev/issues/<N>/` and listed on the `artifacts:` line, which already carries saved gate output at step 2 of the submit block.

Grant condition, in `src/superclaude/core/WORKER-CONTRACT.md` at line 23 (the governed work agent definition), line 42 (the WC-9 exception for the governed agent at `full-submit`) and line 301 (the Full Submit go): the go does not cover a plan whose gate refuses. The go is conditioned on the gate passing at commit time, and it ends when the head moves, as it does today. The sentences "no brief can turn it on" (WC-9) and "A worker or the coordinator never types the run line" (`:301`) stay intact, unless open decision 6b chooses an amendment.

Risk: low for the stop definition (rollback: restore the old `remediation.md` sentence). The grant condition shares the risk of the call sites in the Risks table (rows for steps 2, 3, 4 and 7).

### Step 5. The route rule in `route()`, with its bound

<!-- Source: Base (original, modified) — Variant 2 "Route rule in remediate.py route()", restructured per Change #1 (C-003, U-004; V1 conceded in debate); landed as its own commit per Change #7 (Variant 1 sub-question (b)) -->

The rule is in `route()` in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (currently lines 62-83). The order inside `route()` becomes:

1. If `blocking > 6`: return `regenerate` while the regeneration counter is below the cap. At the cap, return `escalate` (an existing route value, no new value) so the caller runs `mark --review-fail` and the package ends FAIL. This check sits ahead of the forced override (lines 73-74 today) and ahead of the `regenerated_already` downgrade (lines 81-82 today).
2. Otherwise the existing logic is unchanged: forced, then the rows, then the `regenerated_already` downgrade.

The reason: the issue text requires more than six blockers to regenerate "even after an earlier regeneration". Both advocates agreed the check goes first and needs a bound that survives `place`. Variant 1 conceded that a clamp with no bound can loop (C-003, won by Variant 2, confidence 85). The quality-engineer card's alternative, keeping `regenerated_already` ahead of the clamp, contradicts the issue text and is not taken.

Counter carry-forward. The counter is stored in the package `return-contract.yaml` (a key such as `regenerations`; the exact name is for the implementer). `mark` and `place` both copy it forward. Today `place` writes only `contract_version`, `supersedes`, `remediation_route` and `finding_counts` (`remediate.py:683`, from the quality-engineer card), so without a change a surgical placement would reset the counter. A missing key counts as 0. `route` takes the current count as an argument, read by the caller from the previous package.

Why a cross-run counter. The once-per-run flag resets each run. The 881 chain called `regenerate` three times across separate runs (tier1-observation.md L1210, L2707 and L3138) before the `escalate` at L3388 (A-005).

End state at the cap. The run ends blocked: `route` returns `escalate`, `mark` writes FAIL with the open blocker ids, the gate then refuses to publish, and the worker stops under the stop definition (step 4) and publishes nothing. The cap value is open decision 6a.

Interaction with a forced route. A forced `surgical` over six blockers (the owner's "fix on a copy" order, 706 L6740) is now overridden by the clamp. Whether an explicit owner order may override the clamp is part of open decision 6b. `route` currently prints `forced: true` for a forced route. When the clamp decides, the printed route is not the forced one, so print `forced: false` and say so in `remediation.md:31`.

Risk: medium. It changes pinned behaviour only above six blockers; all pinned cases at `tests/skills/test_workflow_remediation.py:31-42` are five or lower (quality-engineer card). The cap is an owner number. Likelihood of a wrong cap: medium, mitigated by making the cap an explicit owner decision. A counter that `place` fails to carry would reset: mitigated by the carry-forward tests. Rollback: revert the `route()` hunk and the counter keys; they are additive contract fields.

### Step 6. Amend the three existing sentences in the same pull request

<!-- Source: Base (original, modified) — Change #2 (both advocates agreed they must be amended, not kept; X-002) -->

The route rule contradicts three sentences that both variants had listed as constraints to keep. Leaving them as written would leave the documents false. They are amended in the same change, in `src/superclaude/` only:

- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:84` ("a regenerate runs at most once per run ... A second `regenerate` result is `escalate`") becomes: once per run, except that more than six blockers always route to `regenerate` until the regeneration counter reaches the cap; at the cap the run ends blocked, publishes nothing, and the worker stops under the stop definition (step 4). Keep the report-to-the-user wording for a session that has a user, and add what a worker with no user does.
- `remediation.md:31` ("`--forced` overrides the rows ... a forced `regenerate` with `--regenerated-already` still gives `escalate`"): add that more than six blockers override a forced route, and that the printed `forced` flag is `false` when the clamp decided.
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md:101` ("`--remediate surgical|regenerate` forces a route, which `route` prints as forced and no contract field stores"): add that the clamp overrides it, and note that the contract now stores the regeneration counter. "No contract field stores" stays true of the forced flag only.

After editing, run `make sync-dev` and `make verify-sync`. Never stage `.claude/` mirrors. Before editing, grep `tests/` for these sentences; a test that pins the old wording must be updated.

Risk: low (text only). Rollback: restore the sentences with the revert of step 5.

### Step 7. The coordinator's order wording

<!-- Source: Base (original, modified) — Variant 2 call site (d) and Variant 1 "add the matching line to the coordinator's order wording", per Change #5d; A-003 unresolved -->

Add "if the plan review fails, stop and report" to the coordinator's relayed-order wording. No evidence card observed where that template lives (A-003, unresolved: Variant 1 accepted, Variant 2 qualified). Locate it first (coordinator duties in `WORKER-CONTRACT.md`) before editing. Treat this as a bonus layer, not the sole protection: the 706 order carried such a line and the worker obeyed it (L6695 and L7116), but the 881 and 1137 orders carried none. This step belongs in commit 2.

Why the layers are not alternatives. Relayed orders (881 L1828, 706 L2896) skip the submit block, so only the Wave 0 check and the grant text reach them. Pull request 1129 came from the submit block, so a step before the commit is needed too. The two kinds of fix work together.

## Keeping the owner's "publish a FAIL plan" flow reachable

<!-- Source: Variant 1 (variant-1-original.md), owner exception, and Base owner exception — Change #6 (U-006, C-004; unresolved) -->

There is no `--allow` flag and no free-text order that turns the gate off. Variant 1's "an order that says in its own words to publish a failed plan" is not adopted. An order that says "open a PR" can be read as opt-in (the 881 order at L1828, X-003), and the 881 worker has typed its own forced route before (L1884). An agent-typable flag would defeat the gate and conflict with `WORKER-CONTRACT.md:301`.

The exception is honoured only through open decision 6b. Until the owner chooses, the first release ships with the person's own session as the path: the person types the run line, as `WORKER-CONTRACT.md:301` already says, and the gate refuses everywhere else. Risk: high until 6b is decided. The owner's own flow (881: the owner merged 1129 and then ordered a revision) is otherwise blocked, or goes through a plain `gh pr create` with no review monitor.

## Known hole: a freshly placed plan with no verdict passes

<!-- Source: Base (original, modified) — Change #8 (shared assumption A-002, promoted; resolved "qualify" at confidence 90) -->

Absence passes the gate. `place` writes a fresh contract with no `review_verdict` until Wave 5 merges one in (`remediate.py:683`), and `mark` creates a minimal contract when none exists. A freshly placed, never-reviewed plan therefore passes (case A22). No variant closes this.

In this change the gate JSON lists such ids under `unreviewed`, and the submit-block step and Wave 0 print them. The gate does not refuse on absence in this change, because a never-reviewed package is valid for stages that do not review, and refusing would block every such push.

Closing option, deferred: have `place` write a pending value that the gate refuses (any value other than absent or exactly `PASS` is already refused, case A11), and have the review step write `PASS`. That changes the `place` and `mark` contract and must not touch the `/sc:implement` refusal (`managed-workspace.md:10`, which refuses only `FAIL`). Record it as a follow-up. It needs the owner's decision if it is to ship. Risk: medium (documented residual risk, not fixed).

## Open owner decisions

<!-- Source: Base (original, modified) — refactor-plan "Open owner decisions" 6a to 6d; evidence from tier1-observation.md, architect and quality-engineer cards as cited in the plan -->

None of these is decided here.

**6a. The cap value for the regeneration counter, and where it is stored.**
- Evidence: the 881 chain regenerated three times across runs before it escalated (L1210, L2707, L3138, then `escalate` at L3388). The quality-engineer card argued a cap of 3 is not reached by that chain and is speculative unless the owner wants loop protection. The issue's "even after an earlier regeneration" makes some cap necessary.
- Options: a small cap such as 3 (loop protection, but the 881 chain would not have been stopped by it); a higher cap; the owner names the number.
- Recommendation: the owner names the number. The proposal ships with the counter stored in the package contract and the cap as a single named value that is easy to change. No number is recommended here, because the evidence does not pick one.

**6b. How the owner's explicit exception is honoured, given `WORKER-CONTRACT.md:301` ("A worker or the coordinator never types the run line").**
- Option (i): the person's own session types the run line, and the gate refuses everywhere else (Variant 2; ships first).
- Option (ii): a head-bound approval record written by a new coordinator-only verb (architect card: `issue-pipeline publish-ok <issue>`, bound to the head commit and the package ids, ending when the head moves, with a `launch-level-guard.sh` tamper pattern and a version bump). This needs an amendment to line 301, because the coordinator would write the record.
- Sub-question: may an explicit owner order such as "fix on a copy" (a forced `surgical`, 706 L6740) override the more-than-six clamp?
- Recommendation: option (i) for the first release, as in the plan. It needs no contract amendment and no new verb. Revisit option (ii) if the owner finds the person-types-it path too slow. Not verified here: the details of option (ii) come from the architect card.

**6c. Whether the pre-push hook joins a later release.**
- It is the only layer outside the agent's control. The Variant 1 advocate's point that the gate is agent-run was not answered by Variant 2.
- Against the first release (architect card): the hook runs `bash -p` with a cleared environment and never calls git, so it cannot read plan state under its own invariants (`launch-level-pre-push.sh:9-11, 17, 188-199`). A Monitor or `setsid` push reads `ordinary` (LIM-1, LIM-2). Any byte change to the hook template makes every claimed repository read `conflict` until a person re-claims (LIM-17). The architect card's own falsifier: if the owner cares about the pushed branch and not the PR, only the hook closes it.
- Unverified here: those hook facts come from the architect card and were not re-checked.
- Options: leave the hook out of the first release; or add it later at the re-claim cost.
- Recommendation: leave it out of the first release, as in the plan, and decide after the gate has run in practice.

**6d. Whether the verdict must be bound to a digest of the reviewed plan text.**
- The brief says issue 706 edited the plan after its review. Today a contract that says reviewed or FAIL proves nothing about the text now in the package. A digest in the contract, re-checked at gate time, would close that and would also bear on the known hole above. It adds a writer step (`mark`) and a failure mode (any later edit invalidates the verdict).
- Unverified: not evidenced by the transcripts read. The 706 edit-after-review is taken from the brief.
- Options: no digest in this release; or add a digest.
- Recommendation: no digest in this release. Record it with the deferred closing option for the known hole and decide the two together.

## Risks

<!-- Source: Base (original, modified) — Variant 2 "Risks", with a mitigation and likelihood added per the Base weaknesses table (Risk Coverage) and the plan's Risk Summary -->

| Step | Risk | Likelihood | Impact if it happens | Mitigation or rollback |
|------|------|-----------|----------------------|------------------------|
| 1 | A fail-closed parser blocks a push on an odd contract shape; or a false pass on a shape not in the matrix | Medium | A blocked push, or a published FAIL plan | The refusal names package and key; the 22-case matrix. Remove the subcommand and its call sites together. |
| 2, 3, 4, 7 | The sites drift apart; the agent skips Wave 0; prompt pin tests break | Medium | A layer silently missing | Pin tests on the rendered prompt; verify the `fsm.py` call path before calling Wave 0 deterministic. Remove the step and the helper; the script alone is harmless. |
| 4 | The coordinator reads `partial` as success | Low | A failed plan treated as done | `launch-prompt.md:88` already reads it as "not succeeded". Restore the old sentence. |
| 5 | Wrong cap value; counter resets if `place` misses the key | Medium | Looping regeneration, or an early block | The cap is an owner decision; carry-forward tests. Revert the `route()` hunk and counter keys. |
| 6 | The amended text and the code disagree | Low | Documents contradict the code | Same pull request as step 5; revert together. |
| Owner exception | The owner's flow is blocked or goes around the review monitor | High until 6b is decided | The owner cannot publish a FAIL plan from a worker | The person's own session is the stated path. |
| Known hole | A never-reviewed plan publishes | Medium | A plan published with no verdict | The gate lists it under `unreviewed`. The closing option is deferred. No further mitigation in this change. |
| All steps | The gate trusts a worker-written contract | Medium | A determined agent publishes anyway | No mitigation in the first release. Stated plainly in the text; see open decision 6c. |

## Test plan

<!-- Source: Base (original, modified) — Variant 2 "Test plan", expanded per Change #4 (quality-engineer card matrix A1 to A22; route tests adjusted for Change #1); Variant 1 note on live-run limit -->

**Gate matrix.** `tests/skills/test_plan_gate.py` (new). The full 22-case matrix (cases A1 to A22) is defined in the quality-engineer card; this proposal adopts it by reference. It runs in a temporary git repo with contracts written as text. The cases cover: FAIL with and without blockers; block and inline lists; stale counts; nested contracts; duplicated keys; a passing replacement with archived FAIL predecessors; an untouched FAIL package; a deleted path; `done/`; and a symlink. One case (A22, a freshly placed contract with no verdict) must pass and the JSON must record `unreviewed`.

**Route tests.** `tests/skills/test_workflow_remediation.py`, adjusted for the route rule above (these replace the quality-engineer card's file B where they differ):
- `(7,0,0)` and `(10,0,0)` give `regenerate`.
- `(7,0,0)` with `forced=surgical` or `forced=none` gives `regenerate`.
- `(7,0,0)` with `regenerated_already=True` and the counter below the cap gives `regenerate`. The quality-engineer card expected `escalate` here; that is the ordering this proposal does not take.
- At the cap it gives `escalate`.
- `(6,0,0)` and the pinned cases at lines 31-42 are unchanged.
- `place` and `mark` carry the counter; a missing key counts as 0.
- The command-line call `route --blocking 8 --forced surgical` prints `regenerate`.

**Prompt-rendering tests.** `tests/skills/test_issue_orca_worktree.py`: the full submit prompt has the gate step before `git commit`; the worktree-level prompt is unchanged.

**Wave 0 helper tests.** `tests/pr_submit/test_pre_pr_checks.py`: `plan_gate_ok` refuses refused and malformed JSON and accepts ok.

**Falsification run (from the quality-engineer card).** Run the gate on the 706 checkout's `.dev/tasks`. Expect exactly one refusal (the to-do package `TASK-WF-regenerateSource-20261203-121217`) and none from the `artifacts/reflect-pre*` contracts.

**Limit.** Whether a worker obeys the new text steps needs a live run; no script test proves it (Variant 1).

## Documented constraints: kept and amended

<!-- Source: Base (original, modified) — Variant 2 "Documented constraints to honor", changed per refactor-plan "Documented constraints that must stay" and Change #2 -->

Kept as written:
- `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:10`: a contract with `review_verdict: FAIL` is refused by `/sc:implement` before any write, STOP `E-MANAGED-REVIEW-FAIL`. Do not edit it. The gate adds a separate refusal at publish time with different codes.
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md:95`: "findings never change the workflow `status`". The gate and the counter never write `status`.
- `src/superclaude/core/WORKER-CONTRACT.md:42` (WC-9): outward defaults are off under `--unattended` and "no brief can turn it on", except the governed agent at `full-submit`. The grant condition narrows that exception; it does not widen it.
- `src/superclaude/core/WORKER-CONTRACT.md:301`: the Full Submit go is given before the commits exist and ends when the head moves; "A worker or the coordinator never types the run line". Kept unless decision 6b chooses an amendment. The grant condition (step 4) is added on top of it.

Amended in the same change (step 6), not kept as written:
- `remediation.md:84` and `remediation.md:31`: both contradict the route rule. The once-per-run behaviour stays for six or fewer blockers.
- `SKILL.md:101`: amended to say the clamp overrides a forced route and the contract now stores the regeneration counter.

Repo rules that apply to the whole change: edit `src/superclaude/` only, then run `make sync-dev` and `make verify-sync`; never stage `.claude/` contents; use no `src/superclaude/...` paths inside installed primitives (use `~/.claude/skills/...` paths there); stage `.dev/tasks`.

## Not done in this proposal

<!-- Source: Base (original, modified) — refactor-plan "Changes NOT Being Made" -->

- A rule with no script as the only layer (Variant 1, C-001). Unresolved in the matrix (50). Nested reflect contracts and stale `finding_counts` make "carries FAIL" ambiguous for an agent, and Variant 1 admits a behaviour test needs a live run. Variant 1's text survives as a layer (steps 2, 4 and 7).
- A route clamp with no counter (Variant 1, C-003): the flag resets across runs, so it can loop.
- An order "in its own words" that disables the stop (Variant 1, C-004): see the owner exception section.
- No `/sc:pr-submit` change (Variant 1, C-005): Wave 0 is the one place relayed orders converge. Variant 1's timing point is accepted as a limit and recorded in step 3.
- The quality-engineer card's ordering (keep `regenerated_already` ahead of the clamp) and its "no cap yet": rejected together; a clamp ahead of "already" without a bound can loop.
- The pre-push hook in the first release (decision 6c).
- An `--allow` flag on the gate.
- Refusing on the absence of a verdict (known hole; deferred).
