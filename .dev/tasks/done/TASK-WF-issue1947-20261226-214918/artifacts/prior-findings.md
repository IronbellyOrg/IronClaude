```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 1
confidence_calibrated: 0.84
citations_total: 33
citations_revalidated: 33
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the work plan for issue 1947 (two leftover faults of the cost record session reader: a wrongly read heredoc tag, and a crash of the check against real saved session files) against the text of that issue, before any code is changed. It is a quick review by one reviewer.
What each answer does: No answer needed. The plan has no blocking finding. Two Medium findings are repaired by the plan workflow in its one Medium pass; one Note is recorded only.
Risks: a quick review has one reader and no second opinion. The source has no numbered requirements, so the requirement list was read out of the text (7 rows) and matched by word overlap; the review was held at one reviewer only because the caller asked for depth quick.

WARN: the calibrated confidence is 0.84, below the 0.85 at which a review normally goes to a panel of reviewers; it stayed with one reviewer because of the explicit `--depth quick`.

All 33 citations were re-read (32 by the independent validator, 0 dropped; the one added after its run, E14, by the reviewer), although the sampling rule would have allowed fewer above 20. A check that drops nothing is flagged for spot checks (`zero-drop-flag: true`).

WARN: `coverage_degraded: parsed-sparse` (7 inferred rows, 0 parsed). The rule that sends such a review to a panel of reviewers was overridden by the explicit `--depth quick`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "A heredoc opener whose tag is not followed by a blank, a shell operator or the line end is treated as an opener that cannot be read: nothing after it in that command counts as an executed record write, and the package is rejected instead of miscounted." | .dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/source.md:27 | Task 1 (containment 0.86) |
| INF-002 | "The valid forms pinned today still pass (`uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q`)." | .dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/source.md:28 | Task 1 (containment 0.94) |
| INF-003 | "The check against real saved session files ends on its own with a count, or with a clean error that names its limit, never with a crash. Its running time on the 5 newest real finished packages is measured and written into the README." | .dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/source.md:29 | Task 3 (containment 0.83) |
| INF-004 | "The cause of the earlier exit code 139 is named with evidence, or stated as not found with what was tried." | .dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/source.md:30 | Task 3 (containment 0.90) |
| INF-005 | "The README \"Known limits\" section says what is confirmed on real files after the fix." | .dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/source.md:31 | Task 3 (containment 0.89) |
| INF-006 | "The fix should make the reader refuse what it cannot read, not add another special form." | .dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/source.md:11 | none (best 0.50) |
| INF-007 | "The reader reads timestamps and tool call inputs of saved sessions; no message text may leave it, and no saved session file is copied into git." | .dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/source.md:34 | Constraints (containment 0.80) |

Union coverage: 6 of 7 rows matched (0.8571). INF-006 is unmatched by the word rule only; the plan says the same thing in other words at `.dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md:34` ("No new tag form is accepted by this task").

## Evidence

Each line is one checked statement with its place.

- E1. `_OPENER` requires nothing after the tag, so a quoted tag ends at its closing quote: `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:271`.
- E2. `_executed` is defined at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:274` and called by `_derive` at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:328`.
- E3. `_uses` is defined at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:249` and called at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:303`, `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:393` and `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:394`.
- E4. The check leaves its loop after the first package it reads: `.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:115`. It returns 0 or 1: `.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:120`.
- E5. `candidates` reads every session file and helper file into memory: `.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:33`.
- E6. The module docstring says the check reads no runtime id at start: `.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:1`.
- E7. The README entry on the real-file check says "not confirmed on the current code": `.dev/eval-workspaces/exp-cost-recording/README.md:106`. The README documents `main(argv)` at `.dev/eval-workspaces/exp-cost-recording/README.md:45` and the heredoc tag rule at `.dev/eval-workspaces/exp-cost-recording/README.md:61`.
- E8. The plan keeps the stop after the first package read: `.dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md:24`.
- E9. The plan's reproducing step says "under a time limit" and names no value: `.dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md:54`.
- E10. The plan's acceptance criterion asks for the cause with evidence: `.dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md:61`.
- E11. The plan makes Task 3 write the tried count into the README: `.dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md:75`.
- E12. The plan's privacy constraint: `.dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md:22`.
- E14. The plan says `candidates` reads every session file and helper file "into memory at once": `.dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md:52`. The code reads one session file with its helper files per loop turn (see E5).
- E13. The source reports the 38-minute limit and exit code 139: `.dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/source.md:15`.

## Deviations

A pre-execution review has no completed work, so this table lists the findings on the plan, each with one grade.

| Id | Label | Grade and finding | Evidence |
|---|---|---|---|
| F1 | MAJOR | Medium: Task 2 tells the implementer to reproduce the crash "under a time limit" but names no value and no way to keep evidence when the limit is hit. The interpreter's fault handler prints a stack only on a crash signal, and a profiler loses its data when the process is killed, while the earlier run ran into a 38-minute limit. A first reproducing run can end at the limit with nothing that says which function the time went into, which the same paragraph asks to be written down (the acceptance criterion also allows "not found"). Corrected, Task 2 would name the limit value and how a stack is obtained at the limit. No decision, acceptance check or number of the plan changes, so it does not block. | E9, E10, E13 |
| F3 | MAJOR | Medium: Task 2 states as fact that `candidates` reads every session file and helper file of every matching projects folder "into memory at once". The code holds one session file and its helper files at a time and replaces them on the next loop turn. The sentence is offered as one of two suspicions for the crash, so it can send the implementer after a cause the code does not have. Corrected, the suspicion would say that every file is read in full, one session at a time. Task 2 measures before it fixes, so no decision or acceptance check rests on the sentence, and it does not block. | E5, E14 |
| F2 | MINOR | Note: the source asks for the running time "on the 5 newest real finished packages", and the check stops after the first package it reads, so the run with `--max 5` can end after fewer than 5 packages. The plan already makes Task 3 write the tried count into the README, so this is wording only. | E4, E8, E11, INF-003 |

No blocking finding. No finding carries the label HIGH.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","anchor":"with the interpreter's fault handler switched on and under a time limit","claim":"Task 2 names no value for the time limit of the reproducing run and no way to get a stack when the limit is hit, so the run can end with no evidence of where the time went.","refs":["INF-004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md","line_start":54,"line_end":54,"quote":"with the interpreter's fault handler switched on and under a time limit"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/source.md","line_start":15,"line_end":15}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","anchor":"reads every session file and helper file of every matching projects folder into memory at once","claim":"Task 2 says candidates reads all session and helper files into memory at once; the code holds one session and its helper files at a time.","refs":["INF-004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md","line_start":52,"line_end":52,"quote":"reads every session file and helper file of every matching projects folder into memory at once"}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The running time on the 5 newest packages can be that of a run that stops after fewer than 5; the plan already reports the tried count.","refs":["INF-003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md","line_start":24,"line_end":24},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/source.md","line_start":29,"line_end":29}]}
```

follow-up candidates: F1 and F3 (Medium; repaired by the Medium pass of the plan workflow when it runs).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 33` = 0.00

## Recommendations

### Recommendation R-001: Name the time limit of the reproducing run and how a stack is obtained at the limit

- **File:** .dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md
- **Change:** In the second paragraph of Task 2, give the limit a value and say how the stack is printed when the limit ends the run (for example a kill with the abort signal, which the fault handler answers with a stack, or the fault handler's own timed dump).
- **Verifier:** Re-read that paragraph: it holds a value and a method. After the build, `./artifacts/t2-cause.md` of the package names a function.
- **Linked deviation(s):** F1
- **Priority:** P2

### Recommendation R-002: Correct the sentence on how `candidates` reads files

- **File:** .dev/tasks/to-do/TASK-WF-issue1947-20261226-213419/TASK-WF-issue1947-20261226-213419.md
- **Change:** In the first paragraph of Task 2, replace "into memory at once" by what the code does: every file is read in full, one session file with its helper files at a time.
- **Verifier:** Re-read that paragraph beside `.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py` lines 31 to 36.
- **Linked deviation(s):** F3
- **Priority:** P2
