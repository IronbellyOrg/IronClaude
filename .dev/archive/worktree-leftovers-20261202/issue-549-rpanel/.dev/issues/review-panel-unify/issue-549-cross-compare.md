# Issue 549 cross-comparison with issues 520 and 487

## 1 Overlap and duplicate work

Sources read: issue 549 (body, 5 comments, plus my own comment of 2026-12-01), issue 520 (body, 5 comments, the last one the 2026-12-01 code-and-PR check posted by its own worker; I treat that comment as a claim and re-checked the facts I rely on), issue 487 (body, 3 comments). Facts about code come from the impact report `.dev/issues/review-panel-unify/issue-549-pr-impact.md` (read against origin/integration `2eba2d81f`).

How the three relate in one line each: 549 is the programme tracker (plan, worktree transition, #550); 520 is the feature definition (shared panel, per-caller acceptance criteria); 487 is a separate measurement framework (`superclaude lab`), not started (no `lab` module in `src/`; 487's own 2026-11-24 review says no PR implements it).

| # | Item in 549 | Matching item in 520 / 487 | Overlap kind |
|---|---|---|---|
| 1 | Feature Summary: "one shared Review Panel core in `src/superclaude/cli/review/`, with thin modules for reflect, tasklist and workflow, spec review, and later PR review" | 520 Feature Summary: "reusable Review Panel with one shared review model that spec-panel, workflow, reflect and other commands can call"; 520 AC1 (shared entry point documented against `src/superclaude/cli/review/`, same model rather than copies) | Same goal, stated twice. 549 names the module list (reflect, tasklist, workflow, spec review, PR review); 520 names the caller list (spec-panel, workflow, reflect, cli-eval, cli-portify). The two lists differ (see section 2). |
| 2 | "Unification plan ... branch order, value capture, no-regression gates, migration, PRs and risks" (P2, AC3) | 520 comment 2026-11-17 next steps 2 and 3: "Finish the unification plan under #549, then cut the acceptance criteria into per-caller sub-tasks. Decide the caller order (spec-panel, workflow via reflect, reflect) in that plan." 520 comment 2026-11-24 step 2: "Finish the unification plan tracked by #549, capturing #550's proven-design inventory and an explicit orchestrator-mode alignment record." | 520 delegates sequencing to 549's plan. Not duplicate work, but one deliverable (the plan) is owed to two issues. |
| 3 | P2 "reflect contract 1.8.0 byte-identical gate and the 36-test verdict matrix" | 520 AC3 "preserves its caller-facing result contract"; 520 body: "the result contract remains 1.8.0" | Same gate, both with the stale number. Code: contract 1.9.0 (`sc-reflect-protocol/SKILL.md:706-709`), tests 38. |
| 4 | Components Affected: `review/panel.py`, `findings.py`, `reflect/ensemble.py`, `reflect/contract.py` | 520 Components Affected: `panel.py`, `panel_cmd.py`, `findings.py`, `ledger.py`, `merge_cmd.py`, `ledger_cmd.py`, `telemetry.py`, `spec-panel.md`, `document_review_loop_prompts.md`, `workflow.md`, `sc-workflow-protocol/SKILL.md`, `commands/reflect.md`, `sc-reflect-protocol/SKILL.md`, `cli/reflect/{commands,config,runner,ensemble}.py`, `swarm/lenses/reflect_review.py`, tests | 549's list is a strict subset of 520's except `reflect/contract.py` (only 549 names it). Maintain one list. |
| 5 | Sub-issue #550 (capture, fold in, re-test proven tasklist designs) (P5, AC7) | 520 comment 2026-11-24: "Needs coordination with #550 ... Enables #550's incorporation/re-test portion once the unified panel exists"; 487 Scope 5 and 6 (blind ledger scoring, permutation tests, promotion ladder: screen, confirm, hold-out, human gate) | #550's "proven" test and re-test duplicate what 487's scoring and promotion ladder would do. 550 uses a 16-defect ground truth for tasklist packages; 487 uses a 44-defect ledger (20 blocking) for one spec (S1). Two ground-truth ledgers, two harnesses, no stated reuse. |
| 6 | "No-regression gates" and "value capture" in the plan (P2) | 487 Acceptance: "Reproduce the published ledger numbers for ab4, PN1 and the fresh baseline from stored transcripts"; baselines run concurrently ("Stored baselines drift", 487 Why) | If the plan wants quality gates (does the panel still find what it found), 487's concurrent-baseline method is the stated way to measure; 549 does not say how. |
| 7 | Related list: #346, #531, #487, #519, #488, #489 | 520 Related list: #346, #519, #500, #498, #490, #484, #482, #487, #489, #488; 487 Related: #489, #346, #520, #531, #549, #550, #552 | Same web of references. 549 lacks #552 (severity programme) and the #877 and #940 line that 520's check lists; 520 lacks #549 and #550 in its body (they appear only in comments). |
| 8 | "Observed: #520 still describes #519 as 'open, not merged'" (549 comments 2026-11-14 and 2026-11-24) | 520 body today: "PR #519 (merged 2026-11-12, dormant and shadow stages only)" (read 2026-12-01) | Obsolete observation: 520's body now says merged. Drop it from 549. |
| 9 | Branch and PR flow (P3, P4): `/sc:pr-submit --monitor 3`, stacked PRs | 520: no branch plan; 487: none | 549 only. Nothing overlaps. |
| 10 | Worktree transition (AC4 to AC6, AC8) | none in 520 or 487 | 549 only. Process, not feature. |
| 11 | #346 review-loop convergence as one of the three efforts | 520 Problem Statement: "That implementation already exists on `origin/master`; this is not a request to build a second panel"; 487 Why: findings of the #346 experiments (7% audit recall, ledger of 44 defects) | The #346 loop is the common ancestor of all three; 520 covers the code it produced, 487 covers the experiment rig it produced. |
| 12 | Sub-item "tasklist" in the thin-module list | 520: no tasklist; 487: "whether task-execution loops join the same framework" (open question) | Task-review loops appear as an open question in 487 and as a retired command in 549 (section 2). |
| 13 | Panel model data (tiers, wonsol default; changed by PRs #623, #947, #941) | 520 Components names `data/review-panel.default.json` (does not exist today; the file is `review-default.json` selecting `wonsol`); 487 Policy item 3 (Fable forbidden, Opus 5.5 ceiling); 489 (tier layout of the experiment panel) | All three touch the tiers and templates data. 520's file name is wrong today. |

## 2 Contradictions

Each entry quotes both sides, then says what the code shows.

**K1. Is workflow its own thin module, or does it reach the panel through reflect?**
- 549: "one shared Review Panel core ... with thin modules for reflect, tasklist and workflow, spec review".
- 520: "Workflow can reach the shared panel through its existing reflect pre-review rather than requiring a second review pass." and AC4 "Workflow's Wave 4 pre-review reaches the shared component through reflect ... review findings do not silently turn its advisory check into a plan-editing or blocking step."
- Code: `src/superclaude/skills/sc-workflow-protocol/SKILL.md:91` calls `/sc:reflect --mode pre ... defaults for every other flag, no --remediate`; workflow's only own review-repair code is Wave 4R (`scripts/remediate.py`, PR #903). Under 520 workflow has no module of its own for the panel; under 549 it has one. Incompatible unless 549's "workflow module" means Wave 4R only.

**K2. Which callers belong to the target?**
- 549: reflect, tasklist, workflow, spec review, PR review (later).
- 520: spec-panel, workflow, reflect, cli-eval, cli-portify ("Other callers should reuse that path instead of creating another panel; cli-eval already delegates critique to spec-panel, while cli-portify embeds spec-panel-style review behavior today").
- Code: tasklist command and skill are retired (`install_retired_data.py:25,72`, PR #633); no `portify` path exists in `src/` or `plugins/` (`find`, empty), and 520's own 2026-11-24 review says PR #629 removed cli-portify. PR review has no code. So each issue lists one retired caller (549: tasklist; 520: cli-portify) and each lacks the other's live callers (549 has no cli-eval; 520 has no PR review).

**K3. Which finding model is "the shared model"?**
- 520 AC1: callers "use the same shared review model rather than separate copies of its definitions".
- Code and PR #940: spec-panel uses `findings-v1` plus `review-ledger/1` (`findings.py`, `ledger.py:17`); reflect shadow mode uses `findings-v2` plus `review-panel/1` (`findings_v2.py`, `panel.py:25`); stoprule (owner outcome 2026-11-29: keep-and-commit) has its own sealed ledger that "maps in part" to `review-ledger/1` (`.dev/research/spec-panel-variants-877/findings.md:554`). The `findings.md` names the conflict "C520-1" and makes "the #549 plan owner" the owner of OQ-7 (`findings.md:19, 49, 121`).
- 549 says nothing about which model wins; its plan is where the decision is assigned (by #940), but 549's text does not mention it. 520 requires one model. The merge must decide before stoprule is promoted.

**K4. Contract baseline.**
- 549: "reflect contract 1.8.0 byte-identical gate"; "No change to reflect contract 1.8.0 before the plan says so".
- 520: "the result contract remains 1.8.0".
- 549's own 2026-11-24 comment: "the current 1.9.0 contract"; code: 1.9.0 (`SKILL.md:706-709`; `panel_lint.py:187-190` accepts 1.8.0 and 1.9.0). Both bodies contradict the code and one comment of 549 contradicts 549's body.

**K5. Where PRs go.**
- 549: "merge to `master`" and "Complete work in both current worktrees, push each to a PR against `IronbellyOrg/IronClaude` and merge to `master`".
- Code and repo rule: the default and PR base branch is `integration` since 2026-11-24 (PR #824; `CLAUDE.md` "Git Workflow"); `master` takes release PRs. 520 and 487 do not say. Only 549 is affected.

**K6. Who owns the evaluation harness for "proven" and re-test?**
- 549/550: "Re-test each inside the unified panel against the same ground truth and post the results on this issue" (550 AC); 549 P5 "fold them into the unified panel and re-test them".
- 487: "Decision in the spec: build a sibling `superclaude lab` package ... and port the experiment tree" (487 comment, Part E), plus "Preflight: Assess reuse of the existing `superclaude eval` harness".
- No statement in 549 or 550 that the re-test uses 487's framework, and 487 does not list #550 or the tasklist ground truth as a task or corpus. Not a direct conflict, but two incompatible plans are possible: a hand-run re-test (as the tasklist branch did, `.dev/eval-workspaces/tasklist-review-panel/`) or a framework run.

**K7. Model policy.**
- 487 Scope 3: "Fable/Tier 0 forbidden, Opus 5.5 the ceiling and unlocked per role only by a recorded judge evaluation; validated at config time."
- Code: `review-tiers.default.json` lists `claude-fable-5-1` in `names`, `classes` and in the `anthropic-only` environment `available` list (lines 17, 23, 38 of the file), and `panel.py` has a Fable check (`_is_fable`, defined at :76, called at :122 and :149 inside the reflect-profile validation). And PR #941's note in the same file: "Named requests are not pins: production accepts silent tier failover." A config-time Fable ban (487) cannot guarantee served identity under silent failover (549 and 520 inherit this). Whether `panel.py`'s Fable check already enforces 487's ban for panel configs was not checked line by line (UNVERIFIED).

**K8. Which panel is "the default"?** (minor)
- 489 as summarised in 487's 2026-11-24 review: "default panel `t1b, t2, t2b, t3`; Tier 4 optional and off by default".
- Code: `review-default.json` selects template `wonsol` (slots tier5a, tier5b, tier5c), PR #623; `classic` (t1b, t2, t3x2) is "previous production review panel". 489 concerns the eval-framework panel, not necessarily the production default (UNVERIFIED), but both are called "the panel" across the three issues.

**K9. Close conditions.**
- 549: "Close this issue only when the new worktree exists and both old worktrees are finished and deleted." (a process condition).
- 520: "Close #520 only once the remaining adoption and integration criteria are demonstrated" (2026-11-24 next step 5; a feature condition).
- A single parent cannot have both as one close rule; merging needs separate gates (section 5).

## 3 Dependencies and ordering

Reading rule: "A before B" means B's inputs do not exist, or B's result would be wasted or contradicted, until A is done. Each line says why and where the evidence is. An arrow marked (soft) can be worked around.

Already satisfied (no ordering constraint left): 549 AC1 and AC2 (run-2 report; compare and merge, status `partial`); the tasklist half of AC4 (PR #873); 520 AC2 third-review escalation and the four AC5 test behaviours as described in 520's own check (I verified the escalation rule only through `findings.md` of #940: `spec-panel.md:261` "at most 2 fix cycles, 3 reviews").

Ordering, in the order I recommend:

1. **Decide the shared finding model (520 AC1, 549 plan input OQ-7) before anything else that ports a contract.** Why: #940 lists 11 contracts "proposed for porting" into the shared stack and makes the model decision (a digest field in `review-ledger/1`, or a mapping of stoprule's report) a condition of promoting stoprule. Porting before the decision builds on one of two models. Evidence: `findings.md:49, 57, 103, 119-121, 520-534`. Also: issues #733 (unattended `/sc:implement`) and #734 (unattended `/sc:spec-panel-stoprule`) wait on stoprule's computed verdict (PR #940 body; titles read with `gh issue view`).
2. **Write the unification plan (549 AC3) after item 1 and before any 520 per-caller sub-task.** Why: 520's 2026-11-17 and 2026-11-24 comments say the plan sets the caller order and the per-caller split. The plan also needs the #550 inventory (520 2026-11-24 step 2) and an orchestrator-mode alignment record (520 comment 2026-11-13 "Ensure work on orchestrator mode aligns with this"; 520 2026-11-24 step 2: "explicit orchestrator-mode alignment record"). No alignment record was found by 520's reviews; I did not search for one (UNVERIFIED).
3. **Document the entry point and call paths (520 AC1a, AC6 documentation) any time; it does not depend on the plan.** Why: it describes what exists today (spec-panel via `document_review_loop_prompts.md:68-70`; reflect shadow via `SKILL.md:338-349`; workflow via reflect `SKILL.md:91`). This can start now and feeds the plan. (soft)
4. **#550 inventory (cheap, independent) before the tasklist branch is declared closed; #550 incorporation and re-test after the unified panel exists and after a harness choice.** Why: 550's own text. The branch is already merged (#873), so the "before the tasklist worktree is deleted" deadline is now only about evidence not being lost, which #873 and #886 already protect. Re-test needs a measurement method: either the hand-run rig used on the tasklist branch or 487's framework (K6). Choose before scheduling.
5. **Reflect engine rollout (520 AC3) after the plan and after a decision on the default engine.** Why: `--t2-engine` defaults to `legacy`; `panel` is only "from Stage 3" (`SKILL.md:309-328`); nothing in `cli/reflect/` imports `cli/review/`. Each cutover step must pass the no-regression gates of 549 (contract 1.9.0 fixtures, 38 verdict tests, `panel_lint`). Owner of the default-engine decision is not named in any of the three issues (520 comment, "Open questions", names it as unanswered).
6. **Workflow Wave 4 opt-in (520 AC4) after item 5 (soft), and independent of Wave 4R.** Why: workflow reaches the panel only through reflect's defaults, so quick depth never reaches it (PR #969, open) and the default engine is `legacy`. Changing Wave 4 to `--t2-engine shadow` is a decision, not a build step.
7. **Spec-panel stoprule commit, diffgate fold (issue #877, PR #940 outcomes) after item 1 for the parts that touch the shared ledger; the prose-only folds (held-count disclosure, fix map per hunk, `findings.md:533-534`) can go first.** #878 and #734 wait on #877 (PR #940 body).
8. **487 framework before any claim of "better review quality" that the plan wants as a gate; not before the plan itself.** Why: 487 Acceptance and 487 Why ("Stored baselines drift", "n=6 runs could not separate any design from the baseline") say quality claims need concurrent baselines and a ledger. 487 is blocked by an owner decision that is still unanswered (487 2026-11-24 step 1: whether the headless-Claude backlog rule covers it; related #560, #561, #562) and has no code. So: 549 gates that are deterministic (tests, contract fixtures) must not wait for 487; gates about review quality do.
9. **Tier and panel data alignment (#489, which says it needs #487 and #488 landed) after 487's policy work, and coordinated with `review-tiers.default.json` edits.** That file moved three times since 2026-11-24 (#941, #947, plus the gateway note); #489's layout change would be a fourth. #488 is closed.
10. **549 worktree closure (AC4 research half, AC5, AC6, AC8) last, as a checklist.** Why: closing needs a repo and Orca check that no one on this machine can do from the issues alone. Prerequisite: account for the 13 `ironbelly/shadow-runs` commits not in integration (impact report, section 2).

Dependencies that run the other way (a later item changes an earlier decision):
- 487's policy validation (Fable ban, Opus ceiling) could force edits to `review-tiers.default.json` and `panel.py`'s Fable check after the plan froze the panel data.
- 552 and PR #582: any shared interface must carry consequence-based grading and `review fixcheck` (520 comment 2026-11-17). This is a constraint on items 1 and 2, not a later step.

## 4 Risks

Format: risk, who is exposed, what triggers it, evidence. Inference is marked.

**To 549 (from 520 and 487)**
- R1. 520's per-caller work starts before the plan exists, and lands changes in `skills/sc-reflect-protocol/SKILL.md` and `cli/reflect/` that 549's no-regression gates have not yet been defined for. Trigger: 520 acceptance criteria are open and individually workable (for example AC3, AC4). Evidence: 520 2026-11-17 step 2 says the per-caller split follows the plan, but nothing blocks starting early (520 has no blocked-by edge, per its 2026-11-24 review). Partial guard only: `MERGED-review-panel-unification.md:949` says `tests/cli/reflect/test_shadow_skill_contract.py` requires an uncommitted SKILL.md diff to fall inside named sections, and `panel_lint.py` pins field names. That text describes uncommitted diffs; whether a committed edit outside those sections fails CI was not checked (UNVERIFIED).
- R2. 487 absorbs the quality-gate part of 549. 487 is XL (2026-11-24 review: Complex / XL), has no code and is waiting on an owner decision about the headless-Claude backlog rule. If the plan makes 487 a prerequisite of every gate, 549 stalls with it. Evidence: 487 2026-11-24 "Needs: an owner decision ... before any build starts".
- R3. Silent failover makes served-model identity unverifiable. PR #941's note in `review-tiers.default.json` says "Named requests are not pins: production accepts silent tier failover. Eval scoring stops as INVALID for unserved, substituted or unknown served identity." Any quality gate or #550 re-test run through the gateway can stop as INVALID or, if recorded loosely, compare different models. Evidence: `review-tiers.default.json` gateway note; PR #941 body.
- R4. The evidence base for "proven" is weaker than the issues assume. #890 (open) reports a counting defect in the severity-test analysis, a joint report that cannot be rebuilt, and lost files; PR #886 says the confirming test of `wonsol` missed its bar. If the plan treats `wonsol` or the severity result as a gate, the gate rests on this. Evidence: #890 body; PR #886 body.
- R5. The stoprule keep-and-commit adds a second ledger shape to the repository until OQ-7 is settled (`stoprule.py` 2,050 lines per `findings.md:546`). 549's "one shared core" goal is violated by an owner decision that is already made. Evidence: PR #940 outcomes; `findings.md:546, 554`.

**To 520 (from 549 and 487)**
- R6. 549's plan is unwritten and has no owner or date; 520's acceptance criteria cannot be cut into sub-tasks until it exists. Evidence: 520 2026-11-17 step 2; 549 AC3 unticked; no plan file (impact report section 2).
- R7. 549's thin-module list includes a retired caller (tasklist) and excludes cli-eval; 520's list includes a removed caller (cli-portify). A merged plan that copies both lists carries two dead entries. Evidence: `install_retired_data.py:25,72`; 520 2026-11-24 step 1 and PR #629 as listed in 520's review.
- R8. 520 AC1 requires one finding model, which collides with the accepted stoprule outcome (K3). Without a ruling, 520 AC1 can never be met while stoprule is promoted. Evidence: `findings.md:49-57, 554`.
- R9. 520 AC4 as written cannot be met (workflow uses defaults, quick depth never reaches the panel; PR #969 adds the quick-depth rule). A plan that adopts 520's text unchanged would add an unachievable criterion. Evidence: `sc-workflow-protocol/SKILL.md:91`; PR #969 body; sibling check on 520 reaches the same reading.

**To 487 (from 549 and 520)**
- R10. Panel changes alter what 487's scoring harness consumes. 487 was specified against the #346 hand-run harness and findings format (`findings-v1`, hand-run transcripts). If 549 moves callers to `findings-v2`/`review-panel/1` or adds a ledger digest, 487's ledger and replay inputs change. Evidence: 487 Why and Acceptance ("Reproduce the published ledger numbers ... from stored transcripts"); `findings_v2.py`, `ledger.py:17`. Inference: the replay of old transcripts does not touch the new code, but any new run does.
- R11. Grading rule drift. 487's ledger counts 20 blocking defects out of 44 under the #346-era rule; PR #582 (merged 2026-11-17) changed blocking to Decision, Missing, Safety only (520 comment 2026-11-17). A ledger scored under the older rule is not comparable with runs graded under the new one. Inference from the two dated texts; the ledger itself was not opened.
- R12. A default-panel change (wonsol replaced classic, PR #623; model replacements, PR #947) changes baselines. 487 says "Stored baselines drift (the same design cost 0.53x tokens when re-run), so baselines must run concurrently". Each tier-data edit invalidates stored baselines. Evidence: 487 Why; `review-tiers.default.json` version 1.3.0.
- R13. Policy mismatch (K7): 487's Fable ban versus panel data that still lists Fable in its anthropic-only environment. Evidence: `review-tiers.default.json:17, 23, 38`.
- R14. 487 and 549 both have an unanswered owner decision. 487: headless-Claude backlog rule. 549: whether `issue-549-rpanel` counts as the unification worktree; who is the plan owner. Merging the three without resolving them puts two blockers on one parent.

## 5 Recommendation for the merge

Proposal for the Opus session that builds the parent issue. Statuses refer to `.dev/issues/review-panel-unify/issue-549-pr-impact.md`, section 2.

**Shape.** One parent issue, "Review Panel unification", with ordered sub-issues. The parent's close rule is feature adoption (520's "remaining adoption and integration criteria are demonstrated"). The worktree transition of 549 becomes one sub-issue with its own checklist, so that a process closure condition does not hold the feature open (K9). 487 stays a separate track linked as a dependency of the quality gates, not a sub-issue of the parent (it is a framework with its own XL scope, an unanswered owner decision and no code).

**549 items: keep in the unified plan**
- Shared core in `src/superclaude/cli/review/` and the thin-module idea, with the list corrected to callers that exist (K2): spec review, reflect, workflow (through reflect, K1), cli-eval (indirect, documentation only); PR review as a deferred item without a sub-issue.
- The unification plan itself (549 AC3) as sub-issue 2, including branch order, migration, risks and the stacked-PR decision.
- No-regression gates (P2), rewritten: contract 1.9.0 plus recorded 1.8.0 fixtures through `panel_lint`; 38 verdict tests; `review fixcheck`/consequence grading carried; a separate quality-gate slot that waits on 487 or a hand-run harness (section 3, item 8).
- Sub-issue #550 (keep as is, but split capture of evidence, already partly done by #873 and #886, from re-test, which waits on a harness choice). Link #890.
- `/sc:pr-submit --monitor 3` and the branch-name decision (K5, with `integration` as PR base).
- The #940 port list and OQ-7 (new input).

**549 items: already done**
- AC1, AC2 (status `partial`), AC7 link half, tasklist-branch half of AC4 (#873), the "pin and fold `c44c98a77`" step (both commits in master). Tick or remove them; do not recreate as sub-issues.

**549 items: superseded or obsolete**
- "reflect contract 1.8.0 byte-identical gate and the 36-test matrix" (superseded by 1.9.0 and 38 tests).
- "merge to `master`" (superseded by PR base `integration`).
- "thin tasklist module" (retired command; keep only experiment designs under #550).
- The "#520 still describes #519 as open" observation (obsolete: 520 body now says merged).
- The `feat_review-panel/<name>` naming, unless the owner keeps it as a deliberate exception to the `<login>/issue-<N>` rule.
- P1's baseline pin for run 2 (the branch is merged).

**520 items that move into the unified plan**
- AC1a (entry point and call-path document) as an early, independent sub-issue (section 3, item 3); AC1b (name the one finding model) as sub-issue 1, first in order (section 3, item 1).
- AC2 residue: end-to-end run of first review, revision, re-review and escalation (unit tests only today, per 520's check).
- AC3 as the reflect engine rollout sub-issue, rewritten to "shadow exists, legacy is default, `panel` does not exist yet".
- AC4 rewritten as a decision (does Wave 4 opt in to shadow, or does reflect's default change), keeping Wave 4 advisory and Wave 4R separate.
- AC5 caller integration checks (the unit-test half is done per 520's check).
- The orchestrator-mode alignment record (520 comment 2026-11-13; 549 does not mention it).
- Drop 520's cli-portify clause and the nonexistent file name `data/review-panel.default.json`.

**487 items**
- Keep separate. Link as dependency of (a) quality gates and (b) #550 re-test, and note its unanswered owner decision (headless-Claude backlog rule) on the parent. Take from 487 only what 549 needs now: the concurrent-baseline rule and the blind-ledger method, as constraints on how the plan words its quality gates.
- Reconcile before merge: the Fable ban (K7), the blocking definition after #582 (R11), and the finding formats the harness will read (R10).

**Suggested sub-issue order**
1. Shared finding model ruling (520 AC1b, OQ-7, stoprule promotion).
2. Unification plan (549 AC3), with gates split into deterministic and quality gates.
3. Entry-point and call-path documentation (520 AC1a, AC6 docs), may run in parallel with 1 and 2.
4. Spec-panel path: stoprule commit, diffgate fold (#877; unblocks #733 and #734), end-to-end loop evidence.
5. Reflect engine rollout under the gates.
6. Workflow Wave 4 decision (and #969).
7. #550 inventory then re-test (after a harness choice; link #890).
8. Panel and tier data alignment with #489 and 487's policy.
9. Worktree transition closeout checklist (549 AC4 research half, AC5, AC6, AC8): includes the 13 `shadow-runs` commits and the question whether `issue-549-rpanel` counts.

**Decisions the owner must make before the parent can be written without guessing** (each stated in the impact report, section 5 where marked): (a) which finding model wins (K3); (b) whether workflow is a module of its own or only reached through reflect (K1); (c) whether tasklist stays in the target (K2); (d) who owns the default-engine decision for reflect; (e) whether 487 is a prerequisite of quality gates; (f) whether `wonsol` is protected by the gate or still provisional, given #886 and #890.
