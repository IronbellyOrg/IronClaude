start=9c3e3383a5e8d799d6e12bf16a94f9cdeeb4ac3c
Review one task for spec compliance.

Task brief: ## Task 4: Register the command and skill together

Depends on: Task 3

Add the command and skill to G06 in src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md and docs/testing/release/G06-pr-git-closeout.md per issue 1472 Test plan.

Acceptance criteria:
- Both names occur once in coverage with matching paths and step headings. Checks are safe without a live release or pin dispatch. No tests of wording or resume table.
- Run uv run pytest tests/skills/test_release_testing_coverage.py, uv run pytest, make lint, make sync-dev and make verify-sync in order. Record failures, distinguish unrelated failures and stop on a broken wording pin. Confirm only the nine named product files and managed package are for submission, no generated development copies.
AC ids in order: T4.AC1, T4.AC2
Global constraints: ## Constraints
- Issue 1472 and its correction of 19 Dec govern. Use plain English without long dashes. Keep Tier 0 inherited. No real release, pin dispatch or merge during development. Only the requested fork pull request after implementation, with reuse and separate code and test line counts.
- Follow the size and shape of release, closeout, workflow and implement, not iteration planning or ClickUp. No new script, state file, design rules, stage edits, copied checks, new tests, template activation stop or fast path. Leave live behavior to rehearsal #1476. Keep all four standalone commands including post-release.
Start sha: 9c3e3383a5e8d799d6e12bf16a94f9cdeeb4ac3c
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-032546/artifacts/t4-checks.log b/.dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-032546/artifacts/t4-checks.log
new file mode 100644
index 000000000..92a389e01
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-032546/artifacts/t4-checks.log
@@ -0,0 +1,46 @@
+uv run pytest tests/skills/test_release_testing_coverage.py
+============================== 28 passed in 3.75s ==============================
+uv run pytest
+= 23 failed, 42833 passed, 115 skipped, 8 xfailed, 9 warnings, 11 errors in 2840.59s (0:47:20) =
+make lint
+All checks passed!
+make sync-dev
+Output styles: 2 files
+make verify-sync
+✅ All components in sync.
+Rerun of all 34 failures/errors after sync and command registration
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755
+FAILED tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755
+FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+FAILED tests/skills/test_release_testing_build_template.py::test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n
+FAILED tests/skills/test_worker_contract.py::test_every_write_verb_hit_is_classified
+======================== 7 failed, 27 passed in 32.61s =========================
+Six remaining unrelated failures on a separate export of HEAD 7fc034aec with the same 0700 script modes and local environment
+FAILED ../../../../../../tmp/release-test-base.Yx3w4haR/tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED ../../../../../../tmp/release-test-base.Yx3w4haR/tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED ../../../../../../tmp/release-test-base.Yx3w4haR/tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755
+FAILED ../../../../../../tmp/release-test-base.Yx3w4haR/tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755
+FAILED ../../../../../../tmp/release-test-base.Yx3w4haR/tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+FAILED ../../../../../../tmp/release-test-base.Yx3w4haR/tests/skills/test_release_testing_build_template.py::test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n
+============================== 6 failed in 2.66s ===============================
+Final affected tests including all of test_worker_contract.py, test_routing_refresh.py and test_release_testing_coverage.py
+============================ 1943 passed in 11.99s =============================
+make lint
+All checks passed!
+make verify-sync
+✅ All components in sync.
+Environment: two missing ruff imports, three 0700 vs 0755 assertions and one ignored temporary settings fixture. No unrelated files changed.
+Coordinator approved two registration-only additions to the nine product files: one post-refresh command and four worker classifications. No change to assertions or the frozen research. Staged paths outside .dev/tasks:
+2	2	docs/developer-guide/release-procedure.md
+27	2	docs/testing/release/G06-pr-git-closeout.md
+9	0	docs/user-guide/commands.md
+1	0	plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+26	0	src/superclaude/commands/release-pipeline.md
+1	0	src/superclaude/core/HOW-WE-WORK.md
+71	0	src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md
+22	0	src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md
+1	1	src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
+1	1	tests/recommend/test_routing_refresh.py
+20	0	tests/skills/test_worker_contract.py
diff --git a/docs/testing/release/G06-pr-git-closeout.md b/docs/testing/release/G06-pr-git-closeout.md
index af3d7889d..4d3fb1e27 100644
--- a/docs/testing/release/G06-pr-git-closeout.md
+++ b/docs/testing/release/G06-pr-git-closeout.md
@@ -1,8 +1,8 @@
 # PR, git, worktrees, closeout, post-release
 
-covers: cmd:pr-submit, cmd:git, cmd:worktrees, cmd:closeout, cmd:release-prep, cmd:release, cmd:post-release, skill:sc-pr-submit-protocol, skill:sc-git-protocol, skill:sc-closeout-protocol, skill:sc-release-prep-protocol, skill:sc-release-protocol, skill:sc-post-release-protocol
+covers: cmd:pr-submit, cmd:git, cmd:worktrees, cmd:closeout, cmd:release-prep, cmd:release-pipeline, cmd:release, cmd:post-release, skill:sc-pr-submit-protocol, skill:sc-git-protocol, skill:sc-closeout-protocol, skill:sc-release-prep-protocol, skill:sc-release-pipeline-protocol, skill:sc-release-protocol, skill:sc-post-release-protocol
 
-This file holds the checks of `/sc:pr-submit`, `/sc:git`, `/sc:worktrees`, `/sc:closeout`, `/sc:release-prep`, `/sc:post-release` and their five skills. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed. Push, merge, tag and release nothing, and write to no repository but a scratch one: every call below either stops before it reaches GitHub or is a person's step.
+This file checks the commands and skills listed above. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed. Push, merge, tag and release nothing, and write to no repository but a scratch one: every call below either stops before it reaches GitHub or is a person's step.
 
 Covered by C1 (the CI `Tests` run on this commit, not rerun here): `tests/pr_submit/`, `tests/vcs/`, `tests/merged_pr_log/`, `tests/worktree_cleanup/`, `tests/skills/test_git_protocol.py`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_post_release_base_branch.py`, `tests/release_prep/`, `tests/skills/test_release_prep_protocol.py`, `tests/commands/test_release_prep_command.py`, `tests/commands/test_git_command.py`, `tests/commands/test_worktrees_command.py`, `tests/commands/test_closeout_command.py`.
 
@@ -153,6 +153,19 @@ test -x ~/.claude/skills/sc-release-protocol/scripts/release.sh; echo "exit=$?"
 
 **Result:** (the runner fills this in)
 
+#### skill: sc-release-pipeline-protocol
+
+**Do:**
+
+```bash
+test -s ~/.claude/skills/sc-release-pipeline-protocol/SKILL.md; echo "exit=$?"
+test -s ~/.claude/skills/sc-release-pipeline-protocol/templates/result.md; echo "exit=$?"
+```
+
+**Expected result:** `exit=0` twice.
+
+**Result:** (the runner fills this in)
+
 ### Tier B - none
 
 There is no Tier B entry in this group: its tests run in CI (covered by C1), and the one run that needs a real pull request is a person's step in Tier C.
@@ -243,6 +256,18 @@ The command would otherwise run the cleanup script of the current checkout, whic
 
 **Result:** (the runner fills this in)
 
+#### cmd: release-pipeline
+
+**Do:** in the scratch session, include the invalid argument. Never run the bare command here: it starts a release.
+
+```text
+/sc:release-pipeline invalid
+```
+
+**Expected result:** The command rejects the argument before activation. No checkout, GitHub write or workflow starts. `git status` stays clean.
+
+**Result:** (the runner fills this in)
+
 #### cmd: release
 
 **Do:** in the live session, type the bare command (no version):
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
index 647da27f9..250b23f9e 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
@@ -7,7 +7,7 @@
 | G03 | Review and reflect | cmd:reflect, cmd:auggie-review, skill:sc-reflect-protocol, skill:sc-auggie-review-protocol, skill:sc-bare-review, agent:reflect-reviewer, agent:auggie-reviewer, agent:reuse-auditor, cli:reflect, cli:review | docs/testing/release/G03-review-reflect.md | src/*/commands/reflect.md, src/*/commands/auggie-review.md, src/*/skills/sc-reflect-protocol/**, src/*/skills/sc-auggie-review-protocol/**, src/*/skills/sc-bare-review/**, src/*/agents/reflect-reviewer.md, src/*/agents/auggie-reviewer.md, src/*/agents/reuse-auditor.md, src/*/cli/reflect/**, src/*/cli/review/** | no | Medium |
 | G04 | Troubleshoot and analyze | cmd:troubleshoot, cmd:analyze, skill:sc-troubleshoot-protocol, agent:troubleshoot-analyst, agent:confidence-calibrator, agent:evidence-validator, agent:root-cause-analyst | docs/testing/release/G04-troubleshoot-analyze.md | src/*/commands/troubleshoot.md, src/*/commands/analyze.md, src/*/skills/sc-troubleshoot-protocol/**, src/*/agents/troubleshoot-analyst.md, src/*/agents/confidence-calibrator.md, src/*/agents/evidence-validator.md, src/*/agents/root-cause-analyst.md | no | Medium |
 | G05 | Ideation, adversarial and panels | cmd:brainstorm, cmd:adversarial, cmd:design, cmd:release-split, cmd:spec-panel, cmd:spec-panel-stoprule, cmd:business-panel, skill:sc-brainstorm-protocol, skill:sc-adversarial-protocol, skill:sc-release-split-protocol, skill:sc-spec-panel-stoprule-protocol, agent:debate-orchestrator, agent:merge-executor, agent:finding-grader | docs/testing/release/G05-ideation-panels.md | src/*/commands/brainstorm.md, src/*/commands/adversarial.md, src/*/commands/design.md, src/*/commands/release-split.md, src/*/commands/spec-panel.md, src/*/commands/spec-panel-stoprule.md, src/*/commands/business-panel.md, src/*/skills/sc-brainstorm-protocol/**, src/*/skills/sc-adversarial-protocol/**, src/*/skills/sc-release-split-protocol/**, src/*/skills/sc-spec-panel-stoprule-protocol/**, src/*/agents/debate-orchestrator.md, src/*/agents/merge-executor.md, src/*/agents/finding-grader.md, src/*/core/BUSINESS_PANEL_EXAMPLES.md, src/*/core/BUSINESS_SYMBOLS.md, src/*/modes/MODE_Brainstorming.md, src/*/modes/MODE_Business_Panel.md | no | Simple |
-| G06 | PR, git, worktrees, closeout, release prep, post-release | cmd:pr-submit, cmd:git, cmd:worktrees, cmd:closeout, cmd:release-prep, cmd:release, cmd:post-release, skill:sc-pr-submit-protocol, skill:sc-git-protocol, skill:sc-closeout-protocol, skill:sc-release-prep-protocol, skill:sc-release-protocol, skill:sc-post-release-protocol | docs/testing/release/G06-pr-git-closeout.md | src/*/commands/pr-submit.md, src/*/commands/git.md, src/*/commands/worktrees.md, src/*/commands/closeout.md, src/*/commands/release-prep.md, src/*/commands/release.md, src/*/commands/post-release.md, src/*/skills/sc-pr-submit-protocol/**, src/*/skills/sc-git-protocol/**, src/*/skills/sc-closeout-protocol/**, src/*/skills/sc-release-prep-protocol/**, src/*/skills/sc-release-protocol/**, src/*/skills/sc-post-release-protocol/**, scripts/release_prep.py | no | Simple |
+| G06 | PR, git, worktrees, closeout, release prep, release pipeline, post-release | cmd:pr-submit, cmd:git, cmd:worktrees, cmd:closeout, cmd:release-prep, cmd:release-pipeline, cmd:release, cmd:post-release, skill:sc-pr-submit-protocol, skill:sc-git-protocol, skill:sc-closeout-protocol, skill:sc-release-prep-protocol, skill:sc-release-pipeline-protocol, skill:sc-release-protocol, skill:sc-post-release-protocol | docs/testing/release/G06-pr-git-closeout.md | src/*/commands/pr-submit.md, src/*/commands/git.md, src/*/commands/worktrees.md, src/*/commands/closeout.md, src/*/commands/release-prep.md, src/*/commands/release-pipeline.md, src/*/commands/release.md, src/*/commands/post-release.md, src/*/skills/sc-pr-submit-protocol/**, src/*/skills/sc-git-protocol/**, src/*/skills/sc-closeout-protocol/**, src/*/skills/sc-release-prep-protocol/**, src/*/skills/sc-release-pipeline-protocol/**, src/*/skills/sc-release-protocol/**, src/*/skills/sc-post-release-protocol/**, scripts/release_prep.py | no | Simple |
 | G07 | Issue pipeline | cmd:issue, cmd:iteration-plan, cmd:iteration-clickup, skill:sc-issue-protocol, skill:sc-iteration-plan-protocol, skill:sc-iteration-clickup-protocol, agent:iterplan-worker, agent:issue-estimator, agent:issue-judge-t2, agent:issue-worker-t1, agent:issue-worker-t2, agent:issue-worker-t3, cli:issue-pipeline, cli:issue-watch, cli:estimate | docs/testing/release/G07-issue-pipeline.md | src/*/commands/issue.md, src/*/commands/iteration-plan.md, src/*/commands/iteration-clickup.md, src/*/skills/sc-issue-protocol/**, src/*/skills/sc-iteration-plan-protocol/**, src/*/skills/sc-iteration-clickup-protocol/**, src/*/agents/iterplan-worker.md, src/*/agents/issue-estimator.md, src/*/agents/issue-judge-t2.md, src/*/agents/issue-worker-t1.md, src/*/agents/issue-worker-t2.md, src/*/agents/issue-worker-t3.md, src/*/cli/issue_pipeline/**, src/*/cli/issue_watch/**, src/*/cli/estimate/**, src/*/core/ISSUE-BACKLOG.md, src/*/core/ISSUE-FULL.md, src/*/core/ISSUE-HANDOFF.md, src/*/core/ISSUE-STANDARD.md, src/*/core/ISSUE-TIERS.md | no | Medium |
 | G08 | Coordination and observability | cmd:coordinator, cmd:sweep, cmd:pm, cmd:agent, skill:sc-coordinator-protocol, skill:sc-sweep-protocol, skill:sc-pm-protocol, skill:sc-crash-recovery, agent:pm-agent, cli:sweep, cli:asks, cli:coordinator-standing, cli:contract, cli:observe, cli:engine | docs/testing/release/G08-coordination.md | src/*/commands/coordinator.md, src/*/commands/sweep.md, src/*/commands/pm.md, src/*/commands/agent.md, src/*/skills/sc-coordinator-protocol/**, src/*/skills/sc-sweep-protocol/**, src/*/skills/sc-pm-protocol/**, src/*/skills/sc-crash-recovery/**, src/*/agents/pm-agent.md, src/*/cli/sweep/**, src/*/cli/asks/**, src/*/cli/coord_standing/**, src/*/cli/contract.py, src/*/cli/observe/**, src/*/cli/engine/**, src/*/core/WORKER-CONTRACT.md | no | Medium |
 | G09 | Swarm | cmd:swarm-wizard, skill:sc-swarm-wizard-protocol, cli:swarm | docs/testing/release/G09-swarm.md | src/*/commands/swarm-wizard.md, src/*/skills/sc-swarm-wizard-protocol/**, src/*/cli/swarm/** | no | Medium |
diff --git a/tests/recommend/test_routing_refresh.py b/tests/recommend/test_routing_refresh.py
index 98aa9bbd7..d9d8eddd7 100644
--- a/tests/recommend/test_routing_refresh.py
+++ b/tests/recommend/test_routing_refresh.py
@@ -36,7 +36,7 @@ _PACKAGE = "TASK-RESEARCH-recommend-refresh-20261024-044336"
 # /sc:handoff, and the iteration planning and ClickUp skills add /sc:iteration-plan and
 # /sc:iteration-clickup. The package is frozen, so the shipped set is compared minus
 # these additions.
-_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "graph", "handoff", "impact", "issue", "iteration-clickup", "iteration-plan", "release", "release-prep", "release-testing", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
+_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "graph", "handoff", "impact", "issue", "iteration-clickup", "iteration-plan", "release", "release-pipeline", "release-prep", "release-testing", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
 # Commands removed after the frozen package was written: /sc:spawn (replaced by
 # Orca), build, save, load, improve, cli-portify, index, index-repo and
 # review-translation (moved to the snapshot fork) went in 6.0.0, as did the roadmap,
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index c2a24a0c4..6f4020474 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -5072,6 +5072,26 @@ WRITE_VERB_CLASSIFICATION = {
         "gh api",
         'refuse gh_failed "gh api repos/$R/issues/$1/comments failed: $(clip "$(head -n 1 "$WORK/gh.err")")"',
     ): ("read-only", _RT_MESSAGE),
+    (
+        "src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md",
+        "git worktree add",
+        """For fresh prep run `folder=$(mktemp -d "${TMPDIR:-/tmp}/sc-release-prep.XXXXXXXX") && git worktree add -b "release-prep-$(date -u +%Y%m%d)" "$folder" "origin/<development>"` with the configured branch. Never reset an existing branch. Use the actual absolute folder for subsequent calls. Both on creation and on resume, change into that checkout and verify the root and branch before running `uv run --no-project python scripts/release_prep.py propose` without a version. On `PROPOSED` or `PREP_IN_PROGRESS` take `version=` and any printed reason, then invoke `PREP_STAGE` there. Preserve prep's own refusal words and stop. Return to the original root before waiting or leaving prep.""",
+    ): ("never-worker", "Only a person's release pipeline creates a prep checkout."),
+    (
+        "src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md",
+        "git worktree remove",
+        "On merge (including `PREP_PR_MERGED` or a resumed merged request), confirm the same request merged into the development branch. Remove only its own matching temporary checkout from outside it, only when `git status --porcelain` there is empty, using `git worktree remove` without force. Leave any other or dirty checkout intact and name it. Continue to testing.",
+    ): ("never-worker", "Only a personal session removes the clean prep checkout."),
+    (
+        "src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md",
+        "gh pr",
+        "1. Find `auto/ironclaude-bump-<first seven characters of the SHA>` with `gh pr list --repo IronbellyOrg/Coder --head <branch> --base main --state all --json number,url,state,isCrossRepository,body,isDraft`. Require a same-repository head and the full SHA in the workflow's `New pin:` line. Prefer merged, then open. Read `ARG IRONCLAUDE_GIT_SHA=` from `templates/VSCode-AIDev02/Dockerfile.coder` on Coder main. An exact full SHA match is settled even if an old request closed. Otherwise stop on conflicting identity or a merged request with a different pin. Take open and closed-only matches to step 2 as prior attempts.",
+    ): ("read-only", "List Coder pin requests and check the current pin."),
+    (
+        "src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md",
+        "gh pr",
+        "4. Name the open request and tell the person to handle any draft or held checks and merge it. Wait in the background with `gh pr view <n> --repo IronbellyOrg/Coder --json state` every 30 seconds. `OPEN` waits, including approved requests. `CLOSED`, missing or lasting read failure stops naming the request and the run link from step 2. Only `MERGED` followed by the matching pin check finishes. Make no other Coder write.",
+    ): ("read-only", "Read the Coder request state until a person merges."),
     # /sc:release (issues 1269 and 1469): the script's reads and its writer functions (the one
     # pinned merge, the tag push, the temporary checkout); the skill types none of them.
     (
Codegraph context
codegraph: index_state=fresh access=mcp checked_at=2026-12-20T03:29:14Z
worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1472 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1472
call codegraph only when index_state: fresh, never to widen scope
Grep/Read floor for Markdown. Dependents: release catalogue, command and guide parity checks.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
