# Task 1: the first run of tests/hooks/test_freshness_state.py, before any script change

Log: `./artifacts/t1-red.log` (one run, 2026-12-25; summary at line 390: `32 failed, 22 passed`).
Scripts are under `src/superclaude/hooks/scripts/`. Line numbers are those of the unchanged scripts at commit 62c0bbaaf.

## Failing tests (32) and the cause in today's script

| Test | Cause today |
|---|---|
| `test_litellm_only_prompt_prints_the_reminder` | `freshness-user-prompt.sh:156` accepts only `has("auggie")`, so with only `litellm` no reminder line is printed. |
| `test_litellm_only_resume_creates_the_pending_file` | `freshness-session-start.sh:135` accepts only `has("auggie")`, so line 140 never writes the pending file. |
| `test_warning_with_long_paths_names_both_tools` | `freshness-user-prompt.sh:156`: with only `litellm` the warning block (lines 179-189) is never reached; its texts (182, 184) also name one tool or none. |
| `test_warning_with_short_paths_names_both_tools` | Same as the row above (`freshness-user-prompt.sh:156`, 182). |
| `test_count_ignores_an_m_inside_a_file_name` | `freshness-user-prompt.sh:71`: the pattern `'^.M| M|^M '` matches ` M` inside the file names `a M b` and `x M y`; the note says `dirty=2M/1U`. |
| `test_memory_index_never_shows_the_header_line[description]` | `freshness-session-start.sh:66` shows the first line of the memory file, which is `---`. |
| `test_memory_index_never_shows_the_header_line[description-over-lines]` | Same: `freshness-session-start.sh:66`. |
| `test_memory_index_never_shows_the_header_line[no-description]` | Same: `freshness-session-start.sh:66`. |
| `test_memory_index_never_shows_the_header_line[header-not-closed]` | Same: `freshness-session-start.sh:66`. |
| `test_unsafe_id_read_then_edit_is_refused[dotdot]` | `freshness-post-read.sh:31` builds the counter path from the raw id (it resolves to `.claude/x.txt`), the read is stored at line 53, and `freshness-pre-edit.sh:66-69` finds it: the Edit exits 0. |
| `test_unsafe_id_read_then_edit_is_refused[space]` | Same path: `freshness-post-read.sh:31,53` store the read for `a b`; `freshness-pre-edit.sh:66-69` allows the Edit. |
| `test_unsafe_id_read_then_edit_is_refused[empty]` | Same path: `freshness-post-read.sh:31,53` store the read under the empty id (counter file `.txt`); `freshness-pre-edit.sh:66-69` allows the Edit. |
| `test_dotdot_id_leaves_the_marker_and_the_home_alone[freshness-user-prompt.sh]` | `freshness-user-prompt.sh:48,59`: the last-prompt file path `state/last-prompt-ts/../../x.txt` is the marker; line 59 overwrites it with the time (lines 30, 34 also truncate `x.txt.lock`). |
| `test_dotdot_id_leaves_the_marker_and_the_home_alone[freshness-session-start.sh]` | `freshness-session-start.sh:140` truncates `state/auggie-first-pending/../../x.txt`, which is the marker. |
| `test_dotdot_id_leaves_the_marker_and_the_home_alone[freshness-pre-edit.sh]` | `freshness-pre-edit.sh:39,51` write the tool-call counter `1` into the marker (line 44 truncates `x.txt.lock`). |
| `test_dotdot_id_leaves_the_marker_and_the_home_alone[freshness-post-read.sh]` | `freshness-post-read.sh:31,41` write the tool-call counter `1` into the marker (line 34 truncates `x.txt.lock`). |
| `test_dotdot_id_leaves_the_marker_and_the_home_alone[freshness-subagent-stop.sh]` | `freshness-subagent-stop.sh:11,26` write `0` into the marker (line 15 truncates `x.txt.lock`). |
| `test_dotdot_id_leaves_the_marker_and_the_home_alone[auggie-flag-clear.sh]` | `auggie-flag-clear.sh:24-26`: the pending path resolves to the marker and line 26 deletes it. |
| `test_unsafe_id_counters_use_the_unknown_files[freshness-user-prompt.sh-slash]` | `freshness-user-prompt.sh:30,48` build `turns/a/b.txt` and `last-prompt-ts/a/b.txt`; the folder `a` does not exist, nothing is written, and no `unknown.txt` exists. |
| `test_unsafe_id_counters_use_the_unknown_files[freshness-user-prompt.sh-space]` | `freshness-user-prompt.sh:30,34,43,59` create `turns/a b.txt`, its lock and `last-prompt-ts/a b.txt`. |
| `test_unsafe_id_counters_use_the_unknown_files[freshness-session-start.sh-slash]` | `freshness-session-start.sh:20-21` build `<folder>/a/b.txt`; nothing is written and no `unknown.txt` exists. |
| `test_unsafe_id_counters_use_the_unknown_files[freshness-session-start.sh-space]` | `freshness-session-start.sh:20-21` create `a b.txt` in `turns`, `bg-agents` and `tool-call-counter`. |
| `test_unsafe_id_counters_use_the_unknown_files[freshness-pre-edit.sh-slash]` | `freshness-pre-edit.sh:39` builds `tool-call-counter/a/b.txt`; nothing is written and no `unknown.txt` exists. |
| `test_unsafe_id_counters_use_the_unknown_files[freshness-pre-edit.sh-space]` | `freshness-pre-edit.sh:39,44,51` create `tool-call-counter/a b.txt` and its lock. |
| `test_unsafe_id_counters_use_the_unknown_files[freshness-post-read.sh-space]` | `freshness-post-read.sh:31,34,41` create `tool-call-counter/a b.txt` and its lock (and line 53 stores the read). |
| `test_unsafe_id_counters_use_the_unknown_files[freshness-subagent-stop.sh-slash]` | `freshness-subagent-stop.sh:11` builds `bg-agents/a/b.txt`; nothing is written and no `unknown.txt` exists. |
| `test_unsafe_id_counters_use_the_unknown_files[freshness-subagent-stop.sh-space]` | `freshness-subagent-stop.sh:11,15,26` create `bg-agents/a b.txt` and its lock. |
| `test_unsafe_id_prompt_prints_no_reminder[slash]` | `freshness-user-prompt.sh:134-135` skip the block only for `unknown` and the empty id; line 143 finds the pending file the test placed at `auggie-first-pending/a/b.txt` and line 175 sets the reminder. |
| `test_unsafe_id_prompt_prints_no_reminder[space]` | Same: `freshness-user-prompt.sh:134-135,143,175` with the placed `a b.txt`. |
| `test_unsafe_id_resume_writes_no_pending_file[space]` | `freshness-session-start.sh:132,140` create `auggie-first-pending/a b.txt`. |
| `test_trim_and_append_overlap_keeps_both_lines` | `freshness-post-read.sh:53` appends without `reads.jsonl.lock`, into the file the trim has already read; `freshness-session-start.sh:47` then replaces that file and the appended line is gone. |
| `test_trim_without_the_lock_never_rewrites` | `freshness-session-start.sh:42`: when the lock cannot be taken, `|| true` lets the trim go on, and line 47 rewrites `reads.jsonl` (the failure is on changed bytes, after about 5 seconds, not on the 15-second limit). |

## Tests that pass today (22) and why that is expected

Group "must pass before and after" (all pass):

- `test_neither_server_registered_gives_no_reminder`: with no search server, lines 156 (prompt) and 135 (start) are false today and stay false.
- `test_count_reports_one_modified_file`: a really modified file is the status line ` M tracked.txt`, which the old and the new pattern both count.
- `test_memory_index_without_header_shows_first_line`: a file with no header shows its first line today.
- `test_safe_id_verdicts_are_unchanged[dot]`, `[normal]`: safe ids; read then Edit exits 0, Edit with no read exits 2.
- `test_missing_id_uses_unknown_and_gets_no_reminder`: a missing id is `unknown` today (`.session_id // "unknown"`), and the reminder block skips `unknown` (`freshness-user-prompt.sh:135`).
- `test_read_stored_under_unknown_never_serves_an_unsafe_id[slash|dotdot|space|empty]`: the edit check looks up the raw id (`freshness-pre-edit.sh:67-68`), which never equals `unknown`.
- `test_unsafe_read_is_never_stored_under_unknown[slash|dotdot|space|empty]`: today the recorder stores an unsafe id's read under the raw id, or not at all, never under `unknown`.

Tests of new behaviour that the plan lets pass today (acceptance criterion 3 of Task 1):

- `test_unsafe_id_read_then_edit_is_refused[slash]`: for `a/b`, with `flock` on this host, `freshness-post-read.sh:34` cannot open the lock in the missing folder `a`, the block ends, nothing is stored, and the Edit is refused.
- `test_unsafe_id_counters_use_the_unknown_files[freshness-post-read.sh-slash]`: the counter case for `a/b`; the recorder writes nothing today for the same reason, and it keeps no `unknown` counter.
- `test_unsafe_id_counters_use_the_unknown_files[auggie-flag-clear.sh-slash]`, `[auggie-flag-clear.sh-space]`: the flag-clearing script's part; it only removes a pending file and creates no file named from the id.
- `test_unsafe_id_resume_writes_no_pending_file[slash]`: the start script's reminder part for `a/b`; line 140 cannot write into the missing folder `a`.
- `test_unsafe_id_resume_writes_no_pending_file[empty]`: the start script's reminder part for the empty id; line 132 already skips an empty id.
- `test_writer_appends_while_the_lock_is_held`: the half-second writer case; today's writer does not use `reads.jsonl.lock` at all.
- `test_without_flock_trim_shortens_and_writer_appends`: the no-`flock` case; behaviour without `flock` stays as today.

## Cases of acceptance criterion 2, each seen failing

`litellm`-only reminder line and pending file; both warning cases; the `0M` count; the memory index header (4 cases); read-then-edit for `../../x`, `a b` and the empty id; the marker case of each of the six scripts; the counters for `a b` (5 of the 6 scripts; the flag-clearing script's part may pass); the overlap; the timeout without rewrite or leftover file. No named case passed today, so the stop rule did not fire.

## Notes

- One test goes beyond the plan's bullets: `header-not-closed` checks the unclosed-header rule that Task 2 states. It fails today for the same cause as the other header cases.
- The prompt script's reminder case places a pending file for both ids (`a b.txt` and `a/b.txt`); with the placed file the `a/b` case also fails today, which the plan allows ("may pass").
- The half-second writer test prints `writer_run_seconds=<n>`; `pytest -rP` shows it (used for `./artifacts/t4-timing.md` in Task 4).
