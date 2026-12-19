# Wave 1.5 Branch C: semantic restrictions (returned by troubleshoot-analyst, persisted by parent on receipt)

degraded: false (Augment search worked). Entries as returned (source_file:line | quoted text | applies_to):

- src/superclaude/cli/sweep/probes.py:129 | "Budget.__init__ allows 90 seconds in total and 10 seconds per call. By default only that time budget bounds the shows. Every read that is skipped (page cap, an explicit show cap, time) is recorded as an unscanned source with its reason, never dropped silently." | worker-read bounds
- src/superclaude/cli/sweep/probes.py:186 | "total_s: float = 90.0," | Budget default
- src/superclaude/cli/sweep/probes.py:1496 | "The shows start only after every ``worker-list`` is read. With the default ``Budget(shows=None)`` the show allowance is sized from the workers the Runs hold, so only the 90-second time budget bounds the shows" | _orca_reads
- src/superclaude/cli/sweep/probes.py:1501 | "Only a worker whose list row has a path inside the project scope is read. A Run is trusted when it is bound, named with ``--run`` (``from_ledger`` false) or tied (it holds an admitted worker); the source rows of an untrusted ledger Run are never committed." | tie rule for ledger Runs
- src/superclaude/cli/asks/relay.py:39 | "The sweep's own budget is 90 s. This is its hard cap ... SWEEP_TIMEOUT_S = 110" | ask relay assumes 90 s
- src/superclaude/cli/sweep/module.py:386 | "cadence_s=300.0, timeout_s=100.0," | sweep module timeout
- src/superclaude/cli/coord_watch/module.py:127 | "timeout_s=60.0,  # 100 (sweep) + 60 + 30 overhead = 190 s of the 240 s tick" | coord_watch timeout
- src/superclaude/cli/engine/registry.py:19 | "TICK_BUDGET_S = 240.0" / "TICK_OVERHEAD_S = 30.0" | tick limits
- tests/engine/test_registry_modules.py:62 | "assert total == 190.0 <= registry.TICK_BUDGET_S" | pins sweep 100 + coord_watch 60 + 30
- tests/sweep/test_probes_allowlist.py:1136 | "assert budget.budget_reason() == \"unscanned: time budget reached (90 s)\"" | pins 90 s text
- tests/sweep/test_probes_allowlist.py:1496 | "assert elapsed == 90.0 and elapsed < 120" | pins collect stop at 90 s
- src/superclaude/cli/sweep/module.py:334 | "if complete is not True: reason = REASON_COVERAGE" | coverage_incomplete
- src/superclaude/cli/sweep/contract.py:60 | "The stability test of Task 5 may remove a path that also varies between two scans of one unchanged state; the pin only says this list is a subset of ``WATCH_CONSUMED_FIELDS`` without ``observed_at``." | allows removing volatile fingerprint fields
- tests/sweep/test_watch_contract.py:155 | "assert quiet <= watch - {\"observed_at\"}" / "assert quiet  # an empty list would make every tick quiet" | fingerprint list pin
- tests/sweep/test_quiet_publication.py:265 | "assert contract.fingerprint(one) == contract.fingerprint(two)" | stability proven only for two fixture scans
- src/superclaude/cli/sweep/commands.py:566 | "with no Orca identity the Orca CLI would pick a terminal from the folder and skip the scope, so take the Run ledger instead" | why cron uses the ledger
- src/superclaude/cli/sweep/scope.py:124 | "A Run with no usable id is kept here; the tie rule of the collection judges it later." | why no-id Runs are kept
- tests/sweep/test_scope.py:185 | "assert ledger_entry_in_scope({\"live_worktree_ids\": []}, scope)  # empty" | pins keeping empty-id Runs
- tests/sweep/test_module_stages.py:470 | "Pinning test: this is what --run does today; a later change must be deliberate." | ledger fallback pin
- src/superclaude/cli/coord_watch/observation.py:241 | "if len(runs) != 1: return _unusable(\"runs\", RUN_MISMATCH)" | exactly one Run
- tests/coord_watch/test_observation.py:143 and tests/coord_watch/test_module.py:154 | zero or two Runs give run_mismatch, no send, no watch.json | pins
- src/superclaude/cli/coord_watch/module.py:52 | "The target is the Run named in the event itself" | send target is the scanned Run
- src/superclaude/cli/asks/relay.py:43 and :237 | "OBJECTIVE_PREFIX = \"COORD-\"" / "Find the one Run whose objective starts with ``COORD-<RepoName>``. Read-only." | existing exactly-one COORD- lookup (ask relay only)

Branch notes (as returned): no comment explains why 90 s; growing the sweep's 100 s module timeout breaks the pinned 190 s sum; the watcher has no COORD- rule and sends to whichever single Run the scan names; the only COORD- lookup is discover_project_run in the ask relay.
