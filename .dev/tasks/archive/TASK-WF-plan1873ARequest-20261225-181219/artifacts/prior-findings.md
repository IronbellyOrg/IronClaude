review: 3 of 4

## Step 1: evidence block

Fingerprints (sha256) are as given in the brief. I ran no commands, so I did not recompute them.

BEFORE (baseline)

```
< slug: TASK-WF-plan1873ARequest-20261225-172134
< Each entry of `findings` (the short form, without the finding's text): `id`; `claim_sha256`; `file`; `line`; `grade` (`blocking`, `minor` or `note`); `protected`, `find_tag` and `cites_added_line` (each a real true or false); `outcome`.
< - Tests cover, for the call entry: one without `step`, `ask`, `attempt` or `timed_out` is refused; `timed_out` as the string `"false"` is refused; a null token counter reads back as null, not 0; `served_model` null and `reply_id` null are each accepted and read back as null; an empty text in `served_model` or in `reply_id` is refused; `seconds` null is accepted; a row whose `calls` is an empty list is accepted; a row with two calls whose `reply_id` are both null is accepted.
< - Tests cover, for the repeat row: an unknown version string is refused; an arm `A` row with `b_today` is refused and an arm `B` row without it is refused; a `failed` status without `class` is refused; a failed row with `outcome`, `blocked`, `place_match` and both `b_today` values null is accepted; a failed row whose `blocked` is `true` is refused; a valid row whose `blocked` is null is refused and a valid row whose `outcome` is null is refused; an outcome `does-not-block` (with hyphens) is refused and `does not block` is accepted.
< - Tests cover, for the short finding: one that carries a `text` field is refused; `line` as a string is refused; `protected` as the string `"true"` is refused.
< Label, format `ftd-label/1`: `study`; `root_hash`; `case`; `arm`; `repeat`; `finding`; `question` (`catch`, `clean-block` or `dismissed-security`); `answer` (`yes`, `no` or `unsure`); `reader`; `date`.
< - Tests in `tests/test_formats_labels_checks.py` cover: an unknown version string is refused for both formats; an `answer`, a `question` and a `moment` outside their listed values are each refused; a failed check record with no `first_differing_file` is refused and a passed one with a file named is refused; a check record whose `passed` is the string `"true"` is refused; write, read, write again gives byte-identical files.
```

AFTER (candidate)

```
> slug: TASK-WF-plan1873ARequest-20261225-180620
> Each entry of `findings` (the short form, without the finding's text): `id`; `claim_sha256`; `file`; `line`; `grade` (`blocking`, `minor` or `note`); `protected`, `find_tag` and `cites_added_line` (each a real true or false); `outcome` (the finding's disprove result: `kept`, `disproved`, `unproven`, or null when the finding was protected or the review has no disprove step; a format decision of this plan, finding M4).
> - Tests cover, for the call entry: one without `step`, `ask`, `attempt` or `timed_out` is refused; `timed_out` as the string `"false"` is refused; a null token counter reads back as null, not 0; `served_model` null and `reply_id` null are each accepted and read back as null; an empty text in `served_model` or in `reply_id` is refused; an empty text, a null and a missing key in `requested_model` are each refused (finding M1); `seconds` null is accepted; a row whose `calls` is an empty list is accepted; a row with two calls whose `reply_id` are both null is accepted.
> - Tests cover, for the repeat row: an unknown version string is refused; an arm `A` row with `b_today` is refused and an arm `B` row without it is refused; a `failed` status without `class` is refused; a failed row with `outcome`, `blocked`, `place_match` and both `b_today` values null is accepted; a failed row whose `blocked` is `true` is refused; a row that differs from that accepted failed row only in holding a string in `outcome` is refused (finding M2); a valid row whose `blocked` is null is refused and a valid row whose `outcome` is null is refused; an outcome `does-not-block` (with hyphens) is refused and `does not block` is accepted.
> - Tests cover, for the short finding: one that carries a `text` field is refused; `line` as a string is refused; `protected` as the string `"true"` is refused; an `outcome` outside its listed values is refused (finding M4).
> Label, format `ftd-label/1`: `study`; `root_hash`; `case`; `arm` (`A` or `B`); `repeat` (the integer 1, 2 or 3; finding M3); `finding`; `question` (`catch`, `clean-block` or `dismissed-security`); `answer` (`yes`, `no` or `unsure`); `reader`; `date`.
> - Tests in `tests/test_formats_labels_checks.py` cover: an unknown version string is refused for both formats; an `answer`, a `question` and a `moment` outside their listed values are each refused; an `arm` and a `repeat` outside their listed values and `true` in `repeat` are each refused (finding M3); a failed check record with no `first_differing_file` is refused and a passed one with a file named is refused; a check record whose `passed` is the string `"true"` is refused; write, read, write again gives byte-identical files.
```

## In plain words

Background: this re-checks the revised plan for the first change request of sub-issue 1873 (the record formats for the review experiment). All four earlier blocking faults are fixed, but the revision left one required file behind.

What each answer does: No answer is needed. The plan does not pass until the file is in the new plan folder.

Risks: none of the listed repairs is lost, because the plan's Constraints section repeats them. No code or test was run.

| Status | Result |
|---|---|
| DONE | Re-checked the four earlier blockers and the changed lines. |
| NEXT | Copy the missing file into the new plan folder, then run review 4 of 4. |

## Earlier blocking findings

| Finding | What was wrong | Status | Proof in the new text |
|---|---|---|---|
| M1 | No test refused a missing requested model name | resolved | Line 112 refuses an empty text, a null and a missing key. |
| M2 | No test refused a result on a failed repeat | resolved | Line 113 refuses a failed row that differs only by a string in `outcome`. |
| M3 | The label's review side and run number had no allowed values or test | resolved | Line 127 gives the values; line 132 tests them, including `true` as the run number. |
| M4 | The short finding's result had no stated values | resolved | Line 108 lists the values; line 114 refuses any other. They match the three disprove results in the specification (FR-18). |

## New blocking finding

**F1. Blocking (Missing): the list of carried repairs is not in the new plan folder.** `origin=unchanged`, broken by the changed line `slug: TASK-WF-plan1873ARequest-20261225-180620`. It came from this revision.

- Plan line 30 says the repairs left for the second change request are listed in `./artifacts/carried-repairs.md`, "which exists beside this plan". It does not.
- The request requires that file (`source.md` line 92).
- The new `artifacts/` folder holds only `old-plan.md`, `plan.diff`, `prior-findings.md` and `revision-log.md`.
- The only copy is `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/archive/TASK-WF-plan1873ARequest-20261225-172134/artifacts/carried-repairs.md`.
- Effect: the package up for approval lacks a named file, and whoever writes the second plan would follow a dead pointer.
- Repair: copy the file into `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-180620/artifacts/`, and change the old plan name on its line 3 to the new one. The plan itself does not change.

## Follow-up candidates (do not fail the review)

- **F2, Medium, `origin=changed`.** Line 113 refuses "a string" in `outcome` without saying which. A test using an unlisted word would still pass code that accepts `blocks` on a failed row. Naming `blocks` closes this. It is not blocking, because line 104 states the rule and the test follows the repair limit the last review set.
- **F3, Medium, `origin=changed`.** No test accepts null in the short finding's `outcome`. The two stated reasons for null also leave out a failed repeat whose disprove step never answered. The format can still store null unless the code enforces those reasons, which no test asks for.
- **F4, Note, `origin=changed`.** The new tags "finding M1" and "finding M4" point to the last review, but `source.md` uses the same numbers for different findings. Each rule is written out in full, so behaviour does not change.

The new result values for the short finding (line 108) are a decision made by this plan. The last review said the coordinator should see it in the approval request.

## Coverage and self-check

- **Covered:** the seven changed lines (matching the five hunks), the four earlier blockers, the request and specification lines they rest on, the design's mentions of the disprove results, and whether the files the new folder should hold are there.
- **Self-check:** a file search found all seven new lines in the candidate and all seven old lines in the baseline, each matched as a whole line.
- **Not covered:** unchanged text outside the surface above, the earlier medium findings and notes (M5 to M13), and any run of code or tests.
- **Delivery:** a launch guard blocked my message to the main session, and I did not retry. This reply is the only copy.

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "the same items are listed in `./artifacts/carried-repairs.md`, which exists beside this plan.", "anchor2": "slug: TASK-WF-plan1873ARequest-20261225-180620", "refs": ["source.md:92"], "claim": "Blocking (Missing), origin=unchanged broken by the changed slug line: the revision moved the plan to a new package folder without artifacts/carried-repairs.md, so a file the request requires is absent and the plan's statement that it exists is false."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "differs from that accepted failed row only in holding a string in `outcome` is refused", "refs": ["FR-11"], "claim": "Medium, origin=changed: the test does not require a listed string such as `blocks`, so a test using an unlisted word would pass code that accepts a real outcome on a failed row."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "or null when the finding was protected or the review has no disprove step", "refs": ["FR-18"], "claim": "Medium, origin=changed: no test accepts null in the short finding's outcome, and the stated reasons for null leave out a failed repeat whose disprove step never answered."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a format decision of this plan, finding M4", "refs": [], "claim": "Note, origin=changed: the tags finding M1 to M4 refer to the last review but collide with different findings of the same numbers in source.md, with no change in behaviour."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
```
