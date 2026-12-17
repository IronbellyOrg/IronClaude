05fb4fe1f2fa6cda3402e0387d80fe7bd4da1118
Review one task for spec compliance.

Task brief: ## Task 9: Make the prep skill and command run the docs update through `DOCS_SYNC`

Depends on: Task 1, Task 6, Task 8

Sections 3 and 5.2 (skill, ref and command rows), B-3 of the Revision 1 section and test group 7.1 (cross-skill file, cases 1 to 5 and 9). Edit `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`: intro, the call rules, a new "Shared skill parameters" section after the call rules holding the `DOCS_SYNC` and `DOCS_SYNC_ARGS` table of section 3.1 (outside `## Waves`), Wave 1 (`state=committed` runs the check and then goes to the docs update; that check is `check X.Y.Z --base origin/<base> --docs` when `git diff --cached --name-only` lists a path other than the five prep paths and task files, and the plain check otherwise, so a rerun after `E-DOCS-COMMIT` or after a failed `--docs` check does not stop at `E-CHECK`; `state=synced` runs the same check and goes to Wave 3), Wave 2 (six new bullets after the commit bullets: run `propose` again and read the `protect:` line; set `<anchor>` to `git rev-parse HEAD` and run `DOCS_SYNC` with `DOCS_SYNC_ARGS` through the Skill tool, reading back only `status` and `report_path`; `git diff --quiet HEAD -- <the five paths>`; stage and run `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base> --docs`; commit with `git commit -m "docs(release): sync the docs of X.Y.Z" -- <paths>`; run `propose` and print any `REFUSED` line as the result), the error table (three new rows `E-SYNC`, `E-PROTECT`, `E-DOCS-COMMIT` with the `next:` sentences of section 3.3, a `state=synced` row, the reworded `E-COMMIT` and `E-SUBMIT` rows), Will Do and Will Not Do. The Waves name only `DOCS_SYNC` and `DOCS_SYNC_ARGS`, never post-release or a branch name, and the first `git add` and `git commit -m` lines stay the five-path line and the prep commit line. If Task 1's verdict says so, add `Task` to the frontmatter `allowed-tools` line. Edit `refs/prep-items.md` (the `scope` paragraph and one sentence under Part 2) and `src/superclaude/commands/release-prep.md` (the intro, the Outputs paragraph and code list, Boundaries equal to the skill's bullets, the Related Commands rows). Update `tests/skills/test_release_prep_protocol.py` (the stop-code set; the `allowed-tools` assert at `:41` if it changes), `tests/skills/test_release_prep_recovery.py` (the pin check `pin_problems` at `:153` and the counts at `:155`, `:187` and `:319` expect exactly three worker-contract pins and must learn five; the Wave 1 routing pins around `:280-307`; the `E-COMMIT` row pin), `tests/commands/test_release_prep_command.py`, `tests/skills/test_worker_contract.py` (two new `never-worker` rows keyed by the exact text of the docs stage line and the docs commit line) and add cross-skill cases 1 to 5 and 9 to `tests/skills/test_release_prep_runs_post_release.py`, including a case that pins the `--docs` check on the Wave 1 `state=committed` route when docs paths are staged. Read every one of these files before editing.

Acceptance criteria:
- The skill text holds the parameter table with default `/sc:post-release` only in the parameter section, none of `post-release`, `--anchor`, a workstream, a manifest field or a branch name inside `## Waves`, the order prep commit, `DOCS_SYNC`, byte-diff line, docs stage line, `--docs` check, docs commit line, final `propose`, then Wave 3, and the three new stop codes with their `next:` sentences naming the report path or "no report was written" in the skill and the command.
- Will Not Do no longer bans post-release, forbids printing a command for a person in place of `DOCS_SYNC`, and Will Do names the docs update; the command's Boundaries equal the skill's bullets.
- A rerun after `E-DOCS-COMMIT` (docs staged) is routed by Wave 1 to the `--docs` check, not the plain check, and a case pins it.
- `uv run pytest tests/skills/test_release_prep_protocol.py tests/skills/test_release_prep_recovery.py tests/commands/test_release_prep_command.py tests/skills/test_worker_contract.py tests/skills/test_release_prep_runs_post_release.py -v` passes; the only backticked slash command in the Waves is still `/sc:pr-submit`; the skill still holds only the two pinned `src/superclaude/` paths, no `integration` or `master` word and no em or en dash; the new cases fail on the unchanged text.
- `allowed-tools` matches the Task 1 verdict.
- Cross-skill parity case: every folder in `PROTECTED_DIRS` of `scripts/release_prep.py` is printed on the `protect:` line (asserted against the script's own output) and the prep skill holds no path list of its own.

AC ids (in source order):
T9.AC1: The skill text holds the parameter table with default `/sc:post-release` only in the parameter section, none of `post-re
T9.AC2: Will Not Do no longer bans post-release, forbids printing a command for a person in place of `DOCS_SYNC`, and Will Do na
T9.AC3: A rerun after `E-DOCS-COMMIT` (docs staged) is routed by Wave 1 to the `--docs` check, not the plain check, and a case p
T9.AC4: `uv run pytest tests/skills/test_release_prep_protocol.py tests/skills/test_release_prep_recovery.py tests/commands/test
T9.AC5: `allowed-tools` matches the Task 1 verdict.
T9.AC6: Cross-skill parity case: every folder in `PROTECTED_DIRS` of `scripts/release_prep.py` is printed on the `protect:` line
Global constraints: - `./source.md` is the spec: sections 0 to 11 of the design plus a "Revision 1" section at its end that wins where it differs. A reference such as "section 5.2" means a section of that file. Line numbers in it are from `origin/integration` at acc38359b and are re-read in the live file before any edit relies on them.
- Edit only tracked repository files: skills, commands, refs, templates and scripts under `src/superclaude/`, `scripts/release_prep.py`, `docs/`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `README.md`, `CHANGELOG.md`, and tests under `tests/`. Never edit or stage a generated `.claude/` copy, except Task 1's one retry, restored with `make sync-dev` (finding N3): after editing `src/superclaude/` run `make sync-dev`, then `make verify-sync`. Never edit anything under the user's `~/.claude/` folder.
- Installed skill and command text never types a literal branch name (`integration`, `master`, `main`), never names a `src/superclaude/...` path (the prep skill's two pinned paths are the only exception), and prints no command for a person to run post-release. New or edited lines hold no em dash or en dash; untouched lines of the post-release command, skill, refs and templates keep theirs, and the staging guardrail line of the post-release skill is a worker-contract key (`tests/skills/test_worker_contract.py:3869-3871`) kept word for word.
- Every test of a new behavior is run first on the unchanged code and seen to fail (save the failing output under `./artifacts/t<N>-red.log`). A case that already passes on today's code (for example a usage error argparse already gives) is a regression guard: it is labelled as one and is not recorded as failing first. A new test reads only files tracked in the pull request, never `.dev/`. No test or text adds a size, line-count or file-count limit.
- Read each existing test file named in a task before editing it; a test that pins old wording changes deliberately with the new contract.
- Use UV for Python (`uv run pytest ...`). Do not use `rm`. Python helper scripts keep the read-only rules they have today (the same git read verbs).
- Text written for people names things by what they are and never by a bare issue or pull request number.
- Nothing in this build is a real release run, and nobody merges the pull request. The model run of `/sc:release-prep` on a scratch repository is an after-merge handoff: the build records it as a handoff in `.dev/issues/1374/progress.md` and does not run it. The final report and the pull request body list what is not proven: nested helper agents beyond the dry run, run time and permission prompts, install by tag name, and real install evidence (which only release testing's own rows give).
- End gates, run once after the last task and compared against a clean checkout of `origin/integration` made with `git worktree add` under a `mktemp -d` folder: `uv run pytest tests/release_prep tests/skills/test_release_prep_protocol.py tests/skills/test_post_release_base_branch.py tests/commands/test_release_prep_command.py tests/docs/test_release_procedure.py -v`, `uv run pytest tests/skills/test_release_testing_e2e_install.py -v` (report skips; never call it a real install proof), `make test`, `make lint`, `make sync-dev` then `make verify-sync`, `make verify-deps`, `make lint-architecture`, and `git diff --check`.
- One pull request into the development branch through `/sc:pr-submit --monitor 3`, never a hand-made `gh pr create`, never stacked on another pull request.
- Task 10 removed 17 Dec 9:45 AM Central by the coordinator: its scratch-clone setup failed review twice (R1, then F1 and F2); the two script changes it proved are covered by the unit tests of Tasks 7 and 8, and stage 6 runs the real /sc:release-prep on a scratch repository after the merge. Later tasks were renumbered down by one (the release-testing task is now Task 10).
Start sha: 05fb4fe1f2fa6cda3402e0387d80fe7bd4da1118
Diff against the start snapshot: diff --git a/src/superclaude/commands/release-prep.md b/src/superclaude/commands/release-prep.md
index 7d9e4f318..1ba09b67b 100644
--- a/src/superclaude/commands/release-prep.md
+++ b/src/superclaude/commands/release-prep.md
@@ -11,7 +11,7 @@ argument-hint: "[X.Y.Z] [--pr <n>]"
 
 # /sc:release-prep: Prepare a Release
 
-`/sc:release-prep X.Y.Z` runs the first phase of a release in a fixed order, so a skipped step cannot reach the test round. A read-only script reports where prep stands (nothing started, in progress, a pull request open or merged) and checks the result against nine named legs (the ninth, the scope leg, reads the index before the commit and, after the merge, the paths the merge changed). The skill runs the release page's prep items, runs the check before it commits, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at your hand merge.
+`/sc:release-prep X.Y.Z` runs the first phase of a release in a fixed order, so a skipped step cannot reach the test round. A read-only script reports where prep stands (nothing started, in progress, a pull request open or merged) and checks the result against nine named legs (the ninth, the scope leg, reads the index before the commit and, after the merge, the paths the merge changed). The skill runs the release page's prep items, runs the check before it commits, makes one commit `chore(release): prepare X.Y.Z`, then runs the docs update itself, so the release docs and install scripts are brought up to date before the merge and with no tag needed. It checks that the docs update left the five prep files as they were, makes a second commit `docs(release): sync the docs of X.Y.Z`, opens ONE prep pull request through `/sc:pr-submit --monitor 3` and stops at your hand merge. It never prints a command for you to run for the docs.
 
 With no version it only proposes one and writes nothing. With the version typed, the rerun after the merge checks the merge commit and prints the next command with its commit sha; with no version it prints the version and pull request number to check and stops. `/sc:release-prep` is for a person, never a worker.
 
@@ -37,7 +37,7 @@ Print the usage block and stop, with no write, for: a version that is not `N.N.N
 ```
 
 ## Outputs
-One line, printed last and also after a stop: `RELEASE_PREP <WORD> ... next: <text>`. The words are PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN, PREP_PR_MERGED, CHECKED_OK, PREP_MERGED, REFUSED and CHECK_FAILED, or STOPPED when the skill stops itself. Above it, at most three plain sentences say what was done and what you do next.
+One line, printed last and also after a stop: `RELEASE_PREP <WORD> ... next: <text>`. The words are PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN, PREP_PR_MERGED, CHECKED_OK, PREP_MERGED, REFUSED and CHECK_FAILED, or STOPPED when the skill stops itself. The `state` field of the `PREP_IN_PROGRESS` line is `committed` (the prep commit exists and the docs commit does not) or `synced` (both exist). Above it, at most three plain sentences say what was done and what you do next.
 
 A STOPPED line reads `RELEASE_PREP STOPPED code=<code> next: <text>`, with one of these codes:
 - `E-BAD-ARGS`: bad arguments reached the skill directly.
@@ -46,23 +46,27 @@ A STOPPED line reads `RELEASE_PREP STOPPED code=<code> next: <text>`, with one o
 - `E-GH-AUTH`: `gh` is not signed in.
 - `E-NO-LINE`: the script printed no `RELEASE_PREP` line.
 - `E-CHECK`: a check leg still fails after two repairs, or no edit can repair it.
-- `E-COMMIT`: the commit was refused, or a hook changed files.
+- `E-COMMIT`: the prep commit was refused, or a hook changed files.
+- `E-SYNC`: the docs update did not finish. next: the docs update did not finish; read its report at `<report_path>` (or: no report was written), fix what it names, then run `/sc:release-prep X.Y.Z` again: the rerun starts the docs update again over the files it left
+- `E-PROTECT`: the docs update changed a file prep owns, or its check failed a leg. next: the docs update changed what prep protects: `<path or leg>`; its report is at `<report_path>` (or: no report was written); discard that change (restore a changed file from the prep commit, remove a new file), then run `/sc:release-prep X.Y.Z` again
+- `E-DOCS-COMMIT`: the docs commit was refused, or a hook changed files. next: the prep commit stands and the docs are staged; fix what the hook names and commit them with the title `docs(release): sync the docs of X.Y.Z`, or run `/sc:release-prep X.Y.Z` again; the docs update's report is at `<report_path>` (or: no report was written)
 - `E-SUBMIT`: there is no head branch, or pr-submit did not start or ended with no pull request.
 
 ## Boundaries
 **Will:**
 - Read the state before any write and print the script's last line.
-- Edit the five paths and nothing else.
+- Edit the five paths and nothing else; the docs update goes through `DOCS_SYNC`.
 - Run the check before it stages and commits.
+- Run the docs update once, through `DOCS_SYNC`, after the prep commit and before the pull request, and commit what it wrote as a second commit.
 - Open the prep pull request only through pr-submit.
 - Stop at the owner's hand merge.
 
 **Will Not:**
 - Push, merge, tag, approve or use `--admin`; pr-submit pushes the prep branch and the owner merges.
-- Run a step of the page after the prep stop, or any release testing, release or post-release command.
+- Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run in place of `DOCS_SYNC`.
 - Choose the version for the owner (it shows the facts and may propose one by the Step 1 rule of the page, and the owner types it), or make a worktree or a checkout.
 - Post to GitHub except through pr-submit, or ask the owner a question.
-- Edit a file outside the five paths.
+- Edit a file outside the five paths, except through `DOCS_SYNC`, which commits apart and leaves the five untouched.
 - Write a status or escalation sentence of its own beyond the three sentences above the result line.
 
 ## Activation
@@ -76,5 +80,6 @@ The full behavioral specification is in `~/.claude/skills/sc-release-prep-protoc
 | Command | Difference |
 |---|---|
 | `/sc:release-testing` | Starts after the prep merge, with the commit sha this command prints |
-| `/sc:release`, `/sc:post-release` | Merge to the release branch and tag; follow the tag |
+| `/sc:release` | Merges to the release branch and tags. It has no docs step |
+| `/sc:post-release` | The docs update this command runs itself before its pull request; alone it is only the repair after the tag |
 | `/sc:release-split` | Plans a split of a release; it is not this command |
diff --git a/src/superclaude/skills/sc-release-prep-protocol/SKILL.md b/src/superclaude/skills/sc-release-prep-protocol/SKILL.md
index ababada3a..84e1cda39 100644
--- a/src/superclaude/skills/sc-release-prep-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-prep-protocol/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: sc:release-prep-protocol
-description: "Behavioral protocol for /sc:release-prep: prepare a release in a fixed order. A read-only script reports where prep stands and checks the result; this skill runs the release page's prep items, runs the check before it commits, opens the prep pull request through /sc:pr-submit and stops at the owner's hand merge."
+description: "Behavioral protocol for /sc:release-prep: prepare a release in a fixed order. A read-only script reports where prep stands and checks the result; this skill runs the release page's prep items, runs the check before it commits, runs the docs update and commits it apart, opens the one prep pull request through /sc:pr-submit and stops at the owner's hand merge."
 allowed-tools: Read, Write, Edit, Bash, Skill
 ---
 
@@ -12,7 +12,7 @@ mcp-servers: []
 
 # /sc:release-prep protocol
 
-The command has already validated the arguments: an optional version `X.Y.Z` and an optional `--pr <n>`. This skill runs in a person's own session, in a prep worktree cut from the development tip. It edits five files, commits them, opens one pull request and stops where the owner has to merge it. It keeps no state file: every run starts by reading the tree, the pull request and the tags again.
+The command has already validated the arguments: an optional version `X.Y.Z` and an optional `--pr <n>`. This skill runs in a person's own session, in a prep worktree cut from the development tip. It edits five files, commits them, runs the docs update through `DOCS_SYNC`, commits what that wrote as a second commit, opens one pull request and stops where the owner has to merge it. It keeps no state file: every run starts by reading the tree, the pull request and the tags again.
 
 `<skill base>` below is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-prep-protocol/` when installed; the project `.claude/skills/sc-release-prep-protocol/` copy in a dev checkout). Read other skill files from the installed copy first and from the project copy second.
 
@@ -29,17 +29,28 @@ The script `scripts/release_prep.py` is not in this folder: it sits at the top o
 - `origin` is the only repo consulted. This skill makes no `gh` call of its own except `gh auth status`; every other GitHub call is the script's or pr-submit's. The script `scripts/release_prep.py` is the only reader of state and the only source of the word that routes the run. Run it as `uv run --no-project python scripts/release_prep.py <propose|check> ...`. Its last line routes the run. The lines above it are evidence: the facts of a no-version run (show them to the owner) and the `CHECK <leg> fail ...` lines of a failed check (read them to repair).
 - A script run that prints no line starting with `RELEASE_PREP` (a traceback, exit 2, `uv` not found) is STOP `E-NO-LINE`: show what it printed, retry nothing and guess nothing.
 - The release page `docs/developer-guide/release-procedure.md` owns the prep items it holds (Step 1 and Step 2 items 1 to 6). Run them in the page's order, by title, and copy none of its lines. This skill owns the gates and the stage line and the commit line; the page repeats those two lines and a test keeps both copies equal.
-- Edit and stage only these five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md` and `src/superclaude/cli/install_retired_data.py`. A prep may change fewer than five of them and never more.
+- Edit and stage only these five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md` and `src/superclaude/cli/install_retired_data.py`. A prep may change fewer than five of them and never more. The one other edit is the docs update of Wave 2, which leaves these five untouched.
 - The prep pull request goes through `/sc:pr-submit --monitor 3` only, never with a frozen head, because review fixes are wanted on it.
 - Plain English, no em or en dashes.
 
+## Shared skill parameters
+
+The docs update of a release is done by another skill. It is named here, once, and the Waves name only the two parameters below.
+
+| Name | Default | Meaning |
+|---|---|---|
+| `DOCS_SYNC` | `/sc:post-release` | The command that Wave 2 runs through the Skill tool for the docs update. |
+| `DOCS_SYNC_ARGS` | `vX.Y.Z --anchor <anchor> --output docs/testing/vX.Y.Z/ --protect <protect>` | The call shape. `<anchor>` is the full commit id that `git rev-parse HEAD` prints in Wave 2. `<protect>` is the value of the `protect:` line that `propose` prints above its last line while it says `state=committed`; the script owns that list, so this skill holds no path list of its own. |
+
+A substitute for `DOCS_SYNC` needs only the three flags `--anchor`, `--output` and `--protect`, and must end with a result block that holds the two fields `status` and `report_path`. Prep reads nothing else back.
+
 ## Waves
 
 Run the waves in order. `<base>` is the `base=` value of the last line of `propose`.
 
 1. **Wave 0, intake.** The arguments must fit the command's usage (an optional version `N.N.N` with no leading `v`, and an optional `--pr <n>` that needs a version, with no other, repeated or valueless flag), else STOP `E-BAD-ARGS`: the command stops these first, so this is for a skill reached directly. `scripts/release_prep.py` must exist at the top of the checkout, else STOP `E-NO-SCRIPT`. `origin` must resolve and be GitHub, else STOP `E-NO-ORIGIN`. Run `gh auth status` (failure is STOP `E-GH-AUTH`, before any other call). Nothing is written.
    - Exit: the arguments fit, the script exists, `origin` is GitHub and `gh` is signed in.
-2. **Wave 1, state.** Run `propose` (with the version when one was given, and with `--pr <n>` when the owner typed a pull request number) and route by the word of its last line. With no version given, print the line and stop whatever its word is: `PROPOSED` also names one version with its reason, and `PREP_IN_PROGRESS` tells the owner to run again with that version; nothing is written. With a version: `REFUSED` or `PREP_PR_OPEN`: print the line and stop. `PROPOSED` or `PREP_IN_PROGRESS`: go to Wave 2, except `PREP_IN_PROGRESS` with `state=committed` (the prep commit already exists): run the check of Wave 2 first; a failed leg is STOP `E-CHECK` (the commit exists and this skill never amends it), and a pass goes to Wave 3 without a second commit. `PREP_PR_MERGED`: go to Wave 4.
+2. **Wave 1, state.** Run `propose` (with the version when one was given, and with `--pr <n>` when the owner typed a pull request number) and route by the word of its last line. With no version given, print the line and stop whatever its word is: `PROPOSED` also names one version with its reason, and `PREP_IN_PROGRESS` tells the owner to run again with that version; nothing is written. With a version: `REFUSED` or `PREP_PR_OPEN`: print the line and stop. `PROPOSED` or `PREP_IN_PROGRESS`: go to Wave 2, except `PREP_IN_PROGRESS` with `state=committed` (the prep commit exists and the docs commit does not) and with `state=synced` (both exist): run the check first. It is `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base> --docs` when `git diff --cached --name-only` lists a path other than the five prep paths and task files under `.dev/tasks/` (the docs of an earlier attempt are staged), and the plain check of Wave 2 otherwise, so a rerun after `E-DOCS-COMMIT` or after a failed docs check does not stop at the wrong check; a failed leg is STOP `E-CHECK` (the commits exist and this skill never amends them); a pass with `state=committed` goes to the docs update of Wave 2, without a second prep commit; a pass with `state=synced` goes to Wave 3, with no second docs update. `PREP_PR_MERGED`: go to Wave 4.
    - With no version the script printed facts above its last line (the current version, the newest release tag, the `[Unreleased]` headings, three candidates). Show those lines. For a `PROPOSED` line, name at most one version by the rule of Step 1 of the page (a breaking change makes a major version, a new feature a minor one, anything else a patch) and give the reason from the heading counts the script printed. Say that the owner types the version, and that the rerun after the merge needs the version typed, because only a typed version gets the merge-commit check and the commit sha.
    - With no version and a line of `PREP_PR_OPEN` or `PREP_PR_MERGED`, print it, give its `version=` and `pr=` values, and say the same: type the version to go on.
    - Exit: the last line is printed and the run is routed or ended.
@@ -51,7 +62,15 @@ Run the waves in order. `<base>` is the `base=` value of the last line of `propo
    - or, when `git diff --cached --name-only` lists a path outside those five (task files under `.dev/tasks/` stay staged), commit with `git commit -m "chore(release): prepare X.Y.Z" -- pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`
      - This line leaves the staged task files staged and out of the commit; the commit line before it takes the whole index.
    - A commit that exits with an error, or whose output says a hook changed files, is STOP `E-COMMIT`: retry nothing and never skip the hooks.
-   - Exit: the check passed on the staged paths and HEAD holds the prep commit.
+   - Docs update, which starts here once HEAD holds the prep commit (a run routed here by Wave 1 starts at this bullet): run `propose` again with the arguments of Wave 1. Its last line is `PREP_IN_PROGRESS`. With `state=committed` the line above it that starts with `protect:` holds the protect value, kept as printed; with `state=synced` the docs update already exists, so skip the rest of this wave.
+   - Set `<anchor>` to the output of `git rev-parse HEAD`, then run `DOCS_SYNC` with `DOCS_SYNC_ARGS` through the Skill tool. That call is the standing permission to edit files in this working tree; it is no permission to commit, push or open a pull request, and nothing is printed for the owner to run in its place. Read back only `status` and `report_path` from its result block. `success` or `partial` means it finished (`partial` records honest gaps and is not a failure); `failed`, a missing result block, or a call that could not start is STOP `E-SYNC`.
+   - Run `git diff --quiet HEAD -- <the five paths>`; a nonzero exit means the update changed a file prep owns, so STOP `E-PROTECT`, with the tree left as it is and nothing restored.
+   - Stage what the docs update wrote with `git add -- <paths>`, where `<paths>` are the paths that `git status --porcelain --untracked-files=all` lists, except those under `.dev/`
+   - then run `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base> --docs`; on `CHECK_FAILED` STOP `E-PROTECT`, naming the leg and the report path, with no repair and nothing unstaged
+   - and commit with `git commit -m "docs(release): sync the docs of X.Y.Z" -- <paths>`
+   - A docs commit that exits with an error, or whose output says a hook changed files, is STOP `E-DOCS-COMMIT`: retry nothing and never skip the hooks.
+   - Run `propose` once more with the arguments of Wave 1. A `REFUSED` line is the result: print it and push nothing (this is where a changelog line that development gained during the docs update is seen). A `state=synced` line goes on to Wave 3.
+   - Exit: HEAD holds the prep commit and the docs commit.
 4. **Wave 3, pull request.** Take `<branch>` from `git branch --show-current`; an empty answer (a detached HEAD) is STOP `E-SUBMIT`, because pr-submit needs a head branch. Run `/sc:pr-submit --monitor 3 --head <branch> --base <base> --title "chore(release): prepare X.Y.Z"` through the Skill tool, then run `propose` once more with the arguments of Wave 1. Its `PREP_PR_OPEN` line is the result; a pr-submit that did not start or ended with no pull request, or any other last line, is STOP `E-SUBMIT`. Prep stops here: the owner merges the pull request in GitHub, then runs the prep command again with the version typed. This skill never runs a later step of the page.
    - Exit: `propose` prints `PREP_PR_OPEN`.
 5. **Wave 4, after the merge.** Run `check X.Y.Z --pr <n>` with the number the owner typed, else the number `propose` printed. A pass ends with the line that names the next command and the merge commit sha. This is the first check of the final pull request content: the early check ran before pr-submit's review fixes, and nothing reads the head between those fixes and the owner's hand merge. A failed check is not repaired here: print the line.
@@ -71,29 +90,34 @@ One line, printed last, also after a stop: the last line of the script unchanged
 | `gh auth status` fails | STOP `E-GH-AUTH`, before any other call |
 | The script printed no line starting with `RELEASE_PREP` (exit 2, a traceback, `uv` not found) | STOP `E-NO-LINE`; what it printed is shown; nothing is retried |
 | `REFUSED token=<t>` | Not a stop of the skill: the line is the result, nothing was written |
-| `PREP_IN_PROGRESS` with `state=committed` | Not a stop by itself: run the check; a pass goes to Wave 3 and the commit is never made twice, a failed leg is STOP `E-CHECK` (the commit exists and is not amended) |
+| `PREP_IN_PROGRESS` with `state=committed` | Not a stop by itself: run the check (the docs check when docs paths are staged); a pass goes to the docs update of Wave 2 and the prep commit is never made twice, a failed leg is STOP `E-CHECK` (the commit exists and is not amended) |
+| `PREP_IN_PROGRESS` with `state=synced` | Not a stop: run the check, then go to Wave 3; there is no second docs update and no second docs commit |
 | No version: `PROPOSED`, `PREP_PR_OPEN` or `PREP_PR_MERGED` | Not a stop: show the facts and the line, name at most one version, the owner types it; nothing written |
 | `CHECK_FAILED` after 2 repairs, or on a leg no edit of this skill repairs | STOP `E-CHECK` naming the leg; the working tree is left as it is |
 | The scope leg says task paths are staged | Not a failure: commit with the pathspec line; the task files stay staged and out of the commit |
-| The commit exits with an error, or a hook changed files | STOP `E-COMMIT`; nothing is retried and the hooks are never skipped; no commit exists, so a rerun starts at Wave 2 |
+| The commit exits with an error, or a hook changed files | STOP `E-COMMIT`; nothing is retried and the hooks are never skipped; no prep commit exists, so a rerun starts at Wave 2 |
+| The docs update did not finish (`DOCS_SYNC` ended `failed`, printed no result block, or could not start) | STOP `E-SYNC` with next: the docs update did not finish; read its report at `<report_path>` (or: no report was written), fix what it names, then run `/sc:release-prep X.Y.Z` again: the rerun starts the docs update again over the files it left; nothing is pushed |
+| The docs update changed a file prep owns (the byte diff of the five paths is not empty, or the docs check failed a leg) | STOP `E-PROTECT` with next: the docs update changed what prep protects: `<path or leg>`; its report is at `<report_path>` (or: no report was written); discard that change (restore a changed file from the prep commit, remove a new file), then run `/sc:release-prep X.Y.Z` again; nothing is repaired here and nothing is pushed |
+| The docs commit exits with an error, or a hook changed files | STOP `E-DOCS-COMMIT` with next: the prep commit stands and the docs are staged; fix what the hook names and commit them with the title `docs(release): sync the docs of X.Y.Z`, or run `/sc:release-prep X.Y.Z` again; the docs update's report is at `<report_path>` (or: no report was written); nothing is retried and the hooks are never skipped |
 | `git branch --show-current` answers nothing (detached HEAD) | STOP `E-SUBMIT`: there is no head branch to give pr-submit; nothing is pushed |
-| pr-submit does not start, or ends with no pull request (the last `propose` line is not `PREP_PR_OPEN`) | STOP `E-SUBMIT`; the commit stays, so a rerun goes straight to Wave 3 |
+| pr-submit does not start, or ends with no pull request (the last `propose` line is not `PREP_PR_OPEN`) | STOP `E-SUBMIT`; both commits stay, so a rerun goes straight to Wave 3 |
 | `PREP_PR_OPEN` | The line is the result; the owner merges, then reruns with the version typed |
 | `CHECK_FAILED` on `check --pr` | No repair of a merged pull request: print the line, its next text says how to fix on a fresh branch |
 
 ## Will Do
 
 - Read the state before any write and print the script's last line.
-- Edit the five paths and nothing else.
+- Edit the five paths and nothing else; the docs update goes through `DOCS_SYNC`.
 - Run the check before it stages and commits.
+- Run the docs update once, through `DOCS_SYNC`, after the prep commit and before the pull request, and commit what it wrote as a second commit.
 - Open the prep pull request only through pr-submit.
 - Stop at the owner's hand merge.
 
 ## Will Not Do
 
 - Push, merge, tag, approve or use `--admin`; pr-submit pushes the prep branch and the owner merges.
-- Run a step of the page after the prep stop, or any release testing, release or post-release command.
+- Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run in place of `DOCS_SYNC`.
 - Choose the version for the owner (it shows the facts and may propose one by the Step 1 rule of the page, and the owner types it), or make a worktree or a checkout.
 - Post to GitHub except through pr-submit, or ask the owner a question.
-- Edit a file outside the five paths.
+- Edit a file outside the five paths, except through `DOCS_SYNC`, which commits apart and leaves the five untouched.
 - Write a status or escalation sentence of its own beyond the three sentences above the result line.
diff --git a/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md b/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
index 3426c0ed7..f85435ef4 100644
--- a/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
+++ b/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
@@ -30,7 +30,7 @@ Already final when the tuple `SOURCE_TAGS` in `src/superclaude/cli/install_retir
 
 ## Part 2: the nine legs of the check
 
-`check` prints one line `CHECK <leg> pass|fail <detail>` for each leg, in this order, and its last line names the first failing leg as `leg=`. Repair that leg as below, then run `check` again; the printed lines show whether another leg still fails. "Not repairable by an edit" means STOP `E-CHECK` at once, naming the leg: nothing this skill may write changes the result.
+`check` prints one line `CHECK <leg> pass|fail <detail>` for each leg, in this order, and its last line names the first failing leg as `leg=`. Repair that leg as below, then run `check` again; the printed lines show whether another leg still fails. "Not repairable by an edit" means STOP `E-CHECK` at once, naming the leg: nothing this skill may write changes the result. With `--docs`, a failing leg is never repaired by prep: it stops with `E-PROTECT`, naming the leg and the report path of the docs update.
 
 ### `version_format`
 
@@ -66,4 +66,4 @@ Proves: `docs/releases/vX.Y.Z.md` exists and holds no template token. Above the
 
 ### `scope`
 
-Proves: every path in the index (every path the merge changed, in the pull request form) is one of the four fixed prep paths, `docs/releases/vX.Y.Z.md`, or a file under `.dev/tasks/`. The first other path fails it, named in the detail. Not repairable by an edit: that path is not one of the five and is not this skill's, so the skill does not unstage or delete it. STOP `E-CHECK` naming the path; the owner decides what to do with it. Staged task files pass the leg and are not a failure: the detail says how many there are and that they must stay out of the prep commit, which is why the pathspec form of the commit line is used (the rule is in Wave 2 of `SKILL.md`).
+Proves: every path in the index (every path the merge changed, in the pull request form) is one of the four fixed prep paths, `docs/releases/vX.Y.Z.md`, or a file under `.dev/tasks/`. The first other path fails it, named in the detail. Two more readings are added to that rule: the staged paths of the `--docs` check (a task file or a path outside the protected folders passes; a staged prep path or a path inside a protected folder fails), and, in the pull request form, the paths a docs commit of the pull request changed (whoever else changed them too, unless they are inside a protected folder). Not repairable by an edit: that path is not one of the five and is not this skill's, so the skill does not unstage or delete it. STOP `E-CHECK` naming the path; the owner decides what to do with it. Staged task files pass the leg and are not a failure: the detail says how many there are and that they must stay out of the prep commit, which is why the pathspec form of the commit line is used (the rule is in Wave 2 of `SKILL.md`).
diff --git a/tests/commands/test_release_prep_command.py b/tests/commands/test_release_prep_command.py
index c05fc226a..c872b1ba2 100644
--- a/tests/commands/test_release_prep_command.py
+++ b/tests/commands/test_release_prep_command.py
@@ -111,3 +111,24 @@ def test_related_commands_say_release_split_is_not_this_command():
 
 def test_no_em_or_en_dash():
     assert "—" not in TEXT and "–" not in TEXT
+
+
+def test_the_intro_and_the_outputs_paragraph_name_the_docs_update_and_the_state_values():
+    intro = TEXT.split("## Triggers", 1)[0]
+    assert "docs update" in intro and "second commit" in intro
+    outputs = section(TEXT, "Outputs")
+    assert (
+        "field of the `PREP_IN_PROGRESS` line is `committed` (" in outputs
+        and "or `synced` (" in outputs
+    )
+
+
+def test_the_related_commands_say_release_has_no_docs_step_and_post_release_is_the_repair():
+    rows = {
+        ln.split("|")[1].strip(): ln
+        for ln in section(TEXT, "Related Commands").splitlines()
+        if ln.startswith("| `")
+    }
+    assert "It has no docs step" in rows["`/sc:release`"]
+    repair = rows["`/sc:post-release`"]
+    assert "docs update this command runs itself" in repair and "repair" in repair
diff --git a/tests/skills/test_release_prep_protocol.py b/tests/skills/test_release_prep_protocol.py
index 25d73df83..13ff630da 100644
--- a/tests/skills/test_release_prep_protocol.py
+++ b/tests/skills/test_release_prep_protocol.py
@@ -66,6 +66,9 @@ def test_the_stop_codes_of_the_error_table_equal_those_in_the_text():
         "E-COMMIT",
         "E-SUBMIT",
         "E-BAD-ARGS",
+        "E-SYNC",
+        "E-PROTECT",
+        "E-DOCS-COMMIT",
     }
     assert elsewhere == in_table  # the text uses every code of the table and no other
 
diff --git a/tests/skills/test_release_prep_recovery.py b/tests/skills/test_release_prep_recovery.py
index 17fa845d2..6fa8edc3d 100644
--- a/tests/skills/test_release_prep_recovery.py
+++ b/tests/skills/test_release_prep_recovery.py
@@ -150,9 +150,18 @@ def pinned_lines() -> list[tuple[str, str]]:
 
 def pin_problems(skill_text: str, pins: list[tuple[str, str]]) -> list[str]:
     """What differs between the typed bullets of the skill and the pinned strings."""
-    if [verb for verb, _ in pins] != ["git add", "git commit", "git commit"]:
-        return [f"the pins are not stage, commit, pathspec commit: {pins}"]
-    stage, commit, pathspec = (line for _, line in pins)
+    if [verb for verb, _ in pins] != [
+        "git add",
+        "git commit",
+        "git commit",
+        "git add",
+        "git commit",
+    ]:
+        return [
+            "the pins are not stage, commit, pathspec commit, docs stage, docs commit: "
+            f"{pins}"
+        ]
+    stage, commit, pathspec, docs_stage, docs_commit = (line for _, line in pins)
     lines = [ln.strip() for ln in skill_text.splitlines()]
     problems = [
         f"{name} bullet is not in the skill"
@@ -160,6 +169,8 @@ def pin_problems(skill_text: str, pins: list[tuple[str, str]]) -> list[str]:
             ("stage", stage),
             ("commit", commit),
             ("pathspec commit", pathspec),
+            ("docs stage", docs_stage),
+            ("docs commit", docs_commit),
         )
         if bullet not in lines
     ]
@@ -173,10 +184,16 @@ def pin_problems(skill_text: str, pins: list[tuple[str, str]]) -> list[str]:
         problems.append(
             "the first git commit line of the skill is not the pinned commit bullet"
         )
-    if not problems and not lines.index(stage) < lines.index(commit) < lines.index(
-        pathspec
+    if not problems and not (
+        lines.index(stage)
+        < lines.index(commit)
+        < lines.index(pathspec)
+        < lines.index(docs_stage)
+        < lines.index(docs_commit)
     ):
-        problems.append("the stage, commit and pathspec bullets are out of order")
+        problems.append(
+            "the stage, commit, pathspec, docs stage and docs commit bullets are out of order"
+        )
     return problems
 
 
@@ -184,8 +201,7 @@ def test_the_stage_commit_and_pathspec_bullets_equal_the_pinned_strings():
     pins, skill = pinned_lines(), read(SKILL)
     assert pin_problems(skill, pins) == []
     # the guard must see a changed bullet: change each one in a copy of the skill
-    stage, commit, pathspec = (line for _, line in pins)
-    for bullet in (stage, commit, pathspec):
+    for _, bullet in pins:
         changed = skill.replace(bullet[2:], bullet[2:] + " --no-verify")
         assert changed != skill
         assert pin_problems(changed, pins), bullet
@@ -199,6 +215,12 @@ def test_the_stage_commit_and_pathspec_bullets_equal_the_pinned_strings():
 SCENARIOS = {
     "no script line": (r"printed no line", "E-NO-LINE"),
     "refused commit": (r"^The commit exits", "E-COMMIT"),
+    "refused docs commit": (r"^The docs commit exits", "E-DOCS-COMMIT"),
+    "a docs update that did not finish": (r"^The docs update did not finish", "E-SYNC"),
+    "a docs update that changed a protected file": (
+        r"^The docs update changed a file prep owns",
+        "E-PROTECT",
+    ),
     "pr-submit not starting": (r"^pr-submit does not start", "E-SUBMIT"),
     "a failed leg after two repairs": (r"after 2 repairs", "E-CHECK"),
     "bad arguments": (r"^Bad arguments", "E-BAD-ARGS"),
@@ -277,7 +299,9 @@ def test_the_rerun_sentences_agree_with_the_script(run):
     assert "give its `version=` and `pr=` values" in wave1
 
 
-def test_the_skill_routes_a_committed_prep_to_wave_3(run):
+def test_the_skill_routes_a_committed_prep_to_the_docs_update_and_a_synced_one_to_wave_3(
+    run,
+):
     world = run.world
     changelog = "## [Unreleased]\n\n## [6.2.0] - x\n- a\n"
     world.working["pyproject.toml"] = 'version = "6.2.0"\n'
@@ -294,17 +318,31 @@ def test_the_skill_routes_a_committed_prep_to_wave_3(run):
     )
     wave1 = flat(wave_line(1))
     assert (
-        "`PREP_IN_PROGRESS` with `state=committed` (the prep commit already exists): "
-        "run the check of Wave 2 first; a failed leg is STOP `E-CHECK` (the commit "
-        "exists and this skill never amends it), and a pass goes to Wave 3 without "
-        "a second commit"
+        "`PREP_IN_PROGRESS` with `state=committed` (the prep commit exists and the "
+        "docs commit does not) and with `state=synced` (both exist): run the check "
+        "first"
     ) in wave1
+    assert "a failed leg is STOP `E-CHECK`" in wave1
+    assert (
+        "a pass with `state=committed` goes to the docs update of Wave 2, without a "
+        "second prep commit"
+    ) in wave1
+    assert (
+        "a pass with `state=synced` goes to Wave 3, with no second docs update" in wave1
+    )
+    table = section(read(SKILL), "Error handling")
     row = next(
         ln
-        for ln in section(read(SKILL), "Error handling").splitlines()
+        for ln in table.splitlines()
         if ln.startswith("| `PREP_IN_PROGRESS` with `state=committed`")
     )
-    assert "run the check" in row and "Wave 3" in row and "`E-CHECK`" in row
+    assert "run the check" in row and "docs update" in row and "`E-CHECK`" in row
+    synced = next(
+        ln
+        for ln in table.splitlines()
+        if ln.startswith("| `PREP_IN_PROGRESS` with `state=synced`")
+    )
+    assert "Not a stop" in synced and "Wave 3" in synced
 
 
 def test_the_scope_leg_decides_the_pathspec_commit(run):
@@ -416,3 +454,36 @@ def test_the_page_tells_a_by_hand_reader_the_path_limited_commit():
     paragraph = flat(after_fence.split("\n7. ", 1)[0])
     assert "run `git diff --cached --name-only` first" in paragraph
     assert f'`git commit -m "chore(release): prepare X.Y.Z" -- {paths}`' in paragraph
+
+
+# -- the docs update (issue 1374) --------------------------------------------------------------
+
+
+def _error_row(start: str) -> str:
+    return next(
+        ln
+        for ln in section(read(SKILL), "Error handling").splitlines()
+        if ln.startswith(start)
+    )
+
+
+def test_the_commit_row_says_no_prep_commit_exists_and_the_submit_row_says_both_commits_stay():
+    assert "no prep commit exists, so a rerun starts at Wave 2" in _error_row(
+        "| The commit exits"
+    )
+    assert "both commits stay" in _error_row("| pr-submit does not start")
+
+
+def test_the_ref_scope_paragraph_names_the_docs_check_and_the_docs_commit_paths():
+    scope = flat(section(read(REF), "`scope`", "###"))
+    assert "the staged paths of the `--docs` check" in scope
+    assert "the paths a docs commit of the pull request changed" in scope
+    assert "Not repairable by an edit" in scope
+
+
+def test_the_ref_says_a_failing_docs_check_is_never_repaired_by_prep():
+    part2 = flat(section(read(REF), "Part 2: the nine legs of the check"))
+    assert (
+        "With `--docs`, a failing leg is never repaired by prep: it stops with "
+        "`E-PROTECT`"
+    ) in part2
diff --git a/tests/skills/test_release_prep_runs_post_release.py b/tests/skills/test_release_prep_runs_post_release.py
index 60cb3fa10..2284b34a0 100644
--- a/tests/skills/test_release_prep_runs_post_release.py
+++ b/tests/skills/test_release_prep_runs_post_release.py
@@ -5,8 +5,14 @@ never `.dev/`. The cases are numbered as in the design: the options table of the
 command (case 7) comes first; the other cases are added by the task that changes their text.
 """
 
+import re
 from pathlib import Path
 
+from tests.release_prep.conftest import DEV, call, rp, world  # noqa: F401 (fixtures)
+from tests.release_prep.test_check import BASE, prep
+from tests.release_prep.test_docs_sync import docs_world  # noqa: F401 (fixture)
+from tests.release_prep.test_propose import _committed
+
 ROOT = Path(__file__).resolve().parents[2]
 POST_RELEASE_COMMAND = ROOT / "src/superclaude/commands/post-release.md"
 
@@ -38,3 +44,141 @@ def test_post_release_command_options_name_the_new_inputs_and_hold_no_base_flag(
     ):
         assert flag in table, flag
     assert "--base" not in POST_RELEASE_COMMAND.read_text(encoding="utf-8")
+
+
+# --- the prep skill and command (cases 1 to 5, the first half of case 9, and the Wave 1 route) -------
+
+PREP_SKILL = ROOT / "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"
+PREP_COMMAND = ROOT / "src/superclaude/commands/release-prep.md"
+
+
+def _prep_skill() -> str:
+    return PREP_SKILL.read_text(encoding="utf-8")
+
+
+def _section(text: str, name: str) -> str:
+    found = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
+    assert found, f"no section {name}"
+    return found.group(1)
+
+
+def _flat(text: str) -> str:
+    return re.sub(r"\s+", " ", text).strip()
+
+
+def test_case_1_the_prep_skill_has_the_parameter_section_outside_the_waves():
+    text = _prep_skill()
+    params = _section(text, "Shared skill parameters")
+    assert text.index("## Shared skill parameters") < text.index("## Waves")
+    (setting,) = [ln for ln in params.splitlines() if ln.startswith("| `DOCS_SYNC` ")]
+    assert "| `/sc:post-release` |" in setting
+    (args,) = [ln for ln in params.splitlines() if ln.startswith("| `DOCS_SYNC_ARGS` ")]
+    for flag in ("--anchor", "--output", "--protect"):
+        assert flag in args, flag
+    assert "/sc:post-release" not in text.replace(setting, "")
+
+
+def test_case_2_the_waves_name_the_two_parameters_and_never_the_callee_or_its_insides():
+    waves = _section(_prep_skill(), "Waves")
+    assert "`DOCS_SYNC`" in waves and "`DOCS_SYNC_ARGS`" in waves
+    forbidden = re.compile(
+        r"post-release|--anchor|workstream|manifest|audit\.log|baseline|install class",
+        re.I,
+    )
+    assert not forbidden.search(waves), forbidden.search(waves)
+
+
+def test_case_3_the_waves_run_prep_commit_sync_byte_diff_stage_docs_check_docs_commit_then_the_pull_request():
+    lines = _section(_prep_skill(), "Waves").splitlines()
+
+    def at(needle: str, start: int = 0) -> int:
+        return next(i for i, ln in enumerate(lines) if i >= start and needle in ln)
+
+    prep_commit = at('`git commit -m "chore(release): prepare X.Y.Z"`')
+    sync = at("run `DOCS_SYNC` with `DOCS_SYNC_ARGS`", prep_commit)
+    byte_diff = at("`git diff --quiet HEAD -- <the five paths>`", sync)
+    stage = at("`git add -- <paths>`", byte_diff)
+    check = at("check X.Y.Z --base origin/<base> --docs", stage)
+    docs_commit = at('`git commit -m "docs(release): sync the docs of X.Y.Z"', check)
+    pull_request = at("/sc:pr-submit --monitor 3", docs_commit)
+    assert prep_commit < sync < byte_diff < stage < check < docs_commit < pull_request
+
+
+STOP_SENTENCES = {
+    "E-SYNC": "the docs update did not finish; read its report at `<report_path>` (or: no report was written), fix what it names, then run `/sc:release-prep X.Y.Z` again: the rerun starts the docs update again over the files it left",
+    "E-PROTECT": "the docs update changed what prep protects: `<path or leg>`; its report is at `<report_path>` (or: no report was written); discard that change (restore a changed file from the prep commit, remove a new file), then run `/sc:release-prep X.Y.Z` again",
+    "E-DOCS-COMMIT": "the prep commit stands and the docs are staged; fix what the hook names and commit them with the title `docs(release): sync the docs of X.Y.Z`, or run `/sc:release-prep X.Y.Z` again; the docs update's report is at `<report_path>` (or: no report was written)",
+}
+
+
+def test_case_4_skill_and_command_list_the_three_stop_codes_with_the_same_sentences():
+    skill = _flat(_prep_skill())
+    command = _flat(PREP_COMMAND.read_text(encoding="utf-8"))
+    for code, sentence in STOP_SENTENCES.items():
+        assert sentence in skill, code
+        assert sentence in command, code
+        assert "`<report_path>`" in sentence and "no report was written" in sentence
+
+
+def test_case_5_will_not_do_no_longer_bans_post_release_and_will_do_names_the_docs_update():
+    text = _prep_skill()
+    will_not = _section(text, "Will Not Do")
+    will_do = _section(text, "Will Do")
+    assert "post-release" not in will_not
+    assert "print a command for a person to run in place of `DOCS_SYNC`" in will_not
+    assert (
+        "Run the docs update once, through `DOCS_SYNC`, after the prep commit and "
+        "before the pull request, and commit what it wrote as a second commit"
+    ) in will_do
+    command = PREP_COMMAND.read_text(encoding="utf-8")
+    assert (
+        "post-release command"
+        not in command.split("**Will Not:**", 1)[1].split("## Activation", 1)[0]
+    )
+
+
+def test_case_9_first_half_every_protected_folder_is_printed_on_the_protect_line_and_the_skill_types_no_list(
+    docs_world,  # noqa: F811
+    call,  # noqa: F811
+):
+    _committed(docs_world)
+    out = call("propose", "6.2.0")[2]
+    (line,) = [ln for ln in out.splitlines() if ln.startswith("protect:")]
+    printed = line.removeprefix("protect:").strip().split(",")
+    assert set(rp.PROTECTED_DIRS) <= set(printed)
+    text = _prep_skill()
+    for folder in rp.PROTECTED_DIRS:
+        if folder in ("src/", ".dev/", "scripts/"):
+            continue  # the skill names src/ paths, .dev/tasks/ and scripts/release_prep.py
+        assert folder not in text, folder
+    assert "scripts/" not in text.replace("scripts/release_prep.py", "")
+    assert "`protect:`" in text  # the skill reads the list from the script instead
+
+
+def test_wave_1_routes_staged_docs_paths_to_the_docs_check_and_the_script_agrees(
+    docs_world,  # noqa: F811
+    call,  # noqa: F811
+):
+    """A rerun after the docs commit stopped (docs staged) must not end at E-CHECK."""
+    wave1 = _flat(
+        next(
+            ln
+            for ln in _section(_prep_skill(), "Waves").splitlines()
+            if "**Wave 1," in ln
+        )
+    )
+    assert (
+        "--docs` when `git diff --cached --name-only` "
+        "lists a path other than the five prep paths and task files under "
+        "`.dev/tasks/`"
+    ) in wave1
+    assert "and the plain check of Wave 2 otherwise" in wave1
+    # the script side of the reason: with a docs path staged, the plain check fails the
+    # scope leg and the --docs check passes it
+    prep(docs_world)
+    docs_world.at_ref["b" * 40] = {"CHANGELOG.md": BASE}
+    docs_world.staged = ["docs/user-guide/x.md"]
+    plain = call("check", "6.2.0", "--base", f"origin/{DEV}")
+    assert plain[0] == 1 and " leg=scope " in plain[1]
+    docs = call("check", "6.2.0", "--base", f"origin/{DEV}", "--docs")
+    assert docs[0] == 0 and docs[1].startswith("RELEASE_PREP CHECKED_OK")
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 35dbc9f9f..a6f29758e 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -5073,6 +5073,18 @@ WRITE_VERB_CLASSIFICATION = {
         "git commit",
         '- or, when `git diff --cached --name-only` lists a path outside those five (task files under `.dev/tasks/` stay staged), commit with `git commit -m "chore(release): prepare X.Y.Z" -- pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`',
     ): ("never-worker", _RELEASE_PREP_REASON),
+    # The docs stage line and the docs commit line (issue 1374): the second commit of prep, made
+    # only in a person's own session after the docs update and its --docs check.
+    (
+        _RELEASE_PREP_SKILL,
+        "git add",
+        "- Stage what the docs update wrote with `git add -- <paths>`, where `<paths>` are the paths that `git status --porcelain --untracked-files=all` lists, except those under `.dev/`",
+    ): ("never-worker", _RELEASE_PREP_REASON),
+    (
+        _RELEASE_PREP_SKILL,
+        "git commit",
+        '- and commit with `git commit -m "docs(release): sync the docs of X.Y.Z" -- <paths>`',
+    ): ("never-worker", _RELEASE_PREP_REASON),
     # /sc:release (issue 1269): the skill's typed lines, and the script's reads and its two
     # writer functions (the one pinned merge, the tag push, the temporary checkout).
     (

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
