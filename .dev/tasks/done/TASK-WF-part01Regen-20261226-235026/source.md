# Summary: #1442 part 01: pack old .dev data into archives, then clean out log spam

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1442
- Part: 01 of 02 (part 02 is the move of `.dev` into its own repository; it starts after this part)
- Written: 2026-12-26, measurements taken on the development branch at commit 5eb111e946

## In plain words

Background: `.dev` is the folder of plans, task records and reports. It holds 64,108 tracked files and 1.29 GB in the working tree of this repository. The owner split issue 1442 in two and put the archive first. This part builds a command that packs old `.dev` data into `.zip` files that can still be listed, read and searched, runs it on this repository, and then removes obvious log spam after writing a short summary of each removed file.
What each answer does:
- Go for the first real packing run (asked after the dry run): yes packs the listed items and removes the originals after each archive is read back; no leaves everything as it is.
- Go for each class of the clean-up (asked after its dry run): yes deletes the files of that class after their summary is written; no leaves that class alone.
- Packing age (how old data must be before it is packed): a smaller number packs more and saves more space; the dry run shows the counts for 7, 14 and 30 days.
Risks: a packed or deleted file is no longer found by the Read, Glob and Grep tools; only the new command finds it. Removing files makes a checkout smaller but does not shrink the stored history of this repository (1.50 GiB today); that space is only left behind by part 02.

## Owner answer this part rests on

Owner, in chat, 2026-12-26 22:03 UTC, as relayed word for word by the coordinator: "B2- split into 2, or add sun issues,. Archive first and minimize disk space. I clean up pass also wouldn't hurt to eliminate and delete any egregious log spam or files that serve no real value other than having a paper trail and can be summarized. Each Dev repository is private, fully private there's no need to waste tokens or time determining what should be public or not in these .dev repos.  Yes to always staged"

Earlier answers that still hold (from Decide, the tool that answers worker questions for the owner, relayed by the coordinator on 2026-12-25): "Q3 archive period: Weekly. Still check the size, because one large week could pass GitHub's 100 MB limit." and "Q5 the seven .tgz files: Convert at the move. Leave them now; convert at the move only if the zip research says yes and the owner gives his go; check each new file before removing the old one."

## What is already delivered (pull request 1843, merged 2026-12-25)

The research question is answered: yes, one file can be read from a `.zip` without unpacking the rest. The page is `docs/developer-guide/dev-archive-format.md` and the measuring script is `scripts/archive_format_bench.py`. The format is `.zip` (deflate), Python standard library only. Cost: a `.zip` is about 60% larger than a `.tgz` of the same files.

## Measured state (tracked files under `.dev`, 2026-12-26)

| Folder | Size | Files |
|---|---|---|
| `.dev/tasks/done` (finished task packages) | 338.5 MB | 17,152 |
| `.dev/tasks/to-do` | 178.4 MB | 10,462 |
| `.dev/tasks/done-archive` (seven weekly `.tgz`, index, notes) | 89.2 MB | 9 |
| `.dev/tasks/archive` (replaced plans) | 73.0 MB | 6,384 |
| `.dev/issues` | 156.3 MB | 4,897 |
| `.dev/archive` | 112.9 MB | 4,719 |
| `.dev/brainstorms` | 74.1 MB | 3,935 |
| `.dev/reflect` (review records) | 67.6 MB | 7,066 |
| everything else | 205 MB | 9,484 |

Outside `.dev/tasks`: 345 `.jsonl` files (raw event and transcript streams) hold 183.4 MB, and 20 of them of 1 MB or more hold 115.9 MB; the two largest are 46.4 MB and 38.9 MB under `.dev/issues/757/`. The 73 `.log` files outside `.dev/tasks` hold 0.7 MB. Most log weight is inside finished task packages, where it is packed, not deleted.

## Scope

### A. The archive command

`superclaude dev-archive` with `plan` (the default, a dry run), `pack`, `list`, `read`, `search` and `restore`. One `.zip` per ISO week, split into numbered parts before a part passes 100 MB. A per-week index beside each archive. Nothing is written or removed without `--write`; originals are removed only with `--write --remove-originals`, and only after every member was read back with the same size and sha256. Items a test or hook still reads are skipped and reported. The archives must pass the ignore rules and the large-file hook.

### B. The first real packing run

A dry run with counts and sizes per folder and per week goes to the coordinator first. The real run needs the go that follows it. First target: `.dev/tasks/done`. Further folders (`.dev/tasks/archive`, `.dev/archive`, old `.dev/reflect` records) only as the go names them. The seven existing `.tgz` files stay as they are: converting them to `.zip` would make them about 60% larger, which works against "minimize disk space".

### C. The clean-up pass (deleting, so every step is checked)

1. An inventory lists candidate classes with counts and sizes. Starting classes: (a) raw event and transcript streams, `*.jsonl` of 1 MB or more; (b) raw run logs, `*.log`. Another class is added only when the inventory shows it and the coordinator approves it by name.
2. Never touched, whatever the class: anything under `.dev/tasks/`; a frozen study (a folder that holds `freeze.json`, `frozen.sha256` or a `frozen/` folder, and every file such a record names); a file whose path a committed record names; a file a test or hook reads; an untracked or ignored file; `.dev/decide/shadow/`.
3. For each class, the reference search is shown: the search commands, and every hit, saved as a file. A file with a hit is kept and listed with the record that names it.
4. Before any delete, a summary is written and read back: per removed file its path, size, sha256, line count, what it was, and the commit that still holds it (so `git show <commit>:<path>` brings it back).
5. A dry run with counts and sizes per class goes to the coordinator. No real delete happens before the go for that class.

## Not in this part

Creating a repository, adding a submodule, changing the "always staged" rule, the worktree tests, and the migration of other projects: all part 02.

## Acceptance criteria

- P01-01: `superclaude dev-archive plan <folder>`, `pack <folder>` without `--write` and `restore <item>` without `--write` change nothing on disk (a test compares a tree hash before and after each).
- P01-02: `pack --write --remove-originals` removes an original only after its member was read back with matching size and sha256; a test that damages the archive between write and read-back shows nothing removed and an error that names the member.
- P01-03: one archive per ISO week; a part never passes 100 MB (a test with a low limit shows the split and the index naming the part); a second run into the same week never overwrites the first run's archive or index rows.
- P01-04: `list`, `read` and `search` work on one member without unpacking the archive to disk; a test reads one member from a small and a large archive and fails when the large read takes more than ten times as long.
- P01-05: `restore <item> --write` brings the item back to its old path with matching sha256 and refuses when the path exists. Lookups also find packages listed in the existing `INDEX.tsv` inside the existing `.tgz` files.
- P01-06: an item's age is the date of the commit that first added it at its path, never a file time (a test sets file times that disagree).
- P01-07: an item that holds an untracked or ignored file, or a secret-scan hit, is skipped with the reason and nothing in it is packed or removed. Paths a test or hook requires are skipped, each listed with the file and line that requires it.
- P01-08: `git check-ignore -q <archive folder>/<week>.zip` exits 1 (not ignored) while a `.zip` elsewhere stays ignored; in a throwaway repository the large-file hook accepts a staged archive in the archive folder and refuses an equally large staged file elsewhere, and the test fails when the exclusion is removed.
- P01-09: the dry run of the first packing run is saved with counts and sizes per folder and week for packing ages 7, 14 and 30 days, and sent to the coordinator; the real run has a recorded go that names the folders and the age.
- P01-10: after the real run, the tracked file count and the bytes on disk are lower than before, both recorded with their commands, the file count taken after staging; `uv run pytest tests/test_precommit_evidence_exclusions.py -v` still passes.
- P01-11: the clean-up inventory names each class with its file pattern, count and size, and shows the reference search (commands and hits) for each class.
- P01-12: no file under `.dev/tasks/`, no frozen study file, no file a committed record names, no file a test or hook reads and no untracked file is deleted (a test builds one of each in a fixture and shows each kept, with the reason).
- P01-13: the summary of a removed file exists and was read back before the file is deleted (a test makes the summary write fail and shows nothing deleted), and it names the commit that still holds the file.
- P01-14: the clean-up changes nothing without `--write`; its dry run with counts and sizes per class is sent to the coordinator, and each real delete has a recorded go that names the class.
- P01-15: a usage page documents every command, which ones need `--write`, how to find and restore a packed item, and how to get back a deleted file from history.

## Lessons from the earlier plan reviews that this plan must keep

- A second run into the same week must not overwrite the first (earlier finding M1).
- Untracked files and secret-scan hits inside an item stop that item from being packed (M3).
- `restore` writes nothing without `--write` (M10).
- The ignore check is tested by exit code, and the large-file hook is tested on a staged file in a throwaway repository, because the hook does not check unstaged files (M4, M6).
- Archives are never written under an `artifacts/` or `retries/` folder, and each index stays under 1,000 lines, because the Evidence guard (`src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`) limits generated files there.
- A governed worker's push is refused when it changes ignore rules (`src/superclaude/hooks/scripts/launch-level-pre-push.sh`), so the coordinator pushes the `.gitignore` change.

## Hard limits

No task creates a repository or adds a submodule. No task packs or deletes a tracked `.dev` file before its dry run reached the coordinator and the go for that exact step is recorded with the answering person's words, the date and the question. `.dev/tasks/` stays always staged.

## Revision 1: findings of the first plan review (the plan is rebuilt once)

The first plan built from the text above (package `TASK-WF-part01-20261226-221255`) failed its review on 2026-12-26 with 12 blocking findings, so it is rebuilt once from this text. The review report is `.dev/reflect/pre-TASK-WF-part01-20261226-221255/REPORT.md`. Nothing above this section changed. Where a line below is stricter than a line above, the line below holds.

### Blocking findings the new plan must fix

- M1 (data loss): a frozen study is the whole folder that directly holds `freeze.json`, `frozen.sha256` or a `frozen/` folder, with everything below it, so a file beside a `frozen/` folder is kept. A file that a frozen record names (by path, by a path ending of two or more parts, or by bare file name, also from another folder) is kept too. A test builds the layout "a file beside a `frozen/` folder" (the real case is `.dev/eval-workspaces/shadow-model-combos`).
- M2 (data loss): the reference search also reads the records inside the new `.zip` archives and inside the seven `.tgz` files, so a file that a packed record names is kept, whether or not the packing is committed yet.
- M3: the plan's own lists (dry-run files, lists of candidates) and the rows of `CLEANUP-SUMMARY.md` never count as records that name a file. Hits found only in them are reported apart and keep nothing.
- M4 (data loss): a dry run saves the exact list it showed (each item or file with its sha256), and the go names the sha256 of that list. A real packing run and a real clean-up run act only on entries of that list that are unchanged and still pass every rule. A test makes a file eligible after the dry run and shows it untouched by the real run.
- M5 (exposure): after a real run only the exact paths the run removed or wrote are staged. No folder is staged as a whole. A test puts an untracked file beside a removed one and shows it still untracked afterwards.
- M6 (data loss): no source folder can lead to `.dev/tasks/to-do` or `.dev/tasks/done-archive` being packed or removed. A source folder that is one of them, lies inside one of them or contains one of them (such as `.dev/tasks` or `.dev`) is refused, with a test for the parent folders.
- M7: the clean-up shows an untracked or ignored file that matches a class as kept, with its own reason, so the test of criterion P01-12 can pass.
- M8: every check of the form "nothing else changed" compares with a state recorded at the start of that task, never with a clean checkout.
- M9: the secret check has a defined result for a file that already holds a redaction marker, for which the scanner returns no count (`src/superclaude/cli/evidence/secrets.py:235`): the run does not crash, and a file with a secret is still skipped or kept.
- M10: an answer of "do not pack" is a recorded answer that completes the packing step with the originals left alone, and the clean-up goes on after it.
- M11: `superclaude dev-archive` with no subcommand is the dry run `plan`; the plan says which folder and age a bare run uses, and a test covers it.
- M12: every hit of the reference search is saved in a file, with no cap, and the plan says where that full file goes, because raw listings are not placed in a plan's `artifacts/` folder.

### Weaknesses the new plan must not repeat

- M13: the check that a summary row holds no secret must test the summary writer directly, because a file with a secret hit is kept and gets no row.
- M14: an interrupted packing run: the index row is written and read back before an original is removed, and a rerun does not pack an item twice.
- M15: the packing dry run also gives counts for old review records under `.dev/reflect`.
- M16: a package too large for one archive part has a defined handling and a test.
- M17: the keep list also covers paths that tests build from pieces, not only literal paths.
- M18: the recovery commit in a summary row is the last commit that changed the file and must already be in shared history; a branch tip that a rebase or squash can drop is not used.
- M19: checks that ask for three samples or for lower counts must hold when fewer than three items qualify or nothing qualifies.
- M20: the archive index: one row per item, a sha256 per row, a clear rule for a rerun, and the ISO year in the week name (1 to 3 January 2027 belong to 2026-W53).

### Notes (not required)

- M21: a recorded go is checked for the question as well as the quote and the date.

## Revision 2

- Replaces package: TASK-WF-part01Regen-20261226-225414 (archived under .dev/tasks/archive/TASK-WF-part01Regen-20261226-225414/)
- Review report: .dev/reflect/pre-TASK-WF-part01Regen-20261226-225414/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-part01Regen-20261226-233406 (archived under .dev/tasks/archive/TASK-WF-part01Regen-20261226-233406/)
- Review report: .dev/reflect/rereview-TASK-WF-part01Regen-20261226-233406/review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-part01Regen-20261226-234308 (archived under .dev/tasks/archive/TASK-WF-part01Regen-20261226-234308/)
- Review report: .dev/reflect/rereview-TASK-WF-part01Regen-20261226-234308/review-4.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
