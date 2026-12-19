# Troubleshoot report: PR 1061, Augment finding on line 9 of the live-test record

**Tier reached**: 1 (STOP, calibrated confidence 1.00, rule 4)
**Status**: partial (evidence-validator: 6 of 7 items verified, 1 corrected, 1 diagnosis claim reworded; nothing dropped as invented)
**Bypasses**: Wave 1.5 (documentation grounding) and Wave 1.6 (diagnosability audit) skipped, as `--no-doc-discovery` and `--no-diagnosability-audit` allow. Diagnosis only: no file edited by this report.

## Summary

Line 9 of `docs/designs/issue-watcher-live-test.md` holds the example "(for example `ps -o args= -p <pid>`)". It is the same text as line 700 of the runbook (`docs/designs/issue-watcher-setup.md`). The bare command prints the whole argv of a process, while the record's own method (lines 26 and 32) says the process read never prints the argv. The defect is wording only.

## Diagnosis

The source note for this task (`.dev/issues/818/w10b-source.md:18`) says to copy the verdict rule from runbook section 14.1.2. The copy kept the runbook's example of how to read an argv. That example is a bare `ps`, which prints every argument of the process. The record then gives a filtered method that prints no argv. A reader following line 9 instead of the method would do what the record says not to do. This is the author's judgment: no cited source says whether anything in this PR runs the example.

## Evidence (validated)

- `docs/designs/issue-watcher-live-test.md:9`: the verdict bullet with the example (verified).
- `docs/designs/issue-watcher-setup.md:700`: same text, 283 characters plus newline by the validator's hand count; the `cmp` result comes from tier1-observation.md Observation 2 and was not re-run (verified).
- `docs/designs/issue-watcher-live-test.md:26`: "The process read is this filtered loop. It prints one line per process (folder name, start time, and two counts) and never the argv" (verified).
- `docs/designs/issue-watcher-live-test.md:32`: "The `ps` output is consumed inside the command and never reaches the terminal." (verified).
- `docs/designs/issue-watcher-live-test.md:29`: the filtered loop, `ps` piped into `tr` and `grep -c` inside `$( )` (verified).
- tier1-observation.md Observation 4 (corrected): it records a bare `ps -o args= -p $!` on a throwaway perl process printing the full argv, and a filtered variant printing `0`. The exact filtered command was not written down, and the validator could not re-run either.

## Proposed Fix

In line 9, replace "(for example `ps -o args= -p <pid>`)" with "(read with the filtered loop below, which prints only the folder name, start time and token counts, never the argv)". The validator confirmed this is consistent with lines 26 to 34 and that "counts" alone was too narrow, so the wording above is the corrected one.

Test: `grep -nE 'ps -o args=' docs/designs/issue-watcher-live-test.md` prints only line 29. The plan's token and secret checks are expected (prediction, not yet run) to print nothing.

## Risk and rollback

Line 9 will differ from runbook line 700 by that parenthetical. Revert by restoring it.

## Next Steps

- Apply the edit in PR 1061 (the pr-submit run does it).
- Follow-up outside this PR: runbook line 700 holds the same example.

## Grounding Gaps

- Wave 1.5 and 1.6 skipped.
- Observation 4 not re-run by the calibrator or validator; its filtered command is not recorded.
- Whether anything runs the example was not sourced.
