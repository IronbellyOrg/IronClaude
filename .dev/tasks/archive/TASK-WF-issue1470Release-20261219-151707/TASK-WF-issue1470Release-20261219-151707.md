---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1470Release-20261219-151707
version: "1"
priority: Medium
created_date: "2026-12-19"
---

# Release prep picks the version by rule and every changelog heading carries a label (issue 1470)

Source: ./source.md
Goal: `scripts/release_prep.py propose` with no version picks one version by the X.Y.Z rule of the issue and prints the part raised and the reasons; every `###` heading under `[Unreleased]` carries one of five labels, and `propose` and `check` name any that does not; the rule file, the release page, the skill and the command say the same rule.

## Constraints

- Build small (Clay's order in the source): reuse `_section`, `_vt`, `_show`, `refuse`, `emit` of `scripts/release_prep.py` and `_shipped_files` and `_shipped_skills` of `scripts/gen_retired_install_data.py` by import; copy none of them. Delete first: the three-candidate printer and the tests and prose that pin it go away.
- Keep the change to `propose` and the label check. Do not add a second check mode, a flag, a configuration value or a new rules file. A typed version still works and must be above the newest tag, as it does today.
- One small test per behaviour in the existing files of `tests/release_prep/`. No test pins skill or command wording, no test per refusal code, no edge-case matrix, no recorded fixture.
- Plain English and no em or en dashes in every changed text. Every heading added to `CHANGELOG.md` under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit `src/superclaude/` and the repository files only. Do not stage anything under `.claude/`; run `make sync-dev` if a local copy is wanted.

## Phase 1: The script picks the version and checks the labels

## Task 1: Replace the three-candidate printer in scripts/release_prep.py with the rule

Edit `scripts/release_prep.py` only.

- Add `import gen_retired_install_data as gen` beside the other imports. The script is run as `python scripts/release_prep.py`, so its folder is on the import path.
- Add a constant `LABELS = ("Breaking", "New", "Changed", "Removed", "Fixed")`, the number `LARGE = 20`, and a pattern that matches a heading starting `### <label>:`.
- Add `_heads(text, name)` (the `###` lines of `_section(text, name)`) and `_unlabelled(heads)` (the headings that do not match the pattern).
- Add `_shipped(ref)` that returns the commands, skills and agents names at a ref as three sets, using `gen._shipped_files(gen.REPO, gen.COMMANDS_DIR, gen.COMMAND_EXCLUDE, ref)`, `gen._shipped_skills(gen.REPO, ref)` and `gen._shipped_files(gen.REPO, gen.AGENTS_DIR, gen.AGENT_EXCLUDE, ref)`. No new `git` or `gh` call is added to the script.
- Add `_pick(newest, then, now, heads)` that returns the version, the part (`X`, `Y` or `Z`) and the reasons, by the rule in the source: X for a removed command, a removed skill whose name does not end in `-protocol`, a heading starting `Breaking:`, or `LARGE` or more headings that do not start with `Fixed`; otherwise Y for any added command, skill or agent, any removed agent or `-protocol` skill, or any heading that does not start with `Fixed`; otherwise Z. The version is `(a+1,0,0)`, `(a,b+1,0)` or `(a,b,c+1)` from the newest tag as integers, so 6.9.0 followed by a minor part gives 6.10.0 with no roll over. The reasons name the removed or added names (at most five of each, then a count) and the count of non-`Fixed` headings against 20.
- Replace `_facts` (it has the one caller `cmd_propose`) with a function that reads `CHANGELOG.md` at `origin/<base>` through `_show`, reads the shipped names at the newest tag (`v<newest>`) and at `origin/<base>` through `_shipped`, and prints one line `proposed X.Y.Z (part P): <reasons>`. In `cmd_propose` the no-version branch then ends with `emit("PROPOSED", ..., version=<picked>, base=base)` whose next text says to run `/sc:release-prep` with that version to start prep. A failed `_shipped` read (a `subprocess.CalledProcessError`) is refused through `_git_failed`.
- Before any version is picked, if `_unlabelled` finds a heading under `[Unreleased]` at `origin/<base>`, print each one and end with `refuse("unlabelled_heading", ...)` that tells the person to label them; no version is printed.
- In `_leg_entries_kept`, read the base `[Unreleased]` headings with `_heads` and fail the leg when `_unlabelled` finds any, adding their names to the detail line. The leg's other results stay as they are.
- Update the module docstring: `propose` with no version picks one version by the rule, and the one import beside the standard library is the sibling generator.

Acceptance criteria:
- Start state: none, reads no runtime id at start: scripts/release_prep.py:683
- `propose` with no version prints one line holding the version, the part (X, Y or Z) and the reasons, then the last line `RELEASE_PREP PROPOSED version=<picked> ...`; the words `candidates:` and the function `_facts` are gone from `scripts/release_prep.py`.
- With an unlabelled heading under `[Unreleased]`, `propose` prints that heading, ends with `REFUSED token=unlabelled_heading`, and prints no picked version; `check ... --base <ref>` fails the `entries_kept` leg and names the heading.
- Callers still work: `cmd_propose` is the only caller of the replaced printer; `_leg_entries_kept` is reached through the `LEGS` table of `_run_legs`; `scripts/release_prep_write.py` still imports `release_prep` by name; `release.sh` and `promote.sh` still run the candidate's own `scripts/release_prep.py check --at` from a private checkout, which has `scripts/gen_retired_install_data.py` beside it.
- `uv run --no-project python scripts/release_prep.py propose` run in this checkout starts and prints a `RELEASE_PREP` last line, with no import error.

## Phase 2: The script is tested

## Task 2: Add the script tests and fix the fixtures the rule breaks

Depends on: Task 1

Edit `tests/release_prep/conftest.py`, `tests/release_prep/test_propose.py`, `tests/release_prep/test_check.py` and `tests/release_prep/test_script_rules.py`.

- `conftest.py`: put `ROOT / "scripts"` at the front of `sys.path` before `release_prep.py` is loaded, so its import of the generator resolves. Give `World` a dict `shipped` (ref to a triple of sets, default three empty sets) and make the `world` fixture replace `rp._shipped` with a lookup in it, so no test runs real git for the shipped lists. Label the changelog fixtures: `### New` becomes `### New: an entry` at `conftest.py:56` and `:224`, and the same change at `test_check.py:11,17,570,575,658,659,669,670`, so base `[Unreleased]` fixtures hold labelled headings.
- `test_propose.py`: replace `test_propose_readonly_no_version_prints_facts_and_picks_none` (it expects three candidates) with one test of the behaviour: a world where the newest tag is 6.1.0 and a command is missing at the tip prints a line holding `7.0.0`, part `X` and the command name, and the last line is `PROPOSED version=7.0.0`; and with a heading `### Added: x` under `[Unreleased]` at `origin/<base>`, the run exits 1 with `token=unlabelled_heading`, names the heading and holds no `version=`. Fix the assertion at line 511 that mentions `candidates:`.
- `test_propose.py`: add one `_pick` test with four rows, one for each part and one for the roll over: a removed command gives X; a removed agent alone gives Y; only `Fixed:` headings and no names gives Z; newest 6.9.0 with a `New:` heading gives 6.10.0. The existing `test_tag_sort_release_tags_sort_by_number_and_ignore_other_names` already shows 6.10.0 sorting above 6.9.0 and stays as it is.
- `test_propose.py`: add the replay test of the issue: for 5.0.0, 6.0.0, 6.1.0, 6.4.0, 6.4.1 and 6.5.0 it reads the `###` headings of the `[X.Y.Z]` section of `CHANGELOG.md` at the release tag (the commit `52558486a` for 6.5.0, whose tag does not exist yet) and the shipped names at that release and at the one before it (`v3.9` for 5.0.0, the nearest tag below it), calls `_pick`, and asserts the part and the main reason of each. Past headings carry no labels, so a heading counts unless it starts with `Fixed`. The expected table says, in a comment on each such row, where the rule differs from what shipped: 6.1.0 X (shipped as a minor), 6.4.0 X (shipped as a minor), 6.4.1 Y (shipped as a patch). The test skips with a reason when a tag or the commit is not present (a shallow clone), as `tests/cli/test_install_retired_files.py` does.
- `test_check.py`: add one test that a base whose `[Unreleased]` holds an unlabelled heading fails the `entries_kept` leg and names it.
- `test_script_rules.py:141`: add `gen_retired_install_data` to the allowed set of imports.

Acceptance criteria:
- `uv run pytest tests/release_prep -q` passes; the new tests fail when the matching code of Task 1 is reverted (the no-version test fails on the old three-candidate printer).
- The replay test runs (not skipped) in this checkout, where the tags v5.0.0, v6.0.0, v6.1.0, v6.4.0 and v6.4.1 exist, and its table shows the three notes where the rule differs from what shipped.
- Tests that depend on the changed code keep passing: `tests/skills/test_release_prep_recovery.py` and `tests/skills/test_release_prep_ends_at_open_pr.py` (they use `World` from `conftest.py`) and `tests/release_prep/test_docs_sync.py`, `test_no_rerun.py`, `test_parity.py` and `test_proof_selectors.py`.
- The test files grow by no more than the five small tests above plus the fixture edits.

## Phase 3: The rule file and the release page agree

## Task 3: Give the rule file and the release page the same rule and the five labels

Edit `src/superclaude/rules/core/changelog_maintenance.md` and `docs/developer-guide/release-procedure.md` (Step 1). There is no plugin or other mirror of either file.

- `changelog_maintenance.md`: in Mandatory Process, change the `### Added` and `### Fixed` example under `## [Unreleased]` to labelled headings (`### New: ...`, `### Fixed: ...`) and replace the `Categories:` line with the five labels `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`, each heading starting with one of them. In Step 6 change the `### Added` example the same way. Replace the three bullets of the Semantic Versioning section with the X, Y and Z rule table of the source, saying that `release_prep.py propose` picks the version by it and that numbers do not roll over (6.9.0 is followed by 6.10.0).
- `release-procedure.md` Step 1: replace the MAJOR, MINOR and PATCH table and the sentence under it with the same rule table, the same labels and the statement that `/sc:release-prep` with no version picks the version and says why, while a typed version above the newest tag still works. The two files use the same wording for the table.

Acceptance criteria:
- Start state: none, reads no runtime id at start: src/superclaude/rules/core/changelog_maintenance.md:64
- Both files hold the same three-row rule table, the same five labels, and no `### Added` example; `grep -n "### Added" src/superclaude/rules/core/changelog_maintenance.md` finds nothing.
- `tests/docs/test_release_procedure.py` still passes, and `src/superclaude/rules/core/ib_agent_core.md` and `DIRECTORY_STRUCTURE.md`, which mention the rule file by name, still point at a file that exists.

## Phase 4: The skill, the command and the changelog say it

## Task 4: Say in the skill, its ref and the command that the version is picked, and delete the tests that pinned the old words

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, `src/superclaude/commands/release-prep.md`, `tests/skills/test_release_prep_protocol.py` and `tests/commands/test_release_prep_command.py`.

- `SKILL.md`: in the Wave 1 bullet that starts `With no version the script printed facts`, say the script printed one line with the picked version, its part and its reasons, and the skill shows that line and tells the person to run the command again with that version to start prep; remove the three candidates, the "name at most one version by the rule of Step 1" and "the owner types the version" wording. Fix the matching row of the Error handling table (`No version: PROPOSED ...`) and the `Choose the version for the owner` bullet of Will Not Do, which becomes a bullet saying the skill reports the version the script picked and does not choose one of its own. Keep the script's rule out of the skill: it says what to tell the person and no more.
- `refs/prep-items.md`: say `X.Y.Z` is the version `propose` picked or the person typed; reword `version_format` (the person chooses a higher version when a typed one is not above the tag); under `entries_kept` add that an unlabelled heading under `[Unreleased]` at the base is not repairable here: STOP `E-CHECK` naming the heading, and the heading is labelled in a change to the development branch.
- `commands/release-prep.md`: change the second paragraph sentence `With no version it only proposes one and writes nothing` to say it picks one version by the rule, prints why and writes nothing, and make the `Choose the version for the owner` Will Not bullet the same bullet as in the skill, so the two lists stay equal.
- Tests: delete `test_the_no_version_bullet_of_wave_1_shows_the_facts_and_says_the_owner_types_the_version` and `test_will_not_do_says_the_skill_does_not_choose_the_version_and_the_owner_types_it` from `tests/skills/test_release_prep_protocol.py`, and `test_the_command_will_not_block_says_it_does_not_choose_the_version_and_the_owner_types_it` from `tests/commands/test_release_prep_command.py`. They pin removed wording, and no replacement prose test is added. The existing test that the command and skill Will Not lists are equal stays.

Acceptance criteria:
- Start state: none, launch path unchanged: src/superclaude/commands/release-prep.md:22
- `grep -rn "three candidates\|the owner types the version\|the owner types it" src/superclaude/skills/sc-release-prep-protocol src/superclaude/commands/release-prep.md` finds nothing.
- `uv run pytest tests/skills/test_release_prep_protocol.py tests/commands/test_release_prep_command.py tests/skills/test_release_prep_recovery.py tests/skills/test_release_prep_ends_at_open_pr.py tests/skills/test_release_prep_runs_post_release.py -q` passes, and `make verify-sync` shows no difference after `make sync-dev`.
- The skill and the command say the version is picked by the script and name no rule detail of their own beyond what to tell the person.

## Task 5: Add the changelog entry

Depends on: Task 3

Edit `CHANGELOG.md`. The six headings now under `[Unreleased]` already start with `Changed:` or `New:`.

- Add one heading at the top of `## [Unreleased]`: `### Changed: release prep picks the version by rule and every changelog heading carries a label (issue 1470)`, with two or three plain bullets: `release_prep.py propose` with no version picks X, Y or Z and prints the reasons (what the parts mean, and 20 headings that are not `Fixed` make X); `propose` and `check` name a heading under `[Unreleased]` that does not start with one of the five labels; the rule file and the release page give the same rule. No em or en dashes.

Acceptance criteria:
- Every `###` line between `## [Unreleased]` and `## [6.5.0]` starts with one of the five labels; the new heading is the first of them.
- `uv run --no-project python scripts/release_prep.py propose` run on this branch no longer refuses for an unlabelled heading under `[Unreleased]` (it may refuse for another reason, such as HEAD not holding the development tip).
