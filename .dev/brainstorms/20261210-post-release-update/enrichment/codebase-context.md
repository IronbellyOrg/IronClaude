# Codebase context for the post-release update brainstorm

Gathered 2026-12-10 in worktree `release-post-release-update` (HEAD = `origin/integration` 8ba750f63 after `git fetch origin`). Method: native Read, Grep and `gh` read-only calls (tier `fallback_1`; codegraph does not index Markdown skill text). Every line number below was read in this run. Anything not read is marked UNVERIFIED.

Roles: daily (today `integration`, also the GitHub default branch), staging (new), release (today `master`), remote (`origin`).

## 1. What the three sibling designs hand to post-release

| Piece | Fact | Source (read 10 Dec) |
|---|---|---|
| 1 identity file | HANDOFF item 3: a step with no file stops, "the only exceptions are pr-submit's `--base` ... and post-release, which reads nothing". The default branch is NOT a role; GitHub's default today IS the daily branch (the local `refs/remotes/origin/HEAD` is a stale cache that points at the release branch). | `release-identity-file/.dev/designs/20261210-identity-file/design.md` lines 119-125, 84, 248 |
| 2 release-testing | Owns "what must pass before the tag", including what hand-test guides D and E tried to cover. Proposes: post-release stops writing D and E; keeps A, B, C; C may shrink to one new-user scenario (brief 4's call); post-release does NOT call `record.sh check` (no open parent exists after the tag; a record URL can be read from the closed parent). Catalogue rows U1 fresh install, U2 upgrade over the baseline Coder pins, U3 `update.sh`, all on throwaway HOMEs; H1 is the one human row and replaces the guides. | `release-testing-skill/.dev/designs/20261210-release-testing/design.md` section 10 (lines 223-230), section 5 (lines 124-146) |
| 3 release | Hands over: tag `vX.Y.Z` (annotated, pushed, proved; "the only input /sc:post-release takes"), merge commit (result block key `merge_commit`), version. Tag message ends `(parent issue #<n>)`. Asks post-release to (a) match the tag EXACTLY (its `git tag --list` substring fallback may match `v1.4.1` against `v1.4.10`, UNVERIFIED), (b) fix "the release gate tags the version" (`post-release.md:3,15`, `SKILL.md` line 41), (c) run after DONE, from a branch cut from the daily branch. DONE includes the merge-back into daily. Assumed answer Q1: every promotion into the release branch is a tagged release (six untagged promotions since v6.1.0: PRs 854, 856, 876, 911, 1229, 1248). | `release-skill/.dev/designs/20261210-release/design.md` section 18 (lines 288-302), `summary.md` Q1 |
| 3 release | Page `docs/developer-guide/release-procedure.md` is rewritten in piece 3's PR A; only the text after "Step N" changes, 9 H2 headings stay. `post-release.md` and its SKILL are "piece 4's". Test rows naming the old branches become role placeholders including `tests/docs/test_release_procedure.py:41` (the `git switch -c post-release-vX.Y.Z origin/integration` line). | same design, section 14 (lines 209-217) |

## 2. The current skill, as read

`src/superclaude/skills/sc-post-release-protocol/`: `SKILL.md` 354 lines; `refs/` additive-diff.md 61, fan-out-pattern.md 39, golden-rule-evidence.md 36, workstream-playbook.md 134; `templates/` post-release-manifest.json 72, post-release-report.md 94, sysop-test-guide.md 78, user-test-guide.md 75. Command `src/superclaude/commands/post-release.md` 85 lines. No script. No plugin copy of the skill or the command (grep of `plugins/` finds only the HOW-WE-WORK copy).

- The skill and the command name NO branch. A grep for `integration|master|main` over the skill folder finds only the word "maintain" at `workstream-playbook.md:70`. So post-release already "reads nothing" from the identity file, as piece 1's HANDOFF says.
- `SKILL.md:41` "The release gate tags the version." `command:3` and `command:15` repeat "release gate".
- `SKILL.md:71` tag resolution: "prefer an exact tag match (`git tag --list <version>`), else the tag whose name contains it."
- `SKILL.md:72-73` STOP rules; line 73: STOP if no tag "AND the user has not confirmed a pre-tag run". Line 71: "If the version isn't tagged yet, say so and confirm before proceeding". Error table `SKILL.md:303`: "`<version>` not tagged | STOP; confirm a pre-tag run before proceeding".
- `SKILL.md:74` WARN: tag "not an ancestor of the mainline, or the working tree's version metadata disagrees with the tag" is a release-integrity finding, continue anchored to the tag.
- `SKILL.md:76` previous tag: "the highest tag strictly below `<version>`"; `refs/additive-diff.md:13` diffs `<prev_tag>..<this_tag>` while `:7` and `:52` treat the prior manifest as the baseline. The two can disagree.
- `SKILL.md:91` (one long paragraph): resolves the default branch live with `git ls-remote --symref origin HEAD`, fetches that branch with `--tags`, checks `git merge-base --is-ancestor <tag> refs/remotes/origin/<default-branch>`, reports "unverified" when the fetch fails or the value came from the offline fallback, and on a finding lists remote branches that contain the tag and says "the release branch may not yet have been merged back into the default branch and should be merged back by pull request. Never hard-code a branch name."
- `SKILL.md:48-49`, `:189-191` define workstreams D (user guides) and E (sysop guides). `refs/workstream-playbook.md:114-134` holds their playbooks; the table of contents lists them at lines 12-13. `templates/user-test-guide.md` and `templates/sysop-test-guide.md` serve only D and E. `SKILL.md:272` (RESULT header `workstream_results`) and `:294` (return contract) carry keys A to E. `refs/additive-diff.md:24-27` maps delta types to D. The manifest template has keys `D_user_e2e_guides` and `E_sysop_e2e_guides` (v6.0.0 manifest keys read with jq).
- `SKILL.md:346-349` Guardrails: PR `--base <default-branch>` from Wave 1; "a value that came from the offline fallback is never used as a PR base: ask the user".
- Output default `docs/testing/<version>/` (command lines 33-36, `SKILL.md:223`).
- Workstream C is generic (four install-surface classes, `SKILL.md:127-132`; `workstream-playbook.md:74-110`). `refs/additive-diff.md:42` already allows carrying a prior green install forward with an explicit "not re-run" statement when the install surface is unchanged, and `c_e2e_result` already has the value `carried-forward` (`SKILL.md:273`, `:295`).

## 3. What the tests pin (edit one of these lines and a test fails)

- `tests/skills/test_post_release_base_branch.py`: requires six literal strings inside the paragraph that starts `**Anchor the scan to the tagged commit.**` (line 91), forbids the words main, master, integration there (line 63), pins the Output line starting `**Output:** resolved tag` and the Exit line `**Exit criteria:** tag anchored`, the WARN line ending "then continue, anchored to the tag", the Guardrails words "offline fallback" and "ask the user", and that the command has no `--base`.
- `tests/skills/test_worker_contract.py:3394-3409`: the write-verb audit keys two rows on the EXACT TEXT of SKILL.md line 91 (`git worktree add+git worktree remove`) and of the Guardrails line "Never stage machine-generated / sync-output dirs" (`git add`), both marked `deferred:P4`. Any edit of either line leaves a stale row, and a stale row fails the test.
- `tests/unit/test_cli_install.py:216-223` lists the installed files of this skill, including the two guide templates. Deleting a template means editing that list.
- `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`: PRC1 to PRC5 check that the files exist, the command activates the skill, the RUN and RESULT header strings are present, discovery works, and no stale `/post-release-update` language. None names D or E.
- `tests/recommend/fixtures/routing_refresh_cases.json:225-242` (case S13) holds the request text "Bring docs, install/deploy surface and human test guides current" and the `stop` text "... manifest and human test guides". The tests pin only `guide_phrases` (`<existing release tag>`, `supplied output`, `tagged commit`, `consolidated-plan gate`, `separate outward-action approval`, `never fabricated success`), so the words "human test guides" can change in the routing rows without a test failure; the fixture text would then read stale.
- `src/superclaude/core/HOW-WE-WORK.md:237` (lifecycle row) and `:353` (routing row) say "human test guides" / "human-test surface"; the byte copy is `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- `docs/user-guide/commands.md:469-490` says "After the release gate tags a version ... and human-run e2e test guides", and `--output` "report, manifest and test guides".
- `docs/developer-guide/release-procedure.md:185-201` (Step 6): cut `post-release-vX.Y.Z` from `origin/integration`, mentions `SKILL.md` line 74 false finding, and line 201 says the command writes "human-run test guides". This is piece 3's page.

## 4. What the past runs show

- v5.0.0: wrote `docs/testing/v5.0.0/user/` and `sysop/`.
- v6.0.0: "Workstreams D and E ... were skipped (owner decision 6.6)", so no guide folders (`docs/testing/v6.0.0/README.md` line 5). The manifest still carries `D_user_e2e_guides` and `E_sysop_e2e_guides` keys.
- PR 1258 (open, read-only `gh` fetch of its report on the branch `clayphi/post-release-master-51f0c9a1`): untagged, anchored to `master` commit `51f0c9a1`; version label `master-51f0c9a1`; "Pre-tag run confirmed by Clay on 8 December 2026"; additive run whose baseline was `v6.0.0` and not the previous tag `v6.1.0`, "because v6.1.0 was never post-released"; it wrote 13 user guides and 12 operator guides, and an independent review failed one guide (E05) on a safety finding (a cleanup step would delete a whole folder of other issues' files); the install run was green but its last check ("real home unchanged") tripped three times because the shared real HOME changed for outside reasons; default branch resolved live: `integration`; scans read the anchor while docs were edited on a branch from `origin/integration`.
- Tags in this clone: `v3.9`, `v5.0.0`, `v6.0.0`, `v6.1.0` (plus two `archive/` tags). Only v5.0.0 and v6.0.0 have a post-release run.

## 5. Not checked (UNVERIFIED)

- Whether the tag-contains-substring fallback at `SKILL.md:71` ever fired (no run log read).
- Whether any installed machine other than this one lacks the `post-release` command or skill (not relevant to the edit).
- How piece 3's PR A will word Step 6 of the page (its text is not written yet).
- Whether tests under `tests/skills/` other than the two named pin SKILL.md lines I did not grep (a grep for `post-release` in `tests/` found only the files listed above).
