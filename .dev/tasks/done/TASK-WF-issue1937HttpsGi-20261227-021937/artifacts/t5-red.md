argv: uv run pytest tests/skills/test_workflow_remediation.py -q -p no:cacheprovider --tb=line -k 'same_finding_is or unreadable_count_through_mark or unreadable_count_in_wave or return_contract_documents'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=24 of=31 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/t5-red-20261227T031727Z-d869f95e.log sha256=d869f95e5375dbd39c66b3356da467bb39f969090cf43e7c0f3b26c7a0a1fd35 bytes=4450 lines=31 redactions=0
@@ raw 2-19 sha256=e75e894293332b146542f8bd5b77ca7a47ee894157c9d13d5d6d23f0bf46012c
=================================== FAILURES ===================================
E   AssertionError: PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1666/src/superclaude/skills/sc-workflow-protocol')
    assert 'the same first plan citation, the same category and the same claim' in 'Counts come from the `finding_counts` of the reflect contract (`blocking`, `label_high`, `medium`, `note`), one count...and `reviewed_plan_sha256`) starts a new loop at 0 fix cycles; it is never regenerated and gets no second Medium pass.'
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:3379: AssertionError: PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1666/src/superclaude/skills/sc-workflow-protocol')
E   AssertionError: PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1666/src/superclaude/skills/sc-workflow-protocol')
    assert 'per unreadable id' not in 'The Medium ...ecords them.'
      
      'per unreadable id' is contained here:
      ?           ^^^^^^                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 ...
      
      ...Full output truncated, use '-vv' to show
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:3394: AssertionError: PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1666/src/superclaude/skills/sc-workflow-protocol')
E   AssertionError: PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1666/src/superclaude/skills/sc-workflow-protocol')
    assert '`--medium-unreadable <n>`' in '**Ref:** `refs/remediation.md` Runs after Wave 4 by default (`--remediate none` prints the counts and the chosen rout...reviewer (`reflect-reviewer`) are sub-agents started with the Agent tool (Task is the same tool under its other name).'
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:3418: AssertionError: PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1666/src/superclaude/skills/sc-workflow-protocol')
E   AssertionError: PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1666/src/superclaude/skills/sc-workflow-protocol')
    assert 'medium_unreadable: <n> # written by `mark --medium-unreadable <n>`' in '# Return contract 1.1 Write `.dev/tasks/to-do/<id>/return-contract.yaml`. Paths inside the package are package-relati... `report_path: null`. A skipped `--handoff implement` makes the package contract `partial` with one `unresolved` line.'
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:3504: AssertionError: PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1666/src/superclaude/skills/sc-workflow-protocol')
@@ raw 26-31 sha256=823906d6a1ec849e61bdbfe8cea9a4eebd2f09e50803dfb62769fa756ec80187
=========================== short test summary info ============================
FAILED tests/skills/test_workflow_remediation.py::test_remediation_ref_says_what_the_same_finding_is_and_which_source_is_skipped
FAILED tests/skills/test_workflow_remediation.py::test_remediation_ref_records_the_unreadable_count_through_mark
FAILED tests/skills/test_workflow_remediation.py::test_skill_names_the_unreadable_count_in_wave_4r_and_wave_5
FAILED tests/skills/test_workflow_remediation.py::test_return_contract_documents_the_route_values_and_the_marker
4 failed, 385 deselected, 1 warning in 1.47s
