<!-- Base: Variant 3 (reviewer 3, refactorer lens, requested class opus); incorporated: Variant 1, Variant 2; plan: refactor-plan.md -->

# Merged verdict (reviewer cards on the regenerated issue 774 plan)

Grades: Blocking, Medium, Note. Row IDs are the diff point IDs of this debate.

## Findings

| ID | Grade | Claim | Evidence |
|----|-------|-------|----------|
| C-101 | Blocking (Decision) | Task 1 states the owner's "stalled live worker waits for a person" rule and "an ended turn alone is never proof of death", but keeps the cause classes at :201 and forbids hunks outside 196-201 and 442. The untouched S3 row (:159, "L4 only with a stall proof") and S6 row (:162, "if the turn ends without `worker_done`, L4 within the budget") and the "stall proof" wording at :85, :87 still permit an L4 restart after an ended turn; :199 today counts "a transcript whose final agent turn sent no `worker_done`" as a positive proof. The contract would contradict itself. Fix: widen Task 1 to cover :159 and :162 (and :85, :87), or state that those restarts are person-directed (WC-6, :87). Dissent: advocate 3 and variant 3 graded it Medium because :87 and :196 gate L4 on a person; debate 2 of 3 Blocking. | plan:31,35,37; WORKER-CONTRACT.md:85,87,159,162,199,201 |
| C-102 | Blocking (Decision) | Task 8's acceptance grep `always none\|always passes none\|only none` cannot match the stale text, which reads "the issue watcher always passes `--pipeline none`" (backtick and `--pipeline` between "passes" and "none"). The check passes with no edit. Fix: a pattern such as ``always passes `--pipeline none` ``. | sc-issue-claim-pipeline-flag.md:21,43,45,66,78,87; plan:109; source.md:29 |
| C-103 | Blocking (Decision) | The architecture reference repeats the restart cap Task 1 removes ("1 per rolling 60 minutes and 2 per lineage" at :665 and :864, "1 per rolling 60 min, 2 per lineage" at :1748); Task 5 does not list those lines, so after Task 1 the reference contradicts the owner answer. Fix: add the three lines to Task 5 and an acceptance grep for "rolling 60". | SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:665,864,1748; plan:15,78-81; source.md:11,28 |
| C-104 | Medium | "Replace the pin at lines 443-447" is too wide: it takes in the dict header and the L1 pin at :446; the :448 pin pins sentences at contract line 199 that Task 1 rewrites, and the plan does not say to keep them. | test_worker_contract.py:443-450; WORKER-CONTRACT.md:193,199; plan:182 |
| C-105 | Medium | Line 77 is pinned by `test_the_coordinator_section_does_not_require_a_person_opened_coordinator` ("These bind the coordinator", "whether a person opened it or a script started it"); Task 2 qualifies that sentence with no keep-list. Dissent: advocate 2 graded it Note; debate 2 of 3 Medium. | test_worker_contract.py:4603-4608; WORKER-CONTRACT.md:77; plan:45,48 |
| C-106 | Medium | "Positive Orca proof as the only trigger" could be satisfied by deleting the person-directed trigger at :196 and :199, which S6 (:162) and WC-6 (:87) rely on. Task 1 calls positive Orca proof "the only trigger" for restarting a dead worker, but the L4 row also allows a person-directed cancellation with confirmed quiescence (WC-6). Dissent: advocate 2 graded it Note; debate 2 of 3 Medium. | WORKER-CONTRACT.md:87,162,196,199; plan:35 |
| C-107 | Medium (consumer-unknown) | Task 1's `git diff` hunk check fails after Task 2 edits the same file. Task 1's `git diff` acceptance check cannot hold once Task 2 edits line 77 and the area after 473 of the same file. Dissent: advocate 2 graded it Note; debate 2 of 3 Medium. | plan:37,43-45 |
| C-108 | Note | Task 11 describes pending approver and restart questions at requirements.md lines 105-106, but those lines hold statements about manual gates and automatic enabling, not pending questions; the acceptance bullet allows leaving them unchanged with a reason. | plan:134-139; requirements.md:103-107; source.md:68 |
| C-109 | Note | The coverage matrix omits the end-of-work restart boundary (source.md:45); the plan already covers it in Constraints. | source.md:45; t1-card.md:8-39; plan:25 |
| C-110 | Note | All three cards confirm that the four prior blockers (C-001, C-002, C-008, C-009) and the Medium defects of the first review (C-003 to C-007, C-010, C-011) are fixed. | plan:19-23,31-39,45,88,171,180-182 |
| C-111 | Note | Task 3's edit points match the live text of HOW-WE-WORK.md lines 371, 374 and 377. Task 2 is verified safe: the regex of `test_fixed_lines_equal_the_contract_template_word_for_word` takes only the first text block after the section 5 heading (lines 456-466); `test_the_full_submit_lines_equal_the_contract_section_five_copy` only checks presence; brief.py:121-127 swaps the line 463 string. Pins on the Never bullet survive if Task 1 limits its change to the restart clause. Task 3 is safe for mirrored copies. No new permission is granted. | HOW-WE-WORK.md:371,374,377; test_brief.py:388-408; test_brief.py:306-315; brief.py:121-127 |

<!-- Source: C-101 = Variant 1 finding 1 (claim and fix text), grade per debate (Change 1, Change 2); dissent from Variant 3 recorded -->
<!-- Source: C-102 = Variant 3 finding 1 (Change 1) -->
<!-- Source: C-103 = Variant 3 finding 2 (Change 1) -->
<!-- Source: C-104 = Variant 3 finding 3 (Change 1) -->
<!-- Source: C-105 = Variant 3 finding 4 (Change 1, Change 3) -->
<!-- Source: C-106 = Variant 3 finding 6 and Variant 1 finding 3 (Change 1, Change 3) -->
<!-- Source: C-107 = Variant 3 finding 7 and Variant 1 finding 2 (Change 1, Change 3) -->
<!-- Source: C-108 = Variant 2 finding 2 (Change 4) -->
<!-- Source: C-109 = Variant 2 finding 1 (Change 4) -->
<!-- Source: C-110 = Variant 1 finding 4, Variant 2 and Variant 3 adherence summaries (Change 4) -->
<!-- Source: C-111 = Variant 1 finding 5 and Variant 3 verified-safe notes (Change 4) -->

Counts: blocking=3 medium=4 note=4

## Shared assumptions

<!-- Source: Change 5, from diff-analysis.md and the debate transcript -->

| ID | Assumption | Status |
|----|------------|--------|
| A-101 | The restart-cap text in WORKER-CONTRACT.md is the only place the plan needs to change for the owner's restart answer. Variants 1 and 2 never looked outside the contract; variant 3 found three more lines (C-103). | REJECT |
| A-102 | The acceptance greps and pins named in the plan match the live text they test. All three cards assumed it; C-102, C-104 and C-105 turn on it. | QUALIFY |

## Verdict

<!-- Source: Change 6 -->

FAIL

Three Blocking findings (C-101, C-102, C-103), four Medium, four Note. Variant 2's PASS with notes was rejected by all three advocates. The Blocking findings are fixable in the plan text.
