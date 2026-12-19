2b7aaeebd3889901bb566d78b21f2d2824078076
family: changelog-entry-shape
defect form: the Unreleased entry has more than the two sentences and not the heading the brief gives
command: grep -nE "^### Changed|^- The new" CHANGELOG.md
before:
7:### Changed: /sc:release-prep makes its fixed edits and its two commits with a script (issue 1474)
9:- The new `scripts/release_prep_write.py` sets the version in the two version files, cuts the changelog, regenerates the retire data, and makes the prep commit and the docs commit. The prep skill now calls it, so the session writes only the release notes. `scripts/release_prep.py` stays read-only and still runs every check.
19:### Changed: `/sc:issue --create` reads, screens and judges every issue before it posts (issues 963 and 1050)
34:- The new hook `ask-format-check.sh` runs before `Bash`, `AskUserQuestion`, `Write` and `Edit` calls and at `Stop` and `SubagentStop`. It ships in `warn` mode, blocks nothing unless the owner switches `enforce` on, and fails open when `jq`, `superclaude` or the check is unavailable.
48:### Changed: release testing starts the Coder test template build
55:### Changed: release prep runs the docs update before the merge, with no tag needed
85:### Changed: Ponytail is off by default (issue 1252)
103:### Changed: /sc:post-release reads its git answers from a script, leaves an honest run status and is never a worker (issue 1386)
175:### Changed: `superclaude sweep`, `asks` and `issue-watch` (issues 1142, 1263, 1285, 1347, 1062, 1105 and 753)
coupled sites: CHANGELOG.md:7-9 only
family: prep-items-body-length
defect form: a Part 1 body of Version, Changelog cut or Retire data longer than one sentence
command: grep -n "Made by the writer" src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md
before:
17:Made by the writer's `edit` call, which sets the line `version = "X.Y.Z"` in `pyproject.toml` and the line `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py` and leaves a file that already holds `X.Y.Z` as it is. The third place the page names (the output of `uv run superclaude --version`) follows from those two.
21:Made by the writer's `edit` call, which moves every line under `## [Unreleased]` into a new dated `## [X.Y.Z]` section with the link to the release notes and leaves a section that already exists as it is. If the section exists but the heading or the link is wrong, repair that part by hand and leave the entries alone.
29:Made by the writer's `edit` call, which runs the generator with the names the tuple `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` holds and the newest release tag, and writes the file. The tuple and the hashes are generated: they are never edited by hand.
coupled sites: the three Part 1 bodies of src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md (lines 17, 21 and 29)
after:
7:### Changed: /sc:release-prep makes its fixed edits and commits with a script (issue 1474)
9:- The new `scripts/release_prep_write.py` sets the version in the two version files, cuts the changelog, regenerates the retire data, and makes the prep commit and the docs commit. The prep skill now calls it, so the session writes only the release notes.
19:### Changed: `/sc:issue --create` reads, screens and judges every issue before it posts (issues 963 and 1050)
34:- The new hook `ask-format-check.sh` runs before `Bash`, `AskUserQuestion`, `Write` and `Edit` calls and at `Stop` and `SubagentStop`. It ships in `warn` mode, blocks nothing unless the owner switches `enforce` on, and fails open when `jq`, `superclaude` or the check is unavailable.
48:### Changed: release testing starts the Coder test template build
55:### Changed: release prep runs the docs update before the merge, with no tag needed
85:### Changed: Ponytail is off by default (issue 1252)
103:### Changed: /sc:post-release reads its git answers from a script, leaves an honest run status and is never a worker (issue 1386)
175:### Changed: `superclaude sweep`, `asks` and `issue-watch` (issues 1142, 1263, 1285, 1347, 1062, 1105 and 753)
after:
17:Made by the writer's `edit` call, which sets the line `version = "X.Y.Z"` in `pyproject.toml` and the line `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py` and leaves a file that already holds `X.Y.Z` as it is.
21:Made by the writer's `edit` call, which moves every line under `## [Unreleased]` into a new dated `## [X.Y.Z]` section with the link to the release notes and leaves a section that already exists as it is.
29:Made by the writer's `edit` call, which runs the generator with the names the tuple `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` holds and the newest release tag, so the tuple and the hashes are generated and never edited by hand.
