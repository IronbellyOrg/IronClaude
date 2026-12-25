# Round 2, advocate 1 (for Variant 1, the analyzer card)

Short names for the reviewed files (PLAN, SRC, SUB, REQ, DESIGN) are the ones in `diff-analysis.md`.

## Response to criticisms (numbered 1 to 4)

1. **The cutoff complaint shows no defect. Conceded; I drop the item.** REQ:159 already makes the readers judge "up to the collection date", REQ:181 requires the plan to name that date, and REQ:201 keeps it on a rerun. The design passes the date to the collector as an argument (DESIGN:134), so a fixed date that differs from the run day is part of the design. PLAN:78 writes the cutoff into `plan.md` in the open, and PLAN:84 checks it. Applying the same cutoff to the "presumed good" shortcut keeps a rerun repeatable. My card also said PR text and branch lists have no date to filter on, but PLAN:78 never claims to filter them. I showed no wrong label and no conflicting input.

2. **The wrong "owner's answers" wording is only a note. Conceded.** The inventory bullet copied into section 4 (PLAN:76, REQ:181) does say "the owner's answers". The answers themselves are recorded in section 9 with the right source each, including "not an owner decision" (PLAN:38), and Task 1's check requires that sentence (PLAN:44). A reader who looks for who answered finds it correctly where the answer is. The fault is a wrong label on a list entry. I still recommend the one-line fix, because the same file would otherwise describe its own answers two ways.

3. **The old part numbers are only a note. Conceded, as in round 1.** DESIGN:155 says "4.1" and "4.2", which become 8.1 and 8.2. Section 4 of `plan.md` gets no numbered parts (PLAN:76-80), so the old numbers point nowhere rather than at the wrong rule. PLAN:140 describes the function's input in words, so no one would build a different function. PLAN:138 should allow the two number changes.

4. **My repetition example is weaker than Variant 2's. Conceded on the example, not on the grade.** Task 4 orders the sentence "Decide's answer: one quarter stands" (PLAN:97) and its search skips section 6 (PLAN:104). That survives a faithful run, while my "fewer than 6" leak (PLAN:35) is caught by the same search before the file is finished. I missed the better instance.

   The grade is different. PLAN:22 defines "stated once" as "given as rules only in section 6", with other sections pointing to the pass line. The ordered sentence sits in section 6, and it reports which answer approved the number; it sets no new or different limit. A count of one literal mention cannot be met anyway: the point 1 question and Decide's quoted answer both say "one quarter" and must be recorded (PLAN:38, SUB:21). If the owner overrules the quarter, Task 8 already orders the answer line "and every rule that rests on it" to change together (PLAN:184). So the risk I raised for Variant 2 in round 1 (copies drifting apart) is covered.

## Updated assessment of Variant 2

- Its second finding is better spotting than I gave it in round 1. It found the one repeat that the task itself orders and the check cannot see.
- It is still graded too high. Fixing it changes no number, verdict or behaviour, and Variant 2 does not mention that its own fix would also have to reword copied requirement text (REQ:233, REQ:235).
- Its third finding deserves more than I gave it. I said it was not about the plan. That is true, but its brief told it to audit the coverage table and report missing spans (`reviewer-briefs/reviewer-2.md:11`), and the finding is correct.
- Its statement that all remaining acceptance areas have tasks is still too broad, because the reader case layout has no claim moment (PLAN:132, REQ:162-164). Advocate 2 now accepts this.

## New evidence (anything not presented in round 1, with file:line; write "none" if none)

- DESIGN:134: the collector takes `--collection-date` as an argument. This counts against my own cutoff finding.
- PLAN:184: an overruled answer must be changed together with every rule resting on it. This counts against blocking the repeated quarter.
- PLAN:187 with REQ:200 and REQ:254: after the first fingerprint, the stale "point 4 is open" sentence can only be fixed as a formal plan change with a new hash, and the result file must list it. This supports keeping it as medium.
- `reviewer-briefs/reviewer-2.md:11` and `:551-558`: the eight-row coverage table has no row for "from the rules in ... and the layouts in ..." or for rules being on record before any past claim is looked at (SRC:1).
- `t1-card.md:68`, under the review folder: the table is used to report "Union coverage: 8 of 8", and `panel/coverage.json:4-11` carries the same eight row ids. So the missing rows affect a number the review reports.

## Updated positions

| Item | Round 1 position | Round 2 position | Reason in one line |
|---|---|---|---|
| S-002 (how finely findings are split) | variant-1 | both-equal | Count is not quality; after my concessions most of Variant 1's extra findings are notes, though the stale "point 4" one stays. |
| C-001 (which repeat breaks "stated once") | variant-1 | variant-2 | Its repeat is ordered by the task and hidden from the check; mine is caught by that check. |
| X-001 (does a second mention block) | variant-1 | variant-1 | Same value, inside the section where PLAN:22 puts the rules, and no decision or number changes. |
| U-002 ("the owner's answers" wording) | keep, medium | keep, note | The answers themselves carry the right source and are checked (PLAN:38, PLAN:44). |
| U-003 (undeclared cutoff rule) | keep, note | drop, no grade | The requirements and design already provide a fixed collection date (REQ:159, DESIGN:134). |
| U-005 (stale "point 4 is open") | keep, medium | keep, medium | A false statement gets fingerprinted and needs a formal plan change to correct (PLAN:187, REQ:200). |
| U-007 (repeated "one quarter") | keep, note | keep, note | Real and worth a one-line rewording, but form only under the plan's own reading of "once" (PLAN:22). |
| U-008 (coverage table lacks rows) | drop, note | keep, medium | A correct finding inside the brief that affects the review's coverage figure, though not the plan. |
