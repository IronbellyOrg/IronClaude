# Review: mechanical diff check of the design for issue 1374

Reviewer: independent reviewer (did not write the design). Repo head read: `HEAD` 7543a9b52 (the design's head; `origin/integration` has since moved, see Checked scope). Date: 15 Dec 2026. Read-only run; the only file written is this report.
Artifact: `.dev/designs/20261214-prep-nests-post-release/design.md` and `summary.md`.

## Checked scope

- Every `path:line` citation in `design.md`, opened at HEAD `7543a9b52`: the prep skill and command, `scripts/release_prep.py`, the post-release skill, command, both refs it edits, both templates, the release page, `e2e-install.sh`, the release-testing skill (`SKILL.md`, `refs/promote.md`, `refs/run.md`, `scripts/promote.sh`), the two catalogue step files (`XC-cross-cutting.md`, `G06-pr-git-closeout.md`), `HOW-WE-WORK.md` and its plugin copy, the eval suite, the older untagged manifest, and the packaging design summary.
- Every test the design names, at the cited lines, plus a grep of `tests/` for other pins of the texts the design edits (`post-release`, `release-prep`, the Will Not lines, Related Commands, the routing phrases, `run.md`, `commands.md`).
- Root-cause git evidence, read-only: `git log -1` on `bc3d796aa`, `3f3b34a26`, `a41d1c2ed`; `git rev-parse v6.0.0^{commit}`; `git for-each-ref refs/tags/v6.0.0` (tagger date); `git merge-base --is-ancestor v6.0.0 bc3d796aa`; `git tag --contains bc3d796aa`.
- Issue texts for 1267 and 1269 were read from the local snapshot `.dev/issues/1374/candidates.json`, not from GitHub.
- Drift: `origin/integration` now reads `3a8ed7a26`, not `7543a9b52`. `git diff --name-only 7543a9b52 3a8ed7a26` touches none of the cited source, doc or test files except `tests/skills/test_worker_contract.py`, and the cited lines of that file (3169, 3211, 3742, 4946, 4951, 4962) are unchanged at the newer tip. Every citation below therefore holds on both commits.
- Rule scan of `design.md` and `summary.md`: em dash and en dash counts, a word-bounded `rm`, and every line that mentions a size or line count.
- Not checked: GitHub state (the live default branch, issue bodies on GitHub, issue 769), and whether pr-submit's plan gate refuses a branch with an unreviewed `.dev/tasks` package beyond reading the gate's one-line purpose (`sc-workflow-protocol/scripts/remediate.py:17`).

## Table of checks

### 1. Citations of the prep skill, command and script

| # | Claim | Checked at | Result | Evidence |
|---|---|---|---|---|
| 1.1 | Intro says "edits five files, commits them" | prep `SKILL.md:9` | OK | Text matches |
| 1.2 | The page owns "Step 1 and Step 2 items 1 to 6", run by title | prep `SKILL.md:14` | OK | Text matches |
| 1.3 | Exactly five paths | prep `SKILL.md:15` | OK | Five paths listed |
| 1.4 | `/sc:pr-submit --monitor 3` is a fixed name | prep `SKILL.md:16`, `:27` | OK | Both lines name it |
| 1.5 | Commit line, Wave 3, Wave 4 | prep `SKILL.md:26`, `:27`, `:28` | OK | `git commit -m "chore(release): prepare X.Y.Z"`; pr-submit through the Skill tool; `check X.Y.Z --pr <n>` |
| 1.6 | Return contract line | prep `SKILL.md:32` | OK | Names the Wave 0 and `E-CHECK` stops only |
| 1.7 | No pull request sends the next run to Wave 2 | prep `SKILL.md:45` | OK | "the next run goes to Wave 2, which is idempotent" |
| 1.8 | Will Not Do bans post-release, a worktree or checkout, questions, other files | prep `SKILL.md:58`, `:59`, `:60`, `:61` | OK | Text matches (see N7 on the edited wording of `:58`) |
| 1.9 | `allowed-tools` has no `Task` | prep `SKILL.md:4` | OK | `Read, Write, Edit, Bash, Skill` |
| 1.10 | Wave 2 runs the page items | prep `SKILL.md:23` | OK | Text matches |
| 1.11 | Related Commands row "Merge to the release branch and tag; follow the tag" | `commands/release-prep.md:68` | OK | Text matches |
| 1.12 | `argument-hint` is `[X.Y.Z] [--pr <n>]` | `commands/release-prep.md:9` | OK | Text matches |
| 1.13 | Role file and role reads | `release_prep.py:28`, `:102-109` | OK | `.github/branch-roles.conf`; `_role`, `_roles` |
| 1.14 | `_dirty`, its only caller `_tree_step`, reached only through `cmd_propose` | `release_prep.py:306-318`, `:321`, `:350-351`, `:448` | OK | One call of `_dirty` (`:351`), one of `_tree_step` (`:448`, inside `cmd_propose` from `:410`) |
| 1.15 | `dirty` refusal text | `release_prep.py:353-356` | OK | "`<path>` has other changes; commit or stash them, then rerun" |
| 1.16 | `not_from_development` refusal | `release_prep.py:358-363` | OK | `merge-base --is-ancestor <dev> HEAD` |
| 1.17 | `cmd_propose`, `cmd_check` | `release_prep.py:410`, `:635-693` | OK | Definitions at those lines |
| 1.18 | `notes` leg only looks for template tokens | `release_prep.py:575-583` | OK | Token regex only |
| 1.19 | Eight legs | `release_prep.py:586-595` | OK | Eight tuples in `LEGS` |
| 1.20 | `PREP_MERGED ... next: /sc:release-testing --commit <sha>` | `release_prep.py:682-688` | OK | Text matches |

### 2. Citations of the post-release skill, command, refs and templates

| # | Claim | Checked at | Result | Evidence |
|---|---|---|---|---|
| 2.1 | Prose that assumes a tag | post `SKILL.md:3`, `:5`, `:41`, `:53`, `:57`, `:315`, `:328` | OK | "freshly tagged", "existing release tag", "tags the version", "when the tag lands", "tagged commit", "`<version>`/tag", "at the release tag" |
| 2.2 | Hard stop without a tag | post `SKILL.md:71`, `:91` | OK | No-tag STOP; "The tag must be local after the fetch." |
| 2.3 | Scan anchored to the tagged commit; default branch resolved live | post `SKILL.md:57`, `:89` | OK | `git ls-remote --symref origin HEAD` at `:89` |
| 2.4 | Wave 0 inputs; `:70` is the no-argument STOP; `:72` WARN ends "then continue, anchored to the tag" | post `SKILL.md:69-74` | OK | Text matches |
| 2.5 | Baseline only from manifests that name a `tag`; "never by a manifest's `version` field" | post `SKILL.md:74`, `:95`, `:98-99` | OK | Text matches |
| 2.6 | Ground-up preferred when in doubt | post `SKILL.md:101` | OK | Text matches |
| 2.7 | Package class: fresh throwaway env, `--version`, `--help`, smoke | post `SKILL.md:131` | OK | Text matches |
| 2.8 | Fan-out of scanners and writers | post `SKILL.md:142-171` | OK | Wave 3 |
| 2.9 | Output fallback and the output-directory question | post `SKILL.md:219`, `:221` | OK | Text matches |
| 2.10 | Return contract holds `status` and `report_path`; `c_e2e_result` has four values | post `SKILL.md:283-291` | OK | `:285`, `:288`, `:291` |
| 2.11 | Error-table WARN row | post `SKILL.md:300` | OK | Text matches |
| 2.12 | Direct pass with the reduced-rigor note | post `SKILL.md:304` | OK (see N10) | The row exists; it covers missing tooling, not agents that cannot be spawned |
| 2.13 | `<prev_tag>..<this_tag>`, `git show <tag>:CHANGELOG.md`, `previous_tag`, missed delta | `refs/additive-diff.md:9-16`, `:13`, `:14`, `:42`, `:53`, `:61` | OK | Text matches |
| 2.14 | Feature list seeded from the changelog | `refs/workstream-playbook.md:25` | OK | Text matches |
| 2.15 | A globs top-level `*.md` "including `CHANGELOG.md`" | `refs/workstream-playbook.md:33` | OK (see N8) | The glob reads "top-level `*.md` (excluding contributor/dev files)"; `CHANGELOG.md` is not named |
| 2.16 | C globs `pyproject.toml` | `refs/workstream-playbook.md:35` | OK | Text matches |
| 2.17 | "Build the release artifact for the tag"; `--version` must report the version | `refs/workstream-playbook.md:93-95` | OK | `:93`, `:95` |
| 2.18 | "wrong version pins"; "a change you didn't re-run to green is not done" | `refs/workstream-playbook.md:102` | OK | Text matches |
| 2.19 | Manifest fields and lists; `schema_version` 1 | `templates/post-release-manifest.json:2`, `:4-8`, `:30-47` | OK | Text matches |
| 2.20 | Report `Version / tag` and baseline lines | `templates/post-release-report.md:9-10` | OK | Text matches |
| 2.21 | RUN header has `previous_tag` | post `SKILL.md:248` | OK | Text matches |
| 2.22 | Command: description, Required Input, options, `<version>` row, Behavioral Summary, directory paragraph | `commands/post-release.md:3`, `:15`, `:33-36`, `:35`, `:44`, `:79` | OK | Text matches |
| 2.23 | Older untagged manifest: `"tag": null`, `anchor_commit`, `tag_note` at line 6 dated 8 Dec | `docs/testing/master-51f0c9a1/post-release-manifest.json:5-7` | OK | Text matches |
| 2.24 | Manifests on disk are `v5.0.0`, `v6.0.0`, `master-51f0c9a1`; next baseline `v6.0.0` under both rules | `git ls-files` | OK (see N11) | Three tracked manifests plus the template |
| 2.25 | Eval marker line | `post_release_command_contract.yaml:89` | OK | Both `SC:POST-RELEASE` markers |
| 2.26 | Eval cases "PRC1 to PRC5" | same file | OK (see N6) | Four cases: PRC1, PRC2, PRC4, PRC5 |

### 3. Citations of the release page, install script, release-testing skill and other sources

| # | Claim | Checked at | Result | Evidence |
|---|---|---|---|---|
| 3.1 | Contents list | `release-procedure.md:17` | OK | Step 6 anchor |
| 3.2 | Three "item 9" references | `release-procedure.md:25`, `:73`, `:184` | OK | Grep finds exactly these three |
| 3.3 | Step 2 lead; "carries nothing new" | `release-procedure.md:42` | OK | Text matches |
| 3.4 | Step 2 items 6 and 7 | `release-procedure.md:67`, `:75` | OK | Text matches |
| 3.5 | Late merges go under the next `[Unreleased]` | `release-procedure.md:104` | OK | Text matches |
| 3.6 | Merge tree equals the reviewed head | `release-procedure.md:121` | OK | Text matches |
| 3.7 | `integration`'s ruleset requires no check | `release-procedure.md:184` | OK | "`integration`'s ruleset does not require one" |
| 3.8 | Step 6 order, "line 74" sentence, "human-run test guides", "It runs only after the tag exists" | `release-procedure.md:186-203`, `:188-201`, `:195`, `:201` | OK | Text matches |
| 3.9 | Merge, tag, merge-back | `release-procedure.md:141-184` | OK | Steps 4 and 5 |
| 3.10 | `resolve()` accepts a commit or a tag | `e2e-install.sh:70` | OK | `git rev-parse --verify --quiet "$1^{commit}"` |
| 3.11 | Installs `git+<url>@<commit>` | `e2e-install.sh:252-266`, `:266` | OK | `pkg="git+$HTTPS@$2"` |
| 3.12 | `not_on_development` | release-testing `refs/promote.md:12` | OK | Text matches |
| 3.13 | Fix rule; fix PRs into staging | release-testing `refs/run.md:40-42`, `SKILL.md:46` | OK | Text matches |
| 3.14 | HANDOFF block; `head_moved`; merge only the tested sha | release-testing `refs/run.md:59-80`, `:64-72`, `:70` | OK | Text matches |
| 3.15 | Readiness check reads the three version places, the tag and `[Unreleased]` | `promote.sh:205-246` | OK | `check_version_files` |
| 3.16 | U1 to U3 and A1 to A4 on `--candidate "$SHA"` with no tag | `XC-cross-cutting.md:76-77`, `:104`, `:127`, `:148-191` | OK | U1, U2, U3, A1 and A3 lines; A4 is a scenario of `e2e-install.sh:15` |
| 3.17 | G06 install check lists two templates; bare command stops | `G06-pr-git-closeout.md:112-119`, `:229-237` | OK (see N5) | Text matches; `:115` needs `Skill sc:post-release-protocol` "2 or more" times in the command |
| 3.18 | Routing rows that name post-release | `HOW-WE-WORK.md:237`, `:238`, `:305-306`, `:356` | OK | All name `/sc:post-release`; the plugin copy is byte-identical today (`cmp`) |
| 3.19 | `/sc:release` has no command file | `src/superclaude/commands/release.md` | OK | File absent |
| 3.20 | Packaging design lands prep before the page | `.dev/designs/20261211-release-packaging/summary.md:58` | OK | "Landing order: the prep pull request ... before the release design's page pull request" |
| 3.21 | Issue 1269 acceptance demands `next: /sc:post-release vX.Y.Z`; issue 1267 hands "docs and the install run on the tag" to post-release | `.dev/issues/1374/candidates.json` | OK | Both strings in the local snapshot |
| 3.22 | No `{{...SKILL}}` token and no `--*-skill` flag; `--handoff none|design` exists | grep of `src/superclaude` | OK | Zero hits; `commands/brainstorm.md:39` |
| 3.23 | No script bumps, tags, opens a PR or publishes | grep of `scripts/` | OK | No `gh pr create`, `git tag -a` or `gh release create` |
| 3.24 | Issue 769 owner; 6.4.0 prep "runs on today's prep" | none | UNCHECKABLE | GitHub and session state; `pyproject.toml` reads 6.3.0 |

### 4. Tests named by the design

| # | Claim | Checked at | Result | Evidence |
|---|---|---|---|---|
| 4.1 | "at most 80 lines" | `test_release_prep_protocol.py:56-57` | OK | `<= 80`; the skill has 62 lines today |
| 4.2 | Stop-code set pinned | same, `:64-69` | OK | The table set must equal the set used elsewhere, so `E-SYNC` must enter both |
| 4.3 | Waves name only `/sc:pr-submit` (and `/sc:release-prep`) | same, `:90-95` | OK | Holds if the default lives in a section outside `## Waves` |
| 4.4 | `allowed-tools`, one-file folder, check before stage before commit, first `git add` line | same, `:41`, `:60-61`, `:72-77`, `:80-83` | OK | First-occurrence logic; the new lines come later |
| 4.5 | No `integration` or `master`; two source paths | same, `:98-107` | OK | Text matches |
| 4.6 | Will Not Do pins `:57` and `:60` only; bans `git push|merge|tag` | same, `:114-118` | OK | The edited `:58` and `:61` are not pinned; the proposed lines use no banned verb |
| 4.7 | "at most 70 lines" | `test_release_prep_command.py:66-67` | OK | The command has exactly 70 lines today, so the new Will bullet breaks it |
| 4.8 | No source path; Boundaries equal the skill bullets | same, `:88-89`, `:92-96` | OK | Text matches |
| 4.9 | Related Commands names `/sc:post-release` and `/sc:release-testing` | same, `:99-102` | OK | Not named by the design; the reworded row keeps `/sc:post-release`, so it stays green |
| 4.10 | Tag lookup and "pre-tag" ban; baseline line; WARN ending; sweep; manifest keys | `test_post_release_base_branch.py:123-137`, `:140-148`, `:106-109`, `:158-176`, `:179-187` | OK (see N4) | `:148` also pins `git show <tag>:CHANGELOG.md` in the ref the design rewrites; covered by "`:140-148` changes" |
| 4.11 | Worker contract: prep rows, scan and stale tests, anchor paragraph key | `test_worker_contract.py:4943-4954`, `:3169-3200`, `:4958-4967`, `:3742` | OK (see N3, N9) | Scan roots are `skills`, `commands`, `agents` (`:3128-3132`), so refs are scanned |
| 4.12 | `_REQUIRED_COMMANDS` keeps both Step 6 commands; 8 anchors, 9 H2s | `test_release_procedure.py:41-42`, `:189-210` | OK | Text matches |
| 4.13 | Eight legs pinned | `tests/release_prep/test_check.py:90-91` | OK | Text matches |
| 4.14 | `_dirty` tests | `tests/release_prep/test_propose.py:181-199` | OK | Four dirty tests |
| 4.15 | `test_script_rules.py` changes if `_dirty` is widened (flip row F5) | `tests/release_prep/test_script_rules.py` | WRONG (see N12) | The file has no `_dirty` or allowed-path test |
| 4.16 | Routing case S13 phrases | `test_how_we_work_routing_table.py:608-619` | OK (see N2) | The same phrases are also pinned by `tests/recommend/test_routing_refresh.py:224-238` through `tests/recommend/fixtures/routing_refresh_cases.json:237` |
| 4.17 | Installed file list | `test_cli_install.py:217-222` | OK | The seven post-release files |
| 4.18 | Release-testing `run.md` line stays inside its pins | `test_release_testing_protocol.py:60`, `:271` | OK | `RUN_CAP = 90`, `run.md` has 80 lines; no test pins the fix-loop bullets |

### 5. Root-cause evidence (section 2)

| # | Claim | Checked at | Result | Evidence |
|---|---|---|---|---|
| 5.1 | `bc3d796aa` is the 6.0.0 docs sync, 12:31 PM 18 Nov | `git log -1 bc3d796aa` | OK | `2026-11-18 12:31:55 -0600 docs: post-release sync and install runs for 6.0.0 (#649)` |
| 5.2 | `v6.0.0` is on `3f3b34a26`, made 10:30 AM | `git rev-parse v6.0.0^{commit}`, `git log -1 3f3b34a26` | OK (see N1) | Commit 10:30:08 -0600; the annotated tag object was created 16:39:58 UTC (10:39 AM Central) |
| 5.3 | Not an ancestor; contained in `v6.1.0` and two archive tags | `git merge-base --is-ancestor`, `git tag --contains` | OK | Exit 1; `archive/pr-682-...`, `archive/pr-684-...`, `v6.1.0` |
| 5.4 | `a41d1c2ed` is #1270 of 14 Dec | `git log -1 a41d1c2ed` | OK | `2026-12-14 ... (#1270)` |

### 6. Edit rows of sections 5, 6 and 10 against the text and other pins

| # | Edit | Result | Evidence |
|---|---|---|---|
| 6.1 | Prep skill edits at `:9`, `:14`, `:15`, `:26`, `:27`, `:28`, `:32`, `:58`, `:61` | OK | Each target text exists where stated |
| 6.2 | The new stage and commit lines need "two new never-worker rows" | WRONG (see N3) | The call point (design line 122) puts both on one bullet; the scan keys that as one hit, `git add+git commit` |
| 6.3 | Wave 4: pr-submit "may merge the base tip into the pull request head" | OK | pr-submit `refs/conflict-mechanical.md:107` merges `origin/<base>` into the head |
| 6.4 | Option A: "A rebase by the monitor's conflict step can leave the stored anchor sha unreachable" | WRONG (see M1) | pr-submit `SKILL.md:362` bans rebasing a published head; `:370` says only the L0 create path rebases |
| 6.5 | Prep command Boundaries and Related Commands | OK | See 4.8, 4.9 |
| 6.6 | Release page Step 2 and Step 6 edits | OK, incomplete (see M2) | Targets exist; `:3`, `:23` and the Sources row `:218` are not listed |
| 6.7 | Post-release command, skill, refs, templates | OK, incomplete (see M2, N4, N5) | Targets exist; `docs/user-guide/commands.md` is not listed |
| 6.8 | `HOW-WE-WORK.md` rows and the plugin copy | OK (see N2) | Targets exist |
| 6.9 | Release-testing fix-rule line beside `refs/run.md:40`; HANDOFF untouched | OK | Fits the cap; HANDOFF pins unaffected |

### 7. Internal consistency

| # | Reference | Result | Evidence |
|---|---|---|---|
| 7.1 | "the one added clause of section 4" (section 6, Wave 0 row) | OK | Section 4 table, row `SKILL.md:71` |
| 7.2 | "flip row F9" (5.1), "F5" (5.4), "F17" (section 10, R6), "F18" (section 10), "F16" (R3b) | OK | Each row says what the reference expects |
| 7.3 | "section 14, risk R3" (section 1); "status partial, see section 14" (header) | OK | R3(c) covers late merges; R7 the partial status |
| 7.4 | "Section 3 items 3 and 4" (sections 4 and 6) | OK | Identity and lineage checks |
| 7.5 | "the missing-object rule of section 6" (section 8) | OK | Baseline row of section 6 |
| 7.6 | 18 flip rows, 42 debate points, three HIGH gaps | OK | F1 to F18; R7; R3(a) to (c) |
| 7.7 | `summary.md` against `design.md` | OK (see N1) | Decisions, change list, limits and next step agree; only the tag time differs |

### 8. Rule check

| # | Rule | Result | Evidence |
|---|---|---|---|
| 8.1 | No em dash or en dash | OK | Zero of each in `design.md` and `summary.md` |
| 8.2 | No size-limit argument | OK | Every size mention reports the owner's correction, the removal of the two caps, flip row F18 or the quoted issue criteria; no option is argued for or against by size |
| 8.3 | No `rm` | OK | No word-bounded `rm` in either file |

## Findings with grade

No BLOCKING finding. Every citation the design rests on is true at HEAD, the root-cause evidence reproduces, and no test the design leaves unmentioned would be broken by the edits as described. Two MEDIUM and thirteen NOTE findings follow.

### MEDIUM

- **M1. The anchor-loss mechanism in section 8 is wrong.** Option A says "A rebase by the monitor's conflict step can leave the stored anchor sha unreachable". pr-submit does not rebase a published pull request head: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:362` lists "Rebase a published PR head (at L1+ the create path no longer rebases)" under what it will not do, and `:370` says only the L0 create path rebases (prep runs it at `--monitor 3`). Its conflict step merges `origin/<base>` into the head (`refs/conflict-mechanical.md:107`), which the design itself says correctly in 5.2 (Wave 4 row). A merge keeps the prep commit on the head's first-parent chain, so section 3 item 1's lookup by subject still finds it. What changes if corrected: the cause named in option A, nothing else. The missing-object rule of section 6 is still worth keeping (a squash merge of the prep pull request, or a hand rebase, can still orphan a stored anchor), and option A stays the choice.
- **M2. Docs that state the old behavior are missing from the change list.** Section 10 ("Docs changed") and the section 5.5 and 6 tables omit:
  - `docs/user-guide/commands.md:461`: `/sc:release-prep` "What it writes: only the five prep paths ..., then one commit on the current branch". After the change prep writes a second commit holding the sync's files.
  - `docs/user-guide/commands.md:546` and `:558`: `/sc:post-release` "After the release step tags a version ... It needs an existing release tag", and its options table (`:556-559`) has no `--anchor` or `--protect`. `:88` says "Sync docs and install surface after release".
  - `docs/developer-guide/release-procedure.md:23`: a release is "... a GitHub release on the fork, followed by `/sc:post-release`", and `:3` lists "the post-release follow-through" as a step of cutting a release. Both contradict section 7 ("What runs after the tag: nothing is required").
  - `docs/developer-guide/release-procedure.md:218`: the Sources row cites `src/superclaude/commands/post-release.md:15,18,35-36`; adding a Usage example and two option rows to that command (section 6) moves those lines.
  No test pins any of these (grep of `tests/` for the strings), so nothing breaks; a build that follows the design's list would ship this change with its own user guide out of date. What changes if corrected: four more doc edits in build steps 1 to 3; no decision moves.

### NOTE

- **N1. Tag time in `summary.md`.** "came two hours after the `v6.0.0` tag (10:30 AM)": 10:30 AM is the time of the tagged commit `3f3b34a26`. The annotated tag object was created at 16:39:58 UTC, 10:39 AM Central (`git for-each-ref refs/tags/v6.0.0`). `design.md` section 2 words it correctly ("Tag `v6.0.0` is on `3f3b34a26`, made 10:30 AM"). The conclusion (docs landed after the tag and shipped in 6.1.0) holds.
- **N2. A second pin of the S13 routing phrases.** Besides `tests/core/test_how_we_work_routing_table.py:608-619`, `tests/recommend/test_routing_refresh.py:224-238` asserts the same six phrases (`<existing release tag>`, `supplied output`, `tagged commit`, ...) from `tests/recommend/fixtures/routing_refresh_cases.json:237` against the `post-release` routing row. The design keeps the phrases, so both stay green; a build that rewords `HOW-WE-WORK.md:356` must keep them for both tests.
- **N3. One worker-contract row, not two, for the call point as written.** The proposed text (design line 122) puts `git add -- <paths>` and `git commit -m "docs(release): ..."` on one bullet. `_scan_write_verbs` (`tests/skills/test_worker_contract.py:3169-3190`) keys each line once, with the verbs joined, so that bullet needs one row keyed `git add+git commit`. Section 10 says two rows. Either split the bullet as the prep commit is split today (`SKILL.md:25-26`) or add one row.
- **N4. Pins on the post-release anchor paragraph the design does not list.** `tests/skills/test_post_release_base_branch.py:61-62` requires exactly one line that starts with `**Anchor the scan to the tagged commit.**`, `:70-82` requires six strings in it, `:95-97` bans a branch name in it, and `:100-104` pin the Wave 1 Output and Exit lines. Section 3 item 2 and the section 4 row for `:89` imply an edit of that paragraph (the `--anchor` route reads without a checkout); keeping the lead sentence and the six strings keeps them green. `:118-120` bans `--base` in the command; `--anchor` and `--protect` pass, though its comment ("the command takes no new flag") goes stale.
- **N5. Keep the Related Commands row of the post-release command.** `docs/testing/release/G06-pr-git-closeout.md:115` expects `Skill sc:post-release-protocol` "2 or more" times in the installed command; today the second hit is the Related Commands row (`src/superclaude/commands/post-release.md:85`). Section 6 edits that table ("names `/sc:release-prep` as the caller"); adding a row keeps G06 true, replacing it would not.
- **N6. "PRC1 to PRC5"** (section 10): the eval suite has four cases, PRC1, PRC2, PRC4 and PRC5 (`post_release_command_contract.yaml:51`, `:74`, `:97`, `:121`); there is no PRC3. The "no change" claim holds for all four.
- **N7. Wording of the edited Will Not line.** Dropping "or post-release" from "any release testing, release or post-release command" (prep `SKILL.md:58`) leaves "any release testing, release command"; the result the design quotes ("any release testing or release command") also needs the comma changed. The same edit must land in `commands/release-prep.md:52` (pinned by `test_release_prep_command.py:92-96`).
- **N8. "A globs top-level `*.md` including `CHANGELOG.md`"** (5.2, 5.6): `refs/workstream-playbook.md:33` reads "top-level `*.md` (excluding contributor/dev files)" and does not name `CHANGELOG.md`; whether A treats it as a user doc is an inference. `--protect` covers it either way, so the decision stands.
- **N9. Worker-contract entry range.** "entry `:3739-3754`" spans two entries: the anchor paragraph entry is `:3739-3746`; `:3747-3754` is the unrelated Guardrails `git add` entry, which the design does not touch.
- **N10. R6 cites the wrong fallback row.** Post-release `SKILL.md:304` is the fallback for a repo with no task-decomposition or reflection tooling. A scanner that fails is `:303`, and the general direct pass is `:150` and `:159`. None of them covers "agents cannot be spawned at all"; the reduced-rigor note R6 relies on exists only at `:304`. The dry-run proof R6 asks for is what decides it.
- **N11. "`docs/testing/` holds only `v5.0.0`, `v6.0.0` and `master-51f0c9a1`"** (section 6): the folder also holds `release/` (the test catalogue), which has no manifest. True for manifests; the baseline conclusion (`v6.0.0` under both rules) holds.
- **N12. Flip row F5 overstates the test impact.** It says `tests/release_prep/test_script_rules.py` changes if `_dirty` is widened; that file's tests cover verbs, branch names, parsing and the runner, and none reads `_dirty` or the allowed paths. Only `test_propose.py:181-199` pins `_dirty`. F5 is not the chosen answer.
- **N13. "Inside prep it passes"** (section 3 item 4): prep's `not_from_development` check (`release_prep.py:358-363`) runs at `propose` time; the sync fetches the default branch again later (post `SKILL.md:89`), so a merge into the default branch in between makes the lineage check WARN. Also, this clone's fallback `refs/remotes/origin/HEAD` points at `origin/master` while the page says the default branch is `integration` (`release-procedure.md:23`); the skill already reports a fallback result as unverified. A WARN stops nothing, so no decision moves.

## Verdict

**PASS.** Every repository fact the design's six decisions rest on is true at HEAD `7543a9b52` (and unchanged at `origin/integration` `3a8ed7a26`); the two MEDIUM findings (a wrong rebase mechanism in section 8, and four stale docs missing from the change list) and thirteen NOTEs change no decision, recommendation, destination or acceptance check.
