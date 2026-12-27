argv: uv run pytest tests/hooks/test_require_orca_worktree_agent.py tests/issue_pipeline/test_brief.py tests/hooks/test_worker_stop_guard_identity.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=990 of=1258 truncated=yes
raw: .dev/evidence/TASK-WF-part01RemainderS-20261226-230048/t1-red-20261226T234325Z-6be175d0.log sha256=6be175d077615e92cbe1f3f68b1f77e1bfb772f28fbaf49ff43140982efd9d6e bytes=100373 lines=1258 redactions=0
@@ raw 7-895 sha256=80eed13058f4a203a07faabee0c76e8ac116ffc8b959d889a6c3101fd787e559
=================================== FAILURES ===================================
__________________________ test_blocked[bare-create] ___________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
____________________ test_blocked[create-with-other-flags] _____________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________________________ test_blocked[after-cd-and] __________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________________________ test_blocked[dollar-subst] __________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_________________________ test_blocked[backtick-subst] _________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
____________________________ test_blocked[abs-path] ____________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________________________ test_blocked[env-wrapper] ___________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________________________ test_blocked[sudo-wrapper] __________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________________________ test_blocked[command-wrapper] _________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
___________________________ test_blocked[after-pipe] ___________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________________________ test_blocked[second-line] ___________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________________ test_blocked[after-comment-line] _______________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
____________________ test_blocked[agent-first-bare-second] _____________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
____________________ test_blocked[bare-first-agent-second] _____________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_____________________ test_blocked[agent-in-other-command] _____________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________________ test_blocked[inner-bare-in-agent-command] ___________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
___________________ test_blocked[inner-bare-in-quoted-subst] ___________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
____________________________ test_blocked[subshell] ____________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________________________ test_blocked[if-condition] __________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
____________________________ test_blocked[or-chain] ____________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
___________________________ test_blocked[background] ___________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________________ test_blocked[assignment-prefix] ________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_________________________ test_blocked[redirect-after] _________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________________________ test_blocked[continuation] __________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
______________________ test_blocked[global-option-first] _______________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_________________________ test_blocked[shell-heredoc] __________________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________________ test_blocked[subst-command-word] _______________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_____________________ test_blocked[variable-command-word] ______________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________________ test_blocked[braced-variable-command-word] __________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_________________ test_blocked[subst-command-word-after-chain] _________________
tests/hooks/test_require_orca_worktree_agent.py:135: in test_blocked
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________________ test_blocked_second_name[bare-create-ide-bare] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________________ test_blocked_second_name[bare-create-ide-path] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________ test_blocked_second_name[create-with-other-flags-ide-bare] __________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________ test_blocked_second_name[create-with-other-flags-ide-path] __________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________ test_blocked_second_name[after-cd-and-ide-bare] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________ test_blocked_second_name[after-cd-and-ide-path] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________ test_blocked_second_name[dollar-subst-ide-bare] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________ test_blocked_second_name[dollar-subst-ide-path] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
______________ test_blocked_second_name[backtick-subst-ide-bare] _______________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
______________ test_blocked_second_name[backtick-subst-ide-path] _______________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_________________ test_blocked_second_name[abs-path-ide-bare] __________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_________________ test_blocked_second_name[abs-path-ide-path] __________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________________ test_blocked_second_name[env-wrapper-ide-bare] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________________ test_blocked_second_name[env-wrapper-ide-path] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________ test_blocked_second_name[sudo-wrapper-ide-bare] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________ test_blocked_second_name[sudo-wrapper-ide-path] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
______________ test_blocked_second_name[command-wrapper-ide-bare] ______________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
______________ test_blocked_second_name[command-wrapper-ide-path] ______________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________________ test_blocked_second_name[after-pipe-ide-bare] _________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________________ test_blocked_second_name[after-pipe-ide-path] _________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________________ test_blocked_second_name[second-line-ide-bare] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________________ test_blocked_second_name[second-line-ide-path] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
____________ test_blocked_second_name[after-comment-line-ide-bare] _____________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
____________ test_blocked_second_name[after-comment-line-ide-path] _____________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________ test_blocked_second_name[agent-first-bare-second-ide-bare] __________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________ test_blocked_second_name[agent-first-bare-second-ide-path] __________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________ test_blocked_second_name[bare-first-agent-second-ide-bare] __________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________ test_blocked_second_name[bare-first-agent-second-ide-path] __________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________ test_blocked_second_name[agent-in-other-command-ide-bare] ___________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
__________ test_blocked_second_name[agent-in-other-command-ide-path] ___________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________ test_blocked_second_name[inner-bare-in-agent-command-ide-bare] ________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________ test_blocked_second_name[inner-bare-in-agent-command-ide-path] ________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________ test_blocked_second_name[inner-bare-in-quoted-subst-ide-bare] _________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
________ test_blocked_second_name[inner-bare-in-quoted-subst-ide-path] _________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_________________ test_blocked_second_name[subshell-ide-bare] __________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_________________ test_blocked_second_name[subshell-ide-path] __________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________ test_blocked_second_name[if-condition-ide-bare] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_______________ test_blocked_second_name[if-condition-ide-path] ________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
E     
E     Skipping 91 identical leading characters in diff, use -v to show
E     - e create` (or `orca-ide worktree create`) without `--agent`.
E     - Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
E     + e create` without `--agent`.
E     + Use: orca worktree create --name <name> --agent claude --prompt "<task>"
E       The eligible session that creates the worktree owns that agent.
E       A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
E       Supervised workers use `orca orchestration worker-start`.
_________________ test_blocked_second_name[or-chain-ide-bare] __________________
tests/hooks/test_require_orca_worktree_agent.py:256: in test_blocked_second_name
    assert result.stderr.decode() == BLOCK_MESSAGE
E   assert 'ORCA WORKTRE...ker-start`.\n' == 'ORCA WORKTRE...ker-start`.\n'
@@ raw 1158-1258 sha256=a03724c0da14eb7b3505ac071c5318bdfa2a4fd830ccc778ecb24311f32dca72
=========================== short test summary info ============================
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[bare-create]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[create-with-other-flags]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[after-cd-and]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[dollar-subst]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[backtick-subst]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[abs-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[env-wrapper]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[sudo-wrapper]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[command-wrapper]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[after-pipe]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[second-line]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[after-comment-line]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[agent-first-bare-second]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[bare-first-agent-second]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[agent-in-other-command]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[inner-bare-in-agent-command]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[inner-bare-in-quoted-subst]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[subshell]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[if-condition]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[or-chain]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[background]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[assignment-prefix]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[redirect-after]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[continuation]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[global-option-first]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[shell-heredoc]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[subst-command-word]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[variable-command-word]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[braced-variable-command-word]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked[subst-command-word-after-chain]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[bare-create-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[bare-create-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[create-with-other-flags-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[create-with-other-flags-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[after-cd-and-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[after-cd-and-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[dollar-subst-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[dollar-subst-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[backtick-subst-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[backtick-subst-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[abs-path-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[abs-path-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[env-wrapper-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[env-wrapper-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[sudo-wrapper-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[sudo-wrapper-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[command-wrapper-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[command-wrapper-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[after-pipe-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[after-pipe-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[second-line-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[second-line-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[after-comment-line-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[after-comment-line-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[agent-first-bare-second-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[agent-first-bare-second-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[bare-first-agent-second-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[bare-first-agent-second-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[agent-in-other-command-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[agent-in-other-command-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[inner-bare-in-agent-command-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[inner-bare-in-agent-command-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[inner-bare-in-quoted-subst-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[inner-bare-in-quoted-subst-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[subshell-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[subshell-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[if-condition-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[if-condition-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[or-chain-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[or-chain-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[background-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[background-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[assignment-prefix-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[assignment-prefix-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[redirect-after-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[redirect-after-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[continuation-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[continuation-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[global-option-first-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[global-option-first-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[shell-heredoc-ide-bare]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_blocked_second_name[shell-heredoc-ide-path]
FAILED tests/hooks/test_require_orca_worktree_agent.py::test_first_name_create_before_a_second_name_call_stays_blocked
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[research-worktree]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[research-full]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[research-full-submit]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[spec-worktree]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[spec-full]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[spec-full-submit]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[plan-worktree]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[plan-full]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[plan-full-submit]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[debug-worktree]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[debug-full]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[debug-full-submit]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[implement-worktree]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[implement-full]
FAILED tests/issue_pipeline/test_brief.py::test_the_report_line_names_both_orca_program_names[implement-full-submit]
FAILED tests/hooks/test_worker_stop_guard_identity.py::test_script_states_the_limit_of_asking_orca_first
99 failed, 291 passed, 1 warning in 360.93s (0:06:00)
@@ cut 268 lines; see raw
