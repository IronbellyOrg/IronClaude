# Independent review: IronClaude and Coder year report

Reviewed by: an independent reviewer agent that did not write any of the work under review.
Review started: 2026-12-08T20:45Z (UTC). Review finished: 2026-12-08T21:25Z (UTC). All times in this file are UTC.

## 1. Header: scope, sources, what could not be checked

**What was reviewed.** The folder `/home/coder/workspaces/IronClaude/.dev/research/20261208-ironclaude-coder-evolution/`: the report `evolution-report.md` (all 718 lines read), `milestone-evidence.csv` (82 rows, all read and machine-checked for the status vocabulary), `monthly-pr-activity.csv` (12 rows), `monthly-pr-activity-by-author.csv` (84 rows).

**Primary sources used.**

- GitHub, through `gh`, on `IronbellyOrg/IronClaude`, `IronbellyOrg/Coder`, `IronbellyOrg/IronOrca` and `IronbellyOrg/run-evidence` only. Two full lists were taken with `gh pr list --state all --limit 5000` (IronClaude at 20:48:23Z, 790 pull requests; Coder at 20:48:36Z, 470 pull requests). Other calls read single pull requests, issues, releases, tags and workflow runs.
- The local clones, read with `git log`, `git show <ref>:<path>`, `git ls-tree`, `git merge-base --is-ancestor` on `origin/master` and `origin/integration` (IronClaude) and `origin/main` (Coder, IronOrca). No fetch, no checkout, no write.
- The research files under `findings/`, read as secondary sources and compared with the report.

**Method.** Every count was recomputed from the two fresh lists with a script kept outside the research folder (`/tmp/review-evo-20261208/scripts/recount.py`), not from the saved JSON under `findings/pr-data/`. The saved lists were used only to explain differences.

**Not checked, and why.**

- Whether a change reached a person's workspace, or how many people used it. No source records this, and the report says so itself.
- IronFlow, Ironbrain and Ironeye were not re-fetched from GitHub. Their small lists under `findings/pr-data/by-author/` were only added up to test the report's table sums.
- The 146 template promotions, and their 94 and 52 split, were not recounted run by run. The release workflow was read for four dates only (2026-03-13, 2026-05-26, 2026-09-25, 2026-09-28).
- About 30 quoted sentences from planning files were not re-read one by one. About 30 other quotations were checked and are listed in section 7.

## 2. Check 1: headline milestones

Result values: confirmed, wrong, partly wrong, not checked. Dates marked "merged" are GitHub `mergedAt` in UTC.

### IronClaude

| Milestone | Claimed | What the source shows | Result |
|---|---|---|---|
| First Ironbelly merge (PR 1) | 2026-01-27 | PR 1 MERGED 2026-01-27T17:16:54Z, base `master`. One commit, 104 files: 100 under `.roadmaps/` and 4 skill files. The first Ironbelly-authored commit on the main line is that commit (2026-01-27T06:50:59Z). Before it every commit is upstream's. | confirmed |
| Instructions halved (PR 4) | 2026-02-13 | PR 4 MERGED 2026-02-13T21:53:51Z. The figures come from the roadmap's own record (`.roadmaps/v1.05-MemoryOpt/token-measurements.md`): 163,324 bytes before, 80,827 after. At that commit I measure 83,416 bytes for the eight always-loaded files plus the entry file, which matches the record's 80,827 within later edits. | confirmed |
| Adversarial debate (PR 5) | 2026-02-21 | PR 5 MERGED 2026-02-21T14:22:55Z. Its specification says "Comparing 2-10 artifacts" and "weeding out hallucinations and sycophantic agreement". Partly wrong on one detail: PR 5 added the specification and planning records only. No command or skill file for the debate was added by PR 5. | partly wrong |
| Sprint runner (PR 6) | 2026-03-02 | PR 6 MERGED 2026-03-03T18:40:08Z. The runner's 11 Python files were committed on a branch on 2026-03-02T15:10:49Z and reached the main line only with the PR 6 merge on 2026-03-03. The report's own rule (line 13) says dates are merge dates unless stated, and nothing states this one. The report says "first 13 files"; I count 11 under `src/superclaude/cli/sprint/`. | wrong (date one day early; count 13 against 11) |
| Freshness hooks (PR 32) | 2026-05-13 | PR 32 MERGED 2026-05-13T03:04:34Z. Body: "seven active hook scripts"; the 30-minute rule is stated. The quoted line "organically caught Write attempts during the dev session's own work" is in the pull request body. | confirmed |
| Troubleshoot rebuild (PR 70) | 2026-05-21 | MERGED 2026-05-21T12:08:18Z. Body reports 6 cases, 100 percent new against 89 percent old. | confirmed |
| Reflect rebuild (PR 95) | 2026-05-27 | MERGED 2026-05-27T15:31:48Z. | confirmed |
| PR monitor (PR 162) | 2026-06-12 | MERGED 2026-06-12T21:32:44Z. | confirmed |
| `/sc:implement` rewrite (PR 238) | 2026-09-24 | MERGED 2026-09-24T22:21:48Z. | confirmed |
| Worker contract (PRs 368, 411, 422) | 2026-11-04 to 11-07 | MERGED 2026-11-04T21:33:26Z, 2026-11-06T21:41:13Z, 2026-11-07T14:15:58Z. PR 368's body says the P0 live checks ran three commands as real Orca workers. PR 411 says 16 commands; PR 422 says 15 more. | confirmed |
| Sweep (PR 539) | 2026-11-14 | MERGED 2026-11-14T17:41:26Z. | confirmed |
| Watcher to coordinator (PR 591) | 2026-11-17 | MERGED 2026-11-17T17:28:21Z. What the report says happened to it afterwards is wrong; see Check 2. | partly wrong |
| Rollback (PR 700) | 2026-11-20 | MERGED 2026-11-20T15:07:32Z. It rolls back PRs 681, 682 and 684. | confirmed |
| Coordinator skill (PR 1124) | 2026-12-03 | MERGED 2026-12-03T14:56:47Z, base `integration`. It reached `master` with PR 1248 on 2026-12-08. | confirmed |
| Tag v5.0.0 | 2026-11-02 | Annotated tag 2026-11-02T23:00:29Z, points at the commit of PR 351, which holds PRs 349 and 343. GitHub release published 23:00:35Z. `pyproject.toml` in the tag says 5.0.0. | confirmed |
| Tag v6.0.0 | 2026-11-18 | Tag 2026-11-18T16:39:58Z, points at PR 640's commit, which holds PR 634. Release published 16:40:17Z. | confirmed |
| Tag v6.1.0 | 2026-11-19 | Tag 2026-11-19T01:57:19Z, points at "Merge pull request #664 from IronbellyOrg/integration", which holds PR 657. Release published 01:57:25Z. | confirmed |

### Coder

| Milestone | Claimed | What the source shows | Result |
|---|---|---|---|
| AIDev02 first commit `ca18d658` | 2026-05-20 | Commit 2026-05-20T05:53:33Z on `main`, 1,197 files changed, the first commit that touches `templates/VSCode-AIDev02/`. | confirmed |
| IronClaude baked in (PR 31) | 2026-05-26 | MERGED 2026-05-26T18:47:18Z. At the merge commit the image file has `ARG IRONCLAUDE_GIT_SHA=bb16c25a...` and the watch workflow has a daily schedule (`0 6 * * *`). The release run 26468229370 succeeded at 18:47:22Z. | confirmed |
| First automatic update (PR 91) | 2026-06-18 | MERGED 2026-06-18T19:02:11Z, opened by `app/github-actions`, merged by `ironbelly`. | confirmed |
| Startup script fix (PRs 125, 127) | 2026-07-08 | MERGED 2026-07-08T06:41:07Z and 20:07:27Z. PR 125 adds `templates/VSCode-AIDev02/startup.tf` and moves `scripts/startup.sh` into the template. | confirmed |
| PR-time workspace test (PRs 139, 141) | 2026-08-03 | MERGED 2026-08-03T15:14:39Z and 20:09:54Z. | confirmed |
| Secrets replace dotfiles (PR 196) | 2026-09-24 | MERGED 2026-09-24T01:07:44Z. | confirmed |
| Install at session start (PR 207) | 2026-09-25 | MERGED 2026-09-25T14:28:06Z. Body: "Before this PR, the three extra slugs were installed in every profile but never configured". | confirmed |
| Proven-candidate promotion (PR 249) | 2026-09-28 | MERGED 2026-09-28T15:00:19Z. The last old-path run started 14:58:20Z and failed; the first new-path run started 18:01:05Z and succeeded. | confirmed |
| Orca default profile (PR 321) | 2026-10-09 | MERGED 2026-10-09T18:06:23Z. The template release run on its merge commit succeeded at 18:06:26Z. | confirmed |
| Clean stop (PR 442) | 2026-11-03 | MERGED 2026-11-03T21:22:36Z, for issue 437. | confirmed |
| Coordinator per project (PR 525) | 2026-11-23 | MERGED 2026-11-23T15:04:15Z. | confirmed |
| Tag `aidev02-v1.0` | 2026-06-22 | Annotated tag 2026-06-22T02:55:13Z, points at the merge of PR 92. | confirmed |
| Tag `aidev02-v2-m2` | 2026-07-09 | Annotated tag 2026-07-09T18:28:01Z, points at the merge of PR 122 (merged 2026-07-06T01:45:55Z). | confirmed |

## 3. Check 2: release versus rollout

| Claim | What the report says | What the source shows | Result |
|---|---|---|---|
| `v3.9` sits on the head of PR 50 | "sits on the head of a pull request that was closed unmerged the same day" (line 323); CSV line 16 the same | The tag points at `efaa33db9`, committed 2026-05-18T13:55:30Z. PR 50 is CLOSED, never merged (closed 23:13:50Z). PR 50 gained one more commit after the tagged one (`368db85e`, 20:38:40Z), so the tag is one commit short of the final head. It is not an ancestor of `master` or of `integration` (15 commits on the tag are on neither). No GitHub release. | confirmed (the "head" is off by one late commit) |
| Neither Coder tag tree contains the startup script | "Both tagged trees were checked: neither contains the startup script" (line 347); CSV line 25 "The tagged tree has no startup script" | `git ls-tree -r` on both tag commits: no path containing "startup" under `templates/VSCode-AIDev02/`. The script itself is in both trees at the repository root, `scripts/startup.sh` (1,161 lines, added by the first AIDev02 commit). PR 125 moved it into the template and added the file that invokes it. So the sentence is false as written. "The template has no startup script and nothing invoked it" would be right. | partly wrong (wording overstates; the conclusion stands) |
| v2-m2 does not contain the startup fix | "the startup fix is not an ancestor of the second tag although that tag was cut two days after the fix merged" (line 347) | `git merge-base --is-ancestor` of the PR 125 merge (`28acc2bbf`) and of the PR 127 merge (`828714efd`) against the v2-m2 commit: both "no". The tagged branch tip is dated 2026-07-06T00:31:03Z and forked from `main` on 2026-07-02. | confirmed |
| Coder issue 516 | 2026-11-18, "one hand-opened Orca session" | An ISSUE (no pull request key), open, created 2026-11-18T18:40:16Z. Body: "The IronClaude coordinator today is one hand-opened Orca session (named ORCH-IronClaude) working in the main checkout." The same body has "Owner decisions (2026-11-18)". | confirmed |
| Coder PR 525 | merged 2026-11-23 | MERGED 2026-11-23T15:04:15Z, "every Orca project gets a Coordinator branch, worktree and session (#516)". Its body says "NOT VERIFIED (live)" for the create path. | confirmed |
| Coder issue 552 | 2026-11-27, five projects | An ISSUE, open, created 2026-11-27T18:10:49Z. Body: "Both runs changed nothing: five projects already had a Coordinator worktree on branch `Coordinator` with a connected Claude session". The same body says "Still not proven live: the create path". | confirmed |
| The requester's November statement | "shown as operating history" (rule 3, line 15) | The report keeps it labelled: "operating history" (lines 15 and 638), "Your statement, and what the repositories document beside it" (line 503), "The repositories cannot show a change of habit" (lines 15 and 503). The three dated records are set beside it. It is not presented as documented. | confirmed |
| First handoff design (PR 591) | "never ran live and was removed on 2026-11-20" (CSV line 58); "was removed on 2026-11-20 with the note ..." (line 521) | Both halves come from PR 682's body (merged 2026-11-20T00:02:36Z). PR 682 deleted the `issue_pipeline` package, the contract section and a guard rule. About 15 hours later PR 700 (15:07:32Z) reverted PR 682 and restored all of it; PR 700's body says it "restores ... Ryan's Plan A #584 and Plan B #591, WORKER-CONTRACT.md rule WC-17 and its 'Issue pipeline duties' section". Today on both `master` and `integration`: `src/superclaude/cli/issue_pipeline/` exists with `release.py`, the contract has the "Issue pipeline duties" section (line 424) and rule WC-17, the guard lists `release-worker`. PR 707 kept the claim switch and widened it. PR 938 (2026-11-29) and PR 1204 (2026-12-04) changed that package afterwards. | wrong |
| Orca orchestration is upstream's | 2026-04-28, "by upstream contributors, not Ironbelly" | Commit `c9391e203f` authored 2026-04-28T12:21:31-07:00 by Jinwoo Hong. First commit in the clone 2026-03-16. The only Ironbelly-side commit I found is `clayphi`'s of 2026-10-27. | confirmed |
| IronOrca is a fork created 2026-10-27 | fork, created 2026-10-27; own pull requests start 2026-10-30 | `gh repo view`: `isFork=true`, created 2026-10-27T13:51:17Z. First pull request is 8, created 2026-10-30T20:52:49Z. Pull requests 1 to 7 return not found. | confirmed |

### Status vocabulary

All 82 `evidence_status` values are exactly one of the six allowed words (merged 54, tested on real work 9, tagged 7, promoted 6, proposed 4, broadly adopted 2). No empty cells.

### Statuses that overclaim or rest on weak support

| CSV line | Status | What the source shows | Grade |
|---|---|---|---|
| 58 (PR 591) | merged | The limitation says the design "was removed on 2026-11-20". It was restored the same day by PR 700 and is on the main line. | Blocking (B1) |
| 6 (debate command) | broadly adopted | Defined as "a counted pattern". I could not reproduce "30 of 37 in March, 1 of 10 in February" (see section 5, item 2). | Medium |
| 64 (run-evidence archive) | broadly adopted | A count of saved folders (122, confirmed) shows the saving script ran, not that a way of working was adopted. The row says "the archive is not known to have been read after saving". | Medium |
| 10 (provider pin) | promoted | The limitation says the push is "unverified". I checked: the template workflow ran on that push, its `push_templates` job concluded "success", and the workflow of that day pushes with `-y`. The status holds; the limitation is stale. | Note |
| 18 (troubleshoot and reflect) | tested on real work | The dated record covers troubleshoot only (PR 70, 6 cases). The research file grades PR 95 (reflect) as "merged". | Medium |
| 22 (PR monitor) | tested on real work | No dated run record. The support is a commit title, "address 5 Augment review findings on PR #162", which does not say the monitor made the fix. | Medium |
| 66 (PRs 735, 736) | tested on real work | Both are text and test changes. The dated use record is the Coder one, already on row 65. | Medium |
| 21 (PR 124) | tested on real work | Supported: the pull request body reports 4 real end-to-end resume runs. | none |
| 36 (PR 207) | promoted | The release run on the merge commit itself failed (14:28:10Z); later successful runs that day (from 21:37Z) contain the merge. | none |
| 41 (PR 321) | promoted | Supported: the template run on the merge commit succeeded at 18:06:26Z. | none |

## 4. Check 3: monthly counts

Independent recount from two fresh full lists, grouped by `mergedAt[0:7]`. Reading time: 2026-12-08T20:48:23Z (IronClaude) and 20:48:36Z (Coder). PR 1216 is in my IronClaude list (MERGED 2026-12-04T21:46:48Z).

| Month | IronClaude in CSV | IronClaude recount | Coder in CSV | Coder recount | Result |
|---|---|---|---|---|---|
| 2026-01 | 1 | 1 | 0 | 0 | same |
| 2026-02 | 3 | 3 | 0 | 0 | same |
| 2026-03 | 15 | 15 | 0 | 0 | same |
| 2026-04 | 7 | 7 | 0 | 0 | same |
| 2026-05 | 76 | 76 | 31 | 31 | same |
| 2026-06 | 90 | 90 | 33 | 33 | same |
| 2026-07 | 18 | 18 | 18 | 18 | same |
| 2026-08 | 0 | 0 | 9 | 9 | same |
| 2026-09 | 24 | 24 | 91 | 91 | same |
| 2026-10 | 67 | 67 | 108 | 108 | same |
| 2026-11 | 282 | 282 | 78 | 78 | same |
| 2026-12 | 174 | 175 | 19 | 21 | higher, as expected |
| 2026 total | 757 | 758 | 387 | 389 | higher, as expected |

January to November match exactly in both repositories. December is higher, not lower. The extra merges all came after the CSV's snapshot of 19:33:51Z: IronClaude PR 1255 (20:13:43Z); Coder PR 596 (20:21:48Z) and PR 601 (20:31:42Z). Cut at 19:33:51Z my lists give exactly 174 and 19, and 757 and 387 for the year. Coder has 3 merges dated 2025-06-23 that are outside the period, as the research file says.

**Other counts in the report, recomputed with the report's own rules** (title type and branch names as written in `findings/pr-data/count_prs.py`):

- IronClaude maintenance and release merges by month: May 24, June 18, July 6, September 3, October 17, November 102 with 7 release merges, December 71 with 5 release merges. Year: 241, 12 and 504 work. All equal the report's table.
- Coder automated and maintenance by month: May 0 and 21, June 5 and 15, July 5 and 4, August 6 and 1, September 11 and 15, October 14 and 17, November 27 and 6, December 14 and 2. Year: 82, 81 and 224. All equal the report's table. (My first pass gave 14 and 66 for September because one title starts with `Docs` in capitals; the script lower-cases the type, and the report is right.)
- December day split: 154 on December 1 to 4, 8 on the weekend, 31 on December 7 and 8. Equal.
- Who merged: since October 1, `ironbelly` merged 426 IronClaude pull requests, `clayphi` 94, the two new accounts 1 (PR 1148 by `swill-ib`). December to the snapshot: 171 of 174 by two accounts (2 have no merger recorded, 1 by `swill-ib`). Coder December: all 19 by `ironbelly` or `clayphi`. All equal.

**By-author spot checks** (`monthly-pr-activity-by-author.csv`).

| Check | CSV | Recount | Result |
|---|---|---|---|
| `clayphi` first IronClaude merge month | 2026-06 (4) | PR 123, 2026-06-03T22:12:42Z; 4 in June | same |
| `clayphi` first Coder merge | 2026-10 (45) | PR 282, 2026-10-02T17:12:21Z; 45 in October | same |
| `IB-Lea` first merge date | 2026-11-23, PR 739 | PR 739 merged 2026-11-23T21:30:58Z; first opened 19:23:56Z the same day | same |
| `swill-ib` first merge date | 2026-11-24, PR 760 | PR 760 merged 2026-11-24T15:54:02Z; first opened 14:33:21Z the same day | same |
| `alirezaftz` | 2026-04, 1 | PR 26, 2026-04-21T17:04:11Z | same |
| Every IronClaude and Coder cell, 84 rows | | All equal for January to November. December equal except one cell (next line). | same |
| `app/github-actions`, Coder, December | 1 | 2 (PR 601 merged 20:31:42Z, after the CSV's 20:26Z reading) | higher, expected |
| Repository columns for IronClaude and Coder | | `ironbelly` 587 and 248, `clayphi` 149 and 61, `IB-Lea` 15 and 0, `swill-ib` 6 and 0, `app/github-actions` 0 and 65, upstream monitor 0 and 14: all equal my lists | same |

One table defect in the report, not in the CSV: line 200 says Ironeye "is not one of the five and is not in the table", but the `ironbelly` row of the second table (line 206) prints a total of 857, which is 839 across the five repositories plus Ironeye's 18. The row's columns do not add up to its total. The monthly `ironbelly` row also includes Ironeye.

## 5. Contradictions between the report and the research files

1. **PR 591's removal.** `findings/integration.md` lines 249 and 398 say PR 682 removed the handoff design on 2026-11-20 and quote PR 682's note. They do not mention that PR 700 reverted PR 682 the same day. `findings/ironclaude-h2.md` lines 77, 318, 347 and 364 describe PR 700 as the rollback of PRs 681, 682 and 684. The report put the two side by side without seeing that they cancel: line 521 says the first design "was removed on 2026-11-20" and, in the same paragraph, that PR 700 rolled back PR 682. The research files do not contradict each other; the report contradicts itself inside one paragraph.
2. **Debate-record count.** `findings/ironclaude-h1.md` line 608 states the rule used. Run as written it gives 24 of 44 folders for March and 0 of 9 for February, not 30 of 37 and 1 of 10. The same file (line 274) names the one February folder with a record as `v2.02-Roadmap-v3`, whose debate files sit under `tasklist/artifacts/adversarial/`, a place its own rule excludes. The report copies "1 of 10 in February, 30 of 37 in March" (lines 90 and 287, CSV line 6). The rule is ambiguous about which folders count, so I do not assert a different number, only that the printed one cannot be reproduced from what the file says.
3. **Automatic update count.** `findings/coder.md` line 725 says 59 automatic bump pull requests merged "plus 11 by hand". My count: 59 pin bumps opened by the bot merged in all (PR 91 to PR 601), so 58 follow PR 91. The report (line 108) says "59 follow by December 8", which is one too many. CSV line 24 ("59 merged by 2026-12-08") and report line 594 are right.
4. **Upstream monitor count.** `findings/monthly-pr-activity.md` line 338 says 13 merges from the second automation by December 8; the report's table and CSV say 14. One more had merged by the later reading. Not an error, but the report does not say its figure moved.

## 6. Consolidated findings

### Blocking

**B1. The first coordinator handoff design was not removed for good; it is on the main line today.**

- Location: `evolution-report.md` line 521 ("The first handoff design itself (pull 591) was removed on 2026-11-20 with the note ..."); `milestone-evidence.csv` line 58 (limitation: "This first design never ran live and was removed on 2026-11-20; the replacement is pull 707").
- Evidence: PR 682 (merged 2026-11-20T00:02:36Z) deleted the `issue_pipeline` package and the contract section. PR 700 (merged 2026-11-20T15:07:32Z) states that it "restores ... Ryan's Plan A #584 and Plan B #591, WORKER-CONTRACT.md rule WC-17 and its 'Issue pipeline duties' section". `git show origin/master:src/superclaude/cli/issue_pipeline/release.py` and the same on `origin/integration` return the file PR 591 added. The "Issue pipeline duties" section is at line 424 of the contract on both branches. PR 707 widened the claim switch; PR 938 and PR 1204 changed the package afterwards.
- Why Blocking (Decision): a named conclusion of the report rests on it, that the 2026-11-17 design is a dead end and "the other line ... is what survived" (line 521). The surviving line contains PR 591's package and contract section. The CSV limitation is false.
- What is right in it: the watcher had not run live when PR 682 was written, and the rollback on 2026-11-20 happened. The wrong part is "was removed" as a lasting outcome.

### Medium

**M1. Sprint runner date is 2026-03-03, not 2026-03-02, and the file count is 11, not 13.** `evolution-report.md` lines 92 and 299; `milestone-evidence.csv` line 8; `findings/ironclaude-h1.md` lines 149, 280, 423, 449. PR 6 merged 2026-03-03T18:40:08Z. Graded Medium, not Blocking, because one day changes no conclusion.

**M2. "Broadly adopted" for the debate command rests on a count that cannot be reproduced.** CSV line 6; report lines 90 and 287. Section 5, item 2.

**M3. PR 5 did not ship the debate command.** Report lines 90 and 283 say "the adversarial debate command merges". PR 5 added its specification and planning records; no command or skill file for it. The status "broadly adopted" is dated from a specification.

**M4. "Tested on real work" on CSV line 18 covers reflect (PR 95), which has no dated run.** The research file grades it "merged". Report line 102 gives both pull requests "RW (small test sets)".

**M5. "Tested on real work" on CSV line 22 (PR monitor) has no dated run record.** Report lines 106 and 306 say "Its first run was on the pull request that built it". The support is a commit title.

**M6. "Tested on real work" on CSV line 66 (PRs 735, 736) rests on Coder issue 552, which is row 65.** Both pull requests are text and test changes.

**M7. "Broadly adopted" on CSV line 64 (run-evidence archive) counts saved folders, not use.** Report lines 144 and 544. The row says the archive is not known to have been read.

**M8. "59 follow by December 8" is one too many.** Report line 108. 59 bot-opened pin bumps merged in all, so 58 follow PR 91.

**M9. The `ironbelly` row of the second by-author table does not add up.** Report line 206: columns 587, 248, 1, 0, 3 sum to 839, printed total 857. The 18 Ironeye merges are in the total, while line 200 says Ironeye "is not in the table".

**M10. "Neither tagged tree contains the startup script" is false as written.** Report line 347; CSV lines 25 and 29. The script is in both trees at `scripts/startup.sh`. The conclusion (the tags do not contain a working startup) stands.

**M11. "Three open issues" (line 521) and "open issues 716, 717 and 718" (CSV line 62): issue 718 was closed as not planned on 2026-12-02.** Issues 716 and 717 are open.

### Note

**N1.** `v3.9` "sits on the head of PR 50" (line 323, CSV line 16): the pull request gained one more commit after the tag. "Sits on a commit of PR 50" is exact.
**N2.** Report line 303 says "The commit records that the gate 'organically caught ...'": the sentence is in PR 32's body.
**N3.** CSV line 10 says the 2026-03-13 push is "unverified" while its status is "promoted". The push job succeeded; the limitation can be dropped.
**N4.** CSV line 64 is dated 2026-11-20 and filed under project "Coder", but its source is IronClaude PR 711, merged 2026-11-22. The archive repository was created 2026-11-20.
**N5.** CSV line 37 names three pull requests (222, 349, 458); its URL column lists two (222, 458).
**N6.** Report line 59 says AIDev01 was "untouched since" July 2025; lines 71 and 351 give later fixes.
**N7.** Report line 136 dates the three names to 2026-11-05 with PR 377; `William` first appears on 2026-11-04 (PR 377), `Gundy` and `Philippe` on 2026-11-05 (PR 303). Line 513 has it right.
**N8.** The issue 2 quotation (line 52) silently corrects a triple "r" in the original ("interrrupted").
**N9.** Report line 186 mixes two reading times ("1,144" and "the other three hold 9"); the text says so.

## 7. What was checked and found correct

- Check 1: 14 of 17 IronClaude headline rows and 13 of 13 Coder headline rows confirmed on date, number, merged state and content.
- Check 2: `v3.9` is on a commit of an unmerged pull request, is on neither long-lived branch and has no release. The v2-m2 tag does not contain the startup fix (both fix pull requests fail the ancestor test). Issue 516 and issue 552 exist, are issues, carry the quoted sentences and the stated dates. PR 525 merged 2026-11-23. The November statement is labelled operating history throughout. The Orca orchestration commit is upstream's, dated 2026-04-28; IronOrca is a fork created 2026-10-27 with own pull requests from 2026-10-30.
- All 82 status values are in the allowed set.
- Check 3: January to November match exactly for both repositories (22 repository-months); December and the year are higher only by merges after the snapshot. The by-author CSV matches for every IronClaude and Coder cell through November.
- Quotations verified at their sources: issue 2 (two lines), issue 201, issue 331 (two), issue 339, issue 346, issue 980, issue 1094, issue 725, issue 1078, issue 1140, issue 1150; Coder issues 308, 450, 473, 516, 552, 566, 598; Coder PR 207 and PR 139 bodies; IronClaude PR 422, PR 432, PR 605, PR 682 and PR 700 bodies; the worker contract ("instruction text read by language-model sessions"); the technical reference ("no IronClaude hook enforces either rule for a supervised worker"); the review-loop findings file ("0 of 16 tasks after #329 reached 4 rounds"; "descriptive, not a natural experiment"); the saved rulings file ("X11 - All approved, none are used, no backup required"); the adversarial specification ("weeding out hallucinations and sycophantic agreement").
- Numbers verified: 186 merged pull requests between the 4.3.5 and 5.0.0 merges; no IronClaude merge from 2026-07-08 to 2026-09-11 and no Coder merge from 2026-08-04 to 2026-09-10; all 9 August Coder merges on 2026-08-03; 39 of 43 merges on 2026-11-26 into `integration`; 122 archive folders from four repositories; 128 of 129 archive commits by one name; 23 of 39 command files with an unattended section; `/sc:implement` has none; 16 of the June command files gone today (46 including the README; the report says 45 without it); 30 command files at the January baseline; 20 agents; 1 skill; release notes state six command-line groups, twelve commands and five skills for 6.0.0 and nine skills for 6.1.0; `master` has no tag after v6.1.0 and its package version is 6.1.0.
- Issues the report calls open are open: IronClaude 552, 716, 717, 725, 1078, 1138, 1140, 1142, 1150; Coder 516, 552, 566, 598.

## 8. VERDICT: FAIL

One Blocking finding (B1): the report states that the first coordinator handoff design (IronClaude PR 591) was removed on 2026-11-20 and is not what survived. PR 700 restored it the same day, and its package and contract section are on `master` and `integration` now. The false statement is in the report's reversal paragraph (line 521) and in the milestone file (line 58), and it supports the report's account of which coordinator line survived.

Eleven Medium findings and nine Notes are recorded above. The monthly counts, the release-versus-rollout checks other than PR 591, and the Coder and IronClaude headline dates are confirmed.

---

## 9. Second review

Reviewed: 2026-12-08T21:22Z to 21:27Z (UTC), review 2 of at most 3. Scope: only the corrections made after the first review, in `evolution-report.md` (as saved 21:20:50Z) and `milestone-evidence.csv` (as saved 21:19:40Z), plus the paragraph in Appendix A that describes the first review. The first review above is kept unchanged as the record.

Sources: GitHub on `IronbellyOrg/IronClaude` and `IronbellyOrg/Coder` (about 25 calls, including one fresh full Coder list at 21:23:11Z), the two local clones, and the project's own checker `findings/pr-data/check_deliverables.py`, which reports ALL CHECKS PASSED on the corrected files.

### Corrections

| # | Correction | Result | Evidence |
|---|---|---|---|
| 1 | B1, handoff design: deleted early on 2026-11-20 by PR 682, restored about fifteen hours later by PR 700, on both long-lived branches at the period end | confirmed | PR 682 merged 2026-11-20T00:02:36Z; at its commit the `issue_pipeline` folder has 0 files and the contract has no "Issue pipeline duties" section. PR 700 merged 15:07:32Z (15 hours 5 minutes later); at its commit the section is back. On `origin/master` (51f0c9a13) and `origin/integration` (f035e0541): `src/superclaude/cli/issue_pipeline/` has 16 files including `release.py`, the section heading is at line 424, rule WC-17 is present. PR 700's body: "This restores the `issue-pipeline` command group and its tests (Ryan's Plan A #584 and Plan B #591), `WORKER-CONTRACT.md` rule WC-17 and its 'Issue pipeline duties' section". Report line 526, timeline line 143, CSV lines 59 and 63 say this. PR 938 (2026-11-29) and PR 1204 (2026-12-04) did change the package later. |
| 2 | M1, sprint runner dated 2026-03-03 with 11 files | confirmed | PR 6 MERGED 2026-03-03T18:40:08Z (GitHub). 11 files under `src/superclaude/cli/sprint/` in its diff. Timeline line 92, beat 2 item 1 (line 302), CSV line 8 agree. |
| 3 | M2 and M3, debate row: no longer "broadly adopted"; PR 5 brought the specification; command file first on the main line 2026-02-22 | partly wrong | The status is now "merged" in the CSV (line 6) and the text says PR 5 carried the specification and planning records: right. The date is wrong in the same way the runner date was. Commit `ebdcc7086` ("First phase complete") is dated 2026-02-22T03:40:36Z and adds `src/superclaude/commands/adversarial.md` and the `sc-adversarial` skill; it is the first such commit, so the author date is right. But it sat on the branch of PR 6 and reached the main line with that pull request's merge on 2026-03-03T18:40:08Z. "First appears on the main line on 2026-02-22" is false under the report's own rule (line 13). See new finding R2-1. |
| 3b | Timeline line 90 still marks the debate row "BA" (broadly adopted) | still wrong | The CSV row is "merged" (line 6); the timeline's status letter says "BA (debate records in release plans first added in March; the count could not be reproduced ...)". The two files disagree, and rule 2 (line 21) says "Broadly adopted" appears only where a pattern was counted. Line 286 of beat 1 also still reads "On 2026-02-21 the adversarial debate command merged (pull 5)", which M3 corrected elsewhere. See R2-2. |
| 4 | M4, troubleshoot and reflect as two CSV rows; only troubleshoot "tested on real work" | confirmed | CSV lines 18 and 19; timeline line 102 reads "RW for troubleshoot ...; M for reflect". PR 70 merged 2026-05-21T12:08:18Z with the 6-case record; PR 95 merged 2026-05-27T15:31:48Z with none. |
| 5 | M5, PR monitor row now "merged" | confirmed | CSV line 23 "merged", limitation says no dated run record exists; timeline line 106 "M"; beat 2 item 8 (line 309) reworded to "suggests". |
| 6 | M6, PRs 735 and 736 row now "merged" | confirmed | CSV line 67 "merged"; the limitation points to Coder issue 552 for the dated record. |
| 7 | M7, run-evidence archive: "tested on real work", 2026-11-20 to 2026-11-22, project IronClaude | confirmed | CSV line 65. The archive repository's first commits are 2026-11-20T00:22:31Z to 00:22:51Z; PR 711 merged 2026-11-22T10:08:02Z. 122 folders counted in the first review. The limitation says what the count shows. Timeline line 144 keeps side "Both", which is fair (the material comes from four repositories). |
| 8 | M8, "58 more follow by December 8, 59 in all" | confirmed | Fresh Coder list: 59 merged pin bumps opened by `app/github-actions`, PR 91 (2026-06-18T19:02:11Z) to PR 601 (2026-12-08T20:31:42Z), so 58 after PR 91. Timeline line 108; line 599 "Each of the 59 IronClaude updates" is right. Three sampled were merged by a person (2 `ironbelly`, 1 `clayphi`) with no auto-merge. |
| 9 | M9, by-author section: six repositories, Ironeye as a column, "All accounts" row | confirmed | Recomputed from the by-author CSV: `ironbelly` 587 + 248 + 1 + 0 + 3 + 18 = 857; all seven account rows sum to their totals; "All accounts" 758 + 388 + 4 + 2 + 3 + 18 = 1,173. Saved lists: IronOrca 4, IronFlow 2, Ironbrain 3, Ironeye 18 (4 in October, 2 in November, 12 in December, all `ironbelly`). Lines 186, 200, 204 to 213 agree. |
| 10 | M10 and the two Coder tag rows: startup script at the repository root, outside the template; nothing invokes it | confirmed | At both tag commits `scripts/startup.sh` exists at the root and `templates/VSCode-AIDev02/` has no file named for it. The template's only start-time resource is `coder_script "dotfiles"` in `dotfiles.tf`, whose body does not call it; no `COPY` or `ADD` of it in the image file; the files that mention it are comments and documents. Report lines 350 and 635, CSV lines 26 and 31. |
| 11 | M11, issues 716 and 717 open at the period end, 718 closed 2026-12-02 | confirmed | GitHub: 716 open, 717 open, 718 closed with reason "not_planned" at 2026-12-02T18:10:17Z; all three are issues. Report line 524, CSV line 63. |
| 12 | N1, `v3.9` "sits on a commit of" PR 50 | partly done | Fixed at line 326 and CSV line 16. The table in section 6 (line 634) still says "The tagged commit is the head of a pull request". Same sentence, two places, one corrected. See R2-3. |
| 12 | N3, 2026-03-13 limitation: "the release job of that day succeeded" | confirmed | CSV line 10. Round 1: run 23058933152, `push_templates` job "success", 16:05:44Z to 16:07:48Z. |
| 12 | N6, AIDev01 "received four small fixes in 2026 and no other change" | confirmed | Five commits touch `templates/VSCode-AIDev01/` on `main` in 2026, in four changes: the provider pin (direct push, 2026-03-13), a markdownlint auto-fix (PR 53, 2026-05-29), the token leak fix (PR 180, two commits, 2026-09-19), and a one-line Dockerfile change (PR 454, 2026-11-05). "Four" counts changes, not commits. |
| 12 | N7, names dated November 4 and 5 with PRs 377 and 303 | confirmed | Timeline line 136 and line 516. Round 1: `William` first on 2026-11-04 (PR 377's content), `Gundy` and `Philippe` on 2026-11-05 (PR 303). |
| 13 | Appendix A, "How it was checked", states the first review fairly | confirmed | One blocking finding, 11 Medium, 9 Notes, 27 of 30 headline rows confirmed, the 146 promotions, three small repositories and about 30 quotations not checked: all equal the first review (sections 2, 6 and 8 above). The verdict and its cause are stated correctly. |

### New defects introduced by the corrections

**R2-1 (Medium). The debate command's "first appears on the main line on 2026-02-22" is a branch date, not a main-line date.** `evolution-report.md` line 90 and `milestone-evidence.csv` line 6. Commit `ebdcc7086` is dated 2026-02-22T03:40:36Z and is the first commit that adds `src/superclaude/commands/adversarial.md` and the `sc-adversarial` skill, so the author date is right. It is the first commit of pull request 6 and reached `master` with that pull request's merge at 2026-03-03T18:40:08Z. The same sentence type was the M1 defect for the runner. Correct wording: "the command file was written on a branch on 2026-02-22 and reached the main line with pull 6 on 2026-03-03".

**R2-2 (Medium). The timeline still marks the debate row "BA" and beat 1 still says the command merged on 2026-02-21.** `evolution-report.md` line 90 (status "BA (debate records in release plans first added in March; the count could not be reproduced by the reviewer ...)") against `milestone-evidence.csv` line 6 ("merged"), and line 286 ("On 2026-02-21 the adversarial debate command merged (pull 5)"). M2 and M3 were corrected in the CSV and in the row's text but not in its status letter or in beat 1. Under the report's own rule 2, "broadly adopted" needs a counted pattern, and the count is now stated to be unreproducible.

**R2-3 (Note). The `v3.9` "head of a pull request" sentence was corrected in one of two places.** Line 634 still has it; line 326 and CSV line 16 are corrected.

**R2-4 (Note). CSV line 59's source column lists PR 591 and PR 700 but not PR 682, which the limitation names.**

No correction introduced a blocking defect.

### Second verdict

The blocking finding B1 is closed: the report and the milestone file now state the deletion and the same-day restoration, and that the package and contract section are on both branches at the period end. Of the 11 Medium findings, 10 are corrected as asked; M2 and M3 are corrected in the milestone file and in the timeline row's text, but the timeline row keeps the "BA" status and beat 1 keeps the old sentence, and the new date in that row is a branch date (R2-1, R2-2, both Medium). These are new or leftover Medium findings and do not block under the grading rule.

SECOND VERDICT: PASS
