review: 2 of 4

One independent reviewer of the regenerated plan. Verdict FAIL. finding_counts: {blocking: 1, label_high: 0, medium: 3, note: 3}

## Findings

R2:B1. Blocking (Decision): the plan's P6 and Task 3 (plan lines "P6: an identifier already seen" and "rejects an identifier that was seen before") never compare the second ask's identifier with the first ask's, or with the identifiers of earlier attempts of the same step; a replayed reply on ask 2 would be accepted, against FR-38 (SPEC.md:196). Fix: the step function adds the identifiers of every earlier attempt and ask of this step to the seen set, with a test where ask 2 returns ask 1's identifier and ends as class outside, reason repeated_id.

R2:M1. Medium: the caller passes identifiers of "other steps", which includes later ones; after a restart an earlier good call can be marked as the repeat of a later one. Fix: the caller passes only identifiers of calls made before this step; the test shows a later duplicate does not mark the earlier call.

R2:M2. Medium: P8 has no reason word for a finished reply from the right model whose program exits with an error (capture marks it invalid, not retried; it would be named model_not_proven), names other_model for "substituted" without any served line (evidence.py:241-249), and Task 1 does not say which served model an entry holds with several served lines, although the scorer compares names as exact text (ftd/robustness.py:136) and the recorder treats some spellings as one model (evidence.py:93-107). Fix: a reason word error_exit; other_model only with a served line; the entry holds the requested model when every served line is the same model by evidence.same_model, else the first served name that differs, null with no served line.

R2:M3. Medium: when attempt 1 was stopped before any reply, attempt 2 finished, and the run stopped again before the unit's completion record, the supervisor launches attempt 3 (runner_supervisor.py:468-503). It cannot be fixed without changing src/. Fix: record it under the known limits in Task 4.

Notes: the four estimates add up to 3,250, not 3,100; the purity tests read fixed file lists, so that criterion checks nothing; a call stopped by hand before any output is named program_not_started.
