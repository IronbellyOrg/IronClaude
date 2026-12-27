argv: uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q -p no:cacheprovider --tb=line -k test_repository_settings_are_not_visible_to_guarded_git
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=465 of=472 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/t5-control-20261227T001928Z-7f479bc3.log sha256=7f479bc3e7c853d5f3cafec106fc573e79e30be2a882a9514919638057a4691e bytes=45608 lines=472 redactions=0
@@ raw 2-398 sha256=f78f2dca2840475572c8366d11cf7318de471bb8249958e763af4052437a7e84
=================================== FAILURES ===================================
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n0/plant.sh status=0
    assert '/tmp/pytest..._n0/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...ngs_are_n0/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n0/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n0/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n1/plant.sh status=0
    assert '/tmp/pytest..._n1/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...ngs_are_n1/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n1/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n1/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n2/plant.sh status=0
    assert '/tmp/pytest..._n2/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...ngs_are_n2/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n2/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n2/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n3/plant.sh status=0
    assert '/tmp/pytest..._n3/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...ngs_are_n3/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n3/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n3/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n4/plant.sh status=0
    assert '/tmp/pytest..._n4/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...ngs_are_n4/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n4/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n4/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n5/plant.sh status=0
    assert '/tmp/pytest..._n5/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...ngs_are_n5/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n5/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n5/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n6/plant.sh status=0
    assert '/tmp/pytest..._n6/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...ngs_are_n6/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n6/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n6/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n7/plant.sh status=0
    assert '/tmp/pytest..._n7/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...ngs_are_n7/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n7/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n7/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n8/plant.sh status=0
    assert '/tmp/pytest..._n8/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...ngs_are_n8/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n8/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n8/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n9/plant.sh status=0
    assert '/tmp/pytest..._n9/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...ngs_are_n9/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n9/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n9/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n10/plant.sh status=0
    assert '/tmp/pytest...n10/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n10/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n10/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n10/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n11/plant.sh status=0
    assert '/tmp/pytest...n11/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n11/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n11/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n11/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n12/plant.sh status=0
    assert '/tmp/pytest...n12/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n12/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n12/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n12/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n13/plant.sh status=0
    assert '/tmp/pytest...n13/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n13/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n13/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n13/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n14/plant.sh status=0
    assert '/tmp/pytest...n14/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n14/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n14/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n14/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n15/plant.sh status=0
    assert '/tmp/pytest...n15/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n15/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n15/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n15/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n16/plant.sh status=0
    assert '/tmp/pytest...n16/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n16/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n16/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n16/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n17/plant.sh status=0
    assert '/tmp/pytest...n17/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n17/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n17/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n17/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n18/plant.sh status=0
    assert '/tmp/pytest...n18/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n18/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n18/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n18/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n19/plant.sh status=0
    assert '/tmp/pytest...n19/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n19/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n19/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n19/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n20/plant.sh status=0
    assert '/tmp/pytest...n20/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n20/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n20/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n20/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n21/plant.sh status=0
    assert '/tmp/pytest...n21/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n21/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n21/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n21/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n22/plant.sh status=0
    assert '/tmp/pytest...n22/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n22/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n22/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n22/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n23/plant.sh status=0
    assert '/tmp/pytest...n23/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n23/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n23/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n23/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n24/plant.sh status=0
    assert '/tmp/pytest...n24/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n24/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n24/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n24/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n25/plant.sh status=0
    assert '/tmp/pytest...n25/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n25/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n25/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n25/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n26/plant.sh status=0
    assert '/tmp/pytest...n26/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n26/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n26/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n26/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n27/plant.sh status=0
    assert '/tmp/pytest...n27/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n27/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n27/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n27/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n28/plant.sh status=0
    assert '/tmp/pytest...n28/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n28/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n28/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n28/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n29/plant.sh status=0
    assert '/tmp/pytest...n29/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n29/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n29/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n29/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n30/plant.sh status=0
    assert '/tmp/pytest...n30/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n30/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n30/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n30/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n31/plant.sh status=0
    assert '/tmp/pytest...n31/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n31/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n31/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n31/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n32/plant.sh status=0
    assert '/tmp/pytest...n32/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n32/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n32/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n32/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n33/plant.sh status=0
    assert '/tmp/pytest...n33/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n33/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n33/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n33/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n34/plant.sh status=0
    assert '/tmp/pytest...n34/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n34/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n34/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n34/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n35/plant.sh status=0
    assert '/tmp/pytest...n35/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n35/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n35/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n35/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n36/plant.sh status=0
    assert '/tmp/pytest...n36/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n36/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n36/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n36/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n37/plant.sh status=0
    assert '/tmp/pytest...n37/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n37/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n37/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n37/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n38/plant.sh status=0
    assert '/tmp/pytest...n38/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n38/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n38/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n38/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n39/plant.sh status=0
    assert '/tmp/pytest...n39/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n39/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n39/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n39/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n40/plant.sh status=0
    assert '/tmp/pytest...n40/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n40/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n40/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n40/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n41/plant.sh status=0
    assert '/tmp/pytest...n41/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n41/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n41/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n41/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n42/plant.sh status=0
    assert '/tmp/pytest...n42/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n42/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n42/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n42/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n43/plant.sh status=0
    assert '/tmp/pytest...n43/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n43/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n43/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n43/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n44/plant.sh status=0
    assert '/tmp/pytest...n44/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n44/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n44/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n44/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n45/plant.sh status=0
    assert '/tmp/pytest...n45/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n45/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n45/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n45/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n46/plant.sh status=0
    assert '/tmp/pytest...n46/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n46/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n46/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n46/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n47/plant.sh status=0
    assert '/tmp/pytest...n47/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n47/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n47/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n47/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n48/plant.sh status=0
    assert '/tmp/pytest...n48/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n48/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n48/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n48/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n49/plant.sh status=0
    assert '/tmp/pytest...n49/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n49/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n49/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n49/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n50/plant.sh status=0
    assert '/tmp/pytest...n50/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n50/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n50/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n50/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n51/plant.sh status=0
    assert '/tmp/pytest...n51/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n51/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n51/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n51/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n52/plant.sh status=0
    assert '/tmp/pytest...n52/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n52/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n52/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n52/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n53/plant.sh status=0
    assert '/tmp/pytest...n53/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n53/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n53/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n53/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n54/plant.sh status=0
    assert '/tmp/pytest...n54/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n54/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n54/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n54/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n55/plant.sh status=0
    assert '/tmp/pytest...n55/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n55/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n55/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n55/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n56/plant.sh status=0
    assert '/tmp/pytest...n56/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n56/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n56/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n56/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n57/plant.sh status=0
    assert '/tmp/pytest...n57/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n57/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n57/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n57/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n58/plant.sh status=0
    assert '/tmp/pytest...n58/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n58/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n58/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n58/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n59/plant.sh status=0
    assert '/tmp/pytest...n59/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n59/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n59/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n59/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n60/plant.sh status=0
    assert '/tmp/pytest...n60/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n60/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n60/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n60/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n61/plant.sh status=0
    assert '/tmp/pytest...n61/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n61/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n61/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n61/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n62/plant.sh status=0
    assert '/tmp/pytest...n62/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n62/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n62/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n62/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n63/plant.sh status=0
    assert '/tmp/pytest...n63/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n63/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n63/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n63/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n64/plant.sh status=0
    assert '/tmp/pytest...n64/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n64/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n64/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n64/plant.sh status=0
E   AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n65/plant.sh status=0
    assert '/tmp/pytest...n65/plant.sh' not in '/tmp/pytest....sh status=0'
      
      '/tmp/pytest-of-cod...gs_are_n65/plant.sh' is contained here:
        /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n65/plant.sh status=0
/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_crash_recovery_bootstrap.py:2621: AssertionError: /tmp/pytest-of-coder/pytest-3315/test_repository_settings_are_n65/plant.sh status=0
@@ raw 405-472 sha256=1d4546cf145b9d42065601244799c2fc575020d0f5866dad40c3c9f90e157dfc
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[diff.external]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[diff.probe.command]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[diff.probe.textconv]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[format.pretty]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[pretty.probe]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[filter.probe.smudge]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[core.pager]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[pager.log]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[gpg.x509.program]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[core.sshCommand]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[alias.probe]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[core.gitProxy]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[credential.helper]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[core.askPass]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[http.proxy]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[url.probe.insteadOf]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[core.editor]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[sequence.editor]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[core.alternateRefsCommand]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[merge.probe.driver]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[difftool.probe.cmd]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[difftool.probe.path]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[diff.tool]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[diff.guitool]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[mergetool.probe.cmd]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[mergetool.probe.path]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[merge.tool]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[merge.guitool]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[browser.probe.cmd]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[browser.probe.path]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[web.browser]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[help.browser]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[man.probe.cmd]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[man.probe.path]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[man.viewer]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[gc.recentObjectsHook]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[uploadpack.packObjectsHook]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[gpg.ssh.defaultKeyCommand]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[guitool.probe.cmd]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[interactive.diffFilter]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[sendemail.smtpServer]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[sendemail.toCmd]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[sendemail.ccCmd]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[sendemail.headerCmd]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[imap.tunnel]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[instaweb.httpd]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[instaweb.browser]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[tar.probe.command]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[remote.probe.uploadpack]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[remote.probe.receivepack]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[remote.probe.vcs]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[remote.probe.proxy]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[remote.probe.pushurl]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[fetch.bundleURI]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[bundle.probe.uri]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[submodule.probe.update]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[submodule.probe.url]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[core.attributesFile]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[core.excludesFile]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[diff.orderFile]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[mailmap.file]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[blame.ignoreRevsFile]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[commit.template]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[fsck.skipList]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[receive.fsck.skipList]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[gitcvs.logFile]
66 failed, 198 deselected, 1 warning in 61.94s (0:01:01)

## What was edited for this run only

```
258:export GIT_DIR=$OWN
473f26e2007bfe6e5fdcbc1a2318b193661bac1873e1a4d2fec1473cf50ec6be  src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh
```

## One case in full

```
F                                                                        [100%]
=================================== FAILURES ===================================
____ test_repository_settings_are_not_visible_to_guarded_git[diff.external] ____
tests/unit/test_crash_recovery_bootstrap.py:2621: in test_repository_settings_are_not_visible_to_guarded_git
    assert value not in answer, answer
E   AssertionError: /tmp/pytest-of-coder/pytest-3320/test_repository_settings_are_n0/plant.sh status=0
E   assert '/tmp/pytest..._n0/plant.sh' not in '/tmp/pytest....sh status=0'
E     
E     '/tmp/pytest-of-cod...ngs_are_n0/plant.sh' is contained here:
E       /tmp/pytest-of-coder/pytest-3320/test_repository_settings_are_n0/plant.sh status=0
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_repository_settings_are_not_visible_to_guarded_git[diff.external]
1 failed, 263 deselected, 1 warning in 1.25s
```

## After the revert

The edit was reverted before the task ended. The script is a new file that git
does not track yet, so the checksum is the proof next to the empty diff.

```
258:export GIT_DIR=$PRIV
195fb1e9bbd36896a179fc56d010ed219a5fdeaa712f39b01628d19f6f21927c  src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh
expected: 195fb1e9bbd36896a179fc56d010ed219a5fdeaa712f39b01628d19f6f21927c (before the edit)
git diff --stat -- src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh:
(end of git diff --stat output)
?? src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh
66 passed, 198 deselected, 1 warning in 65.04s (0:01:05)
```
