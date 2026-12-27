argv: uv run pytest tests/cli/test_install_mcp_cli.py tests/cli/test_mcp_honest_results.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=62 of=70 truncated=no
raw: .dev/evidence/TASK-WF-part04PlanSource-20261227-093200/t1-red-20261227T094924Z-747373b3.log sha256=747373b39fafea3773f0779d0887548bdc358febede259c19b16b82ee25e1a74 bytes=5060 lines=70 redactions=0
@@ raw 3-56 sha256=d600e061d7716a014f9c32034a301a4ec0abcf5e47789979640c4eb828089cb6
=================================== FAILURES ===================================
__________________ test_mcp_list_shows_every_registry_server ___________________
tests/cli/test_install_mcp_cli.py:104: in test_mcp_list_shows_every_registry_server
    assert "recommended" not in result.output.lower()
E   AssertionError: assert 'recommended' not in '📋 available... available\n'
E     
E     'recommended' is contained here:
E        gateway (recommended)                         │
E     ?           +++++++++++
E          │     status: ⬜ not installed                          │
E          │     60+ tools, 98% token reduction, web ui                  │
E          │     install: superclaude mcp --servers airis-mcp-gateway    │...
E     
E     ...Full output truncated, use '-vv' to show
_________________ test_mcp_no_selection_dry_run_prints_choices _________________
tests/cli/test_install_mcp_cli.py:133: in test_mcp_no_selection_dry_run_prints_choices
    assert "recommended" not in result.output.lower()
E   AssertionError: assert 'recommended' not in '1. install ...operation.\n'
E     
E     'recommended' is contained here:
E        gateway (recommended): airis-mcp-gateway; requires docker
E     ?           +++++++++++
E       1. context7: official library documentation and code examples
E       2. playwright: cross-browser e2e testing and automation
E       3. morphllm-fast-apply: fast apply capability for context-aware code modifications (requires morph_api_key)...
E     
E     ...Full output truncated, use '-vv' to show
__________________ test_mcp_menu_server_prompt_has_no_default __________________
tests/cli/test_install_mcp_cli.py:140: in test_mcp_menu_server_prompt_has_no_default
    assert result.exit_code != 0
E   assert 0 != 0
E    +  where 0 = <Result okay>.exit_code
_______________ test_mcp_gateway_is_off_and_does_nothing[False] ________________
tests/cli/test_install_mcp_cli.py:309: in test_mcp_gateway_is_off_and_does_nothing
    assert "off until it is rebuilt against a reviewed version" in result.output
E   AssertionError: assert 'off until it is rebuilt against a reviewed version' in 'Prerequisites not met:\ncurl is required for AIRIS MCP Gateway installation\nDocker must be available and running for AIRIS MCP Gateway\n'
E    +  where 'Prerequisites not met:\ncurl is required for AIRIS MCP Gateway installation\nDocker must be available and running for AIRIS MCP Gateway\n' = <Result SystemExit(1)>.output
________________ test_mcp_gateway_is_off_and_does_nothing[True] ________________
tests/cli/test_install_mcp_cli.py:308: in test_mcp_gateway_is_off_and_does_nothing
    assert result.exit_code == 1, result.output
E   AssertionError: 
E     🚀 Installing AIRIS MCP Gateway (Recommended)
E        This provides 60+ tools through a single endpoint with 98% token reduction.
E     
E     [DRY RUN] Would create /tmp/pytest-of-coder/pytest-4214/test_mcp_gateway_is_off_and_do1/test home/.superclaude/airis-mcp-gateway, download https://raw.githubusercontent.com/agiletec-inc/airis-mcp-gateway/main/docker-compose.dist.yml, create .env, start Docker Compose and register with Claude Code. Docker is required only for actual installation.
E     Successfully previewed 1 MCP server(s).
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
____________ test_mcp_gateway_off_still_installs_the_other_servers _____________
tests/cli/test_install_mcp_cli.py:322: in test_mcp_gateway_off_still_installs_the_other_servers
    assert any(
E   assert False
E    +  where False = any(<generator object test_mcp_gateway_off_still_installs_the_other_servers.<locals>.<genexpr> at 0x7a52840ca500>)
@@ raw 63-70 sha256=0314ce52df45bbfee01818283a78223a3d4349fc5c2317f184c050992528e774
=========================== short test summary info ============================
FAILED tests/cli/test_install_mcp_cli.py::test_mcp_list_shows_every_registry_server
FAILED tests/cli/test_install_mcp_cli.py::test_mcp_no_selection_dry_run_prints_choices
FAILED tests/cli/test_install_mcp_cli.py::test_mcp_menu_server_prompt_has_no_default
FAILED tests/cli/test_install_mcp_cli.py::test_mcp_gateway_is_off_and_does_nothing[False]
FAILED tests/cli/test_install_mcp_cli.py::test_mcp_gateway_is_off_and_does_nothing[True]
FAILED tests/cli/test_install_mcp_cli.py::test_mcp_gateway_off_still_installs_the_other_servers
6 failed, 103 passed, 1 warning in 2.72s
