b83e4aca32861cb780424b27e80542c3f6d7e2c1
## family static-test-pin-not-unique
defect: a static text pin that occurs more than once can survive the removal it should catch
command: grep -n -F 'TaskStop' tests/skills/test_issue_allowed_files_agent.py
before:
48:    "stop the finder with `TaskStop`",
coupled: LIMIT_PARTS and the removal test
after:
48:    "When the timer ends first after its full 20 minutes, stop the finder with `TaskStop`",
49:    "when that one is cut off too, stop the finder with `TaskStop`",
