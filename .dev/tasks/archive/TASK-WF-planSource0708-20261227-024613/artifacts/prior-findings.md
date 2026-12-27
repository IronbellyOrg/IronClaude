review: 3 of 4

## In plain words

Background: this is the third review of the plan for parts 07 and 08 of the finding follow-ups experiment (issue 1674, which gives every saved review finding one recorded answer). The plan covers the step scripts, the freeze by file hash, a trial and the scored run. All 8 blocking findings of the second review are resolved, but one repair narrowed an acceptance check too far.

What each answer does: No answer needed. The verdict is FAIL with 1 blocking finding. The loop repairs that line (Task 10's check, which Task 11 reuses) and runs review 4 of 4, the last one allowed.

Risks: as written, the scored run can pass its check even though the freeze check reported a changed code export or a changed tracked file, and the plan would forbid restarting the run for it. Nothing was run, so every statement about how code behaves comes from reading it.

## Step 1: evidence

Lines are shortened to the changed clause. The number is the line in that file.

**BEFORE (baseline)**

```text
< 6    slug: TASK-WF-planSource0708-20261227-011800
< 98   and the usage row appended to `local/rows/usage-<stage>.json` as its last write
< 99   it runs `answer.check_reply` on the reply file when
< 108  a second `collect` of a call that returned nothing adds no second usage row
< 111  A package with two usage rows makes the step stop in the same way
< 123  plus `readers.scan_rows`
< 124  A failed reader call (no reply) writes its usage row and no rating row
< 126  `freeze`: writes `freeze.json` from `freeze.make_freeze`
< 129  with `score.write_rows`, reads them back with `score.read_rows`
< 135  One failed reader call leaves its usage row, no rating row and no error
< 139  `score` with answer rows and no ratings file ends in FAIL and does not raise
< 143  then runs `answer_packets`, `freeze`, and `verify` exits 0.
< 157  is reported to the coordinator before `check_answers` is run
< 158  the one hand step that is not a `steps.py` command
< 159  (`steps.py verify` with the served models seen);
< 164  can still leave `result.md` of one run beside `result.json` of another
< 195  a new helper call is started only for a packet whose sha256 changed. If the gates
< 224  A helper call that left no session record is reported to the coordinator before `check_answers 1` is run
< 228  `steps.py verify` exited 0 before and after every batch
< 239  and `verify` exited 0 around every batch
```

**AFTER (candidate)**

```text
> 6    slug: TASK-WF-planSource0708-20261227-023545
> 35   and the run going on without a void (B6)
> 83   on an incomplete stage 1, `outcome` lists the stage 2 packages as left out
> 101  When the word `none` is given as the record, `collect` passes no record path
> 101  Before the usage row it saves the record path of the call under its call id
> 102  on the reply loaded with `collect.load_reply` and the saved record path
> 111  A `collect` with the word `none` writes a usage row
> 114  One test changes one byte of a reply file and one removes the record-path entry
> 126  before the sections are saved (B3)
> 127  A failed reader call (any `failed:` status, a rejected reply included)
> 129  otherwise it removes the export folder if there is one, calls `freeze.build_export` again
> 132  to which it passes a scan that reports no hit
> 138  `score` still ends in FAIL with a `p4` count of 1 (B3, B8)
> 138  One reader reply rejected for a read outside the export leaves its usage row
> 142  `score` over a usage row with the status `failed:no record` does not raise (B1)
> 143  lists every stage 2 package as left out with the reason `stage 1 incomplete` (B7)
> 147  holds the content built after the change (B2)
> 161  is collected with the word `none` in place of the record path
> 162  among the exact commands is `steps.py collect <stage> <role> <packet> none` (B1)
> 163  a served model that differs is recorded by `collect` and never voids (B6)
> 168  the three CSV files in `local/` are masked but not scanned
> 199  repeats the `lib/` search call of Task 7 on the new export
> 228  is collected with the word `none` in place of the record path
> 232  `steps.py verify` named no changed frozen file and no changed helper definition file
> 243  the `verify` criterion of Task 10 holds around every batch (B6)
```

## Prior blocking findings

- **B1 (a helper call with no session record could never be recorded as failed): resolved.** Line 101 adds the word `none`, the status `failed:no record`, the `missing` token values and the edit of `collect.py`. Lines 111 and 142 test it, and lines 161, 162 and 228 give the hand step. The scorer handles the `missing` values (`score.py:283-286`).
- **B2 (an out-of-date code export could be frozen): resolved.** Line 129 rebuilds the export inside `freeze`, after the gate and usage-file refusals. Line 147 tests it and line 199 covers a fix round of the trial.
- **B3 (a blocked draft could drop out of the pass rule): resolved.** Line 126 saves the `scan` marker rows into the ratings file. The test on line 138 expects a `p4` count of 1 (the count of drafts with secret text), so a build that loses the rows fails it.
- **B4 (a rejected reader reply was not handled): resolved.** Line 127 covers every `failed:` status and the empty check row, and line 138 tests a rejected reply.
- **B5 (an edited reply file was not refused): resolved.** Lines 101 and 102 save the record path and load the reply through `collect.load_reply`. Line 114 tests a changed byte and a missing entry.
- **B6 (one reply from another model forced every scored call again): resolved.** Lines 163, 232 and 243 no longer require a restart for it. The new wording creates the separate problem F1 below.
- **B7 ("no package left out" after an incomplete stage 1): resolved.** Line 83 changes `outcome` and line 143 tests it. The test lines named on line 83 match the real file: `test_score.py:405` is the incomplete stage 1 case and `test_score.py:412` the incomplete stage 2 case.
- **B8 (one secret-like phrase stopped the scoring): resolved.** Line 132 passes `write_rows` a scan that reports no hit, line 138 tests it with the real scan elsewhere, and line 168 states the limit. The `local/` folder is git-ignored.

## New findings

### F1. Blocking (Decision), origin=changed, plan line 232 (reused by line 243)

**What is wrong.** The plan's freeze check reports five kinds of difference (Task 2, line 57):

1. A frozen file.
2. A tracked file outside `.dev/`.
3. The code export the helpers read.
4. A helper definition file.
5. A served model.

The new check names only the first and the fourth: "`steps.py verify` named no changed frozen file and no changed helper definition file". It also allows a restart "only after a change to a frozen file or a helper definition file". The second and third kinds are gone, although only the fifth had to be excused.

An implementer who follows the stated text as written builds a scored-run check that passes when `verify` reported a changed export or a changed tracked file, and forbids a restart for it. That is wrong because requirement FR-19 (`merged-requirements.md:276`) and part 07 (lines 20 and 50) say these differences stop the run.

**Consequence.** Later steps still stop while the difference lasts (line 105). If the export is rebuilt or the file is put back before the next step, answers produced during the difference are scored and Task 10's check passes. If the difference cannot be put back, the plan allows no restart.

**Where it came from.** The wording is the second review's own suggested fix, copied into the plan. The reviser's log flags it as a risk.

**Fix.** On line 232, write: "`steps.py verify` named no difference other than a served model before and after every batch (no changed frozen file, tracked file outside `.dev/`, export file or helper definition file)". Let the restart rule name the same four. Line 243 then follows without a change.

### Follow-up candidates

- **F2. Medium, origin=changed, plan lines 35 and 163.** The requirements say of a differing served model: "If it keeps happening, stop and report" (`merged-requirements.md:441`). The new reading says the run goes on, and nothing stops it when every reply comes from the wrong model. The run would then end FAIL "incomplete" with no chance to report the fault early. Fix: add "if a second call of a stage is served by another model, stop and report to the coordinator". The threshold of two is my suggestion, not a quoted rule.
- **F3. Note, origin=changed, plan line 77.** Task 3 still opens with "Two changes of `score.write_result`" and now lists a third change, to `score.outcome`.
- **F4. Note, origin=changed, plan line 129.** "A refused freeze changes nothing" is not true for the third refusal (a missing frozen file), which comes after the export is rebuilt. The rebuild does no harm.
- **F5. Note, origin=changed, plan line 199.** The older rule on the same line starts a new helper call only when its input file changed, while the new sentence repeats the folder search call. The more specific new sentence should win, and a few words could say so.
- **F6. Note, origin=changed, plan line 147.** The test does not say that the change it makes must be one that alters the export. A change to a prompt file alone would let the check pass without any rebuild.

## What I covered

- **Read in full:** the supplied diff, the second review report, the candidate plan, `source.md`, both work orders, the revision log, and `score.py`, `collect.py`, `readers.py`, `drafts.py`, `schema.py` and `pass-rule.json`.
- **Read in part or searched:** `test_score.py`, `answer.py`, the secret scan script, the merged requirements, the design spec and the two `.gitignore` files. I searched the baseline plan for the quoted BEFORE lines.
- **Checked:** each repair against the acceptance checks, the hand steps of Tasks 6, 8, 10 and 11, and the other repairs. All quoted BEFORE and AFTER clauses were found on their own side.
- **Not done:** nothing was run or built. I did not recheck the second review's 10 Medium findings, including the one on script size limits, so I did not judge whether the repairs still fit in 160 lines for `steps.py`. I found no new data-loss or secret-exposure problem in the changed lines.

verdict: FAIL

## Findings block

```findings-v1
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
{"prior": "B3", "status": "resolved"}
{"prior": "B4", "status": "resolved"}
{"prior": "B5", "status": "resolved"}
{"prior": "B6", "status": "resolved"}
{"prior": "B7", "status": "resolved"}
{"prior": "B8", "status": "resolved"}
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "`steps.py verify` named no changed frozen file and no changed helper definition file before and after every batch", "anchor2": "only after a change to a frozen file or a helper definition file", "refs": ["plan:232", "plan:243", "plan:57", "plan:105", "merged-requirements.md:276", "07-plan-runner-pilot-freeze.md:20", "07-plan-runner-pilot-freeze.md:50"], "claim": "The scored-run check passes when the freeze check reported a changed export file or a changed tracked file outside .dev/, and the plan forbids a restart for it."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "counted toward the \"incomplete\" limits, and the run going on without a void (B6)", "refs": ["plan:35", "plan:163", "merged-requirements.md:441"], "claim": "When a served model keeps differing, nothing stops the run to report it, so it ends FAIL incomplete."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Two changes of `score.write_result` (`score.py:320`)", "refs": ["plan:77", "plan:83"], "claim": "The task announces two changes and lists three."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "so a refused freeze changes nothing and still names the first gate that is not met (B2)", "refs": ["plan:129"], "claim": "A freeze refused for a missing frozen file has already rebuilt the export, so the sentence says more than is true."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "repeats the `lib/` search call of Task 7 on the new export before the gate `lib search` is recorded (B2)", "refs": ["plan:199"], "claim": "The repeated search call can be read as conflicting with the rule that a new call needs a changed input file."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the export frozen by the second `freeze` holds the content built after the change (B2)", "refs": ["plan:147"], "claim": "A test that changes a file which does not feed the export could pass without any rebuild."}
```

