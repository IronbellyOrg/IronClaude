# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T19:11:25Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1699
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1699
- access: mcp

## Resolved symbols

- src/superclaude/cli/sweep/probes.py: _orca_reads (2152), _read_shows (2464), collect (2596), _tail_from_bytes (1079), Budget (201)
- src/superclaude/cli/sweep/commands.py: build_context (around 567), _publish_latest reason "latest.json is locked" (437)
- src/superclaude/cli/sweep/classify.py: _settled (138), _rule_silent (417), _replying (328), progress_of (1102)
- src/superclaude/cli/sweep/models.py: SweepContext (157), TranscriptTail (260), SessionRow (304)
- src/superclaude/cli/sweep/report.py: _wait_age_s (206), _open_asks (355)
- src/superclaude/cli/sweep/ledger.py: entry_recent (111), build_ledger (363)
- src/superclaude/cli/coord_watch/pending.py: _accept (254), deliver (442)
- src/superclaude/cli/coord_watch/changes.py: detect (285), _own_work (261)
- src/superclaude/cli/coord_watch/observation.py: _ended (276), _unread_rows (324)

## Dependents

- _orca_reads is called by collect; collect by src/superclaude/cli/sweep/module.py (collect_step) and the run command.
- SweepContext is built positionally in src/superclaude/cli/sweep/commands.py (build_context) and by tests; the new field goes last with a default.
- _settled is used only inside classify.py.
- TranscriptTail is built in probes.py (_tail_from_bytes, _transcript) and by tests; the new field has a default.
- _accept is called by deliver (twice) and by tests/coord_watch/test_pending.py.
- _wait_age_s is called by _waiting_a; _open_asks by _asks and to_json.

## Pre-check

9 tasks checked: every named file exists and every named symbol resolves; no dependent of a touched symbol is missing from the tasks.
