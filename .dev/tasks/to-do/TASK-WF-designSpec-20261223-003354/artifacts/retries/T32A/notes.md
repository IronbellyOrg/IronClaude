640c754ff326a3ece1765f49eb78fb89a0a8f6d9
A1 r1-1 F32A.1 minor src/superclaude/cli/review/handoff/eval/score.py:332 ac=scope n,n,n,n the pair got one more rerun case than other models (fixed anyway, before the lock).
A1 r1-1 F32A.2 minor src/superclaude/cli/review/handoff/eval/runner.py:604 ac=AC2 n,n,n,n the per-call row.jsonl keeps status substituted while models.jsonl says served; both keep the raw served name.
A1 r1-1 F32A.3 blocking /home/coder/.cache/handoff-eval/handoff-1402-20261223/study/analysis-plan.md:55 ac=AC5 n,y,n,n the plan sentence claimed more than the code does (fixed in A2).
A2 r2-1 F32A.1 blocking analysis-plan.md:11 n,y,n,n said 25 key facts, the cases hold 29 (fixed in repair).
A2 r2-1 F32A.2 minor runner.py:589 n,n,n,n the per-call row.jsonl status differs from models.jsonl (now stated in the analysis plan).
A2 repair: analysis plan checked against the code twice more, last check zero findings (2026-12-23T10:21Z).
