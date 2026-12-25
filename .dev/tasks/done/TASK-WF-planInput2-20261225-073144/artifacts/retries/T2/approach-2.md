Implementer claims for attempts 1 and 2 of Task 2 (claims, not facts).
- Built: `RequestRun` and two fields on `TranscriptTail` (models.py); `_RequestRunTracker`, fed in the existing record loop of `_tail_from_bytes`; `_helper_run_logs` and `_helper_request_runs` for helper logs; one `helper logs` coverage row written by `_read_transcripts`; `tests/sweep/test_api_retry.py`.
- Approach: one tracker class used for session logs and helper logs; helper logs listed with os.scandir, sorted by (-mtime, name), the 20 newest read with a 64 KiB tail.
- Attempt 2 (fix pass): helper logs of a session log that was skipped or unreadable are listed and counted without being opened; a log or workflow folder removed during the listing no longer ends it.
- Repair after the attempt 2 review: a record holding a raw U+2028, U+2029 or U+0085 is read whole by the run rule (`_log_pieces`; the helper read splits at the newline only); the older `str.splitlines` split of the ask scan stays, because tests/sweep/test_transcript_backward.py pins it and T2.AC4 forbids editing that file.
- Believed met: all five acceptance criteria.
- What the re-review found: the 21-log test names its logs so that name order equals age order, so it does not prove the choice is by modification time.
