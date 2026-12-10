# Independent review of the re-check edits (post-release-update design)

Reviewer: independent (did not write the work). Scope: changed lines of design.md and summary.md per review/recheck-changes.diff.

## Verdict

**PASS.** Blocking findings: 0. Medium: 1. Notes: 8.

No finding changes a named decision, recommendation, required behaviour, acceptance check or quoted fact the design rests on. Every statement about pieces 1 to 3 was checked against the pushed commits (piece 1 bf12b1481, piece 2 ae79e8ca6, piece 3 2841e9ea2, which are also the current tips of the three worktrees) and held. The one real defect of substance is the claim that the routing guide has no text conflict (finding M1).

## Findings

| # | Grade | Where | Evidence | Consequence |
|---|---|---|---|---|
| M1 | Medium | design.md section 7 row 7 ("no text conflict, except ... changelog") and section 7.1 row for `HOW-WE-WORK.md` ("different rows") | Piece 2 section 12 item 2: "one job row after the post-release row (line 237)". E20 edits that same line 237 (`Tagged-release follow-through`). A scratch test in /tmp with `git merge-file` (base, one side edits line N, other side inserts a row right after line N) exits 1 with a conflict block. Line 237 and its neighbours confirmed in `src/superclaude/core/HOW-WE-WORK.md:237-238`. | The later pull request meets a real text conflict in the routing guide, not only in `CHANGELOG.md`, and a second one in the plugin copy until `cp` is re-run. The handling the design already gives (rebase, `cp`, `cmp`, keep the six S13 phrases) still works, so no decision changes. Fix: say the post-release job row is an adjacent-line conflict with piece 2's new row. |
| N1 | Note | design.md section 4.4 item 2, and heading "no exceptions" | Says "this repo's `CLAUDE.md` names `/sc:pr-submit --monitor 3` as the only way". `CLAUDE.md:58` calls it "the mandatory way" and `CLAUDE.md:64` gives "Fallback only, when `/sc:pr-submit` cannot run: gh pr create --repo IronbellyOrg/IronClaude ...". | Wording only: the decision (skill stays generic) and acceptance item 6 hold. Item 6 should say a fallback form that names `--repo` is the only other acceptable form, so a reviewer does not fail it. |
| N2 | Note | design.md section 4.4 item 2, "L348 ... is pinned by tests and stays" | `tests/skills/test_post_release_base_branch.py:78-81` pins only the two phrases "offline fallback" and "ask the user", and `rg` shows both occur only on SKILL L348. `tests/skills/test_worker_contract.py:3394-3409` keys rows on L91 and L349, not L348. No test reads `--base <default-branch>` or the `origin` target. | True in a narrow sense (two words) and section 2.6 says so correctly ("two words of L348"). The real reason for not naming pr-submit is L353 and the generic skill, which the same paragraph also gives. Reword to "two phrases of L348 are pinned". |
| N3 | Note | design.md section 7.1 row 1: "the 9 skill files: SKILL, three refs, manifest and report templates, the two guide templates" | The folder holds 9 files: SKILL.md, four refs (`additive-diff`, `fan-out-pattern`, `golden-rule-evidence`, `workstream-playbook`), manifest, report, two guide templates (checked with `find`). The list names 8. `fan-out-pattern.md` is not edited (section 2.6), so "all of E1 to E17 and E19" does not touch all 9. | Count wording only; the conflict analysis for that row ("none, this design is the only editor") is unaffected. |
| N4 | Note | design.md section 7.1 row for `tests/skills/test_worker_contract.py`: piece 2 "adds its command to `NEVER_AS_WORKER` and its audit rows" | Piece 2 section 12 item 4 names `NEVER_AS_WORKER` only. The write-verb audit rows are named only in piece 3 section 14 ("Write-verb audit ... Expect 12 to 28 rows for PR B"). `rg "audit" ` over piece 2 shows no such item. | An inference about piece 2 stated as its text. Harmless: rows are keyed on line text, so extra rows beside L91 and L349 break nothing. |
| N5 | Note | design.md front matter `rechecked:` line | It lists "11.1" among the changed sections. The design has no section 11.1 (section 11 is "Independent review", untouched by the diff), and the changed section 6 (row Q5) is not listed. | Index line only. Fix the list, or add the 11.1 section if it is meant to hold this review. |
| N6 | Note | design.md section 7 row 2: "for `main`, `master`, `integration`, `staging`" | The style rule allows real branch names only where today values are stated. Here the four names quote piece 1's T1 scan set (piece 1 section 7, T1), not a today value. `main` is not a development or release branch of this repo. | Form only. Say "the four names of its list" or mark them as piece 1's scanned set. |
| N7 | Note | design.md section 7 row 14 | (a) "checks only that names exist and have a heading": piece 2 D5.5 also asserts one `covers` cell per name, that each `steps` file exists and that each `paths` glob matches. (b) "stops at E2 before `audit.log` opens (SKILL L81)": L81 only lists `audit.log` as a Wave 0 output; the lifecycle text is SKILL L231 ("once `<output-dir>` is resolved in Wave 0") and L234 (an aborted run appends a final aborted line). Section 9 says the open order is unchanged, so the order is not proven. | The row already says E2's text does not promise (b), and the no-argument call it recommends (stop at L72, before the output folder at L75) is sound. Neither point changes the conclusion that the coverage test stays green. |
| N8 | Note | design.md section 4.2, last check | Rule says "A hit is allowed only when its line says the guides are gone", then allows "piece 3's page while its Step 6 still says it", and Step 6 (`release-procedure.md:201`) says the opposite. | The carve-out is explicit, so the check works, but the first sentence reads as contradicted by the second. Reword: "allowed hits are: ...". |

## Checked

Method: the diff was read first, then each touched section as it stands. The three piece designs were extracted from the pushed commits with `git show` into /tmp (read only). No design file was edited, nothing was staged or committed, no GitHub write was made. The only network calls were two read-only `git ls-remote` queries on `origin`.

**Statements about piece 1 (bf12b1481), all held.**
- Three keys (development, staging, release), `origin` typed (section 3 "Roles", section 10 item 10).
- HANDOFF block is section 4, owner's wording of 10 Dec; item 3 reads "post-release (reads nothing)".
- Slice 4 (section 13) sets up staging completely; parity script ends `PARITY_OK items=21` (R6); proof pull request opened with `/sc:pr-submit --monitor 3`.
- T1 scans `src/superclaude/` (and `scripts/`) for the explicit forms `origin/<n>`, `refs/heads/<n>`, `--base <n>`, `<n> branch`, `branch <n>`. I ran those forms with `rg` over the skill folder and the command: no hit, as row 2 says. A word-level `rg -w` for main, master, integration, staging, trunk finds only the word "staging" in the report template L94 ("staging conventions"), which is not a branch form.

**Statements about piece 2 (ae79e8ca6), all held.**
- Grading is Blocking, Medium, Note, binary PASS or FAIL, no weights or pass mark (section 6 intro and D6.2).
- Group G06 is "PR, git, worktrees, closeout, post-release"; step files live under `docs/testing/release/` (D5.7); floor for a command is the usage smoke quoted in row 14 (D5.4); coverage test D5.5.
- Section 10 has six items, 8 files named in item 3, row 237 named; unchanged in substance.
- Section 12: item 2 (routing row after the post-release row), item 4 (`NEVER_AS_WORKER`), item 6 (CHANGELOG, commands.md), item 10 (CLAUDE.md paragraph); section 19 `--frozen-head`, PS-1, D19.4. `reuse:` lines into `docs/testing/v5.0.0/user/` in D5.7. Prerequisites P1 to P3 match row 13.
- Commit ae79e8ca6 changes only `design.md`, 2 insertions and 1 deletion, about the temporary checkouts; matches section 7's description.

**Statements about piece 3 (2841e9ea2), all held.**
- 5 subcommands `state`, `open`, `before`, `merge`, `tag` (section 3); both pull requests opened with `/sc:pr-submit --monitor 3 --frozen-head` (sections 2 and 3); owner hand merge is the normal path (section 8).
- Report step prints `next: /sc:post-release vX.Y.Z` (section 2, row 6).
- Section 14 page edits list Steps 2 to 5 and lines 79, 85, 176, 184; "Step 6" appears nowhere in the piece; section 18 handoff block matches row 8.

**Statements about this repo (current tree, HEAD 50772bb82), all held except the notes above.**
- SKILL L72, L74, L81, L91, L324, L347, L348, L349, L351, L353, L354 read; report template L94 and heading "Suggested next step" (L92) read; the quotation "never carry one project's rules into another's output" is exact.
- `release-procedure.md` Step 6 is lines 186 to 203, says "human-run test guides" and cites "SKILL.md line 74".
- `tests/unit/test_cli_install.py` `_assert_present` (line 457) is a presence check only; the three tests that use it (lines 846 to 864) fail only on a missing listed file.
- `NEVER_AS_WORKER` at `tests/skills/test_worker_contract.py:978`; `_OTHER_COMMANDS` at `tests/core/test_how_we_work_routing_table.py:27`; `_POST_REFRESH_ADDITIONS` at `tests/recommend/test_routing_refresh.py:37`; S13 test at lines 606 to 617.
- `docs/testing/v5.0.0/user/`, `sysop/` and the v6.0.0 folder exist. `.github/branch-roles.conf`, `scripts/release.sh`, `scripts/record.sh`, `docs/testing/release/` and `--frozen-head` do not exist yet, as section 10 says.
- `cmp` of the routing guide against its plugin copy: equal. The plugin has no post-release command or skill (only the HOW-WE-WORK copy mentions it).
- Section 8 row 8 probe: `git ls-remote --tags origin refs/tags/v6.0.0 refs/tags/v6.1.0` prints exactly one line per tag, no peeled line, both tags are annotated (`git cat-file -t` prints `tag`).
- CLAUDE.md paragraph on internal temporary checkouts exists ("The four cases are", names the read-only release-tag checkout of post-release).

**Logical claims.**
- `--frozen-head` not needed: sound. Piece 2 D19.2 says it clamps pr-submit to ordinal 1 (no edit, commit, push or reply), which would stop the fix commits that this design wants on a head branch that holds only this work. The promotion, release and merge-back heads are the protected-head cases. Q5 correctly separates the shared-file ordering from PS-1.
- Skill need not name `/sc:pr-submit`: sound (generic installed skill, L353; the report template L94 is a placeholder, not a command). See N1 and N2 for the two imprecise supports.
- Section 7.1 table: complete for the 16 files. All 16 appear (row 1 covers 9 of them: 8 files of the skill folder, two of them the deletions, plus the command; rows 2 to 8 cover the other 7). None is under `docs/testing/release/`. Pieces 2 and 3 do not edit the skill folder, the command, the fixture JSON or `test_cli_install.py`. Shared files are the routing guide and plugin copy, `commands.md` and `CHANGELOG.md`, all listed. The one wrong cell is the "no conflict" claim in M1.
- Section 4.2 last `rg` check: run on the current tree. Every hit is in a planned file (SKILL, CMD, playbook, report and guide templates, both routing guides, `commands.md`, the S13 fixture, `release-procedure.md`), so after the edits it prints only the E24 entry and the page, as stated. A wider `rg` over the repo root, `.dev` excluded, finds nothing else. The wording is sound apart from N8.
- Whether a guard stops a bare `gh pr create`: `launch-level-guard.sh` does, but only for sessions a claim script launched, and it cannot see text written into a report. The design's "nothing mechanical stops a model from writing that command in a generic report" holds.

**Style rules, changed lines only (75 added lines scanned).** No em dash, no en dash, no arrow character, no `->` or `=>`. No use of "daily" as a role. The word "remote" appears only as git remote or "remote branches". Branch names: only N6.

**Not checked.** Whether piece 2's step entry for post-release or piece 3's Step 6 edit will match this design (unwritten, as section 10 says). I did not run the test suite: nothing is built.
