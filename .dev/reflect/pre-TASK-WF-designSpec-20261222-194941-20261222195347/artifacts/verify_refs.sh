#!/usr/bin/env bash
# Read-only grounding checks for the plan's cited files and lines (UC-1, Wave 1A floor: Read/Grep/sed).
cd /home/coder/workspaces/worktrees/IronClaude/issue-1591 || exit 1
S=src/superclaude
show() { # file start end
  echo "--- $1:$2-$3"; if [ -f "$1" ]; then sed -n "${2},${3}p" "$1" | cut -c1-170; else echo "MISSING FILE $1"; fi
}
exists() { for f in "$@"; do if [ -e "$f" ]; then echo "ok      $f"; else echo "MISSING $f"; fi; done; }
echo "=== file existence"
exists scripts/worktree_cleanup.py scripts/ci_selection.py scripts/precommit_block_claude_mirrors.sh pyproject.toml Makefile .gitignore .pre-commit-config.yaml .github/workflows/test.yml \
  tests/ci_support/test_serial_guard.py tests/ci_support/test_selection_trials.py tests/worktree_cleanup/test_save_limit.py tests/vcs/test_stage_plan.py tests/vcs/conftest.py \
  tests/commands/test_workflow_command.py tests/skills/test_workflow_launch_context.py tests/skills/test_workflow_remediation.py \
  tests/skills/test_task_workspace_lifecycle.py tests/skills/test_implement_commit_rules.py tests/skills/test_workflow_archive.py \
  tests/skills/test_implement_saved_prompt_rule.py tests/skills/test_implement_retry_revert.py \
  $S/skills/sc-git-protocol/scripts/vcs_plan.py $S/skills/sc-git-protocol/scripts/vcs_rules.py $S/skills/sc-git-protocol/scripts/vcs.py $S/skills/sc-git-protocol/refs/commit.md $S/skills/sc-git-protocol/SKILL.md \
  $S/skills/sc-implement-protocol/SKILL.md $S/skills/sc-implement-protocol/refs/{commit-step,retry,qa,managed-workspace,ledger}.md \
  $S/skills/sc-workflow-protocol/refs/{00_mdtm_template_simple_task,quality-gates}.md \
  $S/skills/sc-pr-submit-protocol/SKILL.md $S/skills/sc-reflect-protocol/SKILL.md $S/skills/sc-troubleshoot-protocol/SKILL.md $S/skills/sc-troubleshoot-protocol/refs/hypothesis-card-template.md \
  $S/skills/sc-auggie-review-protocol/SKILL.md $S/skills/sc-post-release-protocol/SKILL.md \
  $S/skills/sc-adversarial-protocol/SKILL.md $S/skills/sc-brainstorm-protocol/SKILL.md $S/skills/sc-cli-eval-protocol/SKILL.md \
  $S/cli/swarm/logging_.py $S/cli/swarm/config.py $S/skills/sc-issue-protocol/scripts/orca_worktree.py $S/core/WORKER-CONTRACT.md $S/skills/sc-pr-submit-protocol/refs/conflict-intent.md $S/cli/eval/artifact_layout.py
echo "=== plugin mirrors tracked"
for p in skills/sc-git-protocol/scripts/vcs_plan.py skills/sc-git-protocol/scripts/vcs_rules.py skills/sc-git-protocol/refs/commit.md skills/sc-git-protocol/SKILL.md \
  skills/sc-implement-protocol/SKILL.md skills/sc-implement-protocol/refs/commit-step.md skills/sc-implement-protocol/refs/retry.md skills/sc-implement-protocol/refs/qa.md \
  skills/sc-implement-protocol/refs/managed-workspace.md skills/sc-implement-protocol/refs/ledger.md skills/sc-workflow-protocol/refs/quality-gates.md \
  skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md skills/sc-pr-submit-protocol/SKILL.md skills/sc-reflect-protocol/SKILL.md skills/sc-troubleshoot-protocol/SKILL.md \
  skills/sc-troubleshoot-protocol/refs/hypothesis-card-template.md skills/sc-auggie-review-protocol/SKILL.md skills/sc-post-release-protocol/SKILL.md; do
  if git ls-files --error-unmatch "plugins/superclaude/$p" >/dev/null 2>&1; then echo "tracked $p"; else echo "NOT-TRACKED-IN-PLUGINS $p"; fi
done
echo "=== cited lines"
show pyproject.toml 105 112
show scripts/ci_selection.py 1137 1142
show tests/ci_support/test_serial_guard.py 28 34
show Makefile 23 27
show .gitignore 83 94
show .pre-commit-config.yaml 138 148
show $S/skills/sc-git-protocol/scripts/vcs_plan.py 1303 1327
show $S/skills/sc-git-protocol/scripts/vcs_plan.py 1852 1858
show $S/skills/sc-git-protocol/scripts/vcs_plan.py 2347 2352
show scripts/worktree_cleanup.py 75 80
show scripts/worktree_cleanup.py 2964 2992
show scripts/worktree_cleanup.py 4318 4326
show scripts/worktree_cleanup.py 2615 2636
show $S/skills/sc-implement-protocol/refs/commit-step.md 143 153
show $S/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md 18 30
show $S/skills/sc-workflow-protocol/refs/quality-gates.md 16 23
show $S/skills/sc-implement-protocol/refs/managed-workspace.md 31 38
show $S/skills/sc-implement-protocol/refs/ledger.md 257 261
show $S/skills/sc-implement-protocol/SKILL.md 138 158
show $S/skills/sc-implement-protocol/refs/retry.md 24 28
show $S/skills/sc-implement-protocol/refs/retry.md 56 75
show $S/skills/sc-pr-submit-protocol/SKILL.md 326 330
show $S/skills/sc-reflect-protocol/SKILL.md 579 585
show $S/skills/sc-troubleshoot-protocol/SKILL.md 208 212
show $S/skills/sc-auggie-review-protocol/SKILL.md 178 182
show $S/skills/sc-post-release-protocol/SKILL.md 251 255
echo "=== qa.md saved prompt lines"
grep -n 'start sha\|superseded\|prompt-' $S/skills/sc-implement-protocol/refs/qa.md | cut -c1-170 | head -20
echo "=== main.py registrations tail"
sed -n 620,630p $S/cli/main.py | cut -c1-150
echo "=== existing tests mentioning old wording"
grep -rln 'evidence=' tests/skills 2>/dev/null | head
echo "=== retry names in tests"
grep -rn 'extras-' tests | cut -c1-140 | head -5
echo "=== test ids named in Task 8"
grep -n 'def test_the_real_collection_returns_one_id_per_line' tests/ci_support/test_selection_trials.py
grep -n 'def test_collection_succeeds_without_the_worker_variable_and_lists_every_test' tests/ci_support/test_serial_guard.py
echo "=== test.yml jobs and triggers"
sed -n 1,12p .github/workflows/test.yml; grep -n '^  [a-z-]*:$' .github/workflows/test.yml | head -20
echo "=== consumers of per-test lines (grep PASSED|-v) in scripts/Makefile/.github"
grep -rn 'PASSED\|--verbose\| -v ' scripts Makefile .github 2>/dev/null | grep -v '^scripts/.*\.pyc' | cut -c1-150 | head -25
