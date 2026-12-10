# Round 1, advocate 3 (qa lens: test surface, edge cases, regression risk, acceptance criteria)

Roles: daily, staging, release. Status: STUB, sections appended as verified.
Short names: SK = `src/superclaude/skills/sc-post-release-protocol/SKILL.md`; AD = `refs/additive-diff.md`; V1/V2/V3 = the three variants; CC = enrichment/codebase-context.md.
Re-run in this worktree before writing: `grep -n fetch SKILL.md` (one hit, line 91); `sed -n` of SK 71-76, 91, 95-99, 303; the draft T4 regex run with `grep -P`; `grep -rn` of tests for the guide template names, the manifest template and the "human test guides" wording.

## Position summary
V3 is the best base because each addition closes a failure I could point at in the files (tag not fetched before it is listed, no anchor for an untagged run, half-removed guides, header and contract drifting), and it turns "done" into mechanical checks. It is not ready as written: its T4 regex over-matches, its untagged manifest breaks its own baseline rule, and it misses the CHANGELOG range at AD:14.

## Steelman
**V1 (architect).** Strongest case: the change must not break the pages that cite it. V1 keeps SK lines 41, 74 and 91 steady for piece 3's cites, fixes the one wording that goes wrong under the new model (SK:74 compares the working tree, which is now a branch cut from daily, with the tag, so a daily that moved on gives a false finding), edits AD:14 so a skipped tag's CHANGELOG section is not lost, and gets the "newest first" line right (SK:95, not 96). Its carry-forward rule reuses `carried-forward` and `carried_forward_from`, so it adds no new field. V1 is also the only one that says plainly its S8 is idle until the record script exists.

**V2 (refactorer).** Strongest case: the brief says smallest set, and V2 is the smallest that is still correct: -10 lines in SK, no new input, no schema bump, field name `previous_tag` kept, C untouched, and a hard STOP for an untagged version so nothing needs a new label rule. It correctly shows that `git tag --list <version>` is already exact (only the prose at SK:71 is wrong) and that no code reads the manifest (only `tests/unit/test_cli_install.py:220` names the template). Its landing-order and `sync-dev` orphan notes are useful.

## Strengths claimed (V3)
1. **Fetch before list.** SK has one `git fetch` (line 91), after the tag is resolved at line 71. A tag made by the release session is not in a fresh clone, so the run STOPs or the user "confirms a pre-tag run" for a tagged release. V3 alone fixes it (D4b). Edit: 1 line.
2. **Completeness check.** The D and E text is spread over 15 SK lines and 8 other files. Only V3's T4 (a grep over the folder) fails if one is missed. V2 leaves `golden-rule-evidence.md:7` and `:26`, which still describe "the test guide's expected result" for a guide the skill no longer writes.
3. **Acceptance criteria.** Six mechanical checks for the first real release (clone without the tag, header sha equals `git rev-parse <tag>^{commit}`, no `user/` or `sysop/` folder, no `D_` or `E_` key in the new manifest). V1 and V2 give none, so "done" rests on text pins only.
4. **Pin traps found.** One-line rule: `test_post_release_base_branch.py:73-74` unpacks `(line,)`, so a second line holding "then continue, anchored to the tag" fails it. Verb audit: `WRITE_VERB_RE` (`test_worker_contract.py:2822-2825`) matches `git add|commit|push|merge|stash|update-ref|worktree add|remove` and `gh pr|api`; V3's new text uses `git fetch`, `git tag --list`, `git rev-parse` only. V1 also names the verb audit; only V3 names the one-line trap.
5. **Untagged run has an anchor.** Brief item 3 says six of seven recent promotions had no tag and asks for a decision. PR 1258 improvised the label `master-51f0c9a1` (CC line 47). V3 names the commit, the label and `tag: none` in 2 clauses and one test.
6. **Manifest parse test (T5).** Hand-deleting 12 lines with trailing commas can leave invalid JSON; no code reads the file, so nothing else would notice.

## Weaknesses identified in the others
1. V1 S8 adds untested logic (tree equality, record link) with no test, depends on a script that does not exist (V1 section 9), and needs piece 3 to add an IronClaude-only line. No present need, so it fails the smallest-set rule.
2. V1 accepts the argument with or without `v` and lists prefix matches: a second lookup path nobody asked for (REL asks for exact) and no test.
3. V1 bumps `schema_version` to 2, but nothing reads the field (grep), and the same "drop old D and E keys" sentence is needed either way; the bump adds a second format to read.
4. V1 S2 keeps two "D and E retired" lines in SK, so any grep guard needs an exception and the "five workstreams" family of text is not fully gone.
5. V2 deletes the pre-tag route while piece 3's Q1 (every promotion tagged) is still open and the brief says most recent promotions were untagged. If Q1 flips, V2 needs a rework.
6. V1 and V2 have no test that the RESULT key list (SK:272) and the return-contract row (SK:294) both lose D and E, and no manifest parse test. V2 argues "no code reads it", which is the reason a parse test is needed.
7. V1 and V2 do not see that the tag is listed before it is fetched (A-003).

## Concessions
1. **T4 is broken as written.** `(?i)` plus `\bA.E\b` matches the word "are": `grep -P -i` gives 25 hits of "are" in SK, refs and the command. Case-sensitive it gives the 4 intended hits (three "A" to "E" with an en dash, one with an arrow). Fix: keep `(?i)` off that alternative and write it with an explicit character class (hyphen, en dash, arrow) between A and E.
2. **V3 contradicts itself on untagged runs.** `tag: none` in the manifest means D4c ("the tag recorded in the newest prior manifest") finds no tag. Needs one clause: skip manifests with no tag, plus a test.
3. **SK:96 is wrong.** "newest first" is at line 95; V3's edit list cites 76, 96, 99 and should say 76, 95, 99.
4. **AD:14 missed.** The CHANGELOG range reads only the `<version>` section, so a skipped tag's intent is lost. V1 and V2 are right to edit it.
5. **Network read in Wave 0.** D3 rejects a new network read before the plan gate, yet D4b adds one. Mitigation: SK:91 already fetches before the plan gate, so this moves a fetch earlier and adds none; `git fetch origin tag` is unrun.
6. **C-006 is optional.** The header sha is an aid no piece asks for; it can be dropped.
7. V3 adds the most test code (T1 to T6, about +45 lines).

## Shared assumptions
| Id | Verdict | Reason |
|---|---|---|
| A-001 | QUALIFY | True today, but the ancestry check (SK:91) and the docs PR base (SK:348) both follow the live default. If it ever moved to the release branch the check passes without proving the merge-back. No identity read is needed (piece 1 exempts this skill); the Output line (SK:103) already records the default branch and its source, so a reviewer can see it. Acceptance check 3 should read that line. |
| A-002 | QUALIFY | Accept for this repo: release-testing H1 replaces the guides, v6.0.0 skipped them (decision 6.6), a PR 1258 guide failed review on a safety finding. But the skill is generic, so a repo without release-testing loses the capability; say so in the open questions, with `git revert` as the way back. A gate flag is ruled out by the brief. |
| A-003 | REJECT | It is false in the current text. `grep -n fetch SKILL.md` has one hit (line 91, in the paragraph that starts "once the tag is resolved"), while the tag is listed at line 71. A tag made in another session is invisible to Wave 0. |
| A-004 | QUALIFY | Mostly checked: a grep of `.py` finds the manifest template named only in `test_cli_install.py:220` (the install list), the two guide templates only at `:222-223`, and the "human test guides" wording in tests only in `routing_refresh_cases.json`. "Manifest still parses" is guaranteed only by T5. Whether some test compares routing-row text with the fixture text is still unverified; run the named routing tests after the edit. |

## Per-point verdicts
| Point | Preferred | Conf. | One-line reason |
|---|---|---|---|
| S-001 | V3 (per file with line sets and a test column) | 55 | A reviewer can tick files and pins in one pass; a cosmetic difference. |
| S-002 | V3 (cite the WARN bullet by phrase) | 70 | Tests pin text not line numbers; only SK:74 moves (to 72) and piece 3 is rewriting that cite anyway. V1's rule keeps retirement text alive. |
| C-001 | V2 or V3 (zero edit to C) | 80 | S8 has no present need (record script unbuilt), no test, and needs an IronClaude-only line. `carried-forward` already covers the overlap (AD:42). |
| C-002 | V3 (name the commit, label, `tag: none`) | 60 | Brief item 3 says decide; Q1 is open. Add one clause so D4c skips manifests with no tag. If the owner answers Q1 yes, V2's deletion is smaller and I switch. |
| C-003 | V3 (fetch first, exact, list on no match) | 85 | The single fetch is at SK:91, after the lookup at :71. Drop V1's leading-v and prefix logic. |
| C-004 | V2 for the edit set (SK:76, :95, AD:14), V3 for leaving AD:13 | 65 | AD:14 must change or a skipped tag's CHANGELOG is lost; AD:13 stays true once SK:76 defines `<prev_tag>` as the baseline. Use line 95, not 96. |
| C-005 | V1 (tagged tree wording at SK:74) | 70 | Post-release now runs on a branch cut from daily, so a working-tree comparison can give a false finding. One phrase; the test finds the line by its suffix. Daily moving ahead of the tag is assumed, not run. |
| C-006 | V1 or V2 (no header sha) | 55 | No piece asks for it; one template line, droppable. |
| C-007 | V2 or V3 (no bump) | 75 | Nothing reads the field; the read-and-drop sentence does the job. |
| C-008 | V2 or V3 (delete outright) | 85 | A single absolute grep (T4 fixed) guards it; retirement lines force an exception. |
| C-009 | V3's set after fixing T4, plus V1's "no release gate wording" check | 65 | T4 and T5 guard silent defects; T1 to T3 and T6 are cheap text pins. Add a test for the no-tag manifest case. |
| C-010 | V3 (cite by phrase, drop guides text) | 70 | V1's extra ask (repo-specific record line) exists only for C-001, which is dropped. |
