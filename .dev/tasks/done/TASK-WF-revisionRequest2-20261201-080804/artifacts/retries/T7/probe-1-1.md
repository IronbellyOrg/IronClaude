501a6dd234fa70a9a058b5171a814af7771b5100
family readtime-note: defect form: a register row's read-time cell omits a UTC read time that its own note states (minute comparison, bare times and ranges expanded)
command: read-only scripts over the register rows labelled in the feed (note scan: the times of the note column against the read-time column), run from a scratch folder; saved by the fixer, see the PROBE block of the fix pass
before: note scan listed S-69 2026-11-30T23:04:05Z, S-199 and S-207 2026-11-29T08:27Z, S-266 2026-12-01T13:07:53Z, and S-125 04:51Z (that time is a read of S-27, not of S-125); the 22 rows S-240 to S-252 and S-256 to S-264 lacked 2026-12-01T23:24:57Z, which Task 7 itself added to their notes
coupled sites: the 63 D7 change records of the feed (regenerated); the D7 hash line (rewritten once)
--- before-output (run at 2026-12-02T00:00:25Z from the fixer's report on the reviewed tree r1-1) ---
S-69 S-199 S-207 S-266 and the 22 rows above
after: the note scan lists only S-125 04:51Z (S-27's read, not added)

family readtime-citing: defect form: a register row's read-time cell omits a UTC read time that a sentence or a table cell of another section states for that source near its S-nn after read, re-read, checked or GET
command: read-only sentence scan and table-cell scan over the sections other than the register for the rows labelled in the feed
before: sentence scan listed S-40 2026-11-29T05:18Z and S-43 2026-12-01T02:07:20Z; table scan listed S-38 03:56Z, S-39 04:08Z, S-41 04:40Z, S-43 05:39Z, S-53 04:19Z and 05:39Z, S-58 07:49Z, S-60 05:52Z (dates taken from the board time of the same cell)
coupled sites: none outside the register
--- before-output: the lists above ---
after: the sentence and table scans list only stamps of other sources, data times (updated_at, merged, comment times) and undated bare times (S-58 06:02Z, 06:03Z, 06:17Z to 06:25Z; S-69 06:02Z, 06:03Z; S-125 06:31Z), which are not added because adding them would invent a date
