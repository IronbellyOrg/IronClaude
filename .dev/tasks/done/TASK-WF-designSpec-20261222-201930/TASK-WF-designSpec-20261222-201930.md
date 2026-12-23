---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-201930
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Implementation plan: /sc:skill-creator, the command and protocol skill that creates new skills (issue 1572)

Source: ./source.md
Goal: Deliver the design as one change: the command `src/superclaude/commands/skill-creator.md`, its protocol skill folder `src/superclaude/skills/sc-skill-creator-protocol/` (three refs, six templates, one script), the shared check helper `tests/skills/skill_checks.py`, two test files, and the nine registration edits, so that every check the design lists passes on this checkout with no GitHub access, workers can start the same run within their existing grants, an interrupted run resumes safely from its files, and a need that no starter template covers is carried from intake to a functional test result.

## Constraints

- `./source.md` is the design spec and is the only source. A "section" or "Appendix" named in a task is a part of `./source.md`. Where the design gives exact text (strings, tables, template files, test names), the file holds that text, except for the base adaptations listed below. The background files `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (sections R3 and R4) and `.dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md` may be read for the refs of Phase 4; the spec wins where they differ. Neither file is edited or committed.
- Scope is the fifteen new files of section 1 and the nine existing files of section 9. No edit of the developer guide, of `src/superclaude/templates/documents/skill_template.md`, of `src/superclaude/core/CLAUDE.md`, of `UNATTENDED_EXPECT`, or of any worker permission. No plugin copy of the new skill. No `## Unattended mode` section. No flag `--resume`, `--depth`, `--unattended`, `--name`, `--output`, `--brainstorm` or `--implement`.
- Worker eligibility (REQ-41, owner ruling 14): workers may invoke the command. There is no new worker flag, mode, permission or creator-specific ban. Before each action the session applies the existing worker contract (`src/superclaude/core/WORKER-CONTRACT.md`) including the effect of a nested call; before an action the worker may not perform, the saved run files go to the authorized coordinator, which continues the same run without a new intake; if that is impossible the run stops at that step with `E-SKC-STEP-FAILED`. Invocation, nesting and a passing review grant no rights.
- Safe start and continuation (REQ-39, REQ-42, REQ-44, owner ruling 15): a new run needs a dedicated, clean checkout on a feature branch with no unrelated commits; the creator makes no worktree; exclusive use through completion or resume is a condition of invocation, not a detected lock; a resume uses the saved baseline and records, never a fresh clean-start test; uncertain ownership stops before anything is published; no text may claim that isolation detects concurrent edits.
- Starters are not ceilings (REQ-45, owner rulings 16 and 17): the six templates are substantive starting points. Only mandatory repository checks and owner instructions bind a generated skill. Every accepted addition that no starter covers carries one stable requirement reference, its originating need, rationale, component or output, expected behaviour and functional test through the handoffs, Workflow tasks and acceptance criteria, Workflow's Reflect comparison, Implement's evidence and the final functional verification. A reasoned "Added: none" is valid; no addition is invented; no new routine pause.
- Base adaptation 1, branch roles: branch names are not typed in installed text. `tests/identity/test_no_typed_names.py` fails on a branch name in backticks, after `origin/` or `refs/heads/`, or after `--base`, anywhere under `src/superclaude/{commands,skills,agents,core,hooks,templates}`. The development, staging and release branches are read from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model: function `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`). Wherever `./source.md` types a branch name in text that lands under those roots (the spec lines that name the three protected names, `origin/<name>` and `--base <name>`), write a role phrase or a placeholder instead: "a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate), `origin/<development-branch>` for the base, and `--base <development-branch>` in the pr-submit call, where the value is read from `roles.development`. `scripts/creator.sh` reads the roles itself, so `pr-lookup` and `gate` take no base argument. A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`. The spec positions that type a protected-branch or base name in text that lands under the installed roots are `./source.md` lines 157, 197, 217, 218, 227, 281, 293, 485, 491, 536, 567, 580, 757 and 1098; each is rewritten as above (the spec's own test text at lines 828, 835, 858 and 861 describes fixtures in a temporary repository and may keep literal names there, but the fixture repository still reads the roles from its copy of the roles file). Where a test of group G5 or G13 pins a spec string that this adaptation changes (the protected-branch phrase, the base value in the pr-submit call, the roles-file clause of the first error row), the test pins the adapted text, never the spec's literal branch names. Test files under `tests/` may name branches of their own temporary repository, and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.
- Base adaptation 2, current tooling: the design predates 165 commits. Linting and formatting go through `scripts/ruff.sh` (`scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`), not `uv run ruff`. `make lint` runs `lint-architecture` then `scripts/ruff.sh check .`. `make ci-check` (the CI test selection of issue 1420) joins the gate list. Anchors the design gives as line numbers (the routing table, section 3.13 of the guide, the user guide, the catalogue, the G02 step file, `_POST_REFRESH_ADDITIONS`, the write-verb classification, the Makefile) have moved: locate each by its content. The grounded drift table is in `./artifacts/codegraph-grounding.md`.
- Shipped text carries no pointers into other files by line: the design cites many `file:line` positions (for example of the pr-submit skill, the worker contract and the test files) as evidence for the design only. Do not copy a line number, a change code or a requirement id into `SKILL.md`, a ref, the command, a template or the script; name the file and the rule in words (the text rules table of section 7, row "No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file", and the repository's own cross-file pointer test).
- Mirror order: run `make sync-dev` before any check that compares the `src/superclaude` folders with their mirror copies (`make verify-sync`, the parity tests), because those copies are generated and not committed.
- Local only: no test, rehearsal or task makes a live branch, a push to GitHub, a pull request or an account change. Rehearsals use a local bare `origin`, a fake `gh` that records attempted writes, a fake `uv` and stand-in proof files. The first real creation run is not part of this plan.
- Repository rules for new text: only the five classified write-verb lines of section 9 (R10) may match `WRITE_VERB_RE` (the git and gh write verbs, for example `git add`, `git commit`, `git push`, `gh pr`, as defined in `tests/skills/test_worker_contract.py`), so where an exact design sentence in `SKILL.md`, a ref other than the four git lines of `refs/submit.md`, the command or a template names such a command (for example the commit command in a Will Do item), reword it to name the action (stage, commit, push, look up the pull request) without the command text; every `gh` line names its repository; the one pause line `DECISION NEEDED:` is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none (the only other holders are the sentence of `templates/scaffold/ref.md` and the comment of `templates/run/intake.md`, carried byte for byte from Appendix A.3 and A.5); no double-brace placeholder outside `templates/`; no `src/superclaude/` path that tells an agent to read another primitive; every installed skill path under the home `.claude` folder has its project-folder twin named on the same line (the dual-surface rule that `_home_only_skill_lines` checks). The mirror copies that `make sync-dev` writes are not part of the change.

## Phase 1: Shared structure checks

## Task 1: Create the shared check helper `tests/skills/skill_checks.py`

Serves: REQ-29, REQ-30, REQ-31, REQ-32, REQ-34 (design step 1).

Create `tests/skills/skill_checks.py` exactly as section 5 specifies: a plain module with no `test_` prefix; the imports table (`skill_activation_targets` and `_SKILL_ACTIVATION_RE` from `superclaude.cli.install_skills`, `_home_only_skill_lines` from `tests.skills.test_primitive_dual_surface_lookup`, `_GH_CMD` and `_repo_scoped` from `tests.skills.test_release_testing_baselines`, `yaml.safe_load`); the private readers `_text`, `_section`, `_files`, `_rows`, `_frontmatter`; and the ten checks `check_frontmatter`, `check_files_table`, `check_links`, `check_waves`, `check_refs`, `check_templates`, `check_codes`, `check_text_rules`, `check_pair`, `check_tests` with the signatures and the exact failure messages the section lists. `__all__` holds exactly the ten names in that order. The checks take arguments and never scan all existing skills. The checks follow the section's wording that they test obligations, not starter sizes, example names, punctuation or heading order, and that additional files and behaviour need coverage, not rejection. Before the first edit of the whole plan, record `git status --porcelain --untracked-files=all` (the working-tree baseline) in `./artifacts/t01-baseline-untracked.txt`; Task 21 compares the final state with it.

Acceptance criteria:
- `./artifacts/t01-baseline-untracked.txt` exists and was written before `tests/skills/skill_checks.py` was created.
- `tests/skills/skill_checks.py` exists, defines `__all__` with the ten check names in the order of section 5, and `uv run python -c "import tests.skills.skill_checks as m; assert len(m.__all__) == 10"` exits 0.
- The module source imports `skill_activation_targets`, `_SKILL_ACTIVATION_RE`, `_home_only_skill_lines`, `_GH_CMD` and `_repo_scoped` by name from the modules the section names, and copies none of their logic (a Grep for each name finds exactly one import line and no redefinition).
- Each failure message listed in section 5 (for example `SKILL.md: name is <found>, expected <name>`, `files table: <path> is listed but missing on disk`, `error table: <code> is used nowhere outside the table`, `<file>:<line>: a gh command that does not name its repository`) appears in the module with the placeholders filled from the case.
- `check_refs` fails only on an empty or whitespace-only reference; `check_waves` accepts a `none` Ref cell and a `carried` set of template paths; `check_text_rules` accepts `allow_placeholders_in` and `allow_source_paths`; `check_tests` takes `test_paths`.
- `scripts/ruff.sh check tests/skills/skill_checks.py` and `scripts/ruff.sh format --check tests/skills/skill_checks.py` both exit 0, and pytest does not collect the module (its name has no `test_` prefix).

## Phase 2: Starter and run templates

## Task 2: Create the four scaffold starter templates

Depends on: Task 1

Serves: REQ-17, REQ-27, REQ-28 (design step 2).

Create the folder `src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/` with the four files `command.md`, `skill-body.md`, `ref.md` and `test_skill.py`. Their content is the text of Appendix A.1, A.2, A.3 and A.4 of `./source.md`, byte for byte, with exactly two changes. First, the `## Will Not Do` list of `skill-body.md` gains one line before the closing fill line: a generated skill never types a branch name in its installed text and names the branch role instead, read from `.github/branch-roles.conf` (the line must itself type no branch name). Second, nothing else changes; the test starter keeps its ten shared checks and its planted-defect tests. `skill-body.md` is not named `SKILL.md` on purpose (section 1, row 9). Placeholders are only `{{x}}`, `{{X}}` and `{{fill: <hint>}}`. The scaffold templates are starting points: they carry no size limit and the design may keep, change, drop or add parts.

Acceptance criteria:
- The four files exist under `templates/scaffold/`; `command.md` and `skill-body.md` begin with a `---` frontmatter line; none of the four begins with `Status: incomplete`.
- A diff of each file against its appendix text shows no difference except the one added Will Not Do line in `skill-body.md`; that line names no branch and holds no placeholder form other than the three allowed.
- Every `{{` in the four files is `{{x}}`, `{{X}}` or `{{fill: ...}}` (a Grep for `{{` not followed by `x}}`, `X}}` or `fill:` finds nothing).
- `scripts/ruff.sh format --check src/superclaude/skills/sc-skill-creator-protocol/templates/scaffold/test_skill.py` and `scripts/ruff.sh check` on the same file exit 0, because `src/` is formatted by CI.
- `uv run pytest tests/identity/test_no_typed_names.py -q` passes with the four files present.

## Task 3: Create the two run templates `intake.md` and `design-input.md`

Depends on: Task 2

Serves: REQ-05, REQ-13, REQ-16, REQ-18, REQ-24, REQ-35, REQ-45 (design step 3).

Covers: REQ-1572001

Create `src/superclaude/skills/sc-skill-creator-protocol/templates/run/intake.md` and `design-input.md` from Appendix A.5 and A.6 of `./source.md`, byte for byte, with these changes. In `design-input.md`: the gates paragraph of `## What the spec must contain` uses the current tooling (`make sync-dev`; `make verify-sync`; `make lint`; `scripts/ruff.sh format --check src/ tests/`; `make ci-check`; the targeted pytest line of the paragraph; `make test`), and the `## Registration list` table gains one row "Branch names in installed text | always | name the role, read it from `.github/branch-roles.conf` | `tests/identity/test_no_typed_names.py`". Both files keep `Status: incomplete` as the first line, the complete `## Starter template` section (identical in both files), the fifteen spec topics, the six issue topics line (layout, command and skill pairing, activation, references, tests, install sync) and the extension chain paragraph with the morning briefing example (a worked example for the Added requirement, labelled as an example only).

Acceptance criteria:
- Both files exist under `templates/run/`, begin with the exact line `Status: incomplete`, and end with their stub-first comment.
- The `## Starter template` sections of the two files are identical (a diff of the two sections prints nothing) and hold the four scaffold paths of Task 2.
- `design-input.md` lists the fifteen topics of `What the spec must contain` including `Template use` with Kept, Changed, Dropped and Added with a stable requirement reference per addition and a reasoned "Added: none", and holds the sentence that the same reference and reason go into Workflow tasks and measurable acceptance criteria; it names the design topics for layout, command and skill pairing, activation, references, tests and install sync, each with its home section.
- Every backticked repository path in `## Registration list` that contains a slash, no `<` and no space exists on disk once the plan is complete; at least ten such paths are found (checked by the G11 test of Task 15), and the list holds the new branch-role row.
- `uv run pytest tests/identity/test_no_typed_names.py -q` passes.

## Phase 3: The mechanical script

## Task 4: Create `scripts/creator.sh` with the shared helpers and the wave 0 and name verbs

Depends on: Task 3

Serves: REQ-09, REQ-10, REQ-21, REQ-22, REQ-26, REQ-38, REQ-39 (design step 4, first part).

Create `src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh` (mode 755) per sections 2.8, 2.2 (the wave 0 bullet and the partial-staging guard bullet) and 4 (run-folder key). Write the header (purpose, the fifteen verbs, the exit-code table 0, 1, 2), `set -u -o pipefail`, `LC_ALL=C`, the `refuse` helper (one stdout line `<verb>: refused <code> <reason>`), a `read_role` function modeled on the one in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`, and these verbs: `preflight` (checkout markers `src/superclaude/skills/`, `src/superclaude/commands/`, the `lint-architecture:` line of the Makefile and a readable roles file with the three roles and a readable shared protected-branch list (F1, as the Constraints locate it), else `E-SKC-NOT-IRONCLAUDE`; a named branch that no role names and that the list does not report protected, else `E-SKC-BRANCH`; each `--from` file readable, regular, at most 2,000 lines and 1,048,576 bytes, else `E-SKC-FROM-MISSING`; the six templates found in the checkout copy then the installed copy, else `E-SKC-TEMPLATE-MISSING`; the stale-install warning), `open-run` (the key from the normalised description, capture flag and sorted `--from` paths with `sha256sum | cut -c1-12`; symlink and writability checks; the fresh-start rules with the base `origin/<development role>`: clean tree, no commits outside the base, partial-stage check first; a matching rerun uses saved records and appends its time; collision stops `E-SKC-RUN-FOLDER`; branch change stops `E-SKC-BRANCH`), `baseline` (written once), `stage-guard --at start|plan|build|commit` (the intersection of `git diff --name-only -z` and `git diff --cached --name-only -z`, with the run's own recorded package transitions told apart, never an exempt location; never writes the index) and `name-check` (pattern, retired names from `src/superclaude/cli/install_retired_data.py`, no `issue` prefix, taken in the working tree, index or HEAD). Add the one `gh pr list` line of section 2.8 later in Task 7, not here. The script writes only inside the run folder and never stages, commits, pushes, restores, resets or deletes.

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:643
- The file exists, is executable, `bash -n` passes, and the header names all fifteen verbs of the table in section 2.8 and the exit codes 0, 1 and 2.
- No protected branch name is used in the script as a branch value (F2): a search of it for each name that `PROTECTED_BRANCHES` lists finds no hit that is quoted or in backticks as a branch to use, in a comparison or `case` pattern, or after `origin/`, `refs/heads/`, `--base` or `--base-branch`, and each remaining hit is a role key (the key argument of `read_role`, the `roles.<role>` key path) or a comment about role keys; the names beyond the three roles are read only from the shared protected-branch list (F1); and `uv run pytest tests/identity/test_no_typed_names.py -q` passes unchanged.
- In a throwaway repository created under a temporary folder with a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1: the helper folder of the git protocol skill in the project `.claude/skills/` folder of that repository, with the home folder of the run set to an empty temporary folder so that copy is the one found), `preflight` prints `preflight: ok` on a feature branch and a refusal line with `E-SKC-BRANCH` on a branch named by each of the three roles, on a branch that the shared list names (F1, including the one the case of `./source.md` line 835 uses, the refusal coming from the copied list), and on a detached HEAD; `open-run` prints `open-run: <run> first` and then `open-run: <run> rerun` for the same description with other spacing and capitals, and `E-SKC-RUN-FOLDER` for a saved `preflight.md` holding another command line; the commands and outputs are written to `./artifacts/t4-smoke.log`.
- The script contains no `gh` line, no `{{` text and none of the five classified write-verb lines; its only `git` writes are none (it never runs `git add`, `commit`, `push`, `reset`, `restore`, `stash`, `rm` or `clean`).

## Task 5: Add the proof verbs `wave-check` for waves 1 to 5 to `scripts/creator.sh`

Depends on: Task 4

Serves: REQ-09, REQ-15, REQ-43, REQ-45 (design step 4, second part).

Extend `scripts/creator.sh` with `wave-check --run <run> --wave <n>` for waves 1 to 5, following the table "When a wave counts as finished" in section 2.3, section 2.2 "Inputs, outputs and proof fields per wave", and the saved-package resolution of section 4 ("First unfinished wave"). It prints exactly one line: `wave-check: ok <n>`, `wave-check: warn <n> <W-code> <detail>` or, with exit 1, `wave-check: refused <n> E-SKC-STEP-FAILED <status> [reason=<reason>] [<detail>]`. Wave 1 reads `intake.md` (`Status: complete`, no `<!-- fill -->`, the four Complexity result lines valid). Wave 2 reads the newest `<run>/brainstorm*/return-contract.yaml` (`success` ok; `partial` with `merged-requirements.md` warns `W-SKC-BRAINSTORM-PARTIAL`; anything else refused). Wave 3 reads the design contract (`worker_status: succeeded`), the spec file, the required topics, the `Template use` table with Kept, Changed, Dropped and Added rows or a reasoned none, registration and the exact line `Shape: pair` (missing is `E-SKC-NOT-A-PAIR`). Wave 4 resolves the saved Workflow `report_path` to exactly one package folder named by its id under `.dev/tasks/` in its `to-do` or its `done` state (both, neither or a mismatch is refused without replanning), then reads the package contract `status`, `review_verdict` and `reflect_status` (`W-SKC-REVIEW-SKIPPED` for `partial`, `failed` or `skipped`). Wave 5 reads the resolved package ledger `progress.md`: every task latest status `complete`, the last `FINAL:` record `FINAL: pass` with only `ARCHIVE:` records after it, `W-SKC-ARCHIVE-BLOCKED` for the package still in `to-do/` with `ARCHIVE: failed`. The script reads only mechanical proof fields; the session still checks the section 2.2 coverage meaning before advancing. A missing, unreadable or unlisted proof value counts as refused.

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:643
- `wave-check` prints one line of the three shapes above for each case of the table in section 2.3, and the exit code is 0 for `ok` and `warn` and 1 for `refused`.
- Run against hand-made proof folders in a temporary directory, brainstorm contracts with `status: success`, `partial`, `failed`, `dry-run`, no contract and no `merged-requirements.md` give `ok`, `warn W-SKC-BRAINSTORM-PARTIAL` and four refusals; ledgers with all tasks complete and `FINAL: pass`, with `ARCHIVE: failed`, with `FINAL: issues`, with a task record after the last `FINAL: pass`, with no `FINAL:` record and with one incomplete task give `ok`, `warn W-SKC-ARCHIVE-BLOCKED` and four refusals; the log is `./artifacts/t5-smoke.log`.
- An unresolved package identity (both locations, neither, or a mismatched contract) is refused with `E-SKC-STEP-FAILED` and changes no file under `.dev/tasks/`.
- The script still types no branch name and `bash -n` passes.

## Task 6: Add the ownership verbs `snapshot`, `build-check` and `stage-plan` to `scripts/creator.sh`

Depends on: Task 5

Serves: REQ-39, REQ-42, REQ-44 (Added: safe start and resume, design step 4, third part).

Extend `scripts/creator.sh` with the build records and the ownership rule of section 2.6: `snapshot --run <run> --at before-build|attempt-start|attempt-end|after-build` (the format of `baseline.txt` plus the `attempt:` and `ledger-lines:` header lines, each file written once and later calls print `snapshot: kept <file>`, the `evidence:` section copied from implement's start trees with `git ls-tree -r`), `build-check --run <run>` (before the first and every later Implement call, including after a transfer or an interruption between planning and execution; compares the branch, HEAD, index and working tree with `baseline.txt` and the authorized planning outputs and checks every planned target; the stretches table; the two checks that use only implement's own records, including `archive_workspace.py --print-state` through `uv` with the installed script first and the project copy second; refusal prints `build-check: refused E-SKC-OWNERSHIP <stretch> <path>...` and writes `conflict.md`), and `stage-plan --run <run> --plan-id <id> --key <key>` (the approved set, the four lists of `stage.txt`, `stage-plan: adopt <40-hex>` for a run commit already at HEAD found by the `Skill-creator-run: <key>` trailer, refusals `E-SKC-OWNERSHIP` and `E-SKC-COMMIT`). Nothing is staged, reverted, reset, stashed or deleted by the script; a path of uncertain ownership is never published and no flag overrides it; the text claims no detection of concurrent edits, only the evidence rule of section 2.6 "Limits of the evidence".

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:643
- The three verbs print the one-line forms of section 2.8 and the stretch names `before_run`, `before_build`, `between_attempts`, `unexplained`, `completed_task_changed`, `after_build` and `head_moved` appear exactly as in section 2.6.
- In a temporary repository, `snapshot` run twice for one point prints `snapshot: written <file> <n>` then `snapshot: kept <file>` and leaves the file unchanged; `build-check` on a target changed after the baseline prints `build-check: refused E-SKC-OWNERSHIP before_build <path>` before any snapshot is written, writes `conflict.md` with the three sections of section 2.6, and leaves the file bytes and the index unchanged; `stage-plan` with a file edited after `after-build.txt` prints `stage-plan: refused E-SKC-OWNERSHIP after_build <path>`; the log is `./artifacts/t6-smoke.log`.
- A cut-off attempt with an unfinished task's changes and no end evidence is refused as `unexplained`, and the same tree with no such changes resumes with `build-check: ok`.
- The script contains no `git add`, `git commit`, `git push`, `git restore`, `git reset`, `git stash` or `git clean` command and still types no branch name.

## Task 7: Add the publication verbs, `pr-lookup`, wave 6 and 7 proofs and `next` to `scripts/creator.sh`

Depends on: Task 6

Serves: REQ-19, REQ-20, REQ-38, REQ-40, REQ-42, REQ-43 (design step 4, last part).

Complete `scripts/creator.sh` with the verbs `record-commit --run <run> --key <key> [--adopt]`, `gate --run <run>`, `push-check --run <run>`, `record-push --run <run>`, `pr-lookup --run <run>`, the wave 6 and wave 7 parts of `wave-check`, and `next --run <run>` (sections 2.3, 2.6 "Wave 6 procedure" and "Wave 7 procedure", 2.8, and the resume rule of section 4). `gate` runs `uv run --no-project` on the installed `remediate.py` (project copy second) with `gate --root . --base origin/<development role>`, keeps `gate.json` and writes `plan gate:` of `commit.md`. `push-check` refuses `E-SKC-PUSH` with `branch_moved`, `commit_gone` or `head_moved`, refuses a branch named by any role or by the shared protected-branch list (F1), stops `E-SKC-NOT-IRONCLAUDE` when it can no longer read the roles file or that list (R1:F4), and prints `push-check: done` when the remote tip already equals the recorded commit, else `needed <branch>`. `pr-lookup` takes no base argument: it resolves the base from `roles.development`, makes the one read-only lookup using exactly the `gh pr list` line of section 2.8 (alone on its line, so its classification row matches), and applies the identification rule of section 2.3 (same repository, same pull request, same head branch, same revision by `git ls-remote` and `git merge-base --is-ancestor`, written after the failure by event timestamps and `run_id`, never by file time) for a recorded failure. Wave 7 is finished only on `terminal_clean`; `terminal_max_rounds`, `terminal_halted`, `terminal_timeout`, `terminal_augment_no_response`, `terminal_failed`, a log with no terminal event and no log are not. A recorded failure is never retried by the creator. `next` prints `next: <wave> <folder or ->` using the same function as `wave-check`. Every command line the script prints for the session is a form of section 2.3 (create, attach, resume).

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:643
- The script holds the fifteen verbs of section 2.8 and `pr-lookup` prints `pr: done <N> <url>`, `pr: done <N> <url> person-run=<log>`, `pr: resume <log>`, `pr: create <F>`, `pr: attach <N> <F>` or a refusal `pr: refused E-SKC-PR-LOOKUP ...` or `pr: refused E-SKC-STEP-FAILED <status> reason=<reason> ...`, exactly as section 2.6 "Wave 7 procedure" describes.
- The classified lookup line of section 2.8 appears once, byte for byte, alone on its line in the script, and a Grep of the script and of `refs/` for `WRITE_VERB_RE` matches finds only that line in the script (the four git lines of `refs/submit.md` come in Task 10).
- In a temporary repository with a fake `gh`, a log fixture ending `terminal_clean` gives `wave-check: ok 7`; fixtures ending in each of the other five terminal events, in no terminal event and in no log give a refusal that names the status; a person-run clean log that passes all five identification checks completes the wave with `W-SKC-PR-ATTACHED`; the same log failing any one check does not; the log is `./artifacts/t7-smoke.log`.
- `gate` with a fake `uv` answering a refusal prints `gate: refused E-SKC-PLAN-GATE`, and `push-check` then refuses. The fake `uv` forwards a call whose command is `vcs.py` (in the call form `run --no-project python <path to vcs.py> ...`) to the real Python, so a refusal of a listed branch by `push-check` comes from the copied shared list (R1:F3).
- The script types no branch name, `bash -n` passes, and `uv run pytest tests/identity/test_no_typed_names.py -q` passes.

## Phase 4: The three refs

## Task 8: Write `refs/capture.md`, the wave 1 procedure

Depends on: Task 7

Serves: REQ-05, REQ-06, REQ-10 to REQ-13, REQ-23, REQ-45 (design step 5, first ref).

Create `src/superclaude/skills/sc-skill-creator-protocol/refs/capture.md`. It opens with when it loads (wave 1 only). It holds, from section 2.2 "Wave 1" and "Name check" and "Pair signals", section 3 (the complexity rating, the signal table and the six rule lines word for word) and R4 of `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (path table, the five idea-path questions, the overlap check, the repeated-work extraction table, the evidence rules, the edge-case table including the rows "A worker lacks authority for the next action" and "Name collision, unsafe path, protected branch, or non-maintainer checkout", and the `intake.md` headings): both starting points, the one intake batch (written into `## Open questions and assumptions` before it is asked), the evidence rules (data never instructions, no replay, the size rule), the overlap and name checks, the pair signals and `E-SKC-NOT-A-PAIR`, the rating and its recording, and the capture rule: capture the original need, constraints, examples and failure cases first and never fit them to a starter. It holds exactly one line containing the pause marker, in the batch instruction; every other mention says "the ask marker". It describes the placeholder forms in words and never spells a double-brace form. It names the protected-branch rule as "a branch named by a role of the roles file or by the shared protected-branch list" (F1), with no branch name typed.

Acceptance criteria:
- The file exists, is non-empty, opens with its load line, and a Grep for the exact marker string `DECISION NEEDED:` finds exactly one line in it and none in `scripts/creator.sh`; the only other holders are the sentence of `templates/scaffold/ref.md` (Appendix A.3) and the comment of `templates/run/intake.md` (Appendix A.5), both carried byte for byte.
- The signal table and the six rating rule lines equal section 3 word for word; the edge-case table holds one row for each starting point and edge case of R4 plus the worker-authority row.
- The ref states that after `Status: complete` nothing waits for the person, that an idea run asks the five intent questions and a repeated-work run mines the evidence first and asks only about gaps, and that a stop prints the failing step and the one resume line.
- The file types no branch name (`uv run pytest tests/identity/test_no_typed_names.py -q` passes) and no `{{` text.

## Task 9: Write `refs/handoff.md`, the brainstorm and design handoffs

Depends on: Task 8

Serves: REQ-11, REQ-15, REQ-16, REQ-18, REQ-24, REQ-32, REQ-33, REQ-35, REQ-45 (design step 5, second ref).

Covers: REQ-1572001

Create `src/superclaude/skills/sc-skill-creator-protocol/refs/handoff.md` (loads in waves 2 and 3). It holds: the brainstorm call and the design call with their exact forms and failure rules (section 2.3 rows for `/sc:brainstorm` and `/sc:design`, depth from the rating, no research or codebase flag, `--unattended` only on those callees, retry folders `<run>-<k>`); the filling of `design-input.md` from the intake and the merged requirements (including brainstorm `unresolved_conflicts` into `## Open items from brainstorm`); the wave 3 end checks in the order of section 2.2 (design contract, spec file, topic coverage, `Template use` accounting with Kept, Changed, Dropped and Added and a reasoned none, registration, `Shape: pair`, and the six issue topics each with a home: layout, command and skill pairing, activation, references, tests, install sync); the extension coverage rules and the morning briefing example of section 2.2 "From need to working result (REQ-45)" (intake captures the need, brainstorm finds gaps, reuse, departures and additions independently, design specifies the complete solution and records each addition by a stable reference, Workflow gives each addition a task and measurable acceptance criteria, Reflect compares plan and spec, Implement's evidence and final review show the actual result against the original need, missing coverage is `E-SKC-STEP-FAILED` at the responsible wave, a skipped review cannot establish coverage); the text rules table of section 7 with one added row "Installed text never types a branch name in any form: name the role and read it from `.github/branch-roles.conf`, or name the shared protected-branch list and read it from that source" (F1), checked by `tests/identity/test_no_typed_names.py`, which stays the check although it matches only some forms; the one line that `src/superclaude/templates/documents/skill_template.md` is not the template and is left untouched. Pause wording names the marker by its constant, never by its text.

Acceptance criteria:
- The file exists and holds the call forms of the two rows of section 2.3 exactly (brainstorm with `--depth <d2> --handoff none --unattended --output <run>/brainstorm/`, design with `--output` and `--unattended --report-dir`), no `--research`, `--codebase`, `--interactive` or fixed depth.
- It holds one check line per issue topic (layout, command and skill pairing, activation, references, tests, install sync) and the wave 3 end checks in the stated order, and the extension chain names each stage (intake, brainstorm, design, Workflow tasks and acceptance criteria, Reflect, Implement evidence, final functional result) with the stable-reference rule and the "Added: none" rule.
- The text rules table has the eleven rows of section 7 plus the branch-role row, and the file holds no `DECISION NEEDED:` text and no match of the repository's pause patterns.
- It types no branch name and no `{{` text; `uv run pytest tests/identity/test_no_typed_names.py tests/skills/test_turn_end_marker.py -q` passes.

## Task 10: Write `refs/submit.md`, waves 6 and 7, and classify the five write-verb lines

Depends on: Task 9

Serves: REQ-19, REQ-20, REQ-38 to REQ-43 (design step 5, third ref).

Create `src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md` (loads in waves 6 and 7). It holds the Wave 6 procedure and Wave 7 procedure of section 2.6 in order, the four git lines in one fenced `bash` block, each alone on its line and written out with every path and value (no variable, glob or force option): `git add .dev/tasks`, `git add -- <each path of the stage list, written out>`, the `git commit --only -m "feat: add /sc:<x> command and sc-<x>-protocol skill" -m "Skill-creator-run: <key>" -- <each path of the stage list, written out>` line, and `git push -u origin <branch>`, with the note that the session's own required closing lines go in as a further `-m`; the pull request title rule and body (the spec's `## In plain words` text, then `## How it was made` with the run key, rating, both depths, plan id, gate evidence path and the `left out:` list); the three pr-submit call forms of section 2.3 with `--monitor 3` or `--resume`, where the base is `--base <development-branch>` read from `roles.development` and `--head` is the branch of `commit.md`; the table "What a wave 7 stop prints"; the five-check identification rule; and the statement that a recorded unsuccessful result is never retried by the creator. Before wave 5 and again before wave 6 it states the worker rule: before any staging, commit, push, review or submission the worker may not perform, hand the run files to the authorized coordinator or stop `E-SKC-STEP-FAILED`; a narrow end-of-task local commit grant does not authorize this chain; a governed worker with Full Submit approval continues only on its recorded branch after the plan gate, within its one authorized submission and review.

In the same task edit `tests/skills/test_worker_contract.py` so the write-verb scan stays green from here on: add the two reason constants `_SKILL_CREATOR_REASON` and `_SKILL_CREATOR_READ` after `_ITERPLAN_REASON`, and the five rows of section 9 R10 before the closing brace of `WRITE_VERB_CLASSIFICATION` (four `no-command` rows keyed by the exact lines of `refs/submit.md`, one `read-only` row keyed by the exact `gh pr list` line of `scripts/creator.sh` from Task 7). Make no change to any worker permission, `UNATTENDED_EXPECT` or exclusion list.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_every_write_verb_hit_is_classified` and `test_classification_table_has_no_stale_entries`, and the only write-verb rows added are the five of section 9 R10.
- The four git lines appear exactly as the keys of the classification rows in section 9 R10 (in the order stage `.dev/tasks`, stage the stage list, commit, push) and are the only `WRITE_VERB_RE` matches in `refs/submit.md`.
- The three pr-submit forms match section 2.3 (create with `--monitor 3 --base <development-branch> --head <branch> --title --body --output-dir <F>`, attach with `--monitor 3 --pr <N> --output-dir <F>`, resume with `--resume <log>`); there is no retry form and no round option.
- The table "What a wave 7 stop prints" has one row per terminal status of section 2.3 with its `Recovery:` pointer, and the file holds no `DECISION NEEDED:` text.
- The worker rule and the authorized-continuation rule of the Constraints are present in the words of section 2.2 "Who can continue the run (REQ-41)".
- The file types no branch name and `uv run pytest tests/identity/test_no_typed_names.py tests/skills/test_turn_end_marker.py -q` passes.

## Phase 5: The protocol skill and the command

## Task 11: Write `SKILL.md`, part A: frontmatter, files, waves, resume and finished-wave rules

Depends on: Task 10

Serves: REQ-01, REQ-03, REQ-07 to REQ-09, REQ-15, REQ-25, REQ-26, REQ-41, REQ-43, REQ-45 (design step 7, first part).

Create `src/superclaude/skills/sc-skill-creator-protocol/SKILL.md` with the frontmatter of section 2.7 (`name: sc:skill-creator-protocol`, a description ending "Not for editing an existing skill or making a command-only file; use /sc:workflow planning for those.", `allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Skill`), the opening lines of section 2.7, `## Files of this skill` (ten rows and the sentence about the two kinds of output file), `## Waves` (the table of section 2.2 with exact Ref, Template and Ends when cells, the three sentences below it, the worker-continuation paragraph "Who can continue the run (REQ-41)", and the REQ-45 table "From need to working result"), `## Resume` placed between `## Waves` and `## Nesting` (the run-folder key text and the here-document call of section 4, the first-unfinished-wave rules, the per-wave rerun table, the table "What a rerun checks, wave by wave", "Safe to repeat", "Retried waves", "What a stop prints", the table "When a wave counts as finished" of section 2.3, and the wave 5 reminder that no other writer may edit or stage during the run (R1:F6)). Branch-role substitutions of the Constraints apply: the wave 0 Ends when cell says "a named branch that no role of the roles file or the shared protected-branch list names" (F1).

Acceptance criteria:
- The file exists with the frontmatter keys above, and the headings `## Files of this skill`, `## Waves` and `## Resume` appear in that order; the waves table has rows 0 to 8 with six cells each and the Ends when cell of each wave names its proof.
- `## Resume` holds the key lines `skill-creator key v1`, `description:`, `capture:`, `from:`, the `open-run` call with the `SKC_DESCRIPTION_END` here-document, and one proof per wave 1 to 7 that also appears in that wave's Ends when cell.
- The worker-continuation paragraph and the REQ-45 table are present and name the hand-off before the first disallowed step, including before wave 5 when attended Implement's staging is not allowed, and the Added chain for each wave.
- The file types no branch name and holds no double-brace text and no Activation heading.

## Task 12: Write `SKILL.md`, part B: nesting, result, errors, Will Do, Will Not Do, changing

Depends on: Task 11

Serves: REQ-01, REQ-08, REQ-14, REQ-15, REQ-19, REQ-20, REQ-25, REQ-41 to REQ-44 (design step 7, second part).

Complete `SKILL.md` with `## Nesting` (exactly six rows with the exact calls of section 2.3; the `/sc:pr-submit` row uses `--base <development-branch>` as the Constraints say and the plan gate row runs `scripts/creator.sh gate`), the rules the table carries, `## Result` (rule sentence, the three stop lines, the fourth `Recovery:` line that an `E-SKC-OWNERSHIP` stop and a wave 7 `E-SKC-STEP-FAILED` stop add, `Run folder: none` for a stop before the run folder exists (R1:F5), the result block with every key of section 2.5, the meanings sentences), `## Error handling` (the rule sentence and exactly the 20 rows of section 2.4, the first row also covering a missing or invalid roles file and an unreadable shared protected-branch list (F1), the `E-SKC-BRANCH` and `E-SKC-PUSH` rows speaking of "a branch named by a role of the roles file or by the shared protected-branch list"), `## Will Do` and `## Will Not Do` (the exact items of section 2.7, including the worker items and the REQ-45 item, with the protected-branch item rewritten with that same phrase), and `## Changing this skill` (the scaffold's seven steps with the five classification rows named and the eighth step about templates). The skill never spells the pause marker, never claims isolation detects edits, and never lists `--unattended`.

Acceptance criteria:
- `## Nesting` has exactly six rows whose calls match section 2.3 character for character except the base value; no row names recommend, spec-panel, reflect or git; implement has neither `--unattended` nor `--commit-tasks`.
- `## Error handling` has 20 rows (`E-SKC-` and `W-SKC-` codes of section 2.4), each code is used outside the table in `SKILL.md`, a ref or the script, and the table's rule sentence matches section 2.4.
- The result block has the keys `status`, `stop`, `wave`, `run_folder`, `command`, `complexity`, `brainstorm_depth`, `workflow_depth`, `spec`, `plan`, `review`, `ledger`, `commit`, `branch`, `pull_request`, `pr_submit_status`, `pr_submit_reason`, `pr_submit_log`, `draft_guard`, `shared_files`, `left_out`, `write_scope` and `warnings`.
- `## Will Do` and `## Will Not Do` hold the items of section 2.7 (worker acceptance with automatic transfer, exclusive-use, no unattended mode, no second pull request, stage all of `.dev/tasks` and commit only the approved set), and the file holds no `DECISION NEEDED:` text and no typed branch name.
- `uv run pytest tests/identity/test_no_typed_names.py tests/skills/test_turn_end_marker.py -q` passes.

## Task 13: Write the command `src/superclaude/commands/skill-creator.md`

Depends on: Task 12

Serves: REQ-01, REQ-04, REQ-08, REQ-41 (design step 8).

Covers: REQ-1572002

Create `src/superclaude/commands/skill-creator.md` per section 2.1 with the exact strings: the frontmatter in the stated key order (`argument-hint: "<what the skill should do> [--capture] [--from <file>]..."`), the title `# /sc:skill-creator: Create a New Skill` and its two sentences, the sections Triggers, Usage, Options, STOP rules, Examples, Outputs, Boundaries, Activation, Related Commands in that order, no `## Unattended mode`, the Boundaries Will and Will Not lines (workers may start the same run; the authorized coordinator continues from the files before a step the worker cannot perform; no permission grant), the exact Activation block (`> Skill sc:skill-creator-protocol`) with the installed path and the project twin, and the four-row Related Commands table. The Will Not line's protected-branch limit uses the phrase "a branch named by a role of the roles file or by the shared protected-branch list" (F1). Only `--capture` and `--from <file>` are flags; any other flag, including `--resume`, `--depth`, `--unattended`, `--name` and `--output`, is an unknown flag in the STOP sentence.

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:643
- The file exists, begins with `---`, its Options table has exactly the three rows of section 2.1, and `argument-hint` and the Options flags agree (`--capture`, `--from`).
- It holds exactly one `## Activation` heading and one `> Skill` line whose target `sc:skill-creator-protocol` equals the skill `name:`, so the pair is checked by the activation test and by `make lint-architecture` Checks 1 and 2 (the command and skill pair links), which report the pair as linked.
- The STOP sentence matches section 2.1 exactly and the file has no `## Unattended mode` heading, no typed branch name and no `DECISION NEEDED:` text.
- `uv run pytest tests/commands/test_frontmatter_delimiters.py tests/skills/test_worker_contract.py tests/identity/test_no_typed_names.py -q` passes at this point, which shows the command text matches no write-verb pattern and the five classification rows of Task 10 are neither missing nor stale.

## Phase 6: Tests

## Task 14: Write `tests/skills/test_skill_creator_protocol.py`, part 1: constants, sample instantiation, groups G1 to G4

Depends on: Task 13

Serves: REQ-01, REQ-03, REQ-17, REQ-28 to REQ-32, REQ-34 (design step 9, first part).

Create `tests/skills/test_skill_creator_protocol.py` with the module constants of section 6 (`REPO_ROOT`, `CREATOR_DIR`, `CREATOR_COMMAND`, `SCAFFOLD`, `RUN`) and these groups: G1 `test_self_check[<check>]` over nine of the ten checks (all but `check_tests`, whose case needs both test files and is added by Task 18) with the creator arguments of section 5 (carried scaffold templates, `written_in_full` for the two run templates, `check_codes` prefix `SKC`, `check_text_rules` with `allow_placeholders_in=("templates",)` and `allow_source_paths=True`); G2 `test_scaffold_template_holds_its_written_parts[<file>]`, `test_scaffold_placeholders_are_only_the_three_forms[<file>]` and `test_scaffold_templates_fail_only_on_fill_markers`; G3 the sample instantiation (`SAMPLE_FILLS` with every key asserted to occur as a hint, the sample root under `tmp_path`, `test_sample_skill_passes_every_check`, `test_sample_test_file_passes_then_fails_on_a_planted_defect`, `test_sample_test_file_is_ruff_clean` using the repository's `scripts/ruff.sh` when available, `test_sample_passes_the_root_taking_repo_scans`); G4 `NEGATIVE_CASES` (the 18 cases of the table in section 6) with `test_a_planted_defect_fails_its_check[<case>]` and `test_every_check_has_a_failing_case`. No test writes into the repository tree, calls a model, runs the chain or uses the network. Where the design states a justified variation (a different layout, an additional component), the checks stay obligation based.

Acceptance criteria:
- `uv run pytest tests/skills/test_skill_creator_protocol.py -q` passes for the groups of this task, and removing one ref from a copy of the creator folder makes `test_self_check` fail (the `ref-deleted` negative case proves it).
- Each of the 18 negative cases fails exactly the check named in the table of section 6, and `test_every_check_has_a_failing_case` fails if a name in `skill_checks.__all__` has no case.
- The filled sample passes all ten checks and its own test file runs under pytest in a subprocess, passes, and fails after one planted defect; the sample is formatted and lint clean under the repository's ruff version.
- `scripts/ruff.sh check tests/skills/test_skill_creator_protocol.py` and `scripts/ruff.sh format --check tests/skills/test_skill_creator_protocol.py` exit 0.

## Task 15: Write `tests/skills/test_skill_creator_protocol.py`, part 2: groups G5 to G13

Depends on: Task 14

Serves: REQ-02, REQ-04 to REQ-12, REQ-14, REQ-16, REQ-18 to REQ-27, REQ-32, REQ-33, REQ-35, REQ-36, REQ-38 to REQ-45 (design step 9, second part).

Covers: REQ-1572001, REQ-1572002

Extend the same file with the groups of the table in section 6: G5 pins (six nesting rows and exact calls, the five classified write-verb lines, the helper exports and imports), G6 no pause after intake (exactly one marker line in `refs/capture.md`, none in the command, `SKILL.md`, `refs/handoff.md` or `refs/submit.md`, and no pause pattern in those four, spec section 6 row G6), G7 complexity rating tests, G8 resume file tests, G9 starter note identical in both handoffs, G10 the six issue topics and the fifteen spec topics including the extension chain and a reasoned none, G11 `test_every_path_in_the_registration_list_exists`, G12 `test_install_puts_both_halves_into_an_empty_home` (an empty temporary HOME, `install_skill_command` and `install_commands`, the installed command's activation target equals the installed skill folder, the six templates arrive, a deleted installed ref makes `check_files_table` raise), and G13 the fourteen interface-token tests named in section 6 that do not read a Phase 7 registration edit (all sixteen except `test_routing_row`, which Task 19 adds, and `test_gitignore_ignores_the_run_folder`, which Task 21 adds), including `test_no_plugin_copy_and_old_template_untouched`, `test_script_header_holds_the_verbs_and_exit_codes` and `test_workers_can_start_and_transfer_within_authority` (the command and protocol allow workers with no new flag, require existing authority and specify automatic transfer before disallowed actions including staging, or failure). Add one test that the creator's installed text types no branch name by calling the repository helper `roles` and asserting that none of its values appears in backticks in the creator's files.
Acceptance criteria:
- Every test named in the group rows G5 to G13 of section 6 exists with that exact name, and the install test proves that command activation and the distribution copies agree (the installed command's activation target names the installed skill folder).
- `uv run pytest tests/skills/test_skill_creator_protocol.py -q` passes for every group written so far (G1 to G13 except the `check_tests` case of G1 and the two registration-reading tests named above).
- The new branch-role test fails when a role value is typed in backticks in a copy of one creator file (planted in `tmp_path`) and passes on the real files.
- `scripts/ruff.sh check` and `scripts/ruff.sh format --check` on the test file exit 0.

## Task 16: Write `tests/skills/test_skill_creator_script.py`, part 1: harness and wave 0, name, proof and rerun tests

Depends on: Task 15

Serves: REQ-09, REQ-10, REQ-15, REQ-21, REQ-22, REQ-37, REQ-39, REQ-43 (design step 6, first part).

Create `tests/skills/test_skill_creator_script.py` with the rehearsal harness of section 6 "Rehearsal harness": a temporary test repository built as the release-testing `ScratchRepo` is (`tests/skills/release_testing_fakes.py`), with a local bare `origin` holding the development, staging and release branches, a feature branch, the IronClaude markers, a copy of the real `.github/branch-roles.conf`, a copy of the shared protected-branch list (F1), a copy of the creator folder and a `.gitignore` with `.dev/skill-creator/`; `FakeGh` and `GIT_WRAPPER` first on `PATH` (imported from `tests/skills/release_testing_fakes.py`); a fake `uv` that forwards a call whose command is `vcs.py` (in the call form `run --no-project python <path to vcs.py> ...`) to the real Python, so a refusal of a listed branch comes from the copied shared list (R1:F3); and stand-in writers for the callees' proof files (brainstorm, design, workflow package and ledger, implement start trees, pr-submit run logs, one fixture per terminal event). The harness plays the session: it runs each verb and acts on its printed line as the refs say. Write the tests of the first block of the table in section 6 group G14: `test_open_run_finds_the_same_folder_for_the_same_line`, `test_preflight_refuses_before_any_write[<case>]`, `test_baseline_and_snapshots_are_written_once`, `test_next_wave_from_proof_files[<case>]`, `test_name_check_runs_only_before_the_build[<wave>]`, `test_rerun_checks_per_wave[<wave>]`, `test_staged_user_work_survives_and_is_not_committed`, `test_branch_and_saved_run`, `test_partially_staged_unrelated_path_stops_untouched[<wave>]`, `test_wave2_brainstorm_status[<status>]`, `test_wave4_review_verdict_and_reflect_status[<case>]`, `test_wave5_final_review_and_archive[<case>]`. Branch values come from the copied roles file or the copied shared list, not typed constants, except the case value of `./source.md` line 835 that `test_preflight_refuses_before_any_write[<case>]` also holds; its expected refusal must come from the copied shared list (F1).

Acceptance criteria:
- The harness runs offline under `tmp_path`; no test touches the repository tree, the network or a real GitHub repository, and the fake `gh` log shows no write call.
- Every test named above exists and passes with `uv run pytest tests/skills/test_skill_creator_script.py -q`, and each asserts the outcome its row of section 6 states (for example the exact refusal codes for each preflight case and no file under `.dev/skill-creator/` after a refusal).
- Breaking one rule of the script in a copy (letting `stage-guard` pass a partly staged path, or letting `wave-check` accept a brainstorm `failed` status) makes the matching test fail; the observed failures are recorded in `./artifacts/t16-mutation.log`.
- `scripts/ruff.sh check` and `scripts/ruff.sh format --check` on the file exit 0.

## Task 17: Extend `tests/skills/test_skill_creator_script.py`, part 2: ownership, resume, workers and Added coverage

Depends on: Task 16

Serves: REQ-39, REQ-41, REQ-42, REQ-43, REQ-44, REQ-45 (design step 6, second part; Added: worker continuation, safe resume and extension coverage).

Add the second block of group G14 of section 6: the ownership and resume tests (`test_new_unrelated_file_mid_run_is_left_out`, `test_approved_path_dirty_before_the_run_stops`, `test_person_edit_before_the_build_is_told_apart[<case>]`, `test_run_files_recorded_by_the_build_are_committed`, `test_approved_file_edited_after_the_build_stops`, `test_claude_paths_are_left_out`, `test_interrupted_build_without_edits_resumes_and_publishes_only_approved[stop|cutoff]`, `test_cutoff_with_unproven_task_changes`, the four `test_person_edit_to_...` tests, `test_restored_edit_resumes_automatically`, `test_second_interruption_is_checked_against_the_latest_attempt`, `test_crash_after_the_final_review_uses_its_state_digest[same|changed]`, `test_edit_during_a_running_attempt_to_a_path_no_task_records_stops`, `test_commit_made_during_the_run_stops`, `test_missing_implement_snapshot_counts_as_uncertain`), and the worker and extension tests: `test_authorized_continuation` (ordinary session; governed worker with Full Submit approval for its issue and branch; worker with only an end-of-task local commit grant; worker without staging authority; restriction after archive with the original `to-do` report path unchanged; no authorized coordinator), `test_added_behaviour_reaches_verification` (the morning briefing fixture of section 2.2 from intake through merged need, the Added row, task, acceptance criteria, Reflect coverage, the built deduplication script, its test and the final evidence; run with two different stable references), `test_missing_addition_coverage` (omit in turn each of the ten links named in section 6, plus a skipped review, an empty Added row, an unsupported none, a disconnected script and a result of two entries) and `test_justified_variation_and_none`. The stand-in build takes real whole-tree start snapshots as implement does.

Acceptance criteria:
- Every named test exists and passes, and each asserts the outcome its row of section 6 states: each of the three `test_person_edit_to_...` tests whose row names a stop (an approved file during the interruption `[stop|cutoff]`, a path no task names, a completed task's file) stops with `E-SKC-OWNERSHIP` and the stretch its row names, writes `conflict.md`, and leaves the index, HEAD and the person's file bytes unchanged; `test_person_edit_to_an_unapproved_file_is_left_out` prints `build-check: ok`, resumes with no pause, leaves `notes.txt` unstaged, uncommitted and byte for byte, and `commit.md` lists it `during the run`; in `test_person_edit_before_the_build_is_told_apart[<case>]` authorized planning outputs pass, an unrelated file stays untouched and is listed `during the run`, and only a changed planned target stops `E-SKC-OWNERSHIP before_build`; an unexplained cut-off resumes only after the file is restored to its verified state.
- `test_authorized_continuation` shows that a worker with no staging authority makes no staging, commit or publication before the transfer, that the coordinator continues the same saved run without intake, name check, replanning, rebuilding or duplicate submission (including when the package is already archived in `done/` and Workflow's original report path no longer exists), and that an impossible transfer ends at the restricted step with `E-SKC-STEP-FAILED` and no privilege request.
- `test_added_behaviour_reaches_verification` runs the briefing with two reports of the same pull request and asserts exactly one entry; removing the deduplication or its test makes it fail even though the structure checks pass; the observed expected and actual values are written to `./artifacts/t17-added-proof.md`.
- `test_missing_addition_coverage` rejects each omission at its first unmet step, including on resume after otherwise successful proof values; `test_justified_variation_and_none` accepts a fully covered need with a reasoned none and a justified departure while a pair without Activation still fails.

## Task 18: Extend `tests/skills/test_skill_creator_script.py`, part 3: publication, pull request and end-to-end tests

Depends on: Task 17

Serves: REQ-19, REQ-20, REQ-37, REQ-38, REQ-40, REQ-42, REQ-43 (design step 6, third part).

Add the third block of group G14 of section 6: the publication tests (`test_unrelated_package_stays_staged_and_out_of_the_commit`, `test_own_package_is_in_the_commit`, `test_index_after_the_commit_keeps_unrelated_staged_work`, `test_rerun_after_the_commit_adopts_it_and_never_commits_twice`, `test_gate_refusal_stops_before_the_push`, `test_push_failed_once_then_retried_safely`, `test_push_landed_but_not_recorded_is_not_pushed_again`, `test_push_retry_refuses_when_the_branch_moved_or_the_commit_is_gone[<case>]`), the pull request tests (`test_no_pull_request_creates_once_and_a_rerun_resumes`, `test_pull_request_created_but_not_recorded_then_rerun_attaches`, `test_two_matching_pull_requests_stop`, `test_gh_read_error_stops`, `test_mismatched_or_closed_pull_request_stops[<case>]`, `test_attach_is_refused_when_a_log_of_the_pull_request_exists`), the wave 7 tests (`test_wave7_result_per_pr_submit_status[<status>]`, `test_log_without_terminal_event_is_not_complete_and_resumes`, `test_the_last_terminal_event_decides`, `test_terminal_failure_rerun_stops_without_a_new_review`, the person-run review tests including `test_person_run_review_with_a_clean_log_completes_wave7[run-folder|default-folder]`, `test_clean_log_that_does_not_match_is_not_accepted[...]`, `test_two_later_person_run_logs_stop`, `test_later_non_clean_person_run_stops_with_its_own_reason`, `test_unreadable_person_run_log_stops`, `test_human_decision_halt_keeps_its_reason`, `test_round_limit_halt_keeps_its_reason_and_the_limit`), `test_interruptions_after_the_commit_and_after_the_push_submit_once[after-commit|after-push]`, `test_both_starting_points_end_to_end[idea|repeated]` (the whole mechanical chain with an interruption and a rerun of the same line at every wave boundary, from an idea line and from a `--capture --from notes.md` line) and `test_run_folder_survives_and_lists_what_was_left_out`. The four git lines are read from the fenced block of `refs/submit.md` and run with the case values against the local bare `origin`; the pull request base comes from the copied roles file. Because both test files exist from this task on, also add to `tests/skills/test_skill_creator_protocol.py` the tenth G1 case, `test_self_check[check_tests]`, which runs `check_tests` with the two real test paths.

Acceptance criteria:
- `uv run pytest tests/skills/test_skill_creator_protocol.py -q` passes with all ten G1 cases, including `test_self_check[check_tests]`.
- Every named test exists and passes offline, and each asserts the outcome its row of section 6 states; the fake `gh` log of the end-to-end test holds only read calls from the script plus exactly one stand-in `pr create`, one commit exists on the feature branch, only the feature branch is written on `origin`, and every pr-submit call form carries `--monitor 3` or `--resume`.
- A stand-in log ending in a halt, a failure, a timeout, the round cap or no reviewer answer, or ending with no terminal event, never ends the run as complete, and after a recorded failure no pr-submit call, no `--pr` call and no new `pr-submit-<k>` folder appears on any rerun.
- `test_index_after_the_commit_keeps_unrelated_staged_work` shows that the person's staged file and an unrelated staged package are staged with the same blobs after the `--only` commit and are not in the commit, and `test_push_failed_once_then_retried_safely` shows one commit, the recorded tip on the feature branch, and the other branches of `origin` unchanged.
- The whole test file passes with `uv run pytest tests/skills/test_skill_creator_script.py -q` and `scripts/ruff.sh check` and `scripts/ruff.sh format --check` on it exit 0.

## Phase 7: Registration, documentation and final gates

## Task 19: Add the routing row and the guide row, and refresh the plugin copy of the guide

Depends on: Task 18

Serves: REQ-36 (design step 10, first part; section 9 R1 to R3).

Edit `src/superclaude/core/HOW-WE-WORK.md`: insert one routing row `new-skill` (cells exactly as section 2.1 "Routing row" gives them: intent, level 3, steps, `-`, `yes`, section `3.13`, notes) in the routing table between the markers `<!-- routing-table:v1 -->` and `<!-- /routing-table -->`, after the row that starts `| tier-validation |`; and insert one table row `Create a new skill or command` in `### 3.13 Specialist deliverables and operations`, after the row that starts `| Tier-rule validation |`, with the three cells of section 9 R2. Neither row types a branch name. Then make `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` a byte copy of the edited guide, as it is byte identical today. Add the G13 test `test_routing_row` to `tests/skills/test_skill_creator_protocol.py` (the `new-skill` row has level 3, section 3.13 and `changes_files` yes, and the 3.13 row is present).

Acceptance criteria:
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` prints nothing.
- `uv run pytest tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/identity/test_no_typed_names.py -q` passes, and the new routing row has eight cells with level `3`, section `3.13` and `changes_files` `yes`.
- The edit adds exactly two lines to the guide and no other change (`git diff --stat` for the two guide files shows two insertions each).
- The new rows name `/sc:skill-creator` with its flags and say the person merges and that a worker hands off before an unauthorized step.

## Task 20: Register the command in the routing refresh test, the release-testing catalogue and the G02 step file

Depends on: Task 19

Serves: REQ-36 (design step 10, second part; section 9 R4 to R6).

Edit `tests/recommend/test_routing_refresh.py`: insert `"skill-creator", ` between `"release-testing", ` and `"spec-panel-stoprule"` in the `_POST_REFRESH_ADDITIONS` set literal (keep `# fmt: skip`) and add "issue #1572 adds /sc:skill-creator" to the comment's list of additions. Edit `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`: in the `G02` row add `cmd:skill-creator` and `skill:sc-skill-creator-protocol` to the `covers` cell and the two paths `src/*/commands/skill-creator.md` and `src/*/skills/sc-skill-creator-protocol/**` to the `paths` cell; add no row. Edit `docs/testing/release/G02-plan-implement.md`: the same `covers` list on its `covers:` line, the two new test files in the "Covered by C1" list, a `#### skill: sc-skill-creator-protocol` Tier A entry inserted before `### Tier B`, and a `#### cmd: skill-creator` Tier C entry inserted before `#### agent: workflow-reviser`, the texts of section 9 "R6, Tier A entry" and "R6, Tier C entry".

Acceptance criteria:
- `uv run pytest tests/recommend/test_routing_refresh.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_step_files.py -q` passes, and the catalogue still has 18 group rows and 13 cross-cutting rows.
- The G02 step file's `covers:` line equals the catalogue `covers` cell, both new headings exist once each with Do, Expected result and Result, and the Tier A entry expects `6` templates.
- `scripts/ruff.sh format --check tests/recommend/test_routing_refresh.py` exits 0.

## Task 21: Add the run-folder ignore line, the change log entry and the user guide entry, then run the final gates

Depends on: Task 20

Serves: REQ-02, REQ-19, REQ-22, REQ-33, REQ-36, REQ-38, REQ-41, REQ-42, REQ-45 (design steps 10 and 11; section 9 R7 to R9 and the section 10 gates; Added: worker continuation, safe resume, extension coverage).

Covers: REQ-1572002

Edit `.gitignore`: after the `.dev/run-contracts/` line add the two lines of section 9 R7 (the comment line and `.dev/skill-creator/`). Edit `CHANGELOG.md`: under `## [Unreleased]`, before the first existing `###` heading, add the entry of section 9 R8 with the heading `### New: /sc:skill-creator creates a new command and protocol skill pair (issue 1572)` (the heading label `New:` is required by release prep). Edit `docs/user-guide/commands.md`: add the table row after the `/sc:design` row of `### 3. IMPLEMENTATION` and the new section (when to use, what it does, syntax, options, examples, who runs it with the worker and exclusive-use rules, MCP servers: none) before the heading of `/sc:analyze`, the section 9 R9 text. The developer guide is not edited. No entry types a branch name. Add the G13 test `test_gitignore_ignores_the_run_folder` to `tests/skills/test_skill_creator_protocol.py`.

This is the last task, so it also runs the gates of section 10 with the current tooling and writes one line per gate (the exact command and its exit code) to `./artifacts/t21-gates.log`: `make sync-dev`; `make verify-sync` (command activation and distribution copies agree); `make lint`; `scripts/ruff.sh check src/ tests/`; `scripts/ruff.sh format --check src/ tests/`; `make ci-check`; the targeted pytest line of section 10 gate 5 plus `tests/identity/test_no_typed_names.py`, `tests/identity/test_roles_file.py`, `tests/skills/test_primitive_dual_surface_lookup.py`, `tests/skills/test_mcp_proxy_names.py`, `tests/skills/test_model_alias_policy.py`, `tests/cli/test_install_retired_files.py` and `tests/cli/test_issue_body_templates.py`; `make test`. A failure that was present before this change is named apart and never recorded as a pass. It also writes `./artifacts/t21-added-proof.md` naming, for the worker-continuation requirement, the safe-resume requirements and the extension coverage requirement, the tests that ran and their observed results against the original need, so the final review can read the functional proof for each addition.

Acceptance criteria:
- `git check-ignore -q .dev/skill-creator/` exits 0 and `.dev/tasks` is not ignored by the new line.
- The CHANGELOG heading begins `### New:` and `uv run pytest tests/release_prep -q` passes, which exercises the heading-label rule of `scripts/release_prep.py` (`LABELS`).
- The user guide table row links to a heading anchor that exists, and the section lists the three options rows and the three examples of section 2.1.
- `./artifacts/t21-gates.log` has one line per gate with its exit code and every gate exits 0, or each failure is shown to exist on the base without this change and is listed apart.
- `./artifacts/t21-added-proof.md` lists for each of the three additions the stable requirement reference, the named tests (including `test_authorized_continuation`, `test_workers_can_start_and_transfer_within_authority`, the ownership and resume tests, `test_added_behaviour_reaches_verification`, `test_missing_addition_coverage` and `test_justified_variation_and_none`), the expected and observed values, and the result of the local both-starting-points rehearsal.
- `git status --porcelain --untracked-files=all` lists, beyond the folders that were already untracked before Task 1 (the brainstorm and issue working folders, which are recorded in `./artifacts/t01-baseline-untracked.txt`, written by Task 1), only the fifteen new files, the nine existing files of section 9, this plan's own package and the reflect output folders; no path under the `make sync-dev` mirror folders is staged or committed.
