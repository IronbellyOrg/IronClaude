# Deviation patterns: issue-1264

Recurring plan-review signals for issue 1264 (detect and recover sessions stuck retrying a model request). Pre-execution reviews record plan defects here, not code deviations.

- 2026-12-25 (pre, first review, FAIL): a plan step that wakes the coordinator through a row note must change the watcher's compared and saved fields in `src/superclaude/cli/coord_watch/observation.py`; notes are not compared today.
- 2026-12-25: a rule line in the coordinator skill has an identical copy in `src/superclaude/commands/coordinator.md`, and a test requires the two lists to match; a plan that rewords one must name both.
- 2026-12-25: any step that sends a key to a terminal needs its checks before the first key (terminal read, session program still running, helpers running, person-started unknown), and its test harness must be able to return to a working state.
- 2026-12-25 (pre, review 2, FAIL): a hung test built on one silence number fails both ways; test the age of the whole retry run, and make the live proof depend on a capture that reaches the mark.
- 2026-12-25: rows the change watcher treats as not fully read (for example rows with the origin-not-proved note) never produce a wake; a plan that promises a wake for them must say how, or say they are report only.
- 2026-12-25: helper logs also live one level deeper, under subagents/workflows/<name>/; a plan that reads helper logs must list that level and count a failed listing.
- 2026-12-25 (pre, first review of the detection-only plan, FAIL): a count script that tests the record type on a cut line (first 3000 characters) drops long reply lines; "43 marks, 34 false" was that bug, whole lines give 9 marks and 0 false. Rerun a count on whole lines before a plan pins its figures.
- 2026-12-25: the change watcher wakes only when a row it already holds changes and the change is still there at a second scan at least 240 seconds later; rows first seen already marked, promoted held rows and the first scan of a new state wake nobody. A plan must promise only that.
