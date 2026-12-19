persona: refactorer
model_class: opus

# Reviewer 3 card

Verdict: FAIL (2 blocking, 1 medium, 5 notes)

## Findings

1. Blocking (Decision). Task 1 would break an existing pointer in the contract. Task 1 adds the new lock sub-bullet "directly after" the private-index sub-bullet, so it becomes the last bullet of WC-9 (plan:28). The local-commit sub-bullet says the `--commit-tasks` pins "stay within the refs the last bullet of this rule allows" (src/superclaude/core/WORKER-CONTRACT.md:43). Today the last bullet is the one that allows `refs/superclaude/implement/` refs (WORKER-CONTRACT.md:46); after Task 1 that phrase would point at the lock bullet, which allows no refs. Task 1's acceptance criteria keep existing WC-9 sub-bullets unchanged (plan:38), so the executor may not repair line 43. The phrase appears nowhere else in the repo outside `.dev/`. Fix: put the lock sub-bullet before the private-index sub-bullet, or allow line 43 to name the private-index bullet directly.
2. Blocking (Missing). Two required behaviours are never checked: re-checking after each wait and carrying on as soon as the lock is gone (source.md:11), and not raising the bound for long hooks or adding Orca environment changes (plan:32, source.md:11). Task 1's prose asks for them (plan:30) but its acceptance list names only five phrases (plan:37) and Task 2 pins only those (plan:47, :50). The issue asks for a contract test for those requirements. Fix: add the continue-when-gone and re-check phrases, and ideally the no-raise phrase, to Task 1's acceptance list and Task 2's RULE_PHRASES list.
3. Medium. Two wordings for the age phrase: Task 1's description says "its age taken from the file's modification time" (plan:31) while the acceptance criteria require `age from its modification time` (plan:37); Task 2 copies phrases exactly (plan:50).
4. Note. Task 2 overstates what the existing removal test proves: `test_rule_check_fails_when_rule_removed` strips all phrases at once (tests/skills/test_worker_contract.py:1277-1283). A per-phrase pattern exists at `test_api_error_check_fails_when_individual_clause_removed` (:1227-1256).
5. Note. Task 3 partly repeats Task 2 (plan:58) and `_check_rule` searches the whole file (:897), so "inside WC-9" is tested for only one phrase; the failure companion does not say where to put the old sentence back.
6. Note. Task 5 lists `:46` among citations on lines 712-713 (plan:84); on line 712 it cites WC-10 (technical reference :712), an unrelated rule that stays as it is.
7. Note. Task 5's narrow citation scope leaves other stale line numbers (technical reference :292, :325, :712, :713); defensible, but the plan should say so.
8. Note. Task 3 does not need to depend on Task 2 (plan:56); harmless.

## Checked and found no defect

- Old sentence at WORKER-CONTRACT.md:46; WC-5 mapping at :61 unchanged by the plan.
- None of the five new phrases, nor "with the path", appears elsewhere in the contract.
- Task 1 alone keeps the tests passing (heading phrase and WC-9 stay on one line).
- Task 2 needs no new test code (test :1047-1049, :1276-1283; `_patched_copy` at :1207-1210).
- Task 3's section boundary works: `- **WC-10.` starts at WORKER-CONTRACT.md:47.
- Only one `index.lock` mention in the technical reference (:713); other WC-9 mentions at :190, :320, :712, :1361.
- Only one tracked copy of WORKER-CONTRACT.md; `make sync-dev` does not copy `core/` (Makefile:109-163).
- No test pins line numbers in the technical reference.
- sc-git-protocol safety refusal (safety.md:32) untouched, as source.md:27 requires.
- Task 5 is in scope (source.md:22). All 8 inferred requirements map to a task.

No commands or tests were run.
