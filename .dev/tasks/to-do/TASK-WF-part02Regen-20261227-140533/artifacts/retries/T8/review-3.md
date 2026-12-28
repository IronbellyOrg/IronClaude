49da5018898f9a3dead4d1035f76d20f54487729 75c2e1a72edc1717df594fd7c2d85fc7c08ab1b7
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved
F1.7 resolved
F1.8 resolved
F1.9 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
F2.4 resolved
F2.5 resolved
F2.6 resolved
AC marks:
- T8.AC1 met: `tests/test_precommit_evidence_exclusions.py:63-65`, `tests/unit/test_shadow_results_rules.py:13-18`. I ran both files together with `tests/unit/test_dev_submodule_readers.py`: 89 passed.
- T8.AC2 met: `.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t8-scratch-runs.md:10-26`. The two tests that failed under parallel workers are recorded as passing on rerun.
- T8.AC3 met: `.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t8-dev-readers.md:16-39`.
- T8.AC4 met: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:470`. The function that copies the issue folder is still on the same launch path.
- T8.AC5 unmet (F3.2): `.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t8-dev-readers.md:60`.
F3.1 sev=blocking trigger=B2 ac=scope at=tests/conftest.py:62 anchor=tests/swarm/test_tmux_detached.py:117 chk=n,y,n,n family=skip-message fix=Append the fetch command only when the skip reason is about a `.dev` file or a path inside this checkout. For example, drop the broad "is absent" and "not present" matches, or also require a named file that lies under `.dev`. Add a test with an unrelated "is absent" reason. first=A3 origin=new : The test-report hook adds ".dev is not fetched" to skips that have nothing to do with `.dev`. In the unfetched run log, the skip "this branch only fires when tmux is absent" ends with "; .dev is not fetched: git submodule update --init .dev". The skip at `tests/pipeline/test_release_gate_validation.py:133` gets the same ending, although its folder is a fixed path outside this checkout, so fetching `.dev` cannot supply it.
F3.2 sev=blocking trigger=B4 ac=T8.AC5 at=tests/unit/test_dev_submodule_readers.py:319 anchor="fix, with a test, each one that a submodule would make wrong" chk=y,n,n,y family=untested-fix fix=Add three tests first=A3 origin=new: call `write_lock` with a passing candidate and a destination inside an unfetched `.dev`; run the estimate filter's `execute` against an unfetched `.dev`; call `_leg_scope` with `.dev` among the pull request's paths. covers="fix, with a test, each one that a submodule would make wrong": Three fixes have no test, so removing any of them would leave the tests I searched passing (found by reading, not by removing the code).
- The "lock" case calls `require_fetched(target)` itself and never calls `write_lock`, so the guard at `src/superclaude/pr_submit/contract_setup/writer.py:102` is untested.
- The estimate filter test calls only the `_dev_unfetched` helper, not the refusal in `execute` at `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py:526`.
- Nothing tests the release scope check's new `.dev` entry at `scripts/release_prep.py:1063`.
F3.1 resolved
F3.2 resolved
