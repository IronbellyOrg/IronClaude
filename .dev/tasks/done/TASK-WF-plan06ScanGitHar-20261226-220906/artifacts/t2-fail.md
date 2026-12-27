argv: uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q -p no:cacheprovider -k guarded_call
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=847 of=855 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/t2-fail-20261226T232527Z-6542b779.log sha256=6542b779fb9a793430d7e00911cde87d5f56ec754a8ce6c0108f98d4afe17249 bytes=90006 lines=855 redactions=0
@@ raw 3-744 sha256=e35425b1d4bc02fc8724572d60202e298017761fe02323e7fe7d8d13f4a0c628
=================================== FAILURES ===================================
___________________ test_guarded_call_answers_like_plain_git ___________________
tests/unit/test_crash_recovery_bootstrap.py:1163: in test_guarded_call_answers_like_plain_git
    _assert_ten_lines_answer_like_plain_git(tmp_path, folder)
tests/unit/test_crash_recovery_bootstrap.py:1129: in _assert_ten_lines_answer_like_plain_git
    assert guarded.returncode == 0, (folder, words, guarded.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_answers_like0/project'), ['status', '--porcelain', '--'...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 0
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_finds_the_repository_as_git_does[below-a-ceiling] ______
tests/unit/test_crash_recovery_bootstrap.py:1235: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout, asked.stderr) == (0, "false\n", "")
E   AssertionError: assert (127, '', 'ba... directory\n') == (0, 'false\n', '')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_____ test_guarded_call_finds_the_repository_as_git_does[bare-repository] ______
tests/unit/test_crash_recovery_bootstrap.py:1235: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout, asked.stderr) == (0, "false\n", "")
E   AssertionError: assert (127, '', 'ba... directory\n') == (0, 'false\n', '')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
__ test_guarded_call_finds_the_repository_as_git_does[inside-the-git-folder] ___
tests/unit/test_crash_recovery_bootstrap.py:1235: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout, asked.stderr) == (0, "false\n", "")
E   AssertionError: assert (127, '', 'ba... directory\n') == (0, 'false\n', '')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_ test_guarded_call_finds_the_repository_as_git_does[bare-repository-nested-in-a-work-tree] _
tests/unit/test_crash_recovery_bootstrap.py:1235: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout, asked.stderr) == (0, "false\n", "")
E   AssertionError: assert (127, '', 'ba... directory\n') == (0, 'false\n', '')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_ test_guarded_call_finds_the_repository_as_git_does[inside-the-git-folder-of-a-linked-worktree] _
tests/unit/test_crash_recovery_bootstrap.py:1235: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout, asked.stderr) == (0, "false\n", "")
E   AssertionError: assert (127, '', 'ba... directory\n') == (0, 'false\n', '')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_ test_guarded_call_finds_the_repository_as_git_does[below-a-ceiling-written-through-a-link] _
tests/unit/test_crash_recovery_bootstrap.py:1235: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout, asked.stderr) == (0, "false\n", "")
E   AssertionError: assert (127, '', 'ba... directory\n') == (0, 'false\n', '')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_____ test_guarded_call_finds_the_repository_as_git_does[empty-git-folder] _____
tests/unit/test_crash_recovery_bootstrap.py:1250: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout) == (0, "true\n"), asked.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert (127, '') == (0, 'true\n')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_ test_guarded_call_finds_the_repository_as_git_does[git-folder-with-only-a-head] _
tests/unit/test_crash_recovery_bootstrap.py:1250: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout) == (0, "true\n"), asked.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert (127, '') == (0, 'true\n')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_ test_guarded_call_finds_the_repository_as_git_does[git-folder-with-an-empty-head] _
tests/unit/test_crash_recovery_bootstrap.py:1250: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout) == (0, "true\n"), asked.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert (127, '') == (0, 'true\n')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_ test_guarded_call_finds_the_repository_as_git_does[git-folder-with-a-garbage-head] _
tests/unit/test_crash_recovery_bootstrap.py:1250: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout) == (0, "true\n"), asked.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert (127, '') == (0, 'true\n')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_ test_guarded_call_finds_the_repository_as_git_does[folder-with-only-a-link-named-head] _
tests/unit/test_crash_recovery_bootstrap.py:1266: in test_guarded_call_finds_the_repository_as_git_does
    assert (guarded.returncode, guarded.stdout) == (0, plain.stdout), guarded.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert (127, '') == (0, '?? sub/plain/\n')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_ test_guarded_call_finds_the_repository_as_git_does[folder-with-only-a-commondir-file] _
tests/unit/test_crash_recovery_bootstrap.py:1266: in test_guarded_call_finds_the_repository_as_git_does
    assert (guarded.returncode, guarded.stdout) == (0, plain.stdout), guarded.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert (127, '') == (0, '?? sub/plain/\n')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
_ test_guarded_call_finds_the_repository_as_git_does[top-folder-on-another-device] _
tests/unit/test_crash_recovery_bootstrap.py:1278: in test_guarded_call_finds_the_repository_as_git_does
    assert (asked.returncode, asked.stdout) == (0, "false\n"), asked.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert (127, '') == (0, 'false\n')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
___ test_guarded_call_finds_the_repository_as_git_does[relative-gitdir-path] ___
tests/unit/test_crash_recovery_bootstrap.py:1285: in test_guarded_call_finds_the_repository_as_git_does
    _assert_ten_lines_answer_like_plain_git(tmp_path, folder)
tests/unit/test_crash_recovery_bootstrap.py:1129: in _assert_ten_lines_answer_like_plain_git
    assert guarded.returncode == 0, (folder, words, guarded.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_finds_the_re13/project'), ['status', '--porcelain', '--...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 0
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_finds_the_repository_as_git_does[relative-commondir-path] __
tests/unit/test_crash_recovery_bootstrap.py:1292: in test_guarded_call_finds_the_repository_as_git_does
    _assert_ten_lines_answer_like_plain_git(tmp_path, copy)
tests/unit/test_crash_recovery_bootstrap.py:1129: in _assert_ten_lines_answer_like_plain_git
    assert guarded.returncode == 0, (folder, words, guarded.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_finds_the_re14/copy'), ['status', '--porcelain', '--', ...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 0
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_________ test_guarded_call_refuses_other_questions_and_words[commit] __________
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
__________ test_guarded_call_refuses_other_questions_and_words[fetch] __________
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_________ test_guarded_call_refuses_other_questions_and_words[config] __________
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
___________ test_guarded_call_refuses_other_questions_and_words[lg] ____________
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
___________ test_guarded_call_refuses_other_questions_and_words[-c] ____________
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
___________ test_guarded_call_refuses_other_questions_and_words[-C] ____________
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_______ test_guarded_call_refuses_other_questions_and_words[--git-dir=x] _______
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_______ test_guarded_call_refuses_other_questions_and_words[stash drop] ________
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
________ test_guarded_call_refuses_other_questions_and_words[branch -D] ________
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
__ test_guarded_call_refuses_other_questions_and_words[log --show-signature] ___
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_refuses_other_questions_and_words[log --format=%h] _____
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
____ test_guarded_call_refuses_other_questions_and_words[log --format=%G?] _____
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
____ test_guarded_call_refuses_other_questions_and_words[log --format=%+G?] ____
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
____ test_guarded_call_refuses_other_questions_and_words[log --format=%-G?] ____
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
____ test_guarded_call_refuses_other_questions_and_words[log --format=% G?] ____
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_refuses_other_questions_and_words[diff --ext-diff] _____
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_refuses_other_questions_and_words[diff --textconv] _____
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_refuses_other_questions_and_words[diff --output=x] _____
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_refuses_other_questions_and_words[diff --no-index] _____
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_refuses_other_questions_and_words[status --recurse-submodules] _
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_refuses_other_questions_and_words[status -- f.txt] _____
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
___ test_guarded_call_refuses_other_questions_and_words[status -- . --short] ___
tests/unit/test_crash_recovery_bootstrap.py:1331: in test_guarded_call_refuses_other_questions_and_words
    assert result.returncode == 2, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 2
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
________________ test_guarded_call_loads_no_repository_settings ________________
tests/unit/test_crash_recovery_bootstrap.py:1368: in test_guarded_call_loads_no_repository_settings
    assert result.returncode == 0, result.stderr
E   AssertionError: bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     
E   assert 127 == 0
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_______________ test_guarded_call_writes_nothing_in_the_project ________________
tests/unit/test_crash_recovery_bootstrap.py:1448: in test_guarded_call_writes_nothing_in_the_project
    assert result.returncode == 0, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 0
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
______ test_guarded_call_names_what_it_does_not_check[bad-settings-line] _______
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i0/project'), 'bash: /home/coder/workspaces/...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_______ test_guarded_call_names_what_it_does_not_check[format-version-2] _______
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i1/project'), 'bash: /home/coder/workspaces/...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
______ test_guarded_call_names_what_it_does_not_check[format-version-abc] ______
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i2/project'), 'bash: /home/coder/workspaces/...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
______ test_guarded_call_names_what_it_does_not_check[format-version-1k] _______
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i3/project'), 'bash: /home/coder/workspaces/...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
___ test_guarded_call_names_what_it_does_not_check[format-version-minus-3g] ____
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i4/project'), 'bash: /home/coder/workspaces/...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
____ test_guarded_call_names_what_it_does_not_check[worktree-config-maybe] _____
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i5/project'), 'bash: /home/coder/workspaces/...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_names_what_it_does_not_check[object-format-sha256] _____
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i6/project'), 'bash: /home/coder/workspaces/...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
______ test_guarded_call_names_what_it_does_not_check[unknown-extension] _______
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i7/project'), 'bash: /home/coder/workspaces/...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[version-0-with-object-format] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i8/project'), 'bash: /home/coder/workspaces/...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
__ test_guarded_call_names_what_it_does_not_check[version-0-with-ref-storage] __
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i9/project'), 'bash: /home/coder/workspaces/...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[partial-clone-without-a-value] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i10/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[object-format-without-a-value] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i11/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[ref-storage-without-a-value] __
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i12/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
__ test_guarded_call_names_what_it_does_not_check[work-tree-without-a-value] ___
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i13/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_________ test_guarded_call_names_what_it_does_not_check[include-line] _________
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i14/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_names_what_it_does_not_check[work-tree-elsewhere] ______
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i15/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
__________ test_guarded_call_names_what_it_does_not_check[bare-true] ___________
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i16/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
___________ test_guarded_call_names_what_it_does_not_check[bare-yes] ___________
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i17/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_names_what_it_does_not_check[bare-without-a-value] _____
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i18/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
__________ test_guarded_call_names_what_it_does_not_check[bare-maybe] __________
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i19/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
____ test_guarded_call_names_what_it_does_not_check[bare-maybe-then-false] _____
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i20/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[bare-repository-bad-settings-line] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i21/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[bare-repository-format-version-2] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i22/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[bare-repository-format-version-abc] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i23/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
__ test_guarded_call_names_what_it_does_not_check[bare-repository-bare-maybe] __
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i24/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[bare-repository-work-tree-without-a-value] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i25/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[git-file-names-a-missing-folder] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i26/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[git-file-names-a-plain-folder] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i27/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[git-file-names-a-folder-without-objects] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i28/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[git-file-names-a-folder-with-an-empty-head] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i29/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[git-file-names-a-folder-with-a-garbage-head] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i30/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
________ test_guarded_call_names_what_it_does_not_check[another-owner] _________
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i31/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
______ test_guarded_call_names_what_it_does_not_check[damaged-git-folder] ______
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i32/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
____ test_guarded_call_names_what_it_does_not_check[unreadable-git-folder] _____
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i33/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[git-folder-with-a-commondir-file] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i34/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[damaged-git-folder-with-a-commondir-file] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i35/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_______ test_guarded_call_names_what_it_does_not_check[tmpdir-is-a-file] _______
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i36/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[git-file-with-text-after-its-line] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i37/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
________ test_guarded_call_names_what_it_does_not_check[head-is-a-link] ________
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i38/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[commondir-with-text-after-its-line] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i39/copy'), 'bash: /home/coder/workspaces/wo...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[git-file-followed-by-many-line-ends] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i40/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[git-folder-with-a-commondir-link-to-nowhere] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i41/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[git-file-names-a-folder-with-a-commondir-link-to-nowhere] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i42/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[bare-shaped-folder-with-a-commondir-link-to-nowhere] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i43/project/nested.git'), 'bash: /home/coder...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[work-tree-elsewhere-and-here-in-unused-per-worktree-settings] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i44/project'), 'bash: /home/coder/workspaces...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[head-without-a-blank-after-ref] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i45/project/sub'), 'bash: /home/coder/worksp...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
__ test_guarded_call_names_what_it_does_not_check[head-with-a-tab-after-ref] ___
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i46/project/sub'), 'bash: /home/coder/worksp...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[head-with-text-after-the-commit-id] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i47/project/sub'), 'bash: /home/coder/worksp...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_names_what_it_does_not_check[head-with-an-upper-case-commit-id] _
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i48/project/sub'), 'bash: /home/coder/worksp...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_names_what_it_does_not_check[head-with-a-nul-byte] _____
tests/unit/test_crash_recovery_bootstrap.py:1733: in test_guarded_call_names_what_it_does_not_check
    assert status.returncode == 4, (folder, status.stderr)
E   AssertionError: (PosixPath('/tmp/pytest-of-coder/pytest-3253/test_guarded_call_names_what_i49/project/sub'), 'bash: /home/coder/worksp...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
______ test_guarded_call_keeps_the_filter_rule[repository-settings-True] _______
tests/unit/test_crash_recovery_bootstrap.py:1833: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 4, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_keeps_the_filter_rule[per-worktree-settings-True] ______
tests/unit/test_crash_recovery_bootstrap.py:1833: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 4, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_________ test_guarded_call_keeps_the_filter_rule[user-settings-True] __________
tests/unit/test_crash_recovery_bootstrap.py:1833: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 4, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_keeps_the_filter_rule[file-included-under-a-condition-True] _
tests/unit/test_crash_recovery_bootstrap.py:1833: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 4, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_keeps_the_filter_rule[file-included-by-an-included-file-True] _
tests/unit/test_crash_recovery_bootstrap.py:1833: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 4, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_keeps_the_filter_rule[included-file-that-cannot-be-read-True] _
tests/unit/test_crash_recovery_bootstrap.py:1833: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 4, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_keeps_the_filter_rule[include-path-in-another-users-home-True] _
tests/unit/test_crash_recovery_bootstrap.py:1833: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 4, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_keeps_the_filter_rule[include-path-with-a-prefix-word-True] _
tests/unit/test_crash_recovery_bootstrap.py:1833: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 4, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_keeps_the_filter_rule[filter-name-with-an-equals-sign-True] _
tests/unit/test_crash_recovery_bootstrap.py:1833: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 4, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
____ test_guarded_call_keeps_the_filter_rule[fifty-one-included-files-True] ____
tests/unit/test_crash_recovery_bootstrap.py:1833: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 4, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 4
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_ test_guarded_call_keeps_the_filter_rule[included-file-without-a-filter-False] _
tests/unit/test_crash_recovery_bootstrap.py:1837: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 0, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 0
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_keeps_the_filter_rule[fifty-included-files-False] ______
tests/unit/test_crash_recovery_bootstrap.py:1837: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 0, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 0
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
_____ test_guarded_call_keeps_the_filter_rule[value-with-a-line-end-False] _____
tests/unit/test_crash_recovery_bootstrap.py:1837: in test_guarded_call_keeps_the_filter_rule
    assert result.returncode == 0, (words, result.stderr)
E   AssertionError: (['status', '--porcelain', '--', '.'], 'bash: /home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory
E     ')
E   assert 127 == 0
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...es/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh: No such file or directory\n').returncode
@@ raw 751-855 sha256=9e5b7a42feb1e465a1d7f5acde382d73f748e5342480a784908eedaf1193abf9
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_answers_like_plain_git
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[below-a-ceiling]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[bare-repository]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[inside-the-git-folder]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[bare-repository-nested-in-a-work-tree]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[inside-the-git-folder-of-a-linked-worktree]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[below-a-ceiling-written-through-a-link]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[empty-git-folder]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[git-folder-with-only-a-head]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[git-folder-with-an-empty-head]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[git-folder-with-a-garbage-head]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[folder-with-only-a-link-named-head]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[folder-with-only-a-commondir-file]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[top-folder-on-another-device]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[relative-gitdir-path]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_finds_the_repository_as_git_does[relative-commondir-path]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[commit]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[fetch]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[config]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[lg]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[-c]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[-C]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[--git-dir=x]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[stash drop]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[branch -D]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[log --show-signature]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[log --format=%h]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[log --format=%G?]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[log --format=%+G?]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[log --format=%-G?]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[log --format=% G?]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[diff --ext-diff]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[diff --textconv]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[diff --output=x]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[diff --no-index]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[status --recurse-submodules]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[status -- f.txt]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_refuses_other_questions_and_words[status -- . --short]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_loads_no_repository_settings
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_writes_nothing_in_the_project
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bad-settings-line]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[format-version-2]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[format-version-abc]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[format-version-1k]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[format-version-minus-3g]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[worktree-config-maybe]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[object-format-sha256]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[unknown-extension]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[version-0-with-object-format]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[version-0-with-ref-storage]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[partial-clone-without-a-value]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[object-format-without-a-value]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[ref-storage-without-a-value]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[work-tree-without-a-value]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[include-line]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[work-tree-elsewhere]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-true]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-yes]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-without-a-value]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-maybe]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-maybe-then-false]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-repository-bad-settings-line]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-repository-format-version-2]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-repository-format-version-abc]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-repository-bare-maybe]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-repository-work-tree-without-a-value]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-file-names-a-missing-folder]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-file-names-a-plain-folder]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-file-names-a-folder-without-objects]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-file-names-a-folder-with-an-empty-head]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-file-names-a-folder-with-a-garbage-head]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[another-owner]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[damaged-git-folder]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[unreadable-git-folder]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-folder-with-a-commondir-file]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[damaged-git-folder-with-a-commondir-file]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[tmpdir-is-a-file]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-file-with-text-after-its-line]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[head-is-a-link]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[commondir-with-text-after-its-line]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-file-followed-by-many-line-ends]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-folder-with-a-commondir-link-to-nowhere]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[git-file-names-a-folder-with-a-commondir-link-to-nowhere]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[bare-shaped-folder-with-a-commondir-link-to-nowhere]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[work-tree-elsewhere-and-here-in-unused-per-worktree-settings]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[head-without-a-blank-after-ref]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[head-with-a-tab-after-ref]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[head-with-text-after-the-commit-id]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[head-with-an-upper-case-commit-id]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_names_what_it_does_not_check[head-with-a-nul-byte]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[repository-settings-True]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[per-worktree-settings-True]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[user-settings-True]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[file-included-under-a-condition-True]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[file-included-by-an-included-file-True]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[included-file-that-cannot-be-read-True]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[include-path-in-another-users-home-True]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[include-path-with-a-prefix-word-True]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[filter-name-with-an-equals-sign-True]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[fifty-one-included-files-True]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[included-file-without-a-filter-False]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[fifty-included-files-False]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_guarded_call_keeps_the_filter_rule[value-with-a-line-end-False]
103 failed, 72 deselected, 1 warning in 8.99s
