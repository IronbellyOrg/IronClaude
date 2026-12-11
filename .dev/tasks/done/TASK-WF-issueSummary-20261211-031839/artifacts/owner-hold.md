# Owner hold file (issue 1081)

Written by Task 4. Sections appended by later tasks keep the earlier ones unchanged. Everything here is for the owner; sections 1 to 7 say nothing about a person's confirmation; the owner's confirmation of 2026-12-11 is recorded in the last paragraph, "Owner confirmation".

## 1. Items held for the owner (a change to a frozen line)

None. The re-read of the Task 10 edits (`./artifacts/reread-gaps.md`) and of the three script-only corrections (`./artifacts/reread-corrections.md`) found no item that needs a change to a frozen line and no wording fix.

## 2. Frozen-line edits that were read and found supported (the verdict words stay the owner's to confirm)

Ten edits of Task 10 of the archived revision package sit on frozen lines (a coverage, state, owner-decision or decided-cover line, or a claim-table row). Each was read against its source and the source supports the edited sentence, so no change is proposed. They are listed so the owner can confirm or reverse them; the verdict words themselves are the owner's. Details: `./artifacts/reread-gaps.md`.

- Gap 13: items 13.4, 13.5, 13.6, 13.9 (among them the coverage words changed by the lines L1291, L1292 and L1293 of the document's change log, each marked `VERDICT CHANGE`: the roll-up of gap 13 `not at all` to `partly`, G13.c2 `not at all` to `fully`, G13.c3 `not at all` to `partly`, all because #1013 is cover for the cap).
- Gap 14: items 14.1, 14.5.
- Gap 16: items 16.2, 16.3, 16.5.
- Gap 17: item 17.1.

## 3. Items confirmed (no change needed)

- Gaps 13, 14, 16 and 17: 31 clause-level outcomes confirmed (14, 4, 8 and 5), in `./artifacts/reread-gaps.md`.
- The three script-only corrections: the "line 1361 of pin 1" sentence of S-125 (19 `@@` headers, the last `@@ -1199,0 +1359,3 @@`), the read-time cells of S-125 and S-27, and the 15 rebuilt change-log lines with L433 and the scan sentence, all confirmed in `./artifacts/reread-corrections.md`.

## 4. Items not read

- 7 board-field clauses (Status, Iteration, Pipeline) of gaps 13, 14, 16 and 17: reading project fields was not an allowed command (13.8b, 14.1b, 14.3, 14.4b, 14.5b, 17.2, 17.3b of `./artifacts/reread-gaps.md`).
- The time 05:40:53Z of the scan sentence and the "starts at the changed words" rule rest on `open-findings-t11.md` alone; the real read times of 2026-11-29 cannot be measured again.
- Later events after the document's last read: #818 closed 2026-12-03 and #753 closed 2026-12-08; the document's sentences are dated "at pin 2" and stay true as dated.

## 5. A typo noticed, not changed

The words "at the pin pin 1" occur in the change-log lines L363, L433 and L533. They are not frozen lines and no finding file marks them as a wording fix, so this plan leaves them; a later pass may change them to "at pin 1".

## 6. Post-pin effects on frozen lines (added by Task 7, 2026-12-11)

Written by an agent from the read of the 40 post-pin cited paths (`./post-pin-paths.tsv`, `./post-pin-paths.md`). Range: pin 2 `6cc2e8291258e25d6fce531a72137ee8a7b0002e` to tip `0a1a8f8dece935a2d071914b24cad916824b8c7f`. Nothing below is written in the document, no frozen line was changed, and no wording is proposed: the verdict and state words are the owner's. Each frozen line below is dated "at pin 2" and stays true as dated; the point is that a change after pin 2 reaches what it rests on. The pull requests behind the commits were not mapped or read (Task 8 reads them), so no pull request is credited here. Document line numbers are those of the document in this checkout at the time of the run; identify a line by its first words.

### H1. Gap 13: the daily cap is 50 at the tip (the cover the frozen lines call "decided, not built")

Frozen lines: the `**coverage**:` line of gap 13 ("`partly`. Roll-up (mechanical, FR-3.5), at pin 2: G13.c1 leaves the roll-up"; doc line 1545); the claim rows G13.c2 (line 1551, "`DAY_CAP = 6` is a code constant; `issue-watcher-setup.md:234` calls it a proposal") and G13.c3 (line 1552, "`decided` for the cap"); the `**state**:` line ("at pin 2: `decided` for G13.c2 and, for the cap only, G13.c3 ... nothing is `built` and `cycle.py:36` is still `DAY_CAP = 6` at pin 2"; line 1588).

What changed after pin 2: commit `8d81bba83` "feat(issue-watch): raise the daily claim cap from 6 to 50 (issue 1013)": `src/superclaude/cli/issue_watch/cycle.py:36` is `DAY_CAP = 50` (`MAX_LAUNCHES_PER_CYCLE = 1` at `:35` is not touched); the runbook `docs/designs/issue-watcher-setup.md` says "the day cap of 50 launches in 24 hours" (pin-2 `:234`), the reason-table row `day_cap` says 50 (pin-2 `:366`) and the shadow-run text says 50; `docs/designs/issue-watcher.md` table "day cap | 50 per rolling 24 h" (pin-2 `:823`); `docs/designs/issue-watcher-status-pipelines.md` (pin-2 `:149`) and the architecture reference (pin-2 `:1742`) say 50; `tests/issue_watch/test_cycle.py` day-cap tests (pin-2 `:3143-:3156`, the test quoted at gap 13 line 1533) use 50 and 49 entries.

Evidence: `git log -p 6cc2e8291258e25d6fce531a72137ee8a7b0002e..0a1a8f8dece935a2d071914b24cad916824b8c7f -- src/superclaude/cli/issue_watch/cycle.py` (hunk `@@ -33,7 +33,7 @@`), and the same command for the five other paths named above.

What still holds: G13.c4 (`MAX_LAUNCHES_PER_CYCLE` stays 1) and the one-launch part of G13.c3; `slo_numbers` still has no caller in `src` (`git grep -n slo_numbers 0a1a8f8dece935a2d071914b24cad916824b8c7f -- src` prints only the definition, now at `cycle.py:1809`). Not read: PR #1015's own record, and whether the other done-when items of #1013 hold.

### H2. Gaps 8, 14 and 15: the audit reader and the three-bad-cycles alert of #816 are built at the tip

Frozen lines: gap 15 `**coverage**:` line (line 1730, "#816 (OPEN ... CLOSED `completed` ..."), rows G15.c1 (line 1734, "#816 (audit-log reader and alert; story S-33 ...) `planned-scheduled`") and G15.c3 (line 1736, "#816 (alert after three exit-4 cycles) `planned-scheduled`"), the `decided cover: #816` line of gap 15 (line 1739) and the `**state**:` line ("G15.c1 and G15.c3: `planned-scheduled` for the part #816 covers ... whether the words above hold at the new tip", line 1775); gap 8 `**state**:` line ("#816 is `planned-scheduled` ... no state word is raised: UNVERIFIED", line 1120) and the G8.c2 row (line 1089); gap 14 `**state**:` line (same wording, line 1679).

What changed after pin 2: commit `863fb2d6c` "feat(issue-watch): alert on three bad cycles, read the audit tail in status, add the shadow check" (merged by `3750b9305`, PR #1031 by its title; the pull request itself was not read): `audit.py` gains `AuditLog.read_tail`, `AuditTail` and `STATUS_TAIL_BYTES`; `cycle.py` gains `classify_cycle`, `cycle_streak` (exits 3, 4, 5, 6, 7 are bad, exit 0 with reason `cycle_complete` is good, other exit-0 lines and dry runs are neutral) and `shadow_acceptance`, and `status_report` now reads the audit tail (its docstring "audit is accepted ... and not read" is gone); `cli.py` `status` exits 1 when the streak alert is set; the runbook section 12 and the design FU-4 row say the rule is built, with the exit code of `status` as the only sink; `tests/issue_watch/test_audit_reader.py` and `test_shadow_acceptance.py` are new.

Evidence: `git log -p 6cc2e8291258e25d6fce531a72137ee8a7b0002e..0a1a8f8dece935a2d071914b24cad916824b8c7f -- src/superclaude/cli/issue_watch/cycle.py src/superclaude/cli/issue_watch/audit.py src/superclaude/cli/issue_watch/cli.py docs/designs/issue-watcher-setup.md`.

What still holds: an exit-0 skip (`edited_after_approval`, the five Implement skips, the 80 warning) is neutral and does not count, so "#816 misses an exit-0 skip" of the G8.c2 row and "the exit-0 skips are not in what it tests" of the G15.c1 row remain true; the frozen G15.c2 row cites the runbook hand duty (pin-2 `:565`), whose text is unchanged (now `:626`); nothing sends the alert anywhere and no scheduler runs `status` (no cron entry is enabled by the runbook). Not read: the PR #1031 record, whether #816 is closed as `completed` for the reason its done-when states (the document already marks this UNVERIFIED), and whether the alert was run live.

### H3. Gap 11: the post-merge finish route is written into the contract, the worktrees command and the routing guide, dormant until amendment A5

Frozen lines: gap 11 `**coverage**:` line (line 1350, "none is `built` as cover anyway (#683 and #711 are `built, not wired`)"), rows G11.c1 (line 1354, trigger not chosen / "D1 and D2 of the design (S-266, `:31`, `:34` and `:42`)"), G11.c2 (line 1355, "the routing guide describes the manual route (S-168)"; the Iteration 3 text "meets `worktrees.md` 'for a person only'") and G11.c3 (line 1356, "the route is unbuilt"), the `decided cover: #771` line (line 1358) and the `**state**:` line ("`planned-scheduled` for the post-merge duty ... No sub-claim has a `built` cover", line 1389).

What changed after pin 2: commits `d6eb5ef38` "feat(coordinator): post-merge finish rule, worktrees route and rule tests (issue 771)" and `54d0d9a60` (merge check before the notice): `src/superclaude/core/WORKER-CONTRACT.md` has the Post-merge finish duty (saved number and notice, merge check with `branch-landed.sh` where only `MERGED` leads to a question, not-done result to `remaining.md`, other results, cleanup) and the extended Never bullet (pin-2 `:359`); `src/superclaude/commands/worktrees.md` line 17 now reads "for a person, or for the coordinator after the person's yes in chat for that exact worktree" (the document says it is unchanged and "for a person only"); `src/superclaude/core/HOW-WE-WORK.md` line 365 and its plugin copy add "(the coordinator may, after the person's yes)"; `tests/skills/test_worker_contract.py` gains about 283 lines of pins; `docs/designs/issue-closeout-coordinator-route.md` is revised in four commits (D1 notice keyed on the saved number, "cleanup pending" mark, F12). The contract itself says "Until amendment A5 is approved no agent in scope writes a pull request number, so this notice and the merge check stay dormant", and `src/superclaude/cli/issue_pipeline/handoff.py:527` is `SUBMIT_AUTHORIZED = False` at the tip.

Evidence: `git log -p 6cc2e8291258e25d6fce531a72137ee8a7b0002e..0a1a8f8dece935a2d071914b24cad916824b8c7f -- src/superclaude/core/WORKER-CONTRACT.md src/superclaude/commands/worktrees.md src/superclaude/core/HOW-WE-WORK.md docs/designs/issue-closeout-coordinator-route.md`.

What still holds: the sweep still does not read a pull request (no `result.md` hit in `src/superclaude/cli/sweep`); the route cannot start anything while A5 is unapproved; `/sc:closeout` and `/sc:worktrees` stay on the never-as-worker list. Not read: the tests' bodies in full, the pull requests behind the commits, and whether the route ran live (the contract says it stays dormant).

### Frozen lines read and found not affected

The frozen rows and lines that cite `worker-brief.txt`, `launch-prompt.md`, `claim.md:133`, `issue.md`, `brief.py` (`:109`, now `:174`), `test_brief.py:345`, `issue-watcher-status-pipelines.md` (`:21`, `:66`, `:75`), `issue-pipeline-fu1.md` (`:46`, `:49`, `:62`, `:64`, all above its one added line) and the cycle.py lines `:1014` to `:1027` and `:1101` cite text that has the same words at the tip (moved down only, where it moved). Row G15.c2 and row G13.c3 were checked as stated in H1 and H2. No frozen line was found that cites `docs/designs/sc-closeout.md`, `sc-issue-command.md`, the sweep files or the new test files by line (a search by full path and by short name; ambiguous short names such as `cli.py` were not assigned).

## 7. Pull-request and closure effects on frozen lines (added by Task 8, 2026-12-11)

Written by an agent from the read of nine pull requests and eight closures (`./prs-and-closures.tsv`, `./prs-and-closures.md`; read 2026-12-11T04:26Z to 04:36Z, `date -u`). Nothing below is written in the document, no frozen line was changed, and no wording is proposed: the verdict and state words are the owner's. Each frozen line named is dated "at pin 2" or earlier and stays true as dated; the point is that a change after pin 2 reaches what it rests on. Section 6 did not map the commits to pull requests; items H4 to H6 do that for H1 to H3, which stand unchanged. Document line numbers are those of the document in this checkout at the time of the run; identify a line by its first words.

### H4. Pull request #1012 is the pull request behind item H3 (gap 11), and it moves lines that frozen rows of gaps 3 and 11 cite

Pull request: #1012, MERGED 2026-12-01T21:09:26Z, "feat(coordinator): post-merge finish rule, worktrees route, rule tests and the archive fix (issue 771)", merge commit `16c5afe1157ced954fb2b300d288530bb81fbd32`, 54 files (45 under `.dev/tasks`). Its commits are `d6eb5ef38`, `366cf414d` and `fc6bc4dd6`; `54d0d9a60`, which item H3 names, is not in its range and was not mapped to a pull request.

Frozen lines reached, beyond what H3 states:
- Gap 11 row G11.c1 (line 1354) cites D1 and D2 of `docs/designs/issue-closeout-coordinator-route.md` at `:31`, `:34` and `:42`. At the merge commit the same sentences are at `:32`, `:37` and `:47` (and `:36` at `:41`); D1 step 1 and D4 are rewritten there (notice keyed on the saved number, F12 row, "cleanup pending" mark) and line 3, which the non-frozen line 1338 quotes, has an added clause.
- Gap 11 row G11.c2 (line 1355) quotes `worktrees.md` as "for a person only": line 17 and line 21 of that file are rewritten by this pull request (see H3).
- Gap 3 row G3.c1 (line 630) and the Gap 3 state line (line 659) cite `src/superclaude/core/WORKER-CONTRACT.md:356` (the Stage progress duty, "at pin 2"): the pull request inserts six bullets of the Post-merge finish duty before it, so the same text is at `:363` at the merge commit. The cited text is the same.
- The Never bullet of the contract (pin-2 `:359`, now `:366`) is rewritten (an exception for the Post-merge finish duty and new never-items). The frozen lines found do not quote it; the non-frozen lines 277 and 284 name it, and the non-frozen line 1339 says "no merge line in the duties `:325` to `:359`", which no longer holds.

Evidence: `gh pr diff 1012 --repo IronbellyOrg/IronClaude` (2638 lines, the hunks of the six cited files read); `git show` of `route.md` and `WORKER-CONTRACT.md` at pin 2 and at the merge commit for the line moves.

What still holds: the cited lines of `HOW-WE-WORK.md` (`:377`, both copies) and of `tests/skills/test_worker_contract.py` have the same text at the same or a moved line; the contract still says the duty stays dormant until amendment A5. Not read: the 283 appended lines of `test_worker_contract.py`, the pull request's 9 comments, `docs/user-guide/commands.md` and two uncited tests.

### H5. Pull request #1015 is the pull request behind item H1 (gap 13, the daily cap)

Pull request: #1015, MERGED 2026-12-01T11:42:01Z, "feat(issue-watch): raise the daily claim cap from 6 to 50 (issue 1013)", merge commit `2b29c5d7cc4d3a81095abcfef8c696f8da23e7f7`, one commit `8d81bba83`, 34 files (27 under `.dev/tasks`). Its base is pin 2 itself, so the diff is the whole change after pin 2 for these lines. It changes `cycle.py:36` (`DAY_CAP = 6` to `50`; `MAX_LAUNCHES_PER_CYCLE = 1` at `:35` is the same), the runbook (pin-2 `:234`, `:366`, `:569`), `issue-watcher.md` (pin-2 `:380`, `:507`, `:794`, `:823`), `issue-watcher-status-pipelines.md:149`, one row of the technical reference (pin-2 `:1742`) and the day-cap tests (pin-2 `:3153` to `:3155`, now 50 and 49 entries). The body says the window, the counting rules, the one-launch-per-cycle limit, the approval checks, the status output and the `day_cap` skip reason are unchanged and no setting was added.

Frozen lines reached: the same as H1 (Gap 13 coverage line 1545, rows G13.c2 line 1551 and G13.c3 line 1552, state line 1588); row G13.c4 (line 1550, one launch per cycle) is untouched by it. Evidence: `gh pr diff 1015 --repo IronbellyOrg/IronClaude`, every hunk of the seven files outside `.dev/tasks` read. Not read: the pull request's one comment, and whether the other done-when items of #1013 hold.

### H6. Pull request #1031 is the pull request behind item H2 (gaps 8, 14 and 15, the audit reader and the alert)

Pull request: #1031, MERGED 2026-12-01T21:35:54Z, "feat(issue-watch): alert on three bad cycles, read the audit tail in status, add the shadow check", merge commit `3750b930585efceac118a6bfd30bf59e4c09eec7`, commits `863fb2d6c`, `d18ac00e1` and `6bf6a56c1`, 65 files (55 under `.dev/tasks`); issue #816 is CLOSED `completed` 2026-12-01T21:52:07Z after it and the pull request body says "Refs #816". The deleted lines of the pull request include the `status_report` docstring sentences "Reads `dispatch.json` and the `DISABLED` mtime and nothing else ... `audit` is accepted for the fixed signature and not read" and, in the runbook, the sentence "`status` does not read the audit log, so that rule is not built" (pin-2 `:558`) and "reads `dispatch.json` and the `DISABLED` file and nothing else".

Frozen lines reached: the Gap 8 state line (line 1120: "`status_report` does not read the audit log and no GitHub write exists in `issue_watch` for it") states what the deleted docstring said; the Gap 15 lines named in H2 (coverage 1730, rows G15.c1 1734 and G15.c3 1736, decided cover 1739, state 1775), the Gap 14 state line (1679) and the Gap 8 row G8.c2 (1089) are as H2 states. Row G13.c3 (line 1552): at this merge commit `git grep -n slo_numbers` over `src` prints only the definition (now `cycle.py:1809`), so "no caller in `src`" still holds.

Evidence: `gh pr diff 1031 --repo IronbellyOrg/IronClaude` (6752 lines): the deleted lines and the hunk map of the ten files outside `.dev/tasks` read; `git grep` at the merge commit. Not read line by line: the added reader and alert code and the three new or extended test files (`test_audit_reader.py`, `test_shadow_acceptance.py`, `test_cli.py`), the pull request's text beyond its first lines, and whether the alert ran live.

### H7. Issue #790 is CLOSED and pull requests #1017 and #1029 built its template work (gaps 4 and 5; rows that cite the launch prompt)

Facts: #790 is CLOSED `completed` 2026-12-01T21:33:42Z. Pull request #1017 (MERGED 2026-12-01T11:43:27Z, commit `5a61fb743`, "add the C9 handoff rules to the launch prompt (issue 790)": a Secrets line, a round block for a hand-back round, the submit steps 1 to 6 with a regression gate and the Fixes or Refs rule, and the `round` block in `render_prompt`) and pull request #1029 (MERGED 2026-12-01T21:29:48Z, commit `f1e3d42c0`: the worker brief gets Secrets, Issue line, Regression gate and round block; the closeout audit) both say "Refs IronbellyOrg/IronClaude#790".

Frozen lines reached: the Gap 4 state line (line 753: "The one scheduled thing near them is the contract text of #755 and #790, which are not the skill") and the Gap 5 state line (line 850: "#790's `decided` text is not built and covers none of the sub-claims; its template work is `planned-scheduled` (Iteration 3)"). #790 is the owner issue of no claim row, `decided cover:` line or state line. Neither pull request adds a coordinator wake or a claim route in the hunks read; the K-2 "decided" text of #790 was not looked for outside the hunks read.

Line moves, same text: the frozen rows G3.c3 (line 632), G10.c1 (1265), G10.c3 (1267) and the Gap 10 state line (1296) cite `launch-prompt.md` at `:29`, `:51`, `:56`, `:59` and `:60`; at the merge commit of #1017 the same lines are at `:31`, `:58`, `:63`, `:66` and `:67`. The frozen Gap 9 decided cover (line 1177) and state line (line 1201) cite `brief.py:109` and `test_brief.py:345`: same text (now `brief.py:174` and +11). The module docstring of `brief.py` (`:4` to `:7`) that the non-frozen gap 9 lines 1161 and 1231 quote, and the block list of `render_prompt` that the non-frozen line 1242 calls "the same block list", changed.

Evidence: `gh pr diff 1017` (7162 lines) and `gh pr diff 1029` (5163 lines), hunks of the cited files read; `git show` of `launch-prompt.md` at pin 2 and at the merge commit of #1017. Not read: the new test file `test_launch_prompt_handoff.py`, the 211 appended lines of `test_brief.py`, `settle.sh`.

### H8. Pull request #1027 (issue 818, W10) rewrites the runbook lines that the gap 17 and gap 18 entries name

Pull request: #1027, MERGED 2026-12-01T21:11:31Z, "docs(issue-watcher): record the permission mode per session kind and drop the second-approver rule (issue 818, W10)", merge commit `51fc6270156bf7cb090c991ecc562a51bb6bcb80`, commits `f51609583` and `0422b11d1`, 31 files (28 under `.dev/tasks`). It rewrites `issue-watcher-setup.md` pin-2 `:5`, `:266` and `:582` (the "no cron entry until the live test" sentences: the record of the live test is now written by the agent that runs the test, on the owner's go in chat), adds a section 14.1.2 and a risk row R19 ("An approval is trusted by login only ... (#753)"), and changes the FU-6 row to "After #722 gives agents their own login"; it rewrites the deployment-gate sentence of `issue-watcher.md:33` (the quoted opening words still match).

Frozen lines reached: Gap 18 row G18.c6 (line 2031, "runbook twin: #823, conditional on a captured live test"), the Gap 18 decided cover for #823 (line 2035: "none of the seven sentences is in the runbook ... no live-test record exists at the baseline (S-224)") and the Gap 18 state line (line 2051: "The runbook twin of c6: `planned-unscheduled` (#823)") speak of the runbook twin and the live-test record; the non-frozen lines 1998, 2022, 2056, 2057, 2282, 2297 and 2302 quote the three runbook lines in their pin-2 words. The Gap 17 coverage line (line 1915) lists #818 among neighbours that never qualify. The P4 line for slot S17 (line 2673, "the shared login is accepted for now; R19 accepted") names the risk row R19 that this pull request adds. No frozen word was found that the new wording contradicts; the lines are listed because their subject changed after pin 2.

Not read: the 14.1.2 text beyond its first lines (lines were cut at 420 characters), `issue-pipeline-fu1.md` beyond its one added line. A file `docs/designs/issue-watcher-live-test.md` is in this checkout at HEAD (added by commit `359001a23` of 2026-12-08, "record the full-chain live run of the watcher on test issue 1230 (issue 770)") and is not in the tip `0a1a8f8dece935a2d071914b24cad916824b8c7f` (`git ls-tree` finds 0 files); the file and the commit were not read.

### Pull requests and closures read and found not to reach a frozen line

- #1016 touches no cited path (22 files, all under `.dev/brainstorms/20261201-081956-issue-818-permission-mode/`).
- #1032 (closure of #921) and #1036 (closure of #590): the cited text is unchanged (`sc-issue-command.md:44`, `issue.md:16 :98 :104`, `SKILL.md:17`, `probes.py:115`, `report.py:203` have the same text, moved where they moved); #1036 adds no read of `result.md` or of a pull request (`git grep result.md` at its merge commit finds no hit under `src/superclaude/cli/sweep` or in `sweep.md`).
- Closures: #949 is the owner of row G5.c1 (line 820) and its closure is dated in the frozen lines 816, 820 and 850 already; #816 is the owner or cover of the frozen rows and lines named in H2 and H6 (its closure is dated in the frozen lines 1120, 1588, 1647, 1679, 1730 and 1775, not in 933, 1089, 1545, 1554, 1640, 1734, 1736 and 1739); #790 is H7; #590, #857, #921, #468 and Coder#544 are the owner issue of no claim and no frozen line names them.

Owner confirmation: given by the owner in chat on 2026-12-11 and recorded here by the agent: "A. All for edits ar eapprove dand confirmed" (the 10 frozen-line edits of section 2, and the re-read of gaps 13, 14, 16 and 17 and of the three corrections); "B - Leave it as dated" (the post-pin effects H1 to H8 are not written into the document); the agent was approved to read the project board, and did so the same day (result in the second follow-up bullet of the end section of the document); "yes add in small PR, fix the first 2, leave the typo alone" (the later facts of #531, #753, #900 and #1138 as plain list lines, the Augment finding on the count of numbers with no row; the typo "pin pin 1" stays). A plain-language version of this file is `owner-hold-plain.md` in the same folder.
