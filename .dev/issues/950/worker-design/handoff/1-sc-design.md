# Handoff 1: /sc:design (issue 950)

- Command: /sc:design .dev/issues/950/worker-spec/merged-requirements.md --type architecture --format spec --unattended --report-dir .dev/issues/950/worker-design
- Task ID: task_09823f49e69a   Dispatch ID: ctx_374cde83a3f8
- worker_status: succeeded
- Deliverable: .dev/issues/950/worker-design/design-report.md (12 sections: scope, verified structure, components K1-K11, interfaces, data model, decision logic and 14 scenarios, installer and tests, failure modes, work packages W0-W7, traceability, owner decisions, verification status)
- Contract: .dev/issues/950/worker-design/return-contract.yaml
- Key findings: tests/cli/test_install_hooks.py:999 breaks once Stop is registered; the installer also deploys into every eval HOME (hook_adapter.py:183), so the hook must write nothing without ORCA_TERMINAL_HANDLE; W1 ships a log-only skeleton first to capture the hook-shell facts the design could not observe.
- Applied message IDs: none new in this dispatch (no coordinator mail arrived).
- Not done: no code, no approval, no commit or push; second work item (answer delivery to an idle worker) is a boundary sketch only.
- Next Command: none; next step is the WC-5 report (worker_done).
