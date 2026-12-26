9dbc78f9208aef308d517d64bd1f95d8966c16e6
family: windows-docstring
defect form: a docstring or comment states for every system a rule (no shell; exit code 127 or 126) that holds only where the command is not wrapped in cmd /c
command: grep -n -i -e 'shell' -e '127' -e '126' src/superclaude/cli/install_mcp.py tests/cli/test_mcp_honest_results.py
before:
src/superclaude/cli/install_mcp.py:121:     Run a command directly, with no shell between the installer and the program.
src/superclaude/cli/install_mcp.py:123:     A program that is missing gives a result with exit code 127, and one that cannot be
src/superclaude/cli/install_mcp.py:124:     started gives 126, instead of an exception. A timeout still raises.
src/superclaude/cli/install_mcp.py:148:         return subprocess.CompletedProcess(argv, 127, "", "program not found")
src/superclaude/cli/install_mcp.py:151:             argv, 126, "", "program could not be started"
src/superclaude/cli/install_mcp.py:793:     """Run ``argv`` directly (no shell) in its own session; kill the group on timeout.
coupled sites: src/superclaude/cli/install_mcp.py:121-124 (the docstring; edited). src/superclaude/cli/install_mcp.py:793 is the docstring of _bounded, which passes argv straight to Popen on every system and is true as written; not edited. The three tests of this task in tests/cli/test_mcp_honest_results.py assert 127 and 126 and start programs directly; they run on Linux and macOS in this project's test lanes and are not edited.
after:
after: src/superclaude/cli/install_mcp.py:123:    On macOS and Linux the program is started directly, with no shell between the
after: src/superclaude/cli/install_mcp.py:125:    127, and one that cannot be started gives 126, instead of an exception.
after: src/superclaude/cli/install_mcp.py:154:        return subprocess.CompletedProcess(argv, 127, "", "program not found")
after: src/superclaude/cli/install_mcp.py:157:            argv, 126, "", "program could not be started"
after: src/superclaude/cli/install_mcp.py:799:    """Run ``argv`` directly (no shell) in its own session; kill the group on timeout.
after: tests/cli/test_mcp_honest_results.py:173:def test_commands_run_without_a_shell(tmp_path, monkeypatch):
after: tests/cli/test_mcp_honest_results.py:197:    assert "shell" not in seen[0]
after: tests/cli/test_mcp_honest_results.py:205:    assert result.returncode == 127
after: tests/cli/test_mcp_honest_results.py:220:    assert result.returncode == 126
