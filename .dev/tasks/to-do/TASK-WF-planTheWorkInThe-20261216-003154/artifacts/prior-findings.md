review: 3 of 3

# Scoped re-review of the revised plan against the baseline

Candidate: `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-002452/TASK-WF-planTheWorkInThe-20261216-002452.md`
Baseline: `.dev/tasks/archive/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md`
Prior report: `.dev/tasks/archive/TASK-WF-planTheWorkInThe-20261215-224255/artifacts/reflect-1/REPORT.md`, section "Deviation D-M1".

(Saved by the coordinator from the reviewer's returned message, text unchanged except that the HTML-escaped diff markers are written as they are returned.)

## Step 1: Evidence block

BEFORE (baseline):
- slug: TASK-WF-planTheWorkInThe-20261215-224255
- Task 12 classification sentence: "classify every differing file in the result file as one of: owner change, E4 removal, moved to Iteration 5, README sentence, lane or count change, build stamp only; a differing file that fits none of these is investigated before moving on." The same paragraph had no `jq` comparison of the two `stories.json` files.
- Task 15 acceptance: "... and the changed handoff files fit the classes of Task 12 (a deleted `epics/E4-swill-ib.md`, deleted `features/E4*.md`, five deleted story files, changed owner text, the README sentence, build stamps)."

AFTER (candidate):
- slug: TASK-WF-planTheWorkInThe-20261216-002452
- Task 12 classification sentence: "... lane or count change, build stamp only, id renumbered with the same owner, feature file added, epic goal sentence reworded (D-M1); a differing file that fits none of these is investigated before moving on."
- New sentence in Task 12: "Compare the keys of the snapshot and the rebuilt `stories.json` with `jq`, save the result to `./artifacts/t12-stories-keys.log`, expect 5 removed, 21 new owners and 124 in total, and stop on any other result (D-M1)."
- Task 15 acceptance: "... and the changed handoff files fit the classes of Task 12."

## Prior blocking finding D-M1: resolved

Checked against the AFTER text only. The generator facts hold: `scripts/work-map.sh:60` sorts Iteration 4 stories first within a feature and `:83` prints `%s-F%d-S%d` from position; `scripts/epic-files4.py:207` writes `stories.json` as a list of story dicts with `key` and `owner`, and `:258` writes one feature file per feature id. Renumbered ids, added feature files and reworded-goal story files will appear in `diff -rq`; the three new classes name exactly these cases. Task 15 no longer contradicts Task 12. The numbers hold on a correct rebuild against the published `stories.json` (129 stories: Ryan 45, Clay 60, William 24) and Task 2: 5 removed (the five moved stories), 21 new owners (13 Clay stories that stay, 6 Ryan stories, Coder keys 10569 and 10505), 124 in total (129 minus 5). The 129 includes closed stories, which the plan keeps.

Status: resolved. No blocking finding is open.

## Findings (all origin=changed, none blocking)

1. Note: the `jq` comparison and its log sit in the step text but not in Task 12's acceptance criteria. Nothing named rests on it (the step says stop on any other result; line 172 ties the total to baseline minus five).
2. Note: "new owners" is not defined and the `jq` command is not given. On a correct rebuild, keys present in both files with a different owner give 21 (13 Clay, 6 Ryan, 2 Coder).
3. Note: the class "id renumbered with the same owner" does not name the story order number that the generator also shifts; the fits-none-so-investigate fallback covers it. No decision or number changes.

Not a finding: a Clay feature that held only moved stories would lose its feature file; the investigate-first fallback covers it.

## What I covered

Every hunk of the `diff -w` in the brief (slug line, Task 12 classification sentence, new `jq` sentence, Task 15 acceptance line); the prior D-M1 section against the AFTER text; `scripts/work-map.sh` lines 50 to 95 and `scripts/epic-files4.py` lines 195 to 275; the published `stories.json` and Task 2. No script was run; the rebuild does not exist yet, so exact counts can only be confirmed when Task 12 runs.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "R3-N1", "severity": "MINOR", "blocking": false, "category": "acceptance-wiring", "anchor": "save the result to `./artifacts/t12-stories-keys.log`, expect 5 removed, 21 new owners and 124 in total, and stop on any other result (D-M1)", "claim": "origin=changed. The jq comparison and its log sit in the step text but not in Task 12's acceptance criteria. Nothing named rests on it."}
{"id": "R3-N2", "severity": "MINOR", "blocking": false, "category": "wording", "anchor": "Compare the keys of the snapshot and the rebuilt `stories.json` with `jq`", "claim": "origin=changed. 'New owners' is not defined and no jq command is given. On a correct rebuild the number is 21."}
{"id": "R3-N3", "severity": "MINOR", "blocking": false, "category": "wording", "anchor": "id renumbered with the same owner", "claim": "origin=changed. The class name does not mention the story order number that the generator also shifts."}
{"prior": "D-M1", "status": "resolved"}
```
