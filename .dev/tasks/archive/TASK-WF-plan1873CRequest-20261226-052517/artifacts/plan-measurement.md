# Measurement made while this plan was written (2026-12-26, HEAD c6977b1fd)

Made by the plan's author with two throwaway scripts outside the repository. They printed counts only; no diff text was written anywhere. Task 3 of the plan repeats the candidate counts with the built program. The scripts are not kept; the rules they applied are the plan decisions "candidate rules" of the Constraints.

## Candidates

- Ledgers read (`.dev/tasks/done/*/progress.md`): 225. Task start lines: 1,966.
- Candidates before any secret scan: 82, in 55 packages. 20 packages hold two or more candidates. With at most two cases per package the supply is 75 cases; the draw needs 33.
- No candidate, by reason, in the order the rules are applied: a task id started twice 4; last task of its ledger 224; no usable snapshot id 0; not passed at first review 131; no file left in the task's files 16; a snapshot no longer in the clone 519; a binary file 0; no added line 23; outside 20 to 60 changed lines 819; no non-test code 145 (the older rule, which looked at the listed files and at a leading `tests/`, would have kept 2 of them); another file outside `.dev/` changed 3.
- The specification quotes 71 candidates in 48 packages. The difference comes from the ledgers finished since that measurement (it read fewer ledgers) and from the rule changes named above.
- All 82 candidates come from a plan of schema `workflow-plan/1.2`. In all 82 the plan holds exactly one `## Task N:` heading for the task, one line `Acceptance criteria:` in that section and one `## Constraints` section whose non-blank lines are all `- ` bullets (704 bullets over the 82). One of the 82 has a line after its criteria that is not a bullet.

## Trimming classes

- The 82 task sections hold 333 criteria. 40 cite a path under `artifacts/`. One task has no criterion left when those are removed.
- A rule "remove a criterion whose cited paths are all absent from the diff" would remove 63 more. Six samples were read: in five of them the cited text was the bare file name of a file the diff does show (`worker.py`, `cli.py`) or a folder prefix of shown files (`src/`, `tests/`, `src/superclaude/cli/engine`). That class therefore needs a person's judgement.

## Secret scan options

Each option was tried on the five shapes (value: 40 characters built at run time) and on the diff of each of the 82 candidates (lines as stored and without their first character).

| Option | Shapes refused, in the order of the request | Candidates refused | Lines refused |
|---|---|---|---|
| Today (imported patterns only) | none of the five | 0 of 82 | 0 |
| The assignment kind of `comment_scan.py` (its pattern and `_added_assignment`), loaded from its file | 1, 2, 4, 5; not `AWS_SECRET_ACCESS_KEY=value` | 2 of 82 | 2 |
| Own pattern: a listed name, then letters, digits, `_` or `-`, an optional quote, `:` or `=`, an optional quote, then 16 or more characters from letters, digits, `/ + = _ -` | all five | 3 of 82 | 3 |
| The same with 20 or more characters | all five | 3 of 82 | 3 |
| The same with 20 or more and the dot allowed in the value | all five | 3 of 82 | 3 |
| The same with 8 or more characters of any kind but space, quote, comma, semicolon | all five | 4 of 82 | 4 |

Listed names: `password`, `passwd`, `pwd`, `passphrase`, `secret`, `token`, `api_key` (also `api-key`, `apikey`), without regard to case.

Result by the plan's decision rule (refuse all five shapes; then the fewest real candidates; on a tie the pattern that refuses more secret text, which is the shorter value length): the own pattern with 16 or more characters. The scanner of the issue skill is not used: it misses one of the five shapes, so a pattern of the experiment's own would be needed beside it anyway.
