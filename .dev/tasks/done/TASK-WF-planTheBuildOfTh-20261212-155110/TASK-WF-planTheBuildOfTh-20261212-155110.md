---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planTheBuildOfTh-20261212-155110
version: "1"
priority: Medium
created_date: "2026-12-12"
---

# Build the post-release update of issue 1270 (three-branch release model)

Source: ./source.md
Goal: `/sc:post-release` matches the release tag by exact name, stops when there is none, diffs from the tag of the last post-released manifest, and no longer writes the two hand-test guides (workstreams D and E), with the routing text, fixture, user docs, changelog and four new tests changed to match, in 16 existing files and no new product file.

## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).

## Phase 1: Delete the guide templates and keep the install snapshot green

## Task 1: Delete both guide templates and their two install-snapshot lines

Covers design section 2.3 rows E16, E17 and E18 and section 4.2 step 1.

Remove `src/superclaude/skills/sc-post-release-protocol/templates/user-test-guide.md` and `src/superclaude/skills/sc-post-release-protocol/templates/sysop-test-guide.md` with `git rm`. In `tests/unit/test_cli_install.py`, delete the two list lines in the skills snapshot that name `sc-post-release-protocol/templates/sysop-test-guide.md` and `sc-post-release-protocol/templates/user-test-guide.md`; leave every other entry. Do this in one task because the snapshot test fails if only one side changes.

Acceptance criteria:
- Neither template exists under `src/superclaude/skills/sc-post-release-protocol/templates/`; the folder still holds `post-release-manifest.json` and `post-release-report.md`.
- `tests/unit/test_cli_install.py` no longer names either template and no other line of that file changed (`git diff` of the file shows exactly two removed lines).
- `uv run pytest tests/unit/test_cli_install.py -q` passes with both templates deleted and both snapshot lines removed.

## Phase 2: Behaviour edits in SKILL.md

## Task 2: Resolve the tag by exact name, stop when there is none, and guard the fetch

Depends on: Task 1

Covers design section 2.1 rows E1, E2, E3 and E4 in `src/superclaude/skills/sc-post-release-protocol/SKILL.md`.

Replace the `**Required:**` bullet of Wave 0 (it ends with the sentence about the tag "whose name contains it") with the E1 text: exact name, `git check-ref-format refs/tags/<version>`, both lookups `git tag --list -- <version>` and `git ls-remote --tags origin refs/tags/<version>`, the printed ref must equal `refs/tags/<version>`, no fetch in this wave. Replace the `**STOP**` bullet that mentions "the user has not confirmed a pre-tag run" with the E2 text (the one-sentence "No tag `<version>` found locally or on origin ..." message and the two other stop sentences, "tag exists only locally" and "tag not found locally and origin could not be reached"). In the error table, replace the `<version>` not tagged row with the E3 row. Add the E4 paragraph `**The tag must be local after the fetch.** If `<version>` is not in `git tag --list` after the fetch above, STOP.` directly after the Anchor paragraph, with a blank line on each side, and leave the Anchor paragraph itself byte for byte unchanged.

Acceptance criteria:
- SKILL.md contains `git check-ref-format refs/tags/<version>`, `git tag --list -- <version>`, `git ls-remote --tags origin refs/tags/<version>`, `tag exists only locally`, `origin could not be reached`, the E2 sentence beginning ``No tag `<version>` found locally or on origin``, and `**The tag must be local after the fetch.**`.
- SKILL.md contains neither `whose name contains it` nor `pre-tag`.
- The Anchor paragraph and the WARN bullet ending `then continue, anchored to the tag` are unchanged, and exactly one line contains `then continue, anchored to the tag`.
- None of the new lines matches the write-verb regex of `tests/skills/test_worker_contract.py` (`WRITE_VERB_RE`), checked by running that regex over the new text.

## Task 3: Take the diff baseline from the tag of a prior manifest

Depends on: Task 2

Covers design section 2.1 rows E5 and E6 in `src/superclaude/skills/sc-post-release-protocol/SKILL.md`.

Replace the `- **Detect previous release tag**` bullet with the E5 text (the highest tag strictly below `<version>` among prior manifests that name a `tag`, compared as version numbers, else ground-up). Keep the label `Detect previous release tag` and the field name `previous_tag`. Apply the three E6 replacements in the mode-detection text: the search line, the ground-up condition and the additive condition, using the exact before and after wording of the E6 table.

Acceptance criteria:
- The line starting `- **Detect previous release tag**` contains `name a `tag``, `version numbers` and `ground-up`.
- SKILL.md contains neither `newest first` nor `under the repo's version scheme`, and the mode-detection text says `all three workstreams` for the ground-up mode and `names a tag below` for both modes as E6 specifies.
- The RUN header field `previous_tag` is still present and unchanged.

## Task 4: Reword the release step and the frontmatter description

Depends on: Task 3

Covers design section 2.1 row E7 in `src/superclaude/skills/sc-post-release-protocol/SKILL.md`.

Replace `The release gate tags the version.` with `The release step tags the version and merges the release back into the default branch.` (the audience list "user, operator, or sysop" in that sentence stays). In the frontmatter `description`, replace the fragment naming "install/deploy scripts (validated by real end-to-end runs), and human-run e2e test guides" with the E7 wording, and replace "fully documented, installable by a brand-new user, and hand-testable" with "fully documented and installable by a brand-new user".

Acceptance criteria:
- SKILL.md contains no `release gate` and no `human-run e2e test guides` and no `hand-testable`.
- The frontmatter is still valid YAML between the two `---` lines (the file parses with a YAML loader).

## Phase 3: Delete workstreams D and E from the skill and the command

## Task 5: Delete workstreams D and E from SKILL.md

Depends on: Task 4

Covers design section 2.2 (row E8, all rows of its table) in `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, and the sweep of section 3.

Apply every row of the E8 table by its text: `five workstreams` to `three workstreams`, delete both bullets for D and E, the counts and ranges (write `A-C` and `A to C` with plain hyphens), `A/B/C/D/E` to `A/B/C`, `while D is a full tasklist` to `while C is a full tasklist`, delete the two paragraphs for D and E and the blank line after each, drop the `(D)` and `(E)` items from the two output lists, replace the output-location bullet with the E8 text, delete the `"D":{...},"E":{...}` part of the `workstream_results` example, fix the per-workstream header text, and change `(no deploy assets, no sysop surface)` to `(no deploy assets)`.

Acceptance criteria:
- None of the tier-one patterns of design section 3 matches SKILL.md: `\bfive[ -]workstreams?\b`, `A/B/C/D/E`, `[Ww]orkstreams? [DE]\b`, `\([DE]\)`, `\bwhile D\b`, `\brelease gate\b`, `"[DE]":\{`, `\b[DE]_(?:user|sysop)_e2e_guides\b`, and the range pattern for A to E (with a hyphen, en dash or arrow).
- None of the tier-two patterns matches SKILL.md: `[Tt]est guides?`, `[Ss]ysop[- ](?:guides?|surface|facing|only)`, `\bA/D\b`, `and/or E`, `\bupdate guide\b`. The word `sysop` alone stays where it is an audience word.
- No double blank line is left where the D and E paragraphs were removed, and the RESULT header example is valid JSON-like text with keys A, B and C only.

## Task 6: Remove the guides and the release gate from the command file

Depends on: Task 5

Covers design section 2.4 row E19 in `src/superclaude/commands/post-release.md`.

Apply E19: the frontmatter description and the Required Input sentence say `release step` and no longer name human-run e2e test guides; the Options row for `--output` says `report and manifest`; the Behavioral Summary says `three workstreams` and lists only A, B and C; the Boundaries line says `three-workstream`. Keep the usage lines, the Activation text and the lines that cite `post-release.md:15,35-36` in place (do not move them), and add no `--base` option.

Acceptance criteria:
- The command file contains no `test guides`, no `release gate`, no `five workstreams`, no `**D`, no `**E`, and no `--base`.
- `uv run pytest tests/skills/test_post_release_base_branch.py -k "command_has_no_base_flag" -q` passes.

## Phase 4: Refs and templates

## Task 7: Align the additive-diff reference with the manifest baseline

Depends on: Task 5

Covers design section 2.3 rows E9, E10 and E11 in `src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md`.

E9: replace the sentence ending `plus the `<version>` section of `CHANGELOG.md`.` with the E9 text (every changelog section above the baseline up to `<version>`, read from the file at the tag with `git show <tag>:CHANGELOG.md`, headings may omit the leading `v`). E10: add one bullet after the `Mark removed capabilities` bullet in Step 5 that tells the run to drop `D_user_e2e_guides`, `E_sysop_e2e_guides` and any coverage field whose name contains `guide` when carrying entries forward and to leave earlier guide folders in place. E11: remove the D and E mappings from the delta table as the E11 row lists (drop `D (test guide), `, `A (update), D (update guide)` to `A (update)`, `A/D` to `A`, `B and/or E` to `B`, `all five workstreams` to `all three workstreams`).

Acceptance criteria:
- The file contains `git show <tag>:CHANGELOG.md` and the new Step 5 bullet with `D_user_e2e_guides`; that bullet is the only line of the file that contains `D_user_e2e_guides` (the named exception of the sweep).
- The file contains no `update guide`, no `A/D`, no `and/or E`, no `test guide` and no `five workstreams`.

## Task 8: Remove workstreams D and E from the playbook

Depends on: Task 5

Covers design section 2.3 row E12 in `src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md`.

Change `five` to `three` in the first lines, delete the two contents lines for D and E, change `(D)` to `(A)` in the line E12 names, and delete the blank line, the `---` line and the blank line before the D section together with the D and E sections, so the file ends after the C section.

Acceptance criteria:
- The playbook has no `Workstream D`, no `Workstream E`, no `(D)`, `(E)`, and no `test guide`; it ends with the end of the C section and no trailing separator line.
- The sections for A, B and C are unchanged except for the `five` to `three` and `(D)` to `(A)` edits.

## Task 9: Reword the golden-rule reference so it no longer names workstream D or E

Depends on: Task 5

Covers design section 2.3 row E13 in `src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md`.

Replace the rule that names workstreams D and E with `In every workstream, every claim about behavior (an expected result, a usage line) must trace to source`, replace the sentence about workstream E finding no sysop surface with `A repo having no-install-surface is a correct outcome stated plainly`, and delete the sysop example line. Leave the three plain-word lines the design names as unchanged.

Acceptance criteria:
- The file has no `Workstream E`, no `workstreams D and E` and no `sysop` example line, and still holds its honesty rules about never fabricating coverage or results.

## Task 10: Remove the D and E fields from the manifest template

Depends on: Task 5

Covers design section 2.3 row E14 in `src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json`.

Delete the `user_guide` and `sysop_guide` coverage fields and the `D_user_e2e_guides` and `E_sysop_e2e_guides` objects, and fix the commas the deletions leave (the `"install": "n/a",` line loses its comma and the closing brace before the deleted objects loses its comma).

Acceptance criteria:
- The template parses with a JSON loader (`uv run python -c "import json,sys; json.load(open(sys.argv[1]))" <file>`).
- Its `workstreams` keys are exactly `A_user_docs`, `B_tech_docs` and `C_install_deploy`, and no coverage-checklist row has a key containing `guide`.

## Task 11: Remove the D and E sections from the report template

Depends on: Task 5

Covers design section 2.3 row E15 in `src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md`.

Apply E15: the previous-release line becomes `- **Baseline (last post-released tag):** `<prev_tag>` (or `none, ground-up run`)`; drop `; no sysop surface` from the example; remove the D and E columns of the coverage table (header, separator and each row lose two cells); delete the D section, the E section and the blank line after them; change the placeholder range A to E to `<A-C>` with a plain hyphen; delete the `Test guides` line of the artifacts list. Leave the Suggested next step text unchanged.

Acceptance criteria:
- The template has no `Test guides`, no `sysop surface`, no column or section for D or E, and the baseline line reads as E15 says.
- Every row of the coverage table has the same number of cells as its header.

## Phase 5: Tests

## Task 12: Add the exact-tag test and the baseline test

Depends on: Task 3

Covers design section 2.5 rows T1 and T2 in `tests/skills/test_post_release_base_branch.py`.

Add `test_tag_resolution_is_exact_and_untagged_route_is_gone` and `test_baseline_is_the_tag_of_a_prior_manifest` to the existing file, using its helpers (`_lines`, `_line_starting`). T1 asserts that SKILL.md contains the seven strings of the T1 row and contains neither `whose name contains it` nor `pre-tag`. T2 asserts that the line starting `- **Detect previous release tag**` contains `name a `tag``, `version numbers` and `ground-up`, that SKILL.md has no `newest first` and no `under the repo's version scheme`, and that `refs/additive-diff.md` contains `git show <tag>:CHANGELOG.md`. No network, no new file.

Acceptance criteria:
- Both tests pass on the edited tree: `uv run pytest tests/skills/test_post_release_base_branch.py -k "tag_resolution or baseline" -q`.
- Both tests fail when run against the unedited skill text (checked by running them against `git show HEAD:` copies of the two files, or by reverting one string temporarily and restoring it).
- Every existing test of the file still passes without a changed expected string.

## Task 13: Add the guide-removal sweep and the manifest-template test

Depends on: Task 11

Covers design section 2.5 rows T3 and T4 and the sweep of section 3 in `tests/skills/test_post_release_base_branch.py`.

Add `test_guides_d_and_e_are_gone` and `test_manifest_template_has_only_a_b_c`. T3 asserts that both guide templates are absent and that the tier-one and tier-two patterns of design section 3 find nothing in the skill folder and the command, with the scopes the section gives (tier two does not scan `refs/golden-rule-evidence.md` or `refs/fan-out-pattern.md`) and the one named exception (lines of `refs/additive-diff.md` that contain `D_user_e2e_guides`); write the en dash and the arrow as the Python escapes `\N{EN DASH}` and `\N{RIGHTWARDS ARROW}` so the test file stays ASCII, and keep the patterns case-sensitive. T4 loads the manifest template with `json.loads`, asserts the `workstreams` keys are exactly `A_user_docs`, `B_tech_docs` and `C_install_deploy`, and that no coverage-checklist row has a key containing `guide`.

Acceptance criteria:
- `uv run pytest tests/skills/test_post_release_base_branch.py -q` passes with all four new tests and every existing test.
- T3 fails if any one of the patterns is made to match (checked by adding the word `five workstreams` to a scratch copy of the text the test reads, then removing it).
- The test file contains no non-ASCII character.

## Phase 6: Routing guide, fixture, user docs and changelog

## Task 14: Drop the guides from the two post-release routing rows and recopy the plugin file

Depends on: Task 6

Covers design section 2.4 rows E20 and E21 in `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.

In the `Tagged-release follow-through` row, change `docs, install/deploy surface and human test guides with real validation` to `docs and install/deploy surface with real validation`. In the `post-release` routing-table row, change `docs/install/deploy/human-test surface current` to `docs/install/deploy surface current` and in step 3 `stop at observed external-surface results, manifest and human test guides` to `stop at observed external-surface results and manifest`. Edit only those tokens. Then copy the file byte for byte to the plugin path with `cp` and compare with `cmp`.

Acceptance criteria:
- The post-release routing row still holds all six phrases `<existing release tag>`, `supplied output`, `tagged commit`, `consolidated-plan gate`, `separate outward-action approval` and `never fabricated success`: `uv run pytest tests/core/test_how_we_work_routing_table.py -k S13 -q` passes.
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` exits 0, and `uv run pytest tests/commands/test_routing_plugin_parity.py tests/recommend -q` passes.
- No row added by another piece (release-testing, release, release-prep) is removed or reworded; `git diff` of the file shows changes only in the two post-release rows.

## Task 15: Remove the guide expectation from the S13 routing fixture

Depends on: Task 14

Covers design section 2.4 row E22 in `tests/recommend/fixtures/routing_refresh_cases.json`.

In case S13 change the request to `Bring docs and install/deploy surface current for existing release tag {fixture:release-tag}.` and the `stop` text to `observed external-surface results and manifest`; leave `guide_phrases` untouched.

Acceptance criteria:
- The file is valid JSON and case S13 has the new request and stop text; no other case changed.
- `uv run pytest tests/recommend tests/core/test_how_we_work_routing_table.py -q` passes.

## Task 16: Update the post-release section of the user guide

Depends on: Task 14

Covers design section 2.4 row E23 in `docs/user-guide/commands.md`.

In the `/sc:post-release` section change `After the release gate tags a version` to `After the release step tags a version`, replace the list naming `human-run e2e test guides` with `user docs, technical docs and install and deploy scripts (checked by real end-to-end runs)`, and change the `--output` row text `Where the report, manifest and test guides go` to `Where the report and manifest go`. Locate the lines by their text.

Acceptance criteria:
- The section has no `release gate` and no `test guides`, and no other section of the file changed.

## Task 17: Add the breaking-change note to the changelog

Depends on: Task 16

Covers design section 2.4 row E24 in `CHANGELOG.md`.

Under `## [Unreleased]` add, as the first subsection, `### Breaking: /sc:post-release no longer writes hand-test guides` with three bullets: workstreams D and E are no longer written (release-testing owns the pre-tag test set; earlier guide folders stay as history); a tag is matched by exact name and a missing tag stops the run (the confirm-a-pre-tag-run route is removed); the additive baseline is the last post-released tag. Keep every other subsection that is already under `[Unreleased]`.

Acceptance criteria:
- The new subsection is the first subsection under `## [Unreleased]` and uses the heading form of its neighbours (`### Breaking:`).
- `git diff CHANGELOG.md` shows only added lines.

## Phase 7: Local mirror and the run line

## Task 18: Refresh the local mirror and run the design's run line and last check

Depends on: Task 17

Runs after all edits and tests above (Task 13 is done earlier in the order). Covers design section 4.2 step 5, section 4.3 (first paragraph, last sentence) and section 5.

Remove the two stale guide template copies (`user-test-guide.md` and `sysop-test-guide.md`) from the templates folder of this skill in the gitignored mirror that `make sync-dev` writes into the project's `.claude` folder (`make sync-dev` only copies and never prunes, and `make verify-sync` compares whole directories), then run `make sync-dev` and `make verify-sync`. Run the run line of design section 4.2 and the S13 test. Run the last check of section 4.2, `rg -n -i 'human[ -]test|test guides' src docs tests plugins CHANGELOG.md --glob '!docs/testing/**' --glob '!docs/memory/**'`, and read each hit: an allowed hit is the new changelog entry, the stale Step 6 text of `docs/developer-guide/release-procedure.md` (piece 3 owns it), and text of other release pull requests that says release-testing does not write the guides. Record any other hit as a finding and fix it if it is inside the 16 files.

Acceptance criteria:
- `make verify-sync` passes, and `git status` shows no staged path under `.claude/` (that folder stays unstaged).
- `uv run pytest tests/skills/test_post_release_base_branch.py tests/skills/test_worker_contract.py tests/unit/test_cli_install.py tests/recommend tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/docs/test_release_procedure.py -q` passes, then `uv run pytest tests/core/test_how_we_work_routing_table.py -k S13 -q` passes.
- `make lint` passes, and `git diff --name-only origin/integration` lists only paths among the 16 product files plus `.dev/tasks/` files.
