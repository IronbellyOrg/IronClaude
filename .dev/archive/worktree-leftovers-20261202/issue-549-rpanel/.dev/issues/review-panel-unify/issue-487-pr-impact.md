# Issue 487 impact report: Re-useable Spec-Task Eval Framework

Comment URL on issue 487: https://github.com/IronbellyOrg/IronClaude/issues/487#issuecomment-7303009032 (posted 2026-12-01; summarises sections 2-4)
Report date: 2026-12-01. Worktree base: origin/integration (84 commits ahead of origin/master at fetch time). Issue 487 last substantive update: 2026-11-24 (backlog review comment); a pointer comment followed 2026-11-26 and the issue metadata changed 2026-11-26T11:25Z.

## 1 Issue summary
Issue: https://github.com/IronbellyOrg/IronClaude/issues/487, "Re-useable Spec-Task Eval Framework", OPEN, created 2026-11-10, no assignee or label (read via `gh issue view 487`). Type Complex / XL / P2 per the 2026-11-24 backlog comment.

**What it asks for (body, as written):** turn the hand-run experiment rig from the #346 review-loop A/B work into an automated, repeatable framework that tests models, model combinations, components and ideas on spec/task review loops in the background, to lower token cost and raise output quality. Full design: `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md` (641 lines; Parts A-E, B16 golden replays, B17 phases P0-P7, B19 open questions).

**Scope list in the body:**
- Preflight: assess reuse of `superclaude eval` (and any other harness), pick the port target.
- 1 Declarative designs (task, arm, slot map, experiment; validated, hash-pinned).
- 2 Automatic engine (DAG scheduler, resumable state, capacity-aware launcher, `claude` / gateway / stub backends, quarantine queue).
- 3 Policy (Fable/Tier 0 forbidden; Opus 5.5 the ceiling, unlocked per role only by a recorded judge evaluation; validated at config time).
- 4 Instrumentation (tokens in/out per step/model/lane, dollars, wall time, reconciliation within 1%).
- 5 Scoring (mechanical checks, frozen audits, blind ledger scoring with calibration and test-retest, versioned ledgers with a candidate-defect lifecycle).
- 6 Statistics and decisions (permutation tests vs a concurrent baseline, MDE, promotion ladder, Holm).
- 7 Automation (queue, tick/daemon, drift monitor, model-release watcher, ablation generator, budgets, notifications).
- 8 Spec library and ledger factory (ingest, 20-30 seed runs, batch/validate/reconcile/freeze a ledger, saturation rule).
- 9 Spec-template experiments.

**Acceptance criteria in the body (4):**
1. Reproduce the published ledger numbers for ab4, PN1 and the fresh baseline from stored transcripts.
2. Run a baseline and a candidate arm end to end with no manual launches, zero lost launches at the configured cap, crash-resume safe, token reconciliation passing.
3. A simulated new-model release produces queued screening experiments, stops at the budget cap and edits nothing in production.
4. Policy test: no configuration can resolve to Fable or above the Opus ceiling.

**Open questions in the body:** command surface and port target, who may add defects to a ledger, backend for live non-Anthropic slots, whether task-execution loops join, subscription-model dollar accounting, background host and share of the 20-agent cap, result publication and privacy rules.

**Comments (4):**
- 2026-11-10: spec updated at commit 2813b945 with Parts C, D, E; decision to build a sibling `superclaude lab` package that imports cliEval utilities, `ClaudeProcess` and swarm transports as libraries (not an `eval lab` sub-group).
- 2026-11-17 status review: STALE-VALID; no `lab` module on master; asks the owner whether the headless-Claude backlog rule covers this framework.
- 2026-11-24 backlog review: still-relevant, Complex/XL/P2; the same owner question is still open; plan with `/sc:workflow` starting at P0; "Blocks #489's framework-policy and configurable-panel portion"; related #520, #531, #549, #550, #552, #290, #429, #560-#562; "no open or closed PR implements `superclaude lab`".
- 2026-11-26: pointer to a findings file inside PR 861. PR 861 is CLOSED (not merged), so that link points at an unmerged branch commit; I did not open it (UNVERIFIED that it is still reachable).

**"Last substantive update" used for the PR window:** 2026-11-24T12:43Z (backlog review comment). The 2026-11-26 comment only links a file. The issue `updatedAt` of 2026-11-26T11:25Z is not explained by the timeline (it lists comments, `issue_field_added` and cross-references only), so I found no later body edit.

## 2 Current state in code
Read at HEAD 2eba2d81f = origin/integration (clean tree). Verdict per item: DONE / PARTIAL / NOT BUILT. Headline: **no part of the framework is built**; the only partial matches are the Review Panel module (`src/superclaude/cli/review/`), which was built for a different purpose (running a reviewer panel), plus the experiment-tree scripts under `.dev/research/` that the spec says to port.

Whole-framework check: there is no `lab` package. `src/superclaude/cli/` holds `audit eval issue_pipeline issue_watch observe pipeline recommend reflect review swarm sweep` and no `lab` (directory listing); a grep for `superclaude lab` / `cli/lab` in `src` and `tests` returns nothing. The spec file is identical on origin/master and origin/integration (no diff in `.dev/designs/spec-task-eval-framework`).

| # | Requirement | Status | Evidence (files and lines read) |
|---|---|---|---|
| P | Preflight: reuse assessment and port target | DONE as a decision, no code | Spec Part E `SPEC-AND-CONTEXT.md:582-634`; decision E4 at `:619-627` (do not host in cliEval; new `superclaude lab`). Two premises in E1 are now false, see "Stale premises" below. |
| 1 | Declarative designs (task / arm / slots / experiment, hash-pinned) | NOT BUILT (task, arm, experiment). PARTIAL analog for slots | No task/arm/experiment schemas in `src`. Analog: reviewer-panel templates `review-panel/1` + tier file `review-tiers/1`, validated by `validate_panel` (`src/superclaude/cli/review/panel.py:160-255`) and `validate_tiers` (`panel.py:258`); mock vs live environments with stand-ins in `data/review-tiers.default.json:29-41`; `sha256_json` (`panel.py:579`); `policy_sha256` (`review/manifest.py:97`). These pin a panel, not a task/arm/experiment. |
| 2 | Automatic engine (DAG, resumable state, capacity-aware launcher, backends, quarantine) | NOT BUILT | No DAG scheduler or launcher in `src`. The only comparable state machine is the panel run manifest, `review/manifest.py:1-20` (frozen to published, idempotency identity `(run_id, input_tree_sha256, policy_sha256, stage, reviewer_id, attempt_id)`). cliEval production executor is still a null stub: `class _NullLifecycleExecutor` at `src/superclaude/cli/eval/commands.py:1357`, factory tagged `produces_null_executor` at `:1386-1405`. `ClaudeProcess` exists at `src/superclaude/cli/pipeline/process.py:72`. |
| 3 | Policy: Fable/Tier 0 forbidden; Opus ceiling; Opus unlock by judge evaluation | PARTIAL (Fable/Tier 0 only, and only for `reflect-*` panels). Opus ceiling and unlock NOT BUILT | Fable and Tier 0 checks: `validate_reflect_profile` `panel.py:80-134` and `_check_reflect_resolution` `panel.py:137-157`; its docstring says "Generic panels are not checked" (`panel.py:87`), and `validate_panel` calls it only when `template_id` starts with `reflect-` (`panel.py:249-254`). So `live7`, `classic` and `wonsol` are not Fable-checked. A grep for `opus_roles_allowed` or an Opus ceiling in `src` and `tests` returns nothing; `tier1a` lists `claude-opus-5-5` first (`review-tiers.default.json:5`); the `anthropic-only` environment lists `claude-fable-5-1` as available (`:38`). |
| 4 | Instrumentation: tokens, lanes, dollars, wall time, 1% reconciliation | PARTIAL (tokens and wall time only, per reviewer record) | `review/telemetry.py:74-80` cost block: `tokens_in, tokens_cache_read, tokens_cache_write, tokens_out, wall_s`; `cost_per_confirmed_tp` at `:107`. No dollars, no lane map, no reconciliation (grep for `price|usd|dollar|lane|reconcil` in `telemetry.py` returns nothing). The experiment-tree token matchers stay as scripts: `.dev/research/346-review-loop-experiments/p17/tokens_models.py`, `tokens_pn1.py`. |
| 5 | Scoring: mechanical checks, frozen audits, blind ledger scoring, calibration, test-retest, versioned ledgers | PARTIAL (mechanical checks only) / NOT BUILT (blind defect-ledger scoring) | Mechanical checks over fix edits: `review/fixcheck.py:1-12` (pipe, range, quote, count, link). `review/ledger.py:1-6` is a per-run finding-status ledger (`review-ledger/1`), a different thing from the validated defect ledger. Telemetry has truth bases `catalog-v1, theme-v1, adjudicated-v1` (`telemetry.py:18`) and outcome keys such as `confirmed_tp` (`:95-110`). The S1 defect ledger exists only as data: `.dev/research/346-review-loop-experiments/p17/ledger.json` plus `bucket.py`, `collect.py`, `score/`. |
| 6 | Statistics: permutation test, MDE, promotion ladder, Holm | NOT BUILT | No `permutation`, `Holm` or `Chao2` in `src` (grep). `scipy>=1.10.0` is a dependency (`pyproject.toml:49,60`). `scripts/ab_test_workflows.py` (the t-test script the spec says to replace, spec `:594`, `:626`) still exists. |
| 7 | Automation: queue, tick/daemon, drift monitor, release watcher, ablation generator, budgets | NOT BUILT | No matches for a drift monitor or release watcher in `src`. (`issue_watch` is a GitHub issue watcher, unrelated.) |
| 8 | Spec library and ledger factory | NOT BUILT | Pipeline exists only as experiment scripts (`p17/collect.py`, `bucket.py`, `recon-prompt.md`, `chunks/`). |
| 9 | Spec-template experiments | NOT BUILT | Spec Part D only (`SPEC-AND-CONTEXT.md:543-580`). |
| A1 | Acceptance: reproduce ab4 / PN1 / baseline numbers | NOT MET | No replay code; spec G1 at `:389`. |
| A2 | Acceptance: end-to-end baseline + candidate, no manual launches, crash-resume | NOT MET | No engine. |
| A3 | Acceptance: simulated release stops at budget cap, edits nothing | NOT MET | No watcher or budget gate; spec G4 at `:392`. |
| A4 | Acceptance: no configuration resolves to Fable or above Opus | NOT MET for the framework (no framework). Partially true only inside reflect panels (see item 3). |

**Constraints on cliEval in Part E (E3, spec `:608-617`): re-checked, all still true on integration.**
- Null production executor: `eval/commands.py:1357-1405`.
- Thread pool clamp 1-15: `eval/orchestrator.py:142` (`MAX_PARALLEL = 15`); `parallel` is also in the summary schema required list (`eval/schemas/summary.schema.json:13`).
- Four exit codes: `eval/exit_codes.py:21-24` (0, 1, 2, 3).
- Id regex `^[A-Z][A-Za-z0-9]*([0-9]+(\.[0-9]+)?)?$`: `eval/artifact_layout.py:108`.
- `os.chdir` in `ClaudeProcessAdapter.spawn`: `eval/claude_process.py:355`.
- Closed schema: `eval/suites/suite.schema.json:16` (`additionalProperties: false`).

**Stale premises in the spec (found by reading the tree; the issue and spec do not know them yet):**
- `src/superclaude/cli/sprint/` (topological `scheduler.py`, fake-claude shim) no longer exists: removed with the roadmap/tasklist/sprint family in PR #632 (6.0.0, merged 2026-11-18T02:05Z, commit af5fb69eb). Spec cites it at `:593`, `:631`, `:399`.
- `scripts/eval_workflow_vs_task_builder.py` (the companion, spec `:591`, `:603`, `:623`: `RestrictedProcess`, `IngressRecorder`, `Budget`, `config_gate`, blind judge packet) was deleted in PR #656 (merged 2026-11-18T21:56Z, commit a3edd84db). `git ls-files scripts` now lists only `scripts/ab_test_workflows.py` among eval scripts. Its frozen corpus survives at `.dev/eval-workspaces/cli-eval/workflow_vs_task_builder/corpus/`. The code is recoverable from git history only.
- `ClaudeProcess` is at `src/superclaude/cli/pipeline/process.py:72`, not a top-level `pipeline/` (the spec says `pipeline/process.py`, `:593`; that reads correctly only as the `cli/pipeline` package).
- Tier layout in the spec (B3.3, Appendix D `:636-641`, A5 `:97`): `tier3` = GLM 5.3 / Qwen 3.8. Code now says `tier3` = `glm-5.4`, `qwen4-max` (`review-tiers.default.json:9`, after PR #947). `tier2b` exists with `gpt-6.1-terra` first (`:8`). The panel `live7` already uses `t1b, t2, t2b, t3 x2, t4 x2` (`docs/reference/review-panel-live7.md` shape table). The ab5 harness in `.dev/research/346-review-loop-experiments/p18/ab5/decision.json` still names `t1b, t2, t3, t4` (lines 101, 125, 144-145) and does not mention `tier2b` (grep): the #489 harness update is not done.
- The default review panel is now `wonsol` (`review/data/review-default.json`, 3 reviewers on tier5a/5b/5c seat labels, `review-panel.wonsol.json`). The spec's panel assumptions (`t1b, t2, t3, t4`) predate it.

## 3 Relevant PRs since 2026-11-24
Search: `gh pr list --repo IronbellyOrg/IronClaude --state all --search "updated:>=2026-11-24" --limit 200` returned 102 PRs (list kept at `/tmp/487-prs.tsv`, temporary). I read the title of all 102, then the body and file list of every PR that could touch the Review Panel, the eval framework, tier/model policy or the review scoring. A separate search `487 in:body,title` returned only #911, #874, #935 and #960. I confirmed why for #874 (it carries the HOW-WE-WORK sentence at `src/superclaude/core/HOW-WE-WORK.md:266`, see its row) and #911 (a release merge that contains #874). I did not check why #935 and #960 match (UNVERIFIED; likely a number inside their task trail). No PR implements any 487 build item. Many relevant PRs are `.dev/`-only evidence PRs (#873 about 12,600 files, #886, #940); for those I read the PR body and file list, not every file: the diff of #873 is too large for `gh pr diff` (it returned nothing). Everything marked "read" for a source PR means I read the changed `src/`, `tests/`, `docs/` files' paths and the PR body, and opened the resulting files at HEAD for the line numbers in section 2.

### 3a PRs merged or opened since 2026-11-24 that touch the Review Panel or this issue

| PR | Title | State / date | What it changed | Issue 487 items it satisfies, changes or makes obsolete |
|---|---|---|---|---|
| #873 | docs(eval): tasklist review panel evaluation, Recipe Ledger hold-out result, owner answers of 2026-11-16 | MERGED 2026-11-26 | `.dev/` evidence only. 60 panel runs on four fresh plans; Recipe Ledger not adopted (failed time, effect, consistency, non-regression). | Satisfies nothing. Shows the hand-run rig is still the only way to run these experiments (supports "Why"). Provides a second, tasklist-side corpus that spec Part C/D could ingest. No change to scope. |
| #886 | docs(eval): evidence behind the wonsol default review panel | MERGED 2026-11-26 | `.dev/` evidence only. Pre-registered confirming test of `wonsol` missed its bar (lead +0.099 and +0.109, lower bounds -0.004 and -0.006); owner kept `wonsol` as provisional default anyway. | Satisfies nothing. Is a live case for 487 item 6 (pre-registered rule, human gate): the rule said no, the human overrode it. The framework's promotion ladder (spec B8) should record that override path explicitly. |
| #940 | docs(spec-panel): findings on the five installed-only variants (refs #877) | MERGED 2026-11-30 | `.dev/` only. Decision records: stoprule keep-and-commit, diffgate fold, ledger retire, ponytail retire, armb retire (approved by Clay 2026-11-29). | Changes the candidate set for 487's component/ablation registry (spec B11): three of the five spec-panel variants the experiments compared are retired, so "arms" built from them are obsolete. Note the "ledger" retired here is the spec-panel finding-ledger variant, not 487's defect ledger. |
| #947 | feat(models): replace active GLM and Qwen tier models | MERGED 2026-11-30 | `review-tiers.default.json`: `glm-5.3` to `glm-5.4`, `Qwen3.8-max` to `qwen4-max`; ccsession models and docs; tests `tests/review/test_review_panel_live7.py` (+42/-9), `test_review_panel.py`, `tests/unit/test_ccsession_tiers.py`. | Makes obsolete the model names in spec A5 (`:97`), B3.3, Appendix D (`:636-641`) and issue 489's table ("GLM 5.3, Grok 4.7, Qwen 3.8"). Tier 3 is now `glm-5.4, qwen4-max` (`review-tiers.default.json:9`). Partly satisfies #489's "spec and notes name the new tiers" only on the code side; the spec text is not updated. |
| #935 | feat(models): allow maintained ccsession IDs through agent definitions | MERGED 2026-11-29 | One-line change in `review-tiers.default.json`; large `tests/skills/test_model_alias_policy.py` (+174/-23); `docs/reference/model-aliases.md`. | Answers part of open question B19.3 (backend for live non-Anthropic slots): an agent file may name a tier id or a maintained named id. Adds a policy test file that is the nearest existing code to 487 item 3, but it governs primitives (skills, commands, agents), not framework arms. |
| #960 | docs(models): verified agent-file route and a valid four-model pilot (#915 part 2) | MERGED 2026-12-01 | `model-aliases.md`, `MODEL-TIERS.md`, alias policy test; pilot evidence under `.dev/tasks/done/TASK-WF-issue915Part2-.../`. | Answers B19.3 further: per-call `Agent(model=...)` accepts only `sonnet|opus|haiku|fable` (`model-aliases.md:66`); agent files route named ids; served model is proved from the proxy log lines `REQUEST` / `RESPONSE backend served model` / `TIER` (`:156`). Gives 487 a ready "served identity" rule: stop scoring and mark INVALID when unserved, substituted or unknown (`:144`). `model-aliases.md:118` records that no dispatcher or eval framework was built. |
| #964 | test(models): enforce gateway effort limits found by a live 30-call test (#915) | MERGED 2026-12-01 | `REFUSED_EFFORTS` in `tests/skills/test_model_alias_policy.py` (+45/-2); `glm-5.4` at `medium` is refused with HTTP 400; docs. | New constraint for 487 item 1 (arm/slot definitions): an arm that names a model needs an accepted effort; `glm-5.4` cannot run at `medium`. Spec B3.2 (`SPEC-AND-CONTEXT.md:164-193`) has no effort field (grep for "effort" in those lines returns nothing). |
| #972 | docs(models): prove and document every route onto a gateway model for agent calls (#915) | OPEN | `model-aliases.md` (+45/-1), `MODEL-TIERS.md`; evidence under `.dev/research/915-agent-routes-20261201/`. | Same area as #960: route evidence. Not merged, so treat as pending. |
| #932 (issue) / #983 | feat(ccsession): serve agent requests outside the role tier limit (issue 932) | OPEN | `local-gateway-alias-proxy.py` (+33/-12) and tests: agent requests (header `x-claude-code-agent-id`) are served from every defined tier regardless of the person's role. | If merged, removes a blocker for running live tier slots from agent files by a Member-role person (spec B19.3, B19.6). Not merged yet. |
| #979 (issue 916) | feat(agents): explicit `model: inherit` on the 32 agents with no model line | OPEN | One-line frontmatter edits on 32 agents; `docs/reference/model-aliases.md`. | Peripheral: affects which model a framework worker agent runs on if the framework spawns installed agents. No scope change. |
| #889 | fix(reflect): drop the dead task-pointer attribute and pin review-only deep depth (#599) | MERGED 2026-11-26 | `src/superclaude/cli/reflect/contract.py`, `models.py`, `sc-reflect-protocol/SKILL.md`; tests `tests/cli/reflect/`. | None for 487 items. Listed because it edits the reflect Tier 2 panel code that sits next to `review/panel.py`. |
| #951 | fix(adversarial): validate complete thirty-criterion scoring | OPEN (draft) | `sc-adversarial-protocol` scoring refs and a new `scripts/validate_scoring.py` (+232) and test. | Not a 487 item. It is a scoring validator for debate scoring (30 criteria); 487 item 5 scoring is blind defect-ledger scoring. Possible future shared "scoring validator" pattern only. |
| #874 | docs(how-we-work): decide how team members propose and change skills, commands and agents | MERGED 2026-11-26 | `src/superclaude/core/HOW-WE-WORK.md`, `CONTRIBUTING.md`, templates. The sentence at `HOW-WE-WORK.md:266` says a future contribution gate "depends on evaluation work such as issue 487". | Adds a **new dependent** of 487 that the issue does not list: the contribution evidence/ROI gate. (First added by commit 8f1b327a2, 2026-11-26.) |

Reviewed and found not relevant to 487 (title and file list only): #913 and #894 (Jev versus keyword comparison, `.dev/` only), #969 (workflow `--depth quick`), #959, #962, #966, #965, #948, #946, #945, #944, #938, #937, #936, #934, #933, #931, #929 and the other sweep, issue-pipeline, ccsession, install, ruleset, estimator, hook, release and docs PRs in the 102-row list that are not named above. The release PRs #856, #876, #911 only merge integration into master.

### 3b Merged after the spec was written (2026-11-10) but before the window, which explain today's code

The issue's own comments (2026-11-17, 2026-11-24) did not mention these. They are why section 2 differs from the spec.

| PR | Title | Merged | Effect on 487 |
|---|---|---|---|
| #500 | 346 claude ab experiment artifacts | 2026-11-11 (master) | Brought the spec and the experiment tree into master. Does not implement the framework (as the 2026-11-24 comment says). |
| #490, #491, #492 | live 7-reviewer panel `@live7`, review findings, `tier2b` model list | 2026-11-11 | `review-panel.live7.json`, `tier2b` in the tier file: the `t1b,t2,t2b,t3,t4` layout of Appendix D exists in product code, not in the ab5 harness. |
| #498 (merge of the 346Claude integration branch), #519 | #498: Merge 346Claude-integration into master (#346 review loop, @live7 panel, ccsession Tier 2b). #519: Stage 0-2 of the Tier 2 review panel (measurement, dormant kernel, shadow mode) | 2026-11-11, 2026-11-12 | `git log --diff-filter=A` shows `review/panel.py`, `telemetry.py`, `ledger.py` first added in commit 9163bd1c7 (#498) and `review/manifest.py` in d2d8a2d16 (#519): the partial analogs of items 1, 4 and 5. |
| #581, #582 | review safety-scan, consequence-based rule, `fixcheck` | 2026-11-16 | `review/fixcheck.py` first added in 64e8eacf2 (#582); mechanical-check analog (item 5). |
| #623, #660, #637 | wonsol becomes the provisional default panel; seat labels renamed; tier5 labels documented | 2026-11-17 to 2026-11-19 | Default panel is now `wonsol` (tier5 seat labels, not ccsession tiers). Spec's slot-map examples predate this. |
| #632 | refactor(cli): remove the roadmap, tasklist and sprint family (6.0.0) | 2026-11-18 | Deleted `cli/sprint/` (scheduler and fake-claude pattern cited by spec `:593`, `:631`). Makes spec E5 line "DAG scheduler references `sprint/scheduler.py`" obsolete. |
| #656 | refactor(skills): remove the task, task-builder and roadmap skills (6.1.0) | 2026-11-18 | Deleted `scripts/eval_workflow_vs_task_builder.py`, the "best template for hardened live runs" (spec `:591`, `:623`). E4 point 3 (extract `RestrictedProcess` etc. into a shared module) now means restoring code from git history first. |

## 4 Suggested issue updates
Suggested edits only; I changed nothing on the issue body. Each has its evidence in sections 2 and 3.

**Tick / mark done**
- None of the four acceptance criteria and none of scope items 1-9 can be ticked. Evidence: section 2.
- Preflight can be marked "decided in the spec (Part E); no code" if the issue body gets a checklist. Evidence: spec `:619-627`.

**Reword**
1. Scope item 3 (Policy). Replace "Fable/Tier 0 forbidden" with a note that a Fable/Tier 0 check already exists, but only for `reflect-*` panels (`src/superclaude/cli/review/panel.py:80-134`, `:249-254`); the framework check must cover every arm and slot map, and the Opus ceiling and `opus_roles_allowed` are new (no code, grep). This also tells the implementer to reuse `_is_fable` rather than write a second check.
2. Scope item 4 (Instrumentation). Add: per-reviewer token fields already exist in `review/telemetry.py:74-80` (`tokens_in`, cache read/write, `tokens_out`, `wall_s`); what is new is dollars, lanes and the 1% reconciliation.
3. Acceptance bullet 4. Say what "above the Opus ceiling" means for `tier1a` (lists Opus first, `review-tiers.default.json:5`) so the test has a definition.
4. Open question "backend for live non-Anthropic slots": add the 2026-11-29 to 2026-12-01 evidence: an agent file may name a tier id or a named id and the served model is proved by the proxy log (`docs/reference/model-aliases.md:66`, `:144`, `:156`; PRs #935, #960, #964); per-call `Agent(model=...)` stays alias-only. Remaining unknown: #932 / PR #983 (agent requests outside the role limit) is open.

**Drop or mark obsolete**
5. Spec Part E premises: remove or mark stale "sprint scheduler and fake-claude" (spec `:593`, `:631`) and the `eval_workflow_vs_task_builder.py` companion with `RestrictedProcess`/`IngressRecorder`/`Budget`/`config_gate` (spec `:591`, `:603`, `:623`, `:627`). Evidence: both were deleted (PR #632 on 2026-11-18, PR #656 on 2026-11-18). Add the explicit step "restore the needed hardening code from git history (commit before a3edd84db) before extracting it". UNVERIFIED which parts of the companion were reused elsewhere before deletion.
6. Component/ablation registry candidates: three spec-panel variants (`ledger`, `ponytail`, `armb`) are retired and `diffgate` folded (PR #940, decided 2026-11-29). Do not seed the registry with them.
7. Model names GLM 5.3 / Qwen 3.8 (spec `:97`, B3.3, Appendix D; also issue 489's table) are now `glm-5.4` / `qwen4-max` (PR #947, `review-tiers.default.json:9`).

**Add**
8. A "Blocks" line: the contribution evidence/ROI gate in `src/superclaude/core/HOW-WE-WORK.md:266` depends on evaluation work "such as issue 487" (PR #874). The 2026-11-24 comment lists only #489 as blocked.
9. A "relationship to the Review Panel module" paragraph: `src/superclaude/cli/review/` (panel templates, tier file, telemetry, manifest, finding ledger, fixcheck) now exists and overlaps items 1, 3, 4 and 5 in concept. The `superclaude lab` plan should reuse its tier file and `validate_panel` (as library) rather than add a second tier/slot format. This is the conflict point with #520 and #549; see `issue-487-cross-compare.md`.
10. Update the `t4` and panel-layout notes: `live7` already ships `t1b,t2,t2b,t3x2,t4x2` and the default panel is `wonsol` (`review/data/review-default.json`); the ab5 harness still lists `t1b,t2,t3,t4` (`.dev/research/346-review-loop-experiments/p18/ab5/decision.json:101,144-145`). So #489's ab5 portion is not done (state it, so nobody assumes it was).
11. Owner-decision language: the 2026-11-17 and 2026-11-24 comments still wait on "does the headless-Claude backlog rule cover this framework". I could not find an answer in the issue thread or the code (UNVERIFIED that none exists elsewhere). Keep it as the single gate before any build.
12. Add a stale-link note: the findings file named in the 2026-11-26 comment sits in PR 861, which is closed unmerged.

**Not suggested:** closing the issue (nothing is built), or splitting P0-P7 into sub-issues here. The merge session decides the split; see the cross-compare file.

## 5 Open questions
1. Does the headless-Claude backlog rule (the reason #560, #561, #562 sit on backlog) cover this framework? Asked 2026-11-17 and 2026-11-24; no answer in the thread. Without it nobody can start P0.
2. Is `superclaude lab` still the right host now that the Review Panel module (`src/superclaude/cli/review/`) exists and the sprint scheduler and companion script are gone? Part E was written before either change. Which of #520 and #549 plans to grow `review/` into the experiment runner, and does that make `lab` a thin layer or unnecessary?
3. Spec Appendix D and #489 say "no `t4` reviewer for now, tier list and `t4` switch as configuration". The shipped `live7` has `t4` x2 and the default is `wonsol` (tier5 seat labels). Which panel shape is the framework's baseline: `classic`, `live7`, `wonsol`?
4. Should the Fable/Tier 0 ban become a check on every panel template in `review/panel.py` (today only `reflect-*`)? If yes, that is a code change outside 487 that the policy item depends on. Owner of that change: 487, 520 or 549?
5. The 2026-11-26 pre-registered `wonsol` test missed its bar and the owner kept `wonsol`. Does the framework's promotion ladder (spec B8) allow a recorded human override, and what must the record say?
6. Does 487 still want dollar accounting for subscription models (spec B19.5), given that new models are "unscored and unpriced" (PR #947 body)?
7. Does the owner's current policy on Opus still match spec A5 ("Opus 5.5 is the ceiling, allow only after an eval")? A5 is quoted from 2026-11-10; I did not find a newer written policy in the repo, only the review-panel and MODEL-TIERS notes (UNVERIFIED that none exists elsewhere).

## 6 What I checked and could not verify
**Checked (read):**
- Issue 487 body, all 4 comments and the timeline (`gh issue view`, `gh api .../issues/487/timeline`); issue 489 body.
- Spec sections A5, B5, B16-B19, Part E, Appendix D (`SPEC-AND-CONTEXT.md:93-104, 248-253, 376-433, 582-641`); I skimmed the heading outline of the rest, I did not read B1-B4, B6-B15, Parts C and D line by line.
- Code: `review/panel.py` (1-80, 80-257, grep), `review/data/review-tiers.default.json` (whole), `review-default.json`, `review-panel.wonsol.json`, first lines of `review/{ledger,telemetry,findings,manifest,cluster,fixcheck}.py`, `eval/commands.py` (1357-1405 and the click group list), `eval/orchestrator.py` (142), `eval/exit_codes.py`, `eval/artifact_layout.py:108`, `eval/claude_process.py:338-355`, `eval/suites/suite.schema.json`, `docs/reference/review-panel-live7.md`, `docs/reference/model-aliases.md` (grep lines), `src/superclaude/core/HOW-WE-WORK.md:264-268`.
- PRs: titles of all 102 PRs updated since 2026-11-24; bodies and file lists of #873, #886, #940, #947, #889, #951, #964, #960, #983, #874 (file list); file lists of #935, #972, #979; git history for the deletion of the sprint scheduler and the companion script.
- Fetched origin first (HEAD = origin/integration = 2eba2d81f; origin/master = e20e8cce6; 8 commits on master not on integration, 84 the other way).

**Could not verify / not done:**
- The full diffs of #873 (about 12,600 files), #886, #940 (13,714 diff lines, `.dev/` only), #947, #935, #960 and #889 (mostly task packages): I read bodies, file lists and the resulting source at HEAD, not every diff hunk. A claim about what those PRs "found" rests on their bodies.
- Findings file `.dev/research/spec-panel-variants-877/findings.md` (189,152 bytes): grepped for 487, "eval framework", "lab" and found nothing; not read in full.
- The ab4/ab5/PN1 harness code under `.dev/research/346-review-loop-experiments/`: confirmed existence and tier names only; did not run `tests/test_ab5.py`. I did not check that the published G1 numbers (spec `:389`) still reproduce from stored transcripts.
- I ran no tests and no code (read-only task).
- Whether the headless-Claude backlog rule text exists in the repo or what it says (the 2026-11-24 comment also could not read it).
- Why issues 520, 531, 549, 550, 552, 290, 429 reference 487: not re-checked here (549 and 520 are covered in the cross-compare file; 531, 550, 552, 290, 429 not read).
- The 2026-11-26 findings file inside closed PR 861.
- Any change on origin/master not on integration (8 commits) that could touch `review/` or `eval/`: `git diff --stat origin/master origin/integration` for `src/superclaude/cli/eval`, `src/superclaude/cli/review`, `tests/review` shows only the #947 model-list change on integration; nothing on master that integration lacks was inspected beyond the commit count.
