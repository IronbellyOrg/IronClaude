## Accuracy check for #718

**Verdict:** out_of_date

Checked against `origin/integration` at 6cc2e8291, and the pull requests merged since the issue was opened (120, list truncated: no).

The core of the issue still stands: the work-report skill is not on the default branch and none of D1 to D4 is built. What is out of date is the surrounding status: owner decisions now hold D1/D2 and drop D3/D4, several referenced issues and PRs changed state, and the "local, not pushed" plan files are now on the default branch.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "Nothing here is built." | still true | `ls src/superclaude/skills` has no report skill; `git ls-tree` of `origin/integration` finds no `agent-work-report` file outside `.dev/tasks/to-do/TASK-TECHREF-observer-sweep-dashboard-20261120-040203/` research text. None of the 120 merged PRs in scout.md restores the skill or touches report-entry rendering. |
| 2 | "the daily pipeline and `exclude.py` live in the removed skill (SPEC.md:758)" / "D1 and D2 cannot be built until the skill is restored" | still true | PR #700 (merged 2026-11-20T15:07:32Z, commit 471f10511) removed the skill. Archive tag `archive/pr-684-agent-work-report` exists on origin and peels to d7d645dddd (the PR 684 merge). `grep exclude.py` in `src/` finds nothing. `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:758` is the PR 700 row in Appendix B and says the skill is removed. |
| 3 | D1: "The daily report run leaves out every issue that has a living-report entry" | still true, on hold | Owner comment 2026-11-22 (issuecomment-7078226256): D1/D2 on hold with the parked tool. Restart triggers and the restore plan are in #720 (OPEN). Safety gate is #719 (OPEN). |
| 4 | D2: "Show, in each report entry, the human assignee and links ... that open in Orca" | still true, on hold, and depends on #716 C14 | Same owner comment. The 2026-11-24 backlog comment says D2 should display the single record #716 C14/C8 produce, not a second writer. `superclaude orchestrator report-entry` does not exist: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037` probes it and escalates `why=surface_absent`; `refs/settle.md:99` (U1) says it does not exist in this repository. |
| 5 | D3: "The owner records where the report session and its state ... live" | changed: not being pursued | Owner comment 2026-11-22: "D3 ... and D4 ... are not being pursued." The 2026-11-24 backlog comment confirms D3/D4 stay unpursued unless the owner changes scope. The earlier request in #720 for D3/D4 answers is overridden by this later decision. |
| 6 | D3 watch-out: the shipped report holds `"person": "clayphi"` and serves its whole state folder (FR-46, SPEC:257; techref:799) | still true as text, moot in code | `SPEC.md:257` is FR-46 as quoted. Techref line 799 describes the `http.server 8765` writes. The code is not on the default branch (`grep 8765 src/` finds only unrelated sweep text), so the security finding is only reachable through a restore (#719 OPEN). |
| 7 | D4: "the copy in the IronFlow repo is updated to match" / "UNVERIFIED which repo and files" | changed: not being pursued; still UNVERIFIED | Owner comment 2026-11-22. No file in this checkout reads the IronFlow copy; nothing was checked in that repo (out of scope for this read-only job). |
| 8 | "Related existing issues: #409 (TUI dashboard), #706 (observer follow-up, sub-issue of 409)" | still true | #409 OPEN, #706 OPEN (checked with `gh issue view`). Observer code exists: `src/superclaude/cli/observe/` and PRs #503, #514, #577, #586, #592, #598, #708, #730 (all merged, `(#409)`). |
| 9 | "Sister issues of this split: coordinator #716, watcher #717, TUI dashboard #718." | still true | #716 OPEN, #717 OPEN, both titled as in the issue. #716 gained a comment on 2026-11-24 that #809 was merged into it. |
| 10 | "#444 (coordinator or sub-orchestrator evaluation), #450 (watcher rollout), #665 (21 Medium findings in the 655 plan)" | changed | #444, #450 and #665 are CLOSED. |
| 11 | "#698 and #699 come from the same review work" | changed | #698 and #699 are CLOSED. PR #938 (merged 2026-11-29) fixed the release-worker approval checks (#698). |
| 12 | "Issue 655 (...) was split into its 14 sections" and the source design "#655" | changed | #655 is CLOSED (not planned, 2026-11-23, per the 2026-11-24 backlog comment); the closure keeps uncovered features in #716/#717/#718. PR #729 (merged 2026-11-23) records that the merged watcher design wins. |
| 13 | "Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701)" | still true | #697 CLOSED unmerged (mergedAt null); #701 MERGED 2026-11-20T16:53:33Z; #700 MERGED. #686 CLOSED unmerged. #684 MERGED 2026-11-20T02:01:07Z. |
| 14 | "Current plan (local files, not pushed): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, `DECISIONS.md`, `debates/*/VERDICT.md`, `spec/FOLLOW-UPS.md`" | changed: now on the default branch | `git ls-tree origin/integration` lists `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md`, `spec/SPEC.md`, `spec/FOLLOW-UPS.md` and `techref/OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md`. All four also exist in this worktree. The directory also holds `debates/`. |
| 15 | "DECISIONS.md (43 recorded decisions)" | Not known yet | The file has 982 lines and 16 distinct `| D<n>` table rows by a simple pattern; the 42 vs 43 count (an owner note says 42 debated) was not reconciled. |
| 16 | "Per-section analysis ... (local files, not pushed): `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md`" | still true locally | `.dev/implement/reference-our-research-a-3463b8ef/sections/` exists in this worktree (section-01.md to section-03.md seen in a head listing; 14 not individually counted). Not confirmed as tracked on `origin/integration`. |
| 17 | techref lines cited as "TECHREF:809", "TECHREF:823", "TECHREF:891", "TECHREF:841", "TECHREF:1235" | still true for 809, 823, 799; 891 now reads differently | Line 809 is the `exclude.py` bullet; 823 is "Daily report phased out for the living report (owner ruling 1) | designed; code still runs the daily pipeline". Line 891 today starts "`integration-gaps.md` items now: ..." and the "6 deep links (no click-to-open)" quote was not found on that line. Lines 841 and 1235 were not re-read. Treat the line numbers as drifted. |
| 18 | "The full findings file ... is part of PR 861" (owner comment 2026-11-26) | changed | PR #861 is CLOSED, not merged. The link is a commit-pinned blob (05ef7aac), so it still resolves only if that commit stays reachable on GitHub. |
| 19 | "Do not start an item before the stage of the current plan that it extends has landed" (S16 observability) | still true | Plan "SPEC.md" stages are not built (SPEC.md:65 says the coordinator is design text). No coordinator command or `report-entry` exists in `src/`. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #700 | Rollback of PRs 681, 682, 684 (removes the report skill and tests) | removed `agent-work-report` skill; `docs/designs/orchestrator.md` | Root cause of the parked state; D1/D2 need an owner-approved restore (#720). |
| #701 | Repair worker-contract gaps after #700 | worker contract | No report restoration. |
| #729 | docs(issue-watcher): record R38, comparison with issue 655 | `.dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md` | Keeps #716/#717/#718 as the home of 655's uncovered features. |
| #730 | docs(observe): keep research package and redesign spec for #409 and #606 | `.dev/brainstorms/20261108-132433-orca-observer-mvp/...` | Observer work stays in #409/#706, not here. |
| #708 | docs(observe): user guides for the observer dashboard and orchestrator mode (#409) | observer docs | Related display work only. |
| #840 | docs(dev): record that longer conversations stay in the coordinator (issue 727) | `.dev/brainstorms/20261122-release-pipeline-bmad-ironclaude/PIPELINE-RECORD.md` (+3) | Dashboard-goal context; no D1 to D4 effect. |
| #861 | Round of issue-cleanup findings (CLOSED, not merged) | `.dev/issuecleanup/g5/718/findings.md` | The owner's pointer comment names it; the PR itself is closed. |
| #938 | fix(issue-pipeline): release-worker needs a live approval row (#698) | issue pipeline | Resolves #698, named in this issue as a sibling follow-up. |

No other merged PR in scout.md restores the report skill or changes a report-entry writer.

<!-- sc:issue:accuracy-check -->
