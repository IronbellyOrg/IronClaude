946c490fe4429f26a8fa9e450d3915d4a582778c
A1 r1-1 F32C.1 blocking eval/runner.py:437 a limit event copied from the reused run counted (fixed).
A1 r1-1 F32C.2 blocking eval/runner.py:578 time lost in parallel tries was added up (fixed).
A1 r1-1 F32C.3 blocking eval/runner.py:599 a proxy that never started lost no time (fixed).
A1 r1-1 F32C.4 blocking analysis-plan.md:11 wrong reason for citing P20 and P21 (fixed; coordinator to confirm they count).
A1 r1-1 F32C.5 minor stage_p is not the runnable rule (said in the plan).
A1 r1-1 F32C.6 blocking C1 still runs when a model fails identity (said in the plan).
A1 r1-1 F32C.7 blocking a third cause of lateness (said in the plan and docstring).
A1 r1-1 F32C.8 minor combos.py unlocked (now locked).
A1 r1-1 F32C.9 minor stale comment (fixed).
A2 repair r2-1: slow-model exclusion and wall-limit estimate (F32C.1, F32C.2) stated as built in the plan and open before the final lock; F32C.3 to F32C.7 wording fixed. 193 tests passed.
