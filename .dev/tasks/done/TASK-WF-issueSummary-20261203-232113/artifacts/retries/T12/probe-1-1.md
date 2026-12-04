dd9b9c0d3bf1a67aee0ef1e2c29d7e0111b68c5e
family: runbook-step5-status, runbook-missing-commands, ac2-reason-table-key, first-run-read-count
command: grep -n -E "approvers_source|read it once per run|issue-watch status --config" docs/designs/issue-watcher-setup.md
before: lines 221, 258 (status command) and no reason-table hit.
after: the status command of step 5 is gone, line 221 names three reads, three reason rows name the key.
