# Recorded answers for the stop-and-ask steps (issue 1442, part 01)

Every answer below is a coordinator decision. None of them is the owner's own answer on a packing age, and none is to be read as his.

## Task 6: the first real packing run

Question asked (ask message `msg_6c7f92d731d9`, text in `./artifacts/t5-ask.md`): "For each of the four folders, which packing age (7, 14 or 30 days) may the first real packing run use, or is the folder not packed?"

Answer received through the coordinator's message channel (messages `msg_86d2cf076b1f` and `msg_bc3c84dbc7b6`, the same text twice), read on 2026-12-27 02:45 UTC. Quoted from it:

> "This is a coordinator decision of 2026-12-27 01:38 UTC. It is not the owner's own answer on the packing age, and it must not be written down as his. Its basis is the owner's words in chat on 2026-12-26 22:03 UTC: "Archive first and minimize disk space." Of the three ages the dry run offers, 7 days frees the most space, every packed file is read back with the sha256 of its original before the original is removed, and nothing is committed by this task, so the owner can still change the age before the pull request merges."

Basis the coordinator names: the owner's sentence in chat on 2026-12-26 22:03 UTC, "Archive first and minimize disk space."

### `.dev/tasks/done`

- Question: which packing age (7, 14 or 30 days), or do not pack?
- Answer (coordinator decision, 2026-12-27 01:38 UTC): "- .dev/tasks/done: age 7, list sha256 c161f9e690f04eeedf55b3b2203b137662bea56191bb41678480f07cbbefc22b"
- Go: age 7, list file `.dev/evidence/dev-archive/pack-tasks-done-7.list`, sha256 `c161f9e690f04eeedf55b3b2203b137662bea56191bb41678480f07cbbefc22b`.
- Basis (owner, 2026-12-26 22:03 UTC): "Archive first and minimize disk space."

### `.dev/tasks/archive`

- Question: which packing age (7, 14 or 30 days), or do not pack?
- Answer (coordinator decision, 2026-12-27 01:38 UTC): "- .dev/tasks/archive: age 7, list sha256 a63363c1fb029ccdfd7952f79089dde7833f0e9cb11c6a5478796d7e7274ad6a"
- Go: age 7, list file `.dev/evidence/dev-archive/pack-tasks-archive-7.list`, sha256 `a63363c1fb029ccdfd7952f79089dde7833f0e9cb11c6a5478796d7e7274ad6a`.
- Basis (owner, 2026-12-26 22:03 UTC): "Archive first and minimize disk space."

### `.dev/archive`

- Question: which packing age (7, 14 or 30 days), or do not pack?
- Answer (coordinator decision, 2026-12-27 01:38 UTC): "- .dev/archive: age 7, list sha256 c6bdc8db5d7468e9c203ac076fdbfa63e80b3ed25c66809ae2c45b1f86cfd90d"
- Go: age 7, list file `.dev/evidence/dev-archive/pack-dev-archive-7.list`, sha256 `c6bdc8db5d7468e9c203ac076fdbfa63e80b3ed25c66809ae2c45b1f86cfd90d`.
- Basis (owner, 2026-12-26 22:03 UTC): "Archive first and minimize disk space."

### `.dev/reflect`

- Question: which packing age (7, 14 or 30 days), or do not pack?
- Answer (coordinator decision, 2026-12-27 01:38 UTC): "- .dev/reflect: age 7, list sha256 740d4f466a2b6913b4532cb761e37d3ca1688631e8d5a08e8e28f919d66c2a85"
- Go: age 7, list file `.dev/evidence/dev-archive/pack-reflect-7.list`, sha256 `740d4f466a2b6913b4532cb761e37d3ca1688631e8d5a08e8e28f919d66c2a85`.
- Basis (owner, 2026-12-26 22:03 UTC): "Archive first and minimize disk space."

### Conditions the coordinator attached (quoted)

> "1. Run Task 6 exactly as the plan writes it, on HEAD 0b23430097 as the dry run saw it. Do not merge or fast-forward the branch before Task 6 is complete.
> 2. No commit and no push. The gate report comes to me first, as agreed.
> 3. Stop and tell me, without a second attempt beyond the one restart the plan allows, when: a read-back sha256 differs, a part would be over 100,000,000 bytes, the count of packed items with no row in the named list is not 0, or a test that passed before fails after for a reason other than reading a packed item.
> 4. The five items with a secret hit and the two with a symbolic link stay exactly as they are. Do not pack, move, edit or clean them in any later task either. For the five secret-hit items write one artifact, ./artifacts/t6-secret-hit-items.md, with per item the file paths that hit and the kind of pattern that matched, and never the matched text. I take that to the owner.
> 5. In t6-before-after.md also give the total bytes of the new parts, so the working-folder saving and the added archive bytes can be read side by side.
> 6. Still in force: the full test run needs my word (both slots are in use, you are after issues 1779, 775, 1766 and 1775 in the line unless one of them is not ready), the retry advisers run on the sonnet alias, and the clean-up delete of Task 10 needs its own answer after the Task 9 dry run."

## Task 10: the real clean-up

Neither the owner nor the coordinator answered whether to delete or leave. Both answers below are the worker's own choice of the path that deletes nothing. Neither is a go.

Question asked (message `msg_3da091ca6d9c`, text in `./artifacts/t9-ask.md`): "For each of the two classes of log files, delete the listed files or leave them?" List file `.dev/evidence/dev-archive/clean.list`, sha256 `84eebfa7cf0675c51faa23fa30ca9874be6523ee544315c362f8fe1c07644d38`.

What came back (message `msg_aa23c8b01815`, read 2026-12-27 06:30 UTC), quoted in full:

> "Your coordinator stopped without answering your question and has no worker running for it. Decide it yourself and say what you chose when you report. If an answer comes later, it still reaches you."

### `jsonl-streams`

- Question: delete the listed files or leave them?
- Answer (worker's choice, 2026-12-27): "leave". The one listed file lies inside an item with a secret hit, which the coordinator's condition 4 says stays as it is.

### `run-logs`

- Question: delete the listed files or leave them?
- Answer (worker's choice, 2026-12-27): "leave". The two files hold 162 bytes together, less than their summary rows would add, and lie under `.dev/issues/`, which is never staged.

### The coordinator's answer, received later (supersedes the worker's choice above; same result)

Messages `msg_496e2bfcc1f5` and `msg_da2cacafe0a0` (the same text twice), read 2026-12-27 06:37 UTC. This is the coordinator's answer, not the owner's words:

> "1442 Task 10 (msg_3da091ca6d9c): leave both classes, jsonl-streams and run-logs, list sha256 84eebfa7cf0675c51faa23fa30ca9874be6523ee544315c362f8fe1c07644d38. This is the coordinator's answer (nothing is deleted); record it as such in owner-answers.md, not as the owner's words. The 849 new files stay unpacked."

- `jsonl-streams`: leave (coordinator, 2026-12-27).
- `run-logs`: leave (coordinator, 2026-12-27).
