# Measurements made while this plan was written (2026-12-26, HEAD c6977b1fd)

Made by the plan's author with throwaway scripts outside the repository. They printed counts only; no diff text was written anywhere. Task 3 of the plan repeats the candidate counts with the built program. The scripts are not kept; the rules they applied are the plan decisions "candidate rules" of the Constraints.

## First measurement (before the first review of this plan)

The first measurement did not yet drop `.dev/tasks/` paths from a task's files (it dropped only paths that start with `./`). Its numbers are kept here as they were reported.

- Ledgers read (`.dev/tasks/done/*/progress.md`): 225. Task start lines: 1,966.
- Candidates before any rule that reads the diff text: 82, in 55 packages.
- No candidate, by reason, in the order the rules were applied: a task id started twice 4; last task of its ledger 224; no usable snapshot id 0; not passed at first review 131; no file left in the task's files 16; a snapshot no longer in the clone 519; a binary file 0; no added line 23; outside 20 to 60 changed lines 819; no non-test code 145 (the older rule, which looked at the listed files and at a leading `tests/`, would have kept 2 of them); another file outside `.dev/` changed 3.
- The specification quotes 71 candidates in 48 packages. The difference comes from the ledgers finished since that measurement (it read fewer ledgers) and from the rule changes.
- All 82 candidates come from a plan of schema `workflow-plan/1.2`. In all 82 the plan holds exactly one `## Task N:` heading for the task, one line `Acceptance criteria:` in that section and one `## Constraints` section whose non-blank lines are all `- ` bullets (704 bullets over the 82). One of the 82 has a line after its criteria that is not a bullet.

### Trimming classes

- The 82 task sections hold 333 criteria. 40 cite a path under `artifacts/`. One task has no criterion left when those are removed.
- A rule "remove a criterion whose cited paths are all absent from the diff" would remove 63 more. Six samples were read: in five of them the cited text was the bare file name of a file the diff does show (`worker.py`, `cli.py`) or a folder prefix of shown files (`src/`, `tests/`, `src/superclaude/cli/engine`). That class therefore needs a person's judgement.

### Secret scan options

Each option was tried on the five shapes (value: 40 characters built at run time) and on the diff of each of the 82 candidates of the first measurement (lines as stored and without their first character).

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

## Second measurement (after the first review, with the rules exactly as the Constraints write them)

- Ledgers read: 225. Task start lines: 1,966.
- No candidate, by reason, in the order of the Constraints: a task id started twice 4; last task of its ledger 224; no usable snapshot id 0; not passed at first review 131; no file left 87; a snapshot no longer in the clone 491; a binary file 0; no added line 20; outside 20 to 60 changed lines 793; no non-test code 131; another file outside `.dev/` changed 3. Candidates before the rules that read the diff text: 82, in 54 packages (20 packages with two or more; supply 74).
- The first-review rule. 21 task starts have an event line of another task between their two `start` lines. With the rule of the request (only the task's own event lines count) the reasons shift (not passed at first review 117) and the candidates are the same 82: none of the 21 is a candidate under either rule.
- The diff text, made with `--no-renames --no-color --no-ext-diff --no-textconv --src-prefix=a/ --dst-prefix=b/`: byte-equal to the text made without the last three options for all 82 on this machine; the diff reader (`ftd/difflines.py`) reads all 82.
- Size against the case limit of 130 lines and 24 KB (`ftd/casecheck.py:20`, `:66-74`). Diff text alone over the limit (its lines plus the one line of the case record, or its bytes): 9 of 82 (9 by lines, 2 of them also by bytes). Diff text plus the task's whole section: 11 over. Diff text plus the section plus every constraint bullet of the plan, before any trimming: 19 over (all by lines; 2 also by bytes).
- The three rules that read the diff text, in the order of the Constraints: the diff reader refuses it 0; the diff alone is over the case limit 9; the secret scan with the chosen pattern refuses a line 4. Left: 69 candidates in 46 packages, 17 of them with two or more candidates; supply 63 (one per package, plus one more for each package with two or more).
- The other secret-scan options were not measured again on this candidate set.

## Trial of the pinned `git` call (a throwaway repository in a temporary folder, git 2.47.3)

- The call of the plan decision "how the program calls `git`" ran with exit code 0.
- With `diff.noprefix` and `diff.mnemonicPrefix` set to true in the repository's own settings, an unpinned `git diff` no longer wrote `+++ b/`; the pinned call gave the same bytes as before the settings were made, and `casecheck.diff_rule` read it without a refusal.
- A changed file whose name holds a letter outside ASCII: the pinned call writes its new-side line with a quoted path, and `casecheck.diff_rule` gives the code `diff-path`. This is the made-up case of the reason `diff-unreadable`.
- A file of 400 lines with every twentieth line changed (20 added and 20 deleted lines, so 40 changed lines): the diff text has 181 lines and `casecheck.size_rule`, given an empty task text and an empty record line, gives the code `over-lines`. This is the made-up case of the reason `case-size`.
