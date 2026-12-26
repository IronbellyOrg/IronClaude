argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.lIf6pRltcK PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py -k 'unset_variable or not_asked or old_entry_is_gone or left_alone or dry_run_names or never_reaches or not_proven or typed_key' -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=212 of=219 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/t5-failing-20261226T132046Z-0d51a49d.log sha256=0d51a49dbe1ae54e7bb7fddf3b4f04471d4852f23235d99aed81c45e3c050a68 bytes=15846 lines=219 redactions=0
@@ raw 2-195 sha256=97a3278bc4eb87c450f7e5d4a6d5ef4eb296e6fb1a7f9d17fa0eb5ce8caad460
=================================== FAILURES ===================================
_________ test_unset_variable_registers_nothing[tavily-TAVILY_API_KEY] _________
tests/cli/test_mcp_honest_results.py:299: in test_unset_variable_registers_nothing
    assert install(name) is False
           ^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:292: in install
    return install_mcp.install_mcp_server(
src/superclaude/cli/install_mcp.py:1258: in install_mcp_server
    api_key = prompt_for_api_key(
src/superclaude/cli/install_mcp.py:728: in prompt_for_api_key
    if click.confirm(f"   Would you like to set {env_var} now?", default=True):
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:279: in no_question
    pytest.fail("the installer asked a question")
E   Failed: the installer asked a question
----------------------------- Captured stdout call -----------------------------
📦 Installing MCP server: tavily

🔑 MCP server 'tavily' requires an API key
   Environment variable: TAVILY_API_KEY
   Description: Tavily API key for web search (get from https://app.tavily.com)
___ test_unset_variable_registers_nothing[morphllm-fast-apply-MORPH_API_KEY] ___
tests/cli/test_mcp_honest_results.py:299: in test_unset_variable_registers_nothing
    assert install(name) is False
           ^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:292: in install
    return install_mcp.install_mcp_server(
src/superclaude/cli/install_mcp.py:1258: in install_mcp_server
    api_key = prompt_for_api_key(
src/superclaude/cli/install_mcp.py:728: in prompt_for_api_key
    if click.confirm(f"   Would you like to set {env_var} now?", default=True):
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:279: in no_question
    pytest.fail("the installer asked a question")
E   Failed: the installer asked a question
----------------------------- Captured stdout call -----------------------------
📦 Installing MCP server: morphllm-fast-apply

🔑 MCP server 'morphllm-fast-apply' requires an API key
   Environment variable: MORPH_API_KEY
   Description: Morph API key for Fast Apply
__ test_unset_variable_keeps_the_existing_server[unset-tavily-TAVILY_API_KEY] __
tests/cli/test_mcp_honest_results.py:316: in test_unset_variable_keeps_the_existing_server
    assert install(name) is False
           ^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:292: in install
    return install_mcp.install_mcp_server(
src/superclaude/cli/install_mcp.py:1258: in install_mcp_server
    api_key = prompt_for_api_key(
src/superclaude/cli/install_mcp.py:728: in prompt_for_api_key
    if click.confirm(f"   Would you like to set {env_var} now?", default=True):
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:279: in no_question
    pytest.fail("the installer asked a question")
E   Failed: the installer asked a question
----------------------------- Captured stdout call -----------------------------
📦 Installing MCP server: tavily
   ♻️  Re-registering tavily: npx -y some-older-package@0.0.1 → npx -y tavily-mcp@0.2.22

🔑 MCP server 'tavily' requires an API key
   Environment variable: TAVILY_API_KEY
   Description: Tavily API key for web search (get from https://app.tavily.com)
_ test_unset_variable_keeps_the_existing_server[unset-morphllm-fast-apply-MORPH_API_KEY] _
tests/cli/test_mcp_honest_results.py:316: in test_unset_variable_keeps_the_existing_server
    assert install(name) is False
           ^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:292: in install
    return install_mcp.install_mcp_server(
src/superclaude/cli/install_mcp.py:1258: in install_mcp_server
    api_key = prompt_for_api_key(
src/superclaude/cli/install_mcp.py:728: in prompt_for_api_key
    if click.confirm(f"   Would you like to set {env_var} now?", default=True):
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:279: in no_question
    pytest.fail("the installer asked a question")
E   Failed: the installer asked a question
----------------------------- Captured stdout call -----------------------------
📦 Installing MCP server: morphllm-fast-apply
   ♻️  Re-registering morphllm-fast-apply: npx -y some-older-package@0.0.1 → npx -y @morphllm/morphmcp

🔑 MCP server 'morphllm-fast-apply' requires an API key
   Environment variable: MORPH_API_KEY
   Description: Morph API key for Fast Apply
__ test_unset_variable_keeps_the_existing_server[empty-tavily-TAVILY_API_KEY] __
tests/cli/test_mcp_honest_results.py:316: in test_unset_variable_keeps_the_existing_server
    assert install(name) is False
           ^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:292: in install
    return install_mcp.install_mcp_server(
src/superclaude/cli/install_mcp.py:1258: in install_mcp_server
    api_key = prompt_for_api_key(
src/superclaude/cli/install_mcp.py:728: in prompt_for_api_key
    if click.confirm(f"   Would you like to set {env_var} now?", default=True):
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:279: in no_question
    pytest.fail("the installer asked a question")
E   Failed: the installer asked a question
----------------------------- Captured stdout call -----------------------------
📦 Installing MCP server: tavily
   ♻️  Re-registering tavily: npx -y some-older-package@0.0.1 → npx -y tavily-mcp@0.2.22

🔑 MCP server 'tavily' requires an API key
   Environment variable: TAVILY_API_KEY
   Description: Tavily API key for web search (get from https://app.tavily.com)
_ test_unset_variable_keeps_the_existing_server[empty-morphllm-fast-apply-MORPH_API_KEY] _
tests/cli/test_mcp_honest_results.py:316: in test_unset_variable_keeps_the_existing_server
    assert install(name) is False
           ^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:292: in install
    return install_mcp.install_mcp_server(
src/superclaude/cli/install_mcp.py:1258: in install_mcp_server
    api_key = prompt_for_api_key(
src/superclaude/cli/install_mcp.py:728: in prompt_for_api_key
    if click.confirm(f"   Would you like to set {env_var} now?", default=True):
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:279: in no_question
    pytest.fail("the installer asked a question")
E   Failed: the installer asked a question
----------------------------- Captured stdout call -----------------------------
📦 Installing MCP server: morphllm-fast-apply
   ♻️  Re-registering morphllm-fast-apply: npx -y some-older-package@0.0.1 → npx -y @morphllm/morphmcp

🔑 MCP server 'morphllm-fast-apply' requires an API key
   Environment variable: MORPH_API_KEY
   Description: Morph API key for Fast Apply
______________________ test_missing_key_is_not_asked_for _______________________
tests/cli/test_mcp_honest_results.py:325: in test_missing_key_is_not_asked_for
    install("tavily")  # the variable is not set
    ^^^^^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:292: in install
    return install_mcp.install_mcp_server(
src/superclaude/cli/install_mcp.py:1258: in install_mcp_server
    api_key = prompt_for_api_key(
src/superclaude/cli/install_mcp.py:728: in prompt_for_api_key
    if click.confirm(f"   Would you like to set {env_var} now?", default=True):
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/cli/test_mcp_honest_results.py:279: in no_question
    pytest.fail("the installer asked a question")
E   Failed: the installer asked a question
----------------------------- Captured stdout call -----------------------------
📦 Installing MCP server: tavily

🔑 MCP server 'tavily' requires an API key
   Environment variable: TAVILY_API_KEY
   Description: Tavily API key for web search (get from https://app.tavily.com)
___________ test_failed_add_after_removal_says_the_old_entry_is_gone ___________
tests/cli/test_mcp_honest_results.py:343: in test_failed_add_after_removal_says_the_old_entry_is_gone
    assert "the old registration is gone" in output
E   assert 'the old registration is gone' in '📦 Installing MCP server: tavily\n   ♻️  Re-registering tavily: npx -y some-older-package@0.0.1 → npx -y tavily-mcp@0....ERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22\n   ❌ Failed to install tavily: add failed\n'
___________________ test_dry_run_names_the_missing_variable ____________________
tests/cli/test_mcp_honest_results.py:364: in test_dry_run_names_the_missing_variable
    assert "TAVILY_API_KEY is not set" in result.output
E   assert 'TAVILY_API_KEY is not set' in '📦 Installing MCP server: tavily\n[DRY RUN] Would request TAVILY_API_KEY during installation; no prompt or key change ...ETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22\nSuccessfully previewed 1 MCP server(s).\n'
E    +  where '📦 Installing MCP server: tavily\n[DRY RUN] Would request TAVILY_API_KEY during installation; no prompt or key change ...ETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22\nSuccessfully previewed 1 MCP server(s).\n' = <Result okay>.output
_ test_key_from_the_environment_never_reaches_a_command[real-tavily-TAVILY_API_KEY] _
tests/cli/test_mcp_honest_results.py:379: in test_key_from_the_environment_never_reaches_a_command
    assert not any(MADE_UP in element for cmd in keyed.commands for element in cmd)
E   assert not True
E    +  where True = any(<generator object test_key_from_the_environment_never_reaches_a_command.<locals>.<genexpr> at 0x767e5aa2c4a0>)
_ test_key_from_the_environment_never_reaches_a_command[real-morphllm-fast-apply-MORPH_API_KEY] _
tests/cli/test_mcp_honest_results.py:379: in test_key_from_the_environment_never_reaches_a_command
    assert not any(MADE_UP in element for cmd in keyed.commands for element in cmd)
E   assert not True
E    +  where True = any(<generator object test_key_from_the_environment_never_reaches_a_command.<locals>.<genexpr> at 0x767e5ba27060>)
_________________ test_expansion_not_proven_registers_nothing __________________
tests/cli/test_mcp_honest_results.py:392: in test_expansion_not_proven_registers_nothing
    assert install("tavily") is False
E   AssertionError: assert True is False
E    +  where True = install('tavily')
----------------------------- Captured stdout call -----------------------------
📦 Installing MCP server: tavily

🔑 MCP server 'tavily' requires an API key
   Environment variable: TAVILY_API_KEY
   Description: Tavily API key for web search (get from https://app.tavily.com)
   ✅ TAVILY_API_KEY already set in environment
   Running: claude mcp add --transport stdio --scope user tavily -e TAVILY_API_KEY=*** -e DEFAULT_PARAMETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22
   ✅ Successfully installed: tavily
_____ test_replaced_typed_key_is_reported[typed-key-tavily-TAVILY_API_KEY] _____
tests/cli/test_mcp_honest_results.py:419: in test_replaced_typed_key_is_reported
    assert "the stored key was replaced by a reference to" in output
E   assert 'the stored key was replaced by a reference to' in '📦 Installing MCP server: tavily\n   ♻️  Re-registering tavily: npx -y some-older-package@0.0.1 → npx -y tavily-mcp@0....ARAMETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22\n   ✅ Successfully installed: tavily\n'
_ test_replaced_typed_key_is_reported[typed-key-morphllm-fast-apply-MORPH_API_KEY] _
tests/cli/test_mcp_honest_results.py:419: in test_replaced_typed_key_is_reported
    assert "the stored key was replaced by a reference to" in output
E   AssertionError: assert 'the stored key was replaced by a reference to' in '📦 Installing MCP server: morphllm-fast-apply\n   ♻️  Re-registering morphllm-fast-apply: npx -y some-older-package@0....phllm-fast-apply -e MORPH_API_KEY=*** -- npx -y @morphllm/morphmcp\n   ✅ Successfully installed: morphllm-fast-apply\n'
______ test_replaced_typed_key_is_reported[unknown-tavily-TAVILY_API_KEY] ______
tests/cli/test_mcp_honest_results.py:425: in test_replaced_typed_key_is_reported
    assert "if the older registration held a typed key" in output
E   assert 'if the older registration held a typed key' in '📦 Installing MCP server: tavily\n   ♻️  Re-registering tavily: npx -y some-older-package@0.0.1 → npx -y tavily-mcp@0....ARAMETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22\n   ✅ Successfully installed: tavily\n'
_ test_replaced_typed_key_is_reported[unknown-morphllm-fast-apply-MORPH_API_KEY] _
tests/cli/test_mcp_honest_results.py:425: in test_replaced_typed_key_is_reported
    assert "if the older registration held a typed key" in output
E   AssertionError: assert 'if the older registration held a typed key' in '📦 Installing MCP server: morphllm-fast-apply\n   ♻️  Re-registering morphllm-fast-apply: npx -y some-older-package@0....phllm-fast-apply -e MORPH_API_KEY=*** -- npx -y @morphllm/morphmcp\n   ✅ Successfully installed: morphllm-fast-apply\n'
@@ raw 202-219 sha256=ed70582c9357818003d52f3723fa79b520ffd9ff88ae40ea3fdc70b8957527ac
=========================== short test summary info ============================
FAILED tests/cli/test_mcp_honest_results.py::test_unset_variable_registers_nothing[tavily-TAVILY_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_unset_variable_registers_nothing[morphllm-fast-apply-MORPH_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_unset_variable_keeps_the_existing_server[unset-tavily-TAVILY_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_unset_variable_keeps_the_existing_server[unset-morphllm-fast-apply-MORPH_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_unset_variable_keeps_the_existing_server[empty-tavily-TAVILY_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_unset_variable_keeps_the_existing_server[empty-morphllm-fast-apply-MORPH_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_missing_key_is_not_asked_for
FAILED tests/cli/test_mcp_honest_results.py::test_failed_add_after_removal_says_the_old_entry_is_gone
FAILED tests/cli/test_mcp_honest_results.py::test_dry_run_names_the_missing_variable
FAILED tests/cli/test_mcp_honest_results.py::test_key_from_the_environment_never_reaches_a_command[real-tavily-TAVILY_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_key_from_the_environment_never_reaches_a_command[real-morphllm-fast-apply-MORPH_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_expansion_not_proven_registers_nothing
FAILED tests/cli/test_mcp_honest_results.py::test_replaced_typed_key_is_reported[typed-key-tavily-TAVILY_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_replaced_typed_key_is_reported[typed-key-morphllm-fast-apply-MORPH_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_replaced_typed_key_is_reported[unknown-tavily-TAVILY_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_replaced_typed_key_is_reported[unknown-morphllm-fast-apply-MORPH_API_KEY]
16 failed, 6 passed, 12 deselected, 1 warning in 0.96s
