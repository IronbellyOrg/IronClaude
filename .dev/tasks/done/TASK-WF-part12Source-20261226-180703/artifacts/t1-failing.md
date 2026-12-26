argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.dllC2oUfaU PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py -k reregister_line --tb=short --show-capture=no -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=206 of=213 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261226-180703/t1-failing-20261226T183159Z-fffeb80d.log sha256=fffeb80d7fabf0f0900b295a46067047706fdf0b788cd269b9290727550f2dad bytes=15995 lines=213 redactions=0
@@ raw 2-187 sha256=ddc046a6fed3c3cf4f635abcb198ed9848969ea20a97214a0ae1dc7b82bebabb
=================================== FAILURES ===================================
_____ test_reregister_line_hides_typed_values[real-tavily-TAVILY_API_KEY] ______
tests/cli/test_mcp_honest_results.py:511: in test_reregister_line_hides_typed_values
    assert "<TYPED_A>" not in output
E   assert '<TYPED_A>' not in '📦 Installin...ode starts\n'
E     
E     '<TYPED_A>' is contained here:
E       Y_API_KEY=<TYPED_A> --api-key <TYPED_A> <TYPED_B> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          Running: claude mcp add --transport stdio --scope user tavily -e TAVILY_API_KEY=*** -e DEFAULT_PARAMETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22
E          ✅ Successfully installed: tavily
E          🔑 if the older registration held a typed key, the stored key was replaced by a reference to TAVILY_API_KEY
E          🔑 keep TAVILY_API_KEY exported wherever Claude Code starts
_ test_reregister_line_hides_typed_values[real-morphllm-fast-apply-MORPH_API_KEY] _
tests/cli/test_mcp_honest_results.py:511: in test_reregister_line_hides_typed_values
    assert "<TYPED_A>" not in output
E   AssertionError: assert '<TYPED_A>' not in '📦 Installin...ode starts\n'
E     
E     '<TYPED_A>' is contained here:
E       H_API_KEY=<TYPED_A> --api-key <TYPED_A> <TYPED_B> → npx -y @morphllm/morphmcp
E     ?           +++++++++
E          Running: claude mcp add --transport stdio --scope user morphllm-fast-apply -e MORPH_API_KEY=*** -- npx -y @morphllm/morphmcp
E          ✅ Successfully installed: morphllm-fast-apply
E          🔑 if the older registration held a typed key, the stored key was replaced by a reference to MORPH_API_KEY
E          🔑 keep MORPH_API_KEY exported wherever Claude Code starts
____ test_reregister_line_hides_typed_values[dry-run-tavily-TAVILY_API_KEY] ____
tests/cli/test_mcp_honest_results.py:511: in test_reregister_line_hides_typed_values
    assert "<TYPED_A>" not in output
E   AssertionError: assert '<TYPED_A>' not in '📦 Installin...cp@0.2.22)\n'
E     
E     '<TYPED_A>' is contained here:
E       Y_API_KEY=<TYPED_A> --api-key <TYPED_A> <TYPED_B> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          [DRY RUN] Would re-register tavily (npx -y tavily-mcp@0.0.1 -e TAVILY_API_KEY=<TYPED_A> --api-key <TYPED_A> <TYPED_B> → npx -y tavily-mcp@0.2.22)
_ test_reregister_line_hides_typed_values[dry-run-morphllm-fast-apply-MORPH_API_KEY] _
tests/cli/test_mcp_honest_results.py:511: in test_reregister_line_hides_typed_values
    assert "<TYPED_A>" not in output
E   AssertionError: assert '<TYPED_A>' not in '📦 Installin.../morphmcp)\n'
E     
E     '<TYPED_A>' is contained here:
E       H_API_KEY=<TYPED_A> --api-key <TYPED_A> <TYPED_B> → npx -y @morphllm/morphmcp
E     ?           +++++++++
E          [DRY RUN] Would re-register morphllm-fast-apply (npx -y @morphllm/morphmcp@0.0.1 -e MORPH_API_KEY=<TYPED_A> --api-key <TYPED_A> <TYPED_B> → npx -y @morphllm/morphmcp)
_ test_reregister_line_keeps_the_known_package_readable[real-tavily-mcp@latest] _
tests/cli/test_mcp_honest_results.py:533: in test_reregister_line_keeps_the_known_package_readable
    assert "<TYPED_B>" not in output
E   assert '<TYPED_B>' not in '📦 Installin...ode starts\n'
E     
E     '<TYPED_B>' is contained here:
E       cp@latest <TYPED_B> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          Running: claude mcp add --transport stdio --scope user tavily -e TAVILY_API_KEY=*** -e DEFAULT_PARAMETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22
E          ✅ Successfully installed: tavily
E          🔑 if the older registration held a typed key, the stored key was replaced by a reference to TAVILY_API_KEY
E          🔑 keep TAVILY_API_KEY exported wherever Claude Code starts
____ test_reregister_line_keeps_the_known_package_readable[real-tavily-mcp] ____
tests/cli/test_mcp_honest_results.py:533: in test_reregister_line_keeps_the_known_package_readable
    assert "<TYPED_B>" not in output
E   assert '<TYPED_B>' not in '📦 Installin...ode starts\n'
E     
E     '<TYPED_B>' is contained here:
E       avily-mcp <TYPED_B> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          Running: claude mcp add --transport stdio --scope user tavily -e TAVILY_API_KEY=*** -e DEFAULT_PARAMETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22
E          ✅ Successfully installed: tavily
E          🔑 if the older registration held a typed key, the stored key was replaced by a reference to TAVILY_API_KEY
E          🔑 keep TAVILY_API_KEY exported wherever Claude Code starts
_ test_reregister_line_keeps_the_known_package_readable[real-tavily-mcp@0.0.1 npx@10.2.0] _
tests/cli/test_mcp_honest_results.py:533: in test_reregister_line_keeps_the_known_package_readable
    assert "<TYPED_B>" not in output
E   assert '<TYPED_B>' not in '📦 Installin...ode starts\n'
E     
E     '<TYPED_B>' is contained here:
E       px@10.2.0 <TYPED_B> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          Running: claude mcp add --transport stdio --scope user tavily -e TAVILY_API_KEY=*** -e DEFAULT_PARAMETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22
E          ✅ Successfully installed: tavily
E          🔑 if the older registration held a typed key, the stored key was replaced by a reference to TAVILY_API_KEY
E          🔑 keep TAVILY_API_KEY exported wherever Claude Code starts
_ test_reregister_line_keeps_the_known_package_readable[dry-run-tavily-mcp@latest] _
tests/cli/test_mcp_honest_results.py:533: in test_reregister_line_keeps_the_known_package_readable
    assert "<TYPED_B>" not in output
E   AssertionError: assert '<TYPED_B>' not in '📦 Installin...cp@0.2.22)\n'
E     
E     '<TYPED_B>' is contained here:
E       cp@latest <TYPED_B> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          [DRY RUN] Would re-register tavily (npx -y tavily-mcp@latest <TYPED_B> → npx -y tavily-mcp@0.2.22)
__ test_reregister_line_keeps_the_known_package_readable[dry-run-tavily-mcp] ___
tests/cli/test_mcp_honest_results.py:533: in test_reregister_line_keeps_the_known_package_readable
    assert "<TYPED_B>" not in output
E   AssertionError: assert '<TYPED_B>' not in '📦 Installin...cp@0.2.22)\n'
E     
E     '<TYPED_B>' is contained here:
E       avily-mcp <TYPED_B> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          [DRY RUN] Would re-register tavily (npx -y tavily-mcp <TYPED_B> → npx -y tavily-mcp@0.2.22)
_ test_reregister_line_keeps_the_known_package_readable[dry-run-tavily-mcp@0.0.1 npx@10.2.0] _
tests/cli/test_mcp_honest_results.py:533: in test_reregister_line_keeps_the_known_package_readable
    assert "<TYPED_B>" not in output
E   AssertionError: assert '<TYPED_B>' not in '📦 Installin...cp@0.2.22)\n'
E     
E     '<TYPED_B>' is contained here:
E       px@10.2.0 <TYPED_B> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          [DRY RUN] Would re-register tavily (npx -y tavily-mcp@0.0.1 npx@10.2.0 <TYPED_B> → npx -y tavily-mcp@0.2.22)
____ test_reregister_line_hides_what_the_installer_does_not_recognise[real] ____
tests/cli/test_mcp_honest_results.py:554: in test_reregister_line_hides_what_the_installer_does_not_recognise
    assert "<TYPED_A>" not in output
E   assert '<TYPED_A>' not in '📦 Installin...ode starts\n'
E     
E     '<TYPED_A>' is contained here:
E       g tavily: <TYPED_A> -y some-older-package@0.0.1 tavily-mcp@<TYPED_B> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          Running: claude mcp add --transport stdio --scope user tavily -e TAVILY_API_KEY=*** -e DEFAULT_PARAMETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22
E          ✅ Successfully installed: tavily
E          🔑 if the older registration held a typed key, the stored key was replaced by a reference to TAVILY_API_KEY
E          🔑 keep TAVILY_API_KEY exported wherever Claude Code starts
__ test_reregister_line_hides_what_the_installer_does_not_recognise[dry-run] ___
tests/cli/test_mcp_honest_results.py:554: in test_reregister_line_hides_what_the_installer_does_not_recognise
    assert "<TYPED_A>" not in output
E   AssertionError: assert '<TYPED_A>' not in '📦 Installin...cp@0.2.22)\n'
E     
E     '<TYPED_A>' is contained here:
E       g tavily: <TYPED_A> -y some-older-package@0.0.1 tavily-mcp@<TYPED_B> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          [DRY RUN] Would re-register tavily (<TYPED_A> -y some-older-package@0.0.1 tavily-mcp@<TYPED_B> → npx -y tavily-mcp@0.2.22)
__ test_reregister_line_keeps_a_reference_and_hides_the_value_beside_it[real] __
tests/cli/test_mcp_honest_results.py:578: in test_reregister_line_keeps_a_reference_and_hides_the_value_beside_it
    assert "<TYPED_A>" not in output
E   assert '<TYPED_A>' not in '📦 Installin...ode starts\n'
E     
E     '<TYPED_A>' is contained here:
E       --api-key=<TYPED_A> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          Running: claude mcp add --transport stdio --scope user tavily -e TAVILY_API_KEY=*** -e DEFAULT_PARAMETERS={"search_depth":"basic","max_results":10} -- npx -y tavily-mcp@0.2.22
E          ✅ Successfully installed: tavily
E          🔑 if the older registration held a typed key, the stored key was replaced by a reference to TAVILY_API_KEY
E          🔑 keep TAVILY_API_KEY exported wherever Claude Code starts
_ test_reregister_line_keeps_a_reference_and_hides_the_value_beside_it[dry-run] _
tests/cli/test_mcp_honest_results.py:578: in test_reregister_line_keeps_a_reference_and_hides_the_value_beside_it
    assert "<TYPED_A>" not in output
E   AssertionError: assert '<TYPED_A>' not in '📦 Installin...cp@0.2.22)\n'
E     
E     '<TYPED_A>' is contained here:
E       --api-key=<TYPED_A> → npx -y tavily-mcp@0.2.22
E     ?           +++++++++
E          [DRY RUN] Would re-register tavily (npx -y tavily-mcp@0.0.1 ${TAVILY_API_KEY} TAVILY_API_KEY=${TAVILY_API_KEY} --api-key=${TAVILY_API_KEY} --api-key=<TYPED_A> → npx -y tavily-mcp@0.2.22)
____________ test_reregister_line_hides_a_typed_header_value[real] _____________
tests/cli/test_mcp_honest_results.py:600: in test_reregister_line_hides_a_typed_header_value
    assert "<TYPED_A>" not in output
E   AssertionError: assert '<TYPED_A>' not in '📦 Installin...d: litellm\n'
E     
E     '<TYPED_A>' is contained here:
E       y: Bearer <TYPED_A> x-other: <TYPED_B> → http://ibcore:4000/mcp/ x-litellm-api-key: Bearer ${LITELLM_API_KEY}
E     ?           +++++++++
E          Running: claude mcp add --transport http --scope user litellm http://ibcore:4000/mcp/ --header x-litellm-api-key: Bearer ${LITELLM_API_KEY}
E          ✅ Successfully installed: litellm
___________ test_reregister_line_hides_a_typed_header_value[dry-run] ___________
tests/cli/test_mcp_honest_results.py:600: in test_reregister_line_hides_a_typed_header_value
    assert "<TYPED_A>" not in output
E   AssertionError: assert '<TYPED_A>' not in '📦 Installin..._API_KEY})\n'
E     
E     '<TYPED_A>' is contained here:
E       y: Bearer <TYPED_A> x-other: <TYPED_B> → http://ibcore:4000/mcp/ x-litellm-api-key: Bearer ${LITELLM_API_KEY}
E     ?           +++++++++
E          [DRY RUN] Would re-register litellm (http://ibcore:4000/mcp/ x-litellm-api-key: Bearer <TYPED_A> x-other: <TYPED_B> → http://ibcore:4000/mcp/ x-litellm-api-key: Bearer ${LITELLM_API_KEY})
______ test_reregister_line_shows_only_the_host_of_another_address[real] _______
tests/cli/test_mcp_honest_results.py:619: in test_reregister_line_shows_only_the_host_of_another_address
    assert "<TYPED_A>" not in output
E   AssertionError: assert '<TYPED_A>' not in '📦 Installin...d: litellm\n'
E     
E     '<TYPED_A>' is contained here:
E       ps://user:<TYPED_A>@other.example:8443/mcp/<TYPED_B>?key=<TYPED_B> x-litellm-api-key: Bearer ${LITELLM_API_KEY} → http://ibcore:4000/mcp/ x-litellm-api-key: Bearer ${LITELLM_API_KEY}
E     ?           +++++++++
E          Running: claude mcp add --transport http --scope user litellm http://ibcore:4000/mcp/ --header x-litellm-api-key: Bearer ${LITELLM_API_KEY}
E          ✅ Successfully installed: litellm
_____ test_reregister_line_shows_only_the_host_of_another_address[dry-run] _____
tests/cli/test_mcp_honest_results.py:619: in test_reregister_line_shows_only_the_host_of_another_address
    assert "<TYPED_A>" not in output
E   AssertionError: assert '<TYPED_A>' not in '📦 Installin..._API_KEY})\n'
E     
E     '<TYPED_A>' is contained here:
E       ps://user:<TYPED_A>@other.example:8443/mcp/<TYPED_B>?key=<TYPED_B> x-litellm-api-key: Bearer ${LITELLM_API_KEY} → http://ibcore:4000/mcp/ x-litellm-api-key: Bearer ${LITELLM_API_KEY}
E     ?           +++++++++
E          [DRY RUN] Would re-register litellm (https://user:<TYPED_A>@other.example:8443/mcp/<TYPED_B>?key=<TYPED_B> x-litellm-api-key: Bearer ${LITELLM_API_KEY} → http://ibcore:4000/mcp/ x-litellm-api-key: Bearer ${LITELLM_API_KEY})
@@ raw 194-213 sha256=e13fc0194edf8313a7884c9c7b231061048adba89acc03c9996b5b3ea97a69d5
=========================== short test summary info ============================
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_typed_values[real-tavily-TAVILY_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_typed_values[real-morphllm-fast-apply-MORPH_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_typed_values[dry-run-tavily-TAVILY_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_typed_values[dry-run-morphllm-fast-apply-MORPH_API_KEY]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_the_known_package_readable[real-tavily-mcp@latest]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_the_known_package_readable[real-tavily-mcp]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_the_known_package_readable[real-tavily-mcp@0.0.1 npx@10.2.0]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_the_known_package_readable[dry-run-tavily-mcp@latest]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_the_known_package_readable[dry-run-tavily-mcp]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_the_known_package_readable[dry-run-tavily-mcp@0.0.1 npx@10.2.0]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_what_the_installer_does_not_recognise[real]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_what_the_installer_does_not_recognise[dry-run]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_a_reference_and_hides_the_value_beside_it[real]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_keeps_a_reference_and_hides_the_value_beside_it[dry-run]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_a_typed_header_value[real]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_hides_a_typed_header_value[dry-run]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_shows_only_the_host_of_another_address[real]
FAILED tests/cli/test_mcp_honest_results.py::test_reregister_line_shows_only_the_host_of_another_address[dry-run]
18 failed, 46 deselected, 1 warning in 1.16s
