---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planTheChangeFor-20261216-072340
version: "1"
priority: High
created_date: "2026-12-16"
---

# Make every rule agree with the new standing order O1 (issue 1350)

Source: ./source.md
Goal: No rule in src/superclaude says that a failed plan review goes to the owner, or caps the plan-review fix loop at 2 fix cycles. The workflow remediation loop, standing order O8, the coordinator plan-approval guide and their tests all say 3 fix cycles (4 reviews), with a stop when the same blocker returns twice; the one part the script cannot enforce is written down as a remaining gap.

## Constraints

- Edit src/superclaude only. The four tracked mirrors under plugins/superclaude (remediate.py, remediation.md, the workflow SKILL.md and commands/workflow.md) are copied from src byte for byte in the last task; no other path under plugins/ or .claude/ is touched, and nothing under .claude/ is staged.
- Standing order O1 (src/superclaude/core/WORKER-CONTRACT.md line 328) and the Pragmatic output style cap are already correct; do not edit them.
- New stop, in the owner's words (2026-12-14): "keep the stop in place if it runs into the same block or twice". Read here as: a blocker that is still open or regressed in the re-review of two fix cycles in a row stops the loop and goes to the owner, as an escalation, even when cycles are left.
- Out of scope and left unchanged, because they are different loops and not plan-review loops: the PR monitor loop guard (src/superclaude/pr_submit, exactly 2 fix cycles), /sc:release-testing (2 fix cycles, 3 passes), the 2 extra fix rounds of the coordinator merge authority (WORKER-CONTRACT.md line 332), the QA gate cycle tables in src/superclaude/templates/workflow, and spec-panel and stoprule (already 3 fix cycles, 4 reviews).
- No new dependency and no new script machinery for the same-blocker stop: blocker ids are numbered per review and are not stable, so the script cannot match them; the rule is written in the docs and the gap is reported in the pull request body.

## Phase 1: Contract and coordinator wording

## Task 1: Change standing order O8 and the WC-17 sentence in the worker contract

Edit src/superclaude/core/WORKER-CONTRACT.md. In the O8 bullet (line 335, begins "2026-12-03 (O8)") replace "a regeneration consumes one of the 2 fix cycles" with "a regeneration consumes one of the 3 fix cycles" and "both outside the 2-cycle cap" with "both outside the 3-cycle cap"; keep every other clause of O8 as it is, and append "Changed 2026-12-16 (issue 1350): the cap is 3 fix cycles (4 reviews), as standing order O1 says." In the WC-17 line (line 67), replace the end of its last sentence "and a failed or missing review stays with the person" with "a failed review runs the fix cycle of standing order O1 and a missing review stays with the person". Then edit tests/skills/test_worker_contract.py: in the STANDING_ORDERS table add to the O8 limits tuple the phrase "outside the 3-cycle cap" and "consumes one of the 3 fix cycles"; add a new test next to test_the_older_rules_carry_the_standing_order_reconciliations that reads the contract and asserts that "2 fix cycles" and "2-cycle cap" occur in neither the O1 nor the O8 bullet and that the WC-17 line contains "a failed review runs the fix cycle of standing order O1".

Acceptance criteria:
- WORKER-CONTRACT.md O8 reads "3 fix cycles" and "3-cycle cap", and no line of the O1 or O8 bullet contains "2 fix cycles" or "2-cycle".
- The WC-17 line no longer says a failed review stays with the person and still carries "(standing order O1)", "needs no ask, no `check-approval` and no reply", "(1) runs `superclaude issue-pipeline plan-hash" and "(6) continues only on `applied`", which tests/skills/test_worker_contract.py pins.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including the new pin that fails when the old wording returns.

## Task 2: Change the coordinator plan-approval guide and wave table row 3

Edit src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md: keep the "Scaffolding: this file is a placeholder" line and the Commands and Template lines; rewrite the Purpose line and the "Ends when" line so that a plan that passed review on disk needs no ask (standing order O1), a failed review runs the fix cycle automatically (surgical repair of blocking and Medium findings, at most 3 fix cycles and 4 reviews, never an ask to the owner), and only a missing review, an escalation after the cap, the same blocker returning twice, or a fix with serious downstream consequences is put to the person, whose own answer is recorded first. Keep the phrases "without asking" and "read that passing result itself" and do not reintroduce "from the person's own answer, and only then". Edit row 3 of the wave table in src/superclaude/skills/sc-coordinator-protocol/SKILL.md (line 62): the last column must name the passing case (keep "passed review on disk" and "(O1)"), the automatic fix cycle for a failed review, and the person's own answer only for a missing review or an escalation. Edit tests/skills/test_coordinator_protocol.py: in check_refs_agree_with_orders add an assertion that plan-approval.md contains "fix cycle" and does not contain "its review failed or is missing", and add a test in the style of test_the_old_plan_approval_ending_fails_the_agreement_check that appends the old purpose wording to a copy and expects the check to fail with a matching message.

Acceptance criteria:
- plan-approval.md and row 3 no longer say that a failed review waits for the person; both name the automatic fix cycle and the escalation cases.
- `uv run pytest tests/skills/test_coordinator_protocol.py -q` passes, including the new pin and the new failing-copy test.

## Phase 2: Remediation script cap

## Task 3: Raise MAX_FIX_CYCLES to 3 in remediate.py and update its tests

Depends on: Task 1

Edit src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py: set MAX_FIX_CYCLES to 3 (line 41, keep the trailing comment), update the comment above route() that says "for at most MAX_FIX_CYCLES cycles" only if it names a number, and change the `--fix-cycles` argparse help "(0 to 2)" (line 1706) to "(0 to 3)". The code in route() (`fix_cycles > MAX_FIX_CYCLES` and row R1 `blocking and fix_cycles >= MAX_FIX_CYCLES`), `_cycles()` and `_chain_cycles()` read the constant and need no other edit. Edit tests/skills/test_workflow_remediation.py: the constant pin at line 323 becomes 3; the bad fix-cycle value 3 in the parametrize list at line 336 becomes 4 and the comment "more than two fix cycles never exist" (line 364) with its fix_cycles=3 case becomes "more than three" with fix_cycles=4; every CLI and route case that expects escalate or a refusal at 2 cycles moves to 3 (around lines 632 to 650, 700, 788, 797, 821) and a case at 2 cycles now expects the same route as an unfinished loop would (surgical when blockers are open); add one new test that route(1, 0, 0, first_review=False, fix_cycles=2) is surgical and route(1, 0, 0, first_review=False, fix_cycles=3) is escalate, and one that a regeneration still counts as one of the 3 cycles.

Acceptance criteria:
- The tests show that `rm.MAX_FIX_CYCLES == 3`, route with 2 cycles and open blockers prints surgical, route with 3 cycles and open blockers prints escalate, and 4 cycles is refused with a ValueError and E-REMEDIATE-ARGS on the command line.
- The chain-length refusal (E-REMEDIATE-STATE) now fires for a chain of 4 fix cycles, not 3.
- `uv run pytest tests/skills/test_workflow_remediation.py -q -k "route or cli or chain or cycles"` passes.

## Phase 3: Workflow protocol docs

## Task 4: Change refs/remediation.md and add the same-blocker stop

Depends on: Task 3

Edit src/superclaude/skills/sc-workflow-protocol/refs/remediation.md. Row R1 of the section 1 table: "2 fix cycles already run" becomes "3 fix cycles already run". Section 2 fix-cycle paragraph (line 66): "At most 2 fix cycles (3 reviews in all, counting the first review)" becomes "At most 3 fix cycles (4 reviews in all, counting the first review)"; in the same paragraph add the sentence "The loop stops earlier, as on `escalate`, when a blocker that is still open or regressed in one re-review is the same blocker (same plan citation and same defect) as one that was open or regressed in the re-review before it: the owner's words (2026-12-14) are \"keep the stop in place if it runs into the same block or twice\". The re-reviewer card says so in its findings block; the script cannot match blockers across reviews, so this stop is applied by the run, not by `route`." Section 2a (line 70): "cap of 2 fix cycles" becomes "cap of 3 fix cycles". Section 4 header bullet (line 99): "`review: N of 3`" becomes "`review: N of 4`"; the final-review bullet (line 100): "`review: final, outside the 3-review cap`" becomes "`review: final, outside the 4-review cap`". Section 5 last bullet (line 111): "after 2 fix cycles" becomes "after 3 fix cycles". Section 6: "Blockers still open after the 2nd fix cycle" becomes "after the 3rd fix cycle, or the same blocker returning twice"; the stop definition for a worker with no user: "after 2 fix cycles" becomes "after 3 fix cycles, or when the same blocker returns twice". Update the pins in tests/skills/test_workflow_remediation.py that read this file (around lines 2617, 2631, 2660, 2738, 2772) to the new sentences, and add one test asserting that the ref contains "same block" and no longer contains "2 fix cycles", "2nd fix cycle", "of 3`" or "3-review cap".

Acceptance criteria:
- remediation.md contains no "2 fix cycles", "2nd fix cycle", "N of 3" or "3-review cap", and carries the owner's quoted words in the same-blocker sentence.
- `uv run pytest tests/skills/test_workflow_remediation.py -q -k "ref"` passes.

## Task 5: Change the workflow command file, the protocol SKILL.md and the return-contract field note

Depends on: Task 4

Edit src/superclaude/commands/workflow.md: line 54 "for at most 2 fix cycles" becomes "for at most 3 fix cycles"; line 95 "escalation after 2 fix cycles" becomes "escalation after 3 fix cycles or when the same blocker returns twice"; line 100 "at most 2 fix cycles; a regeneration counts as one" becomes "at most 3 fix cycles, stopping earlier when the same blocker returns twice; a regeneration counts as one"; line 102 "beyond 2 fix cycles" becomes "beyond 3 fix cycles". Edit src/superclaude/skills/sc-workflow-protocol/SKILL.md line 101: "at most 2 fix cycles (a regeneration counts as one)" becomes "at most 3 fix cycles (a regeneration counts as one), and the loop stops earlier when the same blocker returns twice". Edit src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md line 25: "fix cycles run (0 to 2)" becomes "fix cycles run (0 to 3)". Update the pins in tests/skills/test_workflow_remediation.py that read these files (around lines 2681, 2720, 2841, 2857) to the new sentences.

Acceptance criteria:
- A grep for "2 fix cycles" and "0 to 2" in these three files and in remediate.py prints nothing.
- `uv run pytest tests/skills/test_workflow_remediation.py -q` passes in full.

## Phase 4: Mirrors and verification

## Task 6: Copy the four tracked plugin mirrors and run the gates

Depends on: Task 5

Copy byte for byte: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py to plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py, src/superclaude/skills/sc-workflow-protocol/refs/remediation.md to plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md, src/superclaude/skills/sc-workflow-protocol/SKILL.md to plugins/superclaude/skills/sc-workflow-protocol/SKILL.md, and src/superclaude/commands/workflow.md to plugins/superclaude/commands/workflow.md. Run make sync-dev, then make verify-sync, make lint and the full test files touched. Do not stage anything under .claude/ (only .claude/settings.json is ever tracked); stage .dev/tasks with git add .dev/tasks.

Acceptance criteria:
- `diff -q` between each of the four src files and its plugins/superclaude copy prints nothing.
- `make verify-sync` and `make lint` exit 0.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_protocol.py tests/skills/test_workflow_remediation.py -q` passes, and `uv run pytest tests/skills -q -k "worker_contract or standing or remediation"` passes.
- `git status --short` shows no path under .claude/ staged.
