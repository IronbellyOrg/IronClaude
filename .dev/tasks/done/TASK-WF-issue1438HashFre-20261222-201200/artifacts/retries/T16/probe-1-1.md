1694f1d7a799cd0b24918dc7cdaf758c07401b92

## families: qwen-arm-omitted, qwen-seat-claim

- Defect form: the passing qwen4-max setup is treated as one that no tier can seat.

- Search: grep -n -E 'qwen|four passing' on review-grader-evaluated.json and fallback-decision.md

Before:

.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:14:| qwen4-max | 35 | 1 | 4,707 | 14.5 | none |
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:28:- No template for qwen4-max: no one-seat template returns it from a plain `panel resolve`.
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:30:- `review-grader-evaluated.json` lists the four passing setups that a tier can seat, gpt-6.1-sol included, s
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:34:The frozen scores say none (`fallback.uncovered_families` is empty), because they count qwen4-max as shippab
- Coupled sites: fallback-decision.md table row and the list sentence; comparison.md:111 already states the tier3 case.
after:
src/superclaude/cli/review/data/review-grader-evaluated.json:7:    {"id": "qwen4-max", "seats": ["qwen4-max"], "mode": "majority", "tiers": ["tier3"]},
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:14:| qwen4-max | 35 | 1 | 4,707 | 14.5 | tier3, only when glm-5.4 is excluded (a GLM judge) |
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:28:- No template for qwen4-max: no one-seat template returns it from a plain `panel resolve`.
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:30:- `review-grader-evaluated.json` lists all five passing setups, gpt-6.1-sol and qwen4-max included, so a cal
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:34:The frozen scores say none (`fallback.uncovered_families` is empty), because they count qwen4-max as shippab
