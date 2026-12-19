review: 1 of 3

# Reflect report (UC-1, pre-execution): plan TASK-WF-fixRound2Source-20261216-234211

Mode: pre. Tier reached: 1 (one `reflect-reviewer`, grounded in the code; the calibration was done inline by the orchestrator, because no second reviewer was started; this is the same Tier 1 shape as the plan review of fix round 1). Spec: `.dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/source.md`. Tasklist: `.dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/TASK-WF-fixRound2Source-20261216-234211.md`. Base commit 4cf7e6969.

Coverage: every item of the source (B-3 with eight lines, B-4 with four places, M-10, M-11, M-12, M-13, M-14, M-16) lands in a task. The code lines the plan cites were read by the reviewer and agree with the plan, except where a finding below says so.

## Findings

F1 | Blocking (Decision) | Task 1 criterion 2 (also Task 4) | The criterion says to call the verb again later "only for `why=changing`". The code has a third outcome, `reset` (a worker flipped the status itself), that also exits 1 and where a later call is right. Following the plan as written would tell a session that the third outcome needs nothing more, and the run would stall. | `scripts/lib/cards.py:437-443`, `scripts/iterplan.py:1089-1093`, `source.md:37` | Repeat the call for `changing` and for the flipped-status case; replace the worker only for `deadline`.

F2 | Blocking (Decision) | Task 6 body (last sentences) and criterion 3 | The plan adds a grep sweep of the design page and allows a "further hit" to be cut or rewritten outside the eight lines. The source fixes the scope at eight lines (`make exactly the changes listed`, the old false statements stay). The grep for "paired negative" also hits lines 51, 143, 744, 844, 857 and 858 of `docs/designs/sc-iteration-plan.md`, which describe other tests that still exist. | `source.md:9`, `source.md:11`, `source.md:44` | Remove the sweep and limit the diff of the design page to the eight lines.

F3 | Medium | Task 7 `Depends on` | Task 7 depends only on Task 6, so a run ordered by dependencies could start Task 7 with Tasks 4 or 5 unfinished. | plan lines 40, 54, 97, 108 | Task 7 lists Tasks 3, 4, 5 and 6.

F4 | Medium | Task 8 and its first criterion | The plan adds a comparer the source does not list and narrows the stop rule to files this round changed. | `source.md:49`, `source.md:44` | Follow the source: readers on the changed prose files, stop when a round has no Blocking item; findings in untouched files are logged, not fixed.

F5 | Note | Task 6, line 279 | "A test enforces the no-literal rule" is broader than the test (seven deny-listed names, three literal patterns, five-digit runs). The source dictates the wording. | `tests/skills/test_iteration_plan_protocol.py:32-49`, `:254-268` | Wording only.

F6 | Note | Task 1 row and Task 2 cell | The clauses read as if `--amend-config` always saves the run; it moves the hash only when a key changed. The plan's wording is literally true. | `scripts/lib/intake.py:688-704` | Say "not taken in".

F7 | Note | Task 4 | It cites only `iterplan.py:1089-1100`; `check buckets` and `check links` use the same labels at about `:1200-1206` and `:1407-1419`. | `scripts/iterplan.py:1190`, `:1385` | Cite all three.

F8 | Note | Tasks 7 and 9 | The status sentence of section 11 says later subsections are filled when done; it is stale once 11.2 exists. | `result-strip-planning.md:601` | Note only.

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 1 criterion 2 says to call the verb again later only for why=changing; the reset outcome also exits 1 and a later call is right.","refs":["M-10"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/TASK-WF-fixRound2Source-20261216-234211.md","line_start":35,"line_end":35,"quote":"The exit legend says to call the verb again later only for `why=changing`"},{"role":"spec","path":"src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py","line_start":437,"line_end":443}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"Task 6 adds a grep sweep and allows edits outside the eight design page lines that the source lists.","refs":["B-3"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/TASK-WF-fixRound2Source-20261216-234211.md","line_start":86,"line_end":91,"quote":"First grep the page for `check_layout`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/source.md","line_start":44,"line_end":44}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 7 depends only on Task 6, so Tasks 4 and 5 may be unfinished when it starts.","refs":[],"anchor":"Depends on: Task 6","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/TASK-WF-fixRound2Source-20261216-234211.md","line_start":97,"line_end":97,"quote":"Depends on: Task 6"}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 8 adds a comparer the source does not list and narrows the stop rule to changed files.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/TASK-WF-fixRound2Source-20261216-234211.md","line_start":110,"line_end":113,"quote":"and one fresh comparer on the whole skill folder against the template of section 1 of the result file"}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No-literal wording is broader than the test.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/TASK-WF-fixRound2Source-20261216-234211.md","line_start":86,"line_end":86}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The amend clause could read as a guarantee.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/TASK-WF-fixRound2Source-20261216-234211.md","line_start":34,"line_end":34}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 cites only the check cards lines.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/TASK-WF-fixRound2Source-20261216-234211.md","line_start":66,"line_end":66}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A status sentence of section 11 goes stale.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-234211/TASK-WF-fixRound2Source-20261216-234211.md","line_start":119,"line_end":125}]}
```

## Checked

Coverage of every source item; the code lines `state.py` 179-192, 663-723, 747-762; `workers.py` 248-263, 494-509; `closeout.py` 60, 225-261, 463-490; `iterplan.py` 240-242, 380-410, 1080-1100, the `status` verb; `apply.py` 473-488; `readycheck.py` 342-358; `qa.py` 120-140; the design page lines 279, 571, 828, 830, 852, 854, 855, 1195 at base; the ten and nine tests; `test_boundaries_match_the_skill_will_do_and_will_not_do` (needs Task 1 first, which Task 2 declares); the user guide rows 487 and 489. No test, `make` target or lint was run.

blocking=2 medium=2 note=4
