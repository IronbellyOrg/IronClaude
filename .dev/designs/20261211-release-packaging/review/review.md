# Independent review: release-packaging design (11 Dec 2026)

Reviewed: design.md (309 lines), summary.md (98), issue-body.md (82), research/registration-facts.md (82). Read-only; nothing posted or committed. Paths below are relative to the IronClaude worktree `release-packaging` unless they start with `RL:` (release design), `RT:` (release-testing design) or `PR4:` (post-release design), which are the closed designs under `/home/coder/workspaces/worktrees/IronClaude/`.

## Verdict

FAIL. 1 BLOCKING, 6 MEDIUM, 5 NOTE.

The form decision (own command and skill, not a mode), the counts, the registration list and the edits to the closed designs and issues hold up against the sources. One decision (who owns the typed prep lines, and the landing order that goes with it) rests on page lines that do not exist and that no listed edit creates.

## What I checked

Each item gives the source and the result. OK means the design's statement matches the source.

1. Owner's brief 05 and shared context: every deliverable they name exists (form decision, whole-release list, phase table, edits to four designs and three issues, reuse, cuts, summary with assumed answers and flips). OK.
2. RL section 3 (`RL: design.md` line 64): `release.sh` "never writes a file in the checkout". OK.
3. RL section 14 (`RL: design.md` line 216): at most 3 files in the skill folder, SKILL.md at most 127 lines, "the skill and command name no write verb". Caps 115 and 95: RL lines 19 and 20. OK.
4. RL cut 13 (line 262), Q8 (line 287), `PREP` row (line 109), 10-hour approval wait (line 70), "one source" (line 337), Q11 (line 290). All exist as cited. OK.
5. RT D3.2 line 4 (`RT: design.md` lines 71 to 73): three version places agree, `[Unreleased]` empty, tag not listed. The words "release-prep is not merged on `X`" are at line 79, as edit 1 says. OK.
6. RT HANDOFF item 5 quote (`RT: design.md` line 336) and RT section 12 items 2, 4, 6 (lines 364, 366, 368). OK.
7. PR4 section 7 row 7 "Same files as E20, E21, E23 and E24" (`PR4: design.md` line 218), row 13 (line 224), section 7.1 table (lines 237 to 247). OK.
8. `src/superclaude/core/WORKER-CONTRACT.md` line 24 (never-as-worker list, no `release-prep`). `tests/skills/test_worker_contract.py` lines 89 to 90 (pinned sentence) and 979 to 991 (tuple of 11). OK.
9. `tests/core/test_how_we_work_routing_table.py` lines 27 to 38 (`_OTHER_COMMANDS`, 10 names). `tests/recommend/test_routing_refresh.py` line 37 and the test at 631 to 662. `tests/commands/test_routing_plugin_parity.py` line 38 (byte copy). `cmp` of the two HOW-WE-WORK files: identical. Other-commands table lines 288 to 309, closeout row 297. OK.
10. Developer guide line 991 (mirror list); `docs/user-guide/commands.md` lines 11, 107, 391; `flags.md` line 250; `CHANGELOG.md` line 136 (new-command style), 146 (`## [6.1.0]`), 150 (`### Breaking:`). 39 files in `src/superclaude/commands` = 38 commands plus README. OK.
11. `scripts/staging_parity.py` lines 6 and 13 to 14 ("types no branch name", `PARITY_OK items=<n>`). `commands/worktrees.md` STOP rules sentence. `sc-closeout-protocol/SKILL.md` 125 lines, `commands/closeout.md` 98, `sc-sweep-protocol` 66. OK.
12. `uv run --no-project python` is 3.10.20 and `import tomllib` fails; `pyproject.toml` lines 16 and 177; `SOURCE_TAGS` at `src/superclaude/cli/install_retired_data.py` line 11 holds v6.1.0; `.github/branch-roles.conf` on origin/integration has three roles. OK.
13. `git ls-remote --tags origin` lists `archive/pr-682-...`, `archive/pr-684-...`, `v3.9` and six peeled lines. OK.
14. Issues read with `gh issue view` (read-only): the 1269 Out of Scope bullet is quoted exactly; the 1267 bullet ends "on the tag" and the design drops that (N-2); 1268 and 1276 are open; a search for an open issue about release prep found none. OK.
15. Notes-leg tokens: shipped `docs/releases/v5.0.0.md`, `v6.0.0.md`, `v6.1.0.md` hold 0 of `X.Y.Z`, `YYYY-MM-DD`, bracketed capitals; the template holds 9, 10, 5. Matches MR. OK.
16. Counts and tokens. Section 4 lists 13 tokens (no_role, origin, bad_version, not_above, tag_exists, tag_list_failed, open_prep_pr, gh_failed, not_merged_back, release_pending, dirty, not_from_development, no_entries) and 8 legs (version_format, version_files, unreleased_empty, section_ok, entries_kept, tag_absent, source_tags, notes); design, summary and issue-body all say 13 and 8. Slash lines 2 + 2 + 3 + 1 = 8 (9 with the proposal run), other acts 8, walk-through 14 steps in design and summary. Files 6 new + 10 edited = 16 in design sections 0, 8, 11, summary section 8 and issue-body. 15 assumed answers in design and summary, same order and flips. `check` before commit in design line 67, summary item 3 and issue-body. `--pr` is used everywhere; `--merged` appears only in the cut list. All consistent.
17. No em or en dash in the three deliverables (grep count 0). Issue-body has the 11 headings of `issue-feature-simple.md` and the closing marker. OK.
18. Page `docs/developer-guide/release-procedure.md` lines 40 to 104: Step 2 has 9 items and items 7 to 9 (lines 75 to 102) open and merge the release PR (INV-008 claim true). The page has no `git add`, no `git commit`, no `release_prep` line. This drives B-1.
19. `sc-coordinator-protocol/SKILL.md` line 3: allowed-tools `Read, Write, Edit, Bash`; `refs/pull-request.md` is a placeholder. Drives M-6.
20. PR 657 files (`gh pr view 657 --json files`): CHANGELOG, CLAUDE.md, upgrading.md, v6.1.0.md, pyproject, `__init__`, a golden json. The design cuts the drift scan on MR evidence; nothing pins those files. OK.

## Blocking findings

**B-1. The typed prep lines have no author the skill can run before the page is rewritten, and the landing order hides a circle. Test: Decision (the stated reason for assumed answers A-3 and A-14 is unsupported).**

- Affected action: walk-through step 3 and Wave 2 ("stages the five paths with `git add` and commits with the page's commit line", design lines 67 and 107), and the landing order of A-14 (summary item 14).
- Evidence: design lines 61, 67, 107 and A-3 (line 279) say the release page is the single author and the skill "does not copy the lines". The page today has no `git add` line and no commit line (`grep -n "git commit\|git add\|release_prep" docs/developer-guide/release-procedure.md` shows only the two `prepare X.Y.Z` title lines, 67 and 70), and `tests/docs/test_release_procedure.py` has no such row. RL edit 3 (design line 201) adds only the opening sentence, the "Prep stops here" sentence and a test row for "each fenced prep line"; it adds no `git add` or commit line and does not say which "two `release_prep.py` lines" it means. So nobody writes the lines the skill points at. Meanwhile section 8 item 8 (line 167) and section 7 (line 135) put `git add`, `git commit` and the five paths into SKILL.md itself, so SKILL.md is a second author, which A-3 says to avoid. A-14 puts the prep PR (PR D) before the page PR (PR A) "because the page names `/sc:release-prep`" (lines 202, 290), but the reverse need (the skill needs the page lines and the stop sentence from PR A) is not stated, and RL Q11 (`RL: design.md` line 290) makes PR A wait for `--frozen-head` (issue 1276). The "buildable now" claim (section 1 table, row 3) is therefore unsupported.
- Consequence: after PR D lands and before PR A, `/sc:release-prep` tells the model to run page lines and stop at a sentence that are not on the page. The model fills the gap itself, or runs on into items 7 to 9 (open and merge the release PR, the INV-008 danger). The "single source" statement in the design, summary (assumed answer 3) and issue-body is false in part.
- Smallest fix: pick one author and say so. Either (a) SKILL.md owns the `git add` of the five paths and the commit message, and the page keeps a by-hand copy with a test that both agree (change A-3 and its flip row), or (b) add the two lines and the `check` lines to RL edit 3 and to the page-test rows, and say PR D must carry a minimal page edit (the stop sentence and these lines) or land after PR A. Add one stop to the skill: if the "Prep stops here" sentence is not on the page, STOP with a code and run nothing past item 6 of today's Step 2.

## Medium findings

- **M-1. Wave 4 has no path for a failed check after the merge.** `check X.Y.Z --pr <n>` can fail (review fixes pushed after the early check, or development moved; design lines 91 and 298). The Error table (line 148) covers `CHECK_FAILED` only "after two repairs" in Wave 2, and a merged PR cannot be repaired by editing. Walk-through step 5 shows only the pass. Add one row: print the line, no repair, open a fresh prep branch and run the same command.
- **M-2. The word `REVIEW` is not in the return contract.** Lines 68, 78 and 149 say the result is `REVIEW` naming the PR, but the return contract (line 137) allows only the script's last line unchanged or `RELEASE_PREP STOPPED code=...`, and `REVIEW` is not among the script's words (line 97). After Wave 3 the last script line is `CHECKED_OK`, which names no PR. Say the skill runs `propose` once more and prints `PREP_PR_OPEN pr=<n>`, and give that word its `next:` text.
- **M-3. No guard that the session is off the development branch.** Wave 0 and `not_from_development` (HEAD lacks the tip) pass on the development branch itself, so a run in the main checkout would `git add` and commit there. pr-submit refuses to push a default or protected branch (`sc-pr-submit-protocol/SKILL.md` line 343), so nothing leaves the machine, but it breaks "feature branches only". Add a Wave 0 stop when the current branch is a role branch.
- **M-4. Walk-through step 1 uses the wrong issue number.** `<N>` is "the number of the new prep issue" (line 105), which is the one-time feature issue for building the command (section 10, issue-body). Prep for 6.2.0 needs its own issue under the repo naming rule. Say `<N>` is the issue for this release's prep.
- **M-5. The flip text of A-1 overstates the saving.** "saves 6 new files and about 10 shared-file edits" (line 277, summary item 1). A mode still needs the script and its tests, so at most 4 new files go, fewer if refs files appear. Correct the number.
- **M-6. Wrong precedent for the Skill tool.** Design lines 135, 235 and 308 say the skill runs pr-submit "as `sc-coordinator-protocol` does". That skill has no `Skill` tool and its pull-request wave is a placeholder. The mechanism has real precedents (`sc-brainstorm-protocol`, `sc-auggie-review-protocol`, both with `Skill` in allowed-tools), so the plan works; the cited source is wrong. Cite those and keep "pr-submit runs in the caller's window" as UNVERIFIED.

## Notes

- N-1. Section 3 `REFUSED` row (line 75) lists 11 conditions; `bad_version` and `gh_failed` are missing against the 13 tokens of section 4.
- N-2. Design section 10 quotes the 1267 bullet without "on the tag"; the real text has it.
- N-3. Issue-body says "Allowed files: the 16 files of the Components Affected section" but that section names 14 paths; the two new test files appear only in Step 2 and Test plan, so the final `git diff --cached --name-only` check would flag them.
- N-4. `dirty` ("changes outside the five prep paths") does not say whether untracked files such as `.dev/` folders count; this worktree has untracked `.dev/` files, so a false refusal is likely. State the rule.
- N-5. Summary uses "PR D" and "PR A" with a short gloss only in section 6; give the gloss at first use in section 7 as well.
