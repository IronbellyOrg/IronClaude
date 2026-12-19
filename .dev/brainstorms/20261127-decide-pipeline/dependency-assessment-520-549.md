# Decide module: dependency on issues 520 and 549

Status: complete (sections A to F). Read-only assessment, 2026-11-27. Issue 520 = "Centralized Review Panel" (one shared review panel for spec-panel, workflow, reflect). Issue 549 = "Review-Panel Merged Efforts" (tracker for unifying three review efforts).

## A. Issue 520 and issue 549

Read on 2026-11-27 with `gh issue view`, `gh api .../sub_issues`, and `git show 05ef7aac0:.dev/issuecleanup/g2/<n>/findings.md`. The two findings files named in the brief do not exist in this checkout (no `g2/` folder). Only the shorter posted copies exist at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/g2-posted/520.md` and `.../549.md`. I read the full versions from commit 05ef7aac0 (part of PR 861). They cite paths in the Issuecleanup worktree at commit a7ae3dd30.

### Issue 520, "Centralized Review Panel" (one reusable review panel for spec-panel, workflow and reflect)

| Field | Value |
|---|---|
| State | OPEN. Created 2026-11-12, updated 2026-11-26 |
| Labels, assignees, milestone | label `enhancement`; no assignee; no milestone |
| Sub-issues, closing PR | none; none |
| Acceptance checklist | 6 items: 0 checked, 6 unchecked |
| Findings verdict 2026-11-24 | in-progress, Complex, size L, priority P2 |

The six unchecked items: (1) document the shared entry point in `src/superclaude/cli/review/` and the call paths of spec-panel, workflow and reflect; (2) spec-panel resolves, merges and records revisions through the shared component, with escalation at review 3; (3) reflect's panel path uses the shared component and keeps its result contract, accounting for PR 519's dormant and shadow stages; (4) workflow Wave 4 reaches the panel through reflect and keeps `reflect_status` and `reflect_report_path`; (5) tests for `panel.py`, `findings.py`, `ledger.py`, `telemetry.py` plus caller checks; (6) caller docs explain how cli-eval and cli-portify relate to the panel.

Comments (4, all from the owner account "ironbelly"): 2026-11-13 "align orchestrator mode with this" (no alignment record found, UNVERIFIED); 2026-11-17 status review (#519 merged, shadow runs have no blind quality score, PR 582 changed the severity rule); 2026-11-24 backlog review (correct the body: contract is now 1.9.0, cli-portify was removed by PR 629, Wave 4 is advisory but Wave 4R can repair; finish the plan in #549; prove reflect rollout gates before authoritative panel use; "needs #549", no GitHub blocked-by edges); 2026-11-26 pointer to the findings file. The body has since been edited: it now says #519 is merged, but criterion 3 and the 1.8.0 wording and cli-portify are still in it.

### Issue 549, "Review-Panel Merged Efforts" (the programme tracker: unify three review efforts, then move work to a new worktree)

| Field | Value |
|---|---|
| State | OPEN. Created 2026-11-14, updated 2026-11-26 |
| Labels, assignees, milestone | label `enhancement`; no assignee; no milestone |
| Sub-issues | 1: #550 (record, fold in and re-test proven tasklist experiment designs), OPEN, 0 of 1 complete |
| Closing PR | none found |
| Acceptance checklist | 8 items: 0 checked, 8 unchecked |
| Findings verdict 2026-11-24 | in-progress, Complex, size XL, priority P2 |

The eight unchecked items: (1) run-2 research report written and checked; (2) run-1 and run-2 reports compared and merged; (3) unification plan written with sequencing and no-regression gates; (4) both current worktrees finished, PR'd and merged to master; (5) a new unification worktree created through Orca with an agent; (6) both old worktrees finished and deleted; (7) sub-issue for proven tasklist designs created and linked; (8) close only when the new worktree exists and both old ones are deleted.
Judgement: items 1, 2 and 7 are done in fact (run 2 commit `ad8f57560`, comparison folder, #550 exists) but the boxes were never ticked, so "0 of 8" understates progress. Item 3 is the real gap.

Comments (5, all by "ironbelly"): 2026-11-14 first progress update (owner approved one shared core in `src/superclaude/cli/review/` with thin modules for reflect, tasklist and workflow, spec review, later PR review; branches named `feat_review-panel/<name>`); 2026-11-15 run 2 committed, comparison done but adversarial merge "partial" (14 unresolved points, 7 high-severity invariants open); 2026-11-17 status review (plan is next); 2026-11-24 backlog review (refresh the plan against the 1.9.0 contract and consequence grading; separate gates for 1.8.0 fixtures and 1.9.0; verify the worktree transition); 2026-11-26 pointer to the findings file.

Related and still open: #552 (severity programme), #531 (shadow run module), #487 (eval framework), #489 (panel tiers follow-up), #550. Closed: #346 (origin), #488 (ccsession tiers).

## B. Progress

### Merged pull requests that belong to this work (all read with `gh pr view` or `gh pr list`, state MERGED)

| PR | Merged | What it is | Effect on the engine |
|---|---|---|---|
| 427 (spec-panel Review Loop contract) | 2026-11-07 | Rules so re-reviews converge (issue 346) | Spec-panel loop text only |
| 479, 484 (loop extension; shared review prompts) | 2026-11-10 | Provenance and fail-closed clauses; prompts in one rules file | Text and tests |
| 490 (live 7-reviewer panel) | 2026-11-11 | `@live7` template and panel core | Panel, merge, ledger core exists |
| 498 (integration of 346 work) | 2026-11-11 | Promotes the 346 panel work to master | Same |
| 519 (reflect Stage 0-2) | 2026-11-12 | Measurement, dormant kernel, shadow mode. Body: legacy stays default, contract 1.8.0 unchanged, "Stage 0 exit is still pending" | Adds manifest, cluster, verify_cmd, findings_v2 |
| 581, 582 (issue 552 stages 0, 1, 3) | 2026-11-17 | Safety scan; consequence-based severity; `review fixcheck`. 581 also carried the 15 unscored shadow runs and the research packages | Adds fixcheck and safety modules |
| 623, 660, 637 (wonsol default panel; seat labels; alias docs) | 2026-11-18 and 19 | Provisional default panel `wonsol` (its confirming test missed its bar) | Data files only |
| 629 (remove cli-portify) | 2026-11-18 | Retires one named caller | Shrinks caller list |
| 696 (workflow surgical remediation, issue 624) | 2026-11-20 | Wave 4R repair of a copy | Workflow side only |
| 873, 886 (tasklist panel evaluation; wonsol evidence) | 2026-11-26 | Evidence and decision records only, "no source code changes" | None |
| 911 (integration merged to master) | 2026-11-27 | Release merge | Brings the above to master |

Only 519 touched the engine kernel since the research (commit list for `src/superclaude/cli/review` on origin/integration since 2026-11-12: d2d8a2d16 (519), fc4b22402 (581), 64e8eacf2 (582), 7f93c0d9f (623), 4d9879d3b (660)). No pull request implements a step of the unification plan.

### Open pull requests and branches
- Open PRs whose branch name mentions review, panel, reflect, shadow or unif: none (`gh pr list --state open`).
- No `feat_review-panel/...` branch exists on origin (`git ls-remote --heads origin`), and no worktree for it is evidenced.
- Old branches still on origin: `ironbelly/shadow-runs` (13 commits not in master, last 2026-11-17; head of merged PR 581, so a squash merge likely accounts for them, UNVERIFIED), `ironbelly/eval-tasklist-review-panel` (0 commits ahead of master after PR 873), `ironbelly/brainstorm-reflect-panel` (8 ahead, last 2026-11-12, head of merged PR 519). So the "old worktrees finished and merged" box is probably half done; deletion is not evidenced.

### What the research plan says remains
Source: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/to-do/TASK-RESEARCH-review-panel-unify-20261113-155942/RESEARCH-REPORT-review-panel-unification.md`.
- Section 7.1 (line 2882) states: "No research file shows it implemented; every box exists today only as separate E1, E2 or E3 pieces, and names marked [proposed] do not exist in code." I confirmed this against origin/integration: no `lenses.py`, `brief.py`, `audits.py` or `grade_cmd.py` in the review package, the lens list is still the tuple at `findings_v2.py:36`, and the manifest stages are still the fixed 9-name tuple at `manifest.py:39-49`.
- Section 8.2 (line 3822) has 4 tracks, with 22 steps in M1 (shared core), 10 in M2 (reflect), 9 in M3 (tasklist and spec consumers), and M4 (future PR review, rf-qa). It says step ids carry "no order, date or sprint". M1-07, M1-08, M1-16 and M3-08 carry an unresolved verdict-word contradiction. Several steps wait on owner decisions O-1 to O-6 and on a "falsifier run" (OD-6).
- Section 8.3 (line 4031): no-regression gates G1 to G11 (1182 tests), plus G-pr, G-skills, G-exit, G-replay, G-sync, G-bench. G8 guards reflect contract 1.8.0 byte-identical. The benchmark gate G-bench "does not exist until M1-17 builds it". Note 2026-11-24 review: the contract is now 1.9.0, so G8 numbers (110 + 27 keys) need refreshing.
- Section 8.4 (line 4057): five branch layouts A to E; no choice made. Plan not written (549 item 3).
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/to-do/REVIEW-PANEL-UNIFY-RUN2-QUEUED.md` is only the trigger log for run 2 (28 lines: run 2 ingests tasklist-branch commits up to 6c0984326). It is not a plan.

### Reflect shadow-mode Stage 2 exit gate and Stage 3
- Research (7.1.3, 8.2 M2 and G-exit): Stage 2 exit FAIL on 2026-11-13/14: 13 of 20 runs, EV-1 (a check that a debate really happened) 8/13 = 0.615 against legacy 3/39 = 0.077, 6 parity failures.
- Today: this checkout holds 15 panel run folders under `.dev/reflect/pre-*/panel` (needs 20). I did not run the exit script, so whether it still fails is UNVERIFIED, but with 15 of 20 runs it cannot pass the run-count rule.
- Stage 3: the reflect skill on origin/integration says `--t2-engine panel` "is rejected ... ships in Stage 3" (`SKILL.md:87`). Stage 3 is not built. Stage 5 (post-execution) is deferred further.

## C. Outstanding work

All 14 checklist boxes (6 in 520, 8 in 549) are unchecked. Ordered by what has to happen first:

| Order | Item | What it needs | Blocked on |
|---|---|---|---|
| 1 | 549 item 3: write the unification plan (branch layout, no-regression gates, migration, risks) | Refresh against the 1.9.0 contract, consequence grading (PR 582), the comparison's 7 open invariants and 6 jointly open points; read the research report sections 7 and 8 | Owner decisions named in the comparison (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/to-do/COMPARE-review-panel-run1-vs-run2-20261114/MERGED-review-panel-unification.md` per the findings file); nothing else |
| 2 | 549 item 7 and issue 550: inventory the tasklist experiment designs | Can run alone ("inventory can proceed independently") | Nothing; but incorporation and re-test wait for item 3 and for the unified panel |
| 3 | 549 items 4 and 6: finish, merge and delete the two old worktrees | PR 873 and 886 (tasklist side) and 581 (shadow-runs side) merged; deletion not evidenced | The owner's go; `.dev/tasks/` and eval evidence must be safe first (550 inventory) |
| 4 | 549 item 5: create the new unification worktree through Orca with an agent | Item 3 (plan says which branch layout) | Plan; Orca rules in CLAUDE.md |
| 5 | 520 item 1: document the shared entry point and caller map | Existing code is enough | Nothing |
| 6 | 520 items 2, 4, 5: caller proof for spec-panel, workflow and tests | Reuse existing tests in `tests/review/` and `tests/skills/` | Nothing hard; plan decides what counts |
| 7 | 520 item 3: reflect panel path on the shared core | Stage 2 exit pass (15 of 20 runs here), like-for-like EV-1 baseline (OPEN-02), then Stage 3 | The shadow runs; the plan; contract 1.9.0 gate |
| 8 | 520 item 6: caller docs for cli-eval and cli-portify | cli-portify is gone (PR 629), so the item text is stale | Owner edit of the issue body |
| 9 | M1 to M4 steps (the actual code changes) | See the research section 8.2 | Plan (item 1), owner decisions O-1 to O-6, falsifier run OD-6 |

Blocking facts: GitHub shows zero blocked-by edges on 520. 520 "needs 549" only in prose. 549's plan depends on owner decisions. Nobody is assigned to either issue and no milestone is set.

## D. Mapping of the five engine changes

Code was checked on origin/integration (`git show origin/integration:src/superclaude/cli/review/<file>`, 2026-11-27). The text of 520 and 549 themselves does not name any of the five; both stay at "one shared core, thin modules" level. The plan for each comes from the research report that 549 tracks, step ids from its section 8.2.

| # | Decide needs | Planned in 520 or 549 text? | Planned in the research | Code today | Status |
|---|---|---|---|---|---|
| 1 | Profile-declared stage list and per-card digests in the run manifest | Not named. 549 only lists `panel.py`, `findings.py`, `ensemble.py`, `contract.py` as components | M1-12: "profile-declared stage list, stored attempt payloads ... per-reviewer counters", with `report_sha256` per reviewer (not per card; per-card digests are not in the plan, UNVERIFIED reading) | `manifest.py:39-49` fixed 9-name tuple `STATES`; tests pin it | Stage list: planned, not started. Per-card digests: not planned |
| 2 | `decide` lens entry, or a data-driven lens registry | Not named | M1-04: lens registry as data (`lenses.py`, `data/lenses/<lens>.json`, stub-lens acceptance test SC-14). Also 7.1.1 box "lens registry (data)" | `findings_v2.py:36`: `LENSES = ("spec", "reflect-pre", "reflect-post")`; no registry file | Planned, not started. Tuple entry is possible today without any plan step |
| 3 | Shared hard-fail quotation and citation check from `verify_cmd._check` | Not named | M1-06 (citation verification step) and M1-21 (verification stage, "flags citations, drops nothing"). Note: the research wants such a finding flagged and unable to block, not a hard fail | `verify_cmd.py:42` `_check` exists, local to the command | Partly planned. The "hard-fail" behaviour Decide wants differs from the plan's flag-only design |
| 4 | Per-card repair cap | Not named | Only per-loop caps: M1-07 (round above `cap_reviews` refused) and M1-20 (stop rules as lens data: `cap_reviews`, optional monotonicity and regression halts) | `ledger.py:38,96,413`: `cap_reviews` is per ledger | Not planned as a per-card cap. M1-20 stop-rule data is the nearest hook |
| 5 | Defined dispatch of each named model | Not named | M1-09 (launch grammar `<adapter>:<argument>`, only `agent-class` accepted, `cli-model` and `swarm` reserved) and M1-10 (identity triple, dispatch rule). Research: gateway keeps `launch: {}`, "no gateway `launch` entries" | `review-tiers.default.json:31` note: "dispatch mechanism per model not defined yet"; `panel.py:72` `_REFLECT_LAUNCH` only sonnet, opus, haiku | Not planned for gateway models. Plan deliberately leaves it undefined (owner item O-2, target environment, still open) |

Other facts for Decide: a spec in the research (7.1.3) already shows the 9-stage run-record idea, the lens registry and a citation check inside the core, so Decide's shape fits the target architecture; none of it is built. The only engine growth since 2026-11-12 is `fixcheck`, `safety_cmd` and `safety_route` (issue 552) and data files.

## E. Judgement

This whole section is my judgement, not verified fact.

**Overall: soft, not hard.** 520 and 549 are an unscheduled plan, not a delivery. Nothing assigned, no plan written, no code step started, 15 of 20 shadow runs. Waiting for them to close would block Decide indefinitely (the plan itself is not written and has 7 open invariants and several owner decisions). The five changes are small and additive, so Decide can carry them as a first slice, as long as it does not break the engine's pinned tests.

| Change | Dependence | Why |
|---|---|---|
| 2. `decide` lens | Soft, nearly none | Add `"decide"` to the tuple at `findings_v2.py:36` now; the registry (M1-04) can replace it later. Check the tests that pin the tuple |
| 3. Shared citation check | Soft | Lift `_check` from `verify_cmd.py:42` into a shared function. The plan's version is "flag, do not drop"; Decide wants hard fail, so make it a parameter, not a fork |
| 1. Manifest stage list | Partial | Plan has it (M1-12), but `STATES` is pinned by `test_review_manifest.py` and by the exit script reading 13 recorded manifests. Decide must keep the default list and old manifests valid. Risk of merge conflict with any M1-12 work |
| 4. Per-card repair cap | None, but Decide-only | Nobody plans it. It is Decide's own addition; the ledger cap stays untouched |
| 5. Dispatch per named model | Partial, owner-gated | The plan leaves gateway dispatch undefined on purpose (O-2). Decide cannot wait; it needs its own owner decision on how to launch each model (alias via agent file is already the Decide design) |

**Earliest Decide work that needs no engine change:** the five agent files and their briefs, the claim schema and the pack renderer, `decide_check.py` and its subcommands (intake, legend, evidence, deps, claims, pack, blind-score, record-plan), the blind-reader scoring, and Decide's own `models.jsonl` (the spec says the engine's telemetry has no writer anyway). These live in the skill folder and touch none of the engine's pinned tests.

**Main risks**
1. Collision: two lines of work edit `manifest.py`, `findings_v2.py` and `verify_cmd.py` at once, and the plan names branch layouts A to E with none chosen. A Decide-first slice may be rebased over by the unification, or vice versa (the research warns that golden files conflict across parallel branches).
2. Pinned tests: `STATES` and the lens tuple are pinned; changes must be additive and deliberate (gates G7, G5 in research section 8.3).
3. Unverified engine behaviour: the engine's own exit gate has failed, the grader and calibrator are unmeasured, and the model identity and dispatch limits are unprobed (G-38, G-45). Decide's blind-reader scoring should not rely on the engine's panel quality claims.
4. Governance: 549 is the owner's tracker with an approved shape (one shared core, `feat_review-panel/<name>` branches, new worktree). A Decide slice cut outside that, with no 549 mention, would bypass it. No Decide issue exists yet (my search found none).
5. Stale issue text: 520 still says 1.8.0 and cli-portify; planning from it misleads.

**Signals that 520 and 549 are really closed (what to check)**
- The unification plan file exists and 549 items 3 to 8 are ticked with evidence (the new worktree through `orca worktree list`, old branches and worktrees gone).
- `origin/master` has `src/superclaude/cli/review/lenses.py`, `data/lenses/`, `brief.py` and `audits.py` (research names), and `LENSES` is no longer a tuple.
- `manifest.py` accepts a profile stage list and `test_review_manifest.py` no longer compares to the fixed `STATES`.
- `uv run python scripts/reflect_shadow_exit.py` prints PASS with at least 20 runs; reflect skill line 87 no longer rejects `--t2-engine panel`.
- 520 has a closing PR in `closedByPullRequestsReferences`, and the six criteria are ticked, with the body corrected (1.9.0, no cli-portify).
- Today's check of all of these: none holds.

**Recommendation for the owner decision 6:** the Decide-led first slice (soft route), tied to 549 as a sub-issue or a named step in the plan, so the engine owner sees the five edits. Yes means Decide builds the five changes additively and files them under 549. No means Decide waits for the unification plan, which has no date.

## F. Timeline since 2026-11-12

| Date | Event |
|---|---|
| 2026-11-12 | Issue 520 created. PR 519 merged (reflect Stage 0-2, shadow mode, dormant kernel) |
| 2026-11-13 | Comment on 520: align orchestrator mode. Stage 2 shadow exit fails (13 of 20 runs). Run 2 of the research triggered |
| 2026-11-14 | Issue 549 created. Owner approves one shared core, `feat_review-panel/<name>` branches; sub-issue 550 created. Run-1 report committed (`50d4d2b9d`) |
| 2026-11-15 | Run 2 committed (`ad8f57560`); comparison done, adversarial merge "partial" (14 unresolved points, 7 invariants) |
| 2026-11-16 | Owner answers on tasklist panel experiments (title of PR 873) |
| 2026-11-17 | Status-review comments on 520 and 549. PRs 581 and 582 merged (issue 552 severity work, fixcheck, 15 shadow runs landed). PR 614 plan docs merged |
| 2026-11-18 | PR 623 merged (wonsol provisional default panel), PR 629 (cli-portify removed), PRs 637, 660 (labels) |
| 2026-11-20 | PR 696 merged (workflow Wave 4R repair) |
| 2026-11-24 | Backlog-review comments on both issues (verdict in-progress, P2; 520 L, 549 XL) |
| 2026-11-26 | PRs 873 and 886 merged (evidence only). Findings-file pointers posted; PR 861 that held them is CLOSED, not merged (the files exist only in commit 05ef7aac0). Issues 520 and 549 edited (updated 12:55 and 11:25) |
| 2026-11-27 | PR 911 merges integration into master. Decide spec names the engine dependency as owner decision 6 |

Overall pattern: lots of evidence and research merged, one code merge (519) in the engine kernel, then severity and default-panel changes by other programmes. No unification step has started.

---
Sources checked: `gh issue view` and `gh pr view` on IronbellyOrg/IronClaude; `git show origin/integration:...`; the research report sections 7.1 and 8; findings from commit 05ef7aac0. Not checked: Orca worktree state, the exit script result today, whether the shadow-runs branch content is fully in master, any private branch content.
