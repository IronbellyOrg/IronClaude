# Variant 3 (qa lens): update /sc:post-release for the new branch model

Persona: qa. Lens: test surface, edge cases, regression risk, acceptance criteria.
Roles: daily (today `integration`, GitHub default), staging, release (today `master`).
Status: complete (sections 1 to 9). Short names: CC = enrichment/codebase-context.md; RT = release-testing design.md; REL = release design.md; ID = identity-file design.md. Paths of the skill are under `src/superclaude/skills/sc-post-release-protocol/` unless stated. Facts I re-ran in this worktree on 2026-12-10: `git tag --list v6.1` prints nothing while `git tag --list v6.1.0` prints the tag (a list with no wildcard is an exact match); `git ls-remote --tags origin refs/tags/v6.1.0 'refs/tags/v6.1.0^{}'` prints the annotated tag and its peeled commit; `git cat-file -t v6.1.0` prints `tag`; the peeled commit has two parents (a merge commit).

## 1 Decisions

| # | Decision | Answer | Reason | One-line reversal |
|---|---|---|---|---|
| D1 | Names: does the branch model force an edit? What does a failed tag-ancestry check mean? Stop or warn? | No edit to the branch logic. The pinned Anchor paragraph (SKILL.md:91), the WARN line (:74) and the error row (:304) stay byte for byte. A failed ancestry check now has one meaning: the merge-back into daily did not land (or the tag is not on the release line). It stays a WARN. Only wording changes: "The release gate tags the version" (SKILL.md:41, command:3,15), which piece 3 asked for (REL section 18, lines 299-301). | The skill and command type no branch (CC section 2). The default branch is read live (SKILL.md:91) and GitHub's default is the daily branch (CC section 1). The release run ends with the merge-back and post-release runs after DONE (REL lines 301, 211), so after DONE the tag is an ancestor of daily. The paragraph already says the release branch "may not yet have been merged back into the default branch and should be merged back by pull request" (SKILL.md:91). WARN, not STOP, because the scan is anchored to the tag (SKILL.md:59, 91): doc content stays right, only the docs PR base is at stake. | Change WARN to STOP at :74 and :304 and rewrite `test_warn_line_still_ends_with_the_tag` (test_post_release_base_branch.py:73-75). |
| D2 | Guides D and E (hand-test guides) | Remove outright. Keep the letters A, B, C (no renumbering). The two guide templates are deleted. D and E leave the RESULT header, the return contract, the manifest template and the report template. An older manifest's D and E keys are ignored and never carried forward. | RT section 10 items 1, 3, 6 (lines 228-233): release-testing owns "what must pass before the tag"; its row H1 replaces the guides (RT line 145); keeping them gives "two test sets that disagree". v6.0.0 already skipped both (CC section 4) and a PR 1258 guide failed review on a safety finding (CC section 4). A gate needs a new flag (brief says none). Retire-in-place leaves "five workstreams" in 15 SKILL.md lines that an agent could still obey; deletion is checkable with one grep (test T4). | `git revert` the one commit; no other piece reads D or E. |
| D3 | Workstream C (install run on the tag) | Keep as is: zero edits to C text. C does not read the release-testing record. No shrink. | Only a run on the tag proves the tag URL installs and reports the version (RT line 229; its U1 installs at a sha, RT line 131). The package class is already one fresh install, the entry point and one smoke command (workstream-playbook.md:97), so it is the "one new-user scenario" piece 2 suggested. Reading the record needs `record.sh`, which does not exist (REL section 19, line 306), plus the tag message: a new network read in a phase that is read-only until the plan gate. Carrying a green forward from a record is the "stale carry-forward" additive-diff.md:61 warns about. Accepted cost: C repeats U1 to U3 on an identical tree. | Add one sentence to additive-diff.md Step 4 (line 42): carry forward the record's green U rows when `git rev-parse <tag>^{tree}` equals the record commit's tree; `carried-forward` already exists (SKILL.md:273). |
| D4a | Untagged version | Keep the confirmed pre-tag route (SKILL.md:73, :303) and add the missing anchor: the user must name the exact commit; the run is labelled `<version>@<sha7>`; the report says `tag: none`; that commit stands for `<tag>` in the Wave 1 paragraph, so :91 is not edited. | Today the route says "confirm" but not what to anchor to, so the scan reads the working tree, against SKILL.md:59; PR 1258 improvised a label and a baseline (CC section 4). Not "always STOP": piece 3 assumes every promotion is tagged only as an owner-flippable answer (REL Q1, line 272: if flipped, "post-release keeps its needs-a-tag gap"). | Delete the confirm clause at :73 and :303 (2 lines) and test T2. |
| D4b | Exact tag match | SKILL.md:71 becomes: fetch the tag first (`git fetch origin tag <version>`, because the release ran in another session and this clone may lack it), then `git tag --list <version>` (exact); no "name contains it" fallback; no match: STOP and print the tags that contain it, never pick one. | Piece 3 asked (REL line 299). The fallback can match `v1.4.1` against `v1.4.10` (SKILL.md:71 text). Wave 0 lists local tags before Wave 1's fetch (:71 versus :91), so a fresh tag is invisible and the user could "confirm a pre-tag run" for a tagged release: the worst silent error on the first run. | Restore the old clause at :71 (1 line). |
| D4c | Additive-diff baseline | The baseline is the `tag` recorded in the newest prior manifest whose tag is below `<version>` (not the newest file by time); with no manifest, the highest tag below `<version>` (today's rule). Edits: SKILL.md:76, :96, :99. additive-diff.md:13 stays true because its `<prev_tag>` is defined as the baseline (its line 52 already says "the baseline you diffed against"). | Only v5.0.0 and v6.0.0 were post-released; v6.1.0 was not (CC section 4), and more tags will exist. Diffing from "previous tag" drops the unreleased tag's changes: the "Missed delta" of additive-diff.md:60. Line :96 says "newest first" without saying by what; on a fresh clone file times are equal (UNVERIFIED which is meant). | Restore "highest tag strictly below" at :76 and :99. |
| D5 | Order after release | Post-release runs after the release skill reports DONE, from a branch cut from daily (REL lines 301, 211), and is given the tag only (REL line 292: "the only input /sc:post-release takes"). Version = the argument. Merge commit = what the tag peels to; it needs no separate input. Tag message is not read. Checks in order: (1) exact tag fetched (D4b); (2) peel to a commit and print `<tag> at <40 hex>` in the report header (template line 9) so a reviewer compares it with the release result's `merge_commit`; (3) ancestry against the live default branch (existing, WARN). "Merge-back landed" is check 3. | The tag already names the merge commit, so reading `merge_commit` twice adds a second source that can disagree. The tag message only holds the parent issue number (REL line 298), useful only to read the record, which D3 declines. | Add `merge_commit` as an optional second input and a check that it equals the peeled commit (a new flag, so refused by the brief unless a real run shows a mismatch). |

## 2 Edit list (16 files, 2 of them deleted; mostly deletions, about -200 lines net)

Line numbers are today's. Because this touches more than one source file it must go through a written plan (`/sc:workflow`, then `/sc:implement`), per the repo's hard limit.

| File | Lines or section | Change kind | Size | Test pinned or to edit |
|---|---|---|---|---|
| `SKILL.md` | 3, 41, 43, 98, 136, 157, 169, 179, 197, 220, 223, 305, 321, 322, 332 | wording: five to three workstreams, A-E to A-C, "release gate tags" to "the release is tagged first", guides out of the Output and location lines | 15 lines in place | none pinned; T4 new |
| `SKILL.md` | 48-49, 189-191 | delete the D and E bullets and paragraphs | -5 lines | T4 |
| `SKILL.md` | 71 | exact tag, fetch first, no substring (D4b) | 1 line in place | T1 new |
| `SKILL.md` | 73, 303 | pre-tag run needs a named commit and the `<version>@<sha7>` label (D4a). Do not write the phrase "then continue, anchored to the tag" here: the test needs exactly one such line | 2 lines in place | T2 new; keeps `test_warn_line_still_ends_with_the_tag` green |
| `SKILL.md` | 76, 96, 99 | baseline rule (D4c) | 3 lines in place | T3 new |
| `SKILL.md` | 272, 294 | RESULT `workstream_results` and return contract: A, B, C only | 2 lines in place | T6 new |
| `commands/post-release.md` | 3, 15, 36, 40, 42 | same wording changes; `--output` text says "report and manifest". In place only, so piece 3's page cite `post-release.md:15,35-36` (release-procedure.md:201) stays true | 5 lines in place | T4; `test_post_release_command_has_no_base_flag` and `test_cli_install.py:753-779` stay green |
| `refs/workstream-playbook.md` | 3, 12-13, 40, 114-134 | "five" to "three"; drop two TOC rows; retitle hint "(D)" to "(A)"; delete the D and E sections | 4 edits, -23 lines | T4 |
| `refs/additive-diff.md` | 24-27, 54, new sentence after 52 | map rows lose D and E; "all five" to "all three"; one new sentence: an older manifest's `D_user_e2e_guides`, `E_sysop_e2e_guides` and checklist guide fields are dropped, never carried forward, never a gap | 5 in place, +1 | T5 new |
| `refs/golden-rule-evidence.md` | 7, 15, 17, 18, 24, 26 | remove test-guide and sysop examples; rule 3 says "every doc example and install step" | 6 lines | T4 |
| `templates/post-release-report.md` | 9, 22-24, 64-75, 83, 89 | line 9 shows `<tag>` at `<40 hex>` (D5); matrix loses two columns; D and E sections and the "Test guides" artifact line go | -13 lines | T4 |
| `templates/post-release-manifest.json` | 27-29, 58-70 | drop `user_guide`, `sysop_guide`, `D_user_e2e_guides`, `E_sysop_e2e_guides`; fix the two trailing commas so it still parses | -14 lines | T5 (JSON parse) |
| `templates/user-test-guide.md`, `templates/sysop-test-guide.md` | whole files | delete (75 + 78 lines) | -153 lines | `tests/unit/test_cli_install.py:222-223` lists both: delete those 2 lines |
| `tests/skills/test_post_release_base_branch.py` | append | tests T1 to T6 (section 5) | about +45 lines | new |
| `src/superclaude/core/HOW-WE-WORK.md` | 237, 353 | "human test guides" and "human-test" out of the lifecycle and routing rows | 2 lines | `tests/commands/test_routing_plugin_parity.py` needs the copy below |
| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | 237, 353 | byte copy of the source after editing | 2 lines | same parity test |
| `tests/recommend/fixtures/routing_refresh_cases.json` | 227, 234 | request and stop text lose "human test guides" (not pinned: `test_routing_refresh.py:172` only checks "stop" is non-empty; `guide_phrases` at 237 stay) | 2 lines | none |
| `docs/user-guide/commands.md` | 471, 484 | drop "human-run e2e test guides" and "test guides" | 2 lines | none found |
| `CHANGELOG.md` | under `## [Unreleased]` (line 5) | one entry | +1 line | none |

## 3 What stays untouched and why

- SKILL.md:91 (Anchor paragraph) and :349 (Never stage guardrail). Two pins read their exact text: six required strings and a ban on the three branch words (test_post_release_base_branch.py:36-63) and two audit rows keyed on the whole line (test_worker_contract.py:3394-3409, "deferred:P4"). One changed character leaves a stale row and fails. Reviewer check: `git diff -U0 -- SKILL.md | grep -c 'Anchor the scan\|Never stage machine'` must print 0.
- SKILL.md:74 (WARN, ends "then continue, anchored to the tag"), :103 (Output line), :105 (Exit line), the Guardrails words "offline fallback" and "ask the user" (:348): all pinned by the same file (lines 66-81).
- Workstreams A, B, C and Waves 2 to 4 mechanics, the RUN header (no key added; PRC2 greps only the opening strings), the audit.log lifecycle, the PR guardrail `--base <default-branch>` (:348).
- `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`: PRC1 to PRC5 check files exist, the activation line, the two header openings, discovery and no stale `/post-release-update` language (lines 51-141); none names D or E.
- `refs/fan-out-pattern.md`: its "guide" is the generic noun for a how-to doc, not workstream D.
- `docs/testing/v5.0.0/` and `v6.0.0/` (history; their manifests keep D and E keys, handled by the one "drop" sentence).
- `docs/developer-guide/release-procedure.md` and `tests/docs/test_release_procedure.py:41-42`: piece 3's.
- No new script, flag, file, agent or model setting anywhere.

## 4 Handoffs and mismatches

| Piece | What it says | Match or mismatch |
|---|---|---|
| 1 identity file | HANDOFF item 3: post-release "reads nothing" (ID lines 119-125). The default branch is not a role; GitHub's default is the daily branch (CC section 1). | Match: no identity read added. Residual risk: the check (:91) and PR base (:348) follow whatever GitHub's default is. If the owner ever moved it off daily, both would silently follow. Accepted; piece 1 does not give post-release a role. |
| 2 release-testing | RT section 10 (lines 226-233): post-release keeps A, B, C; stops writing D and E; C tests the tag URL; no `check` call; the record is read from the closed parent only if C wants it. | Match on all six items. Mismatch 1: RT line 230 lists 8 files; a grep of the skill folder finds D or E also in `additive-diff.md`, `golden-rule-evidence.md`, the manifest template, the command, `docs/user-guide/commands.md` and `test_cli_install.py:222-223` (section 2 above). Mismatch 2: RT line 230 names HOW-WE-WORK row 237 only; row 353 also says "human-test". Piece 2 should not treat its list as complete. C does not read the record (D3), which RT line 232 allows. |
| 3 release | REL section 18 (lines 288-302): tag only input; match exactly; fix "release gate tags the version"; run after DONE from a branch cut from daily; merge commit and tag message given but not required. | Match on exact tag (D4b), wording (D1), order (D5). Mismatch 3: REL section 14 (line 211) keeps citing "SKILL.md line 74" in the page (release-procedure.md:195). Deleting SKILL.md:48-49 moves the WARN bullet to line 72. Ask piece 3 to cite "the WARN bullet of Wave 0" instead. Mismatch 4: the page text at release-procedure.md:201 says the command writes "human-run test guides"; PR A must drop it. The command cite `post-release.md:15,35-36` still holds (edits there are in place). Mismatch 5: REL hands over `merge_commit` and the tag message; this design reads neither (D5). Mismatch 6: REL line 272 (Q1) assumes every promotion is tagged; D4a keeps the pre-tag route for the day the owner flips Q1, at a cost of 2 clauses. |
| Shared file | Piece 3 adds routing rows near HOW-WE-WORK line 297 (REL line 217); this change edits lines 237 and 353. | Different lines, so no text conflict. Whichever merges second must re-copy the plugin file; `tests/commands/test_routing_plugin_parity.py` fails otherwise. |

## 5 Tests to add or edit

Add to `tests/skills/test_post_release_base_branch.py` (no network, same style as the file today):

| Id | Asserts | Prevents |
|---|---|---|
| T1 | SKILL.md has `git tag --list <version>` and `git fetch origin tag <version>`; it has no "whose name contains it" | the substring fallback coming back; a tag invisible because Wave 0 ran before any fetch |
| T2 | the pre-tag text at :73 and the :303 row both say the user names the commit and the `<version>@<sha7>` label; exactly one line still contains "then continue, anchored to the tag" | an untagged run reading the working tree; breaking the existing WARN test with a repeated phrase |
| T3 | Wave 0's previous-tag line and the Wave 1 additive bullet both say the baseline is the tag of the prior manifest; neither says "newest first" | a skipped tag's changes falling out of the diff |
| T4 | over the skill folder (not the two deleted templates) and the command: no match for `(?i)workstream [DE]\b\|five[- ]workstream\|test guide\|sysop (guide\|surface\|capabilit)\|sysop-(facing\|only)\|\bA.E\b\|A/B/C/D/E\|A→E` (`A.E` matches the dash form in the text) | a half-removed D or E, the likeliest silent defect of this change |
| T5 | the two guide templates do not exist; the manifest template is valid JSON whose `workstreams` keys are exactly `A_user_docs`, `B_tech_docs`, `C_install_deploy`; checklist rows have no guide fields; `additive-diff.md` names the old D and E keys as dropped | invalid JSON after hand-deleting 12 lines; carry-forward resurrecting D and E |
| T6 | the RESULT `workstream_results` line has `"C":` and no `"D":`; the return-contract row says A-C | header and contract disagreeing |

Edit: delete `tests/unit/test_cli_install.py:222-223`. Edit nothing else. Must stay green unedited (each proves a pin was not disturbed): the 6 parametrized cases and 7 plain tests of `test_post_release_base_branch.py`; both `deferred:P4` rows at `test_worker_contract.py:3394-3409`; PRC1 to PRC5; `test_cli_install.py:731-799`; `test_routing_plugin_parity.py`; S13's `guide_phrases`. Trap: `test_worker_contract.py:2822-2825` audits every new line in skills and commands for `git add|commit|push|merge|stash|update-ref|worktree add|remove` and `gh pr|api`. The new text uses only `git fetch`, `git tag --list`, `git rev-parse` (not matched, as piece 3 notes for `git tag`); never write "git commit" or "gh pr" in the new sentences.

Becomes untested: hand-test coverage of the user surface moves to release-testing H1 (RT line 145); a surface the catalogue lacks needs a catalogue row, not a guide (RT line 233). The ancestry WARN and the tag fetch have text pins only, no behaviour test (they need a remote); the first real release is their test.

Acceptance on the first real release (a reviewer checks each mechanically): (1) run from a clone that lacks the tag: no "not tagged" question, the tag is fetched; (2) report header shows `<tag> at <40 hex>` and it equals `git rev-parse <tag>^{commit}` and the release result's `merge_commit`; (3) ancestry line says passed, or a finding with the branch list; (4) run mode additive, and the report's diff command starts at the prior manifest's `tag`; (5) the output dir has no `user/` or `sysop/` folder and `workstream_results` has only A, B, C; (6) the new manifest has no `D_` or `E_` key even though the baseline manifest does.

## 6 Registration

Nothing new is added (no command, skill, script, agent or flag), so nothing new is registered. What must move in step with these edits:
- `src/superclaude/core/HOW-WE-WORK.md` rows 237 and 353, then the byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`; `uv run pytest tests/commands/test_routing_plugin_parity.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py -q`.
- `make sync-dev`, then `make verify-sync` (the `.claude/` mirror is gitignored sync output; never stage it, repo CLAUDE.md). The skill and the command have no plugin copy (CC section 2; the only plugin hit is the HOW-WE-WORK copy).
- `tests/unit/test_cli_install.py:222-223` (installed-file list), `docs/user-guide/commands.md:471,484`, the routing fixture text (227, 234), `CHANGELOG.md` under `## [Unreleased]` (line 5).
- Installer facts stay: the directory name `sc-post-release-protocol` (SKILL.md:354) and the command's activation text (test_cli_install.py:753-779) are not touched.
- Piece 3's, not this change: `docs/developer-guide/release-procedure.md` (Step 6, lines 186-201), `tests/docs/test_release_procedure.py:41-42`, `CLAUDE.md:135`, `CONTRIBUTING.md:74` (REL lines 211-217).
- Merge order: this change can land before or after piece 3's PR A, because the page cites only a line number and a phrase (mismatches 3 and 4); the page edits belong to piece 3 either way.

## 7 Deliberately left out

- A `--guides` flag or any gate for D and E: new surface, and it keeps two test sets alive.
- Reading the release-testing record, the tag message or `merge_commit`: D3 and D5.
- Stopping on a failed ancestry check: D1 (the scan is anchored to the tag, so content is right).
- A check that the tag peels to a two-parent commit. I ran it by hand for v6.1.0 (two parents), but a tag on a one-parent squash is the release skill's stop (REL line 249, cut 6, `MERGE_SHAPE`), not post-release's.
- A `tag_commit` key in the RUN header or manifest: the sha goes in the report header only (template line 9); a new key is new surface for PRC2 and every parser.
- Renumbering the workstreams: old reports and manifests keep reading.
- Shrinking C, or a carry-forward from the record (reversal in D3).
- Any identity-file read: piece 1 says post-release reads nothing.
- A behaviour test of the ancestry check or the fetch: it needs a remote and a clone; text pins plus the first real release's checklist are the cheap cover.
- A change to `fan-out-pattern.md`, the PR-base guardrail, the audit.log lifecycle or the eval suite.
- Deleting `docs/testing/v5.0.0/user/` and `sysop/`: history, not this change.
- PR 1258's three "real home unchanged" trips (CC section 4): a hazard of C's environment, not of the branch model; RT row U1 already carries the guard (RT line 131).

## 8 Open questions for the owner

1. Should a failed tag-ancestry check STOP? My recommendation: no, keep WARN. WARN: the run continues, the docs PR targets daily, and the finding lists the remote branches that contain the tag. STOP: the run ends at Wave 1; the owner finishes the merge-back and runs it again (2 lines and 1 test change).
2. Keep the confirmed pre-tag route (with the named commit)? Recommendation: keep. Keep: an untagged run is possible and labelled `<version>@<sha7>`. Remove: no tag, no run, which matches piece 3's assumed answer to its Q1 (2 lines and test T2 change).
3. Should workstream C read the release-testing record? Recommendation: no, not until a real release shows the repeated install wasted time. No: C runs on the tag as today. Yes: add the carry-forward sentence in D3's reversal; it needs `record.sh` and the parent number from the tag message.
4. Should `6.1.0` (no leading v) still resolve? Recommendation: no, STOP and list the tags that contain it. No: one clear error. Yes: add one exact retry with `v<version>` at :71; still exact, never a substring.
5. Delete D and E outright, or leave a one-line "retired" note in the skill? Recommendation: delete; the note would sit beside 15 live "five workstreams" lines unless all are edited anyway, and T4 would then need an exception. Delete: T4 stays absolute. Note: add the note and one T4 exception.

## 9 Not checked (UNVERIFIED)

- `git fetch origin tag <version>` is standard git syntax but I did not run it (it writes a local tag). I ran only the read-only `git tag --list`, `git ls-remote --tags`, `git cat-file -t` and `git rev-list --parents` calls named at the top.
- What "newest first" means at SKILL.md:96 (file time or path order): the text is silent; D4c avoids the question by selecting on the manifest's `tag`.
- Whether the write-verb audit accepts my new sentences: I read the regex (test_worker_contract.py:2822-2825) and wrote them to avoid it, but I did not run the test; the edit run must.
- Whether `record.sh` ships as piece 2 designed it (REL line 306 says it does not exist yet).
- Whether GitHub's default branch stays the daily branch (piece 1's correction, via CC).
- Whether piece 3's owner flips its Q1 (every promotion tagged).
- The `## [Unreleased]` heading is at CHANGELOG.md:5 (read); whether this change wants an entry is a project habit I took from REL line 217, not a rule I read.
- Other tests under `tests/` that pin SKILL.md text: my grep for `post-release` over `tests/` (excluding `test_worker_contract.py`) found only the files named above; a differently spelled pin would not appear.

