# Task 6: checks run by hand on 2026-12-26

All runs used the plan's prefix (throwaway HOME, no cache folder).

1. `uv run pytest tests/cli/test_install_mcp_tavily.py -q`: exit code 0.
2. Change by hand: in `src/superclaude/cli/install_mcp.py` line 75 the text
   `"api_key_env": "TAVILY_API_KEY"` was changed to `"api_key_env": "TAVILY_API_KEY_X"`.
   `tests/cli/test_install_mcp_tavily.py::test_tavily_registry_pins_0_2_22` then gave `1 failed`.
   The file was put back from a copy; its sha256 before the change and after the restore are equal,
   and the whole test file passed again (item 1 was run after the restore).
3. With `TAVILY_API_KEY=made-up-value-1` set, the `--collect-only -q` run over
   `tests/cli/test_install_mcp_tavily.py`, `tests/cli/test_mcp_honest_results.py`,
   `tests/cli/test_install_mcp_cli.py` and `tests/cli/test_install_mcp_registry.py` ended with exit
   code 0, and a case-ignoring count of lines holding `live` in its output was 0.
4. `ruff check` and `ruff format --check` pass on `tests/cli/test_install_mcp_tavily.py`. The import
   of `os` was removed: its only use was the deleted `skipif` line.

Items 2 and 3 were read from the screen; no log file of them was kept.
