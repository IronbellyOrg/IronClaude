# RV-B review: technical docs (workstream B) at tag v6.4.0

Reviewer: RV-B (did not write the work). Read-only. Tree = tag v6.4.0 (f06c16c61) plus uncommitted edits.

## Scope checked

- New: docs/developer-guide/{release-pipeline,pr-submit-merge-guard,test-suite-and-ci,plugin-mirror,pragmatic-helper-style}.md
- Edited: docs/developer-guide/* (README, documentation-index, review-severity-rule, technical-architecture, contributing-code, sweep-engine, sweep-engine-runbook, orchestration-cli-internals, lifecycle-matrix, paid-tests, session-memory, branch-protection-multi-repo, SuperClaude-Developer-Guide-Commands-Skills-Agents), docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (new 1.2), CONTRIBUTING.md, docs/testing/release/G08-coordination.md, XC-cross-cutting.md.
- Claims sampled: about 120 (about 75 file:line cites in the five new docs, the rest in the edited docs). Method: re-read source at the tag for every one.

## Mechanical gates (all passed)

- `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q`: 43 passed. The sha256-pinned four-backtick blocks in technical-architecture.md are unchanged (the edits are outside the fences).
- Also ran: tests/skills/test_review_severity_rule.py (59 passed), tests/skills/test_release_testing_baselines.py, tests/docs, tests/identity, tests/release_prep, tests/cli/test_pragmatic_helper.py, tests/hooks/test_pragmatic_subagent.py, tests/pr_submit/test_static_grep.py (614 passed, 1 skipped together), tests/paid (164 passed, 8 skipped, matches paid-tests.md), tests/lifecycle (52 collected, matches lifecycle-matrix.md).
- Scope: `git diff --name-only` has no path under src/, .claude/, plugins/, CLAUDE.md, docs/designs/, docs/memory/, docs/releases/. No untracked files outside docs/developer-guide/ (5 new) and docs/testing/v6.4.0/.
- Index links: every relative link in README.md, documentation-index.md, the five new docs and CONTRIBUTING.md resolves to an existing file; anchors `branch-protection.md#set-up-the-staging-branch` and `#rename-a-branch-role` exist. All five new docs are listed in developer-guide/README.md and documentation-index.md.
- Built vs described: release-pipeline.md has an explicit "Status at the tag: built and not built" table. Staging branch absent on origin confirmed live (`git ls-remote --heads origin staging` printed nothing, rc 0, while master and integration listed). CONTRIBUTING.md, contributing-code.md, documentation-index.md and branch-protection-multi-repo.md all say the staging branch did not exist at the tag.

## Claims verified CODE-VERIFIED (selection)

- review-severity-rule.md: S1-S5 at pragmatic.md:318-322, verdict bullet 317, 314-315, 323-324 (all match); S3 text "at most 3 fix cycles (4 reviews)"; diagram shows review 1 to review 4; (f) row matches CAP_REGRESSION `[4-9]` and `CAP_REGRESSION_ALLOW` empty (test_review_severity_rule.py:310-318); 52 and 25 edit rows (lines 285, 292); `/sc:workflow` cap stays 2 (pragmatic.md:319, remediation.md R1 line 21, line 118); no stale "2-fix" left except in explicitly labelled 5.0.0 records (lines 5, 43, 49, 53-55, 69). v6.0.0 text had "at most 2 fix cycles" (git show v6.0.0).
- release-pipeline.md: roles file lines 5-8; branch_roles.py; protect-staging.json rules and bypass actor; staging_parity.py 21 items (658-680), PARITY_OK/FAIL (709-716), items test asserts 21; release_prep.py nine legs (824-834), words and exit codes (30-37, doc 17-19), scope leg, `release-prep.md:14` says "eight named legs" (defect correctly reported); promote.sh six refuse tokens; file-tests.sh 49-row cap; record.sh cap "passes=<n> of 3 fix_cycles=<n> of 2", exit 0/10/11, WAIVE rule, `check` line; release.sh nine check names and eight stop codes, two writers, shape rule, do_tag order, stray-tag NO_PR, `--frozen-head` at line 537, tag message has no "(parent issue #n)" (tag message read with git cat-file, matches the "not cut through this pipeline" claim); identity-floor lines at the five named files (873, 19, 36, 1508, 7); guard version 6 and pre-push version 4; test_github_files_and_floors.py line ranges; catalogue 31 rows.
- pr-submit-merge-guard.md: merge_guard.py layout and every function range (engage 498-547, final 588-663, checkpoint 666-681, post_ready_outcome 684-704, post_ready_decision 707-739, _reconcile 760-791, resume 794-851, guard_status 422-446, classify_toggles 454-480); decision order in final_release_decision matches steps 1-7; `_SECURITY_REVIEW_VALUES` four values (line 65); fsm.py clamp at 161-163, `_effective_ordinal` 1023-1027, `_proposal` 1030-1032, report constant 55-62, worktree_same_repo 692-708; SKILL.md lines 241-243, 261-269, 283-284, 299, 322-328, 376, 389; merge-guard.md lines cited; set-draft-state.sh header; run_log.py 24/206/364; models.py 102-103; `--worktree` added by commit 1a22ee509 after the baseline.
- test-suite-and-ci.md: 37 folders, 31 at baseline, the six new ones, per-folder test-file counts (cli 139, swarm 119, skills 93, audit 71, pr_submit 52, troubleshoot 43); pyproject.toml lines 108, 114, 117, 141-142, 148-149; conftest.py 31-49; budget.py; test.yml jobs and lines; hook byte-equality test lines (733, 792, 858, 869, 977, 1142, 1160).
- plugin-mirror.md: 146 tracked files, 145 twins, 48 differ (recomputed with cmp), counts 22/7/20/15 vs 41/33/45/20, the 19 missing commands (comm), six commands and seven hook scripts, build script lines 18/22/84/89 and the absent `plugins/superclaude/manifest/` (so the "build-plugin expected to fail" defect is real), spec-panel.md:266 fallback.
- pragmatic-helper-style.md: 9,600 cap and 23-character header, 9,486 and 36,122 characters, 15 markers, helper functions and error paths, Makefile 108-110/157-166/315-334, hooks.json 159/169-177 (timeout 5), install_hooks.py 66-68, test names and lines.
- Edited docs: command counts (41/33/45/20), 20 top-level CLI commands (ran `superclaude --help` under a throwaway HOME), 25 commands with Unattended section and the 16 without, 15-entry never-as-worker list, WORKER-CONTRACT.md 552 lines, script sizes (977/590/358/203/2293/622/669), main.py lines 591/595/599/612, ALLOWED_ORCA 12 templates over 7 verbs, SECTIONS 13, sweep constants (7 days, 4/1/32 MiB, 1800 s), asks relay constants (110 s, 90 s, 30 s), engine registry three modules, no change to session-memory's cited files since 51f0c9a1, worker-stop-guard default mode `log` version 3.

## Findings

### F1 (MEDIUM) Wrong test file for the `--frozen-head` text pins (3 places)

- Where: docs/developer-guide/pr-submit-merge-guard.md:125 and :138; docs/developer-guide/test-suite-and-ci.md:45.
- Claim: `tests/pr_submit/test_skill_parse.py:900-957` pins that the command, skill and state-machine ref name the flag and that the Wave 0 bullet says the plan gate is skipped.
- Evidence: `tests/pr_submit/test_skill_parse.py` has 175 lines. The tests at lines 900-957 are in `tests/pr_submit/test_static_grep.py:900` (`test_frozen_head_wave0_bullet_says_the_plan_gate_is_skipped`) and `:930` (`test_frozen_head_is_named_in_command_skill_and_state_machine_ref`). `test_skill_parse.py:141-175` pins only the parser (default off, clamp to 1, tier 0, takes no value).
- Consequence: the "Pinned by" and "Test" columns send a maintainer to the wrong file; someone editing SKILL.md:328 runs test_skill_parse.py, which does not cover it. The statement about what is pinned is true.
- Fix: in all three places write `tests/pr_submit/test_static_grep.py:900-957` for the text pins; in pr-submit-merge-guard.md:138 add `tests/pr_submit/test_skill_parse.py:141-175` for the parser clamp.

### F2 (MEDIUM) release-pipeline.md contradicts the same change set about documentation-index.md

- Where: docs/developer-guide/release-pipeline.md:145 ("Known gaps at the tag").
- Claim: `CLAUDE.md` (lines 128 and 135) and `docs/developer-guide/documentation-index.md` (line 50) still describe a two-branch flow.
- Evidence: CLAUDE.md:128 and :135 do (verified). documentation-index.md:50 was rewritten in this change set to name the three roles, the staging branch run sheet, and to say only CLAUDE.md "still describes the two-branch flow" (git diff of documentation-index.md, hunk at line 50).
- Consequence: the gap list asks the owner to decide about text that is already fixed; a reader trusting it re-edits a correct line.
- Fix: change the bullet to: "`CLAUDE.md` (lines 128 and 135) still describes a two-branch flow; `documentation-index.md` line 50 names the three roles and notes this. Whether to change CLAUDE.md before the staging branch exists is an owner decision."

### F3 (MEDIUM) "Every decision function starts with the same inert test" is wrong for two of five

- Where: docs/developer-guide/pr-submit-merge-guard.md:21.
- Claim: every decision function starts with the inert test (mode off, ordinal below 3, conflict cycle), first match wins.
- Evidence: `_inert` is called only by `engage_decision` (merge_guard.py:507), `final_release_decision` (:604, `_inert(mode, ordinal, RUN_CYCLE)`) and `checkpoint_decision` (:670); `resume_decision` calls it once, at :822. `post_ready_decision` (707-739) takes no mode or ordinal and has no inert row; `resume_decision` (794-851) tests the ordinal inline in its row 2 and calls `_inert` only inside row 3a/3b. The conflict-cycle reason can only fire in `engage_decision` (the other two pass the reserved cycle `run`).
- Consequence: a maintainer adding a case to `post_ready_decision` or `resume_decision` is told an inert gate exists that does not.
- Fix: "`engage_decision`, `final_release_decision` and `checkpoint_decision` start with the same inert test, first match wins (`merge_guard.py:488-495`); `post_ready_decision` and `resume_decision` do not call it and carry their own rows. The `conflict_cycle` reason can only come from `engage_decision`."

### F4 (NOTE) Cite drift in release-pipeline.md:40

- `tests/release_prep/test_parity.py:12` for the branch-role name rules; the bullet is at line 10 (line 12 is "release.sh is read here and never edited"). Fix: `:10` (or `:1-14`).

### F5 (NOTE) `resume_decision` row list omits the fall-through

- pr-submit-merge-guard.md:79 says "nine rows" and lists nine, but the code's own rows are 1, 2, 3, 3a, 3b, 4 to 9 and its last row 9 is the fall-through `NOOP nothing_to_do` (merge_guard.py:851); the doc merges code rows 7 and 8 into "a pending release" and drops the fall-through. Fix: add "otherwise `NOOP` `nothing_to_do`" and say the code numbers 11 labelled branches.

### F6 (NOTE, outside my scope, for RV-A) stale cap wording in a user doc

- docs/user-guide/commands.md:1077 still says `/sc:implement` "keeps its own severity model instead of the general 2-fix-cycle rule"; the general cap is 3 at the tag. Not edited by workstream B.

## Not found (checked, no defect)

- Pinned blocks, scope boundaries, index links, view of built-versus-not-built, review cap everywhere inside review-severity-rule.md (title, header, table, diagram, B-table caveat, guard-test row (f), open questions), all counts and numbers listed above.
- Not run: `make` targets, paid or live-model steps, `make build-plugin` (the doc marks its failure UNVERIFIED, correctly). Not read: bodies of tests/skills/test_release_testing_record.py, test_release_testing_templates.py, tests/docs/test_release_procedure.py (the docs mark these UNVERIFIED, correctly).

## VERDICT: PASS

No BLOCKING finding. Three MEDIUM findings (F1 to F3) are real but do not change a decision, deliverable or safety boundary; they should still be fixed because each is a three-line text change.
