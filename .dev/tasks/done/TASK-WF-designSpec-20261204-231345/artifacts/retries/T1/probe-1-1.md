f630407135116da8f9720b2fde15a3aeffd1700e
family never-raises-malformed-shape: a tool_use input or tool_result id read without a type check (reviewer quoted tests/paid/timing.py:269 and :289 of the reviewed tree r1-1)
command: grep -nE 'get\("input"\)|get\("tool_use_id"\)|\["tool_use_id"\]' tests/paid/timing.py
coupled sites: tests/paid/timing.py check_scan first pass (command lookup) and second pass (tool_use_id lookup)
before: (not captured; the fix was made from the reviewer's quoted lines before this entry was written; recorded in the run report)
after:
after: 116:                questions = (block.get("input") or {}).get("questions") or [{}]
after: 169:                (block.get("input") or {}).get("command")
after: 269:            args = block.get("input")
after: 290:                or not isinstance(block.get("tool_use_id"), str)
after: 291:                or block["tool_use_id"] not in check_calls
after: 339:                        tool_use_id=str(block.get("tool_use_id")),
after: 406:                done.add(str(block.get("tool_use_id")))
after: 408:                command = (block.get("input") or {}).get("command")
after: 472:                results.setdefault(str(block.get("tool_use_id")), when)
after: 474:                command = (block.get("input") or {}).get("command")
note: the four after-hits (lines 406-474) are pre-existing helpers outside check_scan that Task 14 deletes or Task 2 rewrites; not edited here (outside this task's scope).
