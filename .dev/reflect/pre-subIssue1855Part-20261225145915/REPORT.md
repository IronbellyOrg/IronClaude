```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.71
citations_total: 52
citations_revalidated: 52
citations_dropped: 1
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the task plan for sub-issue 1855, the first of eight parts of issue 1673 (an experiment on a read-only script that says, before a claim, whether an issue is worth starting). The task plan tells an implementer how to write the experiment's analysis plan, the file that puts the rules on record before any past claim is looked at. Two reviewers read it separately, their cards were debated and merged, and every line reference was read again.
What each answer does: No answer needed. The verdict is FAIL with three blocking findings; they are repaired on a copy of the task plan, and the repaired copy is reviewed again before approval is asked.
Risks: if the task plan ran as it is, the two label readers would judge past claims without the claim moment and without the labelling rules, the layout of the result files would not be on record, and the last task would leave checks that contradict the finished file, so the task package could not be closed.

Short names: PLAN = `.dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md` (the task plan under review). SRC = `.dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/source.md` (the request, one line). SUB = `.dev/issues/1673/sub-issues/01-analysis-plan.md`. REQ = `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md`. DESIGN = `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md`. QA = `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md` (the check rules of the command that runs a task plan). A reference such as PLAN:132 means line 132 of that file.

Verdict: **FAIL**. Finding counts after the evidence check: 3 blocking, 0 labelled critical, 3 medium, 11 notes. Merge method: adversarial debate, 10 of 10 diff points agreed; base card: reviewer 1.

## Inferred requirements (Pass 2)

The request carries no labelled requirement ids, so every row is inferred from its text (`coverage_degraded: parsed-sparse`). Rows INF-009 and INF-010 were added after reviewer 2's accepted finding that the first table lacked them.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "write the analysis plan .dev/eval-workspaces/exp-claim-preflight/plan.md exactly as @.dev/issues/1673/sub-issues/01-analysis-plan.md asks" | SRC:1 | covered by Tasks 1 to 7 (PLAN:31-172) and, for the person's name and the hash, Task 8 (PLAN:176-193), except the layout named in D-M1 |
| INF-002 | "Scope: only plan.md in the new experiment folder plus the task package; no program code, no collection, nothing under src/ or .claude/." | SRC:1 | covered (PLAN:19, PLAN:45, PLAN:193) |
| INF-003 | "Record the answers to open points 1, 2, 3 and 6 as 'Decide's answer, not an owner decision; the owner may overrule before the first hash'" | SRC:1 | covered (PLAN:38, PLAN:44) |
| INF-004 | "point 5 as the coordinator's answer (the coordinator session runs the two collections)" | SRC:1 | covered (PLAN:38, PLAN:58) |
| INF-005 | "Point 4 (the named person who settles reader disagreements) is not answered yet: leave it as the one open field." | SRC:1 | covered (PLAN:38, PLAN:44, PLAN:80, PLAN:172) |
| INF-006 | "the last step, writing the plan's sha256 hash into progress.md (the first fingerprint), must be its own final task that is NOT run until the coordinator sends the owner's answer to point 4" | SRC:1 | covered by Task 8 (PLAN:176-193), with the declared departure on where the hash is kept (PLAN:25) |
| INF-007 | "every task before it must be completable without it." | SRC:1 | covered (PLAN:24) |
| INF-008 | "Include the failing-first check of the sub-issue (the hash check fails on a copy with one character changed)." | SRC:1 | covered (PLAN:186, PLAN:192) |
| INF-009 | "from the rules in @.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md and the layouts in @.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md" | SRC:1 | NOT covered: design part 4.6 is left out (D-M1) |
| INF-010 | "Why: the rules of the experiment must be on record before any past claim is looked at." | SRC:1 | covered (PLAN:193: no GitHub read by any task) |

Union coverage: 9 of 10. Parsed coverage: not defined (no labelled ids).

## Deviations

### Deviation D-M1: The layout of the result files is missing

- **Location:** PLAN:129-141
- **Mapped tasklist item:** Task 6
- **Spec section:** SUB:23; DESIGN part 4.6 (DESIGN:123-125)
- **Evidence:** DESIGN:125 "`result.md` is the same content for a reader. It opens with `## In plain words` and its last line is the single word PASS or FAIL."; PLAN:138 names parts 4.1, 4.2, 4.3, 4.5 and 5.2 only.
- **Classification:** drift
- **Classification rationale:** Blocking (Missing): a layout the sub-issue requires is absent and the task's own check passes without it. Found by both reviewers.
- **Default remediation:** Add part 4.6 as a new part 8.8 copied word for word, name it in the check at PLAN:138. The review also proposes one sentence on what the result files hold when the experiment stops early; that sentence is the review's own proposal and rests on no cited line.

### Deviation D-M2: The file the label readers see lacks the claim moment and the labelling rules

- **Location:** PLAN:132
- **Mapped tasklist item:** Task 6, with Task 7 (PLAN:151)
- **Spec section:** REQ part 2.6 (REQ:117), REQ section 3 (REQ:159, REQ:168-170), DESIGN part 4.4 (DESIGN:115)
- **Evidence:** REQ:117 "They have no tools. Each is shown one fixed case file per claim"; REQ:159 "\"Delivered\" means that a merged pull request from the claim did at least part of what the issue asks."; PLAN:132 lists as the seventh block only "the six label questions of section 3"; PLAN:151 gives the practice histories "the claim moment T".
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): the labels decide which cases are drawn and every pass line; readers cannot answer questions about "at T" without T, nor apply rules they are not shown. The gap is inherited from the requirements and the design, but this task plan freezes the layout. Found by reviewer 1 and widened by the probe; both debaters accepted.
- **Default remediation:** Add T, the one-line rule for T (REQ:24) and the claimer's name to the reader case file; make Block 7 hold the opening paragraph of section 3, the six questions and the three rule bullets; say in part 8.4 that these items add to the copied lists and name them in the check at PLAN:139; give the practice histories of Task 7 the same blocks.

### Deviation D-M3: The last task contradicts checks of earlier tasks

- **Location:** PLAN:44, PLAN:172, PLAN:184-190
- **Mapped tasklist item:** Task 1, Task 7, Task 8
- **Spec section:** n/a (inside the task plan); REQ:359 for the overrule case
- **Evidence:** PLAN:44 "the only open field in the whole file is the line `Answer: OPEN (waits for the owner)` under point 4"; PLAN:190 "the file has no line containing `OPEN (waits for the owner)`"; PLAN:184 "Make no other change to `plan.md`."; REQ:359 "Another number: that number is written into the plan and into `score.py` before the first hash."
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): acceptance checks of Task 1 and Task 7 cannot hold together with the check of Task 8 at the end state, and the final review of a task package reports a check that a later change contradicts (QA:311). If the owner overrules the hold limit, the made-up set "11 holds among 40" marked not met (PLAN:166) would be wrong against PLAN:170, and Task 8 may not correct it. Ruled by the orchestrator after the debaters split: each graded one half as blocking. Read from the rule text; no run has shown it.
- **Default remediation:** Word PLAN:44 and PLAN:172 so they hold before and after Task 8 ("at least five" quoted answers; point 4 holds the open line or the recorded answer); let Task 8 also correct and re-check every made-up example that rests on an overruled answer.

### Deviation D-M4: A stale sentence gets frozen

- **Location:** PLAN:35, PLAN:184
- **Mapped tasklist item:** Task 1, Task 8
- **Spec section:** n/a
- **Evidence:** PLAN:35 has the first section say that point 4 is open; PLAN:184 lets Task 8 change the answer line and, on an overrule, the rules resting on the overruled answer; the first section is not among them.
- **Classification:** drift
- **Classification rationale:** Medium: the fingerprinted file would contradict itself in a summary line; no rule or number rests on it.
- **Default remediation:** Word the sentence so it stays true after Task 8, or let Task 8 update it.

### Deviation D-M5: "The claim's own work" is not defined for readers

- **Location:** PLAN:132
- **Mapped tasklist item:** Task 6
- **Spec section:** REQ:159-166
- **Evidence:** REQ:159 speaks of "a merged pull request from the claim"; no block of PLAN:132 says which pull requests count as the claim's own.
- **Classification:** drift
- **Classification rationale:** Medium, consumer-unknown, inherited from the requirements. The debaters split (medium against no defect); the probe's grade is kept because no consumer could be ruled out.
- **Default remediation:** Name the gap for the approver; a definition would be a new rule of the experiment.

### Deviation D-M6: One delivering pull request number only

- **Location:** PLAN:132
- **Mapped tasklist item:** Task 6
- **Spec section:** REQ:85, DESIGN:109
- **Evidence:** REQ:85 "one issue can need several pull requests"; DESIGN:109 keeps one `delivering_pr` per reader.
- **Classification:** drift
- **Classification rationale:** Medium, inherited from the design. It moves only the mark "finished an already open pull request"; no pass line changes.
- **Default remediation:** Say which number is written when several pull requests deliver, or name the gap for the approver.

### Declared departure (not a defect)

- **Location:** PLAN:25
- **Classification:** necessary
- **Rationale:** the request asks for the hash "into progress.md" (SRC:1); the task plan keeps it in `artifacts/plan.sha256` and has `progress.md` point to it, because the progress file accepts only its own record kinds. The approver is told.

### Notes (never repaired, listed for the record)

| Id | Note | Reference |
|---|---|---|
| M7 | The copied section 4 will say the plan holds "the owner's answers", though four are from Decide (the automated answering pipeline) and one from the coordinator; SUB:21 also says "owner's six answers" | PLAN:76, REQ:181 |
| M8 | Copied design part 5.2 points to parts 4.1 and 4.2, which are 8.1 and 8.2 in the plan file | PLAN:134-138, DESIGN:155 |
| M9 | The Risks line may carry "fewer than 6" outside section 6 | PLAN:35, PLAN:104, REQ:12 |
| M10 | The title of Task 7 says ten case sets, the body lists fifteen | PLAN:145-166 |
| M11 | "That criterion" has nothing to point back to | PLAN:116 |
| M12 | The early stop number occurs twice, the edit is worded for one | PLAN:116-121, REQ:292 |
| M13 | The quarter limit is named more than once inside section 6 (pass line 5, the exempt-holds rule and the sentence on Decide's answer); no number or outcome changes | PLAN:94-104, PLAN:22, REQ:233 |
| M14 | Made-up numbers rule against copied text; "HTML source comments" against "HTML comments" | PLAN:21-26, PLAN:43, REQ:24 |
| M15 | The failing-first check could name the exact FAILED line | PLAN:186-192 |
| M16 | The saved seconds object does not name the read of the open pull request list (inherited) | DESIGN:82 |
| M17 | Each reader's `kind` is asked for but not stored (inherited) | PLAN:132, DESIGN:109 |

Dropped in the debate: reviewer 1's finding that the collection cutoff is an undeclared new rule (the requirements and the design already speak of a collection date; the task plan only sets its value). Regraded in the debate: reviewer 2's blocking grade for M13, withdrawn by its own advocate.

## How the review ran

- Tier 1 card: `t1-card.md`, calibrated 0.78; the run could not stop there because all requirement rows are inferred.
- Tier 2: two reviewers (analyzer lens on the sonnet class, qa lens pinned to the haiku class), cards in `reviewer-cards/`, blind calibration 0.69 and 0.73 by a calibrator on the opus class. Reviewer 2's session answered from a different model than the pin (`panel/notes.md`), so no claim of verified independence is made.
- Debate and merge: `adversarial/adversarial/debate-transcript.md`, `adversarial/adversarial/invariant-probe.md`, `adversarial/merged-output.md`, `adversarial/merged-verdict.yaml`.
- Input files unchanged during the run: the hash over the 8 input files was recomputed before this report and equals the first one.

## Dropped citations (evidence check)

The evidence check read all 52 references again. It kept all 17 findings and all 10 request rows. It dropped one side reference, which makes the status `partial`:

- Dropped: REQ:292, cited in the first draft for "on an early stop the fields of unrun checks are left out". The line says only that each unrun pass line is marked "not measured: stopped early", that the replay never ran and that the result ends in FAIL. The sentence is now given as the review's own proposal without a citation.
- Corrected, statement true: row INF-007 pointed at PLAN:80; the supporting line is PLAN:24.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 52` = 0.02

[INFERRED] A strict final review would refuse to close the task package because of D-M3; this follows from QA:311 and has not been observed in a run.

## Recommendations

### Recommendation R-1: Add the result file layout to Task 6

- **File:** `.dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md` (on a copy, by the plan repair step)
- **Change:** Add design part 4.6 as part 8.8 and name it in the acceptance check of Task 6, with the early stop sentence.
- **Verifier:** the repaired Task 6 names part 4.6 in its body and its check; re-review.
- **Linked deviation(s):** D-M1
- **Priority:** P0

### Recommendation R-2: Complete the reader case file

- **File:** same file
- **Change:** Add the claim moment, its rule, the claimer's name and the section 3 rules to the fixed layout, declare them as additions to the copied lists, and give the practice histories the same blocks.
- **Verifier:** the checks of Task 6 and Task 7 name each added item; re-review.
- **Linked deviation(s):** D-M2
- **Priority:** P0

### Recommendation R-3: Make the checks of Task 1 and Task 7 hold after Task 8

- **File:** same file
- **Change:** Reword the two checks and widen Task 8's overrule step to the made-up examples.
- **Verifier:** no acceptance check of Tasks 1 to 7 is false after Task 8 as written; re-review.
- **Linked deviation(s):** D-M3
- **Priority:** P0

### Recommendation R-4: Repair the three medium findings in the one medium pass

- **File:** same file
- **Change:** Keep the first section true after Task 8; say which delivering pull request number is written; name the "own work" gap for the approver.
- **Verifier:** final review.
- **Linked deviation(s):** D-M4, D-M5, D-M6
- **Priority:** P1

### Recommendation R-5: Tell the approver the plan's own choices

- **File:** n/a
- **Change:** In the approval request name the hash location, the seed 1673, the collection date 2026-12-25 and that SUB:21 says "owner's six answers".
- **Verifier:** the approval request text.
- **Linked deviation(s):** none
- **Priority:** P2
