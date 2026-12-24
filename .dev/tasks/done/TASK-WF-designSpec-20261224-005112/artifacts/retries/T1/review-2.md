13d72f5b5ebffa0dae2655b0bf78420dbff51441 8ba46f13fac99249ce53d9915e9158f6faa03a6f
F1.1 resolved
F1.2 resolved
T1.AC1 met `src/superclaude/cli/issue_watch/defaults.py:37`, `src/superclaude/cli/issue_watch/dispatch.py:386`, `tests/issue_watch/test_repos.py:117`
T1.AC2 met `src/superclaude/cli/issue_watch/dispatch.py:95`, `src/superclaude/cli/issue_watch/cli.py:563`, `tests/issue_watch/test_cli.py:3220`, `tests/issue_watch/test_repos.py:118`
T1.AC3 met `src/superclaude/cli/issue_watch/cycle.py:325`, `tests/issue_watch/test_cycle.py:6276`
T1.AC4 met `src/superclaude/cli/issue_watch/defaults.py:100`, `tests/issue_watch/test_defaults.py:148`, `tests/issue_watch/test_defaults.py:153`
T1.AC5 unmet (F2.1) `src/superclaude/cli/issue_watch/dispatch.py:226`, `tests/issue_watch/test_dispatch.py:851`
T1.AC6 met `tests/issue_watch/test_defaults.py:170`, `scripts/worktree_cleanup.py:88`
T1.AC7 met `src/superclaude/cli/issue_watch/dispatch.py:306`
T1.AC8 unmet (F2.2; pytest not run) `tests/issue_watch/test_cycle.py:9957`
T1.AC9 met `src/superclaude/cli/issue_watch/cli.py:583`

F2.1 sev=blocking trigger=B1 ac=T1.AC5 at=tests/issue_watch/test_dispatch.py:851 anchor="ignoring case, and a test checks it (R1:F3)" chk=ynnn family=case-insensitive-skip-untested fix=add a sweep test where allowed_owners and the config's repo owner differ only in letter case covers="`run_sweep` also skips, as `foreign_owner`, a loaded config whose `repo` owner is not in `allowed_owners`, ignoring case, and a test checks it" first=A1 origin=late: The code ignores letter case, but no test of the whole sweep checks that; removing both `.lower()` calls at `dispatch.py:226` would leave the new tests passing.
F2.2 sev=blocking trigger=B1 ac=T1.AC8 at=tests/issue_watch/test_cycle.py:9957 anchor="Tests that use another owner in a config or defaults file are updated" chk=ynnn family=named-test-not-updated fix=change `"Other-Org/Other-Repo"` to `"IronbellyGroup/Other-Repo"` covers="Tests that use another owner in a config or defaults file are updated" first=start origin=inherited: The test that checks two repositories never share a saved list of role holders still builds a config for `Other-Org`. It passes only because it creates the config object directly and skips the loader that now refuses that owner.
F2.1 resolved
F2.2 resolved
