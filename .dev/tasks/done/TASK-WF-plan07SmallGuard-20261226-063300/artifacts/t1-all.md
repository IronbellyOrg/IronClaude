argv: pytest tests/cli/test_init_lite.py tests/cli/test_install_codegraph.py tests/cli/test_install_keep.py -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=86 of=95 truncated=no
raw: .dev/evidence/TASK-WF-plan07SmallGuard-20261226-063300/t1-all-20261226T064903Z-e5326a7d.log sha256=e5326a7d799b1b5d5f62562e3cc1f57d306f56ea922d4baea1ffd19b27acca7c bytes=8254 lines=95 redactions=0
@@ raw 4-78 sha256=922bcfdef9913c54cfaf50e0ba15ab2f771dda7726b027f1cb8e9cf7925ef525
=================================== FAILURES ===================================
____ test_scaffold_refuses_a_link_into_the_claude_folder[project-guidance] _____
tests/cli/test_init_lite.py:436: in test_scaffold_refuses_a_link_into_the_claude_folder
    assert result.exit_code == 1, result.output
E   AssertionError: Context audit written to /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i0/.dev/superclaude/context-audit.md
E     Surfaces: 7; estimated tokens: 42
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i0/.dev/superclaude/project-guidance/SKILL.md
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i0/.dev/superclaude/project-guidance/refs/README.md
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
__________ test_scaffold_refuses_a_link_into_the_claude_folder[refs] ___________
tests/cli/test_init_lite.py:436: in test_scaffold_refuses_a_link_into_the_claude_folder
    assert result.exit_code == 1, result.output
E   AssertionError: Context audit written to /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i1/.dev/superclaude/context-audit.md
E     Surfaces: 7; estimated tokens: 42
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i1/.dev/superclaude/project-guidance/SKILL.md
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i1/.dev/superclaude/project-guidance/refs/README.md
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
_______ test_scaffold_refuses_a_link_into_the_claude_folder[entry-link] ________
tests/cli/test_init_lite.py:436: in test_scaffold_refuses_a_link_into_the_claude_folder
    assert result.exit_code == 1, result.output
E   AssertionError: Context audit written to /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i2/.dev/superclaude/context-audit.md
E     Surfaces: 7; estimated tokens: 42
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i2/.dev/superclaude/project-guidance/SKILL.md
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i2/.dev/superclaude/project-guidance/refs/README.md
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
______ test_scaffold_refuses_a_link_into_the_claude_folder[linked-skill] _______
tests/cli/test_init_lite.py:436: in test_scaffold_refuses_a_link_into_the_claude_folder
    assert result.exit_code == 1, result.output
E   AssertionError: Context audit written to /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i3/.dev/superclaude/context-audit.md
E     Surfaces: 7; estimated tokens: 42
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i3/.dev/superclaude/project-guidance/SKILL.md
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i3/.dev/superclaude/project-guidance/refs/README.md
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
______ test_scaffold_refuses_a_link_into_the_claude_folder[linked-claude] ______
tests/cli/test_init_lite.py:436: in test_scaffold_refuses_a_link_into_the_claude_folder
    assert result.exit_code == 1, result.output
E   AssertionError: Context audit written to /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i4/.dev/superclaude/context-audit.md
E     Surfaces: 7; estimated tokens: 42
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i4/.dev/superclaude/project-guidance/SKILL.md
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i4/.dev/superclaude/project-guidance/refs/README.md
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
_____ test_scaffold_refuses_a_link_into_the_claude_folder[claude-md-link] ______
tests/cli/test_init_lite.py:436: in test_scaffold_refuses_a_link_into_the_claude_folder
    assert result.exit_code == 1, result.output
E   AssertionError: Context audit written to /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i5/.dev/superclaude/context-audit.md
E     Surfaces: 7; estimated tokens: 42
E     Scaffold: /tmp/pytest-of-coder/pytest-2512/test_scaffold_refuses_a_link_i5/.dev/superclaude/project-guidance/refs/README.md
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
__________ test_verified_copy_is_reused_when_discovery_cannot_see_it ___________
tests/cli/test_install_codegraph.py:391: in test_verified_copy_is_reused_when_discovery_cannot_see_it
    assert len(urls) == 1
E   AssertionError: assert 2 == 1
E    +  where 2 = len(['https://github.com/colbymchenry/codegraph/releases/download/v1.6.2/codegraph-linux-x64.tar.gz', 'https://github.com/colbymchenry/codegraph/releases/download/v1.6.2/codegraph-linux-x64.tar.gz'])
________ test_plain_install_keeps_the_edit_and_makes_no_backup[agents] _________
tests/cli/test_install_keep.py:440: in test_plain_install_keeps_the_edit_and_makes_no_backup
    assert ("differ from this version" in message) == row.kept_note
E   AssertionError: assert ('differ from this version' in '\n⚠️  Skipped 67 existing agents (use --force to reinstall):\n   - audit-analyzer\n   - audit-comparator\n   - audit-... workflow-reviser\n\n📁 Installation directory: /tmp/pytest-of-coder/pytest-2512/test_plain_install_keeps_the_e1/agents') == True
E    +  where True = _Row(id='agents', install=<function <lambda> at 0x7e22d39742c0>, target=<function <lambda> at 0x7e22d3974360>, victims=<function <lambda> at 0x7e22d3974400>, noun='agent', key=<function <lambda> at 0x7e22d39744a0>, kept_note=True).kept_note
_______ test_plain_install_keeps_the_edit_and_makes_no_backup[templates] _______
tests/cli/test_install_keep.py:440: in test_plain_install_keeps_the_edit_and_makes_no_backup
    assert ("differ from this version" in message) == row.kept_note
E   AssertionError: assert ('differ from this version' in '\n⚠️  Skipped 52 existing templates (use --force to overwrite):\n   - documents/GFxAI_Master_Documentation_Template.m...og_template.md\n\n📁 Installation directory: /tmp/pytest-of-coder/pytest-2512/test_plain_install_keeps_the_e2/templates') == True
E    +  where True = _Row(id='templates', install=<function <lambda> at 0x7e22d3974540>, target=<function <lambda> at 0x7e22d39745e0>, victims=<function <lambda> at 0x7e22d3974680>, noun='template', key=<function <lambda> at 0x7e22d3974720>, kept_note=True).kept_note
@@ raw 85-95 sha256=f28502f5c9430d017bcdabff045e89a732c5658d3e4d47fa640866940fa7283a
=========================== short test summary info ============================
FAILED tests/cli/test_init_lite.py::test_scaffold_refuses_a_link_into_the_claude_folder[project-guidance]
FAILED tests/cli/test_init_lite.py::test_scaffold_refuses_a_link_into_the_claude_folder[refs]
FAILED tests/cli/test_init_lite.py::test_scaffold_refuses_a_link_into_the_claude_folder[entry-link]
FAILED tests/cli/test_init_lite.py::test_scaffold_refuses_a_link_into_the_claude_folder[linked-skill]
FAILED tests/cli/test_init_lite.py::test_scaffold_refuses_a_link_into_the_claude_folder[linked-claude]
FAILED tests/cli/test_init_lite.py::test_scaffold_refuses_a_link_into_the_claude_folder[claude-md-link]
FAILED tests/cli/test_install_codegraph.py::test_verified_copy_is_reused_when_discovery_cannot_see_it
FAILED tests/cli/test_install_keep.py::test_plain_install_keeps_the_edit_and_makes_no_backup[agents]
FAILED tests/cli/test_install_keep.py::test_plain_install_keeps_the_edit_and_makes_no_backup[templates]
9 failed, 162 passed, 1 warning in 6.52s
