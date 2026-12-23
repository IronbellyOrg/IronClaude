# Closed set of `PRECEDENT` statuses and tokens (written by Task 3 for Task 4)

Source: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, functions `cmd_precedent`, `prec_scan` and `prec_issue_out`. One stdout line per run: `PRECEDENT <status> n=<N> pr=<P> how=<token>` or `... why=<token>`. Exit code 0 for every status; exit 2 `SETTLE_FAIL usage` only for bad arguments (and the environment failures every step shares).

| Status word | Key | Token | Meaning | Fixture (tests/skills/test_closeout_protocol.py) |
|---|---|---|---|---|
| `recorded` | how | `posted` | one comment posted and read back with the whole payload equal | `test_entry_has_every_field` |
| `already_present` | how | `already_there` | a trusted comment of the same key holds the same normalized payload; nothing posted | `test_precedent_posts_one_comment_then_already_present` |
| `conflict` | why | `differing_payload` | a trusted comment of the same key holds a different payload; nothing posted | `test_conflict_posts_nothing` |
| `not_written` | why | `merge_differs` | `--match differs` | `test_precedent_merge_differs_reads_nothing` |
| `not_written` | why | `not_merged` | `mergedAt` empty | `test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof` |
| `not_written` | why | `not_closed` | the issue is not CLOSED | `test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof[not_closed]` |
| `not_written` | why | `not_completed` | the close reason is not COMPLETED | `test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof[not_completed]` |
| `not_written` | why | `no_issue` | no `--issue`, or the issue equals the pull request number | `test_precedent_needs_the_issue_of_this_run` |
| `not_written` | why | `no_proof` | neither a done verdict nor a counting done marker | `test_precedent_skipped_when_not_merged_open_not_planned_or_no_proof` |
| `not_written` | why | `not_done` | the current verdict is `not_done` or unclear, whatever an old marker says | `test_precedent_gives_way_to_a_current_unclear_verdict_over_an_old_marker` |
| `not_written` | why | `stale_evidence` | `evidence.md` is not newer than `mergedAt` | `test_stale_evidence_directory_refused` |
| `not_written` | why | `reopened` | a `reopened` event at or after the proof time | `test_precedent_refuses_an_issue_reopened_after_the_proof` |
| `not_written` | why | `too_large` | the rendered comment is over 48 KiB | `test_precedent_refuses_a_comment_over_48_kib` |
| `not_written` | why | `refused_text` | the rendered comment holds secret-like text | `test_precedent_refuses_a_comment_with_secret_like_text` |
| `failed` | why | `bad_merge_commit` | the merge commit is not 40 lower-case hex characters | `test_precedent_refuses_a_merge_commit_that_is_not_40_hex` |
| `failed` | why | `read_failed` | a read of the pull request, the files, the issue, a permission or the comments failed | `test_precedent_reports_a_failed_read_as_failed`, `test_precedent_failed_comment_read_is_failed[scan]` |
| `failed` | why | `timeline_unavailable` | the timeline read for the reopen check failed | `test_precedent_reports_an_unreadable_timeline_as_failed` |
| `failed` | why | `note_failed` | the post failed, or the comments could not be read back | `test_post_failure_unknown_outcome_and_failed_readback`, `test_precedent_failed_comment_read_is_failed[read-back]` |
| `failed` | why | `read_back_mismatch` | the comment is there but its payload differs | `test_post_failure_unknown_outcome_and_failed_readback` |

Status word rule (R-01): `failed` for `bad_merge_commit`, `read_failed` and `timeline_unavailable` (and `note_failed`, `read_back_mismatch`); `not_written` for the other eligibility refusals.

Normalized payload (repeat scan): the entry without `summary` and `closed_at`, keys sorted, compact. The read-back after a post compares the whole entry.
