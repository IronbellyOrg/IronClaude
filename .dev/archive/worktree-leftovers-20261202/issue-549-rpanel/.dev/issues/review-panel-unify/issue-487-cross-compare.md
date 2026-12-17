# Issue 487 cross-comparison with issues 549 and 520

## 1 Overlap and duplicate work
**Sources read:** body and all comments of #487, #549 and #520 (`gh issue view`), including the two sibling impact comments posted 2026-12-01T06:32Z on #549 (`issuecomment-7302999840`) and #520 (`issuecomment-7302999299`); the body of #550 (sub-issue of #549) and the title of #531. Statements below about #549 and #520 quote their bodies or comments and are not re-verified by me unless a file and line is given. I did not read the sibling workers' report files.

**How the three relate in one sentence.** #520 and #549 build and unify the product (a shared Review Panel core in `src/superclaude/cli/review/` called by spec-panel, workflow, reflect); #487 builds the measuring instrument (a framework that runs experiments on review loops and scores them). The overlap is in the shared plumbing both need: tier and slot config, policy, telemetry, finding and ledger models, ground-truth scoring.

| # | Item in #487 | Matching item in #549 / #520 | Overlap and what it means |
|---|---|---|---|
| 1 | Item 1, slot map for mock versus live models (spec B3.3) | #520 Proposed Solution: "Reuse the existing panel/tier configuration"; #520 components list `panel.py`, `data/review-tiers.default.json`; #549 Components: `cli/review/panel.py` "panel templates and tier resolution" | Duplicate concept. The tier file already has `environments` with `stand_ins` for `anthropic-only` and `gateway` (`review-tiers.default.json:29-41`) and `resolve` (`review/panel.py:585`). A `slots/<env>.yaml` in `lab` would be a second format for the same thing. |
| 2 | Item 3, policy (Fable/Tier 0 ban, Opus ceiling) | #520 AC3 (reflect panel path keeps its contract); the reflect Tier 2 profile `validate_reflect_profile` (`panel.py:80-134`) | The Fable/Tier 0 ban is already implemented once, for `reflect-*` templates only. 487 item 3 is a second, broader implementation of the same rule. Put one check in `panel.py` for all templates; 487 adds the Opus ceiling and unlock on top. |
| 3 | Item 4, instrumentation (tokens, lanes, dollars, 1% reconciliation) | #520 AC5: "preserved telemetry validation", tests for `telemetry.py`; #549 "value capture" | `review/telemetry.py:74-80` already records tokens in/out/cache and wall time per reviewer record. 487 must extend this record (lane, dollars, reconciliation) instead of keeping its own token matcher (`.dev/research/346-review-loop-experiments/p17/tokens_models.py`). |
| 4 | Item 5, blind ledger scoring, versioned ground-truth ledgers | #520 AC1 "one shared finding model"; #520 comment: open conflict C520-1 (stoprule's report and sealed ledger do not map to `review-ledger/1`); #549 comment: OQ-7 (how stoprule's sealed ledger converges with `review-ledger/1`); #550 "16-defect ground truth and blind judges" | Overlap in need, with a naming trap. There are now four things called "ledger": (a) `review-ledger/1`, a per-run finding-status file (`review/ledger.py:1-6`); (b) stoprule's sealed claim ledger (PR #940); (c) the retired spec-panel `ledger` variant (PR #940); (d) 487's S1 defect ledger, the ground truth (`.dev/research/346-review-loop-experiments/p17/ledger.json`). Only (d) is a ground-truth set; #550's 16-defect ground truth is a fifth, tasklist-side one. The unified plan should give (d) and the ground-truth sets one name and one format. |
| 5 | Item 5 mechanical checks | #520 AC2/AC5; #582 added `review/fixcheck.py` | Mechanical-check layer partly exists (`fixcheck.py:1-12`); 487 should call it, not rewrite it. |
| 6 | Component registry and ablation generator (item 7, spec B11); arms built from spec-panel variants | #549 plan input: port list of 11 contracts from the five variants (per #549 comment on PR #940); #550: fold proven tasklist designs and re-test | Same candidates, two owners. #549/#550 decide which designs become core; 487's registry would list the same designs as arms. Without one inventory, the same design gets tracked twice. |
| 7 | Item 6 promotion ladder with a human gate; hold-out | #549 "no-regression gates"; #520 "Prove the reflect rollout gates ... before enabling authoritative panel execution" (2026-11-24 comment) | The reflect cutover (legacy to shadow to panel) needs a quality decision. The 2026-11-17 comment on #520 says the 15 shadow runs "were not blind-scored" and give no verdict. The decision method (pre-registered rule, blind scoring, concurrent baseline) is what 487 items 5-6 build. So a #520 AC (rollout gate) leans on a 487 capability. |
| 8 | Item 9 and Part D, spec-template experiments | None in #549/#520 | No overlap. 487-only. |
| 9 | Items 7, 8 (automation, library growth) | #531 Shadow Run Module (only the title read); #549 lists #531 as related | Possible overlap with #531's shadow runs (watcher, background runs). Not read in detail: UNVERIFIED. |
| 10 | Acceptance criterion 4 / spec A5 (no config resolves to Fable) | #520 AC for reflect keeps result contract; tier file lists `claude-fable-5-1` under `classes` and `anthropic-only.available` (`review-tiers.default.json:23,38`) | Same fact seen from two sides: the product tier file still carries a Fable entry; only the reflect profile rejects it. |
| 11 | Open question "do task-execution loops (`/sc:implement`, `/sc:workflow`) join" | #549 "thin modules for reflect, tasklist and workflow"; #520 "Workflow's Wave 4 pre-review reaches the shared component through reflect" | Scope collision on "workflow". 487 asks whether to evaluate it; 549/520 route its review through reflect. Both need the same answer on who owns the Wave 4 / Wave 4R boundary (advisory versus remediation, per #520 comment). |
| 12 | Tier layout `t1b,t2,t2b,t3`, no `t4` (#489 and spec Appendix D) | #520 components: `review-panel.live7.json`, `review-tiers.default.json`; default panel `wonsol` (`review-default.json`) | Three panel shapes exist in code: `classic` (4), `live7` (7 incl. `t4` x2), `wonsol` (3 on tier5 seat labels). 487's baseline is none of them (it uses the old ab5 panel `t1b,t2,t3,t4`). |

## 2 Contradictions
1. **Where the shared code lives.**
   - #487 comment 2026-11-10 (spec Part E): "build a sibling `superclaude lab` package that imports cliEval utilities, `ClaudeProcess` and the swarm transports as libraries"; spec E4.1: "Build a new package `src/superclaude/cli/lab/` ... its own schemas (`lab/*.schema.json`), run store and exit-code mapping".
   - #549 Feature Summary: "Unify the three overlapping review efforts into one shared Review Panel core in `src/superclaude/cli/review/`".
   - #520 Proposed Solution: "Consolidate the existing #346 panel and review-loop work into the reusable component ... Reuse the existing panel/tier configuration, findings handling, merge/ledger helpers and telemetry".
   - Incompatible if built as written: `lab` has its own schemas and its own run store, while `review/` already owns panel, tier, telemetry, manifest and ledger formats. Neither issue says which owns tier files, telemetry records or run manifests. Part E was decided before `review/telemetry.py` and `review/manifest.py` existed in master (first added 2026-11-11 and 2026-11-12, `git log --diff-filter=A`).
2. **Opus use in a role.**
   - #487 spec A5 (`SPEC-AND-CONTEXT.md:96`): "Opus 5.5 (Tier 1a) is the ceiling and used sparingly or not at all; allow Opus in a role only when an eval shows it is significantly better than Sonnet"; B5 R-POL-1: `opus_roles_allowed` "(empty by default)".
   - Shipped product (#520/#549 territory): five reflect panel templates put a `tier1a` slot in every Tier 2 review, e.g. `src/superclaude/cli/review/data/review-panel.reflect-pre.json:11` (`{"slot_id": "t1a", "tier": "tier1a", ...}`), and `tier1a` lists `claude-opus-5-5` first (`review-tiers.default.json:5`); its description says it resolves to "sonnet, haiku, opus".
   - So the product runs Opus in a reviewer role with no recorded judge evaluation, which 487's policy would reject if it applied to those panels. The issues do not say whether the 487 policy governs the product panels or only lab arms.
3. **Fable ban scope.**
   - #487 acceptance 4: "no configuration can resolve to Fable"; spec A5 `:96`: "forbidden in all pipelines".
   - Code: only `reflect-*` templates are checked; `validate_reflect_profile` docstring "Generic panels are not checked" (`panel.py:87`). `classic`, `live7`, `wonsol` and any user template are not.
   - #520 and #549 do not mention the ban. The 487 acceptance cannot be met by a lab-only check if the product panels stay unchecked.
4. **Reviewer count and panel shape.**
   - #487 experiments: `live7` is seven reviewers, and the framework baseline uses the ab5 panel one-per-tier `t1b,t2,t3,t4`; #489 wants `t1b,t2,t2b,t3`.
   - Reflect profile: `_REFLECT_MAX_REVIEWERS = 3` (`panel.py:73`); a generic panel allows 1..8 (`panel.py:247`). #520 AC3 requires the reflect path to "preserve its caller-facing result contract", and the default panel is 3 reviewers (`wonsol`).
   - 487's best-measured shapes (7-wide) are not allowed for reflect templates. If the unified panel keeps the 3-reviewer cap for reflect, 487's findings on wider panels cannot be adopted there without lifting it.
5. **What counts as the baseline contract and branch.**
   - #549 body: "reflect contract 1.8.0 byte-identical gate and the 36-test verdict matrix", "merge to `master`". #520 body: "result contract remains 1.8.0". Per the #520 and #549 sibling comments, the contract is now 1.9.0 and the base branch is `integration` (PR #824); I confirmed #824's title and merge (list of PRs) but not the 1.9.0 text.
   - #487 does not name a contract version or branch target, but its G2 acceptance (spec `:390`: "land within the historical band, loop tokens 53.6k +/- 25%") assumes the review loop it measures is unchanged. Merging #549/#520's changes to spec-panel and reflect before G2 is run moves that baseline. 487 itself says "Stored baselines drift (the same design cost 0.53x tokens when re-run)".
6. **Tasklist.**
   - #549 Proposed Solution: "thin modules for reflect, tasklist and workflow". #550 folds tasklist experiment designs into the unified panel.
   - The tasklist command family was removed in PR #632 (commit af5fb69eb, 2026-11-18, title "remove the roadmap, tasklist and sprint family"), which I confirmed with `git log`; the #549 sibling comment cites `install_retired_data.py:25,72` for the same fact (not read by me).
   - #487 treats "task review loops" as in scope ("spec/task review loops", body Summary); with tasklist retired, the "task" half of 487's name has no host except `/sc:workflow` plans.
7. **Dependency direction of #489.**
   - #487 2026-11-24 comment: 487 "Blocks: #489's framework-policy and configurable-panel portion".
   - #489 body: "Do this after both of these have landed: (1) the experiment/framework work from #346 and #487 is merged, and (2) #488 is deployed".
   - #520 2026-11-24 comment: #487 and #489 are "Related, not established hard prerequisites ... No source requires all of these broad features to finish before #520."
   - Code: `tier2b` is already in the product tier file (`review-tiers.default.json:8`) and `live7` uses it. So #489's product-side work is mostly done without 487; only its harness half (ab5) is open. The three issues describe the dependency in three ways.

## 3 Dependencies and ordering
Ordering that follows from the overlaps. "Before" means the earlier item removes a rework risk for the later one; none of these is a formal GitHub blocked-by edge (the 2026-11-24 comments on #520 and #487 say there are no such edges).

| Order | What | Why |
|---|---|---|
| 0 | Owner answers the headless-Claude backlog question on #487 | #487's own gate (2026-11-17 and 2026-11-24 comments, still unanswered). Nothing in #487 should start before it. It does not gate #520 or #549, so those proceed. UNVERIFIED whether the same rule touches reflect's headless Tier 2 swarm runs. |
| 1 | #549 unification plan (its AC3): where shared formats live (tier file, panel template, telemetry record, run manifest, finding model, ledger names) and which reflect engine is default | #487 P0 writes schemas for slot map, policy and ledger (spec B17 P0). If P0 runs first it freezes a second set of formats. The plan answers contradiction 1 above. |
| 1 | #520 AC1(b), "name the one shared finding model" (per the #520 sibling comment), and conflict C520-1 | #487's parser and quarantine (spec B16 test 4, "tolerant parse on the 18 real reports") and scorer must target one finding model. Until it is named, 487 parses three. |
| 2 | One Fable/Tier 0 check for every panel template in `review/panel.py`; then 487 adds the Opus ceiling and `opus_roles_allowed` on top | Avoids two policy validators (contradictions 2 and 3). Small change; belongs in the unified core, not in `lab`. |
| 2 | Part E refresh of the spec (stale sprint/companion premises, new model names, `lab` versus `review/` host) | Without it, P1 would plan on code that no longer exists (`cli/sprint/` removed in PR #632; the companion script removed in PR #656). Cheap, documentation only. |
| 3 | #550 inventory (can start now) and fold-in (after #549 plan); its re-test step | The re-test needs ground truth and blind judges. Either the hand-run rig (exists under `.dev/eval-workspaces/tasklist-review-panel/` and `.dev/research/346-review-loop-experiments/`) or 487 P3 (scoring, not built). To avoid a circular wait, #550 should re-test on the hand-run rig and treat 487 as an upgrade later. |
| 3 | Reflect engine cutover gates (#520 AC3, #549 no-regression gates) | Need a decision method on review quality. 487 items 5-6 (blind scoring, concurrent baseline, pre-registered rule) are that method; its P3 subset (scoring and statistics, no engine) is enough. Until then cutover is decided by hand, as #886 shows (test missed its bar; owner kept `wonsol`). |
| 4 | #489 product side (tier file, live7, wonsol) | Already done in code. Only the ab5 harness update remains and it is experiment-tree work, so it does not need to wait for 487 P1-P7. Decouple it. |
| 4 | 487 P0 (schemas, policy validator on top of the shared check, frozen assets) | After 1 and 2. |
| 5 | 487 P1 (engine) to P3 (scoring, stats) | P3 first for the cutover decision (row 3), P1 can follow. The spec orders P1 before P3 (`:398-401`); the cutover need suggests building the P3 golden replay G1 (ab4/PN1 from stored transcripts, spec `:389`) before the engine. UNVERIFIED that P3 can run standalone without P1; the spec's phase table does not say. |
| 6 | 487 P4-P7 (automation, gateway backend, corpus, registry) and Parts C and D | Independent of #520/#549 except that the component registry should read the plan's design inventory (#550) rather than start its own. |
| Last | Contribution evidence/ROI gate (`src/superclaude/core/HOW-WE-WORK.md:266`) | Depends on evaluation work "such as issue 487", per that sentence. No dependency on #520/#549. |

**Things that must NOT be reordered:** do not build `lab` run-store and telemetry before #549's plan names the owner of those formats; do not change spec-panel or reflect loop prompts (#520/#549 work, stoprule fold per #940) between taking 487's baseline runs and the runs they are compared to (487 requires concurrent baselines, per its own findings).

## 4 Risks
**Risks to #487 from #549 / #520**
1. Moving target. #549 and #520 reshape `src/superclaude/cli/review/` (finding model, ledger convergence C520-1, reflect default engine, stoprule fold per #940). If `lab` imports `review/` as a library (as spec E4 does for cliEval), each reshaping breaks it. Mitigation: import only the stable pieces (tier file, `validate_panel`, `resolve`), and pin versions via the existing schema ids (`review-panel/1`, `review-tiers/1`, `review-telemetry/1`).
2. Baseline drift for G2/G3. Spec G2 (`:390`) asks a fresh baseline to land in a historical band. Changes to spec-panel prompts (consequence grading #582, stoprule, review-loop rules) between the original runs and a re-run change what is measured. Golden replay G1 (stored transcripts) is not affected.
3. Arms disappear. Three of five spec-panel variants are retired and `diffgate` is folded (PR #940), so recorded arms based on them have no product counterpart. The default panel `wonsol` was kept after missing its bar (PR #886). The set of "what we deploy" shifts under any experiment.
4. Config drift in model names. GLM/Qwen lists changed (PR #947); spec and ab5 harness still carry old names. A live slot map copied from the spec resolves to models that are no longer in the tier.
5. Silent failover. `model-aliases.md:129`: "A named ID is not a pin ... Production accepts silent failover". 487's R-POL-3 and "never trust the alias" fit, but any shared panel resolution in `review/` that does not record the served model weakens 487's data. The tier file's gateway note (`review-tiers.default.json:31`) already says eval scoring must stop as INVALID on substitution.
6. Owner capacity. #549 (XL), #520 (L), #487 (XL) all need the same few owners; #549's close condition is process (worktrees) rather than code. If 487 is sequenced behind them without a date, the "contribution gate" dependency (`HOW-WE-WORK.md:266`) waits.

**Risks to #549 / #520 from #487**
7. Second format. If `lab` ships its own slot map, run store and telemetry, the unified panel gets a parallel config path; later fixes (tier changes, Fable ban) must land twice. This is the main risk the merge should remove.
8. Policy conflict. 487's `opus_roles_allowed` empty-by-default would, if applied, reject the five reflect templates that use `tier1a` (Opus first). Either the policy is lab-only, or those templates need a recorded judge evaluation first.
9. Scope pull. 487 includes spec-template experiments (Part D) and a model-release watcher (item 7); taken into the unification they widen #549's close condition. Keep them out of the merged plan's critical path.
10. Evidence standards. 487's promotion ladder (pre-registered rule, Holm, hold-out, human gate) is stricter than what #549/#520 use today (shadow runs "not blind-scored", per the #520 2026-11-17 comment; the `wonsol` confirm test missed its bar). If 487's standard becomes a gate for rollout, #520 AC3 slows down; if it does not, 487's results will not decide product defaults. The merged plan should say which.
11. Headless-Claude rule. If the unresolved backlog rule also covers reflect's Tier 2 swarm runs, shadow and panel runs under #520/#549 stall for the same reason as 487. UNVERIFIED.
12. Naming collision on "ledger" (see overlap row 4) causes wrong-file edits and wrong claims in issue bodies. Cheap to fix now, expensive later.
13. Retired surfaces still listed. #549 names "tasklist" modules and `feat_review-panel/<name>` branches that the repo no longer supports (tasklist removed in #632; branch rule `<login>/issue-<N>` per #549's sibling comment, not re-verified by me). Merging 487 into that plan would copy stale items.

## 5 Recommendation for the merge
**Principle.** Keep #487 as its own measurement track under the unified parent, sequenced after the plan that names the shared formats. Do not fold its build into #520's caller-adoption work, and do not let `lab` define a parallel panel config.

**Items of #487 that belong in the unified plan (as ordered sub-issues)**
1. Gate: owner decision on the headless-Claude backlog rule (#487's own blocker). Sub-issue 0, no code.
2. Shared policy check: one Fable/Tier 0 check for all panel templates in `review/panel.py`, then the Opus ceiling and `opus_roles_allowed` (item 3, acceptance 4). Deliver inside the core, as part of #520/#549's plan. Decide whether the Opus rule applies to `reflect-*` templates that use `tier1a`.
3. Spec refresh (documentation only): replace Part E premises that are false (sprint scheduler removed, companion removed, model names, panel shapes, `lab` versus `review/` host).
4. Instrumentation extension (item 4): add lanes, dollars and reconciliation to the `review-telemetry/1` record rather than a new store.
5. Scoring and statistics subset (items 5, 6; spec P3 with golden replay G1): what the reflect cutover and #550 re-tests need to decide quality. Build against the one finding model that #520 AC1(b) names.
6. Engine and automation (items 2, 7; P1, P4-P7): later, after 1-5; can stay in #487 as a separate epic.
7. Library and spec-template experiments (items 8, 9; Parts C, D): keep in #487, off the critical path.

**Items superseded or to drop**
- Spec Part E host choice "new `lab` package with its own schemas, run store and telemetry" (E4.1): supersede with "`lab` reuses `review/` formats and imports `validate_panel`/`resolve`", unless the unified plan shows `review/` cannot host them.
- Spec model names (GLM 5.3, Qwen 3.8, Terra at tier3) and the `t1b,t2,t3,t4` ab5 panel: superseded by PR #947 and the shipped tier file.
- Arms from retired spec-panel variants (`ledger`, `ponytail`, `armb`; `diffgate` folded): drop from the registry seed (PR #940).
- E4.3 and the companion-based hardening plan: supersede with "restore from git history first" (code deleted in PR #656).
- The `cli/sprint/` scheduler reference (E5): drop (removed in PR #632).
- The "task review loops" scope for tasklist: drop; only `/sc:workflow` plans remain as task-side documents.
- Open question B19.1 (command surface): resolved by this merge if the host decision above is taken.

**Items already done (partly)**
- Preflight reuse assessment and port target: decided in the spec; no code.
- Fable/Tier 0 ban: done for `reflect-*` templates (`panel.py:80-134`).
- Per-record token and wall-time fields: `review/telemetry.py:74-80`.
- Mechanical checks over fix edits: `review/fixcheck.py`.
- Mock versus live environments with stand-ins: `review-tiers.default.json:29-41`.
- `tier2b` in the product tier file and `live7`: done; #489's product side needs no 487 work. The ab5 harness part of #489 is not done.
- Served-model proof for named ids on the gateway (agent-file route): PRs #935, #960, #964 (open: #972, #983).

**Not done and unchanged by any of this:** declarative task/arm/experiment files, DAG engine, quarantine queue, defect-ledger scoring and calibration, permutation/Holm/MDE, release watcher, campaign budgets, spec library, spec-template experiments, all four acceptance criteria.

**Suggested edits to the parent issue text (for the Opus merge session)**
- State the principle above and the sequence in the Dependencies table (section 3).
- Rename the ground-truth artifact to "defect ledger" or "ground-truth set" everywhere and keep "ledger" for `review-ledger/1` only; record C520-1 and OQ-7 as the blocking decision for the finding model.
- Carry forward #549's open questions about branch naming and the "new unification worktree" separately; they are process items, not part of 487.

**What I could not settle and the merge session should check:** whether #487 P3 can be built before P1 (spec does not say); whether #531 duplicates 487 items 7-8; whether the headless-Claude rule covers reflect's swarm runs; whether the owner wants the 487 Opus policy to apply to the shipped reflect panels.
