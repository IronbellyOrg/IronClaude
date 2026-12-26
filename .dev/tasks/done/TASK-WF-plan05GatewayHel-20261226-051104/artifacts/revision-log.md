# Revision 2 log

- old package: TASK-WF-plan05GatewayHel-20261226-050209
- new package: TASK-WF-plan05GatewayHel-20261226-051104
- old plan sha256: bb920fae1b9d3293437d4f95015a0133b77cf6adc998618cea0575abf25c1d8d
- review report: .dev/reflect/pre-TASK-WF-plan05GatewayHel-20261226-050209-review2/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 9, "note": 0}
- changed sections: Constraints, Task 2, Task 3, Task 4, Task 5, Task 6, Task 8
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:R1", "action": "applied", "reason": "The Task 8 description now requires an interactive run that sends /context, without the option that turns off slash commands, before the result may be recorded as unknown."}
{"id": "R2:M2", "action": "applied", "reason": "The Task 4 guard test bullet now also checks that the cooling-down 429 on the token-count path moves to the next model."}
{"id": "R2:M3", "action": "applied", "reason": "The Task 2 test bullet now has a delayed test server and an empty cache folder per bad wait value that must end with the model data file."}
{"id": "R2:M4", "action": "applied", "reason": "The Task 6 test bullet now requires the text given to the stand-in to start with 'map refreshed: '."}
{"id": "R2:M5", "action": "applied", "reason": "The first Constraints bullet now names README line 738 as a follow-up, with no README edit."}
{"id": "R2:M8", "action": "applied", "reason": "The Task 3 description now lists a very large positive length as a follow-up."}
{"id": "R2:M9", "action": "applied", "reason": "The Task 5 description now lists a model list reply that is valid JSON but not an object as a follow-up."}
{"id": "R2:M10", "action": "applied", "reason": "Task 5 case (d) now says how urlopen is replaced and asserts that the stand-in was called."}
{"id": "R2:M11", "action": "applied", "reason": "The Task 2 and Task 5 test bullets now ask for one parametrized case per value, and the Task 2 failing-run bullet now says nan, inf and 1e300 also dump an error."}
```
