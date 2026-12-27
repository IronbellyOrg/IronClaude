argv: timeout 200 uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=16 of=17 truncated=no
raw: .dev/evidence/TASK-WF-part07Source-20261227-142155/t4-red-3-20261227T145440Z-a9034d9a.log sha256=a9034d9acd0eb57f46701d78e14aad9bda56d552a69290c23e7e30f22f46fcb7 bytes=2351 lines=17 redactions=0
@@ raw 2-17 sha256=ff3077a726694b5336445f0c2c1e0f8835d8e0312badb5f6b8c1cde098bb66a3
=================================== FAILURES ===================================
_____ test_a_file_changed_while_the_last_sides_are_judged_refuses_the_run ______
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:188: in test_a_file_changed_while_the_last_sides_are_judged_refuses_the_run
    assert len((folder / "results.jsonl").read_text().splitlines()) == 2  # the lines judged during the change: none
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   assert 4 == 2
E    +  where 4 = len(['{"added": {"chars": 70, "code": 3, "tests": 0, "total": 3}, "calls": [{"partial": false, "requested": "gpt-6.3-astra...: "B", "state": "valid", "tokens": {"cache_read": 15, "cache_write": 10, "input": 5, "output": 20}, "accepted": true}'])
E    +    where ['{"added": {"chars": 70, "code": 3, "tests": 0, "total": 3}, "calls": [{"partial": false, "requested": "gpt-6.3-astra...: "B", "state": "valid", "tokens": {"cache_read": 15, "cache_write": 10, "input": 5, "output": 20}, "accepted": true}'] = <built-in method splitlines of str object at 0x64f92a7e51d0>()
E    +      where <built-in method splitlines of str object at 0x64f92a7e51d0> = '{"added": {"chars": 70, "code": 3, "tests": 0, "total": 3}, "calls": [{"partial": false, "requested": "gpt-6.3-astra"... "B", "state": "valid", "tokens": {"cache_read": 15, "cache_write": 10, "input": 5, "output": 20}, "accepted": true}\n'.splitlines
E    +        where '{"added": {"chars": 70, "code": 3, "tests": 0, "total": 3}, "calls": [{"partial": false, "requested": "gpt-6.3-astra"... "B", "state": "valid", "tokens": {"cache_read": 15, "cache_write": 10, "input": 5, "output": 20}, "accepted": true}\n' = read_text()
E    +          where read_text = (PosixPath('/tmp/pytest-of-coder/pytest-4736/test_a_file_changed_while_the_0/folder') / 'results.jsonl').read_text
---------------------------- Captured stdout setup -----------------------------
frozen: 16 inputs, overall 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_file_changed_while_the_last_sides_are_judged_refuses_the_run
1 failed, 55 passed in 12.27s
