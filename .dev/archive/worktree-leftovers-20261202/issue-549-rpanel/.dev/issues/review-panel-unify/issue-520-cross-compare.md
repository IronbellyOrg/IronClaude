# Issue 520 cross-comparison with issues 549 and 487

## 1 Overlap and duplicate work
Sources: body and all comments of #549 (Review-Panel Merged Efforts, OPEN, 4 comments) and #487 (Re-useable Spec-Task Eval Framework, OPEN, 4 comments), read on 2026-12-01; #520 as in `issue-520-pr-impact.md`. I did not read #489, #550, #531 or #552 themselves; what I say about them comes from the comments of #487, #549 and #520 (marked "second-hand").

Short version: #520 and #549 are one programme described twice (520 = what to build, 549 = how to sequence and migrate). #487 is a different product (an experiment rig) that touches the panel only at its inputs (panel configuration, finding ledger, telemetry).

| #520 item | Matching item elsewhere | Same thing? |
|---|---|---|
| Summary / Proposed Solution: consolidate the #346 panel into one reusable component with caller adapters | #549 Feature Summary: "one shared Review Panel core in `src/superclaude/cli/review/`, with thin modules for reflect, tasklist and workflow, spec review, and later PR review" | **Duplicate goal.** 549 adds two callers 520 does not name (tasklist review, later PR review) and states the "thin module" shape 520 leaves "Not known yet" |
| Components Affected: `panel.py`, `findings.py`, `reflect/ensemble.py`, `reflect/contract.py` (plus 10 more files) | #549 Components Affected: the same four files | **Duplicate list**; 549's list is a strict subset of 520's |
| AC3: reflect keeps its caller-facing result contract | #549 Proposed Solution: "reflect contract 1.8.0 byte-identical gate and the 36-test verdict matrix"; Out of Scope: "No change to reflect contract 1.8.0 before the plan says so" | **Duplicate gate.** Both use the 1.8.0 number; the code is at 1.9.0 (`cli/reflect/panel_lint.py:187-189`), so both are stale |
| Related Issues: #519 merged stages, #531, #487, #489, #488, #346 | #549 Related Issues: #520, #346, #531, #487, #519, #488, #489 | Same cross-links. 549 also lists IronbellyOrg/Coder#505 and #546; 549's own 2026-11-24 review says #546 is unrelated |
| 2026-11-24 review step 2: "Finish the unification plan tracked by #549, capturing #550's proven-design inventory" | #549 AC3 "The unification plan is written" and AC "sub-issue for proven tasklist-experiment designs created and linked" (done: #550) | **Same deliverable** counted as a step in 520 and as an acceptance box in 549 |
| AC1 "one shared review model, not separate copies" | #549 plan scope "value capture, no-regression gates, migration" | 549's plan is where the model choice has to be written down; 520 has no other place for it |
| AC5 `telemetry.py` validation tests; telemetry kept | #487 scope 4 "Instrumentation: tokens per step/model/lane, dollars, wall time, reconciliation within 1%" | **Possible duplicate schema.** `src/superclaude/cli/review/telemetry.py` records review-run telemetry; 487 plans its own per-step token accounting. Not the same fields, but nobody has said which one the other reads |
| Panel templates and tiers (`review-tiers.default.json`, `review-panel.*.json`) | #487 scope 1 "slot map (mock stand-ins vs live models)", scope 3 "Policy: Fable/Tier 0 forbidden, Opus 5.5 the ceiling", and #489 (second-hand) "update the eval-framework panel tiers and live alias map" | **Duplicate configuration surface.** The panel resolver already enforces exclusions and tiers (`tests/review/test_review_panel_exclusion.py`, `panel.py:520-`); 487 plans to re-validate the same rules in its own config |
| `ledger.py` (`review-ledger/1`, per-run finding ledger) | #487 scope 5 "blind ledger scoring ... versioned ledgers with a candidate-defect lifecycle" (a ledger of known defects in one spec) | **Name collision, not duplicate.** Different things: 520's ledger tracks findings of one review loop; 487's ledger is the ground-truth defect list used to score review output. Say so in both bodies |
| AC3 rollout gates for reflect (shadow vs legacy, quality evidence) | #487 scope 6 "promotion ladder (screen, confirm, hold-out, human gate)"; #549 "no-regression gates" | **Same need, three descriptions.** The shadow runs (15 runs, `.dev/eval-workspaces/shadow-model-combos/`) were not blind-scored (520 comment 2026-11-17), which is exactly what 487's blind scoring would supply |
| Out of scope / adjacent: cli-eval calls spec-panel (AC6) | #487 Preflight: reuse `superclaude eval` (cliEval) or build `superclaude lab` | Same harness family; 520 only documents cli-eval's critique call, 487 would build on cliEval |
| (none) | #549 + #550: "record, fold in and re-test proven tasklist experiment designs" (second-hand for #550) | #487 scope 9 "spec-template experiments" and its experiment tooling are the natural re-test host for #550; no issue states this link |

## 2 Contradictions
Six places where the issues, or an issue and the code, say incompatible things. C1 to C3 are between issues; C4 to C6 are an issue against what is on `integration`.

**C1. Where the build is tracked, and what 549 "owns".** #520 Out of Scope is "Not known yet" and its acceptance criteria are build criteria. #549 says: "Out of Scope: Implementing the unified core inside this issue: the work is planned and tracked here and built in the plan's stacked or separate PRs." and #520's 2026-11-24 review says "Needs #549 ... programme sequencing". Neither issue says which one the build sub-issues hang under. Not a hard conflict, but two trackers claim the same programme.

**C2. How workflow gets the panel.** #520: "Workflow can reach the shared panel through its existing reflect pre-review rather than requiring a second review pass." #549: "thin modules for reflect, tasklist and workflow, spec review, and later PR review", which can be read as a separate workflow/tasklist module. If 549 means a separate tasklist-review call, it adds the second review pass 520 rules out. Needs the owner's reading; the 2026-11-24 comments on both issues do not settle it.

**C3. Which panel is the default.** #487's 2026-11-24 review quotes #489's settled owner requirement: "default panel `t1b, t2, t2b, t3`; Tier 4 optional and off by default" (second-hand; #489 not read). What ships is different: `src/superclaude/cli/review/data/review-default.json` selects `wonsol` (3 reviewers: `t5a`, `t5b`, `t5c`) since #623, and `@classic` is `t1b, t2, t3, t3` (`docs/reference/review-panel-live7.md`). The #489 panel matches neither. 487's framework policy tests would assert a panel the product does not default to.

**C4. 1.8.0 versus 1.9.0.** #520 body: "the result contract remains 1.8.0". #549 body: "reflect contract 1.8.0 byte-identical gate" and "No change to reflect contract 1.8.0 before the plan says so". Code: `src/superclaude/cli/reflect/panel_lint.py:187-189` accepts 1.8.0 and 1.9.0; `sc-reflect-protocol/SKILL.md` and #889 say 1.9.0. 549's own 2026-11-24 review asks for separate gates for the historical 1.8.0 fixtures and the current 1.9.0 contract. Both bodies are wrong on the number.

**C5. Merge target.** #549: "push each to a PR against `IronbellyOrg/IronClaude` and merge to `master`". Since 2026-11-24 the default branch is `integration` and PRs open against it (#824; `CLAUDE.md` Git Workflow); `master` is production. #520's Components also say "fetched `origin/master`". Both stale.

**C6. #940 against 520's "retain the existing loop" and "one shared model".** #520: "Retain spec-panel's existing panel-backed review loop." #940 (owner-approved 2026-11-29, findings only) says stoprule is keep-and-commit, ledger variant retired, and records conflict C520-1: stoprule's sealed ledger and report do not map to `review-ledger/1` or `review-panel-resolution/1`. If stoprule is promoted, spec-panel gets a second loop with a second ledger shape, against 520 AC1. #940 names the "#549 plan owner" as the owner of this conflict, but #549 does not mention it.

**Not a conflict, but easy to misread:** #487 wants a sibling `superclaude lab` package (comment 2026-11-10, Part E); #520 keeps the panel in `superclaude review`. They meet only at configuration and ledger inputs.

## 3 Dependencies and ordering
Ordering that follows from the evidence above. "Hard" means a later step cannot be done correctly without the earlier one; "soft" means it can start but may need rework.

1. **Stale facts first (no code).** Fix the 1.8.0, `master`, `review-panel.default.json` and cli-portify statements in #520 and #549 (C4, C5; section 2 of the impact report). Hard for everything below, because the no-regression gates in 549 are written against the wrong contract number.
2. **Pick the shared finding model, including the stoprule mapping (C6).** Owner decision, then written into the #549 plan. Hard before: any 520 adapter work (AC1b, AC3, AC4), stoprule promotion from #940, and 487's scoring inputs. Reason: all three read the finding or ledger shape.
3. **#549 unification plan.** Hard before 520's reflect and workflow adapter work (520's 2026-11-24 review: "Needs #549"), and before #550's incorporate-and-re-test part. It needs step 2 and a decision on C2 (is there a separate tasklist/workflow module).
4. **520 documentation and tests that need no decision:** AC1a (entry point and caller map), AC6 (cli-eval note, drop cli-portify), AC5 remainder (a cross-caller integration check for spec-panel's loop). Soft after step 1; independent of 2 and 3. These can run in parallel with step 3.
5. **Reflect rollout (520 AC3).** Hard after steps 2 and 3, and after a quality measurement exists. The only measurement so far is unscored (15 shadow runs; `wonsol` confirm test missed its bar, #886). Soft dependency on #487: the blind-scored comparison it describes is the evidence, but reflect's replay and shadow-exit scripts (`tests/cli/reflect/test_verdict_replay_script.py`, `test_shadow_exit_script.py`) exist today and can gate a first step without 487.
6. **Workflow Wave 4 (520 AC4).** Hard after step 5 (workflow calls reflect with defaults, so the panel is reached only when reflect's engine default or the call flags change). #969 (open) is independent and only affects quick depth.
7. **#550 incorporation and re-test.** Hard after step 3 (destination) and after an experiment host exists (487 or the existing eval harness). Its inventory part must finish before the tasklist worktree is deleted (549 closure condition) and does not wait for anything.
8. **#487 as its own track.** Gated by an owner decision that no issue has recorded: whether the headless-Claude backlog rule covers it (487 comments 2026-11-17 and 2026-11-24, still open). Reads the panel configuration, so it should start after step 2 and after C3 is settled (#489 default panel versus shipped `wonsol`). It blocks only #489's framework-policy portion (second-hand, from 487's 2026-11-24 review); it does not block 520.
9. **549 closure.** New unification worktree exists and the two old worktrees are finished and deleted. Independent of 520's code work; it should not wait for 520 to close.

## 4 Risks
**To #520**
- From #549: the plan is not written, so 520's "final shared interface" stays "Not known yet". Building adapters before the plan risks rework; 549's plan may also rule that tasklist review, not only reflect, calls the panel (C2).
- From #549/#940: stoprule promotion adds a second ledger shape. If it lands before the model decision, AC1 ("one shared model") becomes unmeetable without a mapping layer.
- From #487: its `lab` package, slot map and policy tests could define a second panel configuration (C3) and a second telemetry schema. Result: two places to change when a tier or model changes (as #947 just did for GLM and Qwen).
- From #969 and reflect rule D1: at quick depth the panel is never called, so AC4 can hold at most for standard and deep.
- Evidence gap: no blind-scored result says the shadow or `panel` engine reviews better than legacy (comment 2026-11-17; #886). A default-engine change in 520 has nothing to rest on until 487-style scoring or an equivalent is run.

**To #549**
- From #520: the shared finding model decision (step 2) is a precondition of the plan, but the plan is the only place 549 can record it. If 520 proceeds first, the plan is written around a fixed design.
- From #487: 549's no-regression gates and #550 re-tests need a repeatable experiment host. If 487 stays blocked on the headless-Claude rule, 549 must name another host or accept manual runs.
- From the code: 549's 36-test verdict matrix and "byte-identical 1.8.0 gate" are against a contract that moved to 1.9.0 (C4); the 2026-11-24 review already says not to rerun the 36-case matrix without its recorded fixture set.

**To #487**
- From #520: any change to `review-ledger/1`, `findings-v2` or telemetry fields changes what 487's blind scoring and "reproduce the published ledger numbers" steps must read.
- From #520/#940: the "ledger" word means two things; 487's scoring and #940's ledger retire/keep outcome could be conflated in later plans.
- From #549: the unification may rename or merge panel templates and tiers (`wonsol`, `classic`, `live7`, `reflect-*`), invalidating #489's panel requirements before 487 builds on them.
- Shared risk: all three issues rely on private branches and untracked folders for evidence (#549: run 1 and run 2 reports; #487: `346Claude-ab-experiment-artifacts` spec; #886 notes two cited files exist in no branch). A merge plan should record where each piece of evidence lives before worktrees are deleted.

## 5 Recommendation for the merge
Proposal for the Opus merge session. Not applied anywhere. Each line carries its basis from the impact report (IR) or the sections above.

**A. Make #549 the parent.** It already tracks the programme and says "#520 defines the Centralized Review Panel feature". Make #520's open items sub-issues of #549 in the order of section 3, and keep #487 a sibling track, not a child, because it has its own owner gate and a different product (`superclaude lab`).

**B. Already done (do not re-open as work)**
- Shared kernel in `src/superclaude/cli/review/` (IR section 2).
- #519 stages 0 to 2: shadow engine exists, legacy default (`sc-reflect-protocol/SKILL.md:87`).
- AC2 third-review escalation; AC5's four named test behaviours (IR section 2).
- AC4's "records `reflect_status` / `reflect_report_path` and stays advisory" (`sc-workflow-protocol/SKILL.md:91,95`).
- Consequence-based grading and `review fixcheck` (#582).
- #550 creation and linking (549 comment 2026-11-14).

**C. Superseded or obsolete (drop or rewrite)**
- 1.8.0 as the baseline in both 520 and 549: use 1.9.0 for the current gate, 1.8.0 only for historical fixtures.
- `data/review-panel.default.json`: now `review-default.json` + `review-panel.wonsol.json` (#623).
- cli-portify in 520 AC6 and Components (#629).
- `master` as merge target in 549 (#824).
- 549's wording "36-test verdict matrix ... byte-identical" until its fixture set is located (549 review 2026-11-24).
- 520's "retain the existing loop" as stated, until the #940 stoprule decision is mapped (C6).

**D. Items that belong in the unified plan, with a suggested sub-issue each**
1. Refresh stale facts in #520 and #549 (docs only).
2. Decide the shared finding model and map stoprule onto it (closes C520-1; owner decision).
3. Write the #549 unification plan (includes C2 reading: does tasklist/workflow get its own module?).
4. Document the entry point and caller map; add the cli-eval note; drop cli-portify (520 AC1a, AC6).
5. Cross-caller integration check for the spec-panel loop (520 AC2 lifecycle, AC5 remainder).
6. Reflect: define rollout gates and an authoritative `panel` engine; decide the default engine (520 AC3).
7. Workflow Wave 4: decide how it selects the engine (520 AC4; coordinate with open #969).
8. #550: inventory (now), incorporate and re-test (after 3 and an experiment host).
9. #487: separate track, starts with the owner decision on the headless-Claude rule, then P0 schemas; reconcile with #489's default panel (C3) and with `review/telemetry.py`.
10. Orchestrator-mode alignment record (520 comment 2026-11-13): assign an owner or move it to #549.

**E. Owner questions the merge cannot answer by itself:** which finding model wins (item 2); whether #487 falls under the headless-Claude backlog rule; whether #549 means a separate tasklist/workflow module (C2); whether stoprule promotion waits for item 2.
