d79cc5bbbd7c1bf29ee659755c8193497f1a29d4
family pr-monitor-reachability
family watcher-history-cause
family orca-link-counts
family pr-monitor-identifies
family inexact-commands
family unverified-without-command
defect form: a stated fact, count or command in the survey is false or incomplete
search: grep -n -E 'no run log|rotation|25 of the 53|only 3|would be|<folder>|<id>|<date>|was not run' source-survey.md
before:
30:- **Reachable:** yes. `src/superclaude/cli/issue_watch/audit.py` (`AuditLog`, lines 125-158; `_ROTATIONS = 4`, line 109) appends `<state_dir>/audit.jsonl` and keeps rotations `.1` to `.4`; `src/superclaude/cli/issue_watch/cycle.py` writes the `decision` lines (`approved_at`, `approval_event_id`) and `src/superclaude/cli/issue_watch/record.py` keeps the launched and claimed entries in `<state_dir>/dispatch.json` (`STORE_FILE`, line 281). State folders on this host: `~/.local/state/superclaude/issue-watch/{IronClaude,<non-public repository>,IronOrca}/`.
31:- **History depth:** the watcher stores were created on 2026-11-25 (`dispatch.json` `created_at` 14:40:16Z for IronClaude, 14:40:11Z for <non-public repository>, 14:40:04Z for IronOrca), so no older history ever existed. The oldest IronClaude line is in `audit.jsonl.1` at 2026-11-25T14:40:17Z; only one rotation (`.1`) has happened.
coupled sites: the table at the top and each section repeat the same facts
after:
30:- **Reachable:** yes. `src/superclaude/cli/issue_watch/audit.py` (`AuditLog`, lines 125-158; `_ROTATIONS = 4`, line 109) appends `<state_dir>/audit.jsonl` and keeps rotations `.1` to `.4`; `src/superclaude/cli/issue_watch/cycle.py` writes the `decision` lines (`approved_at`, `approval_event_id`) and `src/superclaude/cli/issue_watch/record.py` keeps the launched and claimed entries in `<state_dir>/dispatch.json` (`STORE_FILE`, line 281). State folders on this host: `~/.local/state/superclaude/issue-watch/{IronClaude,<non-public repository>,IronOrca}/`.
31:- **History depth:** the watcher stores were created on 2026-11-25 (`dispatch.json` `created_at` 14:40:16Z for IronClaude, 14:40:11Z for <non-public repository>, 14:40:04Z for IronOrca), so no older history ever existed. The oldest IronClaude line is in `audit.jsonl.1` at 2026-11-25T14:40:17Z; only one rotation (`.1`) has happened.
