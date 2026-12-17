2404522b881b78988b17eb097cf61648c85cc2cb
family: map25-live-task
defect form: a map row says less than the code raises (a story whose task is not a live task)
search: grep -n -F "stories of the tasks are the stories of the plan" src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
before: 50:| `MAP-25
coupled sites: tests/skills/test_iteration_plan_protocol.py MAP_CONDITIONS["MAP-25"]; drift-sweep-i2c.md MAP-25 row

family: map23-quote-in-source
defect form: a map row does not say where the approver quoted words must be found (in the ruling source)
search: grep -n -F "approver's quoted words" src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
before: 48:| `MAP-23
coupled sites: tests/skills/test_iteration_plan_protocol.py MAP_CONDITIONS["MAP-23"]; drift-sweep-i2c.md MAP-23 row
