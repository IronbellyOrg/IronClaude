# Readers of the sweep JSON (Task 8 task result)

Found by a search of `src/` and `tests/` for code that parses what `superclaude sweep run` prints (or the `.json` file next to the report): `run_sweep`, `_payload`, `json.loads(result.stdout` and the `report_path`, `schema_version` and `asks` keys.

## Readers in `src/`

- `src/superclaude/cli/asks/relay.py`, `run_sweep` (line 37): the one reader of the JSON on standard output. It reads `asks`, `report_path`, `sources` and `scope`. `src/superclaude/cli/asks/commands.py` (line 53) only passes `relay.run_sweep` through; it does not parse the JSON itself.
- Not readers: `src/superclaude/cli/issue_watch/` (its "sweep" is the issue-watch loop, a different thing, `dispatch.run_sweep`); `src/superclaude/cli/main.py` (only registers `sweep_group`); `src/superclaude/cli/sweep/ledger.py` and `src/superclaude/cli/sweep/commands.py` (the writer, which only dumps the JSON).

## Readers in `tests/`

- `tests/sweep/test_cli_contract.py`: `_run` and `_payload` (the helpers the other sweep test files import), the golden key test, and the JSON-pair tests.
- `tests/sweep/test_report.py`: key-survival, dimension guard, `detail` tests.
- `tests/sweep/test_readonly.py`: reads the published report and its JSON pair.
- `tests/sweep/test_terminal_ask.py`: calls `report.to_json(...)` directly and reads its `asks` list (lines 76, 88, 99 and 105); it does not run the command.
- `tests/sweep/test_ledger_input.py` (11 uses of `json.loads`, `_payload` or `payload[`): imports `_payload` and `_run` from `test_cli_contract.py` and reads the output.
- `tests/sweep/test_project_scope.py` (55 such uses): the same helpers.
- `tests/asks/test_asks.py`: a fake sweep process plus the new real-JSON test, both feeding `relay.run_sweep`.

`tests/sweep/test_asks.py` only tests transcript parsing and is not an output reader.
