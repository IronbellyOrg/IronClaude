# Issue 1674: closing result, all eight parts

## In plain words

Background: The experiment asked whether the smaller review findings of finished jobs, turned into draft follow-up issues, would be real and worth filing.
What each answer does: No answer needed. The result is **FAIL**, so nothing is adopted and findings stay as they are today.
Risks: The result rests on stage 1 only (15 of 30 packages) and on model readers standing in for people.

## Result

FAIL. The frozen stop rule ended the run after stage 1: 8 of 30 drafts were worth filing (26.7%). Stage 2 needed at least 40%, and a pass needed at least 60%.

| Pass line | Measured | Met |
|---|---|---|
| P1: at least 10 confirmed problems | 17 (15 drafts, 2 decision items) | yes |
| P2: at least 60% of drafts worth filing | 8 of 30 (26.7%) | no |
| P3: at most 10% repeat an issue | 2 of 30 (6.7%) | yes |
| P4: no draft with secret text | 0 | yes |
| P5: no uncleared serious mark | 0 | yes |

30 model calls, all valid: 15 answering, 12 rating, 3 checks. Stage 1 took 2,732 seconds. Tokens: input 1,205,782, cache read 44,656,534, cache write 2,577,607, output 473,141.

Every number per package and per arm, the spread and the left-out packages are in `result.md` and `result.json` in this folder. Minutes per draft are a model's guess, not a person's measured time. Nothing was posted to GitHub by the experiment, and no installed command, skill, agent or hook was changed by it.

## The eight parts

| Part | What it delivered | Pull request | Merge commit |
|---|---|---|---|
| 01 | Read the saved findings and draw the 30 packages | #1898 | `60d761082` |
| 02 | Save the issue list once and match findings against it | #1911 | `999325cec` |
| 03 | Questions for the answering model and its proof check | #1938 | `c05eaf78f` |
| 04 | Serious findings never put off, duplicates joined, drafts written | #1938 | `c05eaf78f` |
| 05 | Collect each reply, its tokens and its time | #1954 | `0b2343009` |
| 06 | Reader question files, scorer and result file | #1954 | `0b2343009` |
| 07 | Plan, step scripts, trial on 3 packages and freeze | #1986 | `6505f1c45` |
| 08 | Scored run and result | #2018 | `fbda4b376` |

## Known notes, left open (no follow-up issues are filed)

- Security: between removing a `.part` name and writing it, another process that can write in the folder could put a link back (`steps.py`, `collect.py`, `score.py`).
- Security: a linked folder under `local/` is still followed.
- In one rating packet a rater wrote full paths, so the frozen code dropped 6 proof quotes. Counting them could add at most 2 drafts (10 of 30), still under 40%. Not rescored.
- Each pull request's own notes stay on that pull request.

## Checking it again

The freeze held after the last scored call, at commit `ff84fe85e67755883122d113c4f93fc3e026df67`. It compares tracked files outside `.dev/` with the run's own tree, so `steps.py verify` is not expected to pass on a later development branch. The raw replies, packets and the code export stay outside git; copies of replies and result rows are in `.dev/tasks/done/TASK-WF-planSource0708-20261227-064227/raw/`. `result.json` lists their sha256.
