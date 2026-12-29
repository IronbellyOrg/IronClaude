# Task

Keep an unsafe session id away from every state file name

Files: `src/superclaude/hooks/scripts/freshness-user-prompt.sh`, `src/superclaude/hooks/scripts/freshness-session-start.sh`, `src/superclaude/hooks/scripts/freshness-pre-edit.sh`, `src/superclaude/hooks/scripts/freshness-post-read.sh`, `src/superclaude/hooks/scripts/freshness-subagent-stop.sh`, `src/superclaude/hooks/scripts/auggie-flag-clear.sh`.

The unsafe test is the pattern of `src/superclaude/hooks/scripts/freshness-subagent-start.sh:16-18` (`""|*[!A-Za-z0-9._-]*`). That model overwrites the id variable with `unknown`; this is right in four of the six scripts and wrong in `freshness-pre-edit.sh` and `freshness-post-read.sh`, which are described separately below. A missing id stays `unknown`, as today. For an unsafe id:

- Counters use the file name `unknown`: the turn counter, the last prompt time and the background agent count in `freshness-user-prompt.sh` (lines 30, 48, 62); the three seeded counters and the last prompt time read in `freshness-session-start.sh` (lines 19-22, 77); the background agent count in `freshness-subagent-stop.sh` (line 11).
- The reminder blocks are skipped: `freshness-user-prompt.sh:134-192` and `freshness-session-start.sh:132-142`.
- `auggie-flag-clear.sh` exits 0 before line 24.
- The read recorder `freshness-post-read.sh` exits 0 before any write (before the counter file at line 31 and before the append at line 53). It never stores an unsafe id's read under `unknown` or any other name.
- The edit check `freshness-pre-edit.sh` keeps the raw id for its lookup (lines 64-71) and for its log row; only the name of its tool-call counter file (line 39) uses `unknown`. An unsafe id therefore never matches a read stored under `unknown`.

Constraints:
- "Unsafe id" in this plan: a session id that is empty or holds any character outside `[A-Za-z0-9._-]`. "The four unsafe test ids" are `a/b`, `../../x`, `a b` (with a space) and the empty id. A missing id is not unsafe; it stays `unknown`, as today.
- An unsafe id gets no shared safe name for reads. For an id such as `a/b`, on a host with `flock`, today's recorder writes nothing and the later edit is refused; recording such a read under a shared name would allow the edit, which is a guard refusing less.
- Change only the files a task names. A further file needs the coordinator's yes first, and it is written into the sub-issue text under "Extra files" before it is changed; stop and ask, naming the file.
- No plugin file changes. The plugin copies of `freshness-subagent-stop.sh` and `auggie-flag-clear.sh` stay as they are and are recorded as differing (Task 5).
- `src/superclaude/hooks/scripts/freshness-subagent-start.sh` and `src/superclaude/hooks/hooks.json` are not changed.

Acceptance criteria:
- The case body of `auggie-flag-clear.sh` (the tool name prefixes at line 23) is unchanged.
