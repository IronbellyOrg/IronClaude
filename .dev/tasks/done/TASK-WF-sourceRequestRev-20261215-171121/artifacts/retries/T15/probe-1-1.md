03fbf388d1652c2024bd0457d0408391c6699a47
family: bu-marks and ac2-evidence (covers review r1-1, findings F1.1 and F1.2)
defect form: a table B item is marked in the ledger for a subject other than the item's own text, or marked wholly although only part of it holds here; the rows that carry an acceptance criterion are not named with their last grade.
command: grep -n -E 'B13|^\| B1 |IA-D33|\bB3\b|AC2' .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t15-reads.md .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md
before-output (cut to 210 characters per line):
t15-reads.md:40: B1 `return-contract.md` escalation list and sentences | holds here and fixed (return-contract reads 1 to 3 ...
t15-reads.md:42: B3 `apply.md` board-write verbs (`apply`) | I-2 only ...
t15-reads.md:43: B13 `ready-check` and the board write in `approve.md` | I-2 only: no `ready-check` and no board write exist here
t15-reads.md:48: IA-D33, IA-D34, IA-D35 apply and board write items | I-2 only
drift-sweep.md:116: Raw replies ... B3, B13 and IA-D33 to IA-D35 are I-2 only (the board write and `ready-check` do not exist here).
coupled sites (other lines that state or depend on the rule being fixed):
- t15-reads.md:40, 41, 43 (the B1, B2 and B13 rows) and the "What is left" list
- drift-sweep.md:116 (the Task 15 section sentence that lists B13 as I-2 only)
- artifacts/tableBU-status.md rows B1, B2, B13 (status file, read by later tasks)
after-output (re-run after the fix pass): written below after the fix
after: t15-reads.md:40: B1 split into the three kinds that hold (closeout.py:171-197) and the kinds that do not hold here; t15-reads.md:43: B13 re-marked from the item's own text (does not hold as cited, approve.md:21 states the Backlog case); t15-reads.md:53: the rows that carry the second acceptance criterion are named with their last grades; drift-sweep.md:116: the Task 15 section no longer lists B13 as I-2 only; tableBU-status.md rows B1, B13, B14 updated.
