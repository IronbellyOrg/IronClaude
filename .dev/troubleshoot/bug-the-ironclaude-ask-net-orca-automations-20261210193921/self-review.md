# Self-review of the merged fix proposal (Wave 4 step 4)

**Reviewer**: troubleshoot-analyst, lens self-review; persisted by parent on receipt
**Raw verdict**: PASS → merge sanity outcome `OK`
**Target**: adversarial/merged-output.md

## Findings (non-blocking revision findings)

- R1 Tests: pin `net.PROMPT` equal to today's full string (net.py:22-25), not only "contains RELAY_SEND".
- R2 Existing tests that break are unnamed: `store.observe` positional callers at tests/asks/test_asks.py:163, 175, 176, 181, 192, 193, 204, 225, 495 and tests/paid/test_terminal_asks_real.py:692 (give `excluded` an empty default); `payload_of` (tests/asks/test_asks.py:44-56) has no `ask_coverage` key, so a literal `payload["ask_coverage"].get(...)` raises KeyError → check() returns 0 and breaks test at :241-244.
- R3 Read `excluded_rows` defensively: a non-dict `ask_coverage` raises AttributeError, which check() does not catch (relay.py:215) → process exit 1 = "nothing to relay" (against WORKER-CONTRACT.md:157). Mirror relay.py:70-73.
- R4 row_id is set only at creation (store.py:115) and never updated (:127-134); an ask first seen as `orca:<dispatch>` and later excluded as `transcript:<sid>` would not match → closed as reply_observed. Consider matching on the session id inside ask_id.
- R5 `_tab_map` lists every non-hidden file in `<state>/ccsession/orca-tabs/` (probes.py:1008-1033); nothing removes them. If closed tabs are never cleaned, the stale exclusion almost never applies and the bug stays; if open sessions are missing, open idle terminals get excluded.
- R6 Update docstrings store.py:13-14 and :94-97 for `coverage_excluded`; only readers check `== "pending"` (store.py:77, :141). `closed_unanswered` (store.py:14) is the wrong label (reserved for writers that know).
- R7 Name the new "excluded" fields (TranscriptTail models.py:228, :244; SessionRow :256, :281) with defaults; keep the `Ask coverage unknown` prefix at report.py:412 (relay.COVERAGE_MARK relay.py:31; tests/sweep/test_report.py:759); a worker running the exact command during a long reply-less stretch is also exempted (acceptable, state it).
- R8 `coverage_excluded` stops an ask being pending without a human record, so the owner-approved contract change must also qualify WORKER-CONTRACT.md:150 (or state at :157 that it means "no longer tracked, not settled").

## Checked

store.py, relay.py, net.py in full; classify.py:1030-1119; probes.py:900-1040; report.py:400-415, :899-1029; sweep/asks.py:320-374; WORKER-CONTRACT.md:136-163; tests/sweep/test_cli_contract.py:1035-1065; tests/asks/test_asks.py:44-56, :134-269; greps for observe( callers, resolution values and models fields.

## Parent follow-up measurement (N14, after this review)

R5 measured: `~/.local/state/ccsession/orca-tabs/` holds 1128 files back to 2026-11-03 (1122 older than 6 h), and 30 of the 75 stale unknown rows have a tab file naming them. Change 3 as merged ("stale and not entries") would leave those 30 rows unknown, so the gate would still never close. This turns R5 into a concrete wrong outcome for Change 3 as written; the parent amends Change 3 (see merged-output.md "Amendment") rather than shipping it.
