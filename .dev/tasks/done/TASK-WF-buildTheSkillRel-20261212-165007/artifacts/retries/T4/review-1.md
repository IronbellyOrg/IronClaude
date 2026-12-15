start sha: e8cd9cb005e18e793f04d5d79467b07fdb2569bb
review 1-1 (prompt-1-1.md): T4.AC2 and AC4 met; AC1, AC3, AC5 unmet; blocking F1.1 (cmd_open placeholder deleted, open exited 127), F1.2 (state run logs wiped), F1.3 (tag-present only lightweight), F1.4 (no-write helper missed worktree); advisory F1.5 (before tests always use the stub), F1.6 (locale), F1.7 (ls-remote failure).
fix pass 1: restored cmd_open, new all-subcommand test, per-run log checks, annotated tag case, worktree ban, LC_ALL=C, ls_remote_failed. 108 passed, 1 skipped.
