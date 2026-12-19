6cdde4c7ee590e7909ed7267b658d7e5fc48f7a5
tree=03a46d35e5d16539203dc22d632beb2042d7bc9b
review-1 (A1) of T7: confirmed blocking findings
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:467 first=start origin=new: Gh.write has not the signature the task names (call_name, args, input_text=None, tmp_dir=None)
F1.2 sev=blocking trigger=B4 ac=scope at=tests/skills/iteration_plan/test_gh.py:468 first=start origin=new: the rewritten scan allows write text in validate_write, which the task does not allow
