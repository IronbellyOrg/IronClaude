# Tier 1 observation (captured command output, this session, 2026-12-11)

Run: failing arm = ccsession hook writer on the real tab map (1126 entries, 625 project folders). Captured in the parent shell (OBSERVE-VIA: same-shell). Every command below ran against a temp copy of the tab map via XDG_STATE_HOME, never the real directory.

## O1 scaling: `ccsession --orca-tab-session` against the first N real entries
entries=280 elapsed_ms=1504
entries=560 elapsed_ms=3546
entries=840 elapsed_ms=4587
entries=1126 elapsed_ms=6563

## O2 earlier run on the full map (shell `time`)
real	0m5.862s
user	0m1.333s
sys	0m4.661s

## O3 the real hook under a 5 second limit, then a 30 second limit (copy of the 1126-entry map)
exit=124 (124 = killed at 5s)
before=1126 after=1126 file_written=0
exit(30s limit)=0  file_written=1

## O4 stale entries
entries=1126 stale_without_transcript=0
project folders: 625
transcripts: 3313

## O5 tab files per day (newest days)
     43 2026-12-02
     28 2026-12-03
     15 2026-12-04
      5 2026-12-05
      9 2026-12-07
      3 2026-12-08
     14 2026-12-09
    153 2026-12-10
newest tab file mtime: 2026-12-10T14:42:02Z (0731b6ff-feb0...)
files for this session's pane (0ecf2a6b...): 0

## O6 one-process alternatives on the real map
grep -lxF -- <session> ./*            real 0m0.007s
head -q -n1 ./* | wc -l  -> 1126      real 0m0.006s
ls ~/.claude/projects/*/*.jsonl | wc -l -> 3313   real 0m0.028s
ls ... | sed | sort -u > ids; head -q -n1 ./* | sort -u | comm -23 - ids | wc -l   real 0m0.042s

## O7 Claude Code's own record of the hook runs (transcript of this coordinator session, 719fae16-3c40-48d0-bae2-1886599a9efa.jsonl, records with "timedOut")
      3 "command":"session-name.sh","durationMs":5010,"timedOut":true
      1 "command":"session-start.sh","durationMs":5008,"timedOut":true
      1 "command":"session-name.sh","durationMs":5009,"timedOut":true
      1 "command":"session-name.sh","durationMs":5008,"timedOut":true
      1 "command":"session-name.sh","durationMs":5007,"timedOut":true
first hit: ..."session-name.sh","durationMs":5010,"timedOut":true,"timeoutMs":5000
Probe worker session 73d081ae-53cb-496e-adfa-7241ec0a287e (started 2026-12-11 00:41): 2 session-name.sh records at 5009 ms timedOut:true, 1 session-start.sh record at 5011 ms timedOut:true.

## O8 dates and copies
oldest tab file date: 2026-11-03 (2 files); oldest transcript date: 2026-10-24; cleanupPeriodDays in ~/.claude/settings.json: unset
repo copy and installed copy: cmp reports "same" for ccsession, ccsession-orca, hooks/session-name.sh, hooks/session-start.sh
Note: the per-day counts in O5 are file modification dates; a rewrite of an entry (a /clear, a resume, a new handle) also moves a file to a new day, so they are not counts of new entries.
