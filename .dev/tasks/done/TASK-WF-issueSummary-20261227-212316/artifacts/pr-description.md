## Summary

Part 4 of 4 of the audit clean-up of the small Python packages: `superclaude.contracts` and the architecture lint.

- **Progress check:** a changed plan or source is reported whenever the ledger has a task record, not only after a start line. Task records with no recorded plan hash are now reported as unreadable.
- **Architecture lint:** a file it cannot read, decode or parse is a violation (a byte order mark is still accepted). It also flags functions, unpacked assignment targets and roadmap entity patterns. `make lint-architecture` still gives it `src/superclaude/cli/` only.
- **Constant registry:** the comments now say that no runtime module reads the constants and that the lint does.

This part removes, moves or merges no file.

Refs IronbellyOrg/IronClaude#1776

## Findings, one line each

Part 1 (pull request 2035):

- C-0704: fixed (89f860c99b)
- C-0707: fixed (89f860c99b)
- C-0708: fixed (89f860c99b)
- C-0004: fixed (89f860c99b)
- C-1163: fixed (89f860c99b)
- C-0737: fixed (89f860c99b)
- C-0992: not a defect; the statement itself reads "No forbidden src/superclaude read or run instruction found in the refs that were checked"
- C-1002: not a defect; the statement itself reads "No secrets were found"

Part 2 (pull request 2042):

- C-0741: fixed (ae5ee2a2fb)
- C-0742: fixed (ae5ee2a2fb)
- C-0743: fixed (ae5ee2a2fb)
- C-0744: fixed (ae5ee2a2fb)
- C-0745: fixed (ae5ee2a2fb)
- C-0746: fixed (ae5ee2a2fb)
- C-0740: not a defect since pull request 1993; `src/superclaude/execution/__init__.py:14` at 38aa6cdf41 passes `current_branch`
- C-1221: open: removal waits for the owner's decision that the old execution engine is retired
- C-1222: open: removal waits for the owner's decision that the old execution engine is retired
- C-0870: open: removal waits for the owner's decision that the old execution engine is retired

Part 3 (pull request 2050):

- C-0756: two unused helpers removed and the docstrings corrected (d688229002). `SelfCheckProtocol.HALLUCINATION_RED_FLAGS` is kept, not fixed: it is public through the `superclaude` import and outside code could read it
- C-0757: fixed (d688229002)
- C-0758: fixed (d688229002, e74d03a731)
- C-0871: fixed for `pm_agent` only (d688229002)
- C-0873: fixed for `pm_agent` only (d688229002)

Part 4 (this pull request):

- C-0738: kept: no runtime module reads the registry, and lint Check 11 guards it; the comments now say so
- C-0739: fixed (commit: pending)
- C-0846: fixed (commit: pending)
- C-0847: fixed (commit: pending)

## Known notes

- The issue allows the outcomes "fixed", "not a defect" or "follow-up issue". The "open" lines and the kept lines, including the kept constant list, are a departure: no follow-up issues are filed.
- A lint run over all of `src/superclaude` reports four scripts of the iteration planning skill that bind their own `THRESHOLDS`; that rule is not new, and Check 11 does not scan them.
- `docs/designs/issue-watcher.md` still says the lint has three rules.

Open the pull request with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`.
