# Task 6: the first real packing run, before and after

## The answers

All four folders: go at packing age 7 days, a coordinator decision of 2026-12-27 01:38 UTC
(not the owner's own answer), recorded in `./artifacts/owner-answers.md`. Command per folder:
`superclaude dev-archive pack <folder> --age-days 7 --write --remove-originals --stage --list <list file> --list-sha256 <sha256>`.
HEAD during the runs: 0b2343009742ed464bcb34d6b7c74232a6b81d5a. Nothing was committed or pushed.

| Folder | List file | sha256 named in the go | sha256 of the file now |
|---|---|---|---|
| `.dev/tasks/done` | `.dev/evidence/dev-archive/pack-tasks-done-7.list` | `c161f9e690f04eeedf55b3b2203b137662bea56191bb41678480f07cbbefc22b` | `c161f9e690f04eeedf55b3b2203b137662bea56191bb41678480f07cbbefc22b` |
| `.dev/tasks/archive` | `.dev/evidence/dev-archive/pack-tasks-archive-7.list` | `a63363c1fb029ccdfd7952f79089dde7833f0e9cb11c6a5478796d7e7274ad6a` | `a63363c1fb029ccdfd7952f79089dde7833f0e9cb11c6a5478796d7e7274ad6a` |
| `.dev/archive` | `.dev/evidence/dev-archive/pack-dev-archive-7.list` | `c6bdc8db5d7468e9c203ac076fdbfa63e80b3ed25c66809ae2c45b1f86cfd90d` | `c6bdc8db5d7468e9c203ac076fdbfa63e80b3ed25c66809ae2c45b1f86cfd90d` |
| `.dev/reflect` | `.dev/evidence/dev-archive/pack-reflect-7.list` | `740d4f466a2b6913b4532cb761e37d3ca1688631e8d5a08e8e28f919d66c2a85` | `740d4f466a2b6913b4532cb761e37d3ca1688631e8d5a08e8e28f919d66c2a85` |

## Before (Task 5, `./artifacts/t5-dry-run.md`) and after (taken after staging)

| Command | Before | After | Change |
|---|---|---|---|
| `git ls-files | wc -l` | 68234 | 56982 | -11252 |
| `git ls-files .dev | wc -l` | 64615 | 53363 | -11252 |
| `du -sb .dev` | 1303509182 | 1199205216 | -104303966 |

The after values hold everything in the index and the working folder at this moment, so they also
count what this branch added since Task 5 outside the packing run (this package, the new parts and
index files, the evidence spool under `.dev/evidence/`, which git ignores but `du` counts).

## Parts written

| Part | Bytes | sha256 |
|---|---|---|
| `2026-W22.zip` | 42129 | `6f3a8cc7e52d3bab82694b85d6efccbbe758b79e8898c4e696794bc41e9e01ad` |
| `2026-W23.zip` | 340345 | `62618197f7bb6276ff983d5bf4db59fe4679213d1f0b8a758373c527eb5aeff0` |
| `2026-W24.zip` | 85361 | `389dd954ec793f8759f18679606745fcfe936ec436fcc03ed2a4d374c9099624` |
| `2026-W25.zip` | 814985 | `3d190479a5aaca0628c80ef1c86ede4f8ab4be9bb618f16dab56b4a31609e0e4` |
| `2026-W26.zip` | 24997 | `508a50c976d7f2941f4229f1e5759a3253588aff8cdd55ceb810cb3b81d4a0f7` |
| `2026-W27.zip` | 279770 | `e58c70d950fbb3032475a22275acda6f48501835df8dd56f4d2d37ee6a195f73` |
| `2026-W40.zip` | 1294653 | `6aba84ee9f66c7decdcd920529c8b327894ba62d4301b21e588e95410e8f8d7e` |
| `2026-W45.zip` | 79543 | `c2b6da7389ceac64f4e90ef6ad5ef60357ed5c8c1272b71d51b191d3c4de9404` |
| `2026-W47.zip` | 195684 | `e8ca5e4a609f4f8766bd37875d53dfa9489129bd29fed8ebcaf534a996f79407` |
| `2026-W48.zip` | 1364534 | `178049087da98b33b0c7e64724577c8315b0a61abe857758fc539ce175e9e077` |
| `2026-W49-2.zip` | 5172588 | `78c84b5382eb9708997eea91c5ec977af89b57261dcae198accba554919f870f` |
| `2026-W49.zip` | 3632085 | `d78f66c4f938a7e33fab9e0b6ce7477996e1a1713ee5d4bad4e001cd52333102` |
| `2026-W50-2.zip` | 4214217 | `ae34d588983b72b8a507e86b60c24d5df73111dcf35601aa76b134907006ecbd` |
| `2026-W50.zip` | 1664652 | `b37d70fc515b7626a61d95d8d0df37e01ea576a536c75c18e6a8338959050086` |
| `2026-W51-2.zip` | 33551 | `4199d24622b45eec67d7915dcfdcfa63cb5c9297991ef8300e531743b11651f5` |
| `2026-W51-3.zip` | 6134178 | `d0343eb02b79e9e7d6659ad8bde11f00fa2e537e1cd626e5c2863d92b3b1bd92` |
| `2026-W51-4.zip` | 12731190 | `bb1055cafc00980863e8f6c5ed6c144e32324140e7c018ae81dbc48e8541c97a` |
| `2026-W51.zip` | 12175955 | `e5ebcdd33731b2b5299ad6261667ef5f74f52556b418158deed78fca58a88cb3` |

Parts: 18. Total bytes of the new parts: 50280417. Largest part: 12731190 bytes (limit 100,000,000).
Index files: 13, 128002 bytes together.
Bytes of the packed originals (sum of the index rows): 157146229 in 11325 files. Archive bytes are 32.0% of that.
Side by side: the working folder loses 157146229 bytes of originals and gains 50280417 bytes of parts.

## Items

| Folder | Packed | Already packed, originals now removed | Not on the list | Changed since the dry run | Original files removed | Paths staged | Left unstaged |
|---|---|---|---|---|---|---|---|
| `.dev/tasks/done` | 90 | 0 | 0 | 0 | 5886 | 5892 | 0 |
| `.dev/tasks/archive` | 381 | 0 | 0 | 0 | 3235 | 3247 | 0 |
| `.dev/archive` | 9 | 0 | 0 | 0 | 1883 | 1885 | 0 |
| `.dev/reflect` | 75 | 0 | 0 | 0 | 321 | 337 | 0 |

Index rows over all weeks: 555 (per list: {'reflect': 75, 'tasks-archive': 381, 'tasks-done': 90, 'dev-archive': 9}). Rows of the four list files: 555.
Packed items that have no row in the list file their go named: 0.
Packed items still in the working tree: 0.

## Skipped items per reason (dry run of Task 5 at age 7; these items were not touched)

`.dev/tasks/done`:

```
total to pack: 90 items, 5886 files, 76412626 bytes of originals, 3 parts
not old enough: 156 items
skipped: 8 items
  4	a file has a secret hit	494 files	33866281 bytes
  2	holds a symbolic link or another entry that is not a regular file or folder	1508 files	148254730 bytes
  2	on the keep list	118 files	1081350 bytes
```

`.dev/tasks/archive`:

```
total to pack: 381 items, 3235 files, 38801488 bytes of originals, 6 parts
not old enough: 391 items
skipped: 1 items
  1	on the keep list	41 files	209915 bytes
```

`.dev/archive`:

```
total to pack: 9 items, 1883 files, 36910440 bytes of originals, 1 parts
not old enough: 0 items
skipped: 1 items
  1	a file has a secret hit	2835 files	75981577 bytes
```

`.dev/reflect`:

```
total to pack: 75 items, 321 files, 5021675 bytes of originals, 8 parts
not old enough: 78 items
skipped: 234 items
  234	on the keep list	5171 files	46162428 bytes
```

## Read checks

| Item | File | Part | sha256 from `git show HEAD:<path>` | sha256 from `superclaude dev-archive read` | Equal | `restore <item>` without `--write` |
|---|---|---|---|---|---|---|
| `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804` | `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md` | `2026-W49-2.zip` | `82a8c001e05d8b782edfa73c4653fd23055b735be17e7cf8e6394bc391ba53e1` | `82a8c001e05d8b782edfa73c4653fd23055b735be17e7cf8e6394bc391ba53e1` | yes | exit 0, 233 of 233 paths listed, `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804` on disk: False |
| `.dev/tasks/archive/mcp-registry-removal` | `.dev/tasks/archive/mcp-registry-removal/tasklist-index.md` | `2026-W40.zip` | `69d730d56da999f998ce1d4da35d3177c0914c9ec976a00b9ebe6cd06c3bd786` | `69d730d56da999f998ce1d4da35d3177c0914c9ec976a00b9ebe6cd06c3bd786` | yes | exit 0, 1 of 1 paths listed, `.dev/tasks/archive/mcp-registry-removal` on disk: False |
| `.dev/archive/issue-766-worktree-20261130` | `.dev/archive/issue-766-worktree-20261130/handoff/issue-766/handoff.md` | `2026-W51.zip` | `e3bbf1bf5f0b5cc61401f0e6da8aa1239657eb7dcadef784ac150c2d6b3349c8` | `e3bbf1bf5f0b5cc61401f0e6da8aa1239657eb7dcadef784ac150c2d6b3349c8` | yes | exit 0, 19 of 19 paths listed, `.dev/archive/issue-766-worktree-20261130` on disk: False |
| `.dev/reflect/post-cleanup-audit-scope-defaults-20260530031952` | `.dev/reflect/post-cleanup-audit-scope-defaults-20260530031952/REPORT.md` | `2026-W22.zip` | `81a673817c0fd5889f297380e3f053ec3f9d823ab8e69cf83ea35f9c2e49edbe` | `81a673817c0fd5889f297380e3f053ec3f9d823ab8e69cf83ea35f9c2e49edbe` | yes | exit 0, 8 of 8 paths listed, `.dev/reflect/post-cleanup-audit-scope-defaults-20260530031952` on disk: False |

## What did not change

`git diff --cached --stat -- .dev/tasks/done-archive/INDEX.tsv '.dev/tasks/done-archive/*.tgz'`: no change
`git status --porcelain=v1` for the same paths: no change
`.dev/tasks/done-archive/README.md`: one paragraph added that names the new command and the per-week indexes; staged by its exact path.

## Newly added files (compared with the status saved at the start of this task)

Start of the task: 43 status lines, sha256 `a6653f23e00e45bb57ecec2f8ece2f2f6b905c2790124db710fee0bf3314506f`. Now: 11400 lines.
Newly added outside this package: {'index files': 13, 'parts': 18}; other: 0.
New status lines by state: {'D ': 11325, 'A ': 31, 'M ': 1} (`D ` is a staged removal of a packed original, `A ` a part or index file, `M ` the README).
