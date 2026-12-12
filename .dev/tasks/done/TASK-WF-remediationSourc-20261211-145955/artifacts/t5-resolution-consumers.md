# T5.AC3: search for code that reads or lists ask resolutions

Search (Grep over `src/`, run 2026-12-11 for Task 5): `reply_observed|coverage_excluded|"resolution"|'resolution'`.

Result: no consumer of the ask ledger's resolution outside `src/superclaude/cli/asks/store.py` (the producer: lines of `observe`, `needs_relay`, `pending_relays`). The other hits are unrelated modules:

- `src/superclaude/cli/review/merge_cmd.py:52` and `src/superclaude/pr_submit/conflicts.py:114,1398,1456`: a `resolution` field of a review finding and of a PR conflict record, not the ask ledger.
- `src/superclaude/cli/sweep/classify.py:1100`, `src/superclaude/cli/sweep/models.py:250,294`, `src/superclaude/cli/sweep/report.py:915`: the `ask_coverage_excluded` field of this plan (a sweep row flag, not a ledger resolution).
- `src/superclaude/core/WORKER-CONTRACT.md:150,157`: the contract sentences of Task 1.

Also searched: `store.observe` has one production caller, `_scan` in `src/superclaude/cli/asks/relay.py:316` (keyword arguments; Task 6 adds `excluded`). The return value of `observe` is not read there, so the new `"excluded"` key changes no caller.
