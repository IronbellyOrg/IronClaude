review: 3 of 4

Change asked by the coordinator (2026-12-27): the plan recognises the skill's own ClickUp tasks by exact description lines, and nothing shows ClickUp returns a description as sent.

| Id | Grade | Task | Finding and fix | Evidence |
|---|---|---|---|---|
| C1 | Blocking (Decision): | 2 | A reformatted description would make retries stop where today they find the task by name. Fix: both comparisons ignore leading bullet markers, backslash escapes and blank lines; test with `*   ` bullets. | tests/skills/iteration_clickup/world.py:147-154 |

## Findings block

```findings-v1
{"id":"C1","severity":"CRITICAL","blocking":true,"category":"other","anchor":"is this skill's item, anything else is not","refs":[],"claim":"A description ClickUp reformats would not be recognised."}
```
