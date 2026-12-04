# Remediation proposal for issue 1147

Written 2026-12-03 after the Tier 2 troubleshooting run. Nothing below is applied. The diagnosis it rests on is in `/home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/issues/1147/troubleshoot-final-report.md`. The full run (cards, calibrations, debate, hardening gates) is under `/home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/`.

## Status and limits of this proposal

- It is built from the merged result of an adversarial debate that did not converge (agreement on 11 of 21 points, 52%; ten points open), then corrected by the orchestrator for four blocking findings (B1 to B4) that an independent sanity review raised against that merged text. The corrections in this file were not re-reviewed by a second independent agent.
- Confidence in the diagnosis is 0.67 (independent calibrator), below the 0.85 bar. The evidence is the two workers' session transcripts plus source files; no replay was run and the workers' reasoning is not recorded.
- Honest limit of every layer below except the optional pre-push hook: each one is run by the agent (a prompt step, or skill prose the agent follows). The gate reads a contract that the worker itself writes. This stops inadvertent publication, not a determined agent.
- Pipeline hardening closure for this fix is `blocked` (NOT PROVEN): no positive witness exists until the gate is built and run through the real entry points, and the required off-path review of the built gate has not happened.

## Decisions from the owner

Status as of 2026-12-04: all four decisions are DECIDED (6a on 2026-12-03; 6b, 6c, 6d on 2026-12-04, in chat to the coordinator). The decided scope below supersedes the "first release" wording elsewhere in this file wherever they differ: the release now includes the approval record (6b), the hook spike and later hook commit (6c) and the plan digest (6d).

**6a. The cap on regenerations. DECIDED: the cap is 3 (owner decision, relayed by the coordinator, 2026-12-03).**
- Decision: `REGEN_CAP = 3`. More than six blockers regenerate until the counter reaches 3; at the cap the run ends blocked, marks the plan FAIL and publishes nothing. `REGEN_CAP` is no longer a placeholder; it stays a single named constant. This is a deliberate deviation from "always" (the only alternative is an unbounded loop).
- Basis kept for the record (not reopened): you asked that more than six blockers always force a full regeneration, even after an earlier one, and a rule with no end can loop (issue 881: route results `regenerate` at L1210, L2707 and L3143, then `escalate` at L3392 in its transcript). The 881 chain would not have reached 3 inside one chain, so 3 is loop protection, not a tuned value.

(Original question, answered:)
- Why: you asked that more than six blockers always force a full regeneration, even after an earlier one. A rule with no end can loop (issue 881 regenerated across separate runs in the issue-881 transcript: route results `regenerate` at L1210, L2707 and L3143, then `escalate` at L3392). Any rule that ends is a cap, and at the cap the run stops, marks the plan FAIL and publishes nothing. That is a deliberate deviation from "always"; the only alternative is an unbounded loop.
- Answer given: 3 (the run stops after three regenerations and waits for you).

**6b. DECIDED (owner, 2026-12-04): option (ii), and override = yes.**
- Decision: a head-bound approval record, written by a new coordinator-only verb (the architect's `issue-pipeline publish-ok <issue>`) that records the owner's chat order. The record is bound to the branch head commit and the package ids and ends when the head moves; the gate honours it only while both match. The verb needs a guard pattern (`*issue-pipeline*publish-ok*` in the TAMPER list of `launch-level-guard.sh`) and a guard version bump, so a bound worker cannot call it. The owner approves the amendment of `WORKER-CONTRACT.md` line 301 that this needs (the coordinator writes the record; "never types the run line" stays true: a person or the launched agent's own run still starts the publish).
- Override: the owner's explicit "fix on a copy" order (a forced surgical route) MAY override the more-than-six-blockers rule. The forced route must come from that explicit order (a flag in the order, not typed by a worker on its own: in issue 881 the worker typed its own `--remediate surgical`), and the printed route stays `forced: true` in that case.
- Added to the change set as commit 2b (record verb, gate check of the record, line-301 amendment, guard pattern and version bump, tests: a record for another head or other package ids is refused; a bound worker's call of the verb is denied) and a route-rule exception in commit 3 (an explicit owner-order flag lets a forced route beat the clamp; tests for both sides).
- Original question (answered):
- Why: `WORKER-CONTRACT.md:301` says "A worker or the coordinator never types the run line", so only a person can start the publish.
- Option (i): the person's own session. Option (ii): the approval record. The owner chose (ii).
- Why: `WORKER-CONTRACT.md:301` says "A worker or the coordinator never types the run line", so only a person can start the publish. A gate with no off switch means an agent cannot publish a failed plan on a chat order.
- Option (i), first release: the person types the run line and pushes in their own session; the gate refuses everywhere else. No contract amendment. Option (ii): a head-bound approval record written by a new coordinator-only verb (the architect's `issue-pipeline publish-ok <issue>`, ending when the branch head moves, with a guard pattern and a version bump); this needs an amendment to line 301. A related question: may your explicit "fix on a copy" order (a forced surgical route, transcript 706 L6740) override the more-than-six rule? The proposal says no unless you say yes.
- Recommendation: option (i) first. It meets your exception in the sense that the person publishes. If you want a chat order to authorize an agent push, choose (ii) and approve the line-301 amendment.
- (i): your flow works through your own session, nothing new to build. (ii): the coordinator can record your order, at the cost of a contract amendment and a new verb. Override yes: a forced surgical route may beat the clamp. Override no: the clamp always wins.

**6c. DECIDED (owner, 2026-12-04): yes.** Add the pre-push hook feasibility spike (can a bash-only read of the working-tree contracts, with no git call, decide a governed push?). If it can work, build the check as a later, separate commit (with the hook version bump). If the spike shows it cannot, record why and keep the layers above. The spike is its own plan task, ahead of that commit.
- Original question (answered):
- Why: it is the only layer a worker cannot skip by ignoring prompt text. Everything else is agent-run. The system-architect card argued the hook cannot read plan files under its own rules (it never calls git) and that a template change forces a re-claim in every claimed repository. Calibration notes say the refusal path behind that re-claim cost is currently switched off (`IR7_REFUSE = False`), so the cost may be lower than stated; neither claim was re-checked here.
- Recommendation: approve a short feasibility spike now (can a bash-only read of the working-tree contracts, with no git call, decide a governed push?), and build the check as the second release if it can. Without it, "any open blocker stops a push" is met only for agents that follow the instructions.
- Yes (spike): I add it to the plan as a separate, later commit. No: the first release is advisory-grade for the bare push, as stated above.

**6d. DECIDED (owner, 2026-12-04): yes.** The contract carries a digest of the reviewed plan text and the gate compares it; a plan edited after its review no longer matches and is refused. This adds a writer step (the review step or `mark` writes the digest of `<id>.md` at review time; carried forward by `place`) and a gate rule (digest absent on a reviewed package, or different from the current file's digest, is refused with `E-PLAN-CONTRACT`). It also narrows the never-reviewed hole: a package that has a verdict but no digest is refused. Added to commit 1 (gate rule and tests: edited-after-review refused, unedited passes, missing digest refused when a verdict exists) and to the writer side in commit 2.
- Original question (answered):
- Why: issue 706 edited its plan after the review (commit c3baea944, no new `/sc:reflect` run) and the contract kept the old verdict. A digest in the contract, re-checked by the gate, would close that and the "never-reviewed" hole below. It adds a writer step and means any later edit invalidates the verdict.
- Recommendation: not in this release; decide it together with the never-reviewed hole.
- Yes: the contract carries a digest and the gate compares it. No: a verdict can outlive an edit (documented residual risk).

## The layered change set, in rollout order

One pull request, three commits. Paths are under `src/superclaude/` unless stated; run `make sync-dev` and `make verify-sync` after editing, never stage `.claude/` mirrors, and name installed paths (`~/.claude/skills/...`) inside primitives.

**Commit 1: the gate and its tests**

| # | File | What changes | Why |
|---|---|---|---|
| 1 | `skills/sc-workflow-protocol/scripts/remediate.py` | New read-only subcommand `gate --root <checkout> [--base <ref>]` (standard library only). Rules: read only `<root>/.dev/tasks/{to-do,done}/<id>/return-contract.yaml` one level deep (never `artifacts/`, where nested reflect contracts also carry FAIL); only ids the branch touches (diff against the base plus working-tree changes), skipping ids whose directory no longer exists; top-level keys only (reuse `_key_idx`, `^key:(\s|$)`); refuse unless `review_verdict` is absent or exactly `PASS` after stripping quotes, comments and case (so `FAIL`, `fail`, `"FAIL" # note`, `PARTIAL` are refused); refuse when `open_blockers` has any element (inline `[a]`, `["a"]`, or a `- ` block list, with or without a trailing comment); FAIL with an empty list and blockers without FAIL are both refused; refuse on a duplicated key, a missing contract on a touched live package, a scalar `open_blockers` other than `[]`, `null` or `~`, or a symlinked contract; never read `finding_counts` (stale: archived 121217 stores blocking 4 beside six open ids). Print JSON; exit 1 with `E-PLAN-REVIEW-FAIL` or `E-PLAN-CONTRACT`, naming the package and key. List packages with no verdict under `unreviewed` in the JSON. | One parser for every caller; fails closed on the real shapes in the archived contracts |
| 2 | `tests/skills/test_plan_gate.py` (new) | The 22-case matrix below | Proves each parser rule |

**Commit 2: the call sites and text layers**

| # | File | What changes | Why |
|---|---|---|---|
| 3 | `skills/sc-issue-protocol/templates/launch-prompt.md` (submit block, lines 45-54) | New step between the regression gate (step 2) and the commit: run `uv run --no-project ~/.claude/skills/sc-workflow-protocol/scripts/remediate.py gate --root .` (project `.claude/` copy second). On exit 1: no commit, no push, apply the stop definition (row 5). Same shape as steps 1 and 2. Renumber later steps. | Stops the 1129 path before the commit |
| 4 | `skills/sc-pr-submit-protocol/SKILL.md` (Wave 0, lines 298-299) and `pr_submit/fsm.py` | Add the gate run to Wave 0 at line 298 ("BEFORE creating anything", before `gh pr create`), plus a small `plan_gate_ok(result_json)` decision helper next to `pr_target_ok` (line 542) and `origin_ok` (line 558) so the decision is testable (a refusal or malformed JSON is not ok). Say plainly in the skill text that Wave 0 is prose the agent runs and that a worker may already have pushed (881: push at L1543, `/sc:pr-submit` at L1570). | Covers the PR step of relayed orders. This is a convergence point, not a deterministic layer: `pr_head_ok` (`fsm.py:620`) has no caller in `src/`, only the skill prose at `SKILL.md:299` |
| 5 | `skills/sc-workflow-protocol/refs/remediation.md` (the `escalate` rule at line 84, the mark rule at line 91) | One definition of "stop" for a worker with no user: when the gate refuses, the worker does not commit, push or run `/sc:pr-submit`; it writes `.dev/issues/<N>/result.md` with outcome `partial`, ends its final message with a `DECISION NEEDED:` line naming the blocker ids, and stops. `result.md` stays exactly three lines (`launch-prompt.md:80-86`), so the ids go in the DECISION NEEDED line and in the gate JSON saved under `.dev/issues/<N>/` and listed on the `artifacts:` line. The sentences reference only "the gate refuses" in this commit; the cap clause arrives in commit 3. | Fills the gap that "report to the user" has no meaning for a launched worker |
| 6 | `core/WORKER-CONTRACT.md` (lines 23, 42, 301) | The Full Submit go does not cover a plan the gate refuses; the go is conditioned on the gate passing at commit time and still ends when the head moves. The sentences "no brief can turn it on" (WC-9) and "A worker or the coordinator never types the run line" (line 301) stay, unless decision 6b chooses an amendment. | The grant is where the commit, push and PR authority comes from |
| 7 | the coordinator's relayed-order wording (location not observed: find it under the coordinator duties in `WORKER-CONTRACT.md` before editing) | Add "if the plan review fails, stop and report" to every order that says to open a pull request. | Two of the three incidents came from orders without it; the 706 order that carried it was obeyed (L6695, L7116) |

**Commit 3: the route rule, its bound, and the three amended sentences** (revert-able as a unit; nothing in commits 1 and 2 depends on it)

| # | File | What changes | Why |
|---|---|---|---|
| 8 | `skills/sc-workflow-protocol/scripts/remediate.py` `route()` (lines 62-83) | New first check: if `blocking > 6`, return `regenerate` while `regenerations < REGEN_CAP`; at the cap return `escalate` (an existing value). This check sits ahead of the forced override (lines 73-74) and ahead of the `regenerated_already` downgrade (lines 81-82). Six or fewer: today's logic, unchanged. Plumbing (the reviewer's B2): `route` gains a trailing keyword `regenerations=0` and the CLI gains `--regenerations <n>` (default 0); the caller reads `regenerations` from the contract of the package being superseded (in `to-do/` or `archive/`, 0 if the key is absent) and passes it; `mark` gains `--regenerations <n>` and on the regenerate route's single call writes `old + 1`; `place` (surgical route) copies the key forward from the old package's contract (it writes only four keys today, `remediate.py:683`). `REGEN_CAP = 3` is a named constant, set by the owner's decision 6a (cap = 3). When the clamp decides, print `forced: false` (this changes the value returned at line 83: a signature and output change). | The issue's requirement, bounded so it cannot loop across runs (the once-per-run flag resets each run) |
| 9 | `skills/sc-workflow-protocol/refs/remediation.md:84` and `:31`, `skills/sc-workflow-protocol/SKILL.md:101` | Amend the three sentences the clamp contradicts: `:84` "once per run, except that more than six blockers always route to `regenerate` until the counter reaches the cap; at the cap the run ends blocked, publishes nothing, and the worker stops under the stop definition"; `:31` "more than six blockers override a forced route; the printed `forced` is false when the clamp decided"; `SKILL.md:101` "the clamp overrides a forced route; the contract now stores the regeneration counter". Add the cap clause to the stop definition of row 5. | Leaving them as written makes the documents false |

Kept as written: `skills/sc-implement-protocol/refs/managed-workspace.md:10` (`E-MANAGED-REVIEW-FAIL`; the gate adds separate codes at publish time), `skills/sc-workflow-protocol/SKILL.md:95` (findings never change workflow `status`; the gate and counter never write `status`).

## Thresholds after the change

| Open blockers | Forced route | Already regenerated this run | Counter below cap | Result |
|---|---|---|---|---|
| 0 | none | any | any | `none` |
| 1 to 3 (label_high <= 5, medium <= 9) | none | no | any | `surgical` |
| 4 to 6, or the high or medium limits exceeded | none | no | any | `regenerate` |
| 4 to 6 | none | yes | any | `escalate` (the gate then refuses any publish) |
| 1 to 6 | a forced route | any | any | the forced route, as today |
| more than 6 | any, including forced `surgical` or `none` | any | yes | `regenerate` |
| more than 6 | any | any | no (at the cap) | `escalate`, run ends blocked, nothing published |
| any count | any | any | any | a touched live package with FAIL or open blockers is refused by the gate at publish time |

## The tests that prove each change

**Gate matrix** (`tests/skills/test_plan_gate.py`, temporary git repo, contracts written as text):

| # | Case | Expected |
|---|---|---|
| A1 | FAIL with `open_blockers: ["F1"]` | refused |
| A2 | FAIL with `open_blockers: []` | refused |
| A3 | no verdict with `open_blockers: ["F1"]` | refused |
| A4 | `open_blockers:` then `  - F1` block list | refused |
| A5 | unquoted inline `[F1]` and `["F1", "F2"]` | refused |
| A6 | `open_blockers: []`, `null`, `~` or absent, no verdict | pass |
| A7 | counts blocking 4 with six blockers and FAIL (the 121217 shape) | refused |
| A8 | counts blocking 0 and FAIL | refused |
| A9 | counts blocking 9, no FAIL, no blockers | pass |
| A10 | `review_verdict: "FAIL" # note` and lowercase `fail` | refused |
| A11 | unknown value `PARTIAL` | refused |
| A12 | nested `artifacts/reflect-pre/return-contract.yaml` with FAIL and `[F1]`, clean leaf | pass |
| A13 | indented `  review_verdict: FAIL` inside a nested map in the leaf | pass |
| A14 | duplicated `review_verdict`; missing contract on a touched live package | refused (`E-PLAN-CONTRACT`) |
| A15 | passing replacement in `to-do/` with FAIL predecessors in `archive/` | pass |
| A16 | FAIL package on integration that the branch does not touch | pass |
| A17 | branch edits a live FAIL package already on integration | refused |
| A18 | branch moves the FAIL package from `to-do/` to `archive/` (path deleted) | pass |
| A19 | `done/` package with FAIL | refused |
| A20 | no `.dev/tasks` change | pass |
| A21 | symlinked contract | refused |
| A22 | freshly placed contract with no verdict | pass, listed under `unreviewed` |
| A23 (added) | `open_blockers: []  # none` and `review_verdict: PASS # ok` with trailing comments | pass |

**Route tests** (`tests/skills/test_workflow_remediation.py`, additions; the pinned cases at lines 31-42 are all five blockers or fewer and do not change): `(7,0,0)` and `(10,0,0)` give `regenerate`; `(7,0,0)` with `forced=surgical` or `forced=none` gives `regenerate`; `(7,0,0)` with `regenerated_already=True` and `regenerations=0` gives `regenerate`; the same at `regenerations=3` gives `escalate`; `(6,0,0)` and the lines 31-42 cases unchanged; `place` copies `regenerations` forward and `mark` writes `old + 1`, a missing key counting as 0; the CLI call `route --blocking 8 --forced surgical` prints `regenerate` with `forced: false`; the CLI takes `--regenerations`.
**Prompt and text pins:** `tests/skills/test_issue_orca_worktree.py`: the full `--submit` prompt has the gate step before `git commit`, the worktree-level prompt is unchanged; a text pin for the stop definition in `remediation.md`, the grant condition in `WORKER-CONTRACT.md` (the reviewer reports an existing pin test, `tests/skills/test_worker_contract.py`, not re-read here), the Wave 0 gate sentence (existing Wave 0 pins such as `tests/pr_submit/test_merge_guard_protocol.py:553` and `tests/pr_submit/test_static_grep.py` will need their wording updated; reported by the reviewer, not re-read), and the three amended sentences (grep `tests/` for the old wording first). These text pins catch deletion of a step, not a worker skipping it; skipping needs a live run.
**Decision helper:** `tests/pr_submit/test_pre_pr_checks.py`: `plan_gate_ok` refuses a refused result and malformed JSON, accepts ok.
**Falsification run:** run the gate against the issue-706 checkout's `.dev/tasks`: expect exactly one refusal (the live package `TASK-WF-regenerateSource-20261203-121217`) and none from the `artifacts/reflect-pre*` contracts.
**Hardening proof (HC1 positive witness):** after the build, run the real entry points (the launch-prompt step and `/sc:pr-submit` Wave 0) against a package with FAIL and show the refusal; the negative witness (the two recorded sessions publishing FAIL plans) already exists.

## Risks

| Change | Risk | Likelihood | Impact | Mitigation or rollback |
|---|---|---|---|---|
| gate parser | blocks a push on an odd contract shape, or passes a shape not in the matrix | medium | a blocked push, or a published FAIL plan | the refusal names package and key; the 23-case matrix; remove the subcommand and its call sites together |
| call sites (rows 3, 4, 6, 7) | a site is skipped by the agent, or drifts from the others, or prompt pin tests break | medium | a layer silently missing | pin tests; Wave 0 stated as prose; the script alone is harmless, so remove the step and the helper |
| stop definition | the coordinator misreads `partial` | low | a failed plan treated as done | state it in the coordinator duties; restore the old sentence |
| route rule and counter | wrong cap, or a counter dropped by `place` or `mark` | medium | looping regeneration, or an early block | the cap is 3 by owner decision 6a; carry-forward tests; revert commit 3 as a unit |
| doc amendments | text and code disagree | low | contradicting documents | same commit as row 8 |
| owner exception | your flow is blocked or goes around the review monitor | high until 6b is decided | you cannot publish a failed plan from a worker | the person's own session is the stated path |
| never-reviewed plans | `place` writes a contract with no verdict until Wave 5 merges one in, so absence passes | medium | a plan published with no verdict | the gate lists them as `unreviewed`; the closing option (the review step writes `PASS`, `place` writes a pending value the gate refuses) is deferred with 6d |
| trust in a worker-written contract | a determined agent writes its own contract | medium | publication anyway | no mitigation in the first release; see 6c |

## Not done in this proposal

A rule with no script as the only layer (the root-cause analysis shows the workers knew the FAIL and read it as "implement refuses", so the stated rule is kept as a layer, rows 5 to 7); a clamp with no counter; an order "in its own words" that switches the gate off; an `--allow` flag on the gate; refusing on the mere absence of a verdict; the quality-engineer card's ordering (keep "already regenerated" ahead of the clamp), which contradicts the issue text.

## Effort

About 12 hours for commits 1 to 3 and tests, plus 3 hours for the hook spike if you approve 6c. The 24-hour estimate on the issue is unchanged.

## Revision 1 (workflow Wave 4R, regenerate route)

The first plan package, TASK-WF-remediationPropo-20261204-172720, was reviewed with `/sc:reflect --mode pre` (review folder `.dev/reflect/pre-remediationPropo-20261204173357/`). The review had 4 blocking findings, so the route rule gave regenerate. The new plan must fix these blocking findings:

- B1: the guard version bump (and the pre-push version bump) must also update the launcher constants GUARD_VERSION_LINE and L2_VERSION_LINE in `orca_worktree.py` (lines 1015, 1016, checked at 1162-1163), the pins in `tests/skills/test_issue_orca_worktree.py` and `tests/cli/test_install_hooks.py` (including L2_HOOK_SHA256), in the same task as the bump.
- B2: the gate step in the launch prompt runs before the worker's own commit while Wave 0 runs after it, so a head-bound record cannot cover both. The plan places the launch-prompt gate step after the commit and before the push, so the gate, the owner's record and Wave 0 all see one head, and the worker reports that head in its stop line.
- B3: add the falsification run on the issue-706 checkout and the HC1 positive witness from both entry points (launch-prompt step and Wave 0), with saved artifacts.
- B4: the Wave 4R text must tell the agent to pass `--regenerations <n>` (read from the superseded package contract) and `--owner-order` to `route`; the usage line and the Wave 4R instructions change, not only the script.

Text the new plan must not repeat (counted toward the route): the Medium findings. They are: unstated fail-closed behaviour when the base ref is missing; the silent deviation that `place` does not copy the digest; a sixth mirrored file (`refs/return-contract.md`); the unstated storage, lock, channel and schema of the approval row; a record lifting contract-shape refusals; the reinstall cost of a guard version bump. A task may still state these plainly where it costs one sentence.

## Revision 2

- Replaces package: TASK-WF-remediationPropo-20261204-174212 (archived under .dev/tasks/archive/TASK-WF-remediationPropo-20261204-174212/)
- Review report: .dev/reflect/pre-remediationPropo-20261204173357/review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-remediationPropo-20261204-174622 (archived under .dev/tasks/archive/TASK-WF-remediationPropo-20261204-174622/)
- Review report: .dev/reflect/pre-remediationPropo-20261204173357/review-4-order.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
