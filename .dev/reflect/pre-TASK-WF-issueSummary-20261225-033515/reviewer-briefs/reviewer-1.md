# Reviewer 1 brief (analyzer)

Persona: analyzer. Mode: pre-execution (UC-1). The work under review is the plan file in the first grounding hunk; the spec is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md`. Look for wrong or unsupported statements about the code, contradictions between tasks, wrong order or dependencies, acceptance checks that cannot pass or cannot fail, and steps that would lose data or act outside the stated limits. Grade each finding by what changes if the flawed text is corrected.

## T1 card excerpt

## Root-cause / deviation section

- D1 (closed). Task 7 no longer carries a `Depends on` line that nothing in it used.
- D2 (closed). Task 5 changes `.pre-commit-config.yaml` only if an observed run of the hook refuses a test archive, and records that run.
- D3. Tasks 7, 9 and 10 carry no `Covers:` line. They come from the Risks line of the source (line 20) and the analysis file; the source has no criterion id for them. Acceptable, and stated here so it is not read as invented scope.
- D4. Every later phase starts at a stop-and-ask point, as the source's "What each answer does" list (lines 12-19) requires. Three answers from Decide (the tool that answers worker questions for the owner) are recorded in `./artifacts/owner-answers.md`: weekly period, existing archives converted at the move, submodule if the worktree test passes. Four are still with the owner and the plan carries a recommendation for each without using it as an answer: repository owner, staging rule, packing age, issue split.
- D5. Open question for reviewers: Task 3 names "the format Task 2 named"; if Task 2 answers no, the plan does not say which format the workflow uses instead (source line 28 says "if yes, use `.zip`" and is silent on no).

## Structural / risk section

- S1. Tasks 7 to 10 change four safety-relevant code paths. Each has an acceptance bullet that requires a new test failing on the old code and the existing tests still passing with `.dev` as a plain folder. Blast radius: `gate` at `remediate.py:2211` is the only caller of `_gate_touched` (codegraph, 1/1), and the plugin mirror is named.
- S2. Task 10 adds a git read inside a submodule. The plan keeps `--ignore-submodules=all` on the existing call and requires an "unknown, never clean" result when safety cannot be proven. The design of the safe read is left to the executor; this is the least specified code task.
- S3. Task 14 has three separate owner goes and the executor never creates the repository or pushes. History is not rewritten.
- S4. Task 6 changes tracked `.dev` content only after a quoted go.

## Structural signals

- S_scope: 15 tasks. S_domains: 4 (code, tests, docs, config). S_dev_density: 0.087.
- best_practice_grade (self-assessed, before calibration): 4 of 5.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-25T03:35:48Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1442 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1442

### .dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md:1-266

````markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-033515
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Issue 1442: archive format research, a workflow that packs old .dev data, and moving .dev into its own repository

Source: ./source.md
Goal: The question "can one file be read from a `.zip` without unpacking it" is answered with measurements that can be repeated; a workflow packs old `.dev` data into searchable archive files without losing anything; and `.dev` can move into its own GitHub repository, mounted as a submodule (a separate repository shown as a folder), after the checks that would stop seeing inside it are fixed and tested. Only Phase 1 needs no owner answer. Every later phase starts at a stop-and-ask point.

## Constraints

- Owner answers of 2026-12-17 (recorded in `.dev/issues/1442/owner-answers-comment.md`) replace parts of the issue text: "Each .dev repo is hosted on github"; "dev history isn't important, it will still live in the main repo, or we convert the main repo to the .dev repo and create a fresh new repo for the actual code/project/everything outside of .dev"; and "Route A", which that record explains as: this repository stays the code repository and a new GitHub repository holds `.dev` as a submodule.
- Hard limits, whatever a task says: no task creates a GitHub repository, changes tracked `.dev` content, adds a submodule, rewrites history or touches another project's repository without the owner's own go for that exact step. A go for one step is not a go for the next. Writing this plan's own package and its `./artifacts/` is not such a change.
- Stop-and-ask rule: a task with a `Stop and ask:` paragraph does not start until every answer it names is recorded in `./artifacts/owner-answers.md` with the answering person's or tool's words quoted, the date and the question. When an answer is missing, the executor halts before changing any file, asks the coordinator once with a `DECISION NEEDED:` block (question, options, its own recommendation), and resumes only on the reply. It never assumes an answer and never uses a recommendation as an answer.
- The seven owner questions, by the names the tasks use: repository owner (which GitHub account or organisation holds each `.dev` repository, private or public); staging rule (what the "`.dev/tasks/` is always staged" rule says once `.dev` is a submodule, `.dev/decide/shadow/` included); archive period (weekly or monthly); packing age (how old data must be before it is packed, per folder); existing archives (whether the seven `.tgz` files are converted to `.zip`); issue split (one issue, or a split so the archive workflow starts first); layout (after the worktree test: submodule or another layout). The full ask blocks are in `.dev/issues/1442/worker-plan/asks/`.
- Answers recorded so far, in `./artifacts/owner-answers.md` (relayed by the coordinator on 2026-12-25, message `msg_398ca49f9428`; they come from Decide, the tool that answers worker questions for the owner, and the coordinator calls them "not owner decisions"): archive period is weekly, with a size check because one large week could pass GitHub's 100 MB limit; existing archives are left alone now and converted at the move, only if the research of Task 2 says yes and the owner gives his go; layout is the submodule if the worktree test of Task 11 passes, and a failed test goes back to the owner.
- Still with the owner, with the recommendation each task carries until he answers (a recommendation is never used as an answer): repository owner (recommended: the organisation IronbellyOrg, private); staging rule (recommended: records are staged inside the `.dev` repository and the coordinator moves the pointer in this repository); packing age (recommended by Decide: finished task packages only, 7 days after they finish, other folders left as a later setting; the worker's own recommendation was 7 days for finished task packages and 30 days for other folders); issue split (recommended: split in two, the archive workflow first).
- If the issue split answer moves Phases 3 to 5 to another issue, those phases are not run from this plan; the executor writes the draft text of that second issue, with the recorded answers quoted in it, to `./artifacts/second-issue-draft.md`, files nothing, halts and reports it.
- `.dev/tasks/` is always staged (`git add .dev/tasks`) until Task 13 changes the rule with the owner's answer.
- Outward actions (creating a repository, any push other than the worker's own feature branch, a merge, an install, running `orca worktree create`) are done by the coordinator or a person, never by the executor of a task.
- A governed worker's push is refused when it adds an ignored file or weakens the ignore rules (`src/superclaude/hooks/scripts/launch-level-pre-push.sh:284-294`); a task that changes `.gitignore` says so in its result so the coordinator pushes it.
- Edits to files under `src/superclaude/skills/`, `commands/`, `agents/`, `hooks/` are followed by `make sync-dev` and `make verify-sync`; the `.claude/` copies are never staged.
- While building, run only the affected test files; `make test` and `make lint` run once before a commit.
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

Run the Task 1 script on `.dev/tasks/done-archive` (read-only), once plain and once with `py7zr`, and save both outputs as `./artifacts/t2-bench.log` and `./artifacts/t2-bench-7z.log`. Build one small and one large `.zip` in a temporary directory outside the repository and check, for each tool agents use here, whether one member can be listed, read and searched without unpacking the archive: the Bash tool with Python `zipfile`; `unzip -p` only if installed; and the Read tool given a path inside a `.zip` and the `.zip` path itself. Save the table (tool, action, command or tool call, result) as `./artifacts/t2-tool-access.md`. Then write `docs/developer-guide/dev-archive-format.md`: the research question, a yes or no answer with the measured rows, the tool access table, the tool availability line, the format the archive workflow will produce (`.zip` if the answer is yes), and the exact commands to repeat the measurement. Add the new page to `docs/developer-guide/documentation-index.md` if that index lists pages by name.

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

Stop and ask: archive period, packing age and issue split must be recorded in `./artifacts/owner-answers.md` before this task starts. Archive period is recorded (weekly). Packing age and issue split are still with the owner; the recommendations are in Constraints.

Create the package `src/superclaude/cli/dev_archive/` with `__init__.py` and `core.py`, and tests in `tests/dev_archive/test_core.py`, using the format Task 2 named and Python's standard library only. `core.py` provides: a plan function that lists, for a `.dev` folder and the recorded packing age, which items would be packed into which period archive, and changes nothing; a pack function that writes one archive per period (the recorded period) beside an index, reads every member back and compares size and sha256 with the original, and only then removes the originals; and a skip list of items that tests or hooks still read. The skip list starts with the package `TASK-WF-planTheFixForIss-20261123-185337` (kept unpacked today because `tests/test_precommit_evidence_exclusions.py` requires its files, per `.dev/tasks/done-archive/README.md`) and with every path that file's `CASES` name. Before packing anything, search `tests/`, `scripts/`, `src/superclaude/hooks/` and `.pre-commit-config.yaml` for literal paths under `.dev/` that a test or hook requires to exist, add each one found to the skip list, and save the list with the file and line that requires each path as `./artifacts/t3-skip-list.md`. Skipped items are reported, not packed. Archives are never written under an `artifacts/` or `retries/` folder, because `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:65-66` treats `.zip` and `.tgz` there as generated output limited to 200,000 bytes. An archive that would pass 100 MB (GitHub's file limit) is split into numbered parts of the same period and the index names the part.

Covers: REQ-1442007, REQ-1442010, REQ-1442011

Acceptance criteria:
- The plan function on a fixture tree returns the items and their target archives and leaves every file's bytes and modification time unchanged.
- The pack function removes an original only after its member was read back with matching size and sha256; a test that corrupts the archive between write and read-back shows nothing was removed and an error names the member.
- Skipped items appear in the plan and pack results with the reason, and stay on disk; `./artifacts/t3-skip-list.md` names, for every skipped path, the test or hook file and line that reads it.
- A test with a low size limit shows the split into parts and the index naming the right part.
- `uv run pytest tests/dev_archive/test_core.py -v` passes.

## Task 4: Add the `superclaude dev-archive` command: plan, pack, list, read, search, restore

Depends on: Task 3

Create `src/superclaude/cli/dev_archive/cli.py` with a `dev_archive_group` and register it in `src/superclaude/cli/main.py` the way the other groups are (`main.add_command(<group>, name=...)`, lines 570-614). Subcommands: `plan` (default behaviour, a dry run that lists what would be packed), `pack` (does nothing unless `--write` is given; removes originals only with `--write --remove-originals`), `list <archive>`, `read <archive> <member>`, `search <pattern>` (over members without unpacking the archive to disk), and `restore <item>` (brings one item back to its old path from the index; refuses to overwrite an existing path). The index maps each packed item to its archive in a per-period file `<period>.index.tsv` beside the archive, so no index file nears the 1,000-line limit that `vcs_evidence.py:17` and `:62` put on `*.tsv` under `.dev/`; lookups also read the existing `.dev/tasks/done-archive/INDEX.tsv` and can list and read members of the existing `.tgz` files. Add tests in `tests/dev_archive/test_cli.py` and a usage page `docs/developer-guide/dev-archive.md` with the documented commands.

Covers: REQ-1442008, REQ-1442009

Acceptance criteria:
- `superclaude dev-archive plan <folder>` and `superclaude dev-archive pack <folder>` without `--write` change nothing on disk (test compares a tree hash before and after).
- `list`, `read` and `search` return one member's name, bytes and matches without unpacking the whole archive to disk; a test reads one member from a small and from a large archive, reports both timings, and fails when the read from the large archive takes more than ten times as long as the read from the small one.
- `restore <item>` recreates the item at its old path with matching sha256 and refuses when the path exists.
- The index maps every packed item to its archive, and a lookup of a package listed in the existing `INDEX.tsv` names its `.tgz`.
- `uv run pytest tests/dev_archive -v` passes and `docs/developer-guide/dev-archive.md` shows each command.
- Start state: none, reads no runtime id at start: src/superclaude/cli/dev_archive/cli.py:1

## Task 5: Let archives pass the ignore rules and size checks

Depends on: Task 4

Change `.gitignore` so the archive files the workflow writes are not ignored: add a re-include rule for the archive folder after the `*.zip` line (line 150) and leave `*.zip` ignored everywhere else. Add the archive folder to the `exclude` of the `check-added-large-files` hook in `.pre-commit-config.yaml` (lines 30-31) only if the hook refuses a test archive larger than the hook's own size limit when run on it (`uv run pre-commit run check-added-large-files --files <test archive>`), and record that run and its result in the task result; state in `docs/developer-guide/dev-archive.md` the size rules (a part is at most 100 MB, what the workflow does when one would be larger) and that a governed worker cannot push this change (`L2-IGNORE-RULES`, `src/superclaude/hooks/scripts/launch-level-pre-push.sh:284-294`), so the coordinator pushes it. Add a test `tests/dev_archive/test_ignore_rules.py`.

Covers: REQ-1442012

Acceptance criteria:
- `git check-ignore -v <archive folder>/<period>.zip` prints nothing, while `git check-ignore -v some/other/file.zip` still prints the `*.zip` rule.
- The Evidence guard (`superclaude` evidence check, `src/superclaude/cli/evidence/`) accepts an archive and a per-period index placed in the archive folder; the test runs the classifier of `vcs_evidence.py` on both paths.
- No archive part written by the workflow is over 100 MB, and the documentation page says what happens when one would be.
- The task result states that the `.gitignore` change must be pushed by the coordinator.

## Task 6: First real packing run on this repository's .dev

Depends on: Task 5

Stop and ask: the owner's go for this exact step (it changes tracked `.dev` content), and the existing archives answer, must be recorded in `./artifacts/owner-answers.md` before this task starts.

Run `superclaude dev-archive plan` on `.dev/tasks/done` (and on the other folders the packing age answer covers) and save the listing as `./artifacts/t6-plan.txt`. Record `git ls-files | wc -l` and `du -sh .dev` before. Run `pack --write --remove-originals`, then record both numbers again, in `./artifacts/t6-before-after.md`. Apply the existing archives answer as recorded: the seven `.tgz` files are left as they are in this task and are converted at the move (Task 14), only if Task 2 answered yes and the owner gives his go. If the owner later records another answer and they are converted here, each new archive is read back against the old one member by member before the old file is removed.

Covers: REQ-1442006

Acceptance criteria:
- One archive file (or numbered parts) exists per period for the packed data, and the packed items are no longer in the working tree.
- `./artifacts/t6-before-after.md` shows fewer tracked files and fewer bytes on disk after than before, with the commands used.
- Every skipped item is listed with its reason, and `uv run pytest tests/test_precommit_evidence_exclusions.py -v` still passes.
- `./artifacts/owner-answers.md` holds the owner's go for this step, quoted, with its date.

## Phase 3: Make the checks safe for a .dev submodule, then test it with worktrees

## Task 7: Worktree removal: check and save work inside a .dev submodule

Stop and ask: the issue split answer must be recorded in `./artifacts/owner-answers.md` before this task starts; if it moves this phase to another issue, halt and report.

In `scripts/worktree_cleanup.py`, make `read_shadow_state` (lines 2568-2590) list the Decide results under `.dev/decide/shadow/` (`SHADOW_DIR`, line 427) from inside the `.dev` repository when `.dev` is a submodule, and compare them with that repository's remote, so an empty listing from the main repository can no longer pass the rule. Make the save step, which is built from the status call at line 1702, include changed and untracked files inside a `.dev` submodule instead of one folder entry. Any state that cannot be read keeps the worktree, as today. Add submodule fixtures (local bare repositories in `tmp_path`, no network) to `tests/worktree_cleanup/test_shadow_rule.py` and `tests/worktree_cleanup/test_archive.py`. Update `scripts/worktree_cleanup_PROVENANCE.md` if it records the script's behaviour.

Acceptance criteria:
- With `.dev` as a submodule that holds an unpushed file under `decide/shadow/`, `read_shadow_state` returns a reason to keep the worktree; the new test fails on the code before this change.
- With uncommitted and untracked files inside the `.dev` submodule, the saved backup contains those files; the new test fails on the code before this change.
- With `.dev` as a plain folder, every existing test in `tests/worktree_cleanup/` still passes.
- `uv run pytest tests/worktree_cleanup -v` passes.

## Task 8: Plan gate: count task packages inside a .dev submodule

Depends on: Task 7

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, make `_gate_touched` (lines 1847-1873, used by `gate` at line 2211) also read changed, committed and untracked paths from inside `.dev` when it is a submodule and map them back to `.dev/tasks/(to-do|done)/<package>/` so `TOUCHED_RE` (line 1787) matches them. Apply the same change to the plugin mirror `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, run `make sync-dev` and `make verify-sync`, and add a submodule case to `tests/skills/test_plan_gate.py`.

Covers: REQ-1442016

Acceptance criteria:
- With `.dev` as a submodule, the gate refuses an untracked to-do plan package inside it the same way it refuses one in a plain `.dev` folder; the new test fails on the code before this change.
- With `.dev` as a plain folder the existing cases of `tests/skills/test_plan_gate.py` pass unchanged.
- The `src/` file and the plugin mirror are identical in the changed function, and `make verify-sync` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2211

## Task 9: Evidence guard: a check that runs inside the .dev repository

Depends on: Task 7

The required Evidence guard skips submodule entries (`src/superclaude/cli/evidence/cli.py:454`), so bulky output committed in the `.dev` repository would go unchecked. Keep that skip, and make the guard usable from the root of a repository whose content is what `.dev/` holds today: add an option to `src/superclaude/cli/evidence/cli.py` that treats the repository root as `.dev/` when classifying paths, with tests in `tests/evidence/`. Write the workflow file and ignore rules the new `.dev` repository will need as templates under `docs/developer-guide/dev-repository/` (they are copied into that repository in Task 14, not created anywhere else now).

Acceptance criteria:
- Run with the new option in a fixture repository whose root mirrors `.dev/`, the guard refuses a generated file over the limits of `vcs_evidence.py` (1,000 lines, 200,000 bytes) and accepts a planning document; the test fails without the option.
- Without the option, every existing test under `tests/evidence/` passes unchanged.
- The template workflow and ignore rules exist under `docs/developer-guide/dev-repository/` and name the command with the new option.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:444

## Task 10: Sweep: report unsaved work inside .dev without running submodule settings

Depends on: Task 7

The sweep's status call ignores all submodules on purpose (`src/superclaude/cli/sweep/probes.py:109-117`; a submodule's own settings could start a program, issue 547). Keep `--ignore-submodules=all` on that call. Add one separate read for a `.dev` submodule that uses the same guarded prefix (`git --no-optional-locks -C <path> -c core.fsmonitor=false`) and the existing filter inspections before it runs, and reports only whether `.dev` holds uncommitted or untracked files; when the inspection cannot prove the read is safe, the worktree is reported as unknown, never as clean. Add tests under `tests/sweep/` and update the comment at `probes.py:1674-1680` that names this upgrade.

Acceptance criteria:
- A worktree whose `.dev` submodule holds an untracked file is no longer reported clean; the new test fails on the code before this change.
- A `.dev` submodule whose own configuration names a filter or fsmonitor program is reported as unknown and the program is not run (the test uses a marker file the program would create).
- The entry at index 0 of `ALLOWED_GIT` still carries `--ignore-submodules=all`, and every existing test under `tests/sweep/` passes.

## Task 11: Test a .dev submodule with Orca worktrees on a scratch copy

Depends on: Task 8, Task 9, Task 10

Stop and ask: the owner's go for this exact step (it adds a submodule, in a scratch copy only) must be recorded in `./artifacts/owner-answers.md`; and the coordinator or a person, not the executor, runs `orca worktree create` and the worktree save and removal commands, because a worker may not create worktrees. The executor prepares the scratch copy and the checklist, halts, and resumes when the coordinator's results are in `./artifacts/t11-coordinator-run.md`.

Prepare a scratch clone of this repository outside every project worktree, with a local bare repository standing in for the `.dev` repository and mounted at `.dev` as a submodule; nothing is pushed and no GitHub repository is created. Write the checklist `./artifacts/t11-checklist.md`: create a worktree of the scratch copy with `orca worktree create`; record whether `.dev` is present and at which commit; run `/sc:worktrees archive` and `retire` on it; run the plan gate, the Evidence guard and the sweep against it (the fixes of Tasks 7 to 10). Write the results as `docs/developer-guide/dev-submodule-worktree-test.md`.

Stop and ask after the results: the layout answer (keep the submodule, or another layout) must be recorded before any task of Phase 4 starts.

Covers: REQ-1442018

Acceptance criteria:
- `docs/developer-guide/dev-submodule-worktree-test.md` reports, from an observed run, whether `.dev` is present in a worktree made with `orca worktree create` and whether `/sc:worktrees archive` and `retire` still work on it, with the commands and their output.
- The report states for each of the plan gate, the Evidence guard, the sweep and worktree removal whether it saw the content inside `.dev`.
- The scratch copy and its bare repository are outside this repository and are listed in the report with their paths; `.gitmodules` of this repository is unchanged.
- The report shows, from the observed run, that uncommitted and unpushed work inside `.dev` is noticed before the worktree is removed (the removal keeps the worktree or saves the work); if it is not noticed, the test counts as failed and the result goes back to the owner before any task of Phase 4 starts.
- `./artifacts/owner-answers.md` holds the go for the scratch submodule and, after the results, the layout answer.

## Phase 4: Move this repository's .dev into its own repository

## Task 12: Tests that read .dev pass with the submodule and skip clearly without it

Depends on: Task 11

Stop and ask: the layout answer must be "keep the submodule" in `./artifacts/owner-answers.md`; for any other layout, halt and report that Phases 4 and 5 need a new plan.

In `tests/test_precommit_evidence_exclusions.py`, replace the bare `assert (ROOT / path).is_file()` at line 62 with a check that skips with a clear message when `.dev` is absent or empty and still fails when `.dev` is present but the file is missing. Search `tests/` for other tests that require files under `.dev/` to exist, list each one found in `./artifacts/t12-dev-readers.md`, and give each the same treatment through one shared helper in `tests/conftest.py`.

Covers: REQ-1442015

Acceptance criteria:
- With `.dev` present, `uv run pytest tests/test_precommit_evidence_exclusions.py -v` passes as before.
- With `.dev` moved aside in a temporary copy of the repository, the same tests skip, and the skip message names the command that fetches `.dev`.
- `./artifacts/t12-dev-readers.md` lists every test file that reads `.dev` content and what was done to it.

## Task 13: Reword the "always staged" rule for a submodule

Depends on: Task 12

Stop and ask: the staging rule answer must be recorded in `./artifacts/owner-answers.md`. The recommendation (records are staged inside the `.dev` repository, the coordinator moves the pointer, the rule text otherwise stays) also asks for one more sentence in the rule: `.dev` records are committed and pushed in the `.dev` repository before a worktree is removed, which the check of Task 7 enforces.

Replace the rule in `CLAUDE.md` (lines 35-37) and in `src/superclaude/core/CLAUDE.md` (line 37, which also covers `.dev/decide/shadow/`) with the wording the owner chose, and update the six installed primitives that repeat the words "always staged" today: `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, `src/superclaude/skills/sc-implement-protocol/SKILL.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`, `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md` and `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md`. Search `src/superclaude/` and `plugins/superclaude/` again for the rule in other words (for example `git add .dev/tasks`) and list every changed file in `./artifacts/t13-rule-sites.md`. Update `tests/core/test_project_claude_md_absolute_rules.py` to pin the new wording. Run `make sync-dev` and `make verify-sync`.

Covers: REQ-1442017

Acceptance criteria:
- Both rule files carry the owner's chosen wording, quoted in `./artifacts/owner-answers.md`, and no installed primitive still states the old rule.
- `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -v` passes against the new wording.
- `make verify-sync` passes.
- Start state: none, launch path unchanged: CLAUDE.md:35

## Task 14: Create the .dev repository and mount it as a submodule

Depends on: Task 13

Stop and ask: the repository owner answer (recommended: IronbellyOrg, private; this repository is public today, so its `.dev` content is already public and the old history stays so), and the owner's own go for each of three steps (create the GitHub repository; remove `.dev` content from this repository's tracking; add the submodule), must be recorded in `./artifacts/owner-answers.md`. The coordinator or the owner creates the repository and makes every push; the executor prepares the content and the commands and halts for each step.

Prepare the `.dev` repository content from the current `.dev/` tree without its history (the owner said the old history need not move), with the ignore rules and Evidence guard workflow templates from Task 9. If Task 2 answered yes and the owner gave his go for it, convert the seven existing `.tgz` archives to the new format in that content, reading each new archive back against the old one member by member before the old file is left out. After the coordinator has created the repository and pushed that content, stop tracking `.dev/` in this repository (history is not rewritten), add the entry to `.gitmodules` at path `.dev`, and write `docs/developer-guide/dev-repository.md`: the one command that fetches `.dev` after a clone, what works without it, and how records are staged under the new rule. Record `make test` results with and without `.dev` fetched in `./artifacts/t14-make-test.md`.

Covers: REQ-1442013, REQ-1442014

Acceptance criteria:
- `git submodule status` shows `.dev` with a commit, and `.gitmodules` lists it at path `.dev`.
- In a fresh clone, the documented command exits 0 and `.dev` is present; in a clone that does not fetch it, the build works and the tests that do not need `.dev` pass; `./artifacts/t14-make-test.md` states the `make test` result for both cases.
- This repository's history is unchanged before the removal commit (no rewritten commits), and the seven existing archives are present in the `.dev` repository in the form the existing archives answer chose.
- After the submodule is mounted, the coordinator repeats the worktree checks of Task 11 on this repository (create a worktree, record whether `.dev` is present, archive and retire it), and the observed result is added to `docs/developer-guide/dev-submodule-worktree-test.md`.
- `./artifacts/owner-answers.md` holds a separate quoted go for each of the three steps.

## Phase 5: Repeatable migration for other projects

## Task 15: Write the migration script with a dry run, and its guide

Depends on: Task 14

Stop and ask: the order of the projects after this repository is the owner's decision and must be recorded in `./artifacts/owner-answers.md` before the guide names any project; no other project's repository is read or changed by this task.

Create `scripts/dev_repo_migrate.py` from the steps Task 14 performed: by default a dry run that prints every step it would take for the repository it is run in (content to copy, tracking to stop, submodule entry to add, checks to install) and changes nothing; `--write` performs only the local steps and stops before any step that needs a repository to exist or a push. Add `tests/unit/test_dev_repo_migrate.py` with a fixture repository in `tmp_path`, and extend `docs/developer-guide/dev-repository.md` with the migration procedure and the owner's project order.

Covers: REQ-1442019

Acceptance criteria:
- Run without `--write` in a fixture repository, the script prints the steps and leaves the tree byte-identical (test compares a tree hash).
- With `--write` it performs the local steps on the fixture and stops with a message before the first outward step.
- The guide documents the procedure and lists the projects in the order the owner gave, quoted from `./artifacts/owner-answers.md`.
- `uv run pytest tests/unit/test_dev_repo_migrate.py -v` passes.
- Start state: none, reads no runtime id at start: scripts/dev_repo_migrate.py:1
````

### scripts/worktree_cleanup.py:2568-2590

````python
def read_shadow_state(runner: Runner, worktree: str) -> str:
    """ "" when every file under ``.dev/decide/shadow/`` has had, under its own name, the same
    content in a commit that the development branch on GitHub reaches (any remote-tracking branch where the repository names no
    development role), or there is no file; else the reason to keep the worktree. Anything that
    could not be read keeps it."""
    if not os.path.lexists(os.path.join(worktree, SHADOW_DIR)):
        return ""

    def read(*argv: str) -> str | None:
        res = runner.run(["git", *argv], cwd=worktree)
        # a folder git cannot open is only a warning on standard error
        return res.stdout if res.returncode == 0 and not res.stderr.strip() else None

    # every file of the folder: tracked, untracked and ignored alike
    listed = read("ls-files", "-z", "--others", "--cached", "--", SHADOW_DIR)
    if listed is None:
        return SHADOW_UNREAD
    names = sorted({n for n in listed.split("\0") if n})
    if not names:
        return ""
    if not all(n.startswith(SHADOW_DIR + "/") for n in names):
        return SHADOW_UNREAD  # the folder itself is a link or a file
    development = _development_branch(worktree)
````

### src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1847-1873

````python
def _gate_touched(root, base):
    """(state, id) of every package the branch touches: committed, uncommitted, untracked."""
    merge_base = _git(root, "merge-base", base, "HEAD").strip()
    changed = _git(
        root, "diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", merge_base
    ).split("\0")
    # what the push publishes: a package committed on the branch and then deleted or moved
    # without a commit shows no net change against the merge base in the working tree
    committed = _git(
        root,
        "diff",
        "--no-ext-diff",
        "--no-renames",
        "--name-only",
        "-z",
        merge_base,
        "HEAD",
    ).split("\0")
    untracked = _git(root, "ls-files", "--others", "--exclude-standard", "-z").split(
        "\0"
    )
    seen = []
    for path in changed + committed + untracked:
        m = TOUCHED_RE.match(path)
        if m and ID_RE.match(m.group(2)) and (m.group(1), m.group(2)) not in seen:
            seen.append((m.group(1), m.group(2)))
    return seen
````

### src/superclaude/cli/sweep/probes.py:109-117

````python
ALLOWED_GIT: tuple[tuple[str, ...], ...] = (
    (
        "status",
        "--porcelain=v1",
        "-z",
        "--branch",
        "--untracked-files=all",
        "--ignore-submodules=all",
    ),
````

### src/superclaude/cli/evidence/cli.py:444-460

````python
def _check_changes(policy, root: Path, output: bytes) -> list[str]:
    """The refusals among the files each commit (or the index) adds or changes."""
    refused, seen = [], set()
    blobs = _Blobs(root)
    try:
        for commit, entries in _entries(output):
            gone = {e.path: e.old for e in entries if e.mode == "000000"}
            for entry in entries:
                if "U" in entry.status:
                    raise _Failure(f"unmerged path: {entry.path}")
                if entry.mode in ("000000", "160000"):  # deleted, or a submodule
                    continue
                if not entry.path.startswith(".dev/"):
                    continue
                moved = _moved(root, commit, entry, gone)
                if (entry.path, entry.sha, moved) in seen:
                    continue
````

### src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:14-20

````python
from dataclasses import dataclass
from fnmatch import fnmatchcase

LINE_LIMIT = 1000
BYTE_LIMIT = 200000

SPOOL_DIR = ".dev/evidence/"
````

### src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:58-68

````python
    "review-input-*",
    "extras-*",  # raw captures
    "attempt-*",
    "*.diff",
    "*.tsv",
)
# Also generated, but only under one of these folders.
CAPTURE_DIRS = ("artifacts", "retries")
CAPTURE_NAMES = ("*.txt", "*.out", "*.json", "*.tar", "*.tgz", "*.gz", "*.zip")

# A file with any other name is generated only when more than half of its non-blank
````

### tests/test_precommit_evidence_exclusions.py:40-64

````python
    ],
}
CASES = [(hook, path) for hook, paths in CAPTURES.items() for path in paths]


@pytest.fixture(scope="module")
def hooks():
    config = yaml.safe_load((ROOT / ".pre-commit-config.yaml").read_text())
    # The additional hardcoded-secret hook shares check-yaml's ID but has a name.
    return {
        hook.get("name", hook["id"]): hook
        for repo in config["repos"]
        for hook in repo["hooks"]
    }


def excluded(hook, path):
    return bool(re.search(hook.get("exclude", r"(?!)"), path))


@pytest.mark.parametrize(("hook", "path"), CASES)
def test_specific_capture_excluded(hooks, hook, path):
    assert (ROOT / path).is_file()
    assert excluded(hooks[hook], path)

````

### .dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/artifacts/owner-answers.md:1-22

````markdown
# Answers recorded for the stop-and-ask points of this plan

Every entry gives the question, who answered, the date and the answer in the answerer's own words. A missing entry means no answer exists: the task that needs it does not start.

## Archive period (weekly or monthly)

- Answered by: Decide (the tool that answers worker questions for the owner), relayed by the coordinator in message msg_398ca49f9428 on 2026-12-25. The coordinator's label: "Decide's answers (not owner decisions, high confidence)".
- Answer, quoted: "Q3 archive period: Weekly. Still check the size, because one large week could pass GitHub's 100 MB limit."

## Existing archives (the seven .tgz files)

- Answered by: Decide, same message, 2026-12-25.
- Answer, quoted: "Q5 the seven .tgz files: Convert at the move. Leave them now; convert at the move only if the zip research says yes and the owner gives his go; check each new file before removing the old one."

## Layout (submodule or another layout)

- Answered by: Decide, same message, 2026-12-25. This answer is conditional on the worktree test of Task 11, which has not run.
- Answer, quoted: "Q7 layout: Submodule if the test passes (the owner's Route A stands). The test must also prove that unsaved .dev work is noticed before a worktree is removed; a failed test goes back to the owner."

## Not answered (with the owner)

The coordinator wrote in the same message: "Four wait for the owner himself; Decide's picks are recommendations only". They are: repository owner (Q1), staging rule (Q2), packing age (Q4), issue split (Q6). No go exists for any step that creates a repository, changes tracked `.dev` content or adds a submodule.
````

## Coverage slice

| Requirement | Source | Spec line | Matched tasks | Method |
|---|---|---|---|---|
| REQ-1442010 | parsed | 63 | Task 3 | exact |
| REQ-1442011 | parsed | 64 | Task 3 | exact |
| REQ-1442013 | parsed | 66 | Task 14 | exact |
| REQ-1442014 | parsed | 67 | Task 14 | exact |
| REQ-1442016 | parsed | 69 | Task 8 | exact |
| REQ-1442018 | parsed | 71 | Task 11 | exact |
| INF-001 | inferred | 28 | none (best: Task 11 at 0.583) | none |
| INF-002 | inferred | 28 | Task 4 (0.600) | containment |
| INF-003 | inferred | 28 | Task 2 (0.833) | containment |
| INF-004 | inferred | 20 | none (best: Task 1 at 0.250) | none |
