| Path | Category | Reason |
|---|---|---|
| src/superclaude/cli/sweep/asks.py | touched | `detect_asks` currently returns open asks by record-derived ID; the proposal would collapse repeated questions within a session. |
| src/superclaude/cli/sweep/report.py | touched | `_open_asks`, `_asks`, and `to_json` build the report and relay payload, which need to identify stale questions. |
| src/superclaude/cli/sweep/contract.py | touched | `CONSUMED_FIELDS` names the sweep payload fields used by the relay, so it may need to include a new stale-status field. |
| src/superclaude/cli/asks/relay.py | touched | `check` and `send` use pending ledger rows, so the relay needs to keep stale questions out of sending. |
| src/superclaude/cli/asks/store.py | touched | `observe` and `pending_relays` maintain delivery by ask ID; they may need changes to prevent old pending IDs or later repeats from being sent. |
| tests/sweep/test_asks.py | touched | The issue names this test for repeated-question extraction, and it already checks record-derived IDs and matching questions. |
| tests/asks/test_asks.py | touched | The issue names this test for relay and stale-session checks; it already exercises the relay and ledger with a fake sweep. |
| tests/sweep/test_report.py | touched | The tests inspect the asks table and JSON payload, making this the existing place to check stale reporting. |
| tests/sweep/test_relay_contract.py | touched | The test checks `CONSUMED_FIELDS` against a real sweep payload and passes that payload to the relay, so it is relevant if stale status crosses that boundary. |
| tests/asks/test_module_relay.py | touched | This test covers the engine module's relay path, which should also avoid sending stale or repeated questions. |
| tests/sweep/fixtures/repeated-ask.jsonl | touched | The proposed reproduction calls for a transcript fixture containing a question repeated after automated prompts. |
| tests/sweep/test_terminal_ask.py | wording-pin-test | `ASKS_HEADING` quotes `## Asks waiting for the owner` and uses it to extract the report section; a heading change would affect the test. |
| docs/developer-guide/coordinator-standing-interface.md | wording-pin-doc | The guide says the relay sends each unrelayed ask once, without the proposed stale-session exception. |
| docs/developer-guide/orchestration-cli-internals.md | wording-pin-doc | The relay description says it sends each unrelayed ask once, without the proposed stale-session exception. |
| docs/user-guide/cli-groups.md | wording-pin-doc | The `relay` row says `--send` relays each unrelayed ask once, without the proposed stale-session exception. |