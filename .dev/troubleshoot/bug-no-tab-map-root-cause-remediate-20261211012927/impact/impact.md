---
status: partial
caller: sc-troubleshoot-protocol
index_state: stale
checked_at: 2026-12-11T01:45:16Z
advisory: false
degraded: [graph:empty, graph:stale]
contract_path: return-contract.yaml
---

## Summary

The two shell functions are not in the code graph (it indexes no bash), so every row below comes from Grep and is a lead only. `orca_tab_session` has one caller, the `--orca-tab-session` dispatch at ccsession:939. `session_saved` has four callers, all in the same file (580, 767, 794, 2501). No test names either function directly; one unrelated test name contains the words "session saved".

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| orca_tab_session | ccsession:744-775 | 1/1 | 0/0 | 0 | no |
| session_saved | ccsession:411-414 | 4/4 | 0/0 | 0 | no |

## How to read this

Rows locate code and are not citations until marked call-site-verified. An empty list never proves there are no dependents. While advisory is true, nothing here may change a severity, gate or verdict (it is false in this run).

## Degraded and fallbacks

- graph:empty: codegraph_search returned nothing for orca_tab_session and an unrelated test and file for session_saved; Grep was used.
- graph:stale: the index predates this session's edits in the checkout.
