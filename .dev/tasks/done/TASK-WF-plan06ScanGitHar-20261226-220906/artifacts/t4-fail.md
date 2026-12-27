argv: uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q -p no:cacheprovider -k 'test_skill_ or test_git_prompt or test_quoting' --tb=line
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=24 of=31 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/t4-fail-20261227T000617Z-a6eccc43.log sha256=a6eccc4363e5a7937b29e50038702ed14fb9c8ce5b526bfa7341e6bd7812b9c4 bytes=4803 lines=31 redactions=0
@@ raw 2-19 sha256=0d2d1f0139140b3c7f6a8cd671e9165734b81ca0c5c1374650e59fa267f36239
=================================== FAILURES ===================================
E   AssertionError: assert {'Bash(cat *)...stat *)', ...} == {'Bash(cat *)...h(wc *)', ...}
      
      Extra items in the left set:
      'Bash(git status *)'
      'Bash(git ls-files *)'
      Use -v to get more diff
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:247: AssertionError: assert {'Bash(cat *)...stat *)', ...} == {'Bash(cat *)...h(wc *)', ...}
E   assert ["- git -c co...sh list', ...] == ["- '<SCRIPTS...show-current"]
      
      At index 0 diff: "- git -c core.fsmonitor=false -C '<PROJECT_PATH>' config --name-only --get-regexp '^filter\\..*\\.(clean|process)$'" != "- '<SCRIPTS_DIR>/guarded_git.sh' '<PROJECT_PATH>' status --short"
      Left contains one more item: '- git -C <PROJECT_PATH> branch --show-current'
      Use -v to get more diff
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2179: assert ["- git -c co...sh list', ...] == ["- '<SCRIPTS...show-current"]
E   assert 'Run the first command alone. If any command prints a line that starts with `guarded_git.sh: not checked:`, run no oth...followed by the reason that line gives; for a filter that is "git state not checked: a git filter program may be set".' in 'You are inspecting git state for project <PROJECT_PATH>. The user just survived a crash and unstaged changes likely r...single-feature" (concentrated in one subtree)\n\nBe brief. Tables and paths, not prose. Do NOT run any write commands.'
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2189: assert 'Run the first command alone. If any command prints a line that starts with `guarded_git.sh: not checked:`, run no oth...followed by the reason that line gives; for a filter that is "git state not checked: a git filter program may be set".' in 'You are inspecting git state for project <PROJECT_PATH>. The user just survived a crash and unstaged changes likely r...single-feature" (concentrated in one subtree)\n\nBe brief. Tables and paths, not prose. Do NOT run any write commands.'
E   assert ("Never repeat or propose git's `safe.directory` advice, whether it comes from the scan or an investigator; list the project under 'What I could not determine'. " + 'The scan and the git-state investigator ask git only through `~/.claude/skills/sc-crash-recovery/scripts/guarded_git....there. Give the git-state investigator, as `<SCRIPTS_DIR>`, the absolute path of the folder you started the scan from.') in "---\nname: sc-crash-recovery\ndescription: Post-crash work-state recovery. Fans parallel subagents across pipeline ar...t make judgment calls about whether to abandon vs. resume work — that's the user's call, informed by your diagnosis.\n"
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2202: assert ("Never repeat or propose git's `safe.directory` advice, whether it comes from the scan or an investigator; list the project under 'What I could not determine'. " + 'The scan and the git-state investigator ask git only through `~/.claude/skills/sc-crash-recovery/scripts/guarded_git....there. Give the git-state investigator, as `<SCRIPTS_DIR>`, the absolute path of the folder you started the scan from.') in "---\nname: sc-crash-recovery\ndescription: Post-crash work-state recovery. Fans parallel subagents across pipeline ar...t make judgment calls about whether to abandon vs. resume work — that's the user's call, informed by your diagnosis.\n"
@@ raw 26-31 sha256=5016f6961467f1f155b6815eadc3c0e17142ff02325e6714309215d674e5ce1c
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_skill_pre_approves_only_these_tools
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_git_prompt_runs_git_only_through_the_guarded_call
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_git_prompt_stops_after_a_not_checked_line
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_skill_says_git_runs_only_through_the_guarded_call
4 failed, 6 passed, 175 deselected, 1 warning in 1.47s

## After the prompt changed and before the table entry was removed

argv: uv run pytest tests/skills/test_worker_contract.py -q -p no:cacheprovider -k classification --tb=short
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=20 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/t4-fail-table-20261227T000644Z-b4878415.log sha256=b4878415ac0b3beacc21186c235f32a69511c48c39ded2a3c160b3cc8df264bb bytes=1770 lines=20 redactions=0
@@ raw 5-11 sha256=530bd2d7bd3b6eb8750534c4a19a9de7ce6f24e79e705a0be4cd762d2c08492a
=================================== FAILURES ===================================
________________ test_classification_table_has_no_stale_entries ________________
tests/skills/test_worker_contract.py:5349: in test_classification_table_has_no_stale_entries
    assert not stale, "classified lines no longer present:\n" + "\n".join(
E   AssertionError: classified lines no longer present:
E     src/superclaude/skills/sc-crash-recovery/refs/investigators.md [git stash] - git -C <PROJECT_PATH> stash list
E   assert not [('src/superclaude/skills/sc-crash-recovery/refs/investigators.md', 'git stash', '- git -C <PROJECT_PATH> stash list')]
@@ raw 18-20 sha256=51c6777d428a86073dbcf1f06c3d1d0dadb3e2f66108fd9f00a749800e0366cb
=========================== short test summary info ============================
FAILED tests/skills/test_worker_contract.py::test_classification_table_has_no_stale_entries
1 failed, 281 passed, 1458 deselected, 1 warning in 1.48s
