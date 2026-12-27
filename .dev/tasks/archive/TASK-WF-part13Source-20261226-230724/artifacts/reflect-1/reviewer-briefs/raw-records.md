# Raw records of reviewer replies that could not be used as cards

## Reviewer 1 (analyzer, sonnet seat), attempt 1, 2026-12-26T23:22Z: cut off inside finding F7

The reply reached the orchestrating session cut off by the channel ("[result truncated ...]"). The follow-up message that would have asked for the rest was refused by the session's launch-level guard (tool SendMessage, to p13-rev-1: "Blocked: starting or messaging another agent or session"). The orchestrating session did not read the helper's session record (coordinator's ruling of 2026-12-26 22:25 UTC) and did not complete the block itself. Attempt 2 was started with the same brief and a stricter size rule. The text below is what arrived, unchanged; it is not a card and is not an input of the merge, but the orchestrating session checked its findings F2, F5 and F6 against the code (see the report's grounding notes).

Reviewer 1 card (analyzer): FAIL, 2 blocking and 5 minor findings.
Read: plan, source, installer lines 240-718, the changed tests, guide lines 440-535, changelog lines 1-50. Nothing was run.
The first pass's finding that the old two-copies test fails after Task 1 is confirmed (my F1). Its three medium findings are confirmed as minor (my F4, F3, F7). Its four notes change nothing in the build.
It missed the wrong read count in Task 2's check (my F2) and two points on Tasks 3 and 4 (my F5, F6).
The other installer, test, guide and changelog line numbers I compared match, and the guide counts of 27 entries and 8 plugins are right.
Not checked: how Claude Code treats a plugin its marketplace no longer lists.
The message to the team lead was blocked by the launch-level guard, so this card is only in this reply.

## Findings block

```
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 cannot end green: the test at tests line 905 stays until Task 2, but `stale` is now empty, so installer lines 491-504 print the advice and test line 944 fails; line 956 also uses the removed constant. Remove that test in Task 1.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md","line_start":45,"line_end":53}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 2 check cannot pass: it expects two reads of `_RENAMED_PLUGINS` in apply_settings_defaults. There is one (installer line 274); line 276 reads `old_id`, and the only other read (line 490) is removed. Say one (also plan line 69).","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md","line_start":76,"line_end":76}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 3 tests lack a start state: the catalog is written only if a shipped pinned plugin is on (installer 509-513), and a second run is quiet only if it is installed at its pin. Start from `_pinned_home`, else the keep tests pass before the edit.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md","line_start":91,"line_end":100}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The hyphen-only search misses `UNDERSTAND_ANYTHING_SHA` and three underscore test names that Task 1 removes, against the per-name search rule (plan line 23). Use -i -E 'understand[-_]anything|Lum1104' here and at line 140.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md","line_start":37,"line_end":37}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 keeps any on-disk entry the settings name, pinned or not. The installer itself adds each default's key (lines 271-277), so a later release can no longer withdraw a pin by dropping it. State this in the open point for the approver.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md","line_start":89,"line_end":89}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The required guide sentence is false in one case: deleting the key drops the kept entry only if Ponytail or TypeSafe is on; otherwise the installer never rewrites the catalog (lines 509-513). Add that condition.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md","line_start":115,"line_end":115}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","cla
[result truncated]
```
