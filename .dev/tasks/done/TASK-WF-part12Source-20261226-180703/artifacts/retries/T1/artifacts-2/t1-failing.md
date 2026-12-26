argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.CAuTcJCyF2 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/tmp/tmp.V1DVCogc91/src pytest tests/cli/test_mcp_honest_results.py -k reregister_line --tb=no -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=18 of=25 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261226-180703/t1-failing-20261226T182124Z-2f08409c.log sha256=2f08409c17e577bb2431169003cdf2856dcf356d120ae900cba2352208a699fb bytes=2658 lines=25 redactions=0
@@ raw 8-25 sha256=25403746acb5f30eacb85f0d9b3bebdcfa714a4e64ac488c3dd0162fed0e82de
=========================== short test summary info ============================
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_typed_values[real-tavily-TAVILY_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_typed_values[real-morphllm-fast-apply-MORPH_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_typed_values[dry-run-tavily-TAVILY_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_typed_values[dry-run-morphllm-fast-apply-MORPH_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_the_known_package_readable[real-tavily-mcp@latest]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_the_known_package_readable[real-tavily-mcp]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_the_known_package_readable[dry-run-tavily-mcp@latest]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_the_known_package_readable[dry-run-tavily-mcp]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_what_the_installer_does_not_recognise[real]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_what_the_installer_does_not_recognise[dry-run]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_a_reference_and_hides_the_value_beside_it[real]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_a_reference_and_hides_the_value_beside_it[dry-run]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_a_typed_header_value[real]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_a_typed_header_value[dry-run]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_shows_only_the_host_of_another_address[real]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_shows_only_the_host_of_another_address[dry-run]
16 failed, 46 deselected, 1 warning in 8.13s
