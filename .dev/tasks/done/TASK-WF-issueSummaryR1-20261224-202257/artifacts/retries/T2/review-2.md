04f3eaff65ee1377050d20abfe077ee99c5a1ea7 c17b6d35055f5e28480192c5c09b72863856dcd9

**Earlier blocking findings**

F1.1 resolved
F1.2 resolved

- F1.1 resolved. The reserve is now checked again before the full `task-list` call, and a skip is recorded (`src/superclaude/cli/sweep/probes.py:2334-2337`). It is tested at `tests/sweep/test_read_order.py:210`.
- F1.2 resolved. A skipped later page of a Run not yet tied to the project now adds the unnamed row and marks the result as cut off (`src/superclaude/cli/sweep/probes.py:2227-2235`, `:2278-2279`). It is tested at `tests/sweep/test_read_order.py:223`.

**Acceptance criteria**

- **T2.AC1 (ordering and reserved time, with its tests): met.** `src/superclaude/cli/sweep/commands.py:562-578`, `:626-637`; `src/superclaude/cli/sweep/probes.py:2243-2256`, `:2321-2337`, `:2473-2475`, `:2547`; `tests/sweep/test_read_order.py:152`, `:162`.
- **T2.AC2 (old behaviour and other callers keep working): met.** `src/superclaude/cli/sweep/probes.py:211`, `:321`, `:2240-2244`; `src/superclaude/cli/sweep/module.py:281`.
- **T2.AC3 (launch path unchanged): met.** `src/superclaude/cli/sweep/commands.py:581`, `:708`; `src/superclaude/cli/sweep/module.py:281`.

F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/sweep/probes.py:2278 anchor=src/superclaude/cli/sweep/probes.py:2261 chk=n,y,n,n family=comment-accuracy fix=reword the comment to "a call of this Run was stopped by the time budget" first=A2 origin=fix-induced: The comment says "a later page was skipped", but the condition is also true when the first `worker-list` call gets no time because the whole budget is spent. This can only happen to a Run the reserve never holds back that is not tied to the project. The report then carries two rows named `orca worker-list (ledger Run)`, one saying "orca unavailable" and one giving the time budget. It is a small wording fault in a rare case.
