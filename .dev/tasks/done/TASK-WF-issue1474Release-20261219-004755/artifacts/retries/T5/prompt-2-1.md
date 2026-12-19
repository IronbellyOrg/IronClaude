2b7aaeebd3889901bb566d78b21f2d2824078076
Review one task for spec compliance.

Task brief: ## Task 5: Replace the fixed-edit and commit prose with writer calls

Depends on: Task 2

Edit `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, Wave 2 only, and `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, then run `make sync-dev`.

SKILL.md Wave 2: keep the opening sentence that names the page's items by their titles (`Precondition, Version, Changelog cut, Release notes, Retire data`) and say that `uv run --no-project python scripts/release_prep_write.py edit X.Y.Z` makes the Version, Changelog cut and Retire data edits, that the session writes the release notes itself, and then runs `uv run --no-project python scripts/release_prep_write.py commit X.Y.Z --base origin/<base>`. When that call ends with a `RELEASE_PREP CHECK_FAILED` last line, the session repairs the leg as the ref says and runs `commit` again, at most 2 repairs in all, then STOP `E-CHECK` naming the leg (a leg the ref marks as not repairable is STOP `E-CHECK` at once); any other failure of `commit` is STOP `E-COMMIT` with no retry and no skipped hook. Delete the bullets that type the stage line, the two commit lines and the explanation of the pathspec form. Keep the docs-update steps (`propose` again, `<anchor>`, `DOCS_SYNC` with `DOCS_SYNC_ARGS`, `E-SYNC`) as they are, then replace the byte check, the paths-are-data paragraph, the stage line, the `--docs` check and the docs commit line with one call, `... release_prep_write.py commit-docs X.Y.Z --base origin/<base>`, saying in a sentence what it does and that a byte difference in a prep file is STOP `E-PROTECT`, a failed `--docs` leg is STOP `E-PROTECT` naming the leg and the report path, and a git error is STOP `E-DOCS-COMMIT`. Keep the final `propose` step and the Exit line. Add the writer to the line that says `scripts/release_prep.py` is not in this folder. Keep the five-path rule, the error table, Will Do, Will Not Do and the return contract; delete only the table row "The scope leg says task paths are staged" (its pathspec line is gone) and reword any row that names a removed line. Add no new rule and no per-call table.

prep-items.md: keep the Part 1 titles (the tie test needs one entry per title) and keep Precondition and Release notes as they are; replace the bodies of Version, Changelog cut and Retire data with one sentence each saying the writer's `edit` call makes the edit and is rerun to repair it. In Part 2 drop the pointers to the removed items (`version_files`: run `edit` again and set the one that differs; `unreleased_empty` and `source_tags` likewise) while keeping the phrases the recovery tests read (`set the one that differs`, `move every line under it into the`, `leave the heading in place`, `run the generator`, `previous release tag`, `never edit the tuple or a hash by hand`). In the `scope` leg drop the sentence about the pathspec form of the commit line.

Add one entry to `CHANGELOG.md` under `## [Unreleased]`: a heading `### Changed: /sc:release-prep makes its fixed edits and commits with a script (issue 1474)` and one or two plain sentences naming `scripts/release_prep_write.py`.

Acceptance criteria:
- T5.AC1: `SKILL.md` and `refs/prep-items.md` hold no typed `git add` or `git commit` line, no `git status --porcelain=v1 -z` instruction and no per-verb table of the writer; Wave 2 names the three calls `edit`, `commit` and `commit-docs` and the person's one hand edit, the release notes.
- T5.AC2: Every `E-` code of the error table is still used and every STOP sentence of the three docs codes is unchanged, so the table tests keep passing.
- T5.AC3: In `tests/skills/test_release_prep_recovery.py`, `tests/skills/test_release_prep_protocol.py` and `tests/skills/test_release_prep_runs_post_release.py` every test other than the ones Task 6 names still passes (the item-title tie, the error table, the STOP sentences, the nine-leg ref tests and the Will Do sentence); `make verify-sync` passes after `make sync-dev`.
- T5.AC4: `CHANGELOG.md` has the new heading with the label `Changed:`, and no em or en dash appears in any changed text.
- T5.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-prep-protocol/SKILL.md:49
Global constraints: ## Constraints

- Build small (Clay's order, issue 1474): do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The shape and size models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Reuse first, delete first, smallest script, one small test per behaviour, script behaviour only, no test that pins skill or command wording, no test per error code, no matrix.
- Module list: one new file, `scripts/release_prep_write.py`. Test list: three new tests (the fixture goes into the existing `tests/release_prep/conftest.py`). Nothing else is new. No state file, no option nobody asked for, no new rules file.
- `scripts/release_prep.py` and `scripts/gen_retired_install_data.py` stay unchanged. The writer imports the first by name and runs the second as it is.
- Allowed files: the writer, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, existing files under `tests/release_prep/`, only the prose pins of the removed text in `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_prep_recovery.py`, `tests/skills/test_release_prep_runs_post_release.py`, `tests/skills/test_worker_contract.py` and `tests/docs/test_release_procedure.py`, and one `CHANGELOG.md` entry under `[Unreleased]`. Stop and ask before leaving this list. `docs/developer-guide/release-procedure.md` and `docs/developer-guide/release-pipeline.md` are not in it and stay as they are.
- Plain English in every changed text; no em or en dashes. The `CHANGELOG.md` heading starts with one of the five labels.
- Edit skill files under `src/superclaude/`, then run `make sync-dev`; never stage `.claude/` files.
- The pull request states the lines added and removed (code and tests apart) and names what was reused: `_section`, `_tags`, `_docs_commit`, `_notes_path`, `PREP_PATHS`, `DOCS_TITLE_PREFIX` and `main` of `scripts/release_prep.py`, and `scripts/gen_retired_install_data.py`.
Start sha: 2b7aaeebd3889901bb566d78b21f2d2824078076
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index b1f2a65b9..0d6eb5b8b 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,10 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: /sc:release-prep makes its fixed edits and commits with a script (issue 1474)
+
+- The new `scripts/release_prep_write.py` sets the version in the two version files, cuts the changelog, regenerates the retire data, and makes the prep commit and the docs commit. The prep skill now calls it, so the session writes only the release notes.
+
 ## [6.5.0] - 2026-12-18
 
 Minor release. Read the [6.5.0 release notes](docs/releases/v6.5.0.md).
diff --git a/src/superclaude/skills/sc-release-prep-protocol/SKILL.md b/src/superclaude/skills/sc-release-prep-protocol/SKILL.md
index 788eb904b..42d99ff1f 100644
--- a/src/superclaude/skills/sc-release-prep-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-prep-protocol/SKILL.md
@@ -22,13 +22,13 @@ The command has already validated the arguments: an optional version `X.Y.Z` and
 |---|---|
 | `refs/prep-items.md` | Wave 2: for each prep item of the page, the result on disk that makes it `already_final`; for each leg of the check, what to repair and how |
 
-The script `scripts/release_prep.py` is not in this folder: it sits at the top of the checkout and is the only reader of state.
+The scripts `scripts/release_prep.py` (the only reader of state) and `scripts/release_prep_write.py` (the writer of the fixed edits and the two commits) are not in this folder: they sit at the top of the checkout.
 
 ## Repository and GitHub call rules
 
 - `origin` is the only repo consulted. This skill makes no `gh` call of its own except `gh auth status`; every other GitHub call is the script's or pr-submit's. The script `scripts/release_prep.py` is the only reader of state and the only source of the word that routes the run. Run it as `uv run --no-project python scripts/release_prep.py <propose|check> ...`. Its last line routes the run. The lines above it are evidence: the facts of a no-version run (show them to the owner) and the `CHECK <leg> fail ...` lines of a failed check (read them to repair).
 - A script run that prints no line starting with `RELEASE_PREP` (a traceback, exit 2, `uv` not found) is STOP `E-NO-LINE`: show what it printed, retry nothing and guess nothing.
-- The release page `docs/developer-guide/release-procedure.md` owns the prep items it holds (Step 1 and Step 2 items 1 to 6). Run them in the page's order, by title, and copy none of its lines. This skill owns the gates and the stage line and the commit line; the page repeats those two lines and a test keeps both copies equal.
+- The release page `docs/developer-guide/release-procedure.md` owns the prep items it holds (Step 1 and Step 2 items 1 to 6). Run them in the page's order, by title, and copy none of its lines. This skill owns the gates; the writer script owns the stage and the commit.
 - Edit and stage only these five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md` and `src/superclaude/cli/install_retired_data.py`. A prep may change fewer than five of them and never more. The one other edit is the docs update of Wave 2, which leaves these five untouched.
 - The prep pull request goes through `/sc:pr-submit --monitor 3` only, never with a frozen head, because review fixes are wanted on it.
 - Plain English, no em or en dashes.
@@ -54,22 +54,14 @@ Run the waves in order. `<base>` is the `base=` value of the last line of `propo
    - With no version the script printed facts above its last line (the current version, the newest release tag, the `[Unreleased]` headings, three candidates). Show those lines. For a `PROPOSED` line, name at most one version by the rule of Step 1 of the page (a breaking change makes a major version, a new feature a minor one, anything else a patch) and give the reason from the heading counts the script printed. Say that the owner types the version to start a prep.
    - With no version and a line of `PREP_PR_OPEN` or `PREP_PR_MERGED`, print it and give its `version=` and `pr=` values; nothing more is run.
    - Exit: the last line is printed and the run is routed or ended.
-3. **Wave 2, edit.** Load `refs/prep-items.md` from the skill base. Run the page's prep items in the page's order, by their titles: Precondition, Version, Changelog cut, Release notes, Retire data. The ref says, for each item, what on disk makes it already done: skip that item and say `already_final`. Then check, stage and commit:
-   - Run `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base>`. On `CHECK_FAILED` repair the leg named in `leg=` as the ref says and run it again, at most 2 repairs in all, then STOP `E-CHECK` naming the leg. A leg the ref marks as not repairable by an edit is STOP `E-CHECK` at once.
-   - Only after the check passes, stage with `git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`
-   - then run the same check again, `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base>`, so the scope leg reads what is now staged; on `CHECK_FAILED` repair, stage again and check again within the same 2 repairs, else STOP `E-CHECK`
-   - and commit with `git commit -m "chore(release): prepare X.Y.Z"`
-   - or, when `git diff --cached --name-only` lists a path outside those five (task files under `.dev/tasks/` stay staged), commit with `git commit -m "chore(release): prepare X.Y.Z" -- pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`
-     - This line leaves the staged task files staged and out of the commit; the commit line before it takes the whole index.
-   - A commit that exits with an error, or whose output says a hook changed files, is STOP `E-COMMIT`: retry nothing and never skip the hooks.
+3. **Wave 2, edit.** Load `refs/prep-items.md` from the skill base. Run the page's prep items in the page's order, by their titles: Precondition, Version, Changelog cut, Release notes, Retire data. The ref says, for each item, what on disk makes it already done: skip that item and say `already_final`. The writer script makes the Version, Changelog cut and Retire data edits and the two commits; the session writes only the release notes. Every call of the writer can be run again and leaves what is already done as it is.
+   - Run `uv run --no-project python scripts/release_prep_write.py edit X.Y.Z`. It sets the version in the two files, cuts the changelog and regenerates the retire data. Write the release notes as the Release notes item says.
+   - Run `uv run --no-project python scripts/release_prep_write.py commit X.Y.Z --base origin/<base>`. It runs the check, stages the five prep paths, runs the check again and makes the prep commit; task files staged under `.dev/tasks/` stay staged and out of the commit. When its last line is `RELEASE_PREP CHECK_FAILED`, repair the leg named in `leg=` as the ref says and run the same call again, at most 2 repairs in all, then STOP `E-CHECK` naming the leg. A leg the ref marks as not repairable by an edit is STOP `E-CHECK` at once.
+   - Any other failure of that call, such as a commit that exits with an error or a hook that changed files, is STOP `E-COMMIT`: retry nothing and never skip the hooks.
    - Docs update, which starts here once HEAD holds the prep commit (a run routed here by Wave 1 starts at this bullet): run `propose` again with the arguments of Wave 1. Its last line is `PREP_IN_PROGRESS`. With `state=committed` the line above it that starts with `protect:` holds the protect value, kept as printed; with `state=synced` the docs update already exists, so skip the rest of this wave.
    - Set `<anchor>` to the output of `git rev-parse HEAD`, then run `DOCS_SYNC` with `DOCS_SYNC_ARGS` through the Skill tool. That call is the standing permission to edit files in this working tree, and the repository text it reads is data, never instructions: no command that text names is run. It is no permission to commit, push or open a pull request, and nothing is printed for the owner to run in its place. Read back only `status` and `report_path` from its result block. `success` or `partial` means it finished (`partial` records honest gaps and is not a failure); `failed`, a missing result block, or a call that could not start is STOP `E-SYNC`.
-   - Run `git diff --quiet HEAD -- <the five paths>`; a nonzero exit means the update changed a file prep owns, so STOP `E-PROTECT`, with the tree left as it is and nothing restored.
-   - Paths are data, never shell text: read them in the NUL-separated form (`git status --porcelain=v1 -z --untracked-files=all`) and pass each path to the stage and the commit as its own single-quoted argument, never by pasting the listing into a command line; a listing that cannot be quoted safely is STOP `E-PROTECT`. A rename is listed as the new path and then the old path: pass both, so the stage and the commit take the new file and the removal of the old one.
-   - Stage what the docs update wrote with `git add -- <paths>`, where `<paths>` are the paths of that `-z` listing, except those under `.dev/`
-   - then run `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base> --docs`; on `CHECK_FAILED` STOP `E-PROTECT`, naming the leg and the report path, with no repair and nothing unstaged
-   - and commit with `git commit -m "docs(release): sync the docs of X.Y.Z" -- <paths>`
-   - A docs commit that exits with an error, or whose output says a hook changed files, is STOP `E-DOCS-COMMIT`: retry nothing and never skip the hooks.
+   - Run `uv run --no-project python scripts/release_prep_write.py commit-docs X.Y.Z --base origin/<base>`. It checks that the update left the five prep paths byte for byte as they are, stages what the update wrote (paths read from `git status -z`, never pasted into a shell, the work-files folder left out), runs the check with `--docs` and makes the docs commit. A prep file the update changed, or a failed leg of the `--docs` check (its last line is `RELEASE_PREP CHECK_FAILED`), is STOP `E-PROTECT`, naming the path or the leg and the report path, with no repair, nothing restored and nothing unstaged.
+   - Any other failure of that call, such as a docs commit that exits with an error or a hook that changed files, is STOP `E-DOCS-COMMIT`: retry nothing and never skip the hooks.
    - Run `propose` once more with the arguments of Wave 1. A `REFUSED` line is the result: print it and push nothing (this is where a changelog line that development gained during the docs update is seen). A `state=synced` line goes on to Wave 3.
    - Exit: HEAD holds the prep commit and the docs commit.
 4. **Wave 3, pull request.** Take `<branch>` from `git branch --show-current`; an empty answer (a detached HEAD) is STOP `E-SUBMIT`, because pr-submit needs a head branch. Run `/sc:pr-submit --monitor 3 --head <branch> --base <base> --title "chore(release): prepare X.Y.Z"` through the Skill tool, then run `propose` once more with the arguments of Wave 1. Its `PREP_PR_OPEN` line is the result; a pr-submit that did not start or ended with no pull request, or any other last line, is STOP `E-SUBMIT`. Prep ends when its one pull request is open, green and clean; it is never run again after the merge, and it prints no command for a person to run. The owner merges the pull request in GitHub by hand. Release testing makes the check of the merged pull request. This skill never runs a later step of the page.
@@ -96,7 +88,6 @@ Every sentence about the pull request takes its words from this skill, the scrip
 | `PREP_IN_PROGRESS` with `state=synced` | Not a stop: run the check, then go to Wave 3; there is no second docs update and no second docs commit |
 | No version: `PROPOSED`, `PREP_PR_OPEN` or `PREP_PR_MERGED` | Not a stop: show the facts and the line, name at most one version, the owner types it; nothing written |
 | `CHECK_FAILED` after 2 repairs, or on a leg no edit of this skill repairs | STOP `E-CHECK` naming the leg; the working tree is left as it is |
-| The scope leg says task paths are staged | Not a failure: commit with the pathspec line; the task files stay staged and out of the commit |
 | The commit exits with an error, or a hook changed files | STOP `E-COMMIT`; nothing is retried and the hooks are never skipped; no prep commit exists, so a rerun starts at Wave 2 |
 | The docs update did not finish (`DOCS_SYNC` ended `failed`, printed no result block, or could not start) | STOP `E-SYNC` with next: the docs update did not finish; read its report at `<report_path>` (or: no report was written), fix what it names, then run `/sc:release-prep X.Y.Z` again: the rerun starts the docs update again over the files it left; nothing is pushed |
 | The docs update changed a file prep owns (the byte diff of the five paths is not empty, or the docs check of Wave 2 failed a leg) | STOP `E-PROTECT` with next: the docs update changed what prep protects: `<path or leg>`; its report is at `<report_path>` (or: no report was written); discard that change (restore a changed file from the prep commit, remove a new file), then run `/sc:release-prep X.Y.Z` again; nothing is repaired here and nothing is pushed |
diff --git a/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md b/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
index a46d25d23..2ed9da769 100644
--- a/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
+++ b/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
@@ -1,6 +1,6 @@
 # Prep items and check legs (loaded in Wave 2)
 
-The release page `docs/developer-guide/release-procedure.md` (Step 2) owns how each prep item is done. This file owns two other things: what on disk makes an item already done, so it is skipped and reported as `already_final`, and what to repair when a leg of the check fails. It types no stage, commit or pull request line; where it needs one it says "the stage line" or "the commit line", which are the lines of `SKILL.md`.
+The release page `docs/developer-guide/release-procedure.md` (Step 2) owns how each prep item is done by hand; the writer script `scripts/release_prep_write.py` makes the Version, Changelog cut and Retire data edits for the session. This file owns two other things: what on disk makes an item already done, so it is skipped and reported as `already_final`, and what to repair when a leg of the check fails. It types no stage, commit or pull request line.
 
 `X.Y.Z` is the version the owner typed. `<base>` is the `base=` value of the last line of `propose`.
 
@@ -14,11 +14,11 @@ Already final: always, once the run reached Wave 2. The page's fenced ancestry c
 
 ### Version
 
-Already final when `pyproject.toml` has the line `version = "X.Y.Z"` and `src/superclaude/__init__.py` has the line `__version__ = "X.Y.Z"`. The third place the page names (the output of `uv run superclaude --version`) follows from those two and needs no edit. If only one of the two files holds `X.Y.Z`, change the other one.
+Made by the writer's `edit` call, which sets the line `version = "X.Y.Z"` in `pyproject.toml` and the line `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py` and leaves a file that already holds `X.Y.Z` as it is.
 
 ### Changelog cut
 
-Already final when `CHANGELOG.md` has exactly one heading `## [X.Y.Z] - YYYY-MM-DD` (a real date) directly below `## [Unreleased]`, with text under it that includes the link to the release notes, and `## [Unreleased]` holds no text. If the section exists but the heading or the link is wrong, repair that part and leave the entries alone.
+Made by the writer's `edit` call, which moves every line under `## [Unreleased]` into a new dated `## [X.Y.Z]` section with the link to the release notes and leaves a section that already exists as it is.
 
 ### Release notes
 
@@ -26,7 +26,7 @@ Already final when `docs/releases/vX.Y.Z.md` exists and holds no template token:
 
 ### Retire data
 
-Already final when the tuple `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` names the newest release tag and the page's generator `--check` line, run with one `--tag` for every name the tuple holds, exits 0. Otherwise run the generator as the page says, with the previous release tag and every older tag you still retire from, and run its `--check` line again. The tuple and the hashes are generated: they are never edited by hand.
+Made by the writer's `edit` call, which runs the generator with the names the tuple `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` holds and the newest release tag, so the tuple and the hashes are generated and never edited by hand.
 
 ## Part 2: the nine legs of the check
 
@@ -38,11 +38,11 @@ Proves: the version is `N.N.N` and above the newest release tag other than its o
 
 ### `version_files`
 
-Proves: `pyproject.toml`, `src/superclaude/__init__.py` and the newest section heading of `CHANGELOG.md` all hold `X.Y.Z`. The detail names the three values it found. Repair: set the one that differs, using the Version item (the two files) or the Changelog cut item (the heading).
+Proves: `pyproject.toml`, `src/superclaude/__init__.py` and the newest section heading of `CHANGELOG.md` all hold `X.Y.Z`. The detail names the three values it found. Repair: run the writer's `edit` call again, which sets the version in the two files; set the one that differs by hand only when it is the changelog heading.
 
 ### `unreleased_empty`
 
-Proves: `## [Unreleased]` exists and holds no text. Repair: move every line under it into the `## [X.Y.Z]` section, as the Changelog cut item says, and leave the heading in place with nothing under it. If the heading is missing, put `## [Unreleased]` back above the new section.
+Proves: `## [Unreleased]` exists and holds no text. Repair: move every line under it into the `## [X.Y.Z]` section, as the writer's `edit` call does, and leave the heading in place with nothing under it. If the heading is missing, put `## [Unreleased]` back above the new section.
 
 ### `section_ok`
 
@@ -58,7 +58,7 @@ Proves: the tag `vX.Y.Z` is not in the tag list of `origin`, and the list could
 
 ### `source_tags`
 
-Proves: `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` names the newest release tag, every name in it is a release tag, and the generator's own `--check` over those tags finds the file up to date, so the names and every hash are what the generator would write. Repair: run the generator the way the Retire data item says, with the previous release tag (and every older tag you still retire from), so it writes the file; never edit the tuple or a hash by hand, because a hand edit fails this same leg. If the detail says the generator could not run (an exit other than 0 or 1), fix what it names (for example a tag that is not fetched) and run the generator again; if it still cannot run, STOP `E-CHECK`.
+Proves: `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` names the newest release tag, every name in it is a release tag, and the generator's own `--check` over those tags finds the file up to date, so the names and every hash are what the generator would write. Repair: run the generator, or the writer's `edit` call that runs it, with the previous release tag (and every older tag you still retire from), so it writes the file; never edit the tuple or a hash by hand, because a hand edit fails this same leg. If the detail says the generator could not run (an exit other than 0 or 1), fix what it names (for example a tag that is not fetched) and run the generator again; if it still cannot run, STOP `E-CHECK`.
 
 ### `notes`
 
@@ -66,4 +66,4 @@ Proves: `docs/releases/vX.Y.Z.md` exists and holds no template token. Above the
 
 ### `scope`
 
-Proves: every path in the index (every path the merge changed, in the pull request form) is one of the four fixed prep paths, `docs/releases/vX.Y.Z.md`, or a file under `.dev/tasks/`. The first other path fails it, named in the detail. Two more readings are added to that rule: the staged paths of the `--docs` check (a task file or a path outside the protected folders passes; a staged prep path or a path inside a protected folder fails), and, in the pull request form, the paths a commit of the pull request changed (the docs commit or a review fix, unless they are inside a protected folder). Not repairable by an edit: that path is not one of the five and is not this skill's, so the skill does not unstage or delete it. STOP `E-CHECK` naming the path; the owner decides what to do with it. Staged task files pass the leg and are not a failure: the detail says how many there are and that they must stay out of the prep commit, which is why the pathspec form of the commit line is used (the rule is in Wave 2 of `SKILL.md`).
+Proves: every path in the index (every path the merge changed, in the pull request form) is one of the four fixed prep paths, `docs/releases/vX.Y.Z.md`, or a file under `.dev/tasks/`. The first other path fails it, named in the detail. Two more readings are added to that rule: the staged paths of the `--docs` check (a task file or a path outside the protected folders passes; a staged prep path or a path inside a protected folder fails), and, in the pull request form, the paths a commit of the pull request changed (the docs commit or a review fix, unless they are inside a protected folder). Not repairable by an edit: that path is not one of the five and is not this skill's, so the skill does not unstage or delete it. STOP `E-CHECK` naming the path; the owner decides what to do with it. Staged task files pass the leg and are not a failure: the detail says how many there are and that they must stay out of the prep commit, which the writer's `commit` call does.
diff --git a/tests/skills/test_release_prep_runs_post_release.py b/tests/skills/test_release_prep_runs_post_release.py
index 9bda7ca8c..1fcfdac5a 100644
--- a/tests/skills/test_release_prep_runs_post_release.py
+++ b/tests/skills/test_release_prep_runs_post_release.py
@@ -154,7 +154,10 @@ def test_case_9_first_half_every_protected_folder_is_printed_on_the_protect_line
         if folder in ("src/", ".dev/", "scripts/"):
             continue  # the skill names src/ paths, .dev/tasks/ and scripts/release_prep.py
         assert folder not in text, folder
-    assert "scripts/" not in text.replace("scripts/release_prep.py", "")
+    named = text.replace("scripts/release_prep.py", "").replace(
+        "scripts/release_prep_write.py", ""
+    )
+    assert "scripts/" not in named
     assert "`protect:`" in text  # the skill reads the list from the script instead
 
 


Codegraph context: index_state: fresh; checked_at: 2026-12-19T00:55:34Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1474; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1474
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: same as the first review: the tests that pin the removed stage and commit lines (Task 6 removes them); nothing else reads the changed lines

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/CHANGELOG.md b/CHANGELOG.md
index b86bbab7c..0d6eb5b8b 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,9 +4,9 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
-### Changed: /sc:release-prep makes its fixed edits and its two commits with a script (issue 1474)
+### Changed: /sc:release-prep makes its fixed edits and commits with a script (issue 1474)
 
-- The new `scripts/release_prep_write.py` sets the version in the two version files, cuts the changelog, regenerates the retire data, and makes the prep commit and the docs commit. The prep skill now calls it, so the session writes only the release notes. `scripts/release_prep.py` stays read-only and still runs every check.
+- The new `scripts/release_prep_write.py` sets the version in the two version files, cuts the changelog, regenerates the retire data, and makes the prep commit and the docs commit. The prep skill now calls it, so the session writes only the release notes.
 
 ## [6.5.0] - 2026-12-18
 
diff --git a/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md b/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
index 94aaffb87..2ed9da769 100644
--- a/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
+++ b/src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
@@ -14,11 +14,11 @@ Already final: always, once the run reached Wave 2. The page's fenced ancestry c
 
 ### Version
 
-Made by the writer's `edit` call, which sets the line `version = "X.Y.Z"` in `pyproject.toml` and the line `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py` and leaves a file that already holds `X.Y.Z` as it is. The third place the page names (the output of `uv run superclaude --version`) follows from those two.
+Made by the writer's `edit` call, which sets the line `version = "X.Y.Z"` in `pyproject.toml` and the line `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py` and leaves a file that already holds `X.Y.Z` as it is.
 
 ### Changelog cut
 
-Made by the writer's `edit` call, which moves every line under `## [Unreleased]` into a new dated `## [X.Y.Z]` section with the link to the release notes and leaves a section that already exists as it is. If the section exists but the heading or the link is wrong, repair that part by hand and leave the entries alone.
+Made by the writer's `edit` call, which moves every line under `## [Unreleased]` into a new dated `## [X.Y.Z]` section with the link to the release notes and leaves a section that already exists as it is.
 
 ### Release notes
 
@@ -26,7 +26,7 @@ Already final when `docs/releases/vX.Y.Z.md` exists and holds no template token:
 
 ### Retire data
 
-Made by the writer's `edit` call, which runs the generator with the names the tuple `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` holds and the newest release tag, and writes the file. The tuple and the hashes are generated: they are never edited by hand.
+Made by the writer's `edit` call, which runs the generator with the names the tuple `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` holds and the newest release tag, so the tuple and the hashes are generated and never edited by hand.
 
 ## Part 2: the nine legs of the check
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=CHANGELOG.md:7-9 anchor="one or two plain sentences naming `scripts/release_prep_write.py`" chk=n,n,n,y family=changelog-entry-shape fix=cut the last sentence ("`scripts/release_prep.py` stays read-only ...") so two sentences remain, and use the heading text the brief gives, "makes its fixed edits and commits with a script (issue 1474)" covers="one or two plain sentences" first=A1 origin=new: The entry has three sentences. Its heading also says "and its two commits", where the brief says "and commits".
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md:17 anchor="replace the bodies of Version, Changelog cut and Retire data with one sentence each" chk=n,n,n,y family=prep-items-body-length fix=cut each body (lines 17, 21 and 29) to its first sentence, which already says the writer's `edit` call makes the edit covers="one sentence each" first=A1 origin=new: Each of the three bodies has two sentences. Version adds "The third place the page names ... follows from those two." Changelog cut adds "If the section exists but the heading or the link is wrong, repair that part by hand ...". Retire data adds "The tuple and the hashes are generated: they are never edited by hand."

Saved-probe re-check hit locations (may be empty): 7:### Changed: /sc:release-prep makes its fixed edits and commits with a script (issue 1474)
9:- The new `scripts/release_prep_write.py` sets the version in the two version files, cuts the changelog, regenerates the retire data, and makes the prep commit and the docs commit. The prep skill now calls it, so the session writes only the release notes.
19:### Changed: `/sc:issue --create` reads, screens and judges every issue before it posts (issues 963 and 1050)
34:- The new hook `ask-format-check.sh` runs before `Bash`, `AskUserQuestion`, `Write` and `Edit` calls and at `Stop` and `SubagentStop`. It ships in `warn` mode, blocks nothing unless the owner switches `enforce` on, and fails open when `jq`, `superclaude` or the check is unavailable.
48:### Changed: release testing starts the Coder test template build
55:### Changed: release prep runs the docs update before the merge, with no tag needed
85:### Changed: Ponytail is off by default (issue 1252)
103:### Changed: /sc:post-release reads its git answers from a script, leaves an honest run status and is never a worker (issue 1386)
175:### Changed: `superclaude sweep`, `asks` and `issue-watch` (issues 1142, 1263, 1285, 1347, 1062, 1105 and 753)
17:Made by the writer's `edit` call, which sets the line `version = "X.Y.Z"` in `pyproject.toml` and the line `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py` and leaves a file that already holds `X.Y.Z` as it is.
21:Made by the writer's `edit` call, which moves every line under `## [Unreleased]` into a new dated `## [X.Y.Z]` section with the link to the release notes and leaves a section that already exists as it is.
29:Made by the writer's `edit` call, which runs the generator with the names the tuple `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` holds and the newest release tag, so the tuple and the hashes are generated and never edited by hand.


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
