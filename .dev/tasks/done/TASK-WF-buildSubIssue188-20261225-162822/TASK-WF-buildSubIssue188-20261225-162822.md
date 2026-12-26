---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildSubIssue188-20261225-162822
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Cases for the "remove first" experiment: pick, draw and save the past tasks (sub-issue 1886)

Source: ./source.md
Goal: The folder `.dev/eval-workspaces/exp-subtract-first/` holds a tested `cases.py` and `run.py` whose command `prepare` writes the list of past cases (`frozen/cases.json`) and whose command `save` writes one archive file per snapshot with its hash (`frozen/snapshots.json`), and the specification files of the experiment are ready to be committed with it.

## Constraints

- The rules come from `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: sections 5.5 and 5.9, requirements FR-1 to FR-4) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: sections 3 to 5). Read the cited section before building a task.
- New files go only under `.dev/eval-workspaces/exp-subtract-first/`, plus the one listing file of Task 6. No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports from this repository's package.
- No model call anywhere in this plan.
- Reuse, do not rewrite: `seeded`, `sha256_file`, `atomic_write` and `write_json_atomic` from `src/superclaude/cli/review/decide/eval/runner_env.py` (lines 181, 155, 159 and 175), imported as `from superclaude.cli.review.decide.eval.runner_env import ...`.
- Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Each test named in a task is written first and seen to fail before the code that makes it pass.
- Tests never touch this repository's own objects: every test that needs a repository builds a small throwaway one under pytest's `tmp_path` and passes its path in.
- An "archive" in this plan is one pack file (the version-control tool's own object container), named `<40-character tree id>.pack`. Reason, measured in this checkout: every snapshot tree holds one submodule link, which a tar file cannot carry, so a tar could never restore to the recorded tree id; a tar of one snapshot is also about 1.1 GiB against about 240 MiB for a pack.
- A worker session must not run, or hide inside a script, the pack-writing command against this repository: the session guard refused it when typed (specification section 4). The real `save` run on this repository is done by the coordinator (Task 7). Running `prepare` here is allowed: it only reads ledgers and asks for object types.
- Never invent a case or a snapshot: a missing one is named in the output and left out.
- The folder `.dev/eval-workspaces/exp-subtract-first/private/` is ignored by `.gitignore:171` (`private/`); nothing under it is ever staged.
- Keep the code small: the whole experiment folder has a budget of 1,300 lines across all eight parts (specification NFR-1). This part aims at no more than 300 lines of code and 250 lines of tests.
- No value of the two open owner decisions (the pass rule and the model seats) is written anywhere in this part.

## Phase 1: The list of cases

## Task 1: Write the census, the selection rule and the seeded draw in `cases.py`

Create `.dev/eval-workspaces/exp-subtract-first/cases.py`, `.dev/eval-workspaces/exp-subtract-first/conftest.py` (it only puts the experiment folder on `sys.path` so tests can `import cases`) and `.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py`.

`census(root: Path) -> list[dict]` ports the ledger reading of `.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py` (lines 28 to 105), without its line-count fields and with one change (finding M5): `ruling` is true only for a line that holds `Ruling` and `T<task>` as a whole word (`T1` does not match `T10`), and a line saying `no Ruling recorded` does not count. It reads `progress.md` under `<root>/.dev/tasks/done/*/` and `<root>/.dev/tasks/to-do/*/`, and `progress.md` or `ledger.md` under `<root>/.dev/implement/*/`. For every task with a line `T<id>: retry n=3 step=open checkpoint=<40 hex>` after a line `T<id>: start sha=<40 hex>` it returns one row with: `pkg`, `task`, `start`, `failed` (the checkpoint id), `accepted` (the `start sha` of the next different task in that ledger, or `None`), the object type of each of the three ids as the version-control tool reports it for the repository at `root` (`tree`, another type, or `missing`), `halts`, `ruling`, `complete`, `files` (from the task's last `complete` line), `src_code` (a recorded file ends in `.py`, `.sh`, `.js` or `.ts` and is not under `tests/`), `tests` (a recorded file is under `tests/`), `review2` (file `review-2.md` exists in the task's retries folder) and `ac_block` (the task's `T<id>_brief-3.md` holds a line `Acceptance criteria:`).

`eligible(census_rows: list[dict]) -> list[dict]` keeps a row only when all of these hold (specification section 5.5): source code changed (`src_code`); the accepted snapshot is a tree and the recorded files include tests; no halt and no ruling; the start and failed snapshots are trees. It reads nothing about how many attempts the task needed. The census rows record `complete`, `review2` and `ac_block`, but these do not decide eligibility (finding M2).

`draw(rows: list[dict], seed: str, cap: int = 2) -> dict` builds one id per row, `<pkg>/T<task>`, orders the ids with `seeded(seed, ids)`, walks that order and keeps at most `cap` ids per package. It returns a dict with four lists: `order` (every kept id, in draw order), `scored` (positions 1 to 12), `pilot` (positions 13 and 14) and `reserve` (the rest). It raises `ValueError` naming the count when fewer than 14 ids remain.

Acceptance criteria:
- `tests/test_cases.py` builds a throwaway repository and ledgers under `tmp_path` and shows that `census` returns the expected row for a task with a third attempt, and no row for a task without one. The fixtures also hold a halted task, a task with a Ruling line and a ledger with two later `start sha` lines of other tasks, and the test checks every field of each row, including `halts`, `ruling` and which id is `accepted` (finding M4).
- A test with a Ruling line for T10 and a `no Ruling recorded` line for T1 shows `ruling` true for T10 and false for T1 (finding M5).
- A test with fixture rows shows that `eligible` drops a row whose recorded files are tests only, a halted row, a ruled row, and a row whose start, failed or accepted snapshot is missing, and keeps a complete row and a hand-made row without a second review (finding M2).
- A test shows that `draw` leaves out the third case of one package, returns the same order on two calls with the same seed, returns a different order for another seed, and puts 12 ids in `scored`, 2 in `pilot` and the rest in `reserve` with no id twice.
- A test shows that `draw` raises `ValueError` when fewer than 14 ids remain after the cap.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes, and the failing-first run of these tests is saved as `./artifacts/t1-red.log`.

## Task 2: Add the `prepare` command and write `frozen/cases.json`

Depends on: Task 1

Create `.dev/eval-workspaces/exp-subtract-first/run.py` with an `argparse` command line and the command `prepare`. It runs `census` on the repository root (found from the file's own location), then `eligible`, then `draw` with the seed `exp-subtract-first` (specification section 5.5). So that no case without protected snapshots is drawn (finding M2), it reads the starting list before the draw (option `--snapshot-list`, default `<root>/.dev/issues/1670/worker-spec/snapshot-list.tsv`) and leaves out every eligible case that has no row there with the same `package`, `task`, `start`, `failed` and `accepted` ids (list columns `start_tree`, `failed_tree`, `accepted_tree`; findings F1, M3); it names each one, with any id that differs, in its output and records it with the reason in `frozen/cases.json` under `left_out`. The count before the cap includes these cases. With `cases.json` it writes a copy of the list it read to `frozen/snapshot-list.tsv`, and it reads that copy when no `--snapshot-list` is given and the default file is absent (finding F2). When there is no list to read it stops with a clear error, a non-zero exit code and no file. It prints one line with the number of eligible cases before the cap and after the cap, and writes `.dev/eval-workspaces/exp-subtract-first/frozen/cases.json` with `write_json_atomic`. The file holds the keys of the design (section 5): `seed`, `eligible_before_cap`, `eligible_after_cap`, `scored`, `pilot`, `reserve`, `replaced` (an empty list here), plus `cases`: for every id in the draw order its `package`, `task`, and the three snapshot ids `start`, `failed`, `accepted`. When fewer than 14 cases remain it prints the real numbers, writes no file and exits with a non-zero code. Then run the command once in this checkout and keep the files it writes (finding F2).

Counted on 2026-12-25 from the saved census: 26 before the cap, 22 after. The command prints what it counts now; when the numbers differ, the real ones stand and the difference is reported in `./artifacts/t2-prepare.log`.

Acceptance criteria:
- `uv run python .dev/eval-workspaces/exp-subtract-first/run.py prepare` exits 0, prints both counts and writes `frozen/cases.json` with 12 scored ids, 2 pilot ids and the reserves; its output is saved as `./artifacts/t2-prepare.log`.
- A second run leaves `frozen/cases.json` byte for byte the same (the sha256 before and after is in `./artifacts/t2-prepare.log`).
- Every snapshot id in the file is 40 hexadecimal characters and no package has more than two ids in the draw order.
- A test runs `prepare` through its function on a throwaway repository with too few cases, all on its list file (finding M2), and shows the non-zero exit and that no file was written.
- Tests on a throwaway repository show that an eligible case missing from the list is named in the output, is not in the draw order and is in `left_out` with its reason, that a listed case with one differing id is treated the same way with that id named (findings F1, M3), and that an absent list file with no copy gives a clear error, a non-zero exit and no file (finding M2), while a run after the list is removed reads the copy and writes the same `cases.json` (finding F2).
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-subtract-first/run.py:1

## Phase 2: The snapshot archives

## Task 3: Write archive save and restore in `cases.py`

Depends on: Task 1

Add to `.dev/eval-workspaces/exp-subtract-first/cases.py`:

`save(case: dict, private: Path, repo: Path = ROOT) -> dict` writes, for each of the roles `start`, `failed` and `accepted` of one case, the file `<private>/archives/<tree id>.pack`, and returns `{role: {"tree", "sha256", "size"}}` (specification FR-1). The pack holds the tree, every tree and file object below it (the ids come from the tool's recursive tree listing with sub-trees shown; entries of type `commit`, which are submodule links, are not objects of this repository and are skipped) and nothing else. An id that is not a tree in `repo` raises an error that names the case, the role and the id, and nothing is written for that case. A file that already exists for a tree id is checked with the proof below and kept, not rewritten. Each new file is written with `atomic_write` and then proven complete: it is loaded into a new empty repository under a temporary folder, and the whole tree is walked there (finding M1): a recursive listing of the recorded tree in that new repository, with sub-trees shown, then a presence and type check (`git cat-file --batch-check`) of the tree and of every listed object, submodule links skipped. A failed listing, a `missing` answer (even when the command exits 0) or a wrong type fails the proof. The ids come from this new listing, never from the one that built the pack. On failure the file is removed and an error names it.

`export(archive: Path, tree_id: str, dest: Path) -> Path` makes `dest` a new repository that holds exactly one commit of the snapshot, with a fixed author, committer and date, the files checked out, no remote and no link to this repository (specification FR-3). It raises when the archive cannot be loaded or when the tree id of the commit differs from `tree_id`.

Acceptance criteria:
- A test builds a throwaway repository under `tmp_path` with a normal file, an executable file, a file in a sub-folder and a file that its own ignore rules would skip (added by force), plus a symbolic link and a submodule link entry (finding M1), saves it, exports it and finds: the same tree id, the executable bit kept, the ignored file present, exactly one commit, no remote, and no `objects/info/alternates` file in the export.
- A test shows that `save` with an id that does not exist raises an error naming the case, the role and the id, and that no file was written for that case.
- A test damages the bytes of an archive and shows that `export` raises and that `save` refuses to keep it.
- A test puts in the archive folder a pack of that tree that lacks one file object and shows that `save` refuses to keep it; it is seen to fail before the proof is written and passes after (finding M1).
- A test shows that a second `save` of the same case returns the same `sha256` values and does not rewrite the files.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes, and the failing-first run of these tests is saved as `./artifacts/t3-red.log`.

## Task 4: Add the `save` command that writes `frozen/snapshots.json`

Depends on: Task 2, Task 3

Add the command `save` to `.dev/eval-workspaces/exp-subtract-first/run.py`. It reads `frozen/cases.json`, takes the 12 scored and 2 pilot cases (design section 6, point 2: a reserve is saved only when it replaces a case, through the option `--case <id>`, which saves that one case as well), calls `cases.save` for each with the folder `.dev/eval-workspaces/exp-subtract-first/private`, and writes `.dev/eval-workspaces/exp-subtract-first/frozen/snapshots.json` with `write_json_atomic`: per case id the roles `start`, `failed` and `accepted`, each with `tree`, `sha256` and `size`. It keeps an entry already in the file when each of its archives is on disk with the recorded `sha256`; this run's entries replace or add to those (finding M6). A case with a missing snapshot is named on its own output line, gets no new entry, and makes the exit code non-zero; the other cases are still saved. Two cases may share one archive file when they share a tree id. The last output line gives the number of cases saved, the number of archive files and their total size.

Acceptance criteria:
- A test runs the command's function on a throwaway repository with a small `cases.json` and finds three roles per case in `snapshots.json`, each `sha256` equal to the hash of the file on disk.
- A test saves a reserve with `--case`, then runs a plain `save`, and finds its entry still in `snapshots.json` (finding M6).
- A test with one case whose snapshot is missing finds its name in the output, no entry for it in `snapshots.json`, entries for the other cases, and a non-zero exit code.
- `uv run python .dev/eval-workspaces/exp-subtract-first/run.py --help` lists `prepare` and `save`.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-subtract-first/run.py:1

## Phase 3: The inputs of a case

## Task 5: Write `inputs` so that no historical advice or step reaches a run

Depends on: Task 1

Add `inputs(case: dict, root: Path = ROOT) -> dict` to `.dev/eval-workspaces/exp-subtract-first/cases.py` (specification FR-4). For a case with `package` and `task` it finds the package under `<root>/.dev/tasks/done/` or `<root>/.dev/tasks/to-do/` and returns: `task_text` (the `## Task <n>:` section of the package's plan file `<package>.md`), `constraints` (the plan's `## Constraints` section, empty when there is none), `criteria` (from `artifacts/retries/T<task>_brief-3.md`, the line `Acceptance criteria:` and the lines after it, ending before the first line that starts with `steps:` in any letter case), and `attempts`: for attempt 1 and attempt 2 the text of `review-<n>.md`, of `attempt-<n>.diff` or `attempt-<n>.md`, and of `extras-<n>.log` from `artifacts/retries/T<task>/`, each `None` when the file does not exist. The function reads only these named files. It raises an error naming the case when the brief has no `Acceptance criteria:` line or no steps line, or when a line starting with `differs-by:` or `pick:` would fall inside the criteria block; it never returns a block cut by guess. Of the third briefs in this checkout, 79 write `Steps:` and 2 use another spelling (one is `steps:`).

Acceptance criteria:
- A test with a fixture package shows the returned task text, constraints, criteria and the attempt 1 and attempt 2 files.
- A test puts marker words in the brief after `Steps:`, on the `differs-by:` line and on the `pick:` line, and in `advice-3-a.md` and `advice-3-b.md`, and finds none of them anywhere in the returned value.
- A test with a brief that writes `steps:` in lower case still ends the criteria before it.
- A test with a brief that has no steps line, and one with no `Acceptance criteria:` line, each raise an error naming the case.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes, and the failing-first run of these tests is saved as `./artifacts/t5-red.log`.

## Phase 4: The records that go with the change

## Task 6: List the specification files that stay out of the commit

Write `.dev/brainstorms/20261225-141602-exp-subtract-first/kept-out-of-git.md`. The specification folder `.dev/brainstorms/20261225-141602-exp-subtract-first/` is committed with this change so that later sub-issues can link to it, except generated records of more than 1,000 lines. Measure every file of the folder; list each file over 1,000 lines with its path, line count and sha256, and say in one sentence why it is left out and how to make it again. Counted on 2026-12-25: `enrichment/case-census.json` (3,022 lines; made by `enrichment/case-census.py`) and `adversarial/adversarial/scoring-record.json` (1,197 lines; made by `adversarial/adversarial/build_scoring_record.py`). The file opens with a section `## In plain words`.

Acceptance criteria:
- `kept-out-of-git.md` names every file of the folder that has more than 1,000 lines, each with a line count and a sha256 that match the file on disk, and names no other file.
- The measured line counts of all files of the folder are saved as `./artifacts/t6-lines.log`.
- No file of the folder is changed other than the new listing file.

## Task 7: Have the real `save` run made and keep its `frozen/snapshots.json`

Depends on: Task 4

The real run of `uv run python .dev/eval-workspaces/exp-subtract-first/run.py save` on this repository is made by the coordinator, not by this session or any helper of it (see Constraints). The session that carries out this plan sends the coordinator one request with that exact command, the expected result (14 cases, three roles each, one archive file per different tree id under `.dev/eval-workspaces/exp-subtract-first/private/archives/`, about 240 MiB per file) and the two things the sub-issue asks of the coordinator: to confirm the run, and to confirm a second copy of the archives outside the worktree. The request also asks for the sha256 of every archive in that second copy (finding M7). After the coordinator's reply this task checks the result, compares those hashes with `snapshots.json` and saves the checks. It also restores at least one of the real archives with `cases.export` into a temporary folder that is removed afterwards, and compares the tree id (finding M1). If the coordinator reports a failed run, the task stays open and the failure text is saved; no entry is written by hand.

Acceptance criteria:
- `.dev/eval-workspaces/exp-subtract-first/frozen/snapshots.json` holds the 12 scored and 2 pilot case ids of `frozen/cases.json`, each with `start`, `failed` and `accepted`, and each `tree` equals the id in `frozen/cases.json`.
- For every entry the file `private/archives/<tree>.pack` exists and its sha256 and size equal the entry (the check output is saved as `./artifacts/t7-save.log`).
- `./artifacts/t7-save.log` shows at least one real archive restored with `cases.export` and the tree id of its commit equal to the recorded `tree` (finding M1).
- The version-control status of the checkout lists no file under `private/` (saved in `./artifacts/t7-save.log`).
- `./artifacts/t7-save.log` quotes the coordinator's reply that the run was made and that a second copy exists outside the worktree, with its message id.
- `./artifacts/t7-save.log` lists every archive with two equal hashes, the one in `snapshots.json` and the one the coordinator reports for the second copy (finding M7).
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes.
