---
ask_format: 1
---

# Issue 1442, part 01, Task 5: which old `.dev` folders to pack, and from what age

## In plain words

Background: the new command `superclaude dev-archive` packs old folders of the `.dev` working folder into one `.zip` file per calendar week under `.dev/tasks/done-archive/` and can read them back. Task 5 made twelve dry runs on this repository (four folders, three packing ages) and changed nothing. Task 6, the first real packing run, starts only on an answer per folder.
What each answer does: an age of 7, 14 or 30 days for a folder lets Task 6 pack exactly the items on that folder's list file, check that every packed file reads back with the sha256 of its original, then remove the originals and stage the exact paths. "do not pack" leaves that folder as it is. No answer for a folder: nothing happens to it.
Risks: removing the originals changes many tracked files in one commit (up to 11,325 at age 7). Every packed file stays readable and restorable with `superclaude dev-archive read` and `restore`, and git history keeps the originals. An item that a test, a hook or a script names is never packed (the keep list), and an item changed after the dry run is left alone.

## The dry run (full numbers: `.dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t5-dry-run.md`)

The sizes are the sizes of the originals; the size of the archives is only known after packing. An item is one folder directly inside the named folder. Before values: 68,234 tracked files in the repository, 64,615 of them under `.dev`, and `.dev` holds 1,303,509,182 bytes on disk.

| Folder | Age | Items | Files | Bytes of originals | Weekly parts | sha256 of the list file (`.dev/evidence/dev-archive/pack-<label>-<age>.list`) |
|---|---|---|---|---|---|---|
| `.dev/tasks/done` (label `tasks-done`) | 7 | 90 | 5,886 | 76,412,626 | 3 | `c161f9e690f04eeedf55b3b2203b137662bea56191bb41678480f07cbbefc22b` |
| `.dev/tasks/done` | 14 | 24 | 1,484 | 38,028,842 | 2 | `6255837122fba7b797f98813ed3b0a657976b74ed007af4fedd9ab053487305d` |
| `.dev/tasks/done` | 30 | 0 | 0 | 0 | 0 | `9a1bcd4fc7d421350b3be554c10efd1b720b0760f6ae7bb0898b235db015d563` |
| `.dev/tasks/archive` (label `tasks-archive`) | 7 | 381 | 3,235 | 38,801,488 | 6 | `a63363c1fb029ccdfd7952f79089dde7833f0e9cb11c6a5478796d7e7274ad6a` |
| `.dev/tasks/archive` | 14 | 248 | 1,949 | 21,567,013 | 5 | `7b4179434a39bdb01edd599324bc1d6ecd910cfc2ca0f1292b1e549180299560` |
| `.dev/tasks/archive` | 30 | 42 | 450 | 6,094,707 | 3 | `5a6d2b1ff5d3b4ed084892cf51ceebdda3af3422b5d6c9a76505e6a686501f78` |
| `.dev/archive` (label `dev-archive`) | 7 | 9 | 1,883 | 36,910,440 | 1 | `c6bdc8db5d7468e9c203ac076fdbfa63e80b3ed25c66809ae2c45b1f86cfd90d` |
| `.dev/archive` | 14 | 0 | 0 | 0 | 0 | `77f82407cda7c8af5ab3c219e754adc3bfaaa0dfa8f78afa02a521559c3e1bb5` |
| `.dev/archive` | 30 | 0 | 0 | 0 | 0 | `4db704ef9dfe0583f719afa831a234278cbd7875649da3976c0783755b0210c5` |
| `.dev/reflect` (label `reflect`) | 7 | 75 | 321 | 5,021,675 | 8 | `740d4f466a2b6913b4532cb761e37d3ca1688631e8d5a08e8e28f919d66c2a85` |
| `.dev/reflect` | 14 | 70 | 306 | 4,937,536 | 7 | `c3a88bf7e12bbc14490b6b93d01f95cc943ed9ceb2ccaa630299a47f7ae5beb2` |
| `.dev/reflect` | 30 | 70 | 306 | 4,937,536 | 7 | `cc6a35781e91ce67723aa99744d59094bcc5d7ff0a5c49d3f230229d816ab272` |

Totals over the four folders: age 7 packs 555 items, 11,325 files, 157,146,229 bytes in 18 parts; age 14 packs 342 items, 3,739 files, 64,533,391 bytes in 14 parts; age 30 packs 112 items, 756 files, 11,032,243 bytes in 10 parts.

Left out by the rules at every age, and not part of this question: at age 7, five items in which a file has a secret hit (four under `.dev/tasks/done` with 33,866,281 bytes, and `.dev/archive/worktree-reports-20261126` with 75,981,577 bytes); two items under `.dev/tasks/done` that hold a symbolic link (148,254,730 bytes, of which `TASK-WF-amendAdoptedIssu-20261209-195321` is 141,360,587); and the items on the keep list (234 of the 387 review record folders under `.dev/reflect` at age 7). The dry-run file names the ten largest skipped items per run. Its sha256 when this question was written: `6996a9b8dcffbdfbee36aa27ee57814f63351a764ed4690ab182f5842525cfc9`.

DECISION NEEDED: For each of the four folders, which packing age (7, 14 or 30 days) may the first real packing run use, or is the folder not packed?
Category: high-stakes
Context: Task 5 of the part 01 plan made twelve dry runs and changed nothing. The owner wrote in chat on 2026-12-26 22:03 UTC, as relayed word for word by the coordinator and quoted in the package's source.md: "Archive first and minimize disk space." No answer on the packing age is recorded. Task 6 packs only on an answer per folder that names the age and the sha256 of that list file, recorded with the quoted words and the date.
Options:
- 7 days for all four folders: Task 6 packs 555 items (11,325 files, 157,146,229 bytes of originals) into 18 weekly parts, verifies them, removes the originals and stages the exact paths.
- 14 days for all four folders: the same for 342 items (3,739 files, 64,533,391 bytes) in 14 parts; `.dev/archive` has nothing that old and stays as it is.
- 30 days for all four folders: the same for 112 items (756 files, 11,032,243 bytes) in 10 parts; `.dev/tasks/done` and `.dev/archive` have nothing that old and stay as they are.
- A different answer per folder: name for each folder one of 7, 14, 30 or do not pack; Task 6 uses the list file of that row of the table.
- do not pack: no folder is packed, Task 6 ends with nothing changed, and the work goes on with the clean-up tasks.
Recommend: 7 days for all four folders (Agent triage): it frees the most space, which is the stated aim, every packed file stays readable and restorable, and an item that a test, hook or script names is kept out by the keep list.
Risk: the real run removes up to 11,325 tracked files from the working tree and adds up to 18 weekly archive files, plus their index files, to one commit; the size of each archive is only known after packing. The originals stay in git history, and an original is removed only after its packed copy was read back with the same sha256, but a person or tool that opens a packed path directly finds it gone and must use `superclaude dev-archive read` or `restore`. An item that changed after the dry run is left alone and reported.
Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t5-dry-run.md
Complexity: standard
