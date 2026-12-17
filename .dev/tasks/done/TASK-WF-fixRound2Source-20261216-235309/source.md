# Source: fix round 2 of the planning skill strip (plan source)

Worktree /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2, branch clayphi/iteration-plan-build-i2, base commit 4cf7e6969. The skill is `src/superclaude/skills/sc-iteration-plan-protocol/`, the command `src/superclaude/commands/iteration-plan.md`, the user guide section `docs/user-guide/commands.md` (heading "/sc:iteration-plan - Plan the Next Iteration"), the design page `docs/designs/sc-iteration-plan.md`. The result file is `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md`; section 11 of it is this round.

The order: the second independent check failed the strip (2 Blocking, 5 Medium named by the brief, one more Medium for the review ref). Brief: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/strip-planning-fix-round3.md; the check: /home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-strip-planning-2.md (section 7). Make exactly the changes listed under "Changes" below (they are also section 11.1 of the result file, written before any edit), run fresh readers on the changed files, run the checks, commit, push (normal push, no force, no pull request), append the result to section 11 of the result file, then stop.

## Constraints

- The driver code (`scripts/`), `templates/`, every data file, the worker agent, the hooks and the driver tests under `tests/skills/iteration_plan/` do not change. The two stripped test files are not edited unless a change below makes one fail, and then only that line.
- No em dash and no en dash in anything written; plain English; no size number as a limit; no new file, section or rule beyond what is listed. Delete, do not add, on the design page.
- Edit `src/superclaude/` and then run `make sync-dev`; nothing under `.claude/` is staged. The `src/superclaude/` path is never written into an installed primitive.
- The eight names the ClickUp skill imports from `tests/skills/test_iteration_plan_protocol.py` stay importable: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`.
- The command's Boundaries bullets and the Will Do and Will Not Do bullets of `SKILL.md` stay equal (a test compares them).
- Never run a live GitHub or ClickUp write. The I-1 branch of pull request 1326 is not touched. No pull request is opened.
- Do not override or skip any review gate.

## Changes


Blocking:
- B-3, `docs/designs/sc-iteration-plan.md`, eight lines, each rewritten or cut so that it says only what the two stripped tests do now (nothing is added):
  - `:279` names `check_no_literals`, which no longer exists: say that a test in `tests/skills/test_iteration_plan_protocol.py` enforces the no-literal rule (`test_no_literal_of_the_deny_list_in_the_skill_folder`).
  - `:571` says the protocol test applies the coordinator's `check_templates_stub_first` and has a "three-header rule" UNVERIFIED sentence: say what the three template tests check (class A: first line `Status: incomplete`, a fill marker, no marker of another class; class P: no stray `@@` and every name filled by a script; class B: no Status line and every `{{NAME}}` filled by a script) and cut the UNVERIFIED sentence.
  - `:828` (R12) says "One ref per built wave" is checked: cut that clause; the test checks the `SKILL.md` file table against the folder both ways and that every ref named in the prose exists.
  - `:830` (R14) says the command test checks usage stops: cut "Usage stops" and "command test" (the command test checks the usage block, the Options table, the examples and the STOP rules section only); `test_config.py` stays for the wave 0 config refusals.
  - `:852` says "static checks with paired negatives (break one thing in a copy, the check must raise)": no test does that now; say static checks of the folder and the command.
  - `:854` says "every example is a built form": the command test checks that each example is a command line that uses only Usage flags.
  - `:855` is rewritten to the ten tests of the protocol test (frontmatter and headings; the nine result keys; the file table both ways; the error table against `data/error-codes.json` by code only; no source path, wide dash, Orca command, write verb, deny-listed name or literal; the three template classes; the worker agent file and its guard), without the function names `check_layout`, `check_file_table`, `check_error_codes`, `check_result_block`, `check_skill_md`, `check_templates_*`, without the layout check (the twelve refs and the absence of `refs/files.md` and `refs/errors.md`) and without the paired negatives.
  - `:1195` says the protocol test compares "files, codes, waves, keys": no test compares waves; cut "waves".
- B-4 (code: `state.install_hashes` and `check_install` hash the installed scripts, data, templates, the agent copy, the guard script and the team file, compare them at the start and the end of each worker wave and, on a difference, write `state["stopped"]`; every later verb refuses with `E-ITER-OVERWRITE-REFUSED` (`state.py:663-723`, `workers.py:256-263` and `500-509`); only an accepted `intake --run --amend` moves the team file's hash (`state.reset_config_baseline`); a run that is stopped, or closed by `status --final`, cannot be resumed or taken over (`state.hold` and `refuse_if_stopped`, `state.py:179-192` and `716-723`; `iterplan.py:393-399`)). One clause each:
  - `SKILL.md:124`, the `E-ITER-OVERWRITE-REFUSED` row: add "or the team file" to the scenario, and say in the behavior that a changed team file (not taken in with `intake --run --amend`) or installed file marks the run stopped for good.
  - the command's `--amend-config` cell: add that without it a team file edit found at the start or end of a worker wave stops the run for good.
  - the command's `--resume` cell: add that a stopped or closed run is not continued or taken over.
  - the user guide rows for `--resume` and `--amend-config`: the same two clauses.

Medium:
- M-10, the `waiting` sentence of `SKILL.md:43`, `refs/cards.md:7`, `refs/themes.md:6`, `refs/links.md:7`: call it again later when `why=changing`; when `why=deadline` the worker did not write and must be replaced (`state.quiet_status`, `state.py:747-762`; `iterplan.py:1089-1100`; the third label `reset` means the worker flipped the status itself and the quiet time restarts, so a later call is right).
- M-11, `SKILL.md:130-132` and `:140`, the four codes that nothing in this version raises (`E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED`, `E-ITER-KIND-NOT-APPROVED`): the behavior cell says "Not raised in this version" the way the data's `when` text does, so the cell no longer reads as a live rule.
- M-12, `refs/return-contract.md`: one sentence that every run that has not stopped ends `partial` in this version, because waves 8 and 12 are not built and each is listed in `escalations` (`closeout.py:250-256`, `outcome_of` at `:260`), and that the `next` text "install a later increment of the skill, then resume this run" (`closeout.py:60`) cannot be followed once `status --final` has closed the run.
- M-13, the command's Will Not bullet and the same bullet of `SKILL.md` (the Boundaries test needs them equal): add that two sessions that give no `--session` share one lock (`iterplan.py:240-242`: `--session`, else `ITERPLAN_SESSION`, else the word `session`).
- M-14, `refs/apply.md:3`: `ready-check` judges a story only when its `approved` row last ended `verified`; after a repeat of `apply --approved` that row reads `already-correct` and the story is left to a person (`apply.py:478-481`, `readycheck.py:350-357`), so run `ready-check` after the run that verified the rows.
- M-16, `refs/review.md:15`: at the cap with a strict row still open, only a new loop helps (`qa.py:120-140`: `check_cap` refuses whatever the rulings; the way on is a changed team file key or a change found by `live`).

Not in scope, not touched: M-15, the old driver hazards D-1 to D-5 (the coordinator reports them to Clay), the design page's old false statements (10.4 stays as it is), `refs/intake.md:12` (it already says `--amend` takes in a changed team file; the brief names no change there), the driver, the data files and the driver tests.


## Then (after the edits)

- Fresh readers: one per changed prose file, in parallel, with no edit notes (`SKILL.md`, the changed refs `cards.md`, `themes.md`, `links.md`, `return-contract.md`, `apply.md`, `review.md`, the command, the user guide section, the design page lines that changed). Fix what holds, at most 3 rounds, stop when a round has no Blocking item.
- Checks: `make sync-dev`, `make verify-sync`, `make lint-architecture`, `uv run ruff check` and `uv run ruff format --check` on the two test files, the skill's own tests, `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`, the command, user guide and design tests, and the import of the eight names.
- Commit (conventional message ending with the attribution line) and push `clayphi/iteration-plan-build-i2` normally. Then write the pushed hash into section 11 of the result file only after `git ls-remote origin clayphi/iteration-plan-build-i2` shows it.

## Revision 1

- Replaces package: TASK-WF-fixRound2Source-20261216-234211 (archived under .dev/tasks/archive/TASK-WF-fixRound2Source-20261216-234211/)
- Review report: .dev/reflect/pre-fixRound2Source-20261216234424/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-fixRound2Source-20261216-235026 (archived under .dev/tasks/archive/TASK-WF-fixRound2Source-20261216-235026/)
- Review report: .dev/reflect/pre-fixRound2Source-20261216234424/re1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
