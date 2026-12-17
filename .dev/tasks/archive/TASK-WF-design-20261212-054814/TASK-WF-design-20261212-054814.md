---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-design-20261212-054814
version: "1"
priority: Medium
created_date: "2026-12-12"
---

# Build /sc:release-prep: command, skill, read-only script, tests and registration (issue 1321)

Source: ./source.md
Goal: A person can type `/sc:release-prep [X.Y.Z] [--pr <n>]` and get the fixed prep order of the design: a thin command, a one-file skill and one read-only script `scripts/release_prep.py` (subcommands `propose` and `check`) that end every call with one `RELEASE_PREP <WORD> ... next: <text>` line, all registered in the 10 shared files the design lists, with the tests and docs that keep them true.

## Constraints

- Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration`, `staging`, `master`, `main` as a whole word). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).

## Phase 1: The read-only script scripts/release_prep.py and its tests

## Task 1: Create scripts/release_prep.py with the shared foundation

Create `scripts/release_prep.py` (new file) with a module docstring in the style of `scripts/staging_parity.py` (its docstring says the names come from `.github/branch-roles.conf`, so the script types no branch name, and it ends with one fixed line). Build only the foundation in this task: `main(argv=None) -> int` with `argparse` subparsers `propose` (`[version]`, `--pr <n>`) and `check` (`version`, `--base <ref>` or `--pr <n>`, mutually exclusive), `if __name__ == "__main__": sys.exit(main())`; a usage error exits 2.

Put every `git` and `gh` call behind one function (for example `_run(argv: list[str]) -> tuple[int, str]`) so tests can replace it. Only read calls are allowed: git verbs `fetch origin --tags`, `show`, `ls-remote`, `ls-tree`, `cat-file`, `merge-base`, `rev-parse`, `log`, `status`, `diff`, `config`, `remote get-url`; gh verbs `pr list` and `pr view` only, and every gh call carries `--repo <R>`. The script writes no file.

Add the shared pieces the later tasks use: a function that prints the one last line `RELEASE_PREP <WORD> [version=X.Y.Z] [base=<branch>] [pr=<n>] [commit=<40hex>] [token=<t>|leg=<l>] next: <exact text>` and returns the exit code (words `PROPOSED`, `PREP_IN_PROGRESS`, `PREP_PR_OPEN`, `PREP_PR_MERGED`, `CHECKED_OK`, `PREP_MERGED` exit 0; `REFUSED` and `CHECK_FAILED` exit 1); a roles reader that runs `git config -f .github/branch-roles.conf --get roles.development` (and `roles.staging`, `roles.release`) and refuses with token `no_role` when the file or a role is missing; the origin check that refuses with token `origin` when `git remote get-url origin` is not a GitHub URL or names the upstream parent `SuperClaude-Org/SuperClaude_Framework`, and otherwise derives `<R>` as `owner/repo`; version shape (`N.N.N` only, a leading `v` refused) with token `bad_version`; release tags read with `git ls-remote --tags origin`, keeping only names matching `^v[0-9]+\.[0-9]+\.[0-9]+$` (peeled `^{}` lines, `v3.9` and `archive/...` names are dropped) sorted by the three numbers, with token `tag_list_failed` when the listing fails or is empty, `not_above` when the version is not above the newest tag and `tag_exists` when the tag exists. Every refusal's `next:` is one plain sentence that names the way out.

Acceptance criteria:
- `uv run --no-project python scripts/release_prep.py --help` exits 0 and lists `propose` and `check`; a call with no subcommand or an unknown flag exits 2.
- The file imports and parses under Python 3.10 (`ast.parse(source, feature_version=(3, 10))` succeeds) and contains no `import tomllib`.
- Every refusal and every success path prints exactly one last line in the shape `RELEASE_PREP <WORD> ... next: <text>`, with the exit code of the word (0 for the six success words, 1 for `REFUSED` and `CHECK_FAILED`).
- A tag list holding `v6.9.0`, `v6.10.0`, `v3.9`, `archive/pr-682-issue-pipeline-removal` and a peeled `v6.1.0^{}` line yields `v6.10.0` as the newest release tag.
- No `git` verb outside the read list above and no `gh` verb other than `pr list` and `pr view` appears in the source, and each gh call in the source carries `--repo`.

## Task 2: Add the propose state machine to scripts/release_prep.py

Depends on: Task 1

In `scripts/release_prep.py` (created by Task 1), implement `propose [X.Y.Z] [--pr <n>]` with the exact order of reads of design section 4: roles (`no_role`), origin (`origin`), version shape (`bad_version`), tags (`tag_list_failed`, then `not_above`, then `tag_exists`), then the PR, then the tree.

The PR read comes before any test of the working tree, because after the merge the prep branch is behind development and `not_from_development` would be a false refusal. Find the prep PR by the exact title `chore(release): prepare X.Y.Z` with `gh pr list --repo <R> --state all --search '"chore(release): prepare X.Y.Z" in:title' --json number,title,state,mergeCommit` (or `gh pr view <n> --repo <R> --json state,mergeCommit,title,number` when `--pr <n>` is given). A merged PR prints `PREP_PR_MERGED pr=<n>` (more than one merged PR with the exact title is a refusal that tells the owner to pass `--pr <n>`); an open PR prints `PREP_PR_OPEN pr=<n>` with `next: merge PR <n> in GitHub (the Merge commit button), then run /sc:release-prep X.Y.Z`; an open prep PR for another version refuses `open_prep_pr`; a failed or unparseable `gh` read refuses `gh_failed`.

Then the tree refusals in this order: `role_branch` (HEAD is the development, staging or release branch itself), `not_merged_back` (the release branch is not an ancestor of development, `git merge-base --is-ancestor origin/<release> origin/<development>`), `release_pending` (the newest `## [X.Y.Z]` heading of `CHANGELOG.md` read with `git show origin/<development>:CHANGELOG.md` has no tag; the working tree is not read for it, so a prep in progress is not a pending release; the refusal prints the facts and names two exits, finish that release or a revert PR, then rerun), `dirty` (tracked changes outside the five prep paths `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md`, `src/superclaude/cli/install_retired_data.py`, and untracked files outside `.dev/`), `not_from_development` (HEAD lacks the development tip), `no_entries` (`## [Unreleased]` holds no text and no prep is in progress). The last word is `PREP_IN_PROGRESS` when the tree or HEAD already holds version X and no PR exists, else `PROPOSED`. Every word carries `version=` and `base=<development branch name read at run time>`.

With no version, `propose` also prints the facts for a proposal and picks none: the current version (the `pyproject.toml` `version =` line), the newest release tag, the counts of `### Breaking` and `### New` headings under `## [Unreleased]` with up to 20 heading lines as evidence, and three candidate versions (patch, minor, major). Its last line is `RELEASE_PREP PROPOSED ... next: /sc:release-prep X.Y.Z`. It must not turn a `### Breaking` heading into a major bump (`CHANGELOG.md` has a `### Breaking:` heading inside 6.1.0, which shipped as a minor bump from 6.0.0).

Acceptance criteria:
- Each of the fourteen refusal tokens `no_role`, `origin`, `bad_version`, `not_above`, `tag_exists`, `tag_list_failed`, `open_prep_pr`, `gh_failed`, `role_branch`, `not_merged_back`, `release_pending`, `dirty`, `not_from_development`, `no_entries` can be produced by `propose`, each with a `next:` sentence.
- With a merged prep PR present, `propose X.Y.Z` prints `PREP_PR_MERGED` even when HEAD lacks the development tip (the PR is read before `not_from_development`); with an open PR it prints `PREP_PR_OPEN` and exits 0.
- On the development branch itself `propose X.Y.Z` refuses `role_branch`, but after a merged PR is found the same call from that branch prints `PREP_PR_MERGED` (read-only rerun works from any checkout).
- An untracked folder under `.dev/` does not make the tree `dirty`; a tracked change to a file outside the five prep paths does.
- `propose` with no version prints the facts and three candidates, picks none, and ends with the `PROPOSED` line whose `next:` names `/sc:release-prep X.Y.Z`.

## Task 3: Add the check subcommand with its eight legs to scripts/release_prep.py

Depends on: Task 2

In `scripts/release_prep.py`, implement `check X.Y.Z [--base <ref> | --pr <n>]`. It runs eight named legs and prints one line `CHECK <leg> pass|fail` per leg (the matching lines are printed for the `notes` leg), then the last line: `RELEASE_PREP CHECKED_OK ...` when every leg passes, `RELEASE_PREP CHECK_FAILED ... leg=<first failing leg> next: <text>` otherwise (exit 1). The legs:

- `version_format`: X is `N.N.N` and above the newest release tag by numeric sort.
- `version_files`: `pyproject.toml` (the `version = "X.Y.Z"` line, read by pattern) and `src/superclaude/__init__.py` (`__version__`) both equal X, and the newest changelog section heading is `## [X.Y.Z]`.
- `unreleased_empty`: `## [Unreleased]` holds no text.
- `section_ok`: exactly one `## [X.Y.Z]` heading and its section is not empty.
- `entries_kept`: every line under `## [Unreleased]` at the base is found under `## [X.Y.Z]` now, ignoring the release-notes link line; the base is `--base <ref>`, or the first parent of the merge commit when `--pr` is given.
- `tag_absent`: the tag `vX.Y.Z` is not listed; a failed or empty tag listing is a failure, not "absent".
- `source_tags`: `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` holds the newest release tag.
- `notes`: `docs/releases/vX.Y.Z.md` exists and holds no template token (`X.Y.Z`, `YYYY-MM-DD`, bracketed capitals such as `[TITLE]`); the matching lines are printed so a legitimate `X.Y.Z` in prose is easy to clear.

With `--pr <n>` the PR must be merged (else a refusal) and every leg reads the tree of its merge commit with `git show <sha>:<path>`, because pr-submit may have pushed review fixes after the early check. On a full pass with `--pr`, the last line is `RELEASE_PREP PREP_MERGED version=X.Y.Z pr=<n> commit=<40hex> next: /sc:release-testing --commit <sha>` (the sha is printed only on a pass). A failing leg on `--pr` carries the `next:` text "fix on a fresh branch from the development tip, open the fix PR with /sc:pr-submit --monitor 3, merge it, then run /sc:release-prep X.Y.Z --pr <the fix PR number>". Without `--pr`, the working tree is read.

Acceptance criteria:
- A tree that satisfies all eight legs prints `CHECKED_OK` (no `--pr`) or `PREP_MERGED` with `commit=<40hex>` and the `next: /sc:release-testing --commit <sha>` text (`--pr`), exit 0; each leg has an input that makes it the first failing leg and prints `CHECK_FAILED` with `leg=<that leg>`, exit 1.
- With `--pr`, every file read goes through `git show <merge sha>:<path>` and the working tree is not read; a PR that is not merged is refused.
- A line present under `[Unreleased]` at the base and absent under `[X.Y.Z]` fails `entries_kept`; a notes file containing `YYYY-MM-DD` fails `notes` and prints the matching line.
- The file still holds no `import tomllib`, no git or gh verb outside the read list of Task 1, and still parses under Python 3.10; the whole file is about 130 to 160 lines (record the real line count in Task 15, the design marks this size UNVERIFIED).

## Task 4: Add stub-based tests for the foundation and propose

Depends on: Task 2

Create `tests/release_prep/` (new folder) with `test_propose.py` (and a small `conftest.py` or helper if needed). Load the script the way `tests/merged_pr_log/test_merged_pr_log.py` does (an `importlib` spec from the file path, lines 23 to 30 of that file) and replace the script's single git and gh call function with a stub that answers from a table of fake outputs, so no real git or gh runs. Pin: one test per refusal token of `propose` (fourteen tokens listed in Task 2); the tag-sort case (`v6.10.0` above `v6.9.0` with `v3.9` and `archive/...` tags listed); the order of reads (a merged PR is found before `not_from_development` is tested, and `release_pending` reads the development branch's changelog through `git show`, not the working tree); the `role_branch` case (refused on the development branch, but a read-only rerun after a merged PR works); the `dirty` case (an untracked `.dev/` folder is not dirty); `PREP_IN_PROGRESS` after a first edit (the tree holds version X, no PR); a failed tag listing is a stop (`tag_list_failed`); `propose` with no version prints facts and candidates and picks none.

Acceptance criteria:
- `uv run pytest tests/release_prep/test_propose.py -v` passes with about 17 tests or more, and each of the fourteen refusal tokens has its own named test.
- Deleting the order of reads (testing `not_from_development` before the PR read) makes the order test fail, shown by the test body asserting the stub's call order.
- The tests run no real `git` or `gh` and write no file outside pytest's temporary folder.

## Task 5: Add tests for check and the cross-cutting rules of the script

Depends on: Task 3, Task 4

In `tests/release_prep/test_check.py` and `tests/release_prep/test_script_rules.py` (new files, same loader and stub as Task 4), pin: one passing and one failing case per `check` leg (eight legs of Task 3) with the stub returning fake file text; `check --pr` runs every leg on the merge commit and prints the sha only on a pass; the `CHECK_FAILED` line after a merge carries the fix-PR `next:` text; the last line has the fixed shape for every word (one parametrised test over `PROPOSED`, `PREP_IN_PROGRESS`, `PREP_PR_OPEN`, `PREP_PR_MERGED`, `CHECKED_OK`, `PREP_MERGED`, `REFUSED`, `CHECK_FAILED` with the exit codes of Task 1); a Python 3.10 test (`ast.parse(source, feature_version=(3, 10))` succeeds and the source has no `tomllib` import); a no-branch-name test (the script text holds none of `integration`, `staging`, `master`, `main` as a whole word); a read-only test (the source holds no `git` verb outside fetch, show, ls-remote, ls-tree, cat-file, merge-base, rev-parse, log, status, diff, config, remote and no `gh` verb outside `pr list` and `pr view`, and every `gh` call carries `--repo`). Add one fixture test that feeds a prep tree to a copy of the three conditions of release-testing's `check` line 4 (version files agree, the newest changelog section is X, `[Unreleased]` is empty), written inline in the test; the real line-4 test joins when `promote.sh` exists.

Acceptance criteria:
- `uv run pytest tests/release_prep -v` passes, about 25 tests in all across the three test files.
- Each leg test fails when the leg's rule is removed from the script (checked by the test asserting the leg name in the printed `CHECK` line for a bad input).
- The no-branch-name test and the read-only test fail if a literal `master` or `git push` is added to `scripts/release_prep.py`.

## Phase 2: The command and the skill

## Task 6: Write the one-file skill src/superclaude/skills/sc-release-prep-protocol/SKILL.md

Depends on: Task 3

Create `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` (new; the only file of the new folder; at most 80 lines; follow the shape of `src/superclaude/skills/sc-closeout-protocol/SKILL.md` and its fixed-result handling, not its size). Frontmatter: `name: sc:release-prep-protocol` (the folder name ends in `-protocol`, which `make lint-architecture` checks), `description`, `allowed-tools: Read, Write, Edit, Bash, Skill`. Sections: an intro (the command has validated the arguments; what the skill does and where it stops); `## Repository and GitHub call rules`; `## Waves`; `## Return contract`; `## Error handling`; `## Will Do`; `## Will Not Do`.

Waves (design section 3):
- Wave 0 Intake: `scripts/release_prep.py` exists at the top of the checkout (else STOP `E-NO-SCRIPT`: "`/sc:release-prep` runs only inside an IronClaude checkout that has `scripts/release_prep.py`"); `origin` resolves and is GitHub (STOP `E-NO-ORIGIN`); `gh auth status` (STOP `E-GH-AUTH`, before any other call). Nothing is written.
- Wave 1 State: run `uv run --no-project python scripts/release_prep.py propose [X.Y.Z]`, read only its last line and route by its word: `REFUSED` prints the line and stops; `PROPOSED` with no version names one version with its reason and prints `next: /sc:release-prep X.Y.Z`; with a version go to Wave 2; `PREP_IN_PROGRESS` goes to Wave 2; `PREP_PR_OPEN` stops with the line; `PREP_PR_MERGED` goes to Wave 4.
- Wave 2 Edit: run the release page's prep items in the page's order (precondition, version places, changelog cut, release notes from the template, retire data), by title, skipping an item whose result is already on disk (print `already_final`); then run `check X.Y.Z --base origin/<base>` where `<base>` is the `base=` value of the last line; on `CHECK_FAILED leg=<l>` repair that leg and run `check` again, at most 2 repairs, then STOP `E-CHECK` naming the leg; only then run the stage line `git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py` and the commit line `git commit -m "chore(release): prepare X.Y.Z"`. The `check` line must come before the line that stages and commits.
- Wave 3 PR: run `/sc:pr-submit --monitor 3 --head <branch> --base <base> --title "chore(release): prepare X.Y.Z"` through the Skill tool (normal, not frozen), then read `propose X.Y.Z` once more; its `PREP_PR_OPEN pr=<n>` line is the result. The skill says "Prep stops here: merge the PR, then run the next: line" and never runs a later page item.
- Wave 4 After the merge: `check X.Y.Z --pr <n>` (the number `propose` printed, or the `--pr` the owner typed); print the line, which ends `next: /sc:release-testing --commit <sha>` on a pass.

Return contract: one line printed last also after a stop, the script's last line unchanged, or `RELEASE_PREP STOPPED code=<E-...> next: <one sentence>` for a stop of Wave 0 or `E-CHECK`; above it at most three plain sentences. Error handling table: the stop codes `E-NO-SCRIPT`, `E-NO-ORIGIN`, `E-GH-AUTH`, `E-CHECK`; a `REFUSED` line is not a stop of the skill; `PREP_PR_OPEN` result; `CHECK_FAILED` after the merge prints the fix-PR text; pr-submit ending with no PR leaves the next run to Wave 2. Will Do: read state before any write, edit exactly five paths, run `check` before stage and commit, open the PR only through pr-submit, stop at the owner's hand merge, print the last line. Will Not Do (phrased without the `git ` or `gh ` prefix): never pushes, merges, tags, approves or uses `--admin`; never runs a step of the page after the prep stop line or any `/sc:release*` command; never picks the version by a heading rule; never makes a worktree or a checkout; never posts to GitHub except through pr-submit; never asks the owner a question; never edits a file outside the five paths.

Acceptance criteria:
- The file is at most 80 lines, is the only file under `src/superclaude/skills/sc-release-prep-protocol/`, has the three frontmatter keys above and the sections `## Error handling`, `## Will Do` and `## Will Not Do`.
- It contains the sentence "Prep stops here", names the five paths exactly, and the line holding `check` comes before the line that holds the staging and commit lines.
- Backticked `/sc:` tokens in the Waves section are only `/sc:pr-submit` and `/sc:release-prep`; it names no real branch name and no `src/superclaude/` path; it has no em dash and no en dash.
- `make lint-architecture` passes with the new folder.

## Task 7: Write the thin command src/superclaude/commands/release-prep.md

Depends on: Task 6

Create `src/superclaude/commands/release-prep.md` (new; at most 70 lines), modelled on `src/superclaude/commands/closeout.md` (thin command, usage, STOP rules before activation). Frontmatter: `name: release-prep`, `version: "1.0.0"`, `description`, `category: workflow`, `complexity: standard`, `mcp-servers: []`, `personas: [analyzer]`, `argument-hint: "[X.Y.Z] [--pr <n>]"`, and no `model:` key (`tests/skills/test_model_alias_policy.py` allows aliases only). Sections in closeout's order: a two-paragraph summary (what it does; "for a person, never a worker"); `## Triggers` (explicit only); `## Usage`; `## Options` (two rows: `[X.Y.Z]` optional, no version means a read-only proposal; `--pr <n>` optional, the number of a prep PR whose title is not the fixed one); `## STOP rules` (print the usage block and stop with no write for: a version that is not `N.N.N` (a leading `v` is refused), `--pr` with no version, an unknown flag, a flag with no value, a repeated flag), placed before `## Activation`; `## Examples`; `## Outputs` (the script's last line, printed last also after a stop); `## Boundaries` with `**Will:**` and `**Will Not:**` lists equal in meaning to the skill's Will Do and Will Not Do; a blocking `## Activation` that names `> Skill sc:release-prep-protocol` with the skill's installed copy (`skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder), the way the Activation section of `closeout.md` names its two copies; `## Related Commands` (`/sc:release-testing` starts after the prep merge, `/sc:release` tags, `/sc:post-release` follows the tag, `/sc:release-split` is planning only and is not this one). No `## Unattended mode` section and no `src/superclaude/` path.

Acceptance criteria:
- The file is at most 70 lines, has the frontmatter keys above and no `model:` key, and `## STOP rules` appears before `## Activation`.
- It says the command is for a person and is never dispatched as a worker, and has no `## Unattended mode` heading and no `src/superclaude/` text.
- `make lint-architecture` passes with the new command.

## Task 8: Add tests/skills/test_release_prep_protocol.py

Depends on: Task 6

Create `tests/skills/test_release_prep_protocol.py` (new), modelled on `tests/skills/test_closeout_protocol.py`, reading the real `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`. Pin: frontmatter `name` and `allowed-tools`; the sections `## Will Do`, `## Will Not Do` and `## Error handling`; at most 80 lines; the folder holds exactly one file; the stop codes in the Error handling table equal the stop codes used in the text; `test_check_runs_before_commit` (the line that runs `check` comes before the line that stages and commits, the one test that can fail for the real risk of a skipped check); the text names the sentence "Prep stops here"; the only backticked `/sc:` tokens in the Waves section are `/sc:pr-submit` and `/sc:release-prep`; it names no real branch name (`integration`, `staging`, `master`, `main`) and no `src/superclaude/` path.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_prep_protocol.py -v` passes.
- Moving the stage line above the `check` line in SKILL.md makes `test_check_runs_before_commit` fail.

## Task 9: Add tests/commands/test_release_prep_command.py

Depends on: Task 7

Create `tests/commands/test_release_prep_command.py` (new), modelled on `tests/commands/test_closeout_command.py` (its tests: frontmatter fields, options table, STOP rules before Activation, line cap, Activation names the skill, no Unattended section, no source tree path, boundaries equal to the skill's Will Do and Will Not Do). Keep only the pins that apply to release-prep: frontmatter (`name`, `argument-hint`, no `model:`); the options table lists exactly `[X.Y.Z]` and `--pr`; `## STOP rules` before `## Activation`; at most 70 lines; the Activation section names `Skill sc:release-prep-protocol` and both skill paths; no `## Unattended mode` heading; the "never a worker" sentence is present; no `src/superclaude/` path; the Will and Will Not bullets match the skill's. Do not copy the closeout plugin-mirror test: this command has no plugin mirror.

Acceptance criteria:
- `uv run pytest tests/commands/test_release_prep_command.py -v` passes.
- Removing the `## STOP rules` heading, or adding a `## Unattended mode` heading, makes a test fail.

## Phase 3: The never-as-worker list and the write-verb audit

## Task 10: Add /sc:release-prep to the never-as-worker list in the three places and the test pins

Depends on: Task 7

Add `/sc:release-prep` to the never-as-worker list in the places that must change together: the line starting `- **Never-as-worker list**:` in `src/superclaude/core/WORKER-CONTRACT.md` (keep the list on that one line; insert `` `/sc:release-prep` `` between `` `/sc:pm` `` and `` `/sc:sweep` ``, so the sentence reads `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:release-prep`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` ...); the mirror sentence at the line starting `- The never-as-worker list (` in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (near line 991); and in `tests/skills/test_worker_contract.py` the `NEVER_AS_WORKER` tuple (add `"/sc:release-prep"`) and the pinned sentence in `RULE_PHRASES["never-as-worker"]` (the two string lines near lines 89 and 90), which must change together with the contract line because `test_contract_states_rule` compares them. Leave the second row `full-submit-exception-never-as-worker` and the other tests that read the list line untouched.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -k "never_as_worker or contract_states_rule" -v` passes, including the parametrised removal test `test_never_as_worker_check_fails_when_command_removed`, which now also runs for `/sc:release-prep`.
- The list stays on one line (`_check_never_as_worker` asserts it) and the sentence in `WORKER-CONTRACT.md`, the developer guide line and `RULE_PHRASES` carry the same order of names.
- `make verify-sync` passes after `make sync-dev`.

## Task 11: Classify the write-verb lines of the new skill and command in test_worker_contract.py

Depends on: Task 10

The write-verb audit in `tests/skills/test_worker_contract.py` (`AUDIT_ROOTS` covers the skills, commands and agents folders; `_check_all_classified` fails on any hit not keyed in `WRITE_VERB_CLASSIFICATION`) will report the lines of `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` and `src/superclaude/commands/release-prep.md` that hold `git add`, `git commit`, `git push`, `gh pr` or `gh api`. Run the audit, then add one row per reported hit to `WRITE_VERB_CLASSIFICATION`, keyed `(repo-relative path, verbs, stripped line)` with the value `("never-worker", <reason>)` where the reason is a module constant in the style of `_CLOSEOUT_REASON`, for example "/sc:release-prep is on the never-as-worker list; its stage and commit lines run only in a person's session and the skill never pushes or merges". The design expects about 2 rows (the stage line and the commit line); record the real count. Prose lines that forbid a verb should be reworded in Task 6 or 7 to drop the prefix instead of getting a row, unless a row is simpler.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes with no unclassified write-verb hit and no stale row for the new files.
- Every new row uses the category `never-worker` or `read-only` as the file's `_CATEGORY_RE` allows, with a non-empty reason.

## Phase 4: Routing guide, user docs and changelog

## Task 12: Register the command in HOW-WE-WORK.md, its plugin copy and the two routing tests

Depends on: Task 7

Add one row for `/sc:release-prep` to the Other-commands table of `src/superclaude/core/HOW-WE-WORK.md` (between `<!-- other-commands:v1 -->` and `<!-- /other-commands -->`; the closeout row is near line 297). The row, in plain English, says: prepare a release before testing (`/sc:release-prep [X.Y.Z]`; with no version it only proposes one): it runs the release page's prep items in a fixed order, runs the early check, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at the owner's hand merge; it is not `/sc:release-split` (planning only); the order is prep, `/sc:release-testing`, `/sc:release`, `/sc:post-release`; for a person, never a worker. Copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (`cp`, then `cmp`; `tests/commands/test_routing_plugin_parity.py` pins the equality). In `tests/core/test_how_we_work_routing_table.py` add `"sc:release-prep"` to `_OTHER_COMMANDS` (the set near line 27; `test_other_commands_membership_and_live_references` compares it to the table members and checks the command file exists). In `tests/recommend/test_routing_refresh.py` add `"release-prep"` to `_POST_REFRESH_ADDITIONS` (the set near line 37; the test near line 662 fails without it). Do not touch `src/superclaude/core/CLAUDE.md` (the level table does not change) or `tests/recommend/fixtures/routing_refresh_cases.json`.

Acceptance criteria:
- `uv run pytest tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/commands/test_routing_plugin_parity.py -v` passes.
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` prints nothing.
- The new row is plain English with no em dash or en dash and names `/sc:release-testing`, `/sc:release` and `/sc:post-release` in order.

## Task 13: Document the command in docs/user-guide/commands.md and flags.md

Depends on: Task 7

In `docs/user-guide/commands.md`: update the command count sentence on line 11 ("`master` ships 38 commands ...") the way that line is written, so it stays true for a tree that contains `/sc:release-prep` (the count goes up by one and the new command joins the list of commands added after the `v6.1.0` tag); add an index row beside the closeout row (near line 107) with the command, a one-line purpose, the file `release-prep.md` and "Yes (edits five files, commits on the current branch, and opens a pull request through /sc:pr-submit)"; and add a section `### /sc:release-prep - Prepare a Release` in the pattern of the closeout section (near line 391 to 431): purpose, usage `/sc:release-prep [X.Y.Z] [--pr <n>]`, an options table, examples (`/sc:release-prep`, `/sc:release-prep 6.2.0`, `/sc:release-prep 6.2.0 --pr 1400`), what the last line means (the eight words), that it stops at the owner's hand merge, and a Related line (`/sc:release-testing`, `/sc:release`, `/sc:post-release`). In `docs/user-guide/flags.md` add a short table `### Release-Prep Command Flags (/sc:release-prep)` after the closeout flags table (near line 251 to 259) with the two arguments `[X.Y.Z]` and `--pr`, and the sentence that there is no dry-run, yes or unattended option because no argument is the dry run.

Acceptance criteria:
- `docs/user-guide/commands.md` holds the index row and the section for `/sc:release-prep`, and line 11's count reads one higher than before.
- `docs/user-guide/flags.md` holds the new table and nothing else changed in it.
- The new text has no em dash and no en dash.

## Task 14: Add the unreleased changelog entry

Depends on: Task 7

In `CHANGELOG.md`, directly under `## [Unreleased]` (line 5 at read time), add a subsection `### New command: /sc:release-prep and the sc-release-prep-protocol skill (issue 1321)` in the style of the neighbouring `### New command-line group: ...` entries, with two or three plain-English bullets: what the command does (runs the prep phase of a release in a fixed order, runs an early check, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at the owner's hand merge), that the read-only script `scripts/release_prep.py` has the subcommands `propose` and `check` and ends every call with one `RELEASE_PREP <WORD> ... next: <text>` line, and that the command is never a worker and joins the never-as-worker list. Keep every other entry under `## [Unreleased]` in place.

Acceptance criteria:
- The new subsection sits first under `## [Unreleased]` and every previous subsection is still present and unchanged.
- The text has no em dash and no en dash.

## Phase 5: Hand-over record and regression gate

## Task 15: Write the results of the open checks and the follow-ups into .dev/issues/1321/progress.md

Depends on: Task 5, Task 8, Task 9, Task 11, Task 12, Task 13, Task 14

Run `make sync-dev` and `make verify-sync`, then the regression gate `make lint` and `uv run pytest tests/core tests/commands tests/skills tests/recommend tests/release_prep`, fix anything the new files caused, and record the results in `.dev/issues/1321/progress.md` (the file already exists with a log and a table of ten items; fill the table's Result column, do not delete earlier lines). Items of design section 17 to settle and record, each with how it was checked: the real line count of `scripts/release_prep.py` against the design's 130 to 160; the result of `gh pr list --repo IronbellyOrg/IronClaude --state all --search '"chore(release): prepare 6.1.0" in:title' --json number,title,state,mergeCommit` and `gh pr view 657 --repo IronbellyOrg/IronClaude --json mergeCommit,state,title` (PR 657 is the merged 6.1.0 prep PR; read only); whether `/sc:pr-submit` accepts a branch made by Orca as its head (read the `sc-pr-submit-protocol` skill's `SKILL.md` and its refs from the user's `.claude` folder; report UNVERIFIED if only a run can settle it); whether Orca can name a prep worktree before an issue number exists (read `orca worktree create --help` output only; create nothing); whether the release-testing `templates/result.md` has a `next:` key (read the sibling release-testing worktree design or template if it is on disk, else UNVERIFIED); how many write-verb rows the skill needed (from Task 11); whether the "## Generator-Constraint Considered" section applies (the workflow `.github/workflows/contract3-generator-constraint-lint.yml` selects only `**/gates.py`, `**/structural_checkers.py` and `**/*_validator.py`, so the new script is not selected, and no new file matches those names); whether a scan of typed branch names reaches `scripts/` (search `.github/workflows` and `tests` for such a scan and report what was found); and that the Skill-tool window question stays UNVERIFIED unless a run shows it. Then add a `Follow-ups, not made here` section listing the edits of design section 10 (release-testing design edits 1 to 4, release design edits 1 to 6, the post-release conflict table, and the acceptance and Out-of-Scope edits to issues 1267 and 1269) so the owner can open them.

Acceptance criteria:
- `.dev/issues/1321/progress.md` has a result for each of the ten rows (no row left as "not yet") and a section `Follow-ups, not made here`.
- The regression gate result is written in the file: `make verify-sync`, `make lint`, and the pytest paths named above, each with pass or the exact failing test names.
- `git status` shows no staged path under `.claude/` and `.dev/tasks/` is the only `.dev` folder staged.
