cec8b576016d8e2e41faaf7984a3f082552f71c3
family=doc-parity
defect form: a summary row of the 7-day rule that names fewer exceptions than run-ledger.md:16 and entry_recent
command: grep -n -F -e "live worktree" -- docs/user-guide/orchestrator-mode.md docs/user-guide/run-ledger.md
before: docs/user-guide/orchestrator-mode.md:53:| `--run <id>` | the Run bound to this terminal; with none bound, the Runs of th|docs/user-guide/run-ledger.md:16:- **7-day cutoff.** Each Run the build lists carries `last_active_at`: the latest of th|
coupled sites: docs/user-guide/orchestrator-mode.md:53 (the row), docs/user-guide/run-ledger.md:16 (the full rule)
after: docs/user-guide/orchestrator-mode.md:53 docs/user-guide/run-ledger.md:16  (both rows name both exceptions)
