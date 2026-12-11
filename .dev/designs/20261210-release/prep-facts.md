# Release prep: the facts, for the packaging brainstorm

Written 11 Dec 2026 for the brainstorm that decides how prep, testing and release are packaged (modes of one skill, a pipeline that nests release-testing, or separate skills). This file records facts only. It makes no design choice, and `design.md` has no prep text (an unapplied draft was discarded on the coordinator's hold). Every line was read in this checkout (`clayphi/release-skill` at `8ab4037dc`) unless it says UNVERIFIED.

## What prep is today (`docs/developer-guide/release-procedure.md`, Steps 1 to 6)

- **Step 1, choose the version.** A person applies the semver table of `src/superclaude/rules/core/changelog_maintenance.md`: MAJOR for breaking changes, MINOR for new features, PATCH for fixes and docs. A removed command, flag, core file or MCP server is breaking (the page's own sentence; 5.0.0 is the example).
- **Step 2 item 1.** Precondition: RELEASE must already be an ancestor of DEVELOPMENT (`git merge-base --is-ancestor origin/<release> origin/<development>`), else do the merge-back first.
- **Item 2, version.** Same string in `pyproject.toml` (line 7, `version = "6.1.0"`) and `src/superclaude/__init__.py` (line 8, `__version__`); `superclaude --version` prints `__version__`. `uv.lock` holds the version too but is git-ignored (`.gitignore:222`), so it is never edited.
- **Item 3, changelog cut.** Move every entry under `## [Unreleased]` into `## [X.Y.Z] - YYYY-MM-DD` directly below it, leave `[Unreleased]` empty, link the notes file. Entry headings are free text (`### Breaking: ...`, `### New command: ...`, `### Added`, `### Fixed`, `### ccsession: ...`); only `Breaking` and `New` are consistent signals. Today's `[Unreleased]` holds two `### Breaking` headings.
- **Item 4, release notes.** `docs/releases/vX.Y.Z.md` from `~/.claude/templates/workflow/changelog_template.md` (`src/superclaude/templates/workflow/changelog_template.md`, 351 lines, frontmatter plus about 20 sections full of placeholders such as `X.Y.Z`, `YYYY-MM-DD`, `[SHORT DESCRIPTION]`). The file is the body of the GitHub release (`gh release create --notes-file`). `changelog_maintenance.md` lines 77 to 103 say a detailed file is needed for MAJOR and MINOR, breaking changes and 10 or more files, and not for small patches. The 6.1.0 example is 196 lines.
- **Item 5, retire data.** `git fetch --tags`, then `uv run python scripts/gen_retired_install_data.py --tag <previous> [--tag <older> ...]`, then the same with `--check`. It writes `src/superclaude/cli/install_retired_data.py`. Today `SOURCE_TAGS = ("v5.0.0", "v6.0.0", "v6.1.0",)`. A skipped release keeps retiring older names only if every older tag is passed.
- **Item 6, open the prep PR** into DEVELOPMENT with `/sc:pr-submit --monitor 3 --head <branch> --base <development> --title "chore(release): prepare X.Y.Z"` (page line 67; plain `gh pr create` is the fallback). It needs one approving review or the owner's bypass and is merged by a person.
- **Step 6 of the page** is post-release follow-through, not prep.

## What a real prep PR touched (6.1.0: commit `5772d21ad`, PR 657)

`CHANGELOG.md`, `docs/releases/v6.1.0.md`, `pyproject.toml`, `src/superclaude/__init__.py` (the four the page lists), plus `CLAUDE.md` (version headings), `docs/getting-started/upgrading.md` and `tests/observe/golden_release1_surface.json` (not on the page). Today `CLAUDE.md` has no version heading and the upgrade page still says 6.0.0, so those extra files drift and nothing pins them.

## What already exists (searched: `scripts/`, `src/superclaude/cli`, the skills, the Makefile, `sc-release-split-protocol`)

- Only `scripts/gen_retired_install_data.py` does a prep step. No script, CLI verb or skill bumps a version, cuts a changelog or fills the notes template. `sc-release-split-protocol` has no semver, version or changelog logic (it analyses a spec).
- `/sc:git commit` exists but starts only from a line a person typed (`commands/git.md`), so a skill cannot call it. `/sc:pr-submit --monitor 3` opens the prep PR (page line 67 already uses it).
- Repo rule (`CLAUDE.md`, worktrees section): a session never makes its own worktree; only a script that creates and removes its own temporary checkout may use `git worktree add`.

## What the other pieces already check (so prep and its neighbours do not duplicate)

- Piece 2 `promote.sh check` line 4 (at promotion, before testing): `pyproject.toml`, `__init__.py` and the newest versioned changelog section agree on one version, `## [Unreleased]` holds no entries, the tag is not listed; else it refuses `version_not_ready`. Its row B1 (in testing, waivable) checks `docs/releases/vX.Y.Z.md` exists. Its default commit is the development tip, `--commit` names another.
- This design's `before` `PREP` legs (phase 2, before the merge): tag absent, `[Unreleased]` empty, `SOURCE_TAGS` names the newest tag. Nothing checks the notes file for left-over template placeholders, and nothing before the release merge checks that the retire list is current.
- Piece 2's HANDOFF item 5 says prep runs on DEVELOPMENT before testing, so the tested commit is the shipped commit; it does not say who runs prep.

## Order the owner gave (11 Dec, 3:40 PM Central)

prep, then release-testing, then release, then post-release. Prep ends with `next: /sc:release-testing`; release-testing's `check` confirms the prep merged. Prep PR is a normal (not frozen) pr-submit PR the owner merges by hand.

## Open points the brainstorm decides (not decided here)

1. Packaging: modes of one skill, a pipeline that nests release-testing and waits for PASS and the go, or separate skills. Size ceilings that bind a single skill: `SKILL.md` at most 127 lines, command at most 100 (closeout's sizes).
2. Which prep steps need a script and which are typed lines (nothing exists to reuse for the version bump, the changelog cut or the notes).
3. How the version is proposed (headings as evidence, owner confirms) and what the confirmation names.
4. Whether prep also fixes the files that restate the version in prose (see the 6.1.0 list above).
5. What the go of each phase covers, given the worker contract (a go names its exact scope; the skill is never-as-worker).

<!-- END -->
