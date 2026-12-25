---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-051429
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Issue 1442: archive format research, a workflow that packs old .dev data, and moving .dev into its own repository

Source: ./source.md
Goal: The question "can one file be read from a `.zip` without unpacking it" is answered with measurements that can be repeated; a workflow packs old `.dev` data into searchable archive files without losing anything; and `.dev` can move into its own GitHub repository, mounted as a submodule (a separate repository shown as a folder), after the checks that would stop seeing inside it are fixed and tested, and after no unsaved `.dev` work can be lost in any state a worktree can be in. Only Phase 1 needs no owner answer. Every later phase starts at a stop-and-ask point.

## Constraints

- Owner answers of 2026-12-17 (recorded in `.dev/issues/1442/owner-answers-comment.md`) replace parts of the issue text: "Each .dev repo is hosted on github"; "dev history isn't important, it will still live in the main repo, or we convert the main repo to the .dev repo and create a fresh new repo for the actual code/project/everything outside of .dev"; and "Route A", which that record explains as: this repository stays the code repository and a new GitHub repository holds `.dev` as a submodule.
- Hard limits, whatever a task says: no task creates a GitHub repository, changes tracked `.dev` content, adds a submodule, rewrites history or touches another project's repository without the owner's own go for that exact step. A go for one step is not a go for the next. Writing this plan's own package and its `./artifacts/` is not such a change.
- Stop-and-ask rule: a task with a `Stop and ask:` paragraph does not start until every answer it names is recorded in `./artifacts/owner-answers.md` with the answering person's or tool's words quoted, the date and the question. When an answer is missing, the executor halts before changing any file, asks the coordinator once with a `DECISION NEEDED:` block (question, options, its own recommendation), and resumes only on the reply. It never assumes an answer and never uses a recommendation as an answer.
- The seven owner questions, by the names the tasks use: repository owner (which GitHub account or organisation holds each `.dev` repository, private or public); staging rule (what the "`.dev/tasks/` is always staged" rule says once `.dev` is a submodule, `.dev/decide/shadow/` included); archive period (weekly or monthly); packing age (how old data must be before it is packed, per folder); existing archives (whether the seven `.tgz` files are converted to `.zip`); issue split (one issue, or a split so the archive workflow starts first); layout (after the worktree test: submodule or another layout). The full ask blocks are in `.dev/issues/1442/worker-plan/asks/`.
- Answers recorded so far, in `./artifacts/owner-answers.md` (relayed by the coordinator on 2026-12-25, message `msg_398ca49f9428`; they come from Decide, the tool that answers worker questions for the owner, and the coordinator calls them "not owner decisions"): archive period is weekly, with a size check because one large week could pass GitHub's 100 MB limit; existing archives are left alone now and converted at the move, only if the research of Task 2 says yes and the owner gives his go; layout is the submodule if the worktree test of Task 12 passes, and a failed test goes back to the owner. The layout answer was given before the test ran, so it does not open Phase 4 by itself: Task 12 asks again with the results attached.
- Still with the owner, with the recommendation each task carries until he answers (a recommendation is never used as an answer): repository owner (recommended: the organisation IronbellyOrg, private); staging rule (recommended: records are staged inside the `.dev` repository and the coordinator moves the pointer in this repository); packing age (recommended by Decide: finished task packages only, 7 days after they finish, other folders left as a later setting; the worker's own recommendation was 7 days for finished task packages and 30 days for other folders); issue split (recommended: split in two, the archive workflow first).
- If the issue split answer moves Phases 3 to 5 to another issue, those phases are not run from this plan; the executor writes the draft text of that second issue, with the recorded answers quoted in it, to `./artifacts/second-issue-draft.md`, files nothing, halts and reports it.
- `.dev/tasks/` is always staged (`git add .dev/tasks`) until Task 14 changes the rule with the owner's answer.
- Outward actions (creating a repository, any push other than the worker's own feature branch, a merge, an install, running `orca worktree create`) are done by the coordinator or a person, never by the executor of a task.
- A governed worker's push is refused when it adds an ignored file or weakens the ignore rules (`src/superclaude/hooks/scripts/launch-level-pre-push.sh:284-294`); a task that changes `.gitignore` says so in its result so the coordinator pushes it.
- Edits to files under `src/superclaude/skills/`, `commands/`, `agents/`, `hooks/` are followed by `make sync-dev` and `make verify-sync`; the `.claude/` copies are never staged.
- While building, run only the affected test files; `make test` and `make lint` run once before a commit.
- Tool behaviour is observed, never assumed: where a task depends on how git or pre-commit behaves with a submodule, the behaviour comes from `./artifacts/t7-git-behaviour.md` (Task 7), and a task whose design rests on a behaviour that file does not record halts and reports it.
- Simpler option the owner may weigh after Phase 2 (from `.dev/issues/1442/analysis/analyze-dev.md`, recommendation 5): if packing old data brings the repository to an acceptable size, the move of Phases 3 to 5 may not be needed. This plan does not decide that.

## Phase 1: Archive format research (no owner answer needed)

## Task 1: Add a repeatable archive format benchmark script

Create `scripts/archive_format_bench.py` (standard library only, plus the Python package `py7zr` when it can be imported) and `tests/unit/test_archive_format_bench.py`. The script takes one folder that holds `.tgz` archives (for example `.dev/tasks/done-archive`) and reads them without changing them. In a temporary directory it unpacks one archive's members, rebuilds the same files as `.zip` (deflate), `.tgz`, and, when `py7zr` is importable, 7z non-solid and 7z solid, then prints one row per format: size in bytes, time to read one named member, time to list all names, time to search every member for a fixed string. It also prints a tool line: which of `zip`, `unzip`, `7z`, `7za`, `7zr` are on PATH (`shutil.which`) and whether `zipfile` and `py7zr` import. When `py7zr` is missing the two 7z rows read `not run: py7zr not importable` and the exit code stays 0. Each row carries the label VERIFIED with the call that produced it. The temporary directory is removed on exit. Run for 7z with `uv run --no-project --with py7zr python scripts/archive_format_bench.py <folder>`; no dependency is added to `pyproject.toml`.

Covers: REQ-1442001, REQ-1442002, REQ-1442004

Acceptance criteria:
- `uv run python scripts/archive_format_bench.py <folder>` prints sizes and the three timings (read one member, list names, search) for `.zip` and `.tgz` built from the same files, and exits 0; the input folder is byte-identical before and after.
- With `py7zr` available the output has two more measured rows, 7z non-solid and 7z solid, each marked VERIFIED with its command and naming the tool used; without it the rows say why they were not run.
- The output ends with a tool availability line and one sentence stating whether the archive workflow can rely on the standard library alone.
- `uv run pytest tests/unit/test_archive_format_bench.py -v` passes; the test builds a small `.tgz` in `tmp_path`, runs the script on it, and checks the `.zip` and `.tgz` rows, the tool line, and that reading one member of the built `.zip` returns the original bytes.
- Start state: none, reads no runtime id at start: scripts/archive_format_bench.py:1

## Task 2: Measure, check agent tool access and write the answer

Depends on: Task 1

Run the Task 1 script on `.dev/tasks/done-archive` (read-only), once plain and once with `py7zr`, and save both outputs as `./artifacts/t2-bench.log` and `./artifacts/t2-bench-7z.log`. Build one small and one large `.zip` in a temporary directory outside the repository and check, for each tool agents use here, whether one member can be listed, read and searched without unpacking the archive: the Bash tool with Python `zipfile`; `unzip -p` only if installed; and the Read tool given a path inside a `.zip` and the `.zip` path itself. Save the table (tool, action, command or tool call, result) as `./artifacts/t2-tool-access.md`. Then write `docs/developer-guide/dev-archive-format.md`: the research question, a yes or no answer with the measured rows, the tool access table, the tool availability line, the format the archive workflow will produce (`.zip` if the answer is yes; if the answer is no, the page names the format the measurements favour and says that Task 3 halts for the owner's choice of format), and the exact commands to repeat the measurement. Add the new page to `docs/developer-guide/documentation-index.md` if that index lists pages by name.

Covers: REQ-1442003, REQ-1442005

Acceptance criteria:
- `docs/developer-guide/dev-archive-format.md` states yes or no to "can one file be read from a `.zip` without unpacking the rest", with the evidence rows, and names the format the workflow will produce.
- The page shows that reading one member takes about the same time on the small and the large `.zip`, or says plainly that it does not, with both numbers.
- The tool access table has one row per tool and action, each with the command or tool call that was run and its observed result, including what the Read tool did with a path inside a `.zip`.
- `./artifacts/t2-bench.log`, `./artifacts/t2-bench-7z.log` and `./artifacts/t2-tool-access.md` exist and match the numbers quoted in the page.
- `./artifacts/t2-bench-7z.log` holds measured rows for 7z non-solid and 7z solid; if `py7zr` could not be fetched, the task result says the 7z measurement is not delivered and the task is not reported as passed.
- `git status --short .dev/tasks/done-archive` prints nothing after the run.

## Phase 2: Archive workflow for old .dev data

## Task 3: Build the archive core: dry-run plan, pack, read-back check, skip list

Depends on: Task 2

Stop and ask: archive period, packing age and issue split must be recorded in `./artifacts/owner-answers.md` before this task starts. Archive period is recorded (weekly). Packing age and issue split are still with the owner; the recommendations are in Constraints. If Task 2 answered no, the archive format is also asked here and recorded before this task starts.

Create the package `src/superclaude/cli/dev_archive/` with `__init__.py` and `core.py`, and tests in `tests/dev_archive/test_core.py`, using the format Task 2 named and Python's standard library only. The archive folder is `.dev/tasks/done-archive/`, where today's archives are. An item's finish date is the date of the commit that first added it at its current path, never a file time, and an item with no such commit is not old enough; items carried into a new repository count from that import, which only delays packing (R2:M13). `core.py` provides: a plan function that lists, for a `.dev` folder and the recorded packing age, which items would be packed into which period archive, and changes nothing; a pack function that writes one archive per period (the recorded period) beside an index, reads every member back and compares size and sha256 with the original, and only then removes the originals; (M1) a period whose archive or index already exists is never overwritten: the later run writes a new numbered part of that period and appends its rows to the index; and a skip list of items that tests or hooks still read. The skip list starts with the package `TASK-WF-planTheFixForIss-20261123-185337` (kept unpacked today because `tests/test_precommit_evidence_exclusions.py` requires its files, per `.dev/tasks/done-archive/README.md`) and with every path that file's `CASES` name. Before packing anything, search `tests/`, `scripts/`, `src/superclaude/hooks/` and `.pre-commit-config.yaml` for literal paths under `.dev/` that a test or hook requires to exist, add each one found to the skip list, and save the list with the file and line that requires each path as `./artifacts/t3-skip-list.md`. Skipped items are reported, not packed. (M3) An item that holds a file git does not track, or a hit of a secret scan like the cleanup script's (`scripts/worktree_cleanup.py:4565-4582`), is skipped in the same way: it is reported with the reason, and nothing in it is packed or removed. Archives are never written under an `artifacts/` or `retries/` folder, because `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:65-66` treats `.zip` and `.tgz` there as generated output limited to 200,000 bytes. An archive that would pass 100 MB (GitHub's file limit) is split into numbered parts of the same period and the index names the part.

Covers: REQ-1442007, REQ-1442010, REQ-1442011

Acceptance criteria:
- The plan function on a fixture tree returns the items and their target archives and leaves every file's bytes and modification time unchanged.
- The pack function removes an original only after its member was read back with matching size and sha256; a test that corrupts the archive between write and read-back shows nothing was removed and an error names the member.
- Skipped items appear in the plan and pack results with the reason, and stay on disk; `./artifacts/t3-skip-list.md` names, for every path skipped because a test or hook reads it (M3), that file and line.
- A test with a low size limit shows the split into parts and the index naming the right part.
- (M1) A test packs twice into one period and shows that every member and index row of the first run is still readable after the second.
- (M3) A test with an ignored file and, separately, a secret scan hit inside an item shows the item skipped with the reason, nothing in it removed and neither file in any archive.
- (R2:M13) A test sets file times that disagree with the commit date and shows that the commit date decides what is old enough.
- `uv run pytest tests/dev_archive/test_core.py -v` passes.

## Task 4: Add the `superclaude dev-archive` command: plan, pack, list, read, search, restore

Depends on: Task 3

Create `src/superclaude/cli/dev_archive/cli.py` with a `dev_archive_group` and register it in `src/superclaude/cli/main.py` the way the other groups are (`main.add_command(<group>, name=...)`, lines 570-614). Subcommands: `plan` (default behaviour, a dry run that lists what would be packed), `pack` (does nothing unless `--write` is given; removes originals only with `--write --remove-originals`), `list <archive>`, `read <archive> <member>`, `search <pattern>` (over members without unpacking the archive to disk), and `restore <item>`. `restore` follows the same rule as `pack`: without `--write` it prints the paths it would recreate and changes nothing; with `--write` it brings the item back to its old path from the index and refuses to overwrite an existing path. No subcommand writes or removes a file without `--write`. The index maps each packed item to its archive in a per-period file `<period>.index.tsv` beside the archive, so no index file nears the 1,000-line limit that `vcs_evidence.py:17` and `:62` put on `*.tsv` under `.dev/`; lookups also read the existing `.dev/tasks/done-archive/INDEX.tsv` and can list and read members of the existing `.tgz` files. Add tests in `tests/dev_archive/test_cli.py` and a usage page `docs/developer-guide/dev-archive.md` with the documented commands.

Covers: REQ-1442008, REQ-1442009

Acceptance criteria:
- `superclaude dev-archive plan <folder>`, `superclaude dev-archive pack <folder>` without `--write` and `superclaude dev-archive restore <item>` without `--write` change nothing on disk (the test compares a tree hash before and after each of the three).
- `list`, `read` and `search` return one member's name, bytes and matches without unpacking the whole archive to disk; a test reads one member from a small and from a large archive, reports both timings, and fails when the read from the large archive takes more than ten times as long as the read from the small one.
- `restore <item> --write` recreates the item at its old path with matching sha256 and refuses when the path exists.
- The index maps every packed item to its archive, and a lookup of a package listed in the existing `INDEX.tsv` names its `.tgz`.
- `uv run pytest tests/dev_archive -v` passes and `docs/developer-guide/dev-archive.md` shows each command and says which ones need `--write`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/dev_archive/cli.py:1

## Task 5: Let archives pass the ignore rules and size checks

Depends on: Task 4

Change `.gitignore` so the archive files the workflow writes are not ignored: add a re-include rule for the archive folder after the `*.zip` line (line 150) and leave `*.zip` ignored everywhere else. Add the archive folder to the `exclude` of the `check-added-large-files` hook in `.pre-commit-config.yaml` (lines 30-31), because a weekly archive can be larger than the hook's 1,000 KB limit and the hook judges files that are staged as newly added. Prove it with an observed run, not with a run on an unstaged file: add `tests/dev_archive/test_ignore_rules.py`, which builds a throwaway git repository in `tmp_path`, copies `.gitignore` and `.pre-commit-config.yaml` into it, stages one archive larger than 1,000 KB in the archive folder and one equally large `.zip` elsewhere, and runs `pre-commit run check-added-large-files` there. Record the same run once by hand with the exclusion removed, in `./artifacts/t5-hook-run.md`, so the result shows what the hook does without it. State in `docs/developer-guide/dev-archive.md` the size rules (a part is at most 100 MB, what the workflow does when one would be larger) and that a governed worker cannot push this change (`L2-IGNORE-RULES`, `src/superclaude/hooks/scripts/launch-level-pre-push.sh:284-294`), so the coordinator pushes it.

Covers: REQ-1442012

Acceptance criteria:
- (M4) `git check-ignore -q <archive folder>/<period>.zip` exits 1 (not ignored, which is what the issue's "prints nothing" means), while `git check-ignore -q some/other/file.zip` exits 0.
- In the throwaway repository the hook accepts the staged archive in the archive folder and refuses the equally large staged file outside it; the test fails when the exclusion is removed from the copied configuration. If the hook cannot run in the test environment, the test is skipped with that reason, the task is not reported as passed, and the task result says so.
- `./artifacts/t5-hook-run.md` holds the command and the observed output of the hook on a staged archive without the exclusion.
- The Evidence guard (`superclaude` evidence check, `src/superclaude/cli/evidence/`) accepts an archive and a per-period index placed in the archive folder; the test runs the classifier of `vcs_evidence.py` on both paths.
- No archive part written by the workflow is over 100 MB, and the documentation page says what happens when one would be.
- The task result states that the `.gitignore` change must be pushed by the coordinator.
- Start state: none, launch path unchanged: .pre-commit-config.yaml:30

## Task 6: First real packing run on this repository's .dev

Depends on: Task 5

Stop and ask: the owner's go for this exact step (it changes tracked `.dev` content), and the existing archives answer, must be recorded in `./artifacts/owner-answers.md` before this task starts.

Run `superclaude dev-archive plan` on `.dev/tasks/done` (and on the other folders the packing age answer covers) and save the listing as `./artifacts/t6-plan.txt`. Record `git ls-files | wc -l` and `du -sh .dev` before. Run `pack --write --remove-originals`, then stage the result (`git add -A` on the packed folders and the archive folder; staging is not committing), and only then record both numbers again, in `./artifacts/t6-before-after.md`. Apply the existing archives answer as recorded: the seven `.tgz` files are left as they are in this task and are converted at the move (Task 15), only if Task 2 answered yes and the owner gives his go. If the owner later records another answer and they are converted here, each new archive is read back against the old one member by member before the old file is removed, and the index and restore instructions are updated as Task 15 describes.

Covers: REQ-1442006

Acceptance criteria:
- One archive file (or numbered parts) exists per period for the packed data, and the packed items are no longer in the working tree.
- `./artifacts/t6-before-after.md` shows fewer tracked files and fewer bytes on disk after than before, with the commands used, the second file count taken after the staging step.
- Every skipped item is listed with its reason, and `uv run pytest tests/test_precommit_evidence_exclusions.py -v` still passes.
- `./artifacts/owner-answers.md` holds the owner's go for this step, quoted, with its date.

## Phase 3: Make the checks safe for a .dev submodule, then test it with worktrees

## Task 7: Observe how git and pre-commit behave with a submodule, in throwaway repositories

Stop and ask: the issue split answer must be recorded in `./artifacts/owner-answers.md` before this task starts; if it moves this phase to another issue, halt and report. The owner's go for creating submodules inside throwaway repositories in a temporary directory (this task and the test fixtures of Tasks 8 to 11; nothing in this repository changes and nothing is pushed) must also be recorded, because the hard limits name adding a submodule.

Create `scripts/dev_submodule_probe.py` and `tests/unit/test_dev_submodule_probe.py`. In a temporary directory the script builds a parent repository and a local bare repository mounted in it as a submodule at `.dev`, adds a second worktree of the parent with `git worktree add`, runs each case below, prints the command, exit code and output of each, and removes the directory on exit. Cases: whether a new worktree has the submodule fetched; what `git status --porcelain` and `git status --porcelain --ignored` print for plain files written into the unfetched `.dev` folder; whether `git worktree remove` without force succeeds on a worktree whose submodule is unfetched, and on one whose submodule is fetched; what `git check-ignore` returns for a path inside the fetched and the unfetched submodule; whether `git submodule update --init .dev` succeeds when `.dev` already holds plain files; what `git show HEAD:.dev/<file>` returns in the parent; and what a merge reports when one branch changed a tracked file under `.dev/` and the other replaced `.dev` with a submodule. (M5) Further cases: the candidate git commands that remove only one worktree's fetched `.dev` checkout, each followed by an unforced `git worktree remove`, with the shared configuration listed before and after; and what `git clean` does with files saved inside a submodule. `orca worktree rm` on a worktree with a fetched submodule is run by the coordinator or a person on a throwaway repository, never by the executor, and its output is added to the same file; the executor halts until it is there. The coordinator or person also runs it on a worktree whose `.dev` checkout was first removed with a candidate command that worked (R1:F3). (M8) One more case: what a checkout with modified or staged tracked `.dev` files does when it takes the commit that replaces `.dev` with a submodule. Save the output as `./artifacts/t7-git-behaviour.md` with one line per case stating the observed behaviour. The large-file hook's behaviour is observed in Task 5 and quoted here from `./artifacts/t5-hook-run.md`.

Acceptance criteria:
- `./artifacts/t7-git-behaviour.md` states the observed result of every case with its command, exit code and output, and names the git version.
- `uv run pytest tests/unit/test_dev_submodule_probe.py -v` passes; the test runs the script and checks that every case printed a result and that the temporary directory is gone.
- `git status --short` of this repository shows no change outside the new script, its test and this package's `./artifacts/`; `.gitmodules` is unchanged.
- `./artifacts/owner-answers.md` holds the go for throwaway submodules, quoted, with its date.
- Start state: none, reads no runtime id at start: scripts/dev_submodule_probe.py:1

## Task 8: Worktree removal: no unsaved .dev work is lost, and a worktree with .dev can still be removed

Depends on: Task 7

In `scripts/worktree_cleanup.py`, add one read of the `.dev` state of a worktree, used by the rules, the save step and the removal step, with these values: not a submodule (today's behaviour, unchanged); declared as a submodule but not fetched and empty; declared but not fetched and holding files; fetched and clean (M2: no unsaved work as defined below); fetched with unsaved work; unreadable. Unsaved work means any of: uncommitted or untracked files, ignored files, (M2) commits reachable from any local ref, the current commit (also when detached), the reflog or a stash but from no remote ref (not only under `decide/shadow/`; the git bundle below uses this same definition), or unpushed Decide results under `.dev/decide/shadow/` (`SHADOW_DIR`, line 427; `read_shadow_state`, lines 2568-2590, is changed to read from inside the `.dev` repository so an empty listing from the main repository can no longer pass the rule; there the `.dev` repository's default branch takes the place of the development branch (R2:M11)).

Rules: "holding files", "unsaved work" and "unreadable" each keep the worktree with a reason that names `.dev`, unless the save step has saved those files. The save step (built from the status call at line 1702; today's backup includes ignored files, lines 4376 and 4406-4414) includes the plain files of an unfetched `.dev` and the changed, untracked and ignored files of a fetched one, and for unpushed commits a git bundle of the `.dev` checkout; if any of that cannot be saved, the worktree is kept. The nested-checkout rule (lines 1644-1645 and 2511-2512, exemption list at line 122) no longer counts the `.dev` submodule as "another checkout" when its state is "fetched and clean" or its unsaved work was saved; every other nested checkout is treated as today. For removal (lines 5198-5204, which never force), use what `./artifacts/t7-git-behaviour.md` observed: if unforced removal of a worktree with a fetched or declared submodule is refused, the script first removes the `.dev` checkout from the worktree with the git command that file shows to work, only after the state above allows removal, and never passes a force flag to the removal itself. The listing output of the script prints the `.dev` state of every worktree, whatever its decision, so the state is visible even when another rule keeps the worktree.

Add fixtures (local bare repositories in `tmp_path`, no network) and one test per state to `tests/worktree_cleanup/test_shadow_rule.py`, `tests/worktree_cleanup/test_archive.py`, `tests/worktree_cleanup/test_rules.py` and `tests/worktree_cleanup/test_removal.py`, using the fact-injection helper the rule tests already use (`with_facts`, `tests/worktree_cleanup/test_rules.py:90`) so the origin and pull request conditions do not hide the `.dev` rules. Update `scripts/worktree_cleanup_PROVENANCE.md` if it records the script's behaviour.

Acceptance criteria:
- For each of the states "holding files", "fetched with unsaved work" (one test per kind: untracked file, ignored file, unpushed commit outside `decide/shadow/`, (M2) a commit only on another local branch, only on a detached checkout, only in the reflog and only in a stash, unpushed Decide result) and "unreadable", the decision keeps the worktree with a reason naming `.dev`, or the backup contains the files or the bundle; each new test fails on the code before this change.
- With `.dev` fetched and clean, the worktree is no longer kept as "holds another checkout", and the removal test shows the worktree removed without a force flag; a nested checkout other than `.dev` is still kept.
- The listing output shows the `.dev` state for a worktree that is kept for another reason (test with an origin that is not ours).
- With `.dev` as a plain folder, every existing test in `tests/worktree_cleanup/` still passes; `uv run pytest tests/worktree_cleanup -v` passes.
- Every git behaviour the design uses is quoted from `./artifacts/t7-git-behaviour.md` in the task result.

## Task 9: Plan gate: count and read task packages inside a .dev submodule

Depends on: Task 8

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, make `_gate_touched` (lines 1847-1873, used by `gate` at line 2211) also read changed, committed and untracked paths from inside `.dev` when it is a submodule and map them back to `.dev/tasks/(to-do|done)/<package>/` so `TOUCHED_RE` (line 1787) matches them. Make the committed-copy read `_head_package` (lines 1895-1929, called at line 2222) read the committed package from inside the `.dev` repository when `.dev` is a submodule, so that a committed package that failed review and was then deleted or replaced without committing is still refused (the case handled at lines 2233-2234 for a plain folder). (M6) Inside `.dev`, `_gate_touched` compares against the `.dev` commit that this repository records at the merge base with the base branch, not against the `.dev` checkout's own latest commit; `_head_package` still reads that latest commit (R1:F1). When that merge base holds `.dev` as a plain folder, `_gate_touched` compares each file's content with what the merge base holds at that path (R1:F2). When `.dev` is declared as a submodule but not fetched, the gate treats plain files under `.dev/tasks/` as it treats untracked packages today. Apply the same changes to the plugin mirror `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, run `make sync-dev` and `make verify-sync`, and add submodule cases to `tests/skills/test_plan_gate.py`.

Covers: REQ-1442016

Acceptance criteria:
- With `.dev` as a submodule, the gate refuses an untracked to-do plan package inside it the same way it refuses one in a plain `.dev` folder; the new test fails on the code before this change.
- With `.dev` as a submodule, a package committed in the `.dev` repository after the recorded merge-base commit (R1:F1) with a failed review and then deleted from disk without committing is refused; the new test fails on the code before this change.
- With `.dev` declared but not fetched, an untracked to-do plan package written as plain files is refused.
- (M6) A failed package committed in `.dev` after that recorded commit and still on disk is refused.
- (R1:F2) With a merge base that holds `.dev` as a plain folder, a failed package changed in `.dev` is refused and an unchanged one is not counted.
- With `.dev` as a plain folder the existing cases of `tests/skills/test_plan_gate.py` pass unchanged.
- The `src/` file and the plugin mirror are identical in the changed functions, and `make verify-sync` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2211

## Task 10: Evidence guard: a check that runs inside the .dev repository

Depends on: Task 8

The required Evidence guard skips submodule entries (`src/superclaude/cli/evidence/cli.py:454`), so bulky output committed in the `.dev` repository would go unchecked. Keep that skip, and make the guard usable from the root of a repository whose content is what `.dev/` holds today: add an option to `src/superclaude/cli/evidence/cli.py` that treats the repository root as `.dev/` when classifying paths, with tests in `tests/evidence/`. The guard loads its rules file from an installed copy, a project `.claude/` copy or a source checkout (lines 74-90) and stops with `E-EVIDENCE-POLICY-MISSING` when none exists, which is the state of a fresh automated run in the `.dev` repository. Write the workflow file and ignore rules the new `.dev` repository will need as templates under `docs/developer-guide/dev-repository/` (they are copied into that repository in Task 15, not created anywhere else now); the ignore rules keep every rule of this repository's `.gitignore` that applies under `.dev/`, rewritten for the new root (among them the secret patterns of lines 166-175, raw evidence, sweep reports and the `pr-monitor/` run logs), and do not ignore the archives in `tasks/done-archive/` (R2:M15); the workflow template contains the step that makes the rules file available before the guard runs, using one of the three places the loader reads.

Acceptance criteria:
- Run with the new option in a fixture repository whose root mirrors `.dev/`, the guard refuses a generated file over the limits of `vcs_evidence.py` (1,000 lines, 200,000 bytes) and accepts a planning document; the test fails without the option.
- A test runs the guard in a fixture that holds only what the template workflow provides (no installed copy and no project copy beyond what the template's own step supplies) and the guard does not stop with `E-EVIDENCE-POLICY-MISSING`; the same fixture without that step does stop with it.
- Without the option, every existing test under `tests/evidence/` passes unchanged.
- (R2:M15) A test applies the template rules with `git check-ignore` in a fixture: `.env` and files under `evidence/`, `sweeps/`, `run-contracts/` and `pr-monitor/` are ignored, while `tasks/done-archive/<period>.zip` and `tasks/<package>/logs/run.log` are not.
- The template workflow and ignore rules exist under `docs/developer-guide/dev-repository/` and name the command with the new option.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:444

## Task 11: Sweep: report unsaved work inside .dev without running submodule settings

Depends on: Task 8

The sweep's status call ignores all submodules on purpose (`src/superclaude/cli/sweep/probes.py:109-117`; a submodule's own settings could start a program, issue 547). Keep `--ignore-submodules=all` on that call. Add one separate read for `.dev` that reports only whether `.dev` holds unsaved files, covering both a fetched submodule and an unfetched `.dev` folder that holds plain files. The existing filter inspections block only on a filter that a tracked file selects and never look for a file-system monitor setting (`probes.py:1664-1685`), so this task adds a new inspection that runs before the read and starts no program: it reads the `.dev` checkout's configuration files as text (`git config --file <path> --list`, which runs no filter and no monitor) and reports the worktree as unknown, never as clean, when any `core.fsmonitor` value other than false or any `filter.` key is set there, whether or not a tracked file selects it, or when a configuration file cannot be read, (M7) or when any `include.` or `includeif.` key is present (`--file` does not follow included files). Only when the inspection passes does the read run, with the guarded prefix `git --no-optional-locks -C <path> -c core.fsmonitor=false`, (M7) and it also carries `--ignore-submodules=all`, so a submodule nested inside `.dev` is not entered. Add tests under `tests/sweep/` and update the comment at `probes.py:1674-1680` that names this upgrade.

Acceptance criteria:
- A worktree whose `.dev` submodule holds an untracked file, and one whose unfetched `.dev` folder holds a plain file, are no longer reported clean; the new tests fail on the code before this change.
- A `.dev` submodule whose own configuration names a filter program that no tracked file selects, and one that names a monitor program, are each reported as unknown and the program is not run (each test uses a marker file the program would create).
- (M7) A filter program named only in an included file is reported as unknown and not run; and the new read carries `--ignore-submodules=all`, shown by a test where a submodule nested inside `.dev` names a program that is not run.
- The entry at index 0 of `ALLOWED_GIT` still carries `--ignore-submodules=all`, and every existing test under `tests/sweep/` passes.

## Task 12: Test a .dev submodule with Orca worktrees on a scratch copy

Depends on: Task 9, Task 10, Task 11

Stop and ask: the owner's go for this exact step (it adds a submodule, in a scratch copy only) must be recorded in `./artifacts/owner-answers.md`; and the coordinator or a person, not the executor, runs `orca worktree create` and the worktree save and removal commands, because a worker may not create worktrees. The executor prepares the scratch copy and the checklist, halts, and resumes when the coordinator's results are in `./artifacts/t12-coordinator-run.md`.

Prepare a scratch clone of this repository outside every project worktree, with a local bare repository standing in for the `.dev` repository and mounted at `.dev` as a submodule; nothing is pushed and no GitHub repository is created. A local scratch clone has an origin that is not ours, so the cleanup script keeps it as "not our repo" (`scripts/worktree_cleanup.py:2377-2378`): the scratch run therefore cannot show a real removal, and this task does not claim it does. What it shows is the `.dev` state the script reports (the listing output of Task 8) and what the other checks see. Write the checklist `./artifacts/t12-checklist.md`, with three worktrees of the scratch copy made with `orca worktree create`: one left as created; one where a plain file is written into `.dev` without fetching it; one where `.dev` is fetched and then holds an untracked file, an ignored file and an unpushed commit. For each: record whether `.dev` is present and at which commit; run the cleanup script's listing and record the `.dev` state it prints; run `/sc:worktrees archive` and `retire` and record what they print; run the plan gate, the Evidence guard and the sweep against it. Also run, in the scratch copy with the submodule mounted, the test files Task 13 will list (at least `tests/unit/test_shadow_results_rules.py` and `tests/test_precommit_evidence_exclusions.py`) and record each result. Write the results as `docs/developer-guide/dev-submodule-worktree-test.md`. The removal path itself is proven by the fixture tests of Task 8, which the report cites by test name.

Stop and ask after the results: the layout answer (keep the submodule, or another layout) is asked again with the report attached, and must be recorded with a date after the report's date before any task of Phase 4 starts. The answer recorded on 2026-12-25 was given before the test and is not enough. The executor asks; the coordinator relays the answer; the executor records it with the answering person's or tool's words quoted.

Covers: REQ-1442018

Acceptance criteria:
- `docs/developer-guide/dev-submodule-worktree-test.md` reports, from an observed run, whether `.dev` is present in a worktree made with `orca worktree create` and what `/sc:worktrees archive` and `retire` print for it, with the commands and their output, and says plainly that a real removal was not exercised on the scratch copy and why.
- The test passes only if all of these hold in the observed run: the listing shows the state "holding files" for the second worktree and "unsaved work" for the third, and a state that is neither for the first; the plan gate, the Evidence guard and the sweep each saw the content inside `.dev` (stated per check). If any one does not hold, the test counts as failed and the result goes back to the owner before any task of Phase 4 starts.
- The report lists the result of each test file run with the submodule mounted; a failing test is named with its output.
- The scratch copy and its bare repository are outside this repository and are listed in the report with their paths; `.gitmodules` of this repository is unchanged.
- `./artifacts/owner-answers.md` holds the go for the scratch submodule and, dated after the report, the layout answer.

## Phase 4: Move this repository's .dev into its own repository

## Task 13: Tests that read or probe .dev pass with the submodule and skip clearly without it

Depends on: Task 12

Stop and ask: the layout answer recorded after the report of Task 12 must be "keep the submodule" in `./artifacts/owner-answers.md`; for any other layout, halt and report that Phases 4 and 5 need a new plan.

In `tests/test_precommit_evidence_exclusions.py`, replace the bare `assert (ROOT / path).is_file()` at line 62 with a check that skips with a clear message when `.dev` is absent or empty and still fails when `.dev` is present but the file is missing. Search `tests/` for three kinds of test and list each one found in `./artifacts/t13-dev-readers.md` with its kind: tests that require files under `.dev/` to exist; tests that run a git command on a path under `.dev/` (for example `git check-ignore`, `git ls-files`, `git status`, `git show`); and tests that read ignore rules or tracked-file lists for `.dev/`. `tests/unit/test_shadow_results_rules.py` (lines 11-16 run `git check-ignore` on a path under `.dev/` and expect exit code 1) is of the second kind and is changed according to the behaviour recorded in `./artifacts/t7-git-behaviour.md` and its result in the scratch copy (Task 12): the rule it protects (Decide results are not ignored) is then checked against the ignore rules that apply where those files live after the move. Give the first kind the same skip treatment through one shared helper in `tests/conftest.py`. Also search product code (`src/superclaude/`, `scripts/`) for git queries and writes on `.dev/` paths that Tasks 8 to 11 do not cover, list each in `./artifacts/t13-dev-readers.md`, and fix, with a test, each one that a submodule would make wrong (R2:M12). One is known: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:438-445` would report nothing tracked, and its copy step (lines 463-530) must not write into an unfetched `.dev` (it fetches `.dev` first, or copies nothing and says so).

Covers: REQ-1442015

Acceptance criteria:
- With `.dev` present as today, `uv run pytest tests/test_precommit_evidence_exclusions.py tests/unit/test_shadow_results_rules.py -v` passes.
- In the scratch copy of Task 12 with the submodule mounted, every test file listed in `./artifacts/t13-dev-readers.md` passes; and with the submodule not fetched, each passes or skips with a message that names the command that fetches `.dev`. Both runs are recorded in `./artifacts/t13-scratch-runs.md` with their output.
- `./artifacts/t13-dev-readers.md` lists every test file of the three kinds, its kind and what was done to it.
- (R2:M12) That file also lists each such product code site and what was done; a test shows the issue launcher sees files tracked inside `.dev` and writes nothing into an unfetched `.dev`.

## Task 14: Reword the "always staged" rule for a submodule

Depends on: Task 13

Stop and ask: the staging rule answer must be recorded in `./artifacts/owner-answers.md`. The recommendation (records are staged inside the `.dev` repository, the coordinator moves the pointer, the rule text otherwise stays) also asks for one more sentence in the rule: `.dev` records are committed and pushed in the `.dev` repository before a worktree is removed. Task 8 makes the cleanup script keep a worktree whose `.dev` holds unpushed commits or unsaved files, which is the check behind that sentence. The same answer names the `.dev` branch workers commit to and who pushes it (recommended: a `.dev` branch named like the worker's own feature branch, pushed by the worker and merged into the default branch by the coordinator), and the reworded rule states it (R2:M11).

Replace the rule in `CLAUDE.md` (lines 35-37) and in `src/superclaude/core/CLAUDE.md` (line 37, which also covers `.dev/decide/shadow/`) with the wording the owner chose, and update the six installed primitives (commands, skills and rule files copied to each user's machine) that repeat the words "always staged" today: `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, `src/superclaude/skills/sc-implement-protocol/SKILL.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`, `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md` and `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md`. Search `src/superclaude/` and `plugins/superclaude/` again for the rule in other words (for example `git add .dev/tasks`) and list every site in `./artifacts/t14-rule-sites.md`, each marked changed or unchanged by the chosen wording. The tests that pin the rule are, by name: `tests/core/test_project_claude_md_absolute_rules.py`, `tests/skills/test_implement_unattended.py` (lines 542-575), `tests/skills/test_worker_contract.py` (lines 3814-3837 and the further entries below them) and `tests/unit/test_shadow_results_rules.py` (lines 19-24, which require the words "always staged" and `.dev/tasks/` in `src/superclaude/core/CLAUDE.md`). Three more files contain the phrase and are read before deciding whether they pin it: `tests/evidence/test_gitignore_evidence.py`, `tests/release_prep/test_propose.py` and `tests/vcs/test_stage_plan_bulky_evidence.py`; the fixture `tests/cli/reflect/fixtures/panel_lint_legacy/adversarial/merged-verdict.yaml` is left alone. Search `tests/` once more, ignoring letter case, for "always staged" and for each sentence that changes, add any further file to the list, and update every pinning test to the chosen wording. If the chosen wording keeps a pinned sentence, its test stays as it is and the list says so. Run `make sync-dev` and `make verify-sync`. The wording installed for other projects (`src/superclaude/`, `plugins/superclaude/`) stays true where `.dev` is still a plain folder (R2:M14).

Covers: REQ-1442017

Acceptance criteria:
- Both rule files carry the owner's chosen wording, quoted in `./artifacts/owner-answers.md`, and every site in `./artifacts/t14-rule-sites.md` agrees with it: a site the wording changes carries the new text, and a site it keeps is marked unchanged. Each installed site is also marked as reading true for a plain `.dev` folder and for a submodule (R2:M14).
- `./artifacts/t14-rule-sites.md` lists every test file that pins the rule, what it pins and whether it was changed.
- `uv run pytest tests/core/test_project_claude_md_absolute_rules.py tests/skills/test_implement_unattended.py tests/skills/test_worker_contract.py tests/unit/test_shadow_results_rules.py -v` passes, together with any further pinning test file the list names.
- `make verify-sync` passes.
- Start state: none, launch path unchanged: CLAUDE.md:35

## Task 15: Create the .dev repository and mount it as a submodule

Depends on: Task 14

Stop and ask: the repository owner answer (recommended: IronbellyOrg, private; this repository is public today, so its `.dev` content is already public and the old history stays so), and the owner's own go for each of three steps (create the GitHub repository; remove `.dev` content from this repository's tracking; add the submodule), must be recorded in `./artifacts/owner-answers.md`. The coordinator or the owner creates the repository and makes every push; the executor prepares the content and the commands and halts for each step.

Before anything is prepared, write `./artifacts/t15-preflight.md`. It lists, for the main checkout and for every worktree the coordinator names from `orca worktree list` (the coordinator runs that command and the listing in each checkout; the executor does not enter other worktrees), the untracked, ignored, (M8) modified and staged files under `.dev/` (for example the files behind `.gitignore:93-94` and `259-267`), and it lists every open branch and pull request that has commits touching `.dev/` which are not yet on the development branch. The move does not go ahead while either list holds an entry with no recorded handling. Handling for local files: each checkout's untracked, ignored, (M8) modified and staged `.dev` files (the staged and the on-disk version when they differ) are saved to a dated archive outside the repository, the archive is read back, and its path is recorded, before that checkout fetches the submodule; no such file is deleted by this task. If fetching `.dev` is then refused because the folder is not empty (Task 7 observes this), the saved local files are moved aside outside the repository, `.dev` is fetched, and they are put back without overwriting a fetched file; one that would overwrite stays aside and is listed (R2:M16). Handling for open branches: each one is merged before the move, or its `.dev` changes are copied into the `.dev` repository content and recorded, as the coordinator decides per branch; the procedure a branch created before the move follows afterwards is written from the merge behaviour observed in `./artifacts/t7-git-behaviour.md`.

Prepare the `.dev` repository content from the current `.dev/` tree without its history (the owner said the old history need not move), with the ignore rules and Evidence guard workflow templates from Task 10. Apart from the archives converted below, every file this repository tracks under `.dev/` goes into that content with `git add -f`, so no copied ignore rule drops one (FR:F1). If Task 2 answered yes and the owner gave his go for it, convert the seven existing `.tgz` archives to the new format in that content, reading each new archive back against the old one member by member before the old file is left out; in the same step rewrite every row of `.dev/tasks/done-archive/INDEX.tsv` to the new archive name and update the restore instructions in `.dev/tasks/done-archive/README.md` to the `superclaude dev-archive` commands. Without that go the seven files, the index and the instructions stay as they are. After the coordinator has created the repository and pushed that content, compare the paths and content ids that `git ls-files -s .dev` lists on the current development branch with the pushed content, record the result in `./artifacts/t15-preflight.md`, and halt on any difference that no recorded conversion explains (R2:M10). Then stop tracking `.dev/` in this repository (history is not rewritten), add the entry to `.gitmodules` at path `.dev`, and write `docs/developer-guide/dev-repository.md`: the one command that fetches `.dev` after a clone, what works without it, how records are staged under the new rule, and what a worker must do when its worktree's `.dev` is not fetched. Record `make test` results with and without `.dev` fetched in `./artifacts/t15-make-test.md`.

Covers: REQ-1442013, REQ-1442014

Acceptance criteria:
- `./artifacts/t15-preflight.md` exists before the first of the three steps, and every entry in both of its lists has a recorded handling; for each checkout the saved archive's path is given and its read-back result is stated.
- (R2:M10) The comparison of tracked and pushed files is recorded before tracking stops and has no unexplained difference.
- `git submodule status` shows `.dev` with a commit, and `.gitmodules` lists it at path `.dev`.
- In a fresh clone, the documented command exits 0 and `.dev` is present; in a clone that does not fetch it, the build works and the tests that do not need `.dev` pass; `./artifacts/t15-make-test.md` states the `make test` result for both cases and names every failing test.
- This repository's history is unchanged before the removal commit (no rewritten commits), and the seven existing archives are present in the `.dev` repository in the form the existing archives answer chose; `superclaude dev-archive` finds every package the index lists in an archive file that exists, and the restore instructions name commands that exist.
- After the submodule is mounted, the coordinator repeats the worktree checks of Task 12 on this repository (create a worktree, record whether `.dev` is present and its state in the listing, archive and retire it), and the observed result is added to `docs/developer-guide/dev-submodule-worktree-test.md`.
- `./artifacts/owner-answers.md` holds a separate quoted go for each of the three steps.

## Phase 5: Repeatable migration for other projects

## Task 16: Write the migration script with a dry run, and its guide

Depends on: Task 15

Stop and ask: the order of the projects after this repository is the owner's decision and must be recorded in `./artifacts/owner-answers.md` before the guide names any project; no other project's repository is read or changed by this task.

Create `scripts/dev_repo_migrate.py` from the steps Task 15 performed: by default a dry run that prints every step it would take for the repository it is run in (the preflight lists of local files and open branches, content to copy, tracking to stop, submodule entry to add, checks to install) and changes nothing; `--write` performs only the local steps and stops before any step that needs a repository to exist or a push, and refuses while the preflight lists hold an entry with no recorded handling. Add `tests/unit/test_dev_repo_migrate.py` with a fixture repository in `tmp_path`, and extend `docs/developer-guide/dev-repository.md` with the migration procedure and the owner's project order.

Covers: REQ-1442019

Acceptance criteria:
- Run without `--write` in a fixture repository, the script prints the steps and leaves the tree byte-identical (test compares a tree hash).
- With `--write` it performs the local steps on the fixture and stops with a message before the first outward step; with an untracked file under `.dev/` and no recorded handling it refuses and names the file.
- The guide documents the procedure and lists the projects in the order the owner gave, quoted from `./artifacts/owner-answers.md`.
- `uv run pytest tests/unit/test_dev_repo_migrate.py -v` passes.
- Start state: none, reads no runtime id at start: scripts/dev_repo_migrate.py:1
