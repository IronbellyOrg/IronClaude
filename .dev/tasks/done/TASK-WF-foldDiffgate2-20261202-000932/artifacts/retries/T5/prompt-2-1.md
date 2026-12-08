c94b6a8c691465b58105319c04f9b11f698cfaa9
Review one task for spec compliance.

Task brief: ## Task 5: Run the repository checks, replay failures on a real clone of the base, and write the PRE-EXISTING block

Depends on: Task 3, Task 4

Covers R-009.

Run, from the worktree root, and save the combined output to `./artifacts/t5-checks.log`: `uv run pytest tests/skills/test_spec_panel_diffgate_fold.py tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_severity_mapping.py tests/skills/test_review_loop_extension.py tests/skills/test_review_severity_rule.py tests/review tests/commands tests/recommend tests/core -q`, `make lint`, `make sync-dev` then `make verify-sync` (`make sync-dev` writes under `.claude/`, which is never staged), and the #878 front-matter check on both command copies (the first line is `---` and a later line is `---`: `awk 'NR==1{ if ($0!="---") exit 1; next } /^---$/{f=1; exit} END{exit !f}' <file>` exits 0 for each).

For each failing check, not only pytest (MF-2), replay it on the base with the same command form on the branch and on the base: a pytest failure by its node id alone; `make lint`; `make sync-dev` then `make verify-sync` as one pair, in that order (the clone has no `.claude/` until `make sync-dev` has run there); the front-matter awk command on the clone's copy of each command file (`$T/base/src/superclaude/commands/spec-panel.md` and `$T/base/plugins/superclaude/commands/spec-panel.md`). Base method, one shell block with `MB` read and guarded: `T=$(mktemp -d)`; `git clone -q --no-hardlinks --no-checkout "$PWD" "$T/base"`; `git -C "$T/base" checkout -q --detach "$MB"` (never name `origin/integration` inside the clone: there it is the worktree's local branch); copy `uv.lock` into `$T/base`; run the replay inside `$T/base` (for pytest, `uv run --frozen pytest <node id> -q`); remove the clone last with `rm -rf -- "${T:?}"`. A `git archive` extraction is not used: it has no `.git` and no `uv.lock`, and `tests/skills/test_review_severity_rule.py` (lines 35 to 44) runs `git ls-files` with `check=True`. Label a failure "also fails on the base" by check type (MF-2). Pytest: only when the base run exits 1 and the node id was collected there (exit 2, 4 or 5, or an uncollected id, such as the new fold test that does not exist at the base, means branch-only) and the branch's failure lines are a subset of the base's failure lines. A `make` check (`make lint`, or the `make sync-dev` then `make verify-sync` pair): only when the base output holds a recipe-error line (a line starting `make: ***`) and the branch's failure lines are a subset of the base's failure lines; the exit status is not the test, because GNU make exits 2 on a failed recipe. The awk check: only when it exits 1 on the clone's copy of that command file.

The log ends with a fixed block: a line `BASE: <full sha>` and then one line `PRE-EXISTING: <node id or check command>` (MF-2: a node id for pytest, the failing command for any other check) for every failure labelled "also fails on the base"; the pull request body quotes this block ("in the pull request body"). A failure only on this branch is fixed inside the allowed files, or written to `.dev/issues/877/blocker.md`, and the task stops.

Acceptance criteria:
- [T5.AC1] `./artifacts/t5-checks.log` shows each of `make lint`, `make verify-sync` and both front-matter checks either passing or listed as `PRE-EXISTING:` in the `BASE:` block (MF-2), and ends with the `BASE:` block.
- [T5.AC2] Every pytest failure in the log appears either as a `PRE-EXISTING:` line (MF-2: for a pytest node the base replay exited 1 and collected it; for a `make` check the base output held a recipe-error line; for the awk check the base replay exited 1) or as fixed; any number of pre-existing failures is allowed, none is excluded by name, and none is labelled pre-existing from a pytest replay that exited 2, 4 or 5.
- [T5.AC3] `git status --short` lists no path under `.claude/` as staged.
Global constraints: - Files that may change: the two command files above, one new test file `tests/skills/test_spec_panel_diffgate_fold.py`, and expectation lines in existing tests only where one fails because of the new wording (the wording below keeps every phrase those tests pin, so no such edit is expected). The files of this package (its `artifacts/` folder and progress ledger) change as well.
- Edit only Review Loop bullets 5 and 6 in each command copy. Bullets 1 to 4 and 7, the `## Review-loop prompts (hard gate)` section and the `## Unattended mode` section stay byte-identical. No new section, flag, ledger or helper program. Nothing from the Diffgate archive is copied.
- The plugin copy is already out of step with the source copy (it has no `## Unattended mode` section and `--unattended` appears on 1 line there against 4 in the source copy). Record that difference in the test; do not bring the rest of the plugin copy in step.
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` and its `fixmap-v1` block are not edited.
- Five cases exist only for the archived Diffgate program and are not written, in the plan and in the test docstring: stale baseline, duplicated finding id, out-of-order review, edit spanning a section boundary, incorrect fix mapping. A prose fold has nothing to run them against.
- The tests are static text checks of both command copies. They do not claim that a model obeys the prose.
- Never stage anything under `.claude/` (the output of `make sync-dev`). The pull request goes to `IronbellyOrg/IronClaude`, base `integration`. Pull request 1035 is merged and is not touched.
- The base commit is named only as the output of `git merge-base HEAD origin/integration` (today `ca3435a9b`), never by the moving ref alone. Every shell call starts a fresh shell, so no variable survives from one call to the next: each block that needs the base locates the package with `PKG=$(ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932 | head -n 1)`, reads `MB=$(cat "$PKG/artifacts/base-sha.txt")` and stops unless `: "${MB:?}"` and `git cat-file -e "$MB^{commit}"` both succeed.
- Never use the git stash or `git worktree add`. A temporary directory is made with `T=$(mktemp -d)` and removed only with `rm -rf -- "${T:?}"`, and only after the thing it protects has been verified.
- A check that fails also on the base commit is reported as pre-existing, not marked invalid. A failure only on this branch is fixed inside the allowed files or written to `.dev/issues/877/blocker.md`.
Start sha: c94b6a8c691465b58105319c04f9b11f698cfaa9
Diff against the start snapshot: 
--- new file since the start snapshot: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log ---
== command: uv run pytest tests/skills/test_spec_panel_diffgate_fold.py tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_severity_mapping.py tests/skills/test_review_loop_extension.py tests/skills/test_review_severity_rule.py tests/review tests/commands tests/recommend tests/core -q -rf
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.1.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-877
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.1.0
collected 1715 items

tests/skills/test_spec_panel_diffgate_fold.py ................           [  0%]
tests/skills/test_spec_panel_review_loop.py ............................ [  2%]
................                                                         [  3%]
tests/skills/test_review_severity_mapping.py ..............              [  4%]
tests/skills/test_review_loop_extension.py ..................            [  5%]
tests/skills/test_review_severity_rule.py .............................. [  7%]
.............................                                            [  8%]
tests/review/test_reflect_cluster_pairs.py ............................. [ 10%]
..s                                                                      [ 10%]
tests/review/test_reflect_consumer_inventory.py ..............           [ 11%]
tests/review/test_reflect_stage0a_replay.py .................            [ 12%]
tests/review/test_review_card_convert.py ............................... [ 14%]
........................................................................ [ 18%]
................                                                         [ 19%]
tests/review/test_review_cli.py ..............                           [ 20%]
tests/review/test_review_cluster.py .................................... [ 22%]
........................................................................ [ 26%]
.....                                                                    [ 26%]
tests/review/test_review_cluster_cmd.py ...............                  [ 27%]
tests/review/test_review_default_template.py .........                   [ 28%]
tests/review/test_review_findings.py .......................             [ 29%]
tests/review/test_review_findings_v2.py ................................ [ 31%]
............................................................             [ 34%]
tests/review/test_review_fixcheck.py ................                    [ 35%]
tests/review/test_review_ledger.py ........................              [ 37%]
tests/review/test_review_manifest.py ................................... [ 39%]
.....                                                                    [ 39%]
tests/review/test_review_panel.py ...................................... [ 41%]
...                                                                      [ 41%]
tests/review/test_review_panel_exclusion.py ............................ [ 43%]
....                                                                     [ 43%]
tests/review/test_review_panel_live7.py ...............                  [ 44%]
tests/review/test_review_panel_reflect_profile.py .................      [ 45%]
tests/review/test_review_reflect_templates.py .....................      [ 46%]
tests/review/test_review_rules_text.py .....                             [ 47%]
tests/review/test_review_safety_cmd.py ........                          [ 47%]
tests/review/test_review_safety_route.py ..........................      [ 49%]
tests/review/test_review_telemetry.py ..........                         [ 49%]
tests/review/test_review_verify_citations.py ........                    [ 50%]
tests/commands/test_auggie_review_remediation_chain.py ............      [ 50%]
tests/commands/test_auggie_review_revagent.py ............               [ 51%]
tests/commands/test_closeout_command.py ..........                       [ 52%]
tests/commands/test_git_command.py ....................                  [ 53%]
tests/commands/test_graph_command.py ................................... [ 55%]
.................                                                        [ 56%]
tests/commands/test_help_command.py ......                               [ 56%]
tests/commands/test_help_text_fixes.py .................                 [ 57%]
tests/commands/test_impact_command.py .................................. [ 59%]
...............................................                          [ 62%]
tests/commands/test_issue_command.py ................................... [ 64%]
......................                                                   [ 65%]
tests/commands/test_pragmatic_plain_english.py .....                     [ 66%]
tests/commands/test_research_command.py ..                               [ 66%]
tests/commands/test_routing_plugin_parity.py ......                      [ 66%]
tests/commands/test_sweep_command.py ................................... [ 68%]
........................................................................ [ 72%]
..............                                                           [ 73%]
tests/commands/test_workflow_command.py .......................          [ 74%]
tests/commands/test_worktrees_command.py .............                   [ 75%]
tests/recommend/test_best_model.py ........                              [ 76%]
tests/recommend/test_cache.py ...............                            [ 77%]
tests/recommend/test_cli_registration.py ....                            [ 77%]
tests/recommend/test_dispatch.py ...............                         [ 78%]
tests/recommend/test_eval_pipeline.py .....                              [ 78%]
tests/recommend/test_plugin_eval.py ........                             [ 78%]
tests/recommend/test_routing_refresh.py ................................ [ 80%]
........................................................................ [ 85%]
.......................................                                  [ 87%]
tests/recommend/test_telemetry.py .........                              [ 87%]
tests/core/test_claude_md_routing_block.py ......                        [ 88%]
tests/core/test_claude_md_worktree_rule.py .....                         [ 88%]
tests/core/test_codegraph_guide.py ...............                       [ 89%]
tests/core/test_default_branch_agreement.py .                            [ 89%]
tests/core/test_how_we_work_routing_table.py ........................... [ 90%]
...................................                                      [ 93%]
tests/core/test_how_we_work_worktree_policy.py ......................... [ 94%]
........................................................................ [ 98%]
...........                                                              [ 99%]
tests/core/test_orca_session_launch_guidance.py .....                    [ 99%]
tests/core/test_research_config.py ....                                  [ 99%]
tests/core/test_research_routing_rule.py ...                             [100%]

======================= 1714 passed, 1 skipped in 16.15s =======================
main-pytest-exit=0
== command: make lint
🔍 Checking architecture policy compliance...

=== Check 1/2: Bidirectional Command ↔ Skill Links ===
  ✅ [Check 1]: adversarial → sc-adversarial-protocol
  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
  ✅ [Check 1]: closeout → sc-closeout-protocol
  ✅ [Check 1]: git → sc-git-protocol
  ✅ [Check 1]: graph → sc-graph-protocol
  ✅ [Check 1]: impact → sc-impact-protocol
  ✅ [Check 1]: implement → sc-implement-protocol
  ✅ [Check 1]: init-lite → sc-init-lite-protocol
  ✅ [Check 1]: issue → sc-issue-protocol
  ✅ [Check 1]: pm → sc-pm-protocol
  ✅ [Check 1]: post-release → sc-post-release-protocol
  ✅ [Check 1]: pr-submit → sc-pr-submit-protocol
  ✅ [Check 1]: recommend → sc-recommend (utility skill; no -protocol suffix)
  ✅ [Check 1]: reflect → sc-reflect-protocol
  ✅ [Check 1]: release-split → sc-release-split-protocol
  ✅ [Check 1]: spec-panel-stoprule → sc-spec-panel-stoprule-protocol
  ✅ [Check 1]: swarm-wizard → sc-swarm-wizard-protocol
  ✅ [Check 1]: sweep → sc-sweep-protocol
  ✅ [Check 1]: task → sc-task-protocol
  ✅ [Check 1]: troubleshoot → sc-troubleshoot-protocol
  ✅ [Check 1]: validate-tests → sc-validate-tests-protocol
  ✅ [Check 1]: workflow → sc-workflow-protocol
  ✅ [Check 2]: sc-adversarial-protocol ← adversarial.md
  ✅ [Check 2]: sc-auggie-review-protocol ← auggie-review.md
  ✅ [Check 2]: sc-brainstorm-protocol ← brainstorm.md
  ✅ [Check 2]: sc-cleanup-audit-protocol ← cleanup-audit.md
  ✅ [Check 2]: sc-cli-eval-protocol ← cli-eval.md
  ✅ [Check 2]: sc-closeout-protocol ← closeout.md
  ✅ [Check 2]: sc-git-protocol ← git.md
  ✅ [Check 2]: sc-graph-protocol ← graph.md
  ✅ [Check 2]: sc-impact-protocol ← impact.md
  ✅ [Check 2]: sc-implement-protocol ← implement.md
  ✅ [Check 2]: sc-init-lite-protocol ← init-lite.md
  ✅ [Check 2]: sc-issue-protocol ← issue.md
  ✅ [Check 2]: sc-pm-protocol ← pm.md
  ✅ [Check 2]: sc-post-release-protocol ← post-release.md
  ✅ [Check 2]: sc-pr-submit-protocol ← pr-submit.md
  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
  ✅ [Check 2]: sc-spec-panel-stoprule-protocol ← spec-panel-stoprule.md
  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
  ✅ [Check 2]: sc-task-protocol ← task.md
  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
  ✅ [Check 2]: sc-workflow-protocol ← workflow.md

=== Check 3/4: Command Size Limits ===
  ⚠️  WARN [Check 3]: brainstorm.md (214 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: reflect.md (315 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: spec-panel-stoprule.md (481 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: spec-panel.md (488 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: troubleshoot.md (226 lines, warn threshold 200)

=== Check 6: Activation Section Present (for paired commands) ===
  ✅ [Check 6]: adversarial.md has ## Activation
  ✅ [Check 6]: auggie-review.md has ## Activation
  ✅ [Check 6]: brainstorm.md has ## Activation
  ✅ [Check 6]: cleanup-audit.md has ## Activation
  ✅ [Check 6]: cli-eval.md has ## Activation
  ✅ [Check 6]: closeout.md has ## Activation
  ✅ [Check 6]: git.md has ## Activation
  ✅ [Check 6]: graph.md has ## Activation
  ✅ [Check 6]: impact.md has ## Activation
  ✅ [Check 6]: implement.md has ## Activation
  ✅ [Check 6]: init-lite.md has ## Activation
  ✅ [Check 6]: issue.md has ## Activation
  ✅ [Check 6]: pm.md has ## Activation
  ✅ [Check 6]: post-release.md has ## Activation
  ✅ [Check 6]: pr-submit.md has ## Activation
  ✅ [Check 6]: reflect.md has ## Activation
  ✅ [Check 6]: release-split.md has ## Activation
  ✅ [Check 6]: spec-panel-stoprule.md has ## Activation
  ✅ [Check 6]: swarm-wizard.md has ## Activation
  ✅ [Check 6]: sweep.md has ## Activation
  ✅ [Check 6]: task.md has ## Activation
  ✅ [Check 6]: troubleshoot.md has ## Activation
  ✅ [Check 6]: validate-tests.md has ## Activation
  ✅ [Check 6]: workflow.md has ## Activation

=== Check 8: Skill Frontmatter Completeness ===
  ✅ [Check 8]: sc-adversarial-protocol frontmatter complete
  ✅ [Check 8]: sc-auggie-review-protocol frontmatter complete
  ✅ [Check 8]: sc-brainstorm-protocol frontmatter complete
  ✅ [Check 8]: sc-cleanup-audit-protocol frontmatter complete
  ✅ [Check 8]: sc-cli-eval-protocol frontmatter complete
  ✅ [Check 8]: sc-closeout-protocol frontmatter complete
  ✅ [Check 8]: sc-git-protocol frontmatter complete
  ✅ [Check 8]: sc-graph-protocol frontmatter complete
  ✅ [Check 8]: sc-impact-protocol frontmatter complete
  ✅ [Check 8]: sc-implement-protocol frontmatter complete
  ✅ [Check 8]: sc-init-lite-protocol frontmatter complete
  ✅ [Check 8]: sc-issue-protocol frontmatter complete
  ✅ [Check 8]: sc-pm-protocol frontmatter complete
  ✅ [Check 8]: sc-post-release-protocol frontmatter complete
  ✅ [Check 8]: sc-pr-submit-protocol frontmatter complete
  ✅ [Check 8]: sc-reflect-protocol frontmatter complete
  ✅ [Check 8]: sc-release-split-protocol frontmatter complete
  ✅ [Check 8]: sc-spec-panel-stoprule-protocol frontmatter complete
  ✅ [Check 8]: sc-swarm-wizard-protocol frontmatter complete
  ✅ [Check 8]: sc-sweep-protocol frontmatter complete
  ✅ [Check 8]: sc-task-protocol frontmatter complete
  ✅ [Check 8]: sc-troubleshoot-protocol frontmatter complete
  ✅ [Check 8]: sc-validate-tests-protocol frontmatter complete
  ✅ [Check 8]: sc-workflow-protocol frontmatter complete

=== Check 9: Protocol Naming Consistency ===
  ✅ [Check 9]: sc:adversarial-protocol ends in -protocol
  ✅ [Check 9]: sc:auggie-review-protocol ends in -protocol
  ✅ [Check 9]: sc:brainstorm-protocol ends in -protocol
  ✅ [Check 9]: sc:cleanup-audit-protocol ends in -protocol
  ✅ [Check 9]: sc:cli-eval-protocol ends in -protocol
  ✅ [Check 9]: sc:closeout-protocol ends in -protocol
  ✅ [Check 9]: sc:git-protocol ends in -protocol
  ✅ [Check 9]: sc:graph-protocol ends in -protocol
  ✅ [Check 9]: sc:impact-protocol ends in -protocol
  ✅ [Check 9]: sc:implement-protocol ends in -protocol
  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
  ✅ [Check 9]: sc:issue-protocol ends in -protocol
  ✅ [Check 9]: sc:pm-protocol ends in -protocol
  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
  ✅ [Check 9]: sc-spec-panel-stoprule-protocol ends in -protocol
  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
  ✅ [Check 9]: sc:task-protocol ends in -protocol
  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
  ✅ [Check 9]: sc:workflow-protocol ends in -protocol

=== Check 10: Workspace Suffix Blocklist ===
  ✅ [Check 10]: no *-workspace directories under .claude/skills/

=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
  ✅ [Check 11]: no contract-constant duplications

=== Checks 5/7: NEEDS DESIGN (skipped) ===
  ℹ️  Check 5 (inline protocol detection) — pending design
  ℹ️  Check 7 (activation references correct skill) — pending design

=== Summary ===
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
uv run ruff check .
All checks passed!
make-lint-exit=0
== command: make sync-dev
🔄 Syncing src/superclaude/ → .claude/ for local development...
✅ Sync complete.
   Skills:    29 directories
   Agents:    54 files
   Commands:  37 files
   Hooks:     20 files
   Templates: 52 files
make-sync-dev-exit=0
== command: make verify-sync
🔍 Verifying src/superclaude/ ↔ .claude/ sync...

=== Skills ===
  ✅ ccsession-tag
  ✅ confidence-check
  ✅ sc-adversarial-protocol
  ✅ sc-auggie-review-protocol
  ✅ sc-bare-review
  ✅ sc-brainstorm-protocol
  ✅ sc-cleanup-audit-protocol
  ✅ sc-cli-eval-protocol
  ✅ sc-closeout-protocol
  ✅ sc-crash-recovery
  ✅ sc-git-protocol
  ✅ sc-graph-protocol
  ✅ sc-impact-protocol
  ✅ sc-implement-protocol
  ✅ sc-init-lite-protocol
  ✅ sc-issue-protocol
  ✅ sc-pm-protocol
  ✅ sc-post-release-protocol
  ✅ sc-pr-submit-protocol
  ✅ sc-recommend
  ✅ sc-reflect-protocol
  ✅ sc-release-split-protocol
  ✅ sc-spec-panel-stoprule-protocol
  ✅ sc-swarm-wizard-protocol
  ✅ sc-sweep-protocol
  ✅ sc-task-protocol
  ✅ sc-troubleshoot-protocol
  ✅ sc-validate-tests-protocol
  ✅ sc-workflow-protocol

=== Agents ===
  ✅ audit-analyzer.md
  ✅ audit-comparator.md
  ✅ audit-consolidator.md
  ✅ audit-scanner.md
  ✅ audit-validator.md
  ✅ auggie-reviewer.md
  ✅ backend-architect.md
  ✅ business-panel-experts.md
  ✅ confidence-calibrator.md
  ✅ debate-orchestrator.md
  ✅ deep-research-agent.md
  ✅ deep-research.md
  ✅ devops-architect.md
  ✅ eval-docs-loader.md
  ✅ eval-run-reporter.md
  ✅ eval-suite-author.md
  ✅ evidence-validator.md
  ✅ finding-grader.md
  ✅ frontend-architect.md
  ✅ implement-retry-adviser.md
  ✅ issue-estimator.md
  ✅ issue-judge-t1.md
  ✅ issue-judge-t2.md
  ✅ issue-judge-t3.md
  ✅ issue-worker-t1.md
  ✅ issue-worker-t2.md
  ✅ issue-worker-t3.md
  ✅ learning-guide.md
  ✅ merge-executor.md
  ✅ performance-engineer.md
  ✅ pm-agent.md
  ✅ python-expert.md
  ✅ quality-engineer.md
  ✅ refactoring-expert.md
  ✅ reflect-reviewer.md
  ✅ repo-index.md
  ✅ requirements-analyst.md
  ✅ reuse-auditor.md
  ✅ rf-analyst.md
  ✅ rf-assembler.md
  ✅ rf-qa-qualitative.md
  ✅ rf-qa.md
  ✅ rf-task-builder.md
  ✅ rf-task-executor.md
  ✅ rf-task-researcher.md
  ✅ rf-team-lead.md
  ✅ root-cause-analyst.md
  ✅ security-engineer.md
  ✅ self-review.md
  ✅ socratic-mentor.md
  ✅ system-architect.md
  ✅ technical-writer.md
  ✅ troubleshoot-analyst.md
  ✅ workflow-reviser.md

=== Commands ===
  ✅ adversarial.md
  ✅ agent.md
  ✅ analyze.md
  ✅ auggie-review.md
  ✅ brainstorm.md
  ✅ business-panel.md
  ✅ cleanup-audit.md
  ✅ cleanup.md
  ✅ cli-eval.md
  ✅ closeout.md
  ✅ design.md
  ✅ document.md
  ✅ explain.md
  ✅ git.md
  ✅ graph.md
  ✅ help.md
  ✅ impact.md
  ✅ implement.md
  ✅ init-lite.md
  ✅ issue.md
  ✅ pm.md
  ✅ post-release.md
  ✅ pr-submit.md
  ✅ recommend.md
  ✅ reflect.md
  ✅ release-split.md
  ✅ research.md
  ✅ spec-panel-stoprule.md
  ✅ spec-panel.md
  ✅ swarm-wizard.md
  ✅ sweep.md
  ✅ task.md
  ✅ test.md
  ✅ troubleshoot.md
  ✅ validate-tests.md
  ✅ workflow.md
  ✅ worktrees.md

=== Hooks ===
  ✅ auggie-flag-clear.sh
  ✅ block-bare-python.sh
  ✅ codegraph-session-start.sh
  ✅ estimate-agent-guard.sh
  ✅ freshness-file-changed.sh
  ✅ freshness-post-read.sh
  ✅ freshness-pre-edit.sh
  ✅ freshness-session-start.sh
  ✅ freshness-subagent-start.sh
  ✅ freshness-subagent-stop.sh
  ✅ freshness-user-prompt.sh
  ✅ launch-job-identity.sh
  ✅ launch-level-guard.sh
  ✅ launch-level-pre-push.sh
  ✅ reject-workspace-writes.sh
  ✅ require-orca-worktree-agent.sh
  ✅ run-ledger-record.sh
  ✅ sc-recommend-phase0.sh
  ✅ worker-stop-guard.sh
  ✅ pragmatic-subagent.js

=== Templates ===
  ✅ workflow/05_prd_template.md
  ✅ workflow/03_project_plan_template.md
  ✅ workflow/03_component_authoring_template.md
  ✅ workflow/00_mdtm_template_simple_task.md
  ✅ workflow/01_mdtm_template_generic_task__gfdoc.md
  ✅ workflow/06_architecture_proposal_template.md
  ✅ workflow/02_mdtm_template_complex_task.md
  ✅ workflow/04_feature_brief_template.md
  ✅ workflow/changelog_template.md
  ✅ workflow/01_mdtm_template_generic_task.md
  ✅ workflow/99_mdtm_template_generic_task_old.md
  ✅ documents/prd_template.md
  ✅ documents/operational_guide_template.md
  ✅ documents/GFxAI_Master_Documentation_Template.md
  ✅ documents/tdd_template.md
  ✅ documents/agent_template_analysis.md
  ✅ documents/supplemental-doc-creation-checklist.md
  ✅ documents/agent_template_qa.md
  ✅ documents/skill_template.md
  ✅ documents/roadmap_template.md
  ✅ documents/agent_template_worker.md
  ✅ documents/release-spec-template.md
  ✅ documents/supplemental_doc_template.md
  ✅ documents/technical_reference_template.md
  ✅ documents/readme_template.md
  ✅ modularization-template-review/qa-fix-summary_template.md
  ✅ modularization-template-review/qa-task-research-alignment_report_template.md
  ✅ modularization-template-review/analyst-synthesis-review_report_template.md
  ✅ modularization-template-review/research-notes_template.md
  ✅ modularization-template-review/synthetic-dnsp-finding.contract
  ✅ modularization-template-review/INDEX.md
  ✅ modularization-template-review/qa-task-validation-structure_report_template.md
  ✅ modularization-template-review/qa-cross-source-contradictions_template.md
  ✅ modularization-template-review/track-scope-map_template.md
  ✅ modularization-template-review/claim-evidence-matrix_template.md
  ✅ modularization-template-review/qa-inventory_report_template.md
  ✅ modularization-template-review/analyst-coverage-matrix_template.md
  ✅ modularization-template-review/codebase-research_template.md
  ✅ modularization-template-review/analyst-completeness_report_template.md
  ✅ modularization-template-review/analyst-gap-analysis_template.md
  ✅ modularization-template-review/qa-lens_report_template.md
  ✅ modularization-template-review/qa-consolidated-findings_template.md
  ✅ modularization-template-review/qa-task-validation-b2_report_template.md
  ✅ modularization-template-review/qa-research-gap_report_template.md
  ✅ modularization-template-review/qa-research-evidence_report_template.md
  ✅ modularization-template-review/qa-qualitative-operational_report_template.md
  ✅ modularization-template-review/qa-qualitative-sufficiency_report_template.md
  ✅ modularization-template-review/analyst-cross-validation_report_template.md
  ✅ modularization-template-review/qa-acceptance-methodology-audit_template.md
  ✅ modularization-template-review/pipeline-complete_report_template.md
  ✅ modularization-template-review/qa-source-fidelity_template.md
  ✅ modularization-template-review/qa-research-depth_report_template.md
  ✅ modularization-template-review/web-research_template.md

=== Installer Registration ===
  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js

=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
make-verify-sync-exit=0
== command: awk front-matter check on src/superclaude/commands/spec-panel.md
front-matter src/superclaude/commands/spec-panel.md exit=0
== command: awk front-matter check on plugins/superclaude/commands/spec-panel.md
front-matter plugins/superclaude/commands/spec-panel.md exit=0
== staged paths under .claude/ (expect none)
none
== result: every check passed if the exit lines above are 0 and the pytest summary shows no failure; a failure would need a replay on a clone of the base, which is then listed as PRE-EXISTING below
== outcome: no check failed (exit lines 0, pytest 1714 passed and 1 skipped), so no replay on a clone of the base was needed and no PRE-EXISTING line follows
BASE: ca3435a9bd91feccad28811a70d9d692baa1887e

--- end of .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log ---
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log
deleted file mode 100644
index dc0711d1a..000000000
--- a/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log
+++ /dev/null
@@ -1,88 +0,0 @@
-== main pytest run
-tests/commands/test_graph_command.py ................................... [ 55%]
-.................                                                        [ 56%]
-tests/commands/test_help_command.py ......                               [ 56%]
-tests/commands/test_help_text_fixes.py .................                 [ 57%]
-tests/commands/test_impact_command.py .................................. [ 59%]
-...............................................                          [ 62%]
-tests/commands/test_issue_command.py ................................... [ 64%]
-......................                                                   [ 65%]
-tests/commands/test_pragmatic_plain_english.py .....                     [ 66%]
-tests/commands/test_research_command.py ..                               [ 66%]
-tests/commands/test_routing_plugin_parity.py ......                      [ 66%]
-tests/commands/test_sweep_command.py ................................... [ 68%]
-........................................................................ [ 72%]
-..............                                                           [ 73%]
-tests/commands/test_workflow_command.py .......................          [ 74%]
-tests/commands/test_worktrees_command.py .............                   [ 75%]
-tests/recommend/test_best_model.py ........                              [ 76%]
-tests/recommend/test_cache.py ...............                            [ 77%]
-tests/recommend/test_cli_registration.py ....                            [ 77%]
-tests/recommend/test_dispatch.py ...............                         [ 78%]
-tests/recommend/test_eval_pipeline.py .....                              [ 78%]
-tests/recommend/test_plugin_eval.py ........                             [ 78%]
-tests/recommend/test_routing_refresh.py ................................ [ 80%]
-........................................................................ [ 85%]
-.......................................                                  [ 87%]
-tests/recommend/test_telemetry.py .........                              [ 87%]
-tests/core/test_claude_md_routing_block.py ......                        [ 88%]
-tests/core/test_claude_md_worktree_rule.py .....                         [ 88%]
-tests/core/test_codegraph_guide.py ...............                       [ 89%]
-tests/core/test_default_branch_agreement.py .                            [ 89%]
-tests/core/test_how_we_work_routing_table.py ........................... [ 90%]
-...................................                                      [ 93%]
-tests/core/test_how_we_work_worktree_policy.py ......................... [ 94%]
-........................................................................ [ 98%]
-...........                                                              [ 99%]
-tests/core/test_orca_session_launch_guidance.py .....                    [ 99%]
-tests/core/test_research_config.py ....                                  [ 99%]
-tests/core/test_research_routing_rule.py ...                             [100%]
-
-======================= 1714 passed, 1 skipped in 17.03s =======================
-main-pytest-exit=0
-== make lint
-
-=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
-  ✅ [Check 11]: no contract-constant duplications
-
-=== Checks 5/7: NEEDS DESIGN (skipped) ===
-  ℹ️  Check 5 (inline protocol detection) — pending design
-  ℹ️  Check 7 (activation references correct skill) — pending design
-
-=== Summary ===
-  Errors:   0
-  Warnings: 5
-  ✅ PASS — architecture policy compliant (5 warning(s))
-Running linter...
-uv run ruff check .
-All checks passed!
-make-lint-exit=0
-== make sync-dev
-🔄 Syncing src/superclaude/ → .claude/ for local development...
-✅ Sync complete.
-   Skills:    29 directories
-   Agents:    54 files
-   Commands:  37 files
-   Hooks:     20 files
-   Templates: 52 files
-make-sync-dev-exit=0
-== make verify-sync
-  ✅ modularization-template-review/pipeline-complete_report_template.md
-  ✅ modularization-template-review/qa-source-fidelity_template.md
-  ✅ modularization-template-review/qa-research-depth_report_template.md
-  ✅ modularization-template-review/web-research_template.md
-
-=== Installer Registration ===
-  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
-
-=== Hooks Cross-Consistency ===
-  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
-
-✅ All components in sync.
-make-verify-sync-exit=0
-front-matter src/superclaude/commands/spec-panel.md exit=0
-front-matter plugins/superclaude/commands/spec-panel.md exit=0
-== staged paths under .claude/ (expect none)
-none
-== result: every check passed (main pytest exit 0 with 1714 passed and 1 skipped; make lint, make verify-sync and both front-matter checks exit 0); no failure exists, so no base replay in a clone was needed and no PRE-EXISTING line is written
-BASE: ca3435a9bd91feccad28811a70d9d692baa1887e

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log:1 anchor="save the combined output to `./artifacts/t5-checks.log`" chk=n,n,n,y family=log-excerpt fix="Re-run the same commands and save their full combined output, including the pytest command line and all progress lines, to t5-checks.log, keeping the closing BASE: block" first=start origin=new: the log is a trimmed excerpt, not the combined output (pytest output starts at [ 55%], lint and verify-sync keep only their ends, the pytest command line is not recorded).

Saved-probe re-check hit locations (may be empty): 1:== command: uv run pytest tests/skills/test_spec_panel_diffgate_fold.py tests/skills/test_spec_panel_review_loop.py te
10:tests/skills/test_spec_panel_diffgate_fold.py ................           [  0%]
17:tests/review/test_reflect_cluster_pairs.py ............................. [ 10%]
19:tests/review/test_reflect_consumer_inventory.py ..............           [ 11%]
20:tests/review/test_reflect_stage0a_replay.py .................            [ 12%]
21:tests/review/test_review_card_convert.py ............................... [ 14%]
24:tests/review/test_review_cli.py ..............                           [ 20%]
25:tests/review/test_review_cluster.py .................................... [ 22%]
28:tests/review/test_review_cluster_cmd.py ...............                  [ 27%]
29:tests/review/test_review_default_template.py .........                   [ 28%]
30:tests/review/test_review_findings.py .......................             [ 29%]
31:tests/review/test_review_findings_v2.py ................................ [ 31%]
33:tests/review/test_review_fixcheck.py ................                    [ 35%]
34:tests/review/test_review_ledger.py ........................              [ 37%]
35:tests/review/test_review_manifest.py ................................... [ 39%]
37:tests/review/test_review_panel.py ...................................... [ 41%]
39:tests/review/test_review_panel_exclusion.py ............................ [ 43%]
41:tests/review/test_review_panel_live7.py ...............                  [ 44%]
42:tests/review/test_review_panel_reflect_profile.py .................      [ 45%]
43:tests/review/test_review_reflect_templates.py .....................      [ 46%]
44:tests/review/test_review_rules_text.py .....                             [ 47%]
45:tests/review/test_review_safety_cmd.py ........                          [ 47%]
46:tests/review/test_review_safety_route.py ..........................      [ 49%]
47:tests/review/test_review_telemetry.py ..........                         [ 49%]
48:tests/review/test_review_verify_citations.py ........                    [ 50%]


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
