---
title: "Update /sc:post-release for the new branch model (daily, staging, release)"
type: requirements
status: draft for design
created: 2026-12-10
source: .dev/brainstorms/20261210-post-release-update/seed-brief.md
base: variant 2 sonnet:refactorer
---

# Update /sc:post-release for the new branch model: unified spec

Short names. SKILL = `src/superclaude/skills/sc-post-release-protocol/SKILL.md`; CMD = `src/superclaude/commands/post-release.md`; AD = `refs/additive-diff.md` of the skill; CC = `enrichment/codebase-context.md`; piece 1 = identity file design, piece 2 = release-testing design, piece 3 = release design (designs under their own worktrees, `.dev/designs/20261210-*/design.md`). P-ids are items P1 to P16 of `adversarial/adversarial/refactor-plan.md`; INV-ids are the 26 findings of `adversarial/adversarial/invariant-probe.md`. Branches are named by role only (daily, staging, release). Line numbers were re-read on 2026-12-10 in this worktree and are for the files as they stand before the edits.

## 1 Result in one screen

`/sc:post-release` keeps its shape. It gets three behaviour fixes and one deletion, and no new flag, script, file or agent.

- It finds the tag by exact name only, locally or on origin, and STOPS when there is none. The "confirmed pre-tag run" route is deleted (D4).
- It diffs from the last post-released tag (the highest tag below `<version>` that a prior manifest names), not from "the highest tag below" (D4).
- It stops writing the hand-test guides (workstreams D and E), which release-testing now covers. Workstreams A, B and C keep their text (D2, D3).
- The existing check that the tag is an ancestor of the default branch already means "the merge-back landed" once the default branch is the daily branch (today `integration`; the release branch is today `master`). It stays a warning and no test-pinned line is edited (D1).
- From the release step it reads one thing, the tag (D5).

Files touched: 16 (14 edited, 2 deleted: the two guide templates). Net change is mostly deletion. The SKILL.md lines that tests pin by text stay byte for byte (section 4).
<!-- Source: Base (original, modified) - rewritten as the plan's "result in one screen"; counts from section 3 -->

## 2 Decisions

### D1 Names: does the branch model force an edit?

- **Answer:** no edit for the branch model. A failed ancestry check means "the merge-back into the daily branch has not landed (or the tag is not on the release line)". It stays a WARN.
- **Reason:** SKILL:91 resolves the default branch live (`git ls-remote --symref origin HEAD`) and tests that the tag is an ancestor of that remote ref. After piece 3 the default branch is the daily branch, and piece 3's finished state `DONE` is "the remote tag exists and its commit is an ancestor of DAILY" (release design.md:119), the same test. Neither SKILL nor CMD types a branch name (CC section 2), and piece 1 exempts post-release from the identity file ("post-release, which reads nothing", identity design.md:119 to 125). SKILL:91 already tells the reader the release branch "may not yet have been merged back into the default branch and should be merged back by pull request".
- **Why WARN, not STOP:** the scan reads the tag, not the daily branch (SKILL:59, :91), so the doc facts are right either way. The merge-back PR needs a second person's approval (release design.md:128) and may sit for hours; a STOP would idle the run. The cost: the docs branch is cut from the daily branch (SKILL:347) and may lack the release commit, so it may need a rebase; the finding line says so.
- **Precondition:** the GitHub default branch stays the daily branch (it does today). If it moves, the check passes without proving the merge-back and the docs PR base (SKILL:348) follows it. Trigger to act: the owner moves the default; then post-release needs a role read and piece 1's exemption changes.
- **Reversal:** make it a STOP by editing SKILL:74 and SKILL:304 and the test `test_warn_line_still_ends_with_the_tag` (`tests/skills/test_post_release_base_branch.py:73 to 75`); SKILL:91 stays untouched either way. See Q2.
- **Payoff of no edit:** the two exact-text rows at `tests/skills/test_worker_contract.py:3394 to 3409` and every pin in `test_post_release_base_branch.py` stay valid, with zero test edits for D1.
<!-- Source: Base (original) - D1; precondition line from base section 9 and debate A-001 (QUALIFY) -->

### D2 Guides D and E (the hand-test guides)

- **Answer:** delete them outright. Keep the letters A, B, C (no renumbering), so the manifest keys `A_user_docs`, `B_tech_docs`, `C_install_deploy` and the RESULT keys keep their names.
- **Reason:** piece 2 owns "what must pass before the tag" and says two test sets would disagree on pass criteria (release-testing design.md:228 to 233, items 1, 3 and 6). Its row H1 now covers the same ground and says it "replaces the hand-test guides" (design.md:145). v5.0.0 and PR 1258 wrote the guides; v6.0.0 skipped them by owner decision 6.6 (`docs/testing/v6.0.0/README.md:5`); PR 1258 wrote 25 guides and one failed review on a safety finding (CC section 4).
- **Cheaper variant rejected:** a 3-edit "D and E are retired" note. D and E wording sits on 18 more SKILL.md lines besides the two blocks that define them (section 3, row 1), so the folder would still say "five workstreams" and still hold the templates, and a run could still write a second test set.
- **Old data:** the v5.0.0 and v6.0.0 manifests carry `D_user_e2e_guides` and `E_sysop_e2e_guides`, and the coverage checklist rows carry guide fields (`user_guide`, `sysop_guide`, `v5_user_guide`, `v5_sysop_guide`; probe INV-004). One sentence in AD Step 5 names those keys and fields and says to drop them when carrying a manifest forward (P7). Earlier guide folders (`docs/testing/v5.0.0/user/` and `sysop/`) stay as history; the CHANGELOG entry says so (INV-005). Nothing in `src` or `tests` Python reads the manifest other than the installed-file list in `tests/unit/test_cli_install.py` (grep run in this merge), so `schema_version` stays 1.
- **Result header:** `workstream_results` carries A, B, C only (SKILL:272, :294). The eval suite checks only that the RUN and RESULT header strings exist (`post_release_command_contract.yaml`, PRC2, line 89), so it does not change.
- **Reversal:** `git revert` of the deletion commit restores the templates, playbook sections and keys in one step. For a repo without release-testing, see Q3.
<!-- Source: Base (original, modified) - D2; "nobody asked for them in two of three runs" replaced per plan item P1; old-data sentence per P7 -->

### D3 Workstream C (the install run on the tag)

- **Answer:** keep C exactly as it is. No edit to its text (SKILL:125 to 134, :187, :193 to 195).
- **Reason:** C is the only run against the real pushed tag; piece 2 says "only after the tag does a tag URL exist" (release-testing design.md:229). It is generic across repos (four install classes, SKILL:127 to 132), and the skill is installed outside this repo, so it must not read an IronClaude record or the closed parent issue (seed brief constraint). Reading the record also needs `record.sh`, which does not exist yet (release design.md:306).
- **The overlap cost is already handled:** AD:42 lets a prior green install carry forward with an explicit "not re-run" statement, and `c_e2e_result` already has the value `carried-forward` (SKILL:273, :295). When the install surface changed, C runs again on the tag after piece 2's U1 to U3 ran on the same tree; that run proves the tag URL works, which U1 to U3 cannot.
- **Reversal (shrink C):** one sentence in AD Step 4 allowing a green run of the same tree to be carried forward when the caller names it. Shrinking the playbook's C section would be a second step, not taken. See Q4.
<!-- Source: Base (original) - D3 -->

### D4 Untagged, exact tag, baseline

#### D4a No tag: STOP

- **Answer:** the "confirmed pre-tag run" route is deleted. SKILL:71 loses its second sentence ("If the version isn't tagged yet, say so and confirm before proceeding"). SKILL:73 loses "AND the user has not confirmed a pre-tag run" and carries the STOP text below. The error row at SKILL:303 reads "STOP: no tag locally or on origin" with no confirm clause (P8).
- **Reason:** SKILL:91 opens "Anchor the scan to the tagged commit. Once the tag is resolved, ...", so a run with no tag has no anchor. PR 1258 improvised one: a version label built from the release branch name and a short sha, and a manifest with a null tag (CC section 4; values read by the lead from its branch). Making that formal needs a commit anchor, a label rule and a null tag in the manifest: new machinery. Piece 3 assumes every promotion is tagged (Q1, release design.md:272); if an owner leaves one untagged the result is `partial` and nothing runs after it (design.md:202).
- **STOP text (P3), for SKILL:73:**

```text
No tag `<version>` found locally or on origin (tags are matched by exact name, with the leading `v`). The release step creates the tag and merges it back; run this after it.
```

  A person who types the version without `v` is told the right thing: piece 3's command takes `X.Y.Z` with no `v` (release design.md:74) and `git ls-remote --tags origin 6.1.0` prints nothing (INV-008). The text does not say "nothing was written", because `audit.log` may already be open (SKILL:81, :231, :234; INV-003).
- **Reversal:** put the clause back (three small edits at SKILL:71, :73, :303) and add a commit anchor and a label rule. That follow-up is needed if Q1 is answered "no".
<!-- Source: Variant 2 (base), plan items P3 and P8 -->

#### D4b Exact tag only

- **Answer:** SKILL:71 resolves the tag by exact name, with a read-only remote lookup, and no substring fallback. Final wording (P2), replacing "prefer an exact tag match (`git tag --list <version>`), else the tag whose name contains it":

```text
Resolve its tag by exact name only. `git check-ref-format refs/tags/<version>` must pass. Then a hit of `git tag --list -- <version>` or of the read-only `git ls-remote --tags origin refs/tags/<version>` counts. A partial or substring name never counts (if only longer names start with it, say so and STOP; never pick one). If origin answered and lacks a tag that exists locally, STOP: "tag exists only locally". If origin could not be reached and the tag is not local, STOP with a message that says so. Do not fetch in Wave 0.
```

- **One new line in Wave 1 (P4)**, placed after the Anchor paragraph; the paragraph itself is not edited:

```text
If `<version>` is not in `git tag --list` after the fetch, STOP.
```

- **Reason:** the bug is the prose fallback "else the tag whose name contains it" (SKILL:71); it can match `v1.4.1` to `v1.4.10`, which piece 3 asks post-release to stop doing (release design.md:299 to 300). `git tag --list` with no wildcard is already exact: in this clone `git tag --list 'v6.0'` printed nothing and `git tag --list 'v6.0.0'` printed `v6.0.0` (run by the base author). Wave 0 runs before the Wave 1 fetch (SKILL:71 against :91), so a tag made in another session may not be local yet; the read-only `ls-remote` finds it without a Wave 0 write, and SKILL:91's `--tags` fetch (pinned at `test_post_release_base_branch.py:40`) brings it local. `git check-ref-format` rejects wildcards, spaces and `..`, and `--` keeps a leading dash from being read as an option (INV-007, run by the probe). The new Wave 1 line closes INV-002: SKILL:91 treats a failed fetch only as "ancestry unverified", so without it `git show <tag>:<path>` would run on a missing ref. The "tag exists only locally" STOP closes INV-001: a local rehearsal tag is not a published release.
- **Reversal:** restore the fallback phrase at SKILL:71 and drop the new Wave 1 line.
<!-- Source: Variant 1 (spec) and Round 2 advocates 1 to 3 via plan item P2; Wave 1 line from probe INV-002 via plan item P4 -->

#### D4c Baseline of the additive diff

- **Answer:** the baseline is the tag recorded in the prior manifests, not "the highest tag below `<version>`". Final wording (P5) for SKILL:76, keeping the label `- **Detect previous release tag**` and the field name `previous_tag` everywhere (RUN header SKILL:252, manifest, report):

```text
- **Detect previous release tag** (for additive mode): among prior manifests that name a `tag` (searched as in Wave 1), take the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field). Read that manifest as the baseline state and record its tag as `<prev_tag>`. If none exists, there is no baseline and the run is ground-up.
```

- **Companion edits:** SKILL:95 "newest first" becomes "highest tag first, manifests without a tag skipped for the baseline". SKILL:99 says Additive means "a prior manifest naming a tag below `<version>` exists" and the delta is computed from the baseline tag. AD:13 stays (its `<prev_tag>` is defined as the baseline at AD:52). AD:14 reads every CHANGELOG section above the baseline up to `<version>`, from the file at the tag (`git show <tag>:CHANGELOG.md`), and says the headings omit the leading `v` (they are `## [6.1.0]`, CHANGELOG.md:74) (P6).
- **Reason:** SKILL:76 and AD:13 diff from the previous tag, while AD:7 and AD:52 treat the prior manifest as the baseline. They disagree whenever a tag was never post-released: v6.1.0 today (only v5.0.0 and v6.0.0 have a run, CC section 4), and with every promotion now a tag the gap grows. PR 1258 had to choose v6.0.0 (CC section 4). Over-scoping a delta is safe and under-scoping is a silent gap (SKILL:101). "Strictly below" stops a re-run of the same version from diffing against itself. Version-number order matters because plain text order puts v6.10.0 before v6.9.0 (INV-010). Manifests without a tag (PR 1258's) are skipped, and an empty chain means ground-up, which is safe (INV-014).
- **Reversal:** put "the highest tag strictly below `<version>`" back at SKILL:76, :95, :99 and the old CHANGELOG sentence at AD:14.
<!-- Source: Variant 2 (spec), plan items P5 and P6 (Round 2 advocates 1, 2, 3; probe INV-010, 014, 016, 017) -->

### D5 Order after release: what post-release reads, what it checks first

- **Answer:** post-release reads exactly one thing, the tag `<version>` ("the only input /sc:post-release takes", release design.md:292). The merge commit is the tag's own commit (`git rev-parse <tag>^{commit}`), which the anchor step already uses; the version is the tag name. It does NOT read the result block's `merge_commit` (a second source that could disagree with the tag), the tag message or the closed parent issue, and it does NOT call piece 2's `record.sh check` (release design.md:297 to 298, release-testing design.md:232).
- **Checks first:** Wave 0 resolves the exact tag (STOP if none), then Wave 1 runs the existing ancestry check, which is piece 3's `DONE` test (D1). No new check, no new step. It runs from a branch cut from the daily branch, which SKILL:347 already says ("feature branch off the default branch resolved in Wave 1"; the PR `--base` is that value, SKILL:348).
- **Reversal:** add an optional `--merge-commit` input and a check that it equals `git rev-parse <tag>^{commit}`, only if a real run shows that the tag and the release result can disagree. That is a new flag, so it needs a real case first.
<!-- Source: Variant 2 (base), D5; reversal line added per plan item P1 (taken from Variants 1 and 3) -->

## 3 Final edit list (14 edited files, 2 deleted)

Paths are under `src/superclaude/skills/sc-post-release-protocol/` unless a full path is given. Sizes are estimates until the edit is made. (The merge draft also renamed the audience word "sysop" to "operator" in three generic places because a broad sweep token hit them; the lead removed those edits and narrowed the sweep instead, section 6 and section 12.)

| # | File | Lines or section | Change | Size | Test pinned or edited |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | L3, L41, L43, L48 to 49, L71, L73, L76, L95, L98, L99, L136, L157, L159, L169, L179, L189 to 191, L197, L220, L223, L272, L294, L303, L305, L321 to 322, L332; one new line after L91 | L3: drop the guides and "hand-testable". L41: "The release gate tags the version" becomes "The release step tags the version, then merges the release back into the default branch" (the words "user, operator, or sysop" in the same sentence are an audience list and stay). L43, L98, L159, L169, L179: "five" to "three", "A-E" to "A-C". L48 to 49: delete the D and E bullets. L71, L73, L303: D4a and D4b. L76, L95, L99: D4c. New line after L91: D4b (P4). L136, L272, L294, L321, L322, L332: key and range lists become A, B, C. L157: "while D is a full tasklist" becomes "while C". L189 to 191: delete the D and E paragraphs (and one blank line, so no double blank). L197, L220: drop the D and E items. L223: "Test guides land in" becomes "The report and manifest land in". L305: drop "no sysop surface" | 354 to about 350 | None pinned on these lines. L74, L91, L103, L105, L304 and L347 to 349 are not edited (section 4) |
| 2 | `refs/workstream-playbook.md` | L3, L12 to 13, L40, L114 to 134 | L3 "five" to "three"; delete the two contents lines; L40 "(D)" becomes "(A)"; delete the D and E sections (L114 to the end of the file) | 134 to about 111 | none |
| 3 | `refs/additive-diff.md` | L14, L24 to 27, Step 5 (L44 to 52), L54 | L14: CHANGELOG range (P6); its "user- vs. sysop- vs. internally-facing" and the audience list at L16 are audience words, not workstream E, and stay. L24 to 27: drop D and E from the table; L26 "A/D" becomes "A"; L27 "B and/or E" becomes "B" (the words "sysop capability" stay). Step 5: one sentence naming `D_user_e2e_guides`, `E_sysop_e2e_guides` and the checklist fields `user_guide`, `sysop_guide`, `v5_user_guide`, `v5_sysop_guide`, to drop when carrying forward; old guide folders stay as history (P7). L54 "all five" to "all three". L13 stays | net +1 | none |
| 4 | `refs/golden-rule-evidence.md` | L15, L18, L24 | L15 "In workstreams D and E" becomes "In A, B and C"; L18 drop the "Workstream E finding no sysop surface" clause; L24 delete the Workstream E example. L7, L17, L26 stay | net -1 | none |
| 5 | `templates/post-release-manifest.json` | L27 to 29, L58 to 70 | Delete `user_guide` and `sysop_guide` and the `D_user_e2e_guides` and `E_sysop_e2e_guides` objects; fix the trailing commas at L27 and L58 so it still parses | 72 to about 58 | new test 5 parses it (section 6) |
| 6 | `templates/post-release-report.md` | L10, L22 to 24, L64 to 75, L83, L89 | L10 label "Previous release" becomes "Baseline (last post-released tag)". (The L18 example sentence ends "no sysop surface"; it is an honesty example, not workstream E text, and stays.) L22 to 24: drop the D and E columns. L64 to 75: delete the D and E sections (this covers the "Sysop surface exists?" lines at L73 to 74). L83 "A-E" becomes "A-C". L89: drop the "Test guides" line | 94 to about 81 | none |
| 7 | `src/superclaude/commands/post-release.md` | L3, L15, L36, L40, L42, L77 | L3: drop "and human-run e2e test guides"; "release gate" becomes "release step". L15: same phrase. L36: `--output` text "report, manifest, and test guides" becomes "report and manifest". L40: "five" to "three". L42: drop D and E. L77: "five-workstream" to "three-workstream". L3, L15, L36 change in place, so piece 3's cite `post-release.md:15,35-36` stays true | 85, net about 0 | `test_post_release_command_has_no_base_flag` (`test_post_release_base_branch.py:84 to 86`): no `--base` is added |
| 8 | `tests/unit/test_cli_install.py` | L222 to 223 | delete the two list lines naming the deleted templates | -2 | this IS the test edit; without it the install-list test fails |
| 9 | `tests/skills/test_post_release_base_branch.py` | append | five new tests (section 6) | about +50 | new |
| 10 | `src/superclaude/core/HOW-WE-WORK.md` | L237, L353 (cite by row text, not number) | edit only the guide tokens: "and human test guides" out of the lifecycle row (L237); "human-test" and "human test guides" out of the routing row (L353) | 2 lines | S13 at `tests/core/test_how_we_work_routing_table.py:606 to 617`: the row must still hold the six phrases of P12 |
| 11 | `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | same two lines | byte copy of row 10 (`cp`, then `cmp` last, section 7) | 2 lines | `cmp` equal; parity test `tests/commands/test_routing_plugin_parity.py` |
| 12 | `tests/recommend/fixtures/routing_refresh_cases.json` | L227 (request), L234 (`stop`), case S13 | "human test guides" out of both texts; `guide_phrases` (L237) untouched | 2 lines | `test_routing_refresh.py:172` checks only that both are non-empty |
| 13 | `docs/user-guide/commands.md` | L471, L484 | L471: "release gate" becomes "release step", drop "human-run e2e test guides". L484: `--output` text "report, manifest and test guides" becomes "report and manifest" | 2 lines | none found |
| 14 | `CHANGELOG.md` | `## [Unreleased]` (L5) | one entry: guides D and E removed from `/sc:post-release`; tag matched by exact name; baseline is the last post-released tag; earlier guide folders stay as history | +3 | none found (UNVERIFIED that a test requires it; the repo changelog habit asks for it) |
| 15 | `templates/user-test-guide.md` | whole file | delete (`git rm`) | -75 | row 8 |
| 16 | `templates/sysop-test-guide.md` | whole file | delete (`git rm`) | -78 | row 8 |

Not in this list on purpose: `docs/developer-guide/release-procedure.md` and `tests/docs/test_release_procedure.py` (piece 3's, section 5); `docs/testing/v5.0.0/` and `docs/testing/v6.0.0/` (history); the eval suite file; `.claude/` (a gitignored mirror, never staged).
<!-- Source: Base (original, modified) - V2 edit table, rebuilt with plan items P6, P7, P10, P11, P12 and the report template L18 and AD L14, L16, L27 that the sweep forces -->

## 4 What stays untouched and why

| Left alone | Why |
|---|---|
| SKILL:74 (the WARN line), SKILL:91 (the Anchor paragraph), SKILL:103 and :105 (Output and Exit lines), SKILL:304 (error row), SKILL:347 to 349 (Guardrails) | The branch model does not change them (D1). `test_post_release_base_branch.py` pins them (the paragraph's six strings and its ban on the three branch names, the Output and Exit prefixes, the WARN suffix, "offline fallback" and "ask the user"), and `test_worker_contract.py:3394 to 3409` keys two rows on the exact text of SKILL:91 and SKILL:349. Editing one means editing a pin that tests nothing new. The word "mainline" stays in L74 and L91 (the test allows it). The new Wave 1 line (P4) is its own paragraph and does not touch L91 |
| Workstreams A, B, C text and the four install classes (SKILL:125 to 134, :183 to 187, :193 to 195) | Generic across repos; piece 2's U1 to U3 do not replace the run on the pushed tag (D3) |
| `refs/fan-out-pattern.md` (L9, L19, L26, L29) | "guide" there means a doc ("missing guide"), not workstream D |
| `refs/golden-rule-evidence.md` L7, L17, L26 | "test guide" and "no sysop surface" appear as plain words and examples; they are named exceptions of the sweep (P10), so no edit is forced |
| RUN and RESULT header names, the 8-field return contract (SKILL:247 to 296) | Only the `workstream_results` map loses two keys; the field set is the same. SKILL:81, :83 and :319 say "previous tag"; the field name `previous_tag` is kept and now means the baseline |
| Command Activation and "Will Not" lines (CMD:60 to 79), the skill directory name `sc-post-release-protocol` (SKILL:354), `allowed-tools`, the default output folder `docs/testing/<version>/` | The installer rule is unrelated; no new tool or agent, so no model question arises; the report and manifest still land in the same folder |
| `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` | PRC1 to PRC5 name files, the Activation line, header strings and discovery, never D or E |
| `docs/developer-guide/release-procedure.md` and `tests/docs/test_release_procedure.py:41 to 42` | Piece 3's page and page test |
| `docs/testing/v5.0.0/` and `docs/testing/v6.0.0/` | History, including their D and E blocks (one Step 5 sentence tells the next run to read and drop them) |
<!-- Source: Base (original, modified) - V2 section 3; golden-rule exceptions and RESULT-header row per plan items P10 and the NOT-being-made table -->

## 5 Handoffs and mismatches with pieces 1, 2, 3

| Piece | What it hands or asks | Match? | Detail |
|---|---|---|---|
| 1 identity file | HANDOFF item 3: post-release "reads nothing" (identity design.md:119 to 125) | Matches | No edit reads the file. The skill keeps the literal remote name `origin` (generic repos). The GitHub default branch equals the daily branch only by setting (D1 precondition) |
| 2 release-testing | Section 10 items 1, 3, 4, 5, 6 (design.md:228 to 233): stop writing D and E, edit the named files, do not move the templates, no `check` call, no second test set | Matches | The templates are deleted, not moved; D5 reads only the tag |
| 2 | Item 2: keep A, B, C; C "may shrink" (brief 4's call) | Partly | A, B, C kept; C is NOT shrunk (D3) |
| 2 | Item 3 file list (design.md:230) | Mismatch (list short) | It names 8 files: SKILL.md, the playbook, the report template, both guide templates, HOW-WE-WORK row 237 with its plugin copy, and the routing fixture. This spec touches 16. Missing from piece 2's list: the command, `refs/additive-diff.md`, `refs/golden-rule-evidence.md`, the manifest template, `docs/user-guide/commands.md`, `tests/unit/test_cli_install.py`, the new tests in `test_post_release_base_branch.py`, and `CHANGELOG.md`. It also names row 237 only, while row 353 says "human-test" too. Section 3 is the superset |
| 3 release | Handoff block (design.md:288 to 302): the tag is the only input; ask (a) match the tag exactly | Done | D4b. Piece 3's UNVERIFIED note on `git tag --list` is resolved: git is exact for a name with no wildcard; the substring was prose at SKILL:71 |
| 3 | Ask (b): fix "the release gate tags the version" at CMD:3, CMD:15 and SKILL:41 | Done | Section 3 rows 1, 7 and 13 (also `docs/user-guide/commands.md:471`) |
| 3 | Ask (c): run after `DONE`, from a branch cut from the daily branch | Already true | SKILL:347 |
| 3 | The command takes `X.Y.Z` with no `v` (design.md:74); post-release needs the tag with its `v` | Mismatch to close | The result block's `next` line must print the tag with its `v` (for example `/sc:post-release vX.Y.Z`), or the STOP in D4a is the first thing a person sees (INV-008) |
| 3 | Page `docs/developer-guide/release-procedure.md`, Step 6: L195 cites "`SKILL.md` line 74", L201 says the command writes "human-run test guides" and its `--output` text says "guides" | Gap to hand over | Piece 3's PR A (design.md:211 to 217) should cite "the WARN bullet of Wave 0" instead of a line number (deleting SKILL L48 to 49 moves that bullet) and drop both guide phrases. If it does not, no test fails (`tests/docs/test_release_procedure.py` has no "guides" text and pins only L41 to 42), but the page is wrong. The cite `post-release.md:15,35-36` still holds (section 3, row 7). The page test row at L41 to 42 is piece 3's |
| 3 | Q1 assumes every promotion is tagged (design.md:272), yet design.md:202 lets an owner leave a merge untagged (result `partial`) | Consistent | Post-release STOPs on such a version (D4a) |
| 2, 3 and this spec | All edit `src/superclaude/core/HOW-WE-WORK.md`, its plugin byte copy and `CHANGELOG.md` (piece 3: design.md:217) | Contention | Different rows, no text conflict. Whichever PR lands last re-runs the `cp` and `cmp` (section 7). Land this one after pieces 2 and 3 (Q5) |
<!-- Source: Base (original, modified) - V2 section 4; row-353 note, `next`-line mismatch and page cites per plan item P15 -->

## 6 Tests

The five new tests go in the existing `tests/skills/test_post_release_base_branch.py` (fewest files; move them to `tests/skills/test_post_release_update.py` if a reviewer dislikes the name). They need no network.

| Test | Kind | What it pins |
|---|---|---|
| `tests/unit/test_cli_install.py:222 to 223` | edit (delete two list lines) | the installed-file list no longer names the two guide templates |
| `test_tag_resolution_is_exact` | add | SKILL has `git check-ref-format`, `git ls-remote --tags origin refs/tags/<version>`, no "whose name contains it", and both STOP sentences (no tag; origin unreachable) plus "tag exists only locally" |
| `test_no_untagged_route` | add | SKILL has no "pre-tag" and the STOP for no tag is present (L73 and the L303 row) |
| `test_baseline_skips_manifests_without_a_tag` | add | the line starting `- **Detect previous release tag**` says "naming a tag", "version numbers" and "ground-up"; SKILL has no "newest first" and no "highest tag strictly below `<version>` under" |
| `test_guides_d_and_e_are_gone` | add | the sweep below finds nothing |
| `test_manifest_template_has_only_a_b_c` | add | the manifest template parses (`json.loads`); `workstreams` keys are exactly `A_user_docs`, `B_tech_docs`, `C_install_deploy`; checklist rows have no guide fields; both guide templates are absent |
| Existing, no edit, must stay green | check | all of `test_post_release_base_branch.py` today; the two rows at `test_worker_contract.py:3394 to 3409`; eval PRC1 to PRC5 (CC section 3) |

**Sweep (P10), case-sensitive** (a case-blind `A.E` pattern hit the word "are" 20 to 25 times in round 1). Write the en dash and the arrow as the Python escapes `\N{EN DASH}` and `\N{RIGHTWARDS ARROW}` so the test file stays ASCII. It runs after the deletion, over the folder as it will exist.
- Tier one, over the whole skill folder and the command: `\bfive[ -]workstreams?\b`, `\bA[-\N{EN DASH}\N{RIGHTWARDS ARROW}]E\b`, `A/B/C/D/E`, `\b[DE]_(?:user|sysop)_e2e_guides\b`, `(?:user|sysop)-test-guide`, `[Ww]orkstreams? [DE]\b`, `\([DE]\)`, `\bwhile D\b`, `\brelease gate\b`, `"[DE]":\{`.
- Tier two, over SKILL.md, the command, the playbook, `additive-diff.md` and both templates (not `golden-rule-evidence.md`, not `fan-out-pattern.md`, which use "test guide" and "guide" as plain words): `[Tt]est guides?`, `[Ss]ysop[- ](?:guides?|surface|facing|only)`, `\bA/D\b`, `and/or E`. The bare word "sysop" is not swept: it is an audience word in SKILL.md:41, `additive-diff.md` L14, L16 and L27 and in the report example at L18, and is not workstream E.
- Named exception (found in this merge, section 12): the one Step 5 sentence of `additive-diff.md` (P7) names `D_user_e2e_guides`, `E_sysop_e2e_guides` and `sysop_guide` on purpose, so both tiers skip lines of that file that contain `D_user_e2e_guides`; `test_manifest_template_has_only_a_b_c` still checks the template itself.
- Scope stays the skill folder and the command: `docs/user-guide/commands.md:471` and `src/superclaude/core/WORKER-CONTRACT.md` also say "release gate" (the latter for an unrelated gate), so a repo-wide sweep would give false hits.

**Traps (INV-018).**
- Verb audit: `test_worker_contract.py` scans every skill and command line (roots at L2814 to 2818) for `git add|commit|push|merge|stash|update-ref|worktree add|remove` and `gh pr|api` (regex at L2822 to 2825; `git merge-base` is excluded). The new text uses only `git check-ref-format`, `git tag`, `git ls-remote` and `git show`, and "merges it back" without `git` does not match. Never write "git commit" or "gh pr" in the new sentences.
- One-line WARN pin: `test_warn_line_still_ends_with_the_tag` (L73 to 75) needs exactly one line containing "then continue, anchored to the tag". Keep that phrase on SKILL:74 alone, and keep every `_line_starting` prefix unique (`**Anchor the scan to the tagged commit.**`, `**Output:** resolved tag`, `**Exit criteria:** tag anchored`, and the baseline line label).

**Routing row (P12).** After the HOW-WE-WORK edit, row 353 must still hold the six S13 phrases. Check: `uv run pytest tests/core/test_how_we_work_routing_table.py -k S13`.

**Run before commit:** `uv run pytest tests/skills/test_post_release_base_branch.py tests/skills/test_worker_contract.py tests/unit/test_cli_install.py tests/recommend tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/docs/test_release_procedure.py -q`, then `make sync-dev` and `make verify-sync`.

**Becomes untested:** hand-test coverage of the user surface moves to release-testing row H1; a surface its catalogue lacks needs a catalogue row, not a guide (release-testing design.md:233). The tag lookup and the ancestry WARN have text pins only, because they need a remote; section 8 covers them on the first real release.
<!-- Source: Variant 2 (base) section 5, rebuilt on plan items P9, P10, P12 and probe INV-018, INV-021; test names from Round 2 advocate 1 -->

## 7 Registration

Nothing new is registered: no new command, skill, agent, flag or script. What must stay in step:
- **Routing guide and its copy:** `src/superclaude/core/HOW-WE-WORK.md` rows 237 and 353 (cite rows by their text, not their numbers, because pieces 2 and 3 add rows), then `cp` to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. After the last rebase run `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (equal today per the plan). The skill and command have no plugin copy (CC section 2).
- **Fixture text:** `routing_refresh_cases.json` case S13, text only (section 3, row 12).
- **`make sync-dev` and `make verify-sync`:** `sync-dev` (Makefile:109) only copies and deletes nothing, so a developer's local `.claude/skills/sc-post-release-protocol/templates/` keeps the two old files and `verify-sync` (Makefile:166; the `diff -rq` at L178) calls that drift until they are removed by hand. This worktree has no such `.claude` copy (checked), and `.claude/` is never staged. Put "delete the two stale template files from a local `.claude` copy" in the PR body.
- **Installed copies and retire data:** existing installs keep two orphan templates, harmless because no text names them. `src/superclaude/cli/install_retired_data.py` is generated at release preparation from the previous tag (its header, L1 to 8); whether it lists single deleted files of a kept skill is UNVERIFIED.
- **Land order:** after pieces 2 and 3, or rebase and re-copy (Q5). The PR goes through `/sc:pr-submit --monitor 3` into the daily branch.
- **Piece 3's, not this spec's:** `docs/developer-guide/release-procedure.md` and `tests/docs/test_release_procedure.py`; piece 2's catalogue and its `file-tests`; the `/sc:release` registration list (release design.md:217).
<!-- Source: Base (original, modified) - V2 section 6; `cmp` step per plan item P12; Makefile lines re-read -->

## 8 First-release acceptance checks (for the PR body, not tests)

The branch-dependent steps have text pins only, so a reviewer checks these on the first tag released by piece 3:
1. Run from a clone with no local copy of the tag: Wave 0 finds it through the remote and does not say "not tagged".
2. With the remote unreachable and the tag not local: the run prints the second STOP message (origin could not be reached), not the "no tag found" one.
3. The ancestry line passes, or the finding lists the remote branches that contain the tag.
4. The run mode is additive and the report's diff starts at the baseline tag: v6.0.0 if v6.1.0 has no run and PR 1258's manifest still has a null tag.
5. The output folder has no `user/` or `sysop/` folder, `workstream_results` has only A, B, C, and the new manifest has no `D_` or `E_` key even though the baseline manifest does.
<!-- Source: Variant 3 (spec), plan item P13 (Round 2 advocate 3 section 2 for checks 1 and 2) -->

## 9 Deliberately left out

| Left out | Why | Trigger to add it |
|---|---|---|
| A new input or flag (`--merge-commit`, `--record`, `--guides`) | The tag is the only input (D5); a guides flag keeps two test sets alive | A real run shows the tag and the release result disagree; or the owner wants guides for a repo without release-testing (Q3) |
| Reading the release-testing record, the closed parent issue, the tag message or `merge_commit`; carrying a green install forward from the record (C-001) | IronClaude-only facts in a generic skill; `record.sh` is unbuilt (release design.md:306); AD:42 already allows an explicit carry-forward | A second repo adopts release-testing and `record.sh` exists |
| Shrinking C to one new-user scenario | D3 | Q4 answered "shrink" |
| A formal untagged mode with a commit anchor and a label rule (C-002) | New machinery; SKILL:91 anchors every read to a tag | Q1 answered "no" |
| Making a failed ancestry check a STOP, or asking before continuing (INV-024) | The scan is tag-anchored (D1); Q2 recommends WARN | Q2 answered "stop" or "ask first" |
| Renumbering workstreams, renaming manifest keys, bumping `schema_version` (C-007) | Nothing reads the field; old reports and manifests keep reading | Something starts to read `schema_version` |
| Moving the two guide templates to release-testing | Piece 2 says they are "not moved or used" (design.md:231) | Piece 2 changes its mind |
| Rewriting "test guide" and "guide" wording in `golden-rule-evidence.md` L7, L17, L26 and `fan-out-pattern.md` | Plain words, not workstream D | The words start to mean workstream D |
| Two retirement lines "D and E are retired" (C-008) | Beside live "five workstreams" lines they are a trap | The sweep passes and the owner wants a history note |
| A shape STOP on the tag such as `^v[0-9]+(\.[0-9]+)+$` (INV-006) | The skill is generic and some repos have no `v` prefix; an `archive/` tag typed by hand is the user's error | A non-release tag is passed in a real run |
| Leading-`v` tolerance and prefix listing, and `git fetch origin tag` in Wave 0 (C-003) | An extra lookup path, and a Wave 0 write before the plan gate | A clone cannot see tags through `ls-remote` |
| Same-tag tie-break by `generated_at` (INV-015) | Rare | Two manifests with one tag exist |
| A `_comment` edit for `previous_tag` (INV-011), a baseline from `tag_commit`, a report-header line `<tag> at <40 hex>` (C-006) | AD:52 already defines `previous_tag` as the baseline diffed against; PR 1258's manifest has no `tag_commit`; no piece asks for the sha and the tag peels to the merge commit | A reader misreads the field; a tagless manifest with a commit must count; a reviewer needs the sha |
| A "tagged tree" wording at SKILL:74 (C-005) | "tree" is stated at SKILL:59, :74, :91 (pinned) and :304; editing one contradicts the rest | The owner wants the check against the tagged tree; then all four and the pins move together |
| A line-neutral rule for SKILL.md edits (S-002) | The only cite of "line 74" is prose on piece 3's page, which it rewrites | A test pins a line number |
| A behaviour test of the tag lookup or the ancestry check | They need a remote; text pins plus section 8 are the cheap cover | A mock-remote fixture exists |
| Reading the identity file or the `remote` role | Piece 1 exempts post-release | The GitHub default moves off the daily branch |
| Editing `post_release_command_contract.yaml`; deleting `docs/testing/v5.0.0/user/` and `sysop/` | It names neither D nor E; those folders are history | The contract starts to name D or E |
<!-- Source: Base (original, modified) - V2 section 7, extended with plan item P16 and the "Changes NOT Being Made" table; triggers from Variant 1 section 7 and the plan -->

## 10 Open questions for the owner

Numbered 1 to 5 here and cited elsewhere as Q1 to Q5. Each has a recommendation and one line per answer. None blocks the design.

1. **Is every promotion into the release branch tagged from now on?** Recommendation: yes (piece 3's Q1, release design.md:272).
   - Yes: post-release STOPs on a version with no tag, and the old "confirm a pre-tag run" route stays deleted.
   - No: the clause comes back (three small edits at SKILL:71, :73, :303) and a follow-up adds a commit anchor and a label rule; without it, runs like PR 1258 stay improvised.
2. **When the ancestry check fails, should post-release continue with a warning, or ask first?** Recommendation: warn. The check proves the tag is in the daily branch, not that the run's own branch contains the tag; a run from a branch cut before the merge-back writes docs onto a daily branch that lacks the release (INV-024).
   - Warn: the run continues, the finding says "merge it back by pull request", and the docs PR is based on the default branch; no edit to a pinned line.
   - Ask first: one new line after the Anchor paragraph asks whether to continue, writes nothing before the answer, and also reports `git merge-base --is-ancestor <tag> HEAD`; the run waits for a person.
   - (Stop outright is the D1 reversal: edits at SKILL:74, :304 and one test.)
3. **Delete D and E for every repo that installs the skill, or keep them for repos without release-testing?** Recommendation: delete.
   - Delete: 16 files are touched and git history keeps the templates; a repo without release-testing loses guide generation.
   - Keep for those repos: a new flag or gate on the command, the templates and playbook sections stay, and a run can still write a second test set where release-testing exists.
4. **Keep workstream C unchanged although piece 2's U1 to U3 install the same tree?** Recommendation: keep.
   - Keep: one more install run on the tag, only when the install surface changed, and it proves the pushed tag works.
   - Shrink: one sentence in AD Step 4 plus a playbook edit; the tag itself is no longer proven.
5. **Land this PR after pieces 2 and 3?** Recommendation: yes.
   - Yes: no HOW-WE-WORK or CHANGELOG conflicts; the plugin copy is re-copied once.
   - No (land first): whichever lands second rebases and re-runs `cp` and `cmp`; the two pieces edit other rows of the same files.
<!-- Source: Variant 2 (base) section 8, replaced by the five questions of plan item P14 (Q2 from probe INV-024; Q3 from debate A-002) -->

## 11 What the invariant probe changed

All 26 findings of `invariant-probe.md`: 8 were ADDRESSED already (no new action), 18 were UNADDRESSED (10 MEDIUM, 8 LOW).

| INV | Action |
|---|---|
| INV-001 | Adopted into D4b (P2): STOP "tag exists only locally" when origin answered and lacks the tag |
| INV-002 | Adopted into D4b (P4): one new Wave 1 line after the Anchor paragraph |
| INV-003 | Adopted in part into D4a (P3): the STOP text no longer claims "nothing was written". Not adopted: opening `audit.log` only after the tag check (the plan does not take it); see section 12 |
| INV-004 | Adopted into D2 and section 3, row 3 (P7): the Step 5 sentence names the old keys and the guide fields |
| INV-005 | Adopted into D2 and section 3, row 14 (P7): earlier guide folders stay as history |
| INV-006 | Left out (section 9, P16): a shape STOP breaks repos whose tags have no `v` |
| INV-007 | Adopted into D4b (P2): `git check-ref-format` and `git tag --list --`; the `^{}` clause is dropped |
| INV-008 | Adopted into D4a (P3) and section 5 (P15): the STOP text names the leading `v`; piece 3's `next` line must print it |
| INV-009 | ADDRESSED: two distinct STOP messages (D4b); no new action |
| INV-010 | Adopted into D4c (P5): tags compared as version numbers |
| INV-011 | Left out (section 9, P16): AD:52 already defines `previous_tag` as the baseline diffed against |
| INV-012, INV-013 | ADDRESSED: "strictly below" handles a re-run, and a tagless manifest means ground-up (D4c); no new action |
| INV-014 | Adopted into D4c (P5): none below `<version>` means ground-up |
| INV-015 | Left out (section 9, P16); trigger: two manifests with one tag |
| INV-016 | Adopted into D4c and section 3, row 3 (P6): CHANGELOG read from the file at the tag, headings without `v` |
| INV-017 | Adopted into D4c (P5): SKILL:76 says the manifests are searched as in Wave 1 |
| INV-018 | Adopted into section 6 (P9): keep the WARN phrase on one line; the new text carries no audited verb |
| INV-019 | Adopted into section 6 and section 3, row 10 (P12): row 353 keeps the six S13 phrases; check with `-k S13` |
| INV-020 | Adopted into section 7 (P12): cite rows by text, run `cmp` last |
| INV-021 | Adopted into section 6 (P10): two-tier sweep; it also forced four extra line edits in two files (section 12) |
| INV-022 | ADDRESSED; adopted into section 7: the PR body says to delete the two stale files from a local `.claude` copy |
| INV-023 | ADDRESSED: PR 1258 order does not matter (tag null, so the baseline rule skips it); no action |
| INV-024 | Owner question Q2 (P14); the "ask first" fix is in the NOT-being-made table and section 9 |
| INV-025, INV-026 | ADDRESSED: INV-025 is recorded as the D1 precondition and in section 12; INV-026 says the four brief items are answered, and its residual (C repeats U1 to U3) is the accepted cost in D3 |
<!-- Source: Base (original, modified) - new section per the merge request; contents from invariant-probe.md and plan items P2 to P16 -->

## 12 Not checked (UNVERIFIED)

Kept from the base:
- Whether the substring fallback at SKILL:71 ever fired in a real run (no run log read).
- That the GitHub default branch stays the daily branch. Piece 1 says the default is not a role; if it moved to the release branch, the ancestry check would pass without proving the merge-back (D1 precondition).
- That `make sync-dev` and `make verify-sync` are clean after the deletion: nothing was edited or run, this is a proposal.
- Whether a test beyond those named compares HOW-WE-WORK row words: the S13 test (L606 to 617) was read and the probe checked the six phrases; the rest of `tests/core/test_how_we_work_routing_table.py` was only grepped.
- That the v5.0.0 manifest carries the D and E keys (only the v6.0.0 keys were read with `jq`).
- How piece 3's PR A will word Step 6 of the release page (text not written yet).
- Whether the retire data lists single deleted files of a kept skill (section 7).

Added by this merge:
- The in-flight PR 1258 values (version label `master-51f0c9a1`, null `tag` and `tag_commit`, `previous_tag` v6.1.0, baseline v6.0.0) were read-only from its branch by the lead; not re-fetched here.
- The five new tests and the sweep regex have not been run; `uv run pytest` was not run for any test in this spec.
- Whether `git check-ref-format refs/tags/<version>` accepts every tag a generic repo uses (the probe ran it on IronClaude-style tags and a few bad cases only).
- Line counts after the edits (354 to about 350 and the other sizes) are estimates.
- Two plan conflicts found by the merge, both settled by the lead after review: (1) the plan's tier-two pattern `[Ss]ysop` also hit `additive-diff.md` L14, L16 and L27, `SKILL.md:41` and the report example at L18, where "sysop" is an audience word and not workstream E. The merge draft renamed it to "operator" in three places; the lead removed those edits as scope creep and narrowed the token to `[Ss]ysop[- ](?:guides?|surface|facing|only)` (section 6). (2) P7 requires the Step 5 sentence to name the old keys and fields, and the sweep would flag that very sentence; section 6 keeps one named exception for that line.
- The three sibling designs are still being edited: the release-testing design moved by about three lines between the lead's first read and this merge (row H1 is at line 145 and its section 10 starts at line 226 now). Cite them by section and row text in the design, not by line number alone.
- A Wave 0 STOP may leave an aborted line in `<output-dir>/audit.log`, because the log opens in Wave 0 (SKILL:81, :231, :234); the open order is not changed by any plan item (INV-003).
- That `src/superclaude/core/WORKER-CONTRACT.md` uses "release gate" for an unrelated gate (the hit count was read, the meaning is advocate 2's).
<!-- Source: Base (original) - V2 section 9, with the three additions requested by the merge brief and the two merge findings above -->
