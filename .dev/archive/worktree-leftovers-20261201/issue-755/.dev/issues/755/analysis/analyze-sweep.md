# Analyze: sweep, observe and the worker contract (issue 755)

Depth: deep. Tools: Grep and Read (codegraph and auggie not used in this pass; recorded as the fallback). Checked at origin/integration 2eba2d81f.

## Scope

- `src/superclaude/cli/sweep/probes.py`
- `src/superclaude/cli/sweep/ledger.py`
- `src/superclaude/cli/observe/commands.py`, `observe/adapter.py`
- `src/superclaude/hooks/scripts/run-ledger-record.sh`
- `src/superclaude/core/WORKER-CONTRACT.md`
- `tests/skills/test_worker_contract.py`

## Findings

1. **Policy gap is open (the core of the issue).** `WORKER-CONTRACT.md` has no rule on when a coordinator creates, reuses or switches a Run. The only Run wording is "one Run inbox" at line 110. No `run-current`, `run-list`, `run-create` or `run-use` text is in the file. Severity: High (it is the cause of the split inbox).
2. **Test pinning is absent.** `tests/skills/test_worker_contract.py` pins rules through `RULE_PHRASES` (table starts line 25) and has no Run-rule phrase. A new rule needs a phrase entry plus a negative case (copy the contract to a tmp path without the preflight sentence and expect failure), following the file's existing pattern.
3. **Sweep probes are single-Run.** `probes.py:49-60` allows 10 Orca templates; only `run-current` names a Run; `worker-list` and `task-list` take one `--run`. No message read exists. Changing it means adding templates and updating the "10 templates, 7 verbs (NFR-014)" pin.
4. **Run ledger is new and partly closes the visibility gap.** `ledger.py:310-347` `build_ledger` reads `run-list`, `worktree list`, per-Run `task-list` and `worker-list`; the hook `run-ledger-record.sh` adds a new Run id on `run-create` or `worker-start`. It never reads messages and never binds, so the unread-question failure stays possible.
5. **Observer is single-Run by design.** `observe/commands.py:75` and `:491` need `--run <runId>`; looping over Runs is not done. `observe/adapter.py:43-44` mentions `run-use` and `run-create` as things it never runs.
6. **External blocker.** Reading another Run's messages from an unbound session is refused by Orca (`consumer_fenced`). No change in this repo removes that; the options remain an Orca change, a one-Run-per-project rule, or sweeps that take turns binding.
7. **Unknowns.** Whether `run-use` loses queued messages is untested; it needs a throwaway project and an owner grant. The owner's decision on the three Runs (`run_c6c0e8864967`, `run_3c5063203944`, `run_71871571be85`) is not recorded in the repo.

## Blast radius of the likely change

- Contract edit: `src/superclaude/core/WORKER-CONTRACT.md` and its installed copy; `tests/skills/test_worker_contract.py`; possibly a mirror under `plugins/superclaude/` (run `make sync-dev`, `make verify-sync`).
- Optional sweep change: `probes.py` allowlist and its tests; `observe/commands.py` loop.

## Recommendation

Decide the Run policy first (owner), then write the contract rule and its test. Treat the sweep and observer changes as follow-ups that depend on that decision and on whether Orca offers a read-only cross-Run peek.
