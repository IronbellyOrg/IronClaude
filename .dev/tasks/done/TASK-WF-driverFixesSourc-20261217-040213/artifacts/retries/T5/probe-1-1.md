0b772c1a8b0231aa76d9f4070a13757dd7c58e4a
family: ac-text-conflict
defect form: a phrase the AC wants absent from the whole page still occurs on other lines that the task says to leave unchanged
command: grep -n -F -e "paired negatives" docs/designs/sc-iteration-plan.md
before-output:
143:tests/hooks/test_iterplan_worker_guard.py   the guard's paired negatives (section 14)
858:- `tests/skills/iteration_plan/test_worker_preflight.py`: the guard preflight of section 8, with the estimator's branches (`tests/skills/test_issu
coupled sites: none; the two hits (143, 858) state other true facts (the hook test and the preflight tests do use paired negatives)
fix pass decision: no edit. Removing the phrase from lines 143 and 858 would make AC1 true and break AC2 ("exactly those two lines changed") and the task's "Change nothing else on the page"; the source (M-17) asks only for the two edits already made. The AC text is plan text and the plan is frozen after the first start line.
