review: 4 of 4

## In plain words

Background: this is the fourth and last review of the plan for parts 07 and 08 of the finding follow-ups experiment (issue 1674, which gives every saved review finding one recorded answer). The third review found one blocking fault: the check for the scored run ignored a changed code copy and a changed tracked file. That fault is now repaired.

What each answer does: No answer needed. The verdict is PASS with one wording note, so the review loop ends and the plan can go on to plan approval.

Risks: nothing was run, so every statement about how the code will behave comes from reading the plan. The non-blocking findings of the third review were left in the plan on purpose and were not rechecked.

## Step 1: evidence

The changed lines, from the supplied comparison file. They are line 6 and line 232 of each version.

**BEFORE (baseline)**

```text
< slug: TASK-WF-planSource0708-20261227-023545
< - `steps.py verify` named no changed frozen file and no changed helper definition file before and after every batch; a served model that differs is no ground for a void: that call is collected as failed and is named in the evidence; a run is voided and started again under a new freeze only after a change to a frozen file or a helper definition file, and each voided run is listed (B6).
```

**AFTER (candidate)**

```text
> slug: TASK-WF-planSource0708-20261227-024613
> - `steps.py verify` named no difference other than a served model before and after every batch (no changed frozen file, tracked file outside `.dev/`, export file or helper definition file); a served model that differs is no ground for a void: that call is collected as failed and is named in the evidence; a run is voided and started again under a new freeze only after a change to a frozen file, tracked file outside `.dev/`, export file or helper definition file, and each voided run is listed (B6, F1).
```

## Prior blocking findings

**F1 (the scored run's check had dropped two kinds of difference): resolved.**

- The AFTER line says the freeze check "named no difference other than a served model before and after every batch". It then names all four other kinds: a frozen file, a tracked file outside `.dev/`, a file in the code copy the helpers read, and a helper definition file.
- The rule for voiding a run (setting its outputs aside and starting again) names the same four.
- Only a different served model (the model that actually answered) is excused. This matches the five differences the check can report (line 57).
- The excuse hides nothing. The check reports only the first difference it finds, and line 57 lists the served model last.
- The stage 2 criterion (line 243) points back to this one, so it picks up the repair without an edit.

## New findings

No blocking or Medium finding.

### Follow-up candidates

**G1. Note, origin=unchanged, plan lines 20, 166 and 228 (depends on changed line 232).**

- **What is wrong:** these three lines name only a change to a frozen file as the cause for voiding a scored run. Line 232 now also names a tracked file outside `.dev/`, a code copy file and a helper definition file.
- **Consequence:** the plan file written from line 166 would describe the restart steps for frozen files only. The steps are the same for the other three causes, and line 232 states those causes, so no required behaviour is lost.
- **Fix:** on line 166, write "after a change that line 232 lists as a ground for a void", or name the four kinds there.

## What I covered

- **Read:** the comparison file, the third review report, the whole candidate plan and the revision log.
- **Searched:** the earlier plan version (for both BEFORE lines), the candidate (for the AFTER wording and every mention of voiding), both work orders, the merged requirements and `source.md`.
- **Checked:** line 232 against the freeze check's list of differences and its tests (lines 57 and 66), the hand steps (lines 163, 166 and 228), the stage 2 criterion (line 243) and the final scoring criterion (line 254). All quoted BEFORE and AFTER text was found on its own side.
- **Not done:** I ran no commands, so I did not verify any of the stated sha256 file fingerprints, and I ran no tests. I found no new data-loss or secret-exposure problem in the changed lines.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "G1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "what happens after a change to a frozen file (reading R9), as one sequence for both cases", "anchor2": "a run is voided and started again under a new freeze only after a change to a frozen file, tracked file outside `.dev/`", "refs": ["plan:20", "plan:166", "plan:228", "plan:232"], "claim": "The restart steps are described for a changed frozen file only, although line 232 now names three more causes for voiding a run."}
```
