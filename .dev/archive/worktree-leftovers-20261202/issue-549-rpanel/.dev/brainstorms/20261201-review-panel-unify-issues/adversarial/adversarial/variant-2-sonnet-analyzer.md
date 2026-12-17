---
variant: 2
persona: analyzer (root-cause analysis, evidence-based reasoning for process)
seed: .dev/brainstorms/20261201-review-panel-unify-issues/seed-brief.md
date: 2026-12-01
base: origin/integration 2eba2d81f (as read by the Task 1 reports)
status: proposal only; every decision stays OPEN until the owner answers in chat
---

# Variant 2: one parent, ten sub-issues, gates that cannot stall on 487

Evidence key. `549-PI`, `520-PI`, `487-PI` are the three `issue-*-pr-impact.md` reports; `549-XC`, `520-XC`, `487-XC` are the three `issue-*-cross-compare.md` reports; all in `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/`. `921` is the template issue copy in `.../task2/src/issue-921.txt`. A section number after the key means "section N of that report". Anything with no source is marked UNVERIFIED.

## Root causes (why the three issues cannot be claimed today)

The shape below follows from five causes, each tied to evidence. Editing three bodies would fix symptoms only.

| # | Root cause | Evidence | What the shape does about it |
|---|---|---|---|
| RC1 | Facts in the bodies outran the code, so gates are written against things that no longer exist (contract 1.8.0, `master`, cli-portify, tasklist, `data/review-panel.default.json`). | 549-XC 2 K4/K5, 520-XC 2 C4/C5, 520-PI 2 and 4 | The parent carries a dated fact register (921 Full has one). Old bodies are closed with a pointer, not repaired. Each sub-issue re-checks its facts at claim time. |
| RC2 | One deliverable (the unification plan, 549 AC3) is owed to two issues and nobody owns it. PR #940 names "the #549 plan owner" for OQ-7, but 549 records no such owner. | 549-XC 1 row 2; 549-PI 5 Q4; 520-XC 1 row 14 | The parent body plus its ordered sub-issue table IS the plan (card D11). No separate plan document. |
| RC3 | Two close rules on one programme: 549 closes on worktrees (process), 520 on adoption (feature). One issue cannot honor both. | 549-XC 2 K9 | Feature close rule on the parent. Worktree work shrinks to an evidence-accounting sub-issue (S1). |
| RC4 | Quality gates were assumed to come from 487, which has no code and an unanswered owner gate. A plan that makes 487 a prerequisite stalls everything. | 487-PI 2 (nothing built), 487-PI 5 Q1; 549-XC 4 R2 | Deterministic gates carry the build. The one quality eval (Q1) runs on a hand-run rig inside one conditional sub-issue (S9). 487 stays a sibling. |
| RC5 | Evidence was lost because a worktree was deleted before its inventory existed. | 549-PI 2 AC6 row (#890 says two reports and score folders are in no branch; not verified by search) | Evidence accounting is sub-issue 1. Nothing is deleted without the owner's typed go. |

## Parent shape

**Decision: create a NEW parent issue. Do not promote 549 or 520.**

Reasons, in order of weight:
1. The 921 Full template requires the decision-cards comment to be the first comment (921 lines 321-323: "Post this as the first comment on the issue"; line 15: the body links the comment by its heading). 549 and 520 already have 4 to 5 comments each (549-PI 1, 520-PI 1), so neither can satisfy the template. Editing in place would break the one thing the owner chose on 2026-12-01.
2. 549's body is built on steps that are stale or done (AC4 to AC8, `master`, 1.8.0). 520's has "Not known yet" fields. Rewriting their meaning while keeping their comment history makes thread and body contradict each other (549-XC 2 K4: a 549 comment already contradicts the 549 body).
3. A new parent makes "superseded by" explicit instead of silent.

**Title (proposal):** `[FEATURE] Review Panel: one re-usable panel for spec-panel, reflect and workflow (parent, ordered sub-issues)`. Type and mode label come from `/sc:issue --create`; no other labels or assignees.

**Body (921 Full):** `[HUMAN]` block with the decision index and settled table. `[AGENT]` block with: quick reference; fact register (F1 contract 1.9.0 and 38 verdict tests; F2 base branch `integration`; F3 tasklist retired by PR #633; F4 cli-portify removed by PR #629; F5 reflect default engine is `legacy` and `cli/reflect/` imports nothing from `cli/review/`; F6 tier models glm-5.4 and qwen4-max by PR #947; F7 default panel `wonsol`, kept by the owner after missing its bar, PR #886; F8 stoprule and diffgate outcomes of PR #940); the sub-issue table of this spec; layered done-when; pick-up note with a "Forbidden" list. First comment: decision cards D1 to D12 below.

**Parent close rule (feature, not process):** close when all hold, each shown in a parent comment:
- every sub-issue is closed with its gate output posted, or the owner deferred it in chat (conditional S9 and S11 may be deferred or never created);
- every decision card is answered in chat (an `OPEN` card blocks closing; silence closes nothing);
- the substance of 520's Done-when holds: one documented entry point, one named finding model, spec-panel, reflect and workflow shown reaching it by the documented path, and an integration test that says so (S10).
The 549 worktree rule (new worktree exists, two old ones deleted) is NOT a close condition (RC3).

**Sub-issue mechanics:** each is a new issue in the 921 Standard format, linked with the GitHub sub-issue API (read form: `gh api repos/IronbellyOrg/IronClaude/issues/<parent>/sub_issues`, seen in 549-PI 2 AC7 row; the write form is UNVERIFIED), base branch `integration`, listed in execution order below.

## Disposition of existing issues

| Issue | Disposition | Reason (evidence) | Comment to post |
|---|---|---|---|
| #549 | Close as superseded, only after the parent exists AND the owner answers D8. | Every item maps: AC1, AC2 done; AC3 to the parent; AC4 split (tasklist half done by PR #873, research half to S1); AC5, AC6, AC8 dropped or moved to S1; AC7 split between #550 and S3 (549-PI 4 items 1-3). Its owner-set close rule is why an agent may not close it alone. | "Superseded by #<parent>. Every item mapped: done (PR links), moved (sub-issue ids), dropped (reasons). Evidence accounting of the old worktrees continues in #<S1>. Closed on the owner's go of <date>." Post the link first, close second. |
| #520 | Close as superseded, same gate (D8). | Its six ACs are absorbed: AC1 to S4 and S10, AC2 residue to S5 and S10, AC3 to S7 and S9, AC4 to S8, AC5 residue to S10, AC6 to S10 minus the cli-portify clause (520-XC 5 D). Its close rule (adoption demonstrated) becomes the parent's. | Same shape. Add: "The reflect contract baseline is 1.9.0, not 1.8.0. cli-portify was removed by PR #629. `data/review-panel.default.json` is now `review-default.json` plus `review-panel.wonsol.json`." |
| #487 | Keep open and separate. NOT a sub-issue. Linked from the parent as a dependency of the optional quality track only. | XL, no code (487-PI 2), own unanswered owner gate (headless-Claude backlog rule, asked 2026-11-17 and 2026-11-24, 487-PI 5 Q1). As a child it would put its blocker on the parent (549-XC 4 R14). | "Linked from #<parent>. Moved out of 487 into the parent: only the one Fable/Tier 0 check for all panel templates (S2). Staying here: engine, automation, scoring, statistics, spec library. Constraints from the parent: extend `review-telemetry/1` rather than a new store; reuse `validate_panel` and the tier file rather than a second slot format; 'ledger' here means the defect ledger, while `review-ledger/1` is a different thing (487-XC 1 row 4). The stale premises in 487-PI 2 ('Stale premises') still need a body edit by the owner." |
| #550 | Re-parent to the new parent and use it as S3 if D9-a. Otherwise leave it and let S3 point to it. | Only existing sub-issue. Its step 1 inventory is cheap, independent and evidence-critical (RC5). Seed constraint: GitHub writes only to 549, 520, 487 and new issues, so any write to #550 needs the owner's go (D9). GitHub allows one parent per sub-issue (UNVERIFIED, not in the sources), so re-parenting means removing it from 549 first. | On #550, only after D9-a: "Now a sub-issue of #<parent> as S3. Scope narrowed to the inventory first. Fold-in and re-test only for designs the inventory classes as proven (S11)." |
| #489 | Keep separate. | Product side done in code (`tier2b`, `live7`). Harness half is experiment-tree work and says it waits on 487 and 488 (487-XC 2 point 7). | None. The parent lists it as "related, not scheduled". |
| #877, #733, #734, #878 | Keep separate. S5 and S6 unblock them. | #733 and #734 wait on stoprule's computed verdict (549-XC 3 item 1). | One comment on each when S6 closes. |
| #969 (open PR) | Keep separate. Precondition of S8. | Changes the Wave 4 call text at quick depth (520-PI 3). | None. |
| #890 | Keep separate. Linked from S1 and S3. | Reports a counting defect and lost files in the wonsol evidence (549-PI 4 item 20). | None. |
| #531, #552, #346 | Keep separate; linked as related. | #531 overlap with 487 items 7 and 8 is UNVERIFIED (487-XC 1 row 9). #552's grading rule is a constraint on S4 (520 comment 2026-11-17). | None. |

## Sub-issues in execution order

Ordering rule (derived from the root causes): decision-free and evidence-protecting work first (S1 to S3, S5), then the finding model (S4, the hard blocker of 520 AC1, stoprule and 487's scoring inputs: 549-XC 3 item 1), then callers in the order spec-panel, reflect, workflow, then the optional flip, then documentation last so it describes the final state. Sizes are estimates with no source (UNVERIFIED). Base branch is `integration` for all (PR #824).

| ID | Title | Scope and old items absorbed | Depends on (rows + open cards) | Size | Ends with gate |
|---|---|---|---|---|---|
| S1 | Baseline run and evidence accounting | Run G-base at current `origin/integration` and record it. Account for the 13 `ironbelly/shadow-runs` commits not in integration (549-PI 2 AC4 row), the location of run-1, run-2 and COMPARE evidence, and the two files #890 says are lost. Absorbs 549 AC4 research half, AC6 (as a record; no deletion), P1 pin. Read-only except one record file under `.dev/`. | none; D10 | S | Yes: G1 |
| S2 | One Fable/Tier 0 check for every panel template | Move the check from `reflect-*` only (`panel.py:80-134`, called at `:249-254`, docstring "Generic panels are not checked" `:87`) to all templates. Decide the tier file's `claude-fable-5-1` entries (`review-tiers.default.json:17,23,38`). Absorbs 487 scope item 3 (Fable half) and 487 acceptance 4 for product panels. Opus ceiling stays in 487. | S1; D7 | S | Yes: G2 |
| S3 | Tasklist experiment inventory (= #550 step 1) | One row per experiment after baseline `6c0984326`, from `c44c98a77`: evidence path and class proven / not proven / untested, including the Recipe Ledger result (not adopted, PR #873) and the wonsol severity evidence caveat (#890). Absorbs 549 P5, AC7 inventory half, #550 steps 1 and 2. Creates S11 only if at least one design is proven. | S1; D3, D9 | S | Yes: G3 (checklist) |
| S4 | One finding model | Implement the D1 answer: name the shared model in code docs, add the state-digest field to `review-ledger/1` (`ledger.py:17`) so stoprule's sealed ledger maps to it (OQ-7, conflict C520-1), keep consequence-based grading and `review fixcheck` (#582) in the shared interface. Absorbs 520 AC1b, 549 OQ-7. Must not touch `cli/reflect/`. | S1; D1 | M | Yes: G4 |
| S5 | Spec-panel prose folds and an end-to-end loop test | Fold diffgate into spec-panel prose, add held-count disclosure and fix map per hunk (the prose-only items, `findings.md:533-534` as cited in 549-XC 3 item 7). Add the end-to-end loop test (first review, revision, re-review, escalation at review 3). Absorbs 520 AC2 residue and PR #940 diffgate outcome. Ledger-touching items wait for S4. | S1 | M | Yes: G5 |
| S6 | Commit stoprule into the repo | Port the stoprule command, skill, `stoprule.py` and the `finding-grader` agent from installed-only copies to `src/superclaude/` through the 11-contract port list (549-PI 4 item 13; contract 12 fix audit excluded with ponytail). Unblocks #733 and #734 (computed verdict) and #877. Absorbs PR #940 "stoprule keep-and-commit". | S4, S5; D1 | L | Yes: G6 |
| S7 | Reflect `panel` engine as opt-in | Add `--t2-engine panel` (rejected today: "ships in Stage 3", reflect `SKILL.md:87`), decide whether reflect calls `cli/review/` from Python or stays skill-text only (549-PI 4 item 14). Default stays `legacy`. Contract stays 1.9.0. Absorbs 520 AC3 (build half), 549 reflect thin module, 549 no-regression gates. | S2, S4; D4 | L | Yes: G7 |
| S8 | Workflow Wave 4 engine choice | Decide and implement how Wave 4 reaches the panel through reflect (it passes defaults today: `sc-workflow-protocol/SKILL.md:91`). Keep Wave 4 advisory and Wave 4R separate (`:95`). Precondition: #969 merged or closed. Absorbs 520 AC4, 549 workflow thin module. | S7; D2 | S | Yes: G8 |
| S9 | Reflect default engine flip (conditional) | Created now, claimed only if D4 is answered with the flip option. Runs Q1, then flips `--t2-engine` default. If D4 keeps `legacy`, the owner defers it and the parent can still close. Absorbs 520 AC3 rollout gate, 549 plan "engine cutover order". | S7, S8; D4, D5 | M | Yes: G7 rerun + Q1 |
| S10 | Entry-point document and cross-caller integration check | Document the entry point and the call paths of spec-panel (`document_review_loop_prompts.md:68-70`), reflect (`SKILL.md:338-349`), workflow (through reflect, `:91`); state the cli-eval relation (`sc-cli-eval-protocol/SKILL.md:85`); drop cli-portify. Add the integration test. Record or reassign the orchestrator-mode alignment (520 comment 2026-11-13, no record found, 520-PI 2). Absorbs 520 AC1a, AC5 residue, AC6, the "Components Affected" list (one list, 549-XC 1 row 4). | S5, S6, S7, S8 (and S9 if not deferred) | M | Yes: G10 |
| S11 | Fold in and re-test proven tasklist designs (NOT created now) | Created by S3 only if the inventory finds a proven design. Re-test against the 16-defect ground truth on the hand-run rig (not 487). Absorbs #550 steps 3 and 4. | S3, S7; D5 | M | Yes: Q2 |

Not scheduled and not in the parent: PR review module (no code, 549-PI 2), `lint_cmd` and `estimate_cmd` leftovers named in `cli/review/__init__.py:19-34` (520-PI 5 Q6, UNVERIFIED owner), the Decide module (memory note only, no issue; 549-PI 5 Q7, UNVERIFIED), tier and panel data alignment of #489 (stays with 487/488).

## Gates

### Deterministic gates (these never wait on 487)

**G-base** (run by the coordinator at claim time and at close time of every sub-issue that changes `src/` or `tests/`):
```
uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q
make lint
make verify-sync
```
Pass: all three exit 0, and `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` prints at least 38. UNVERIFIED that G-base is green at HEAD: the Task 1 reports ran no tests (520-PI 6, 549-PI 6, 487-PI 6). That is why S1 runs it first.

**G-contract** (S4 as a no-touch check, S7, S9): the recorded 1.8.0 fixtures and the current 1.9.0 contract both pass `panel_lint` (`panel_lint.py:187-190` accepts both; exact command UNVERIFIED, S7 records it); `git diff origin/integration -- src/superclaude/cli/reflect/contract.py` shows no change to stable fields (549-PI 2, "Contract ... HELD"). The historical 36-case matrix is not rerun without its fixture set (549 comment 2026-11-24 step 3).

| Gate | Sub-issue | Command or check | Passes when |
|---|---|---|---|
| G1 | S1 | G-base at the claim commit; `git log origin/integration..origin/ironbelly/shadow-runs --oneline`; `git worktree list`; `orca worktree list` | G-base result recorded (if red: stop, post failing tests on the parent, S2 onward do not start). All 13 commits have a disposition: landed under another hash (hash cited), needs a PR, or drop (with the owner's typed go). The two #890 files are each marked found or lost. Nothing deleted. |
| G2 | S2 | `uv run pytest tests/review/test_review_panel.py tests/review/test_review_panel_live7.py tests/review/test_review_panel_reflect_profile.py tests/review/test_review_panel_exclusion.py tests/review/test_review_default_template.py -q`, then G-base | New tests show every packaged template (`classic`, `live7`, `wonsol`, six `reflect-*`) on `anthropic-only` and `gateway` can never resolve to Fable; they fail on the old code and pass on the new. If the tier file changed, `tests/review/fixtures/panel-golden-packaged-tiers.json` hashes are updated in the same PR (PR #941 did this for three). |
| G3 | S3 | `test -e <path>` loop over every evidence path in the inventory | No blank row; every path exists or is marked lost; class counts posted; S11 created or "none proven" stated. |
| G4 | S4 | `uv run pytest tests/review/test_review_ledger.py tests/review/test_review_findings.py tests/review/test_review_telemetry.py -q`, G-base, `git diff origin/integration -- src/superclaude/cli/reflect src/superclaude/skills/sc-reflect-protocol` | A new test maps a stoprule sealed-ledger fixture (source UNVERIFIED; look under `.dev/research/spec-panel-variants-877/`) into `review-ledger/1` and back without loss of the state digest. The reflect diff is empty. PR body quotes the owner's D1 answer. |
| G5 | S5 | `uv run pytest tests/skills/test_spec_panel_review_loop.py tests/review/test_review_ledger.py tests/review/test_review_rules_text.py -q`, `make verify-sync` | The new end-to-end test drives review 1, revision, review 2 and an unresolved blocking finding at review 3 to `verdict: FAIL` with no review 4 (existing unit coverage: `test_review_ledger.py:277,476`, `test_spec_panel_review_loop.py:117`). |
| G6 | S6 | Stoprule's own tests (ported; existence UNVERIFIED), G-base, `make verify-sync`, `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` | Same sealed ledger gives the same computed verdict byte for byte; stoprule's review cap equals spec-panel's 3 (549-PI 4 item 13); a stub grader test passes; every grep hit is justified under the repo's "no hardcoded src paths in installed primitives" rule; `ls src/superclaude/skills/sc-spec-panel-stoprule-protocol` succeeds. |
| G7 | S7, S9 | G-base, G-contract, `uv run pytest tests/cli/reflect/test_verdict_mapping.py tests/cli/reflect/test_shadow_skill_contract.py tests/cli/reflect/test_shadow_exit_script.py tests/cli/reflect/test_verdict_replay_script.py tests/review/test_reflect_stage0a_replay.py -q` | All green; default engine is still `legacy` after S7 (skill-text test); a `legacy` run replays byte-identical contract output before and after; `panel` and `shadow` runs lint clean under 1.9.0. |
| G8 | S8 | `uv run pytest tests/commands/test_workflow_command.py -q`, G-base | Wave 4 still records `reflect_status` and `reflect_report_path`; findings never change workflow `status`; Wave 4R untouched; the engine flag passed equals the D2 and D4 answers; quick depth behavior equals #969's. |
| G10 | S10 | New `tests/review/test_cross_caller_integration.py` (name proposed, UNVERIFIED), G-base, `make verify-sync` | The three callers resolve the same panel template and parse the same finding model by the documented path; the document carries a "verified at commit <sha>" line and lists callers that exist today. |

### Quality evals (separate; run on a hand-run rig, not on 487)

| Eval | Sub-issue | Method | Passes when |
|---|---|---|---|
| Q1 panel vs legacy | S9 | Blind scored. Both arms run concurrently (487 Why: stored baselines drift, the same design cost 0.53x tokens when re-run). Ground truth is an adjudicated defect set graded under the post-#582 consequence rule; the 44-defect ledger counted 20 blocking under the older rule and must be re-graded first (549-XC 4 R11). Served model logged per call; the run is INVALID if a model is unserved, substituted or unknown (`docs/reference/model-aliases.md:144`; PRs #941, #960). Bar and the minimum detectable effect are written into the S9 issue before any run (487 Why: "n=6 runs could not separate any design from the baseline", so "no difference" means nothing without an MDE). | Proposal for the owner to set (D5): lower bound of the paired difference in blocking recall is at least 0, no verdict flips on the replay set, cost reported. If the bar is missed and the owner flips anyway, the record says "override", as for wonsol in PR #886. |
| Q2 tasklist re-test | S11 | Same method, 16-defect ground truth and blind judges (#550 step 4). | Owner sets the bar when S11 is created. |
| Q3 golden replay (ab4, PN1) | none here | 487 acceptance 1. | Stays in 487. |

## Already done (do not redo)

| Item | PR | Evidence |
|---|---|---|
| Shared kernel `src/superclaude/cli/review/` (panel, findings, ledger, telemetry, manifest, cluster, fixcheck) | [#490](https://github.com/IronbellyOrg/IronClaude/pull/490), [#498](https://github.com/IronbellyOrg/IronClaude/pull/498), [#519](https://github.com/IronbellyOrg/IronClaude/pull/519), [#582](https://github.com/IronbellyOrg/IronClaude/pull/582), [#623](https://github.com/IronbellyOrg/IronClaude/pull/623) | 520-PI 2 row 1; 549-PI 2 "Shared core"; PR list from the seed brief |
| Run-1 and run-2 research, comparison and merge (status `partial`: 14 open points, 7 HIGH invariants) | [#581](https://github.com/IronbellyOrg/IronClaude/pull/581) | 549-PI 2 AC1, AC2 |
| Tasklist branch merged; Recipe Ledger not adopted, Sweep Sheet stopped | [#873](https://github.com/IronbellyOrg/IronClaude/pull/873) | 549-PI 3 |
| wonsol evidence (confirm test missed its bar, owner kept it) | [#886](https://github.com/IronbellyOrg/IronClaude/pull/886) | 549-PI 3 |
| Spec-panel variant outcomes (stoprule keep-and-commit, diffgate fold, three retired) | [#940](https://github.com/IronbellyOrg/IronClaude/pull/940) | 549-PI 3. Decisions only; nothing is committed to `src/` yet (S5, S6). |
| Workflow Wave 4 records `reflect_status` and `reflect_report_path` and stays advisory; Wave 4R separate | [#903](https://github.com/IronbellyOrg/IronClaude/pull/903) (Wave 4R part) | `sc-workflow-protocol/SKILL.md:91,95,115` (520-PI 2). The PR that introduced the Wave 4 records is not stated in the reports (UNVERIFIED). |
| 520 AC2 third-review escalation | not stated in the reports (UNVERIFIED) | `commands/spec-panel.md:261`; `tests/review/test_review_ledger.py:277,476`; `tests/skills/test_spec_panel_review_loop.py:117` |
| 520 AC5 four behaviors: deterministic resolution, revision transitions, no-valid-block refusal, telemetry validation | not stated (UNVERIFIED) | `tests/review/test_review_panel.py:294`, `test_review_ledger.py:153,345`, `test_review_telemetry.py:111` |
| Reflect shadow engine, `legacy` default | [#519](https://github.com/IronbellyOrg/IronClaude/pull/519) | reflect `SKILL.md:87` |
| Consequence-based grading and `review fixcheck` | [#582](https://github.com/IronbellyOrg/IronClaude/pull/582) | 520-PI 2 |
| Base branch is `integration` | [#824](https://github.com/IronbellyOrg/IronClaude/pull/824) | 549-PI 3 |
| Tier models glm-5.4, qwen4-max; failover note; served-model proof route | [#947](https://github.com/IronbellyOrg/IronClaude/pull/947), [#941](https://github.com/IronbellyOrg/IronClaude/pull/941), [#935](https://github.com/IronbellyOrg/IronClaude/pull/935), [#960](https://github.com/IronbellyOrg/IronClaude/pull/960), [#964](https://github.com/IronbellyOrg/IronClaude/pull/964) | 487-PI 3a |
| Contract stays 1.9.0; unused attribute dropped | [#889](https://github.com/IronbellyOrg/IronClaude/pull/889) | 549-PI 3 |
| Tasklist family retired; cli-portify removed | [#632](https://github.com/IronbellyOrg/IronClaude/pull/632), [#633](https://github.com/IronbellyOrg/IronClaude/pull/633), [#629](https://github.com/IronbellyOrg/IronClaude/pull/629) | 549-PI 2 "Thin module: tasklist"; 487-PI 3b; 520-PI 2 AC6 |

## Dropped as stale

| Item | Reason and evidence |
|---|---|
| "reflect contract 1.8.0 byte-identical gate" (549 P2, Out of Scope; 520 AC3) | Contract is 1.9.0 (`sc-reflect-protocol/SKILL.md:706-709`; `panel_lint.py:187-190` accepts 1.8.0 and 1.9.0). Replaced by G-contract. |
| "36-test verdict matrix" | 38 tests today (`tests/cli/reflect/test_verdict_mapping.py`; 37 before PR #889). Fixture set of the original 36 is not recorded (549 comment 2026-11-24). Replaced by "at least 38". |
| "merge to `master`" (549 P3, AC4) | `integration` is the base since PR #824; `master` takes release PRs only. |
| Thin tasklist module (549) | Command and skill retired (`install_retired_data.py:25,72`, PR #633). Tasklist survives only as experiment designs (S3, S11), subject to D3. |
| cli-portify clause and file entries (520 AC6, Components) | Removed by PR #629 (520-PI 2 AC6 row). |
| `data/review-panel.default.json` (520 Components) | Gone; default is `review-default.json` selecting `wonsol` (`panel.py:447-462`). |
| "#520 still describes #519 as open" (549 comments 2026-11-14, 2026-11-24) | 520's body now says merged (549-XC 1 row 8). |
| Branch rule `feat_review-panel/<name>` (549 P4) | No such branch exists (`git branch -r`, 549-PI 2); conflicts with `<login>/issue-<N>` rule (CLAUDE.md "Names"). Subject to D10. |
| Stacked-PR decision (549 P4) | Not needed: sub-issues run one at a time, each from `integration` after the previous merged (seed constraint). Both old branches are already merged or accounted for (S1). |
| AC5 "new unification worktree" and AC8 close rule (549) | Every sub-issue gets its own Orca worktree through `/sc:issue --claim`. A standing "unification worktree" has no job. Subject to D10. |
| Separate "unification plan" document (549 AC3) | Replaced by the parent body plus the sub-issue table (D11). |
| 487 Part E premises: `cli/sprint/` scheduler, `scripts/eval_workflow_vs_task_builder.py` companion | Deleted by PR #632 and PR #656 (487-PI 2 "Stale premises"). Restore from git history before reuse. |
| 487 model names GLM 5.3 and Qwen 3.8; ab5 panel `t1b,t2,t3,t4` | Replaced by PR #947 (glm-5.4, qwen4-max) and the shipped `wonsol`/`live7` (487-PI 2). |
| 487 registry arms from `ledger`, `ponytail`, `armb`, `diffgate` | Retired or folded by PR #940. |
| 487 "task review loops" via tasklist | Tasklist retired; only `/sc:workflow` plans remain (487-XC 2 point 6). |
| Observation that the 2026-11-26 findings link works | PR #861 is closed unmerged; the link resolves only while that commit stays reachable (549-PI 6). Do not cite it as evidence. |

## Open owner decisions for decision cards

Every card is created `OPEN`. "Pick" is the agents' suggestion only. No agent may write "decided" or act on a pick (seed constraints). Answers are given in chat by code, for example `D1-a`.

| Card | Question | Options | Agents' pick | Blocks |
|---|---|---|---|---|
| D1 | Which finding model is "the shared model"? (K3, OQ-7, C520-1) | a. `findings-v1` + `review-ledger/1`, with a state-digest field so stoprule maps to it. b. `findings-v2` + `review-panel/1`. c. A new model both map to. d. Stoprule keeps its own ledger; reword AC1 to say so. | a. It is the end condition PR #940 already accepted ("stoprule's report maps to `review-ledger/1`", 520-PI 3 #940 row; `findings.md:49,119-121`) and the smallest change. Uncertainty: `findings.md` read only in part (549-PI 6). | S4, S6 (and S10 wording) |
| D2 | Is workflow its own module, or does it reach the panel only through reflect? (K1) | a. Through reflect only. b. Own thin module. c. Through reflect now, revisit after S9. | a. 520 text and the code agree (`sc-workflow-protocol/SKILL.md:91`); b would add the second review pass 520 rules out (520-XC 2 C2). | S8 |
| D3 | Does tasklist stay in the target? (K2) | a. Drop; experiment designs only via S3. b. Restore a tasklist host first. | a. Retired by PR #633; #550's own review says "without restoring the retired tasklist command family". | S3, S11 |
| D4 | Reflect's default `--t2-engine`: who decides and when? | a. Keep `legacy` default; ship opt-in `panel` only (S7). b. Flip after Q1 passes (S9). c. Flip after deterministic gates only. | a now, revisit b later. No blind-scored evidence says the panel beats legacy (520 comment 2026-11-17; PR #886); c would repeat the wonsol situation. Uncertainty: owner of this decision is named nowhere (549-XC 3 item 5). | S7 scope, S8, S9 |
| D5 | Where does the quality eval run, and who sets its bar? | a. Hand-run rig now, owner approves the bar before the run. b. 487's scoring subset, after its owner gate is answered. c. No quality eval; deterministic gates only. | a. 487 is blocked and unbuilt (RC4); the rig exists (`.dev/research/346-review-loop-experiments/`). Wonsol stays "provisional" in all gate wording unless the owner says otherwise (549-PI 5 Q8). | S9, S11 |
| D6 | How does 487 relate to the parent? | a. Sibling, linked only (this spec). b. Sub-issue. c. Split: policy and telemetry into the parent, rest stays. | a, with only S2 moved (c in its smallest form). b puts 487's owner gate on the parent. Telemetry extension stays in 487: no non-487 consumer is evidenced and new models are "unscored and unpriced" (PR #947 body, 487-PI 5 Q6). | Parent creation (no sub-issue) |
| D7 | Do the Fable ban and Opus ceiling apply to product panels? | a. Fable ban on all templates; Opus ceiling lab-only. b. Both on product panels (five `reflect-*` templates put `tier1a`, Opus first, in every Tier 2 review: 487-XC 2 point 2). c. Neither; leave as is. | a. Smallest change that meets 487 acceptance 4 for product panels without changing reflect templates. | S2 |
| D8 | May #549 and #520 be closed as superseded? (each has an owner-set close rule) | a. Close both after the parent exists. b. Close 549 only; keep 520 as a record. c. Keep both open and re-parent them as sub-issues. | a. Two open trackers for one programme is RC2/RC3; all items are mapped. | Last step of the coordinator (no sub-issue) |
| D9 | May #550 be written to (re-parent)? | a. Re-parent and use it as S3. b. Leave it under 549; S3 is new and points to it. c. Close it as superseded. | a, conditional on GitHub allowing the move (UNVERIFIED). | S3 |
| D10 | Drop the `feat_review-panel/<name>` rule and the "new unification worktree" step? Authorize any deletion of old branches or worktrees found in S1? | a. Drop both rules; deletions need a separate typed go per item. b. Keep the branch rule as a deliberate exception. c. Keep the unification worktree step. | a. No such branches exist; evidence loss came from deleting early (RC5). | S1 |
| D11 | Is the parent body plus sub-issue table accepted as the "unification plan" (549 AC3)? | a. Yes. b. No: add a plan-document sub-issue first. | a. Its open inputs are decisions D1 to D5, which are cards, and the rest is the table. A plan document would repeat it and be stale on arrival (RC1). Uncertainty: 549's plan also wanted "value capture" and "migration"; both map to S1, S3 and S7. | Parent creation |
| D12 | Does the headless-Claude backlog rule cover 487 (and reflect's swarm runs)? | a. Yes, 487 stays in backlog. b. No, 487 P0 may start. c. Covers 487 only. | None. The rule text was not found (487-PI 6) and the owner has not answered since 2026-11-17. If the rule covers reflect's headless Tier 2 swarm runs, S7 and S9 runs stall too (487-XC 4 risk 11, UNVERIFIED). | 487 only; S7 and S9 runs if it covers them |

Suggested order to ask: D11, D6, D8 (shape, one message each); then D7, D1, D3, D9, D10; then D2, D4, D5 when S7 nears; D12 any time.

## Coordinator instructions

1. **One at a time.** Claim with `/sc:issue --claim <N> --repo IronbellyOrg/IronClaude` (the skill assigns, runs the accuracy check, creates the Orca worktree with an agent). Take the lowest-numbered row whose "depends on" rows are closed and whose blocking cards are answered. Never run two sub-issues at once, even when both are unblocked.
2. **If the next row is blocked only by an open card**, stop and ask the owner in chat or on the dashboard for that card. Do not guess the pick. A later row may be taken only if its own dependencies are met (for example S5 while D1 is open).
3. **Preconditions before claiming row N.** Previous sub-issues it depends on are closed AND their gate output is in a comment. Verify rather than trust: `gh issue view <N-1> --repo IronbellyOrg/IronClaude --json state,closedAt`; `gh pr view <PR> --repo IronbellyOrg/IronClaude --json state,baseRefName,mergeCommit`; `git fetch origin && git merge-base --is-ancestor <mergeCommit> origin/integration`; then run G-base on `origin/integration` and compare with the posted result. If any check fails, do not claim; comment on the parent.
4. **Base branch** is `integration` for every worktree and PR. Open PRs only with `/sc:pr-submit --monitor 3`, with `--repo IronbellyOrg/IronClaude`. Check the returned URL is `https://github.com/IronbellyOrg/IronClaude/pull/N`.
5. **Close a sub-issue** only when its gate command output is pasted in a comment and the PR is merged to `integration`. Gate failure means the sub-issue stays open and the next row does not start.
6. **After S6 closes**, comment on #877, #733, #734 and #878. **After S3 closes**, create S11 only if the inventory found a proven design.
7. **Last step**, only after D8 is answered: post the supersession comments, link the parent, close #549 and #520.
8. **Do not touch:**
   - SuperClaude-Org in any form; no Orca link flags (`--issue`, `--pr`);
   - `.claude/` paths (never stage; edit `src/superclaude/` then `make sync-dev`);
   - `cli/reflect/contract.py` stable fields, or `cli/reflect/` at all in S4;
   - `review-tiers.default.json` without updating `tests/review/fixtures/panel-golden-packaged-tiers.json` in the same PR;
   - 487's `lab` design or code, and #550 unless D9 allows;
   - old branches or worktrees: no deletion without a typed go per item;
   - the retired tasklist command family (do not restore it);
   - `src/superclaude/` paths inside installed primitives (use `~/.claude/...` installed paths).
9. **Records.** `.dev/tasks/` stays staged (`git add .dev/tasks`); staging is not committing. Decisions: write only what the owner typed; never label an agent pick as decided.

## Risks

| # | Risk | Evidence | Mitigation |
|---|---|---|---|
| R1 | G-base is red at HEAD, so every later gate is meaningless. | Task 1 ran no tests (520-PI 6, 549-PI 6). | S1 runs it first and stops everything if red. |
| R2 | The sub-issues go stale the way the three bodies did (RC1). | 520-PI 1: body facts moved within three weeks. | Fact register in the parent with dates; each Standard body has a "Re-check these first" list; `/sc:issue --claim` runs an accuracy check at claim time. |
| R3 | Closing #549 and #520 overrides owner-set close rules. | 549 comment 2026-11-14; 520 comment 2026-11-24 step 5. | D8 gate; post the mapping before closing. |
| R4 | The D1 pick (model `a`) may lose to stoprule's different shape. | `findings.md:554` says it "maps in part" (549-XC 2 K3). | S4 has a round-trip test and a defined fallback (D1-d). Stoprule is not committed (S6) until S4 closes. |
| R5 | S6 is large (stoprule is 2,050 lines per `findings.md:546`) and its test coverage is unknown. | 549-XC 4 R5. | Split S6 at claim time if the first estimate exceeds one PR; the 11-contract list is the split line. |
| R6 | Q1 is underpowered. Earlier runs of n=6 could not separate any design from the baseline. | 487 Why (as quoted in 487-PI 1). | The bar and MDE are fixed before the run; a result below the MDE is reported as "inconclusive", not "no difference". |
| R7 | Silent failover substitutes models mid-eval. | `review-tiers.default.json` gateway note, PR #941. | Q1 stops as INVALID on substitution. |
| R8 | The evidence under "proven" is weaker than assumed. | #890 (counting defect, lost files), PR #886 body. | S3 classes the wonsol evidence as caveated; D5 keeps wonsol "provisional" in gate wording. |
| R9 | Editing the tier file for S2 breaks golden hashes. | PR #941 touched three golden hashes. | Hash fixture update is part of G2. |
| R10 | 487's owner gate (D12) also stops reflect's headless runs. | 487-XC 4 risk 11 (UNVERIFIED). | Ask D12 early; if yes, S9 and S11 runs use the owner's approved route. |
| R11 | #969 or other open PRs (#953, #951) merge mid-sprint and shift gate fixtures. | 549-PI 3 (#953 changes reflect test fixtures). | Coordinator re-runs G-base at claim time (step 3). |
| R12 | GitHub behavior assumed without a source: one parent per sub-issue; sub-issue write API. | Not in the sources. | UNVERIFIED; check with `gh api` read-only before the owner answers D9, and fall back to D9-b. |
| R13 | Owner capacity: the same few people answer 12 cards. | 487-XC 4 risk 6. | Ask in the suggested order; decision-free rows (S1, S3 partly, S5) proceed meanwhile. |

Not verified by this spec: sizes, G-base passing, the exact `panel_lint` command, stoprule test inventory, any GitHub write endpoint, and anything under "UNVERIFIED" above. No GitHub or repository file other than this one was written.
