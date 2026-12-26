argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.84PT9AnRXg PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=267 of=274 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/t2-failing-20261226T130510Z-ebb67279.log sha256=ebb67279873608507d2d613543ae3eab6e5bbfb7ad9689311e263e39123c5c62 bytes=17658 lines=274 redactions=0
@@ raw 2-259 sha256=12dc2cf3cb139d09ab9fe0f63f34f0c243588325b2d37173c98804059d4d8891
=================================== FAILURES ===================================
_____________________ test_unhealthy_gateway_is_a_failure ______________________
tests/cli/test_mcp_honest_results.py:69: in test_unhealthy_gateway_is_a_failure
    assert install_mcp.install_airis_gateway() is False
E   assert True is False
E    +  where True = <function install_airis_gateway at 0x7b3a1c7cc720>()
E    +    where <function install_airis_gateway at 0x7b3a1c7cc720> = install_mcp.install_airis_gateway
----------------------------- Captured stdout call -----------------------------

🚀 Installing AIRIS MCP Gateway (Recommended)
   This provides 60+ tools through a single endpoint with 98% token reduction.

Docker is available
   📁 Installation directory: /tmp/pytest-of-coder/pytest-2756/test_unhealthy_gateway_is_a_fa0/home/.superclaude/airis-mcp-gateway
   📥 Downloading docker-compose configuration...
   📥 Downloading MCP server configuration...
   📝 Creating .env file with default configuration...
   ✅ Created .env file at /tmp/pytest-of-coder/pytest-2756/test_unhealthy_gateway_is_a_fa0/home/.superclaude/airis-mcp-gateway/.env
   💡 Edit /tmp/pytest-of-coder/pytest-2756/test_unhealthy_gateway_is_a_fa0/home/.superclaude/airis-mcp-gateway/.env to customize settings (e.g., add TAVILY_API_KEY)
   🐳 Starting AIRIS MCP Gateway containers...
   ✅ Gateway containers started
   🔍 Checking gateway health...
   ⏳ Waiting for gateway to start (attempt 1/6)...
   ⏳ Waiting for gateway to start (attempt 2/6)...
   ⏳ Waiting for gateway to start (attempt 3/6)...
   ⏳ Waiting for gateway to start (attempt 4/6)...
   ⏳ Waiting for gateway to start (attempt 5/6)...
   📝 Registering with Claude Code...
   ✅ Registered with Claude Code

✅ AIRIS MCP Gateway installed successfully!

📁 Installed to: /tmp/pytest-of-coder/pytest-2756/test_unhealthy_gateway_is_a_fa0/home/.superclaude/airis-mcp-gateway

📖 Next steps:
   • Health check: curl http://localhost:9400/health
   • Web UI: http://localhost:9400
   • Manage: cd /tmp/pytest-of-coder/pytest-2756/test_unhealthy_gateway_is_a_fa0/home/.superclaude/airis-mcp-gateway && docker compose logs -f
   • Documentation: https://github.com/agiletec-inc/airis-mcp-gateway
----------------------------- Captured stderr call -----------------------------
   ❌ Error downloading mcp-config.json: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-2756/test_unhealthy_gateway_is_a_fa0/home/.superclaude/airis-mcp-gateway/mcp-config.json'
   ⚠️  Gateway may still be starting. Check with: curl http://localhost:9400/health
____________________ test_unregistered_gateway_is_a_failure ____________________
tests/cli/test_mcp_honest_results.py:81: in test_unregistered_gateway_is_a_failure
    assert install_mcp.install_airis_gateway() is False
E   assert True is False
E    +  where True = <function install_airis_gateway at 0x7b3a1c7cc720>()
E    +    where <function install_airis_gateway at 0x7b3a1c7cc720> = install_mcp.install_airis_gateway
----------------------------- Captured stdout call -----------------------------

🚀 Installing AIRIS MCP Gateway (Recommended)
   This provides 60+ tools through a single endpoint with 98% token reduction.

Docker is available
   📁 Installation directory: /tmp/pytest-of-coder/pytest-2756/test_unregistered_gateway_is_a0/home/.superclaude/airis-mcp-gateway
   📥 Downloading docker-compose configuration...
   📥 Downloading MCP server configuration...
   📝 Creating .env file with default configuration...
   ✅ Created .env file at /tmp/pytest-of-coder/pytest-2756/test_unregistered_gateway_is_a0/home/.superclaude/airis-mcp-gateway/.env
   💡 Edit /tmp/pytest-of-coder/pytest-2756/test_unregistered_gateway_is_a0/home/.superclaude/airis-mcp-gateway/.env to customize settings (e.g., add TAVILY_API_KEY)
   🐳 Starting AIRIS MCP Gateway containers...
   ✅ Gateway containers started
   🔍 Checking gateway health...
   ✅ Gateway is healthy
   📝 Registering with Claude Code...

✅ AIRIS MCP Gateway installed successfully!

📁 Installed to: /tmp/pytest-of-coder/pytest-2756/test_unregistered_gateway_is_a0/home/.superclaude/airis-mcp-gateway

📖 Next steps:
   • Health check: curl http://localhost:9400/health
   • Web UI: http://localhost:9400
   • Manage: cd /tmp/pytest-of-coder/pytest-2756/test_unregistered_gateway_is_a0/home/.superclaude/airis-mcp-gateway && docker compose logs -f
   • Documentation: https://github.com/agiletec-inc/airis-mcp-gateway
----------------------------- Captured stderr call -----------------------------
   ❌ Error downloading mcp-config.json: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-2756/test_unregistered_gateway_is_a0/home/.superclaude/airis-mcp-gateway/mcp-config.json'
   ⚠️  Registration warning: something else went wrong
______ test_already_exists_with_another_address_is_a_failure[another-url] ______
tests/cli/test_mcp_honest_results.py:112: in test_already_exists_with_another_address_is_a_failure
    assert install_mcp.install_airis_gateway() is False
E   assert True is False
E    +  where True = <function install_airis_gateway at 0x7b3a1c7cc720>()
E    +    where <function install_airis_gateway at 0x7b3a1c7cc720> = install_mcp.install_airis_gateway
----------------------------- Captured stdout call -----------------------------

🚀 Installing AIRIS MCP Gateway (Recommended)
   This provides 60+ tools through a single endpoint with 98% token reduction.

Docker is available
   📁 Installation directory: /tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth0/home/.superclaude/airis-mcp-gateway
   📥 Downloading docker-compose configuration...
   📥 Downloading MCP server configuration...
   📝 Creating .env file with default configuration...
   ✅ Created .env file at /tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth0/home/.superclaude/airis-mcp-gateway/.env
   💡 Edit /tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth0/home/.superclaude/airis-mcp-gateway/.env to customize settings (e.g., add TAVILY_API_KEY)
   🐳 Starting AIRIS MCP Gateway containers...
   ✅ Gateway containers started
   🔍 Checking gateway health...
   ✅ Gateway is healthy
   📝 Registering with Claude Code...
   ✅ Already registered with Claude Code

✅ AIRIS MCP Gateway installed successfully!

📁 Installed to: /tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth0/home/.superclaude/airis-mcp-gateway

📖 Next steps:
   • Health check: curl http://localhost:9400/health
   • Web UI: http://localhost:9400
   • Manage: cd /tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth0/home/.superclaude/airis-mcp-gateway && docker compose logs -f
   • Documentation: https://github.com/agiletec-inc/airis-mcp-gateway
----------------------------- Captured stderr call -----------------------------
   ❌ Error downloading mcp-config.json: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth0/home/.superclaude/airis-mcp-gateway/mcp-config.json'
_____ test_already_exists_with_another_address_is_a_failure[another-type] ______
tests/cli/test_mcp_honest_results.py:112: in test_already_exists_with_another_address_is_a_failure
    assert install_mcp.install_airis_gateway() is False
E   assert True is False
E    +  where True = <function install_airis_gateway at 0x7b3a1c7cc720>()
E    +    where <function install_airis_gateway at 0x7b3a1c7cc720> = install_mcp.install_airis_gateway
----------------------------- Captured stdout call -----------------------------

🚀 Installing AIRIS MCP Gateway (Recommended)
   This provides 60+ tools through a single endpoint with 98% token reduction.

Docker is available
   📁 Installation directory: /tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth1/home/.superclaude/airis-mcp-gateway
   📥 Downloading docker-compose configuration...
   📥 Downloading MCP server configuration...
   📝 Creating .env file with default configuration...
   ✅ Created .env file at /tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth1/home/.superclaude/airis-mcp-gateway/.env
   💡 Edit /tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth1/home/.superclaude/airis-mcp-gateway/.env to customize settings (e.g., add TAVILY_API_KEY)
   🐳 Starting AIRIS MCP Gateway containers...
   ✅ Gateway containers started
   🔍 Checking gateway health...
   ✅ Gateway is healthy
   📝 Registering with Claude Code...
   ✅ Already registered with Claude Code

✅ AIRIS MCP Gateway installed successfully!

📁 Installed to: /tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth1/home/.superclaude/airis-mcp-gateway

📖 Next steps:
   • Health check: curl http://localhost:9400/health
   • Web UI: http://localhost:9400
   • Manage: cd /tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth1/home/.superclaude/airis-mcp-gateway && docker compose logs -f
   • Documentation: https://github.com/agiletec-inc/airis-mcp-gateway
----------------------------- Captured stderr call -----------------------------
   ❌ Error downloading mcp-config.json: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-2756/test_already_exists_with_anoth1/home/.superclaude/airis-mcp-gateway/mcp-config.json'
____________ test_already_exists_without_a_user_entry_is_a_failure _____________
tests/cli/test_mcp_honest_results.py:125: in test_already_exists_without_a_user_entry_is_a_failure
    assert install_mcp.install_airis_gateway() is False
E   assert True is False
E    +  where True = <function install_airis_gateway at 0x7b3a1c7cc720>()
E    +    where <function install_airis_gateway at 0x7b3a1c7cc720> = install_mcp.install_airis_gateway
----------------------------- Captured stdout call -----------------------------

🚀 Installing AIRIS MCP Gateway (Recommended)
   This provides 60+ tools through a single endpoint with 98% token reduction.

Docker is available
   📁 Installation directory: /tmp/pytest-of-coder/pytest-2756/test_already_exists_without_a_0/home/.superclaude/airis-mcp-gateway
   📥 Downloading docker-compose configuration...
   📥 Downloading MCP server configuration...
   📝 Creating .env file with default configuration...
   ✅ Created .env file at /tmp/pytest-of-coder/pytest-2756/test_already_exists_without_a_0/home/.superclaude/airis-mcp-gateway/.env
   💡 Edit /tmp/pytest-of-coder/pytest-2756/test_already_exists_without_a_0/home/.superclaude/airis-mcp-gateway/.env to customize settings (e.g., add TAVILY_API_KEY)
   🐳 Starting AIRIS MCP Gateway containers...
   ✅ Gateway containers started
   🔍 Checking gateway health...
   ✅ Gateway is healthy
   📝 Registering with Claude Code...
   ✅ Already registered with Claude Code

✅ AIRIS MCP Gateway installed successfully!

📁 Installed to: /tmp/pytest-of-coder/pytest-2756/test_already_exists_without_a_0/home/.superclaude/airis-mcp-gateway

📖 Next steps:
   • Health check: curl http://localhost:9400/health
   • Web UI: http://localhost:9400
   • Manage: cd /tmp/pytest-of-coder/pytest-2756/test_already_exists_without_a_0/home/.superclaude/airis-mcp-gateway && docker compose logs -f
   • Documentation: https://github.com/agiletec-inc/airis-mcp-gateway
----------------------------- Captured stderr call -----------------------------
   ❌ Error downloading mcp-config.json: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-2756/test_already_exists_without_a_0/home/.superclaude/airis-mcp-gateway/mcp-config.json'
__________________ test_unknown_lookup_is_not_a_registration ___________________
tests/cli/test_mcp_honest_results.py:133: in test_unknown_lookup_is_not_a_registration
    assert install_mcp.install_airis_gateway() is False
E   assert True is False
E    +  where True = <function install_airis_gateway at 0x7b3a1c7cc720>()
E    +    where <function install_airis_gateway at 0x7b3a1c7cc720> = install_mcp.install_airis_gateway
----------------------------- Captured stdout call -----------------------------

🚀 Installing AIRIS MCP Gateway (Recommended)
   This provides 60+ tools through a single endpoint with 98% token reduction.

Docker is available
   📁 Installation directory: /tmp/pytest-of-coder/pytest-2756/test_unknown_lookup_is_not_a_r0/home/.superclaude/airis-mcp-gateway
   📥 Downloading docker-compose configuration...
   📥 Downloading MCP server configuration...
   📝 Creating .env file with default configuration...
   ✅ Created .env file at /tmp/pytest-of-coder/pytest-2756/test_unknown_lookup_is_not_a_r0/home/.superclaude/airis-mcp-gateway/.env
   💡 Edit /tmp/pytest-of-coder/pytest-2756/test_unknown_lookup_is_not_a_r0/home/.superclaude/airis-mcp-gateway/.env to customize settings (e.g., add TAVILY_API_KEY)
   🐳 Starting AIRIS MCP Gateway containers...
   ✅ Gateway containers started
   🔍 Checking gateway health...
   ✅ Gateway is healthy
   📝 Registering with Claude Code...
   ✅ Already registered with Claude Code

✅ AIRIS MCP Gateway installed successfully!

📁 Installed to: /tmp/pytest-of-coder/pytest-2756/test_unknown_lookup_is_not_a_r0/home/.superclaude/airis-mcp-gateway

📖 Next steps:
   • Health check: curl http://localhost:9400/health
   • Web UI: http://localhost:9400
   • Manage: cd /tmp/pytest-of-coder/pytest-2756/test_unknown_lookup_is_not_a_r0/home/.superclaude/airis-mcp-gateway && docker compose logs -f
   • Documentation: https://github.com/agiletec-inc/airis-mcp-gateway
----------------------------- Captured stderr call -----------------------------
   ❌ Error downloading mcp-config.json: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-2756/test_unknown_lookup_is_not_a_r0/home/.superclaude/airis-mcp-gateway/mcp-config.json'
___________ test_project_entry_does_not_hide_a_different_user_entry ____________
tests/cli/test_mcp_honest_results.py:153: in test_project_entry_does_not_hide_a_different_user_entry
    assert install_mcp.install_airis_gateway() is False
E   assert True is False
E    +  where True = <function install_airis_gateway at 0x7b3a1c7cc720>()
E    +    where <function install_airis_gateway at 0x7b3a1c7cc720> = install_mcp.install_airis_gateway
----------------------------- Captured stdout call -----------------------------

🚀 Installing AIRIS MCP Gateway (Recommended)
   This provides 60+ tools through a single endpoint with 98% token reduction.

Docker is available
   📁 Installation directory: /tmp/pytest-of-coder/pytest-2756/test_project_entry_does_not_hi0/home/.superclaude/airis-mcp-gateway
   📥 Downloading docker-compose configuration...
   📥 Downloading MCP server configuration...
   📝 Creating .env file with default configuration...
   ✅ Created .env file at /tmp/pytest-of-coder/pytest-2756/test_project_entry_does_not_hi0/home/.superclaude/airis-mcp-gateway/.env
   💡 Edit /tmp/pytest-of-coder/pytest-2756/test_project_entry_does_not_hi0/home/.superclaude/airis-mcp-gateway/.env to customize settings (e.g., add TAVILY_API_KEY)
   🐳 Starting AIRIS MCP Gateway containers...
   ✅ Gateway containers started
   🔍 Checking gateway health...
   ✅ Gateway is healthy
   📝 Registering with Claude Code...
   ✅ Already registered with Claude Code

✅ AIRIS MCP Gateway installed successfully!

📁 Installed to: /tmp/pytest-of-coder/pytest-2756/test_project_entry_does_not_hi0/home/.superclaude/airis-mcp-gateway

📖 Next steps:
   • Health check: curl http://localhost:9400/health
   • Web UI: http://localhost:9400
   • Manage: cd /tmp/pytest-of-coder/pytest-2756/test_project_entry_does_not_hi0/home/.superclaude/airis-mcp-gateway && docker compose logs -f
   • Documentation: https://github.com/agiletec-inc/airis-mcp-gateway
----------------------------- Captured stderr call -----------------------------
   ❌ Error downloading mcp-config.json: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-2756/test_project_entry_does_not_hi0/home/.superclaude/airis-mcp-gateway/mcp-config.json'
@@ raw 266-274 sha256=a5da435aec5e0bc42372ae9d8757fee360a588da9751687da1b2946d50bfceae
=========================== short test summary info ============================
FAILED tests/cli/test_mcp_honest_results.py::test_unhealthy_gateway_is_a_failure
FAILED tests/cli/test_mcp_honest_results.py::test_unregistered_gateway_is_a_failure
FAILED tests/cli/test_mcp_honest_results.py::test_already_exists_with_another_address_is_a_failure[another-url]
FAILED tests/cli/test_mcp_honest_results.py::test_already_exists_with_another_address_is_a_failure[another-type]
FAILED tests/cli/test_mcp_honest_results.py::test_already_exists_without_a_user_entry_is_a_failure
FAILED tests/cli/test_mcp_honest_results.py::test_unknown_lookup_is_not_a_registration
FAILED tests/cli/test_mcp_honest_results.py::test_project_entry_does_not_hide_a_different_user_entry
7 failed, 1 passed, 1 warning in 13.95s
