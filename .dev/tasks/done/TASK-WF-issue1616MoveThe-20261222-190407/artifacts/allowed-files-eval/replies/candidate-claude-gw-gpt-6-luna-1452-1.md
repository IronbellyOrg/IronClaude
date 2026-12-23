| Path | Category | Reason |
|---|---|---|
| `src/superclaude/cli/sweep/asks.py` | touched | The issue proposes deduplicating repeated questions per session here; `detect_asks` currently returns asks identified by individual record IDs. |
| `src/superclaude/cli/sweep/models.py` | touched | `AskEvidence` carries ask data into the report and relay, so it may need session-activity or stale status to support the requested behavior. |
| `src/superclaude/cli/sweep/probes.py` | touched | The probe calls `detect_asks` and has the transcript’s last-record timestamp, which is relevant to deciding whether the session has been idle too long. |
| `src/superclaude/cli/sweep/report.py` | touched | This file renders the ask list and serializes asks into sweep output; the issue requires stale asks to be reported instead of relayed. |
| `src/superclaude/cli/asks/relay.py` | touched | `send` relays pending asks; the issue explicitly requires stale asks to be skipped here. |
| `src/superclaude/cli/asks/store.py` | touched | The issue calls for checking whether the relay ledger prevents resending after reinstall; this file defines how asks are recorded and selected for relay. |
| `tests/sweep/test_asks.py` | touched | This test file covers ask extraction and is the stated location for a repeated-question regression test. |
| `tests/sweep/test_report.py` | touched | It tests the sweep report, which must show stale asks as requested. |
| `tests/asks/test_asks.py` | touched | It tests ask-ledger and relay behavior, including whether an ask is sent, making it the relevant location for stale-skip and repeat-send regressions. |
| `docs/user-guide/orchestrator-mode.md` | wording-pin-doc | The search found user-facing descriptions of the relay sending each ask to the coordinator; those descriptions may need to distinguish stale asks that are reported but not relayed. |
| `docs/developer-guide/coordinator-standing-interface.md` | wording-pin-doc | The search found the statement that the relay sends each unrelayed ask once; the new per-session deduplication and stale-session rule may make that description incomplete. |