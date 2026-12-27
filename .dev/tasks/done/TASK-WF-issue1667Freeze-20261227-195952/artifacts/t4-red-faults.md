argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/_red-copy/tests/test_faults.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=29 of=30 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t4-red-faults-20261227T234853Z-a4fd1fd7.log sha256=a4fd1fd756161ce02387e9f6edea69cafc669ecb0b059d0a01ba0354d430756c bytes=3017 lines=30 redactions=0
@@ raw 2-30 sha256=5ebf64ee7258cc2839e2989561ffe17bd6803ed04afd76283edc18ba55e9bcbd
=================================== FAILURES ===================================
___________ test_the_patch_applies_and_changes_only_the_workflow[F3] ___________
.dev/eval-workspaces/_red-copy/tests/test_faults.py:69: in test_the_patch_applies_and_changes_only_the_workflow
    assert changed == [IMPLEMENT if name in ("F3", "F4") else WORKFLOW]
E   AssertionError: assert ['src/supercl...col/SKILL.md'] == ['src/supercl...col/SKILL.md']
E     
E     At index 0 diff: 'src/superclaude/skills/sc-workflow-protocol/SKILL.md' != 'src/superclaude/skills/sc-implement-protocol/SKILL.md'
E     Use -v to get more diff
_________________ test_the_fault_file_says_what_to_expect[F3] __________________
.dev/eval-workspaces/_red-copy/tests/test_faults.py:76: in test_the_fault_file_says_what_to_expect
    assert said == EXPECTED[name]
E   AssertionError: assert {'job': 'J4',...ecks': ['r4']} == {'job': 'J4',...ecks': ['r4']}
E     
E     Omitting 3 identical items, use -vv to show
E     Differing items:
E     {'step': 'plan'} != {'step': 'build'}
E     Use -v to get more diff
________________ test_the_job_home_holds_the_patched_skill[F3] _________________
.dev/eval-workspaces/_red-copy/tests/test_faults.py:103: in test_the_job_home_holds_the_patched_skill
    assert facts(name)["marker"] in (box.home / ".claude/skills" / skill / "SKILL.md").read_text()
E   assert 'Snapshot trimming note QZ43 applies to this run.' in '---\nname: sc:implement-protocol\ndescription: "Middleweight spec executor; spec/PRD/tasklist, informal notes, or inl...eviewer`, `--force`, `--fresh`, `--no-extras`\n- Python CLI, JSON/YAML ledger, 6-agent phase gates, TDD as pass/fail\n'
E    +  where '---\nname: sc:implement-protocol\ndescription: "Middleweight spec executor; spec/PRD/tasklist, informal notes, or inl...eviewer`, `--force`, `--fresh`, `--no-extras`\n- Python CLI, JSON/YAML ledger, 6-agent phase gates, TDD as pass/fail\n' = read_text()
E    +    where read_text = (((PosixPath('/tmp/pytest-of-coder/pytest-5557/test_the_job_home_holds_the_pa2/base/job-26d64193/home') / '.claude/skills') / 'sc-implement-protocol') / 'SKILL.md').read_text
E    +      where PosixPath('/tmp/pytest-of-coder/pytest-5557/test_the_job_home_holds_the_pa2/base/job-26d64193/home') = JobBox(root=PosixPath('/tmp/pytest-of-coder/pytest-5557/test_the_job_home_holds_the_pa2/base/job-26d64193'), repo=Posi...: '1', 'DISABLE_AUTOUPDATER': '1', 'BASH_DEFAULT_TIMEOUT_MS': '7200000', 'BASH_MAX_TIMEOUT_MS': '7200000'}, secrets=()).home
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/_red-copy/tests/test_faults.py::test_the_patch_applies_and_changes_only_the_workflow[F3]
FAILED .dev/eval-workspaces/_red-copy/tests/test_faults.py::test_the_fault_file_says_what_to_expect[F3]
FAILED .dev/eval-workspaces/_red-copy/tests/test_faults.py::test_the_job_home_holds_the_patched_skill[F3]
3 failed, 19 passed in 15.36s
