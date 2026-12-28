---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part02Regen-20261227-140227
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1442 part 02: move .dev into its own private repository

Source: ./source.md
Goal: `.dev` lives in its own private repository mounted here as a submodule (a separate repository shown as a folder), after every check and tool that would stop seeing inside it is fixed and tested, with no unsaved `.dev` work lost in any state, and with a repeatable migration for other projects.

## Constraints

- Hard limits, whatever a task says: no task creates a GitHub repository, stops tracking `.dev`, adds a submodule, rewrites history or touches another project's repository without the owner's own go for that exact step. A go for one step is not a go for the next.
- Coordinator order of 2026-12-27: anything that creates a repository, deletes records or runs for real on live data goes to the coordinator first.
- No follow-up issue is filed; what stays open is written as known notes in the pull request.
- Stop-and-ask rule: a task with a `Stop and ask:` paragraph does not start until every answer it names is recorded in `./artifacts/owner-answers.md` with the question asked, the answering person's or tool's words quoted, and the date. When an answer is missing, the executor changes no file, asks the coordinator once with a `DECISION NEEDED:` block, and resumes only on the reply. It never assumes an answer and never uses a recommendation as an answer.
- Known answers: route (this repository stays the code repository and a new GitHub repository holds `.dev` as a submodule; old `.dev` history need not move), every `.dev` repository is private, and records stay always staged (reworded for the separate repository). Hosting in IronbellyOrg is a Decide result, not the owner's own words.
- Still open: the `.dev` branch workers commit to and who pushes it (recommended: a branch named like the worker's feature branch, pushed by the worker, merged by the coordinator); the layout, asked again after the worktree test; whether the seven `.tgz` files are converted at the move; the order of the other projects.
- Tool behaviour is observed, never assumed: where a task depends on how git or pre-commit behaves with a submodule, the behaviour comes from `./artifacts/t1-git-behaviour.md`, and a task whose design rests on a behaviour that file does not record halts and reports it.
- Every change keeps working where `.dev` is still a plain folder, because the installed files reach other projects.
- `.dev/tasks/` is always staged (`git add .dev/tasks`) until Task 9 changes the rule.
- Outward actions (creating a repository, any push other than the worker's own feature branch, a merge, an install, running `orca worktree create`) are done by the coordinator or a person, never by the executor of a task.
- A governed worker's push is refused when it weakens the ignore rules (`src/superclaude/hooks/scripts/launch-level-pre-push.sh:292`); a task that changes `.gitignore` says so in its result.
- Edits under `src/superclaude/skills/`, `commands/`, `agents/`, `hooks/` are followed by `make sync-dev` and `make verify-sync`; the `.claude/` copies are never staged.
- While building, run only the affected test files. The full test run is done by the hosted checks on the pull request unless the coordinator says otherwise.
- Suggested pull requests, each mergeable on its own: Tasks 1 to 6 (checks and tools made safe), Task 7 with Task 8 and Task 9 (worktree test, tests, rule), Task 10 (the move), Task 11 (other projects).

## Phase 1: Observe submodule behaviour in throwaway repositories

## Task 1: Observe how git and pre-commit behave with a submodule, in throwaway repositories

Stop and ask: the owner's go for creating submodules inside throwaway repositories in a temporary directory (this task and the test fixtures of Tasks 2 to 5 and of the dev-archive task; nothing in this repository changes and nothing is pushed) must also be recorded, because the hard limits name adding a submodule.

Create `scripts/dev_submodule_probe.py` and `tests/unit/test_dev_submodule_probe.py`. In a temporary directory the script builds a parent repository and a local bare repository mounted in it as a submodule at `.dev`, adds a second worktree of the parent with `git worktree add`, runs each case below, prints the command, exit code and output of each, and removes the directory on exit. Cases: whether a new worktree has the submodule fetched; what `git status --porcelain` and `git status --porcelain --ignored` print for plain files written into the unfetched `.dev` folder; whether `git worktree remove` without force succeeds on a worktree whose submodule is unfetched, and on one whose submodule is fetched; what `git check-ignore` returns for a path inside the fetched and the unfetched submodule; whether `git submodule update --init .dev` succeeds when `.dev` already holds plain files; what `git show HEAD:.dev/<file>` returns in the parent; and what a merge reports when one branch changed a tracked file under `.dev/` and the other replaced `.dev` with a submodule. (M5) Further cases: the candidate git commands that remove only one worktree's fetched `.dev` checkout, each followed by an unforced `git worktree remove`, with the shared configuration listed before and after; and what `git clean` does with files saved inside a submodule. `orca worktree rm` on a worktree with a fetched submodule is run by the coordinator or a person on a throwaway repository, never by the executor, and its output is added to the same file; the executor halts until it is there. The coordinator or person also runs it on a worktree whose `.dev` checkout was first removed with a candidate command that worked (R1:F3). (M8) One more case: what a checkout with modified or staged tracked `.dev` files does when it takes the commit that replaces `.dev` with a submodule. Further cases that later tasks rest on: what `git -C .dev rev-parse --show-toplevel` returns when `.dev` is fetched and when it is not (in an unfetched folder git may find the main repository, so later tasks detect "fetched" by comparing that top folder); what `git ls-files`, `git log`, `git grep` and `git add -- .dev/tasks` do from the main repository for paths inside `.dev`, and what each does run inside `.dev`; staging exact paths in the `.dev` index without staging the pointer; `git status` for a `.dev` at another commit than recorded (everything pushed), for a moved pointer and for untracked files inside a fetched `.dev`; `git check-ignore` run from the main repository on a path inside `.dev`; reading from inside `.dev` the commit this repository records at a merge base; and, for removal, `git submodule deinit` followed, if unforced removal is still refused, by removing only that worktree's own `modules/.dev` git folder, (F2) then its parent `modules` folder only if that is empty, then an unforced `git worktree remove`. Save the output as `./artifacts/t1-git-behaviour.md` with one line per case stating the observed behaviour. The large-file hook's behaviour was observed in part 01 and is quoted here from `.dev/tasks/done/TASK-WF-part01Regen-20261226-235026/artifacts/t4-hook-run.md`.

Acceptance criteria:
- `./artifacts/t1-git-behaviour.md` states the observed result of every case with its command, exit code and output, and names the git version.
- `uv run pytest tests/unit/test_dev_submodule_probe.py -v` passes; the test runs the script and checks that every case printed a result and that the temporary directory is gone.
- `git status --short` of this repository shows no change outside the new script, its test and this package's `./artifacts/`; `.gitmodules` is unchanged.
- `./artifacts/owner-answers.md` holds the go for throwaway submodules, quoted, with its date.
- Start state: none, reads no runtime id at start: scripts/dev_submodule_probe.py:1

## Phase 2: Make every check and tool safe for a .dev submodule

## Task 2: Worktree removal: no unsaved .dev work is lost, and a worktree with .dev can still be removed

Depends on: Task 1

In `scripts/worktree_cleanup.py`, add one read of the `.dev` state of a worktree, used by the rules, the save step and the removal step, with these values: not a submodule (today's behaviour, unchanged); declared as a submodule but not fetched and empty; declared but not fetched and holding files; fetched and clean (M2: no unsaved work as defined below); fetched with unsaved work; unreadable; and fetched with everything pushed but at another commit than this repository records (the normal end state of a worker that saved records, which `git status` reports as a changed `.dev` entry). Unsaved work means any of: uncommitted or untracked files, ignored files, (M2) commits reachable from any local ref, the current commit (also when detached), the reflog or a stash but from no remote ref (not only under `decide/shadow/`; the git bundle below uses this same definition), or unpushed Decide results under `.dev/decide/shadow/` (`SHADOW_DIR`, line 444; `read_shadow_state`, line 2620, is changed to read from inside the `.dev` repository so an empty listing from the main repository can no longer pass the rule; there the `.dev` repository's default branch takes the place of the development branch (R2:M11)).

For that last state, and for "fetched and clean", the `.dev` entry is taken out of `changed_tracked` (`classify_status`, filled near line 1489 and judged by the rule near line 2530) and out of the patch-saving path, so the `.dev` rules alone judge it. The script refuses any command shape it does not list (the allowlist near lines 330-466, the bundle shape near line 429): add exactly the shapes this task needs, limited to the `.dev` folder, with a refusal test for each. The bundle covers every local ref, the detached head, the reflog and the stashes, not only `HEAD --not --remotes`. If `./artifacts/t1-git-behaviour.md` shows that no git command makes unforced removal work, the script may delete only that worktree's own `modules/.dev` git folder and then (F2) its parent `modules` folder if that is empty, and only after the bundle was verified or when the state read shows nothing to save; the same applies on the `orca worktree rm` path (near line 5522). Rules: "holding files", "unsaved work" and "unreadable" each keep the worktree with a reason that names `.dev`, unless the save step has saved those files. The save step (built from the status call at line 1754; the archive step is `archive_worktree`, line 4570) includes the plain files of an unfetched `.dev` and the changed, untracked and ignored files of a fetched one, and for unpushed commits a git bundle of the `.dev` checkout; if any of that cannot be saved, the worktree is kept. The nested-checkout rule (the walk at line 1680, the field at line 1650 and the rule at lines 2563-2564) no longer counts the `.dev` submodule as "another checkout" when its state is "fetched and clean", (F1) when everything is pushed but at another commit than recorded, or when its unsaved work was saved; every other nested checkout is treated as today. For removal (the `git worktree remove` call at line 5529, which never forces), use what `./artifacts/t1-git-behaviour.md` observed: if unforced removal of a worktree with a fetched or declared submodule is refused, the script first removes the `.dev` checkout from the worktree with the git command that file shows to work, only after the state above allows removal, and never passes a force flag to the removal itself. The listing output of the script prints the `.dev` state of every worktree, whatever its decision, so the state is visible even when another rule keeps the worktree.

Add fixtures (local bare repositories in `tmp_path`, no network) and one test per state to `tests/worktree_cleanup/test_shadow_rule.py`, `tests/worktree_cleanup/test_archive.py`, `tests/worktree_cleanup/test_rules.py` and `tests/worktree_cleanup/test_removal.py`, using the fact-injection helper the rule tests already use (`with_facts`, `tests/worktree_cleanup/test_rules.py:46`) so the origin and pull request conditions do not hide the `.dev` rules. Update `scripts/worktree_cleanup_PROVENANCE.md` if it records the script's behaviour.

Acceptance criteria:
- For each of the states "holding files", "fetched with unsaved work" (one test per kind: untracked file, ignored file, unpushed commit outside `decide/shadow/`, (M2) a commit only on another local branch, only on a detached checkout, only in the reflog and only in a stash, unpushed Decide result) and "unreadable", the decision keeps the worktree with a reason naming `.dev`, or the backup contains the files or the bundle; each new test fails on the code before this change.
- A worktree whose `.dev` is pushed but at another commit than recorded is not kept for a changed file, and is removed without a force flag (test).
- With `.dev` fetched and clean, the worktree is no longer kept as "holds another checkout", and the removal test shows the worktree removed without a force flag; a nested checkout other than `.dev` is still kept.
- The listing output shows the `.dev` state for a worktree that is kept for another reason (test with an origin that is not ours).
- Start state: none, launch path unchanged: scripts/worktree_cleanup.py:4570
- With `.dev` as a plain folder, every existing test in `tests/worktree_cleanup/` still passes; `uv run pytest tests/worktree_cleanup -v` passes.
- Every git behaviour the design uses is quoted from `./artifacts/t1-git-behaviour.md` in the task result.

## Task 3: Plan gate: count and read task packages inside a .dev submodule

Depends on: Task 2

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, make `_gate_touched` (line 1901, called by `gate` at line 2272) also read changed, committed and untracked paths from inside `.dev` when it is a submodule and map them back to `.dev/tasks/(to-do|done)/<package>/` so `TOUCHED_RE` (line 1841) matches them. Make the committed-copy read `_head_package` (line 1949, called at line 2276) read the committed package from inside the `.dev` repository when `.dev` is a submodule, so that a committed package that failed review and was then deleted or replaced without committing is still refused (the case `gate` handles for a plain folder after line 2276). (M6) Inside `.dev`, `_gate_touched` compares against the `.dev` commit that this repository records at the merge base with the base branch, not against the `.dev` checkout's own latest commit; `_head_package` still reads that latest commit (R1:F1). When that merge base holds `.dev` as a plain folder, `_gate_touched` compares each file's content with what the merge base holds at that path (R1:F2). When `.dev` is declared as a submodule but not fetched, the gate treats plain files under `.dev/tasks/` as it treats untracked packages today. There is no plugin copy of this script in the repository today. Run `make sync-dev` and `make verify-sync`, and add submodule cases to `tests/skills/test_plan_gate.py`.

Covers: REQ-1442016

Acceptance criteria:
- With `.dev` as a submodule, the gate refuses an untracked to-do plan package inside it the same way it refuses one in a plain `.dev` folder; the new test fails on the code before this change.
- With `.dev` as a submodule, a package committed in the `.dev` repository after the recorded merge-base commit (R1:F1) with a failed review and then deleted from disk without committing is refused; the new test fails on the code before this change.
- With `.dev` declared but not fetched, an untracked to-do plan package written as plain files is refused.
- (M6) A failed package committed in `.dev` after that recorded commit and still on disk is refused.
- (R1:F2) With a merge base that holds `.dev` as a plain folder, a failed package changed in `.dev` is refused and an unchanged one is not counted.
- With `.dev` as a plain folder the existing cases of `tests/skills/test_plan_gate.py` pass unchanged.
- `make verify-sync` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2265

## Task 4: Evidence guard: a check that runs inside the .dev repository

Depends on: Task 2

The required Evidence guard skips submodule entries (`src/superclaude/cli/evidence/cli.py:454`), so bulky output committed in the `.dev` repository would go unchecked. Keep that skip, and make the guard usable from the root of a repository whose content is what `.dev/` holds today: add an option to `src/superclaude/cli/evidence/cli.py` that treats the repository root as `.dev/` when classifying paths, with tests in `tests/evidence/`. The guard loads its rules file from an installed copy, a project `.claude/` copy or a source checkout (lines 74-90) and stops with `E-EVIDENCE-POLICY-MISSING` when none exists, which is the state of a fresh automated run in the `.dev` repository. Write the workflow file and ignore rules the new `.dev` repository will need as templates under `docs/developer-guide/dev-repository/` (they are copied into that repository in Task 10, not created anywhere else now); the ignore rules keep every rule of this repository's `.gitignore` that applies under `.dev/` (among them the secret patterns around line 166, raw evidence, sweep reports and the `pr-monitor/` run logs), and do not ignore the archives in `tasks/done-archive/` (R2:M15). (F3) Only a rule that starts with `.dev/` or `!.dev/` today is rewritten, with `/` in place of `.dev/` (`/evidence/`, `/sweeps/`, `/run-contracts/`, `/pr-monitor/`), so a folder of the same name deeper down is not ignored; every other rule, such as `secrets/` and `private/`, is copied unchanged. The templates also hold a small pre-commit configuration with the secret and private-key hooks this repository runs on `.dev` files today (`.pre-commit-config.yaml:41-80`); the workflow template contains the step that makes the rules file available before the guard runs, using one of the three places the loader reads.

Acceptance criteria:
- Run with the new option in a fixture repository whose root mirrors `.dev/`, the guard refuses a generated file over the limits of `vcs_evidence.py` (1,000 lines, 200,000 bytes) and accepts a planning document; the test fails without the option.
- A test runs the guard in a fixture that holds only what the template workflow provides (no installed copy and no project copy beyond what the template's own step supplies) and the guard does not stop with `E-EVIDENCE-POLICY-MISSING`; the same fixture without that step does stop with it.
- Without the option, every existing test under `tests/evidence/` passes unchanged.
- (R2:M15) A test applies the template rules with `git check-ignore` in a fixture: `.env` and files under `evidence/`, `sweeps/`, `run-contracts/` and `pr-monitor/` are ignored, while `tasks/done-archive/<period>.zip` and `tasks/<package>/logs/run.log` are not.
- `tasks/<package>/artifacts/evidence/x.md` and `launch-level-observations/evidence/x.json` are not ignored by the template rules, (F3) `issues/1/secrets/x` and `issues/1/private/x` are ignored, and the template hook configuration refuses a staged fake key in the fixture.
- The template workflow and ignore rules exist under `docs/developer-guide/dev-repository/` and name the command with the new option.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:444

## Task 5: Sweep: report unsaved work inside .dev without running submodule settings

Depends on: Task 2

The sweep's status call ignores all submodules on purpose (`src/superclaude/cli/sweep/probes.py:109-119`; a submodule's own settings could start a program, issue 547). Keep `--ignore-submodules=all` on that call. Add one separate read for `.dev` that reports only whether `.dev` holds unsaved files, covering both a fetched submodule and an unfetched `.dev` folder that holds plain files. The existing filter inspections block only on a filter that a tracked file selects and never look for a file-system monitor setting (`_filter_drivers` at `probes.py:1811`, `_filter_blocks_status` at `probes.py:1859`), so this task adds a new inspection that runs before the read and starts no program: it reads the `.dev` checkout's configuration files as text (`git config --file <path> --list`, which runs no filter and no monitor) and reports the worktree as unknown, never as clean, when any `core.fsmonitor` value other than false or any `filter.` key is set there, whether or not a tracked file selects it, or when a configuration file cannot be read, (M7) or when any `include.` or `includeif.` key is present (`--file` does not follow included files). Only when the inspection passes does the read run, with the guarded prefix `git --no-optional-locks -C <path> -c core.fsmonitor=false`, (M7) and it also carries `--ignore-submodules=all`, so a submodule nested inside `.dev` is not entered. Add tests under `tests/sweep/` and update the `shortcut:` comment inside `_filter_blocks_status` that names this upgrade.

Acceptance criteria:
- A worktree whose `.dev` submodule holds an untracked file, and one whose unfetched `.dev` folder holds a plain file, are no longer reported clean; the new tests fail on the code before this change.
- A `.dev` submodule whose own configuration names a filter program that no tracked file selects, and one that names a monitor program, are each reported as unknown and the program is not run (each test uses a marker file the program would create).
- (M7) A filter program named only in an included file is reported as unknown and not run; and the new read carries `--ignore-submodules=all`, shown by a test where a submodule nested inside `.dev` names a program that is not run.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:112
- The entry at index 0 of `ALLOWED_GIT` still carries `--ignore-submodules=all`, and every existing test under `tests/sweep/` passes.

## Task 6: Make `superclaude dev-archive` work when `.dev` is a submodule

Depends on: Task 1

Part 01 added `superclaude dev-archive` (`src/superclaude/cli/dev_archive/`). It runs every git command from the main repository with paths under `.dev/`: `core.git` (`core.py:128`), the age date from the commit that added a file (`core.py:166`), the tracked and changed checks before packing (`core.py:460-504`), the recorded `HEAD` in the list file (`core.py:622`), exact staging (`core.py:837-868`), and in the clean-up the tracked list and the `HEAD` blobs (`clean.py:488-490`). With a submodule the main repository sees only one entry for `.dev`, so these answer wrongly or fail. The clean-up also reads git in `clean.py` at lines 236 (frozen records), 294, 302-317, 426-434 (the three `git grep` searches for records that name a log), 471-485 and 533. `git grep` from the main repository does not look inside a submodule, so the search for records must cover both repositories, each in its working tree and on its own shared branch, with `.dev/` put back in front of names found inside the submodule. `_root()` (`cli.py:31-40`) takes the nearest repository, which is `.dev` itself for someone standing inside it: step up to the main repository in that case. Add one place in `core.py` that tells which git repository a path under `.dev/` belongs to, run each of those reads and the staging there with paths relative to it, and keep the paths printed, listed and archived as `.dev/...` (the archives that exist store those names). Dates of items carried into the new repository count from that import, which only delays packing and clean-up; say so in `docs/developer-guide/dev-archive.md`. The clean-up's shared ref is then the `.dev` repository's default branch, and "gives the file back" commands in the usage page name the `.dev` repository. When `.dev` is declared but not fetched, every subcommand refuses with the command that fetches it and writes nothing. Add submodule cases to `tests/dev_archive/` with a local bare repository in `tmp_path`.

Acceptance criteria:
- With `.dev` as a submodule, `plan`, `pack --write --remove-originals --stage`, `list`, `read`, `search`, `restore --write` and `clean` with its real run work on a fixture and give the same results as with a plain folder, apart from the dates noted above; the new tests for `plan`, `pack`, `clean`, the staging and the unfetched refusal fail on the code before this change (`list`, `read`, `search` and `restore` read plain files and only need to pass).
- Staged paths land in the `.dev` repository's index, and nothing is staged in the main repository.
- The commit recorded in a list file is the `.dev` repository's, and a listed item changed since the dry run is left alone (no new refusal is added).
- A log named only by a file in `.dev`, only by a file under `docs/`, and only by a record on each repository's shared branch is kept by the real clean-up run (one test each).
- A run started inside `.dev` acts on the main repository's `.dev` (test).
- An unfetched `.dev` makes every subcommand refuse and write nothing (test).
- With `.dev` as a plain folder every existing test under `tests/dev_archive/` passes unchanged, and the symbolic link refusals added in the first pull request still hold.
- `docs/developer-guide/dev-archive.md` says how the command behaves with a submodule.
- Start state: none, reads no runtime id at start: src/superclaude/cli/dev_archive/cli.py:24

## Phase 3: Test a submodule with Orca worktrees on a scratch copy

## Task 7: Test a .dev submodule with Orca worktrees on a scratch copy

Depends on: Task 3, Task 4, Task 5, Task 6

Stop and ask: the owner's go for this exact step (it adds a submodule, in a scratch copy only) must be recorded in `./artifacts/owner-answers.md`; and the coordinator or a person, not the executor, runs `orca worktree create` and the worktree save and removal commands, because a worker may not create worktrees. The executor prepares the scratch copy and the checklist, halts, and resumes when the coordinator's results are in `./artifacts/t7-coordinator-run.md`.

Prepare a scratch clone of this repository outside every project worktree, with a local bare repository standing in for the `.dev` repository and mounted at `.dev` as a submodule; nothing is pushed and no GitHub repository is created. A local scratch clone has an origin that is not ours, so the cleanup script keeps it as "not our repo" (`scripts/worktree_cleanup.py:2430`): the scratch run therefore cannot show a real removal, and this task does not claim it does. What it shows is the `.dev` state the script reports (the listing output of Task 2) and what the other checks see. Write the checklist `./artifacts/t7-checklist.md`, with three worktrees of the scratch copy made with `orca worktree create`: one left as created; one where a plain file is written into `.dev` without fetching it; one where `.dev` is fetched and then holds an untracked file, an ignored file and an unpushed commit. For each: record whether `.dev` is present and at which commit; run the cleanup script's listing and record the `.dev` state it prints; run `/sc:worktrees archive` and `retire` and record what they print; run the plan gate, the Evidence guard and the sweep against it. Run `superclaude dev-archive plan`, `clean` (dry run) and, on a fixture item inside the scratch `.dev`, `pack --write --remove-originals --stage` and `restore --write`, and record each result. Also run, in the scratch copy with the submodule mounted, the test files Task 8 will list (at least `tests/unit/test_shadow_results_rules.py`, `tests/test_precommit_evidence_exclusions.py` and `tests/dev_archive/test_ignore_rules.py`) and record each result. Record the disk size of `.dev` plus its git data for each worktree that fetched it, so the layout answer is given with the cost in view. Write the results as `docs/developer-guide/dev-submodule-worktree-test.md`. The report states each command's result. The removal path itself is proven by the fixture tests of Task 2, which the report cites by test name.

Stop and ask after the results: the layout answer (keep the submodule, or another layout) is asked again with the report attached, and must be recorded with a date after the report's date before any task of Phase 4 starts. The answer recorded on 2026-12-25 was given before the test and is not enough. The executor asks; the coordinator relays the answer; the executor records it with the answering person's or tool's words quoted.

Covers: REQ-1442018

Acceptance criteria:
- `docs/developer-guide/dev-submodule-worktree-test.md` reports, from an observed run, whether `.dev` is present in a worktree made with `orca worktree create` and what `/sc:worktrees archive` and `retire` print for it, with the commands and their output, and says plainly that a real removal was not exercised on the scratch copy and why.
- The test passes only if all of these hold in the observed run: the listing shows the state "holding files" for the second worktree and "unsaved work" for the third, and a state that is neither for the first; the plan gate, the Evidence guard and the sweep each saw the content inside `.dev` (stated per check). If any one does not hold, the test counts as failed and the result goes back to the owner before any task of Phase 4 starts.
- The report lists the result of each test file run with the submodule mounted; a failing test is named with its output.
- The scratch copy and its bare repository are outside this repository and are listed in the report with their paths; `.gitmodules` of this repository is unchanged.
- `./artifacts/owner-answers.md` holds the go for the scratch submodule and, dated after the report, the layout answer.

## Phase 4: Move this repository's .dev into its own repository

## Task 8: Tests that read or probe .dev pass with the submodule and skip clearly without it

Depends on: Task 7

Stop and ask: the layout answer recorded after the report of Task 7 must be "keep the submodule" in `./artifacts/owner-answers.md`; for any other layout, halt and report that Phases 4 and 5 need a new plan.

In `tests/test_precommit_evidence_exclusions.py`, replace the bare `assert (ROOT / path).is_file()` at line 62 with a check that skips with a clear message when `.dev` is absent or empty and still fails when `.dev` is present but the file is missing. Search `tests/` for three kinds of test and list each one found in `./artifacts/t8-dev-readers.md` with its kind: tests that require files under `.dev/` to exist; tests that run a git command on a path under `.dev/` (for example `git check-ignore`, `git ls-files`, `git status`, `git show`); and tests that read ignore rules or tracked-file lists for `.dev/`. `tests/unit/test_shadow_results_rules.py` (lines 11-16 run `git check-ignore` on a path under `.dev/` and expect exit code 1) is of the second kind and is changed according to the behaviour recorded in `./artifacts/t1-git-behaviour.md` and its result in the scratch copy (Task 7): the rule it protects (Decide results are not ignored) is then checked against the ignore rules that apply where those files live after the move. Give the first kind the same skip treatment through one shared helper in `tests/conftest.py`. Also search product code (`src/superclaude/`, `scripts/`) for git queries and writes on `.dev/` paths that Tasks 2 to 5 and the dev-archive task do not cover, list each in `./artifacts/t8-dev-readers.md`, and fix, with a test, each one that a submodule would make wrong (R2:M12). Known from the review of this plan: `superclaude evidence capture` refuses unless `git check-ignore` answers 0 for its `.dev/evidence/` path (`src/superclaude/cli/evidence/spool.py:279-285`), which would stop every capture; `tests/dev_archive/test_ignore_rules.py:61` accepts only exit 0 or 1 from the same question. Also known: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:438-445` would report nothing tracked, and its copy step (`copy_issue_dir`, line 463) must not write into an unfetched `.dev` (it fetches `.dev` first, or copies nothing and says so).

Covers: REQ-1442015

Acceptance criteria:
- With `.dev` present as today, `uv run pytest tests/test_precommit_evidence_exclusions.py tests/unit/test_shadow_results_rules.py -v` passes.
- In the scratch copy of Task 7 with the submodule mounted, every test file listed in `./artifacts/t8-dev-readers.md` passes; and with the submodule not fetched, each passes or skips with a message that names the command that fetches `.dev`. Both runs are recorded in `./artifacts/t8-scratch-runs.md` with their output.
- `./artifacts/t8-dev-readers.md` lists every test file of the three kinds, its kind and what was done to it.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:463
- (R2:M12) That file also lists each such product code site and what was done; a test shows the issue launcher sees files tracked inside `.dev` and writes nothing into an unfetched `.dev`.

## Task 9: Reword the "always staged" rule for a submodule

Depends on: Task 8

Stop and ask: the staging rule answer must be recorded in `./artifacts/owner-answers.md`. The recommendation (records are staged inside the `.dev` repository, the coordinator moves the pointer, the rule text otherwise stays) also asks for one more sentence in the rule: `.dev` records are committed and pushed in the `.dev` repository before a worktree is removed. Task 2 makes the cleanup script keep a worktree whose `.dev` holds unpushed commits or unsaved files, which is the check behind that sentence. The same answer names the `.dev` branch workers commit to and who pushes it (recommended: a `.dev` branch named like the worker's own feature branch, pushed by the worker and merged into the default branch by the coordinator), and the reworded rule states it (R2:M11).

Replace the rule in `CLAUDE.md` (the section at line 35) and in `src/superclaude/core/CLAUDE.md` (line 37, which also covers `.dev/decide/shadow/`) with the wording the owner chose, and update the installed primitives (commands, skills and rule files copied to each user's machine) that repeat the rule today: `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, `src/superclaude/skills/sc-implement-protocol/SKILL.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`, `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md` and `src/superclaude/core/WORKER-CONTRACT.md` (line 46). Change also the fixed staging step `git add -- .dev/tasks` in `src/superclaude/skills/sc-git-protocol/refs/commit.md` (lines 14, 46, 59) and `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md` (line 137), pinned at `tests/skills/test_worker_contract.py` lines 3907 and 4538-4548. Search `src/superclaude/` and `plugins/superclaude/` again for the rule in other words (for example `git add .dev/tasks` and `git add -- .dev/tasks`) and list every site in `./artifacts/t9-rule-sites.md`, each marked changed or unchanged by the chosen wording. The tests that pin the rule are, by name: `tests/core/test_project_claude_md_absolute_rules.py`, `tests/skills/test_implement_unattended.py` (lines 547-557), `tests/skills/test_worker_contract.py` (lines 3867-3883, 4368, 4445 and 4477) and `tests/unit/test_shadow_results_rules.py` (lines 19-24, which require the words "always staged" and `.dev/tasks/` in `src/superclaude/core/CLAUDE.md`). Three more files contain the phrase and are read before deciding whether they pin it: `tests/evidence/test_gitignore_evidence.py`, `tests/release_prep/test_propose.py` and `tests/vcs/test_stage_plan_bulky_evidence.py`; the fixture `tests/cli/reflect/fixtures/panel_lint_legacy/adversarial/merged-verdict.yaml` is left alone. Search `tests/` once more, ignoring letter case, for "always staged" and for each sentence that changes, add any further file to the list, and update every pinning test to the chosen wording. If the chosen wording keeps a pinned sentence, its test stays as it is and the list says so. Run `make sync-dev` and `make verify-sync`. The wording installed for other projects (`src/superclaude/`, `plugins/superclaude/`) stays true where `.dev` is still a plain folder (R2:M14).

Covers: REQ-1442017

Acceptance criteria:
- Both rule files carry the owner's chosen wording, quoted in `./artifacts/owner-answers.md`, and every site in `./artifacts/t9-rule-sites.md` agrees with it: a site the wording changes carries the new text, and a site it keeps is marked unchanged. Each installed site is also marked as reading true for a plain `.dev` folder and for a submodule (R2:M14).
- `./artifacts/t9-rule-sites.md` lists every test file that pins the rule, what it pins and whether it was changed.
- `uv run pytest tests/core/test_project_claude_md_absolute_rules.py tests/skills/test_implement_unattended.py tests/skills/test_worker_contract.py tests/unit/test_shadow_results_rules.py -v` passes, together with any further pinning test file the list names.
- `make verify-sync` passes.
- Start state: none, launch path unchanged: CLAUDE.md:35

## Task 10: Create the .dev repository and mount it as a submodule

Depends on: Task 9

Stop and ask: the repository is to be created in the IronbellyOrg organisation and private (Decide result quoted in `./source.md`; if the owner names another account, that wins). This repository is public today, so its `.dev` content is already public and the old history stays so. The owner's own go for each of three steps (create the GitHub repository; remove `.dev` content from this repository's tracking; add the submodule), must be recorded in `./artifacts/owner-answers.md`. The coordinator or the owner creates the repository and makes every push; the executor prepares the content and the commands and halts for each step.

Before anything is prepared, write `./artifacts/t10-preflight.md`. It lists, for the main checkout and for every worktree the coordinator names from `orca worktree list` (the coordinator runs that command and the listing in each checkout; the executor does not enter other worktrees), the untracked, ignored, (M8) modified and staged files under `.dev/` (for example the files behind `.gitignore:90` and `246-275`), and it lists every open branch and pull request that has commits touching `.dev/` which are not yet on the development branch. The move does not go ahead while either list holds an entry with no recorded handling. Handling for local files: each checkout's untracked, ignored, (M8) modified and staged `.dev` files (the staged and the on-disk version when they differ) are saved to a dated archive outside the repository, the archive is read back, and its path is recorded, before that checkout fetches the submodule; no such file is deleted by this task. If fetching `.dev` is then refused because the folder is not empty (Task 1 observes this), the saved local files are moved aside outside the repository, `.dev` is fetched, and they are put back without overwriting a fetched file; one that would overwrite stays aside and is listed (R2:M16). Handling for open branches: each one is merged before the move, or its `.dev` changes are copied into the `.dev` repository content and recorded, as the coordinator decides per branch; the procedure a branch created before the move follows afterwards is written from the merge behaviour observed in `./artifacts/t1-git-behaviour.md`.

Prepare the `.dev` repository content from the current `.dev/` tree without its history (the owner said the old history need not move), with the ignore rules and Evidence guard workflow templates from Task 4. Apart from the archives converted below, every file this repository tracks under `.dev/` goes into that content with `git add -f`, so no copied ignore rule drops one (FR:F1). If the owner gave his go for it (the format research of part 01 answered yes), convert the seven existing `.tgz` archives to the new format in that content, reading each new archive back against the old one member by member before the old file is left out; in the same step rewrite every row of `.dev/tasks/done-archive/INDEX.tsv` to the new archive name and update the restore instructions in `.dev/tasks/done-archive/README.md` to the `superclaude dev-archive` commands. A converted archive takes the next unused part number of its week (five of the seven weeks already have a `.zip` of that name from part 01), a name that exists is refused, and each file stays under the packer's size limit (`core.py:27`). Without that go the seven files, the index and the instructions stay as they are. Before the first content push, the coordinator reads back the new repository's name, owner and visibility; record them in `./artifacts/t10-preflight.md` and halt unless it is the authorized repository and private. After the coordinator has created the repository and pushed that content, compare the paths and content ids that `git ls-files -s .dev` lists on the current development branch with the pushed content, record the result in `./artifacts/t10-preflight.md`, and halt on any difference that no recorded conversion explains (R2:M10). The weekly `.zip` parts and indexes that part 01 wrote are carried over unchanged and `superclaude dev-archive list` must read them there. Then stop tracking `.dev/` in this repository (history is not rewritten), add the entry to `.gitmodules` at path `.dev`, and write `docs/developer-guide/dev-repository.md`: the one command that fetches `.dev` after a clone, what works without it, how records are staged under the new rule, and what a worker must do when its worktree's `.dev` is not fetched. Record `make test` results with and without `.dev` fetched in `./artifacts/t10-make-test.md`.

Covers: REQ-1442013, REQ-1442014

Acceptance criteria:
- `./artifacts/t10-preflight.md` exists before the first of the three steps, and every entry in both of its lists has a recorded handling; for each checkout the saved archive's path is given and its read-back result is stated.
- (R2:M10) The comparison of tracked and pushed files is recorded before tracking stops and has no unexplained difference.
- `./artifacts/t10-preflight.md` shows, dated before the first content push, that the new repository is private and is the authorized one.
- Every `.zip` and `.index.tsv` that part 01 wrote has the same content id before and after the move.
- The pull request says that hosted checks cannot fetch the private repository without an added credential, so tests that need `.dev` are skipped there.
- `git submodule status` shows `.dev` with a commit, and `.gitmodules` lists it at path `.dev`.
- In a fresh clone, the documented command exits 0 and `.dev` is present; in a clone that does not fetch it, the build works and the tests that do not need `.dev` pass; `./artifacts/t10-make-test.md` states the `make test` result for both cases and names every failing test.
- This repository's history is unchanged before the removal commit (no rewritten commits), and the seven existing archives are present in the `.dev` repository in the form the existing archives answer chose; `superclaude dev-archive` finds every package the index lists in an archive file that exists, and the restore instructions name commands that exist.
- After the submodule is mounted, the coordinator repeats the worktree checks of Task 7 on this repository (create a worktree, record whether `.dev` is present and its state in the listing, archive and retire it), and the observed result is added to `docs/developer-guide/dev-submodule-worktree-test.md`.
- `./artifacts/owner-answers.md` holds a separate quoted go for each of the three steps.

## Phase 5: Repeatable migration for other projects

## Task 11: Write the migration script with a dry run, and its guide

Depends on: Task 10

Stop and ask: the order of the projects after this repository is the owner's decision and must be recorded in `./artifacts/owner-answers.md` before the guide names any project; no other project's repository is read or changed by this task.

Create `scripts/dev_repo_migrate.py` from the steps Task 10 performed: by default a dry run that prints every step it would take for the repository it is run in (the preflight lists of local files and open branches, content to copy, tracking to stop, submodule entry to add, checks to install) and changes nothing; `--write` performs only the local steps and stops before any step that needs a repository to exist or a push, and refuses while the preflight lists hold an entry with no recorded handling. Add `tests/unit/test_dev_repo_migrate.py` with a fixture repository in `tmp_path`, and extend `docs/developer-guide/dev-repository.md` with the migration procedure and the owner's project order.

Covers: REQ-1442019

Acceptance criteria:
- Run without `--write` in a fixture repository, the script prints the steps and leaves the tree byte-identical (test compares a tree hash).
- With `--write` it performs the local steps on the fixture and stops with a message before the first outward step; with an untracked file under `.dev/` and no recorded handling it refuses and names the file.
- The guide documents the procedure and lists the projects in the order the owner gave, quoted from `./artifacts/owner-answers.md`.
- `uv run pytest tests/unit/test_dev_repo_migrate.py -v` passes.
- Start state: none, reads no runtime id at start: scripts/dev_repo_migrate.py:1
