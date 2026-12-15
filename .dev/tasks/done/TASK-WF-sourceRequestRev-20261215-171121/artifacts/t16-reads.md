# Task 16: independent reads of `SKILL.md` (three parts) and the error rows

One fresh `reflect-reviewer` agent per part per read (agents started with the Agent tool, read-only; the brief names the part, the code files and the grading rule; no reader is told an earlier count or a table B or U item). Parts: A = the Inputs and Term tables, the Rules, the Waves table and the four waits against `scripts/iterplan.py`, `scripts/lib/config.py`, `scripts/lib/state.py`; B = the Return contract paragraph against `scripts/lib/closeout.py`; C = every row of the `## Error handling` table against the raise sites in `scripts/`. The raw reply of each read is saved beside this file as `t16-<part>-read<n>.md`. `matters` counts the reader's Blocking and Medium items, `notes` its Note items; both are counted by script from the graded item lines of the raw reply, not from the reader's own `COUNTS` line.

## Reads

| part | read | file | matters | notes | what the writer fixed |
|---|---|---|---|---|---|
| A (Inputs, Term, Rules, Waves, waits) | 1 | `t16-A-read1.md` | 15 | 7 | the reviewer is a worker; `--resume` and `status` wording; run folder name and `dir=`; the exit-code legend (`quiet`, not-built, run-folder); the printed line; replacement worker against a change outside the stubs; the record flip by `status --final`; writes outside the run folder; the default skills; resume rules for a stopped or closed run; ends-when of waves 0, 1, 3, 4, 5, 6, 9, 10, 13; the review cap wait |
| A | 2 | `t16-A-read2.md` | 3 | 2 | restore against stop-for-good (installed file); which verbs record hashes; wave 4 ledger state; the re-check worker; the wave 5 refusals |
| A | 3 | `t16-A-read3.md` | 2 | 6 | a new file also stops the wave; wave 7 takes the latest `check map` pass whenever it ran; `--run` for `status --stop`; exit 2 causes; wave 13 judged by its own check; `link_slice_size`; `plan/link-dependencies.tsv`; wave R has no record line |
| B (Return contract) | 1 | `t16-B-read1.md` | 3 | 3 | only `status` prints the block (every successful call, with or without `--final` and `--stop`); a stop prints only its line; a failing `status` prints none; the `outcome` meanings; wave 13 end check |
| B | 2 | `t16-B-read2.md` | 1 | 3 | `partial` means at least one entry (work or wait), not only a wait for a person; a failing `status` wording; the resume line wording |
| B | 3 | `t16-B-read3.md` | 2 | 6 | which entries the first-wave kind lists and when `complete` appears; what `--final` has already done when it ends with an error; `wave=` meaning; the review-row entry; worker session wording; `result.md` |
| C (Error handling rows) | 1 | `t16-C-read1.md` | 34 | 2 | the wave, When, Effect and exit cells of 30 of the 38 codes; the rows of codes that no script raises; `E-ITER-REPO-RENAMED`, `-PROJECT-FIELD`, `-GH-AUTH`, `-USAGE`, `-CYCLE` raise sites; the sentence above the table |
| C | 2 | `t16-C-read2.md` | 4 | 8 | what `live` compares and what a rerun does; the extra causes of `E-ITER-LIVE-STALE` and `E-ITER-WORKER-STALLED`; an added file; an unreadable `config.lock.json`; the not-a-person row; the exit legend |
| C | 3 | `t16-C-read3.md` | 5 | 4 | the identity file and `branches` causes of `E-ITER-CONFIG-INVALID`; the full list of compared columns of `live`; the Effect of `E-ITER-LIVE-STALE`, `-REVIEW-STALE` and `-APPROVAL-STALE` is a refusal, not a stop; the meaning of `none` in the Exit column |

Every `matters` item of read 3 was fixed in the text after the read (`SKILL.md` and, for part C, the same cell of `data/error-codes.json`), and checked by the writer against the code (`state.py:849-850` for wave 7, `workers.py:521-547` for the added file, `branches.py:67-93` for the identity file causes, `live.py:32` for the compared columns, `iterplan.py:1727-2324` for the refusals). No fourth read exists for any part (cap of 3 reads), so the fixes made after read 3 were not read again by a fresh reader. The exit cells and the `when` and `effect` cells of the two exit-5 codes were not changed (stop rule B2); `E-ITER-REVIEW-CAP` got a new wave cell only (4, 9, 10). `artifacts/t16-errors.log` shows 38 codes and 0 cell differences between the table and the data file.

## Table B and U items named under Reads

| Item | Result |
|---|---|
| B12 error rows `E-ITER-REPO-RENAMED`, `-PROJECT-FIELD`, `-GH-AUTH`, `-USAGE` | holds here and fixed (`intake.py:105-112, 154, 190, 56`; the wave and When cells are now the code's; `E-ITER-USAGE` keeps exit 2 and its When cell names the exit 1 case, question 25) |
| B13 "a value already set is never overwritten" in `SKILL.md` and the command | does not hold on this branch: a search of `SKILL.md` and `commands/iteration-plan.md` for `overwr`, `written over` and `already set` finds only the `E-ITER-OVERWRITE-REFUSED` row; the Status-over-`Backlog` case is in `refs/approve.md:21` (`writeplan.py:405-410`) |
| B16 `SKILL.md` status text | holds here and fixed (the `--resume` row says `wave=` is the last wave reached and the report holds the resume line; the Return contract paragraph says every successful `status` prints the block); the `NEXT wave=` line that code comments in `state.py` and `qa.py` mention is printed by no code, and no text of this branch claims it (left, comment only) |
| IA-D2 `SKILL.md` skills come only from config | holds here and fixed (the rule now says the loader fills a default when the file names none, and `none` turns one off; question 39) |
| IA-D4, IA-D7 `--status` is read-only | does not hold on this branch: no sentence of `SKILL.md`, the command or the user guide calls `status` read-only (a search for `read-only` finds none about it) |
| IA-D11 to IA-D23 error rows raised in more waves or cases than the cells say; the review-cap wait; the `ruling approve` bullet | holds here and fixed (the rows of `E-ITER-REPO-REFUSED`, `-RUN-NOT-FOUND`, `-SNAPSHOT-COUNT`, `-OVERWRITE-REFUSED`, `-LIVE-STALE`, `-REVIEW-STALE`, `-APPROVAL-REFUSED`, `-APPROVAL-STALE`, `-RUN-LOCKED` and `-GH-READ`, and the review-cap wait, which now names wave 10); the `apply --approved` part is I-2 only |
| rows of `evidence/drift-sweep-i2c.md` that name `SKILL.md` (lines 53, 61, 62, 188 to 197) | hold here and fixed, except line 61 (`apply --approved` uses `run=` for a count), which is I-2 only; line 190 (the driver does not detect a worker session) holds, question 37; line 193 (the review cap) holds, question 35; line 195 (`E-ITER-CYCLE` wave 3) holds, question 41 |

## What is left

- No part ended on a read with `matters` 0. All three parts reached the cap of 3 reads, and the `matters` of read 3 (A 2, B 2, C 5; counted by script from the saved raw replies) were fixed in the text but not read again by a fresh reader.
- The notes of read 3 were fixed where they sat in a cell that a `matters` fix touched, and the rest were recorded in the raw replies only.
- Code that looks wrong against the design (the CODE-QUESTION items) was kept as it is and is in the ledger as questions 33 to 44, each marked `stopped`. A sentence that a test pins and that this task changed, for Task 17: the Waves table cells of waves 0, 1, 3 to 7, 9, 10 and 13, the Return contract paragraph, the Rules lines on exit codes and resume, the error table rows (38 codes, same count), and the `E-ITER-REVIEW-CAP` and `E-ITER-CYCLE` wave cells.
- The code-diff hunk ledger (57 rows for 57 hunks) is in `drift-sweep.md`, section of Task 16; the counts are in `t16-hunks.log`.
