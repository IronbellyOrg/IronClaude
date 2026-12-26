b08226fb8750ebcb7cd5ad15f20531e9d8264920
Implementer claims (not facts), attempt 4 of T1:
- Built from brief 4 (adviser A): one new proof run from a script created directly in ./artifacts/, its log written there by the script, everything else in a new scratch folder; then a record written from that log.
- The run ended with exit code 0 and the same results as the earlier run; the first review of attempt 4 marked all three AC met for the run.
- First review failed on two sentences about the record itself ("Every result below is taken from that log", "No result in this record comes from it") because one sentence in step 5 came from the earlier run. One repair in place changed those sentences.
- The repair's re-review failed on a count in the last paragraph ("three such files exist, and the review of this record adds one"): each review of the record adds a prompt copy under /tmp, so any such count is false by the next review.
- Parent Read-back of the second finding of that re-review (F4.5) failed: its anchor, record line 60, is inside the section "Earlier run", which line 5 names. Its other example (the TMPDIR line of the Setting section comes from the script, not the log) is a fair point and is carried into the next brief as a lesson.
- Believed still true: the run and its log are sound; only sentences about the record itself and about review tooling have failed.
