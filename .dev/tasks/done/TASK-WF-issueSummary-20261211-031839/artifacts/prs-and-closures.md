# Pull requests and closures (Task 8, issue 1081)

Written by an agent. Row detail: `./prs-and-closures.tsv` (17 rows: 9 pull requests, 8 issues; columns kind, repo, number, state, mergedAt_or_closedAt, cited_paths_touched, result, effect_or_reason, command_used). Held items for frozen lines: `./owner-hold.md`, section 7 (items H4 to H8). Nothing was written in the document, nothing was posted, and no person has confirmed anything here.

## Read times (UTC, `date -u`)

- Start of the run: 2026-12-11T04:26:54Z.
- `gh pr view <n> --repo IronbellyOrg/IronClaude --json files,state,mergedAt,title` for the nine pull requests: 2026-12-11T04:26:55Z to 04:26:58Z; the same with `body`: 04:31:14Z to 04:31:17Z.
- `gh pr diff <n> --repo IronbellyOrg/IronClaude` for the nine pull requests (saved under /tmp, never written into the repository): 04:27:24Z to 04:27:29Z.
- `gh issue view <n> --repo IronbellyOrg/<repo> --json state,stateReason,closedAt,updatedAt,title` for the eight issues: 04:31:41Z to 04:31:43Z (one call each).
- Local reads (git show, git diff, git log, git grep, grep of the document): 04:27Z to 04:36Z. The document was read as it stood in the working tree (it already carried the Task 4 wording fixes: 3617 lines; the frozen line numbers below match those of owner-hold section 6).
- Only read-only `gh` commands were run, each with `--repo`; no endpoint form, nothing posted.

## Pull requests (9)

All nine are MERGED. Counts: `changed` 6, `cited text unchanged` 2, `touches no cited path` 1, `not read` 0.

| PR | Register row | Merged (UTC) | Files (outside .dev/tasks) | Result |
|---|---|---|---|---|
| #1012 | S-275 | 2026-12-01T21:09:26Z | 54 (9) | changed (worktrees.md, contract Never bullet and duty insertion, route design D1/D4, HOW-WE-WORK :365); frozen effect H4 (with H3) |
| #1015 | S-276 | 2026-12-01T11:42:01Z | 34 (7) | changed (DAY_CAP 6 to 50 and every cited text that quotes 6); frozen effect H5 (with H1) |
| #1016 | S-277 | 2026-12-01T11:42:49Z | 22 (22, all under .dev/brainstorms) | touches no cited path |
| #1017 | S-278 | 2026-12-01T11:43:27Z | 57 (8) | changed (render_prompt block list gains `round`; submit block 1-4 becomes 1-6; cited lines moved with the same text); frozen effect H7 |
| #1027 | S-279 | 2026-12-01T21:11:31Z | 31 (3) | changed (runbook :5 :266 :582, live-test section, R19, FU-6; design :33); H8 |
| #1029 | S-280 | 2026-12-01T21:29:48Z | 69 (11) | changed (brief.py docstring :4-:7 and :67; worker-brief.txt header; closeout audit); no frozen word contradicted, part of H7 |
| #1031 | S-268 | 2026-12-01T21:35:54Z | 65 (10) | changed (status_report reads the audit tail; the sentences "does not read the audit log" deleted); frozen effect H6 (with H2) |
| #1032 | S-297 | 2026-12-01T21:37:21Z | 78 (21) | cited text unchanged |
| #1036 | S-298 | 2026-12-02T02:01:41Z | 58 (5) | cited text unchanged |

Method: for each pull request, the files outside `.dev/tasks` were listed and compared with the cited paths of the document (backtick paths with and without a line, short names where the base name is unique) and with the 40 paths of `./post-pin-paths.tsv`. For each cited line, the pin-2 line was mapped to the line of the pull request's base and of its merge commit by `git diff -U0`, and the text of the line was compared (same line, moved with the same text, changed by this pull request, changed before it). Every hunk of a cited file was then read (changed lines; lines cut at 230 to 420 characters in the reading). Result: cited lines changed by a pull request: #1012 `WORKER-CONTRACT.md` pin-2 :359, `worktrees.md` :17 and :21; #1015 `cycle.py:36`, `issue-watcher-setup.md` :234 and :366, `issue-watcher-status-pipelines.md:149`, `issue-watcher.md:823`, `test_cycle.py` :3153 to :3155; #1017 the `render_prompt` block list (pin-2 :881 to :886); #1027 `issue-watcher-setup.md` :5 and :582 (and :266); #1029 `brief.py` :6 and :67 of pin 2 (the docstring of :4 to :7 and the `_governed` signature); #1031 `issue-watcher-setup.md` pin-2 :558. All other cited lines have the same text at the same or a moved line.

## Effects (what the entries now rest on)

Frozen lines are listed in `./owner-hold.md` section 7; the points below are the facts, none is a proposal.

- #1012: `worktrees.md` line 17 no longer says "for a person only" and line 21 no longer ends at "Nothing starts it automatically"; the contract's duties now hold a Post-merge finish duty (it states that it stays dormant until amendment A5), so "no merge line in the duties :325 to :359" (gap 11, non-frozen line 1339) no longer holds; pin-2 :356 and :359 of the contract are now :363 and :366; the cited D1 and D2 lines of the route design are now :32, :37, :41 and :47 with the same text; the rewritten line 3 of the design no longer matches the quotation at line 1338 word for word.
- #1015: every quotation of the daily cap "6" in the gap 13 entry (lines 1533, 1534, 1551) is now 50 in the source; the wording "proposals for you to confirm after the shadow run" stays.
- #1017: the gap 10 bullet (line 1242) "render_prompt ... same block list" no longer holds (the `round` block is added from round 2); the prompt script still reads no `next-steps.md`; the launch-prompt lines cited by frozen rows are the same text at :31, :58, :63, :66, :67.
- #1027: the three runbook sentences the gap 18 lines call the runbook twin are reworded (the live-test record is written by the agent that runs the test, on the owner's go in chat); the R17 row (the approved-issue stall) is unchanged; R19 and section 14.1.2 are new; FU-6 changed.
- #1029: the words quoted from the `brief.py` docstring (gap 9 premise, lines 1161 and 1231) no longer match; the head line the frozen gap 9 state line cites (pin-2 :109, now :174) is unchanged; the closeout hand-back rule gains a flagged-audit case (the fields S-172 cites still exist).
- #1031: `status_report` reads the audit tail, so the sentence "`status_report` does not read the audit log" (frozen Gap 8 state line 1120) no longer describes the code; the runbook sentence "status does not read the audit log, so that rule is not built" is deleted; `slo_numbers` still has no caller in `src`.
- #1032, #1036, #1016: no cited text changed; #1036 adds no read of `result.md` or of a pull request.

## Issues (8)

All eight were read; counts: `read` 8, `not read` 0. The register rows S-125 and S-247 already read closed; the other six rows still read `OPEN` (the document edit belongs to Task 9).

| Issue | Register row (line) | State, reason, closedAt (UTC) | P5-1 agrees | Owner issue of a claim, decided cover or state line? | Register state cell now |
|---|---|---|---|---|---|
| IronClaude#816 | S-125 (154) | CLOSED, completed, 2026-12-01T21:52:07Z | yes | yes: rows G15.c1 (1734) and G15.c3 (1736), `decided cover: #816` in gaps 13, 14, 15 (1554, 1647, 1739); G8.c2 (1089) "does not cover" | already reads CLOSED `completed` 2026-12-01T21:52:07Z |
| IronClaude#949 | S-247 (276) | CLOSED, completed, 2026-12-01T11:51:49Z | yes | yes: row G5.c1 (820) owner column | already reads CLOSED `completed` 2026-12-01T11:51:49Z |
| IronClaude#790 | S-59 (88) | CLOSED, completed, 2026-12-01T21:33:42Z | yes | no: neighbour in the frozen Gap 4 state line (753) and Gap 5 state line (850); K-2 (non-frozen) | still reads OPEN |
| IronClaude#590 | S-114 (143) | CLOSED, completed, 2026-12-02T04:22:00Z | yes | no | still reads OPEN |
| IronClaude#857 | S-157 (186) | CLOSED, not_planned, 2026-12-01T02:42:25Z | yes | no | still reads OPEN |
| IronClaude#921 | S-233 (262) | CLOSED, completed, 2026-12-01T21:58:53Z | yes | no | still reads OPEN |
| IronClaude#468 | S-235 (264) | CLOSED, not_planned, closedAt 2026-12-01T07:21:13Z (updatedAt 07:21:32Z) | state and reason yes; P5-1's time 07:21:32Z is the updatedAt, closedAt is 19 seconds earlier | no | still reads OPEN |
| Coder#544 | S-149 (178) | CLOSED, completed, 2026-12-01T21:12:48Z | yes | no | still reads OPEN |

Closures where the register row still reads `OPEN`: 6 (S-59, S-114, S-149, S-157, S-233, S-235). Those rows are not frozen lines (they are in the register); no held item is needed for them. The closures that reach frozen lines are #816 and #949 (already dated in several frozen lines, see the tsv) and #790 (H7).

## Not checked

- Bodies of added code and added tests: the reader and alert code and the new tests of #1031, the 283 appended test lines of #1012, the 211 appended lines of `test_brief.py` (#1029), `test_launch_prompt_handoff.py` (#1017), the new section 14.1.2 beyond its first lines (#1027).
- Uncited files of each pull request (listed in the tsv) and the whole of the `.dev/tasks` part of every diff; the whole of #1016 beyond its file list.
- Comments and review threads of the pull requests (S-297 records a comment on #1032 that calls it merged too early; not re-read). Whether any pull request's behaviour runs live.
- Board fields of the eight issues (Status, Iteration); their comments and bodies (only state, reason, times and title were read).
- Short-name citations whose base name is shared by several files (`cli.py`, `claim.md`, `SKILL.md`, `HOW-WE-WORK.md`, `WORKER-CONTRACT.md` in some forms) were not assigned to a path unless the full path was given; the line mapping assumes the cited numbers are pin-2 numbers (cites made at the baseline or pin 1 may differ; where the document says so, the dated reading was used, e.g. the cites S-265 records at pin 2).
- The register row cells of S-275 to S-280, S-268, S-297 and S-298 were not edited (Task 9).
