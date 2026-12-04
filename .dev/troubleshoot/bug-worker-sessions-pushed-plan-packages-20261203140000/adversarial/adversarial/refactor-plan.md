# Refactoring Plan: Merge into Base (Variant 2, shared read-only publish gate)

## Overview
- Base: Variant 2 (variant-2-original.md, fix-2)
- Incorporating strengths from: Variant 1 (variant-1-original.md, fix-1)
- Planned changes: 8 (the seven required items, with the V1 stop definition as Change 3, plus one V1 sequencing change)
- Risk level: Medium overall (the parser and the route clamp are testable; the text layers and Wave 0 depend on an agent running them)
- Debate status: NOT_CONVERGED at depth quick (11 of 21 points, 52%); ten points unresolved (S-002, C-001, C-004, C-005, C-008, C-009, X-002, X-003, A-003, A-004). Where a change rests on an unresolved point it says so.
- Honest limit that stays in the merged text: the gate reads a contract the worker writes (`mark --review-fail`). It stops inadvertent publication, not a determined agent. Layers 1 to 5 below are all executed by the agent; only the optional L2 pre-push hook runs outside it (open decision 6c).

## Planned Changes

### Change 1: The more-than-six rule goes first, bounded by a regeneration counter (from Variant 2, C-003, U-004; V1 conceded in debate)
- **Source**: Variant 2, "Route rule in `remediate.py` `route()`"; V1 advocate sub-question (a) (clamp first).
- **Target**: Base, route rule paragraph, restructured into the following order inside `route()` (`src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, currently lines 62-83):
  1. If `blocking > 6`: return `regenerate` while the regeneration counter is below the cap; at the cap return `escalate` (existing route value, no new value) so the caller runs `mark --review-fail` and the package ends FAIL. This sits ahead of the forced override (line 73-74 today) and ahead of the `regenerated_already` downgrade (lines 81-82 today).
  2. Otherwise the existing logic (forced, then rows, then the `regenerated_already` downgrade) is unchanged.
- **Counter carry-forward**: the counter is stored in the package `return-contract.yaml` (key name for the implementer, for example `regenerations`). `mark` and `place` both copy it forward; `place` today writes only `contract_version`, `supersedes`, `remediation_route` and `finding_counts` (`remediate.py:683`, from the quality-engineer card), so without a change a surgical placement would reset it. A missing key counts as 0. `route` takes the current count as an argument, read by the caller from the previous package.
- **Cap and end state**: cap value is OPEN OWNER DECISION 6a. At the cap the run ends blocked: `route` returns `escalate`, `mark` writes FAIL with the open blocker ids, the gate then refuses to publish, and the worker stops under Change 3 and publishes nothing. Data point for the owner: the 881 chain called `regenerate` three times across separate runs (tier1-observation.md L1210, L2707, L3138) before the `escalate` at L3388; the once-per-run flag resets each run, which is why a cross-run counter is needed (A-005).
- **Rationale**: the issue text requires more than six blockers to regenerate "even after an earlier regeneration"; both advocates agreed the clamp goes first and needs a bound that survives `place` (debate, agreed substance 4); V1 conceded no loop bound (C-003 won by V2, confidence 85). The quality-engineer card's alternative (keep `regenerated_already` ahead of the clamp) contradicts the issue text and is not taken (see "Changes NOT being made").
- **Interaction to decide in the change**: a forced `surgical` over six blockers (the owner's "fix on a copy" order, 706 L6740) is now overridden by the clamp. Whether an explicit owner order may override the clamp is part of open decision 6b. `route` currently prints `forced: true` for a forced route; when the clamp decides, the printed route is not the forced one, so print `forced: false` and say so in `remediation.md:31`.
- **Risk**: Medium. Changes pinned behaviour only above six (all pinned cases at `tests/skills/test_workflow_remediation.py:31-42` are five or lower, per the quality-engineer card); the new cap is an owner number. Rollback: revert the `route()` hunk and the counter keys; they are additive contract fields.

### Change 2: Amend `remediation.md:84`, `remediation.md:31` and `SKILL.md:101` in the same change (from both advocates, debate agreed substance 4; X-002)
- **Source**: V2 advocate sub-question (a); V1 advocate sub-question (a) ("must be amended, not kept").
- **Target**: three existing sentences, verified this turn:
  - `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:84` ("a regenerate runs at most once per run ... A second `regenerate` result is `escalate`"): becomes "once per run, except that more than six blockers always route to `regenerate` until the regeneration counter reaches the cap; at the cap the run ends blocked, publishes nothing, and the worker stops under the stop definition (Change 3)". Keep the report-to-the-user wording for a session that has a user, and add what a worker with no user does.
  - `remediation.md:31` ("`--forced` overrides the rows ... a forced `regenerate` with `--regenerated-already` still gives `escalate`"): add that more than six blockers override a forced route and that the printed `forced` flag is `false` when the clamp decided.
  - `src/superclaude/skills/sc-workflow-protocol/SKILL.md:101` ("`--remediate surgical|regenerate` forces a route, which `route` prints as forced and no contract field stores"): add that the clamp overrides it; note the contract now stores the regeneration counter (so "no contract field stores" is true of the forced flag only).
- **Integration approach**: edit in `src/superclaude/` only, then `make sync-dev` and `make verify-sync`; never stage `.claude/` mirrors.
- **Rationale**: both variants list `:84` and `:31` as constraints to honor while the clamp contradicts them (X-002, unresolved in the matrix but both advocates said amend). Leaving the lines false is the contradiction that cost both variants a Correctness point.
- **Risk**: Low. Text only. A test that pins the old wording (if any) must be found with a grep of `tests/` for these sentences before editing.

### Change 3: Adopt V1's stop definition (from Variant 1, C-006, X-004, U-001; won by V1 at confidence 95)
- **Source**: Variant 1, "Proposed change" paragraph 1.
- **Target**: `remediation.md` (the `escalate` rule at `:84` and the mark rule at `:91`), the launch-prompt gate step (Change 5a) and the Full Submit grant (Change 5c). One definition, used by reference.
- **Definition**: when the gate refuses, or `route` ends blocked at the cap, the worker does not commit, push or run `/sc:pr-submit`; it writes `.dev/issues/<N>/result.md` with outcome `partial`, ends its final message with a `DECISION NEEDED:` line naming the blocker ids, and stops. `partial` and `blocked` are both valid outcomes (`launch-prompt.md:88`).
- **Reconciliation with the base**: V2 says outcome `blocked` and does not say how the block is reported (X-004). Use `partial` for `result.md` as V1 says (it matches the surgical-remediation design decision D2, "under `--unattended` an escalation ends `partial`", from doc-context.md). Keep `blocked` as the name of the run state and of the gate's refusal, not as the `result.md` outcome.
- **Format constraint found this turn**: `launch-prompt.md:80-84` says the final `result.md` has "exactly these three lines and nothing else" (`outcome`, `artifacts`, `pull_request`). V1's "result.md ... and the blocker ids" cannot add lines. Put the blocker ids in the `DECISION NEEDED:` line of the final message and in the gate's JSON, saved under `.dev/issues/<N>/` and listed on the `artifacts:` line (the artifacts line already carries saved gate output at step 2 of the submit block).
- **Rationale**: both advocates adopted it (debate agreed substance 2); `remediation.md:84` says "report to the user" and a launched worker has no user.
- **Risk**: Low. Rollback: restore the old sentence. The `partial` outcome must not be read by the coordinator as success; it is read today as "not succeeded" (`launch-prompt.md:88`).

### Change 4: Strict gate parser rules and the 22-case matrix (from Variant 2, C-002, C-007, U-002, U-005; won by V2 at confidence 90 and 95)
- **Source**: Variant 2 gate steps 1 to 4 and Test plan; quality-engineer card (cases A1 to A22, `remediate.py:224-226`, `:265-270`).
- **Target**: new subcommand `remediate.py gate --root <checkout> [--base <ref>]` in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (read-only, standard library); tests in `tests/skills/test_plan_gate.py`.
- **Rules (all required, fail closed)**:
  1. Read only `<root>/.dev/tasks/{to-do,done}/<id>/return-contract.yaml`, one level deep; never `artifacts/` (nested reflect contracts carry `review_verdict: FAIL` with `open_blockers: [F1]`).
  2. Only ids the branch touches (diff against the base plus working-tree changes); skip an id whose directory no longer exists (a repair that archives the FAIL predecessor shows the path deleted).
  3. Top-level keys only, reusing the `_key_idx` rule (`^key:(\s|$)`); an indented `  review_verdict: FAIL` inside a nested map is ignored.
  4. Refuse when `review_verdict` is anything but an absent key or exactly `PASS` after stripping quotes, comments and case (`FAIL`, `fail`, `"FAIL" # note`, `PARTIAL`). Refuse when `open_blockers` has any element: inline `[a]` or `["a"]`, or a `- ` block list under a bare `open_blockers:`. FAIL with an empty list and blockers without FAIL are both refused.
  5. Refuse on a duplicated key, a missing contract on a touched live package, a scalar `open_blockers` other than `[]`, `null` or `~`, and a symlinked contract.
  6. Never read `finding_counts` (stale in archived contracts: 121217 stores blocking 4 beside six open ids).
  7. Print JSON; exit 1 with `E-PLAN-REVIEW-FAIL` or `E-PLAN-CONTRACT`. These codes are distinct from `E-MANAGED-REVIEW-FAIL`.
- **22-case matrix** (`tests/skills/test_plan_gate.py`, temporary git repo, contracts written as text; expected outcome in brackets): A1 FAIL + `["F1"]` [refused]; A2 FAIL + `[]` [refused]; A3 no verdict + `["F1"]` [refused]; A4 block list `- F1` [refused]; A5 unquoted inline `[F1]` and `["F1", "F2"]` [refused]; A6 `[]`, `null`, `~` or key absent, no verdict [pass]; A7 counts blocking 4, six blockers, FAIL [refused]; A8 counts blocking 0, FAIL [refused]; A9 counts blocking 9, no FAIL, no blockers [pass]; A10 `"FAIL" # note` and lowercase `fail` [refused]; A11 `PARTIAL` [refused]; A12 nested `artifacts/reflect-pre/` FAIL with clean leaf [pass]; A13 indented `  review_verdict: FAIL` in a nested map [pass]; A14 duplicated `review_verdict`, and a missing contract on a touched live package [refused, `E-PLAN-CONTRACT`]; A15 passing replacement in `to-do/` with FAIL predecessors in `archive/` [pass]; A16 FAIL package on integration the branch does not touch [pass]; A17 branch edits a live FAIL package already on integration [refused]; A18 branch moves the FAIL package from `to-do/` to `archive/` [pass]; A19 `done/` package with FAIL [refused]; A20 no `.dev/tasks` change [pass]; A21 symlinked contract [refused]; A22 freshly placed contract with no verdict [pass, and the JSON records `unreviewed`; see Change 8].
- **Route and other tests** (adjusted for Change 1, replacing the quality-engineer card's file B where they differ): `tests/skills/test_workflow_remediation.py`: (7,0,0) and (10,0,0) give `regenerate`; (7,0,0) with `forced=surgical` or `forced=none` gives `regenerate`; (7,0,0) with `regenerated_already=True` and counter below the cap gives `regenerate` (the quality-engineer card expected `escalate`; that is the ordering not taken); at the cap it gives `escalate`; (6,0,0) and the pinned cases at lines 31-42 are unchanged; `place` and `mark` carry the counter, missing key counts 0; CLI `route --blocking 8 --forced surgical` prints `regenerate`. `tests/skills/test_issue_orca_worktree.py`: the full submit prompt has the gate step before `git commit`, and the worktree-level prompt is unchanged. `tests/pr_submit/test_pre_pr_checks.py`: `plan_gate_ok` refuses refused and malformed JSON and accepts ok.
- **Falsification run (from the quality-engineer card)**: run the gate on the 706 checkout's `.dev/tasks`; expect exactly one refusal (to-do `TASK-WF-regenerateSource-20261203-121217`) and none from `artifacts/reflect-pre*` contracts.
- **Rationale**: C-002 won by V2 at 90 with V1's concession; C-007 won at 95 with V1's concession ("far more thorough").
- **Risk**: Medium. A fail-closed parser blocks a push on an odd shape; the refusal must name the package and key. Rollback: remove the subcommand and the call sites together (the call sites must not outlive the script).

### Change 5: The call sites and wording: submit-block gate step, Wave 0 check, grant condition, order wording (from Variant 2 call sites (a) to (d), C-005, U-003; V1 pattern-fit and incident mapping)
- **5a. Launch-prompt submit-block step before the commit.** `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, block `submit` (lines 44-54 today; steps 1 and 2 already say "stop and report" and "do not commit or push"). Insert a new step between step 2 and the commit (step 4) that runs `remediate.py gate --root .` and, on refusal, applies the Change 3 stop with no commit and no push. Write it in the shape of steps 1 and 2 (V1's pattern-fit point). Renumber the later steps and the tests that pin them. A template text change alters the rendered prompt; check for a template digest or pin test before editing.
- **5b. `/sc:pr-submit` Wave 0.** `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (Wave 0 at lines 282 and 298) and `src/superclaude/pr_submit/fsm.py`: a `plan_gate_ok` helper that fails closed (refused or malformed JSON is not ok), placed beside `pr_head_ok` (`fsm.py:620`), run before `gh pr create`. Verify before implementing: Wave 0 is written as shell prose that the agent runs (`SKILL.md:298`); if `fsm.py` helpers are only described there, Wave 0 is agent-executed and skippable, so do not call it deterministic in the merged text. Say plainly that Wave 0 comes after any earlier `git push` (881 push L1543 preceded the pr-submit call at L1570): the submit-block step and the grant condition cover the bare push, Wave 0 covers the PR step.
- **5c. WORKER-CONTRACT grant condition.** `src/superclaude/core/WORKER-CONTRACT.md` line 23 (governed work agent definition), line 42 (WC-9 exception for the governed agent at `full-submit`) and line 301 (Full Submit go): the go does not cover a plan whose gate refuses; the go is conditioned on the gate passing at commit time, and ends when the head moves as it does today. Keep the sentences "no brief can turn it on" (WC-9) and "A worker or the coordinator never types the run line" (:301) intact unless open decision 6b chooses a contract amendment. After editing, copy per the repo rule only where `HOW-WE-WORK.md` is affected (not expected here).
- **5d. Coordinator order wording.** Add "if the plan review fails, stop and report" to the coordinator's relayed-order wording. Where that template lives was not observed by any card (A-003, unresolved: V1 ACCEPT, V2 QUALIFY); locate it (coordinator duties in `WORKER-CONTRACT.md`) before editing, and treat the wording as a bonus layer, not the sole protection (706 stopped on such a line, L6695 and L7116, but 881 and 1137 orders carried none).
- **Rationale**: relayed orders (881 L1828, 706 L2896) skip the submit block, so only Wave 0 and the grant text reach them (V2 advocate); 1129 came from the submit block, so the step before the commit is needed (V1 and V2 both). The two fixes are layers, not alternatives (debate agreed substance 1).
- **Risk**: Medium. Four sites to keep consistent; each layer is agent-executed. Rollback: remove the step and the helper; the gate script is harmless alone.

### Change 6: Keep the owner's "publish a FAIL plan" flow reachable (from Variant 1, U-006, C-004; unresolved)
- **Source**: Variant 1, owner exception; V2 owner exception; architect card "owner's exception without an agent-typable flag".
- **Target**: the gate spec and the grant text. There is NO `--allow` flag and NO free-text order that disables the gate: V1's "an order that says in its own words" is not adopted, because an order that says "open a PR" can be read as opt-in (881 L1828 order, X-003).
- **Approach for this change**: the exception is honoured only through open decision 6b. Until the owner chooses, the first release ships with the person's own session as the path (the person types the run line, as `WORKER-CONTRACT.md:301` already says) and states that the gate refuses everywhere else.
- **Rationale**: neither variant gives the owner exception a working path (debate agreed substance 5; X-003 and C-004 both unresolved).
- **Risk**: High until decided; the owner's flow (881: owner merged 1129 and then ordered a revision) is otherwise blocked or goes through a plain `gh pr create` with no review monitor.

### Change 7: Land the route clamp as its own commit and test group (from Variant 1, independence of the clamp)
- **Source**: V1 advocate sub-question (b): the clamp "is independent and belongs in a separate change".
- **Target**: sequencing inside this one change: commit order (1) gate script and tests, (2) call sites and text layers, (3) route clamp, counter and the three amended sentences (Changes 1 and 2). The amendments in Change 2 must be in the same pull request as the clamp (V2: "in the same change").
- **Rationale**: the issue requires both; separating the commits lets the owner revert the clamp if the cap decision is slow without touching the gate.
- **Risk**: Low.

### Change 8: Known hole, freshly placed plan with no verdict (from the shared assumption A-002; promoted, resolved "qualify" at confidence 90)
- **Problem**: absence passes. `place` writes a fresh contract with no `review_verdict` until Wave 5 merges one in (`remediate.py:683`), and `mark` creates a minimal contract when none exists. A freshly placed, never-reviewed plan therefore passes the gate (case A22). No variant closes it.
- **Handling in this change**: the gate JSON lists such ids under `unreviewed`, and the submit-block step and Wave 0 print them. Do not refuse on absence in this change: a never-reviewed package is valid for stages that do not review (the gate would block every such push).
- **Closing option, deferred**: have `place` write a pending value that the gate refuses (any value other than absent or exactly `PASS` is already refused, case A11) and have the review step write `PASS`. That changes the `place` and `mark` contract and must not touch the `/sc:implement` refusal (`managed-workspace.md:10`, which refuses only `FAIL`). Record it as a follow-up; needs the owner's decision if it is to ship.
- **Risk**: Medium (documented residual risk, not fixed).

## Base weaknesses (V2) and the fix

| Weakness | Better variant / source | Fix |
|---|---|---|
| Wave 0 comes after an earlier push; PR-only coverage (C-005, S-002; V1 advocate, not conceded in full) | V1's submit-block pattern; the architect's R1c | Change 5a (step before the commit) and 5c (grant) cover the bare push; 5b states the ordering and is labelled as the PR-step layer |
| Wave 0 may be prose-executed, hence skippable (V2's own risk; `SKILL.md:298`) | none | Change 5b: verify `fsm.py` call path first; do not claim a deterministic check unless code calls it |
| The gate is agent-run; only the L2 hook is outside the agent (V1 advocate; unanswered by V2) | none | Open decision 6c; the merged text states the limit (stops inadvertent publication only) |
| Owner exception has no gate-honouring path (X-003, C-004) | architect card's head-bound approval record | Change 6 and open decision 6b |
| `blocked` outcome does not say how the block is reported (X-004) | V1 | Change 3 |
| Absence passes (A-002) | none | Change 8 |
| Risks lack mitigations and probabilities (Risk Coverage, scoring) | none | In the merged text, give each risk a mitigation or an explicit "no mitigation" line and a low/medium/high likelihood |
| Terms `mark`, `place` carry-forward undefined (Clarity) | none | Change 1 states what `place` writes and what the counter key is |

## Required explicit items (cross-reference)
1. More-than-six rule first, counter carried by `mark` and `place`, cap, end-blocked-publish-nothing, cap value an open owner decision: Change 1 and decision 6a.
2. Amend `remediation.md:84`, `remediation.md:31` and `SKILL.md:101` in the same change: Change 2.
3. Adopt V1's stop definition (`result.md` outcome `partial`, blocker ids, `DECISION NEEDED:`): Change 3 (with the three-line `result.md` format constraint).
4. Strict gate parser rules and the 22-case matrix: Change 4.
5. Submit-block gate step before the commit, `/sc:pr-submit` Wave 0 check, WORKER-CONTRACT grant condition at `:23` and `:301`, coordinator order wording: Change 5.
6. Open owner decisions: below.
7. The freshly-placed-plan hole: Change 8.

## Open owner decisions (named; not decided here)
- **6a. The cap value** for the regeneration counter, and where it is stored. Evidence: the 881 chain regenerated three times across runs before escalating (L1210, L2707, L3138, then `escalate` at L3388); the quality-engineer card argued a cap of 3 is not reached by that chain and is speculative unless the owner wants loop protection. The issue's "even after an earlier regeneration" makes some cap necessary.
- **6b. How the owner's explicit exception is honoured**, given `WORKER-CONTRACT.md:301`: "A worker or the coordinator never types the run line". Options: (i) the person's own session types the run line and the gate refuses everywhere else (V2, ships first); (ii) a head-bound approval record written by a new coordinator-only verb (architect card: `issue-pipeline publish-ok <issue>`, bound to the head commit and the package ids, ending when the head moves, with a `launch-level-guard.sh` tamper pattern and a version bump), which requires amending line 301 because the coordinator would write the record. Sub-question: may an explicit owner order such as "fix on a copy" (forced `surgical`, 706 L6740) override the more-than-six clamp.
- **6c. Whether the L2 pre-push hook joins a later release.** It is the only layer outside the agent's control; the V1 advocate's point that the gate is agent-run was not answered. Against the first release (architect card): the hook runs `bash -p` with a cleared environment and never calls git, so it cannot read plan state under its own invariants (`launch-level-pre-push.sh:9-11, 17, 188-199`); a Monitor or `setsid` push reads `ordinary` (LIM-1, LIM-2); any byte change to the hook template makes every claimed repository read `conflict` until a person re-claims (LIM-17). The architect card's own falsifier: if the owner cares about the pushed branch and not the PR, only L2 closes it. Not verified here: those hook facts come from the card.
- **6d. Whether the verdict must be bound to a digest of the reviewed plan text.** The brief says issue 706 edited the plan after its review; today a contract that says reviewed or FAIL proves nothing about the text now in the package. A digest in the contract, re-checked at gate time, would close that and also bear on the freshly-placed hole (Change 8); it adds a writer step (`mark`) and a failure mode (any later edit invalidates the verdict). Not evidenced by the transcripts read; the 706 edit-after-review is taken from the brief.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-001 / S-001 | V1: a stated rule only, no script | Unresolved in the matrix (50). Not taken as the sole layer: nested reflect contracts and stale `finding_counts` make "carries FAIL" ambiguous for an agent, and V1 admits "a behaviour test needs a live run". V1's text is kept as a layer (Changes 3 and 5), not dropped. |
| C-002 | V1: contract read left to the agent | V2 won (confidence 90); V1 conceded the parser is unspecified. |
| C-003 | V1: clamp with no counter or cap | V2 won (85); the flag resets across runs (881 L2707, L3138), so V1's clamp can loop. |
| C-004 | V1: an order in "its own words" disables the stop | Not taken: X-003, an order saying "open a PR" can be read as opt-in; the worker has typed its own forced route before (881 L1884). |
| C-005 | V1: no `/sc:pr-submit` change | Wave 0 is the one place relayed orders converge (V2); V1's timing point is accepted as a limit and recorded in 5b. |
| (route ordering) | Quality-engineer card: keep `regenerated_already` ahead of the clamp, so (10,..,already) stays `escalate` | Contradicts the issue text ("even after an earlier regeneration"); both advocates agreed to follow the issue text and add a bound (Change 1). |
| (chain cap) | Quality-engineer card: no cap yet | Rejected with the ordering above: a clamp ahead of "already" without a bound can loop. |
| (hook) | Add the L2 pre-push check in the first release | Deferred (decision 6c): cannot read plan files under its own invariants, re-claim cost in every repository (architect card). |
| (not-an-option) | `--allow` flag on the gate | An agent-typable flag defeats the gate and conflicts with `WORKER-CONTRACT.md:301`. |
| (not-an-option) | Refusing on absence of a verdict | Blocks every never-reviewed package; deferred (Change 8). |

## Documented constraints that must stay
- `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:10`: a contract with `review_verdict: FAIL` is refused by `/sc:implement` before any write, STOP `E-MANAGED-REVIEW-FAIL`. Do not edit it; the gate adds a separate refusal at publish time with different codes.
- `remediation.md:84` and `remediation.md:31`: these are NOT kept as written. They contradict the clamp and are amended in the same change (Change 2); the once-per-run behaviour stays for six or fewer blockers.
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md:95`: "findings never change the workflow `status`". Keep; the gate and the counter never write `status`. (`SKILL.md:101` is amended, Change 2.)
- `src/superclaude/core/WORKER-CONTRACT.md:42` (WC-9): outward defaults off under `--unattended`, "no brief can turn it on", except the governed agent at `full-submit`. Keep; the grant condition narrows the exception, it does not widen it.
- `src/superclaude/core/WORKER-CONTRACT.md:301`: the Full Submit go is given before the commits exist and ends when the head moves; "A worker or the coordinator never types the run line". Keep unless decision 6b chooses an amendment; the grant condition (5c) is added on top of it.
- Repo rules: edit `src/superclaude/` only, then `make sync-dev` and `make verify-sync`; never stage `.claude/` contents; no `src/superclaude/...` paths in installed primitives (use `~/.claude/skills/...` paths there); stage `.dev/tasks`.

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | Clamp changes routing above six; cap value wrong; counter resets if `place` misses the key | Revert the `route()` hunk and counter keys (additive) |
| 2 | Low | Docs contradict the code | Restore the sentences with the revert of Change 1 |
| 3 | Low | `partial` outcome misread by the coordinator | Restore old `remediation.md` sentence |
| 4 | Medium | Fail-closed parser blocks a push on an odd shape; false pass on a shape not in the matrix | Remove the subcommand and its call sites together |
| 5 | Medium | Four sites drift apart; Wave 0 skipped by the agent; prompt pin tests break | Remove the step and helper; the script alone is harmless |
| 6 | High (until 6b is decided) | Owner flow blocked or routed around the review monitor | Person's own session is the stated path |
| 7 | Low | None beyond commit ordering | Reorder commits |
| 8 | Medium | A never-reviewed plan publishes | Closing option deferred; gate lists `unreviewed` |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-03T15:17:32Z
