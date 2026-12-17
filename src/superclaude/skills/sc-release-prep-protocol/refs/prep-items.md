# Prep items and check legs (loaded in Wave 2)

The release page `docs/developer-guide/release-procedure.md` (Step 2) owns how each prep item is done. This file owns two other things: what on disk makes an item already done, so it is skipped and reported as `already_final`, and what to repair when a leg of the check fails. It types no stage, commit or pull request line; where it needs one it says "the stage line" or "the commit line", which are the lines of `SKILL.md`.

`X.Y.Z` is the version the owner typed. `<base>` is the `base=` value of the last line of `propose`.

## Part 1: the items of Step 2

The items are named by the page's bold titles. Read each item's result from the files, never from memory of an earlier run. An item whose result is on disk is skipped with the word `already_final`; any other item is done as the page says, then read again.

### Precondition

Already final: always, once the run reached Wave 2. The page's fenced ancestry check is the one the script ran in Wave 1 (it refuses with `not_merged_back` when the previous release is not merged back), so it is not run a second time.

### Version

Already final when `pyproject.toml` has the line `version = "X.Y.Z"` and `src/superclaude/__init__.py` has the line `__version__ = "X.Y.Z"`. The third place the page names (the output of `uv run superclaude --version`) follows from those two and needs no edit. If only one of the two files holds `X.Y.Z`, change the other one.

### Changelog cut

Already final when `CHANGELOG.md` has exactly one heading `## [X.Y.Z] - YYYY-MM-DD` (a real date) directly below `## [Unreleased]`, with text under it that includes the link to the release notes, and `## [Unreleased]` holds no text. If the section exists but the heading or the link is wrong, repair that part and leave the entries alone.

### Release notes

Already final when `docs/releases/vX.Y.Z.md` exists and holds no template token: no `X.Y.Z`, no `YYYY-MM-DD`, and no square-bracket placeholder left from the template (the `notes` leg of Part 2 prints each one; a subscript such as `table[key]` is not one). A file that exists with tokens left is not final: finish it, do not start it again.

### Retire data

Already final when the tuple `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` names the newest release tag and the page's generator `--check` line, run with one `--tag` for every name the tuple holds, exits 0. Otherwise run the generator as the page says, with the previous release tag and every older tag you still retire from, and run its `--check` line again. The tuple and the hashes are generated: they are never edited by hand.

## Part 2: the nine legs of the check

`check` prints one line `CHECK <leg> pass|fail <detail>` for each leg, in this order, and its last line names the first failing leg as `leg=`. Repair that leg as below, then run `check` again; the printed lines show whether another leg still fails. "Not repairable by an edit" means STOP `E-CHECK` at once, naming the leg: nothing this skill may write changes the result. In Wave 2, a failing leg of the `--docs` check is never repaired by prep: it stops with `E-PROTECT`, naming the leg and the report path of the docs update. A rerun that starts at Wave 1 with docs staged runs the same check there, and a failed leg is `E-CHECK`.

### `version_format`

Proves: the version is `N.N.N` and above the newest release tag other than its own. Not repairable by an edit: the owner chooses the version. The next sentence tells the owner to type a higher version.

### `version_files`

Proves: `pyproject.toml`, `src/superclaude/__init__.py` and the newest section heading of `CHANGELOG.md` all hold `X.Y.Z`. The detail names the three values it found. Repair: set the one that differs, using the Version item (the two files) or the Changelog cut item (the heading).

### `unreleased_empty`

Proves: `## [Unreleased]` exists and holds no text. Repair: move every line under it into the `## [X.Y.Z]` section, as the Changelog cut item says, and leave the heading in place with nothing under it. If the heading is missing, put `## [Unreleased]` back above the new section.

### `section_ok`

Proves: exactly one `## [X.Y.Z] - YYYY-MM-DD` heading, a valid date (a month from 01 to 12 and a day from 01 to 31; the leg does not check the length of the month), at least one line of text under it, and a date not earlier than the date of the next older section. Repair: remove a duplicate heading, write the heading in that form, and use today's date, the date of the session. If today's date is earlier than the next older section's date, the changelog itself is wrong: STOP `E-CHECK`, and never copy the older date to pass the leg.

### `entries_kept`

Proves: every entry line that stood under `## [Unreleased]` at `origin/<base>` stands under the new section (counted: a line that stood twice must stand twice; a line that mentions `docs/releases/` is not counted), and every older section of `origin/<base>` is still there, heading and lines unchanged. The detail names the first lost line or the first older section that is missing or changed. Repair: read the base copy with `git show origin/<base>:CHANGELOG.md`, put the lost line back into the new section, or restore the older section line for line, heading included. Never reword an entry to make the leg pass.

### `tag_absent`

Proves: the tag `vX.Y.Z` is not in the tag list of `origin`, and the list could be read. Not repairable by an edit: a tag that exists means the version is released, and an unreadable list means the network or the remote is wrong. The next sentence tells the owner to type the next version, or to fix the remote and run again.

### `source_tags`

Proves: `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` names the newest release tag, every name in it is a release tag, and the generator's own `--check` over those tags finds the file up to date, so the names and every hash are what the generator would write. Repair: run the generator the way the Retire data item says, with the previous release tag (and every older tag you still retire from), so it writes the file; never edit the tuple or a hash by hand, because a hand edit fails this same leg. If the detail says the generator could not run (an exit other than 0 or 1), fix what it names (for example a tag that is not fetched) and run the generator again; if it still cannot run, STOP `E-CHECK`.

### `notes`

Proves: `docs/releases/vX.Y.Z.md` exists and holds no template token. Above the `CHECK` lines the script prints up to 10 lines `  docs/releases/vX.Y.Z.md:<n>: <text>` for the offending lines. Repair: write the file from the template as the Release notes item says if it is missing; otherwise replace each printed token with real text: the version for `X.Y.Z`, the release date for `YYYY-MM-DD`, and real words for a bracketed placeholder (a bracket that starts with a capital, or a lowercase bracket of two or more characters that does not follow a word character or a closing bracket, unless it is a link `[text](url)` or a reference label; a subscript such as `table[key]` is not a placeholder, and the script does not print it). Replace only the tokens the script printed. Do not delete a line only to make it pass.

### `scope`

Proves: every path in the index (every path the merge changed, in the pull request form) is one of the four fixed prep paths, `docs/releases/vX.Y.Z.md`, or a file under `.dev/tasks/`. The first other path fails it, named in the detail. Two more readings are added to that rule: the staged paths of the `--docs` check (a task file or a path outside the protected folders passes; a staged prep path or a path inside a protected folder fails), and, in the pull request form, the paths a docs commit of the pull request changed (whoever else changed them too, unless they are inside a protected folder). Not repairable by an edit: that path is not one of the five and is not this skill's, so the skill does not unstage or delete it. STOP `E-CHECK` naming the path; the owner decides what to do with it. Staged task files pass the leg and are not a failure: the detail says how many there are and that they must stay out of the prep commit, which is why the pathspec form of the commit line is used (the rule is in Wave 2 of `SKILL.md`).
