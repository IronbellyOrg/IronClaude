5f6155e02617087491bc5e3f16ffd9b7248389a1
family: run-prefix-missing
defect form: a pytest command that a record of this package gives as sent to the coordinator lacks the prefix and options the plan's Constraints require for every pytest run on this machine
command: grep -n -e 'uv run' ./artifacts/t4-earlier-parts.md ./artifacts/t6-acceptance.md ./artifacts/t6-notes.md
before:
./artifacts/t4-earlier-parts.md:18:uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest tests/cli/test_install_hooks.py -q -p no:cacheprovider
./artifacts/t6-acceptance.md:13:TAVILY_API_KEY=made-up-value-1 uv run pytest tests/cli -k "mcp or gateway or codegraph" -q
./artifacts/t6-notes.md:5:1. `uv run pytest tests/cli/test_install_mcp_tavily.py -q`: exit code 0.
coupled sites: ./artifacts/t6-acceptance.md:13 (the command sent; edited, and the corrected command is sent to the coordinator again). ./artifacts/t6-acceptance.md:9-10 (the words about a throwaway HOME; edited with it). ./artifacts/t6-notes.md:5 and :14 name criteria commands that the worker itself ran with the prefix (line 3 of that file says so); not edited. ./artifacts/t4-earlier-parts.md:18 carries the prefix; its file is in tests/cli but the deselected test is in another file, so no --deselect is needed there; not edited.
after:
after: ./artifacts/t4-earlier-parts.md:18:uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest tests/cli/test_install_hooks.py -q -p no:cacheprovider
after: ./artifacts/t6-acceptance.md:14:TAVILY_API_KEY=made-up-value-1 uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest tests/cli -k "mcp or gateway or codegraph" -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
after: ./artifacts/t6-acceptance.md:18:`TAVILY_API_KEY=made-up-value-1 uv run pytest tests/cli -k "mcp or gateway or codegraph" -q` and asked
after: ./artifacts/t6-notes.md:5:1. `uv run pytest tests/cli/test_install_mcp_tavily.py -q`: exit code 0.
