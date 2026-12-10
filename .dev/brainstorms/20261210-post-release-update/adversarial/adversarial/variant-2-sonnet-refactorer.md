# Variant 2 (refactorer): smallest correct edit to /sc:post-release

Persona: refactorer. Lens: fewest edits, least new machinery, delete before add. Roles only: daily, staging, release. Status: STUB, sections appended below as they are verified.

Short names: SKILL = `src/superclaude/skills/sc-post-release-protocol/SKILL.md`; CMD = `src/superclaude/commands/post-release.md`; CC = `enrichment/codebase-context.md`; piece 1 = identity file, piece 2 = release-testing, piece 3 = release. All line numbers were read in this run (10 Dec) in this worktree.

The shape of the proposal: ONE behaviour fix (exact tag, no untagged route, baseline = last post-released tag), ONE deletion (guides D and E), and ZERO edits to the two lines the tests pin by exact text (SKILL:91 and the "Never stage" guardrail, SKILL:349). Net effect: SKILL 354 to about 344 lines, two template files deleted (153 lines), no new script, flag, file or agent.

## 1 Decisions

### D1 Names (does the branch model force an edit?)
- **Answer: no edit.** The Wave 1 check (SKILL:91) resolves the default branch live (`git ls-remote --symref origin HEAD`) and tests that the tag is an ancestor of that remote ref. After piece 3 the default branch is the daily branch (piece 1 design.md:84,248, via CC section 1), and piece 3's own finished state `DONE` is "the remote tag exists and its commit is an ancestor of DAILY" (release design.md:119). The existing check is that test, word for word. No typed branch name exists in the skill or command (CC section 2).
- **What a failed check now means:** the merge-back of the release branch into the daily branch has not landed (or the tag is not on the release line). SKILL:91 already says this: "the release branch may not yet have been merged back into the default branch and should be merged back by pull request".
- **Warn, not stop** (SKILL:74 and :304 unchanged). The scan reads the tag, not the daily branch, so the doc facts are right either way. The merge-back PR needs a second person's approval (release design.md:128) and may sit for hours; a stop would idle the run for that wait. The one cost of a warn: the docs branch is cut from the daily branch (SKILL:347) and lacks the release commit, so it may need a rebase; the finding line tells the reader.
- **Reverse:** make it a STOP by editing SKILL:74 and :304 and the test `test_warn_line_still_ends_with_the_tag` (test_post_release_base_branch.py:73-75). SKILL:91 stays untouched either way.
- **Payoff of no edit:** the two exact-text rows at `tests/skills/test_worker_contract.py:3394-3409` stay valid and all pins in `test_post_release_base_branch.py` stay green, with zero test edits for D1.

### D2 Guides D and E (hand-test guides)
- **Answer: delete them outright.** Keep the letters A, B, C (no renumbering, so manifest keys `A_user_docs`, `B_tech_docs`, `C_install_deploy` and the RESULT keys keep their names).
- **Why:** piece 2 owns "what must pass before the tag" and says two test sets would disagree on pass criteria (release-testing design section 10 items 1 and 6, read above). v6.0.0 already skipped D and E by owner decision 6.6 (`docs/testing/v6.0.0/README.md:5`); PR 1258 wrote 25 guides and one failed review on a safety finding (CC section 4). Nobody asked for them in two of three runs.
- **Cheaper variant considered and rejected:** a 3-edit "D and E are retired, skip them" note. A broad grep (guide, D and E, sysop words) finds about 38 matches in 9 files of the skill folder, plus two templates; the folder would still say "five workstreams" and still hold the templates, so a run could still write a second test set. Deleting is the smaller correct state.
- **Old data:** the v5.0.0 and v6.0.0 manifests carry `D_user_e2e_guides` and `E_sysop_e2e_guides` (v6.0.0 read with `jq`: keys A, B, C, D, E under `workstreams`). One added sentence in `refs/additive-diff.md` Step 5: drop those two keys when carrying a manifest forward; leave existing guide folders (`docs/testing/v5.0.0/user/`, `sysop/`) alone as history. No Python reads the manifest (grep of `src` `*.py` for `post-release-manifest` found nothing), so `schema_version` stays 1.
- **Result header:** `workstream_results` carries A, B, C only (SKILL:272, :294). The eval suite checks only that the RUN and RESULT strings exist (`post_release_command_contract.yaml` PRC2), so it does not change.
- **Reverse:** `git revert` of the deletion commit restores templates, playbook sections and keys in one step.

### D3 Workstream C (install run on the tag)
- **Answer: keep C exactly as it is. No edit.** C is the only run against the real pushed tag (piece 2 section 10 item 2: "only after the tag does a tag URL exist"). It is generic across repos (four install classes, SKILL:127-132), and the skill is installed outside this repo, so it must not read an IronClaude record or parent issue (constraint in the seed brief).
- **The overlap cost is already handled:** `refs/additive-diff.md:42` lets a prior green install carry forward with an explicit "not re-run" statement, and `c_e2e_result` already has the value `carried-forward` (SKILL:273, :295). When the install surface changed, C runs again on the tag after U1 to U3 ran on the same tree; that second run is the proof the tag URL works, which U1 to U3 cannot give.
- **Reverse (shrink C):** one sentence in `additive-diff.md` Step 4 allowing a green run of the same tree to be carried forward when the caller names it; shrinking the playbook C text (lines 74-110) would be a second step, not taken.

### D4 Untagged, exact tag, baseline
- **No tag: STOP.** Delete the "confirmed pre-tag run" route (SKILL:71, :73, :303). Reason: Wave 1 anchors every scan to the tagged commit (SKILL:91), so a run with no tag has no anchor; PR 1258 improvised one (an invented version label built from the release branch name and a short sha, plus a manifest baseline, CC section 4) because the skill says nothing on how. Formalising it needs a commit anchor, a label rule and a null tag in the manifest: new machinery. Piece 3 assumes every promotion is tagged (its Q1) and, if the owner leaves one untagged, the result is `partial` and nothing runs after it (release design.md:202). The stop message says: no tag `<version>` exists; run after the release step has tagged it and merged back; nothing was written. **Reverse:** put the clause back (three small edits) and add the commit anchor; that is the follow-up if Q1 (section 8) is answered "no".
- **Exact tag only.** `git tag --list <version>` is already exact when the argument has no wildcard: in this clone `git tag --list 'v6.0'` printed nothing while `git tag --list 'v6.0.0'` printed `v6.0.0` (run this session). The bug is only the prose at SKILL:71, "else the tag whose name contains it". Delete that clause and require the printed name to equal `<version>`. This answers piece 3's ask (its UNVERIFIED note was about the prose, not about git). **Reverse:** restore the clause (one phrase).
- **Baseline of the additive diff = the tag recorded in the newest prior manifest below `<version>`**, not "the highest tag below". Reason: SKILL:76 and `additive-diff.md:13` diff from the previous tag, while `additive-diff.md:7` and `:52` treat the prior manifest as the baseline; they disagree whenever a tag was never post-released (v6.1.0 today; PR 1258 had to choose v6.0.0, CC section 4). With every promotion now a tag the gap grows. The manifest already stores `tag` (v6.0.0 manifest has `tag`, `previous_tag`, `tag_commit`, read with `jq`). Keep the field name `previous_tag` everywhere (RUN header SKILL:252, manifest, report) and redefine it as "the last post-released tag, or none"; edits: SKILL:76, `additive-diff.md:13`, and `:14` (read every CHANGELOG section after the baseline up to `<version>`, or the middle releases' intent is lost). **Reverse:** put "highest tag below `<version>`" back in those three places.

### D5 Order after release (what post-release reads, what it checks first)
- **Reads exactly one thing: the tag `<version>`** (piece 3: "the only input /sc:post-release takes", release design.md section 18). The merge commit is the tag's own commit (`git rev-parse <tag>^{commit}`), which the anchor step in SKILL:91 already uses; the version is the tag name. It does NOT read the release result block's `merge_commit` (a second source that could disagree with the tag), the tag message, or the closed parent issue, and does NOT call piece 2's `record.sh check` (piece 2 section 10 item 5).
- **Checks first:** Wave 0 resolves the exact tag (stop if none), Wave 1 then runs the existing ancestry check, which is piece 3's DONE test (D1). No new check, no new step.
- **Runs from a branch cut from the daily branch:** already so (SKILL:347 "feature branch off the default branch resolved in Wave 1"; `--base` is that value). No edit.

## 2 Edit list (every file touched: 14 edited, 2 deleted)

Paths are relative to the worktree. "Pinned" says which existing test reads that text.

| # | File | Lines or section | Change kind | Size | Test pinned or to edit |
|---|---|---|---|---|---|
| 1 | `src/superclaude/skills/sc-post-release-protocol/SKILL.md` | 22 blocks: L3 (description), L41, L43, L48-49, L71-73, L76, L98, L136, L157, L159, L169, L179, L189-191, L197, L220, L223, L272, L294, L303, L321-322, L332 | L41: "release gate tags" becomes "the release step tags the version, then merges the tag back". L71-73: exact tag only, no untagged route. L76: baseline rule (D4). Every other block: delete D and E, "five" becomes "three", "A-E" becomes "A-C". | 354 to about 344 (net -10) | None pinned. L74, L91, L103, L105 and L349 are NOT edited, so `test_post_release_base_branch.py` and `test_worker_contract.py:3394-3409` stay green |
| 2 | `.../refs/workstream-playbook.md` | L3 ("five"), L12-13 (contents), L40 ("(D)" becomes "(A)"), L114-134 (D and E sections) | delete and word swap | 134 to about 108 | none |
| 3 | `.../refs/additive-diff.md` | L13 (baseline), L14 (CHANGELOG range), L24-27 (table rows: drop D and E), one new sentence in Step 5 (L47-51: drop the two old keys), L54 ("five" to "three") | edit | net +1 | none |
| 4 | `.../refs/golden-rule-evidence.md` | L15 ("In workstreams D and E" becomes "In A, B and C"), L18 (drop the Workstream E clause), L24 (delete the E example) | edit | net -1 | none. L7 and L26 say "test guide" as a generic word and are left |
| 5 | `.../templates/post-release-manifest.json` | L58 (comma) and L59-70 (the `D_user_e2e_guides` and `E_sysop_e2e_guides` objects) | delete | 72 to 60 | none (no code reads it) |
| 6 | `.../templates/post-release-report.md` | L10 (label "Previous release" becomes "Baseline (last post-released tag)"), L22-24 (matrix columns D and E), L64-75 (D and E sections), L83 (`<A-E>` to `<A-C>`), L89 ("Test guides" line) | delete and edit | 94 to about 79 | none |
| 7 | `.../templates/user-test-guide.md`, `.../templates/sysop-test-guide.md` | whole files | **delete** (`git rm`) | -153 lines | `tests/unit/test_cli_install.py:222-223` lists them: edit (row 9) |
| 8 | `src/superclaude/commands/post-release.md` | L3 (description: drop guides, "release gate" becomes "release step"), L15 (same phrase), L36 (`--output` text: "report, manifest, and test guides" becomes "report and manifest"), L42 (drop D and E from the summary) | edit | 85 to 85 | `test_post_release_command_has_no_base_flag` reads this file: no `--base` is added, stays green |
| 9 | `tests/unit/test_cli_install.py` | L222-223 | delete 2 list lines | -2 | this IS the test edit; without it the install list test fails |
| 10 | `tests/skills/test_post_release_base_branch.py` | append 3 tests (section 5) | add | about +25 | new |
| 11 | `src/superclaude/core/HOW-WE-WORK.md` | L237 (lifecycle row: "docs, install/deploy surface and human test guides" becomes "docs and install/deploy surface"), L353 (routing row: drop "/human-test" and "and human test guides") | edit | 2 lines | not pinned (CC section 3: only `guide_phrases` are pinned) |
| 12 | `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | same two lines | byte copy of row 11 (`cp`) | 2 lines | tests check the copy is byte-equal (CLAUDE.md "Key Documentation Files") |
| 13 | `tests/recommend/fixtures/routing_refresh_cases.json` | L227 (request text) and L234 (`stop` text), case S13 | edit text only | 2 lines | `test_routing_refresh.py:172` checks only that both are non-empty; `guide_phrases` (L238) untouched |
| 14 | `docs/user-guide/commands.md` | L471 ("After the release gate tags a version" and "human-run e2e test guides"), L484 (`--output` text) | edit | 2 lines | none found |
| 15 | `CHANGELOG.md` | one entry under `## [Unreleased]` (L5): guides D and E removed from `/sc:post-release`; exact tag; baseline | add | +3 | none found (UNVERIFIED that a test requires it; the repo's changelog rule asks for it) |

Not in this list on purpose: `docs/developer-guide/release-procedure.md` (piece 3 owns it; see section 4), `docs/testing/v5.0.0/` and `docs/testing/v6.0.0/` (history), and `.claude/` (a gitignored mirror, never staged).

## 3 What stays untouched and why

| Left alone | Why |
|---|---|
| SKILL:74 (WARN line), :91 (Anchor paragraph), :103, :105 (Output and Exit lines), :304 (error row), :347-349 (Guardrails) | The branch model does not change them (D1). They are pinned by `test_post_release_base_branch.py` (L47-89) and, for :91 and :349, by exact text in `test_worker_contract.py:3394-3409`. Editing one means editing a pin that tests nothing new. The word "mainline" in :74 and :91 stays: the test allows it, and :91 defines it as the live default branch |
| Workstreams A, B, C text, the four install classes (SKILL:125-134, :183-187, :193-195) | Generic across repos; piece 2's U1 to U3 do not replace the proof on the pushed tag (D3) |
| `refs/fan-out-pattern.md` (L9, L19, L26, L29) | "guide" here means a doc ("missing guide"), not workstream D |
| RUN and RESULT header names and the 8-field return contract (SKILL:247-296) | Only the `workstream_results` map loses two keys; the field set is the same |
| Command Activation and "Will Not" lines (CMD:60-79), skill directory name `sc-post-release-protocol` | The installer rule at CMD:79 and SKILL:354 is unrelated |
| `allowed-tools` of skill and command | No new tool needed; no new agent started, so no model question arises |
| `docs/testing/<version>/` as the output default (CMD:36, SKILL:223) | The report and manifest still land there |
| The existing release-integrity wording "report it before proceeding" | Already the right behaviour (D1) |

## 4 Handoffs and mismatches with pieces 1, 2, 3

| Piece | What it hands or asks | Match? | Detail |
|---|---|---|---|
| 1 identity file | HANDOFF item 3: post-release "reads nothing" (design.md:119-125) | Matches | No edit reads the file. The skill keeps the literal remote name `origin` (generic repos); piece 1 has a `remote` role but exempts post-release |
| 2 release-testing | Section 10 items 1, 3, 4: stop writing D and E, edit the named files, do not move the templates | Matches | Templates are deleted, not moved |
| 2 | Item 2: keep A, B, C; C "may shrink", brief 4's call | Partly | A, B, C kept. C is NOT shrunk (D3) |
| 2 | Item 3 lists 8 files | Mismatch (list incomplete) | It omits the command (CMD:3,15,36,42), `tests/unit/test_cli_install.py:222-223` (fails if the templates go and the list stays), the manifest template, `additive-diff.md`, `golden-rule-evidence.md`, `docs/user-guide/commands.md` and `CHANGELOG.md`. Section 2 is the superset |
| 2 | Item 5: post-release does not call `record.sh check` | Matches | D5 reads only the tag |
| 3 release | Handoff: tag, merge commit, version; "the only input is the tag" (design.md:288-302) | Matches | The merge commit is the tag's own commit; nothing else is read (D5) |
| 3 | Ask (a): match the tag exactly | Done | D4. Its UNVERIFIED note on `git tag --list` is resolved: git is exact; the substring was prose at SKILL:71 |
| 3 | Ask (b): fix "the release gate tags the version" at CMD:3,15 and SKILL:41 | Done | Section 2 rows 1 and 8, plus `docs/user-guide/commands.md:471` |
| 3 | Ask (c): run after DONE from a branch cut from the daily branch | Already true | SKILL:347 |
| 3 | `release-procedure.md` is piece 3's page | Gap to hand over | L201 of that page still says the command writes "human-run test guides" and its `--output` text says "guides"; piece 3's PR A should drop both. If it does not, no test fails (grep of `tests/docs/test_release_procedure.py` for "test guides" and "human-run" finds nothing) but the page is wrong. The page test row at `:41-42` is piece 3's |
| 3 | Q1 assumes every promotion is tagged, yet design.md:202 lets an owner leave a merge untagged (result `partial`) | Consistent | Post-release STOPs on such a version (D4) |

Shared-file contention: pieces 2, 3 and this one all edit `src/superclaude/core/HOW-WE-WORK.md` and `CHANGELOG.md`. The plugin copy of HOW-WE-WORK is a byte copy, so whichever PR lands last must re-run the `cp` (row 12). Land this PR after pieces 2 and 3, or rebase and re-copy.

## 5 Tests to add or edit

| Test | Kind | What it pins |
|---|---|---|
| `tests/unit/test_cli_install.py:222-223` | edit (delete 2 list lines) | the installed-file list no longer has the two guide templates |
| `test_post_release_base_branch.py::test_tag_resolution_is_exact` | add | SKILL has no "whose name contains it" and no "pre-tag"; the tag-resolve line says exact |
| `test_post_release_base_branch.py::test_guides_d_and_e_are_gone` | add | the two template files do not exist; the manifest template has no `D_user_e2e_guides` or `E_sysop_e2e_guides`; no file of the skill folder says "Workstream D" or "Workstream E" |
| `test_post_release_base_branch.py::test_baseline_is_the_prior_manifest_tag` | add | the line starting `- **Detect previous release tag**` says "manifest" and no longer says "highest tag" |
| Existing, must stay green with NO edit | check | all of `test_post_release_base_branch.py` (L47-89) and the two rows at `test_worker_contract.py:3394-3409` (their text is SKILL:91 and :349, untouched); eval PRC1, PRC2, PRC4, PRC5 |
| Run before commit | check | `uv run pytest tests/skills/test_post_release_base_branch.py tests/skills/test_worker_contract.py tests/unit/test_cli_install.py tests/recommend tests/core/test_how_we_work_routing_table.py tests/docs/test_release_procedure.py -q`, then `make sync-dev` and `make verify-sync` |

The three new tests go in the existing file (fewest files). Reverse: move them to `tests/skills/test_post_release_update.py` if the "base branch" file name bothers a reviewer.

## 6 Registration

Nothing new is registered: no new command, skill, agent, flag or script. What must be kept in step:
- **Routing guide and its copy:** rows 11 and 12 of section 2 (`src/superclaude/core/HOW-WE-WORK.md`, then `cp` to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`). The skill and command have no plugin copy (CC section 2).
- **Fixture text:** `routing_refresh_cases.json` case S13 (row 13), text only.
- **`make sync-dev`, `make verify-sync`:** `sync-dev` only copies (Makefile:109-125, no delete), so a developer's local `.claude/skills/sc-post-release-protocol/templates/` keeps the two old files and `verify-sync` (`diff -rq`, Makefile:178) would call that drift until they are removed by hand. This worktree has no such `.claude` copy (checked), and `.claude/` is never staged. Existing installed copies keep two orphan templates; the retired-install data is keyed by whole skill name (`install_retired_data.py:44-50`, UNVERIFIED for single files of a kept skill), harmless because no text names them.
- **Piece 3's, not mine:** `docs/developer-guide/release-procedure.md` and `tests/docs/test_release_procedure.py`; piece 2's catalogue and its `file-tests`; the `/sc:release` registration list (release design.md section 14).

## 7 Deliberately left out

- A new input or flag (`--merge-commit`, `--record`, `--guides`): the tag is the only input (D5).
- Reading the release-testing record, the closed parent issue, the tag message or `merge_commit` from the result block: IronClaude-only facts in a generic skill, and a second source that can disagree with the tag.
- Shrinking C to one new-user scenario (D3).
- A formal untagged route with a commit anchor and label rule (D4): new machinery for a case piece 3 removes.
- Turning the failed ancestry check into a STOP (D1).
- Renumbering workstreams, renaming manifest keys, or bumping `schema_version`.
- Moving the two guide templates to release-testing: piece 2 says it will not use them.
- Rewriting `golden-rule-evidence.md` L7 and L26 and the "guide" wording in `fan-out-pattern.md`: generic words, not workstream D.
- Any script (a baseline picker, a tag checker): the baseline is one manifest field and the tag check is one `git tag --list`.
- Reading the identity file or the `remote` role (piece 1 HANDOFF item 3).
- Editing `post_release_command_contract.yaml`: it names neither D nor E.
- Handling non-`vX.Y.Z` tags (`v3.9`, two `archive/` tags in this clone): not a release tag form; exact match means the user must type the tag.
- A retire-data entry for the two deleted templates.

## 8 Open questions for the owner

1. **Is every promotion into the release branch tagged from now on?** Recommendation: yes (piece 3's Q1). Yes: post-release stops on a version with no tag and the old "confirm a pre-tag run" route stays deleted. No: the clause comes back (three small edits at SKILL:71, :73, :303) and a follow-up must add a commit anchor and a label rule, or runs like PR 1258 stay improvised.
2. **If the merge-back has not landed, should post-release stop?** Recommendation: warn. Warn: the run continues, the finding says "merge it back by pull request". Stop: the run waits for the merge-back PR's second approval; costs edits at SKILL:74, :304 and one test.
3. **Delete the guide workstreams D and E, or keep them switched off?** Recommendation: delete. Delete: 16 files touched, templates leave the tree (git history keeps them). Switched off: a 3-edit note, but the folder still says five workstreams and a run can write a second test set.
4. **Baseline for the additive diff: last post-released tag or previous tag?** Recommendation: last post-released tag. Last post-released: the diff and CHANGELOG range include the never-post-released tags (v6.1.0 today). Previous tag: those changes are skipped without a message.
5. **Keep workstream C unchanged although piece 2's U1 to U3 install the same tree?** Recommendation: keep. Keep: one more install run on the tag only when the install surface changed, and it proves the pushed tag works. Shrink: one extra edit to `additive-diff.md` Step 4 and the playbook, and the tag itself is no longer proven.

## 9 Not checked (UNVERIFIED)

- Whether the substring fallback at SKILL:71 ever fired in a real run (no run log read).
- That the GitHub default branch stays the daily branch. Piece 1 says the default is not a role; if it were ever set to the release branch, the ancestry check would pass without proving the merge-back.
- That `make sync-dev` and `make verify-sync` are clean after the deletion, and that the three new tests pass: nothing was edited or run, this is a proposal.
- Whether a test beyond those named compares the HOW-WE-WORK row words: `tests/core/test_how_we_work_routing_table.py` was only grepped (hits at L87, L295, L608-609 name the command); the rest of that file was not read.
- The v5.0.0 manifest keys (only the v6.0.0 manifest was read with `jq`).
- That "newest prior manifest" (SKILL:95 says "newest first" without a rule) sorts by version in a fresh clone; the L76 wording must say "highest version below `<version>`", not file time.
- How piece 3's PR A will word Step 6 of the release page (text not written yet).
- Whether the retired-install data handles a single deleted file of a kept skill (structure suggests only whole skills).
