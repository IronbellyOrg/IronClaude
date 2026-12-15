e5efb39f4a82204315ee23f61ca1550f117a6c41
# Family probe for review r1-1 (family `ac1-full-suite-red`)

defect form: a loop of the review engine created with the engine's default cap (now 4 reviews, was 3) while the skill's design and its tests expect three reviews
command: `git grep -n -F -e "review merge" -e "--cap" -- tests/skills/iteration_plan src/superclaude/skills/sc-iteration-plan-protocol`
before-output (files: tests/skills/iteration_plan and the skill folder):
- src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md:11 (the session's merge command, no `--cap`)
- tests/skills/iteration_plan/test_review_loop.py:818 (the `merge()` helper that runs the command "the way the session runs it", no `--cap`)
- src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md:19, data/error-codes.json:90, scripts/iterplan.py:1879, scripts/lib/qa.py:5, scripts/lib/review.py:3 (mentions of the command, not calls)
coupled sites: the sentence "At most three rounds run" (refs/review.md:3) and the `E-ITER-REVIEW-CAP` row (a cap of three rounds); `qa.check_cap` reads `cap_reviews` from the ledger, so the ledger's cap decides.
after:
- refs/review.md:11 now carries `--cap 3`; tests/skills/iteration_plan/test_review_loop.py:832 passes `--cap` `3` in the `merge()` helper; no call of `superclaude review merge` in the folder or the skill runs without it (the other hits are mentions).
