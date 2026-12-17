# Task 2 result: Review Panel parent issue and sub-issues

Task: task_e0874da52008 (dispatch ctx_fd651d93dcd3). Repo: IronbellyOrg/IronClaude. Date: 2026-12-01.

## Summary

One new parent issue, https://github.com/IronbellyOrg/IronClaude/issues/992, now holds the whole Review Panel programme from #549, #520 and #487. It has 14 new sub-issues (RP-1 to RP-14) that run in a fixed order (each blocked by the one before it), plus #550, which was moved under it. Its first comment holds 12 owner decision cards (D1 to D12, all OPEN). #520 was fully superseded and is closed as not planned. #549 stays open, because its own close rule (AC8) is the owner's and is pending; it closes when RP-14 closes (card D9). #487 stays open as a sibling track. Each of the three old issues got a comment that maps every item to its new place.

## Brainstorm (how the shape was chosen)

- Run: `/sc:brainstorm` (Skill `sc:brainstorm` then `sc:brainstorm-protocol`), depth standard, 3 proposals (opus:scribe, sonnet:analyzer, haiku:architect), adversarial debate through `sc-adversarial-protocol`.
- Output folder: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/`
  - `seed-brief.md`, `merged-requirements.md` (the result carried out here), `return-contract.yaml`
  - `adversarial/merged-output.md`; `adversarial/adversarial/` holds the three variants, `diff-analysis.md`, round 1 and round 2 statements, `convergence-tally.md`, `invariant-probe.md`, `debate-transcript.md`, `scoring-pass1.md`, `scoring-pass2.md`, `base-selection.md`, `refactor-plan.md` (r3) with reviews r1 (FAIL), r2 (FAIL), r3 (PASS), `merge-log.md`, `return-contract.yaml`.
- Result: convergence 96% (81 of 84 points); base Variant A (score 0.928 against B 0.878 and C 0.796, tiebreak by debate points 36 to 19). The invariant probe blocked convergence on five HIGH items; each became a required change in the refactor plan:
  - #550 cannot be claimed without writing on it, so a new inventory child does its work.
  - The parent close rule excludes #550.
  - Gate G-A starts with `make sync-dev`, because `make verify-sync` alone fails on a clean checkout.
  - #549 stays open under its owner-set rule.
  - The workflow card and the reflect default card are made consistent.
  Adversarial status is partial for that reason, and the brainstorm route is PASS.
- Working notes: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task2/notes.md`. Drafts and their reviews: `task2/drafts/`, `task2/drafts-review.md` (FAIL, 2 blocking), `task2/drafts-fixlog.md`, `task2/drafts-review-r2.md` (PASS). Exact filed texts: `task2/filed/*.final.md`; issue numbers and ids: `task2/filed/numbers.txt`.

## Issues created

All are on IronbellyOrg/IronClaude, with no labels and no assignees. Every RP issue is a GitHub sub-issue of #992, in this order. Each one from RP-2 on has a GitHub "blocked by" link on the one before it, so `/sc:issue --claim` refuses an out-of-order claim.

| Step | Issue | Title | Blocked by |
|---|---|---|---|
| Parent | https://github.com/IronbellyOrg/IronClaude/issues/992 | Review Panel: one re-usable panel for spec-panel, reflect and workflow (unifies #549 and #520) | none |
| Cards | https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557 | Decision cards D1 to D12 (first comment on #992) | n/a |
| RP-1 | https://github.com/IronbellyOrg/IronClaude/issues/997 | [Review Panel RP-1] Baseline gate suite and evidence accounting | none |
| RP-2 | https://github.com/IronbellyOrg/IronClaude/issues/998 | [Review Panel RP-2] Caller map, entry-point document and "ledger" glossary | #997 |
| RP-3 | https://github.com/IronbellyOrg/IronClaude/issues/1000 | [Review Panel RP-3] Tasklist experiment inventory | #998 |
| RP-4 | https://github.com/IronbellyOrg/IronClaude/issues/1001 | [Review Panel RP-4] Unification plan (decision record) | #1000 |
| RP-5 | https://github.com/IronbellyOrg/IronClaude/issues/1002 | [Review Panel RP-5] One shared finding model in code | #1001 |
| RP-6 | https://github.com/IronbellyOrg/IronClaude/issues/1003 | [Review Panel RP-6] Spec-panel prose folds and end-to-end loop test | #1002 |
| RP-7 | https://github.com/IronbellyOrg/IronClaude/issues/1004 | [Review Panel RP-7] Commit stoprule into the repo | #1003 |
| RP-8 | https://github.com/IronbellyOrg/IronClaude/issues/1005 | [Review Panel RP-8] One Fable/Tier 0 check for every panel template | #1004 |
| RP-9 | https://github.com/IronbellyOrg/IronClaude/issues/1006 | [Review Panel RP-9] Shared telemetry record | #1005 |
| RP-10 | https://github.com/IronbellyOrg/IronClaude/issues/1007 | [Review Panel RP-10] Reflect `panel` engine, opt-in | #1006 |
| RP-11 | https://github.com/IronbellyOrg/IronClaude/issues/1008 | [Review Panel RP-11] Workflow reach | #1007 |
| RP-12 | https://github.com/IronbellyOrg/IronClaude/issues/1009 | [Review Panel RP-12] Cross-caller integration check and final caller document | #1008 |
| RP-13 | https://github.com/IronbellyOrg/IronClaude/issues/1010 | [Review Panel RP-13] Fold in and re-test proven designs | #1009 |
| RP-14 | https://github.com/IronbellyOrg/IronClaude/issues/1011 | [Review Panel RP-14] Closeout of #549 transition items | #1010 |

Gates in brief (full text in each issue's "Done when"):
- Every code step runs gate G-A: `make sync-dev`, `make verify-sync`, `make lint`, the review, reflect, spec-panel and workflow pytest set, and at least 38 verdict tests.
- RP-4 ends with a plan review (Gate P).
- RP-5 and RP-10 add the reflect contract check (G-contract).
- RP-12 is the cross-caller integration check.
- RP-13 ends with the quality re-test G-Q2, or closes "none proven".
- RP-14 ends with a closeout checklist (Gate C).

## Issues edited, moved, commented or closed

| Issue | What was done | URL |
|---|---|---|
| #992 (parent) | Created with placeholders, then its body was edited to the real child numbers. The cards comment was posted first, then edited to the real numbers. It has exactly 1 comment. | https://github.com/IronbellyOrg/IronClaude/issues/992 |
| #997 to #1011 | Created, then each body was edited to the real sibling numbers. Each one was linked as a sub-issue of #992 and got its blocked-by link. | see table above |
| #550 | **Moved**: removed from #549's sub-issue list (`DELETE .../issues/549/sub_issue`) and added to #992's (`POST .../issues/992/sub_issues`). Its parent now reads #992 and #549 has 0 sub-issues. Nothing was written on #550 itself: no body edit, no comment, no close. | https://github.com/IronbellyOrg/IronClaude/issues/550 |
| #549 | Comment that maps every item to its new place. #550 was removed from its sub-issue list. **Left OPEN**: AC8 is the owner's own close rule, so #549 is not fully superseded. It closes when RP-14 closes (card D9-b, the agents' pick). | https://github.com/IronbellyOrg/IronClaude/issues/549#issuecomment-7305216271 |
| #520 | Comment that maps every acceptance criterion, then **closed as not planned** (fully superseded; its close rule moves to #992). | https://github.com/IronbellyOrg/IronClaude/issues/520#issuecomment-7305216779 |
| #487 | Comment: a sibling track. The Fable check moves to RP-8 and the shared telemetry record to RP-9; everything else stays here, and the headless-Claude question is card D8. **Left OPEN.** | https://github.com/IronbellyOrg/IronClaude/issues/487#issuecomment-7305217304 |
| #992, #1001, #1002, #1004 (after filing, 2026-12-01) | Card D1 answered by the owner in chat ("D1-a and add a note"). On #992: the body got settled row S9, the decision counts became 11 open and 1 answered, and the D1 index row was marked answered; card D1 in the first comment was marked `ANSWERED: D1-a` with the scope. On RP-4 #1001, RP-5 #1002 and RP-7 #1004: each D1 row was marked answered. Every edit was checked first against the live text and read back identical. Evidence note: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/findings-v1-v2-cycles.md` (sections 7 and 9). | https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557 |

Every comment was read back from GitHub and matched its file byte for byte. No other issue was written. #877, #733, #734, #878, #890, #731, #489, #531 and #552 are only mentioned in the new bodies, which makes GitHub add an automatic cross-reference to their timelines. That is not a comment and not a dependency edge.

## Owner answers used

Both came through the coordinator's `ask` replies on 2026-12-01.
1. Template choice A: the parent uses issue 921 Full (body plus a decision-cards first comment), and every sub-issue uses 921 Standard. Rule 10's mechanics apply: copy the template, fill it, then `gh issue create --repo IronbellyOrg/IronClaude --body-file`.
2. Issue 550 choice A: move #550 under the new parent, do not edit its body or comment on it, and record the move here.

## Checks run

- Template checks on every filed text:
  - closing markers are last;
  - the cards comment starts with `## 🗳️ Decision cards D1 to D12`;
  - no em or en dashes, no `{{` tokens and no forbidden marker strings;
  - no upstream repository name;
  - sizes fit: parent 61,099 characters, cards 37,879, children 9,301 to 12,253, all under 65,536.
- Independent draft review: r1 FAIL on two blocking defects (B1, a card D8-b close that the close rule did not allow; B2, RP-10 demanding D7 and D8 under every engine answer). Both were fixed, and r2 PASS. The reviewer re-ran about 55 fact checks and found none wrong.
- Live state after filing:
  - all 14 children have parent #992;
  - the blocked-by chain is 997, 998, 1000, 1001 and so on through 1011;
  - #992's sub-issue list is 997 to 1011 then 550;
  - #520 is CLOSED with reason NOT_PLANNED;
  - #549, #487, #550 and #992 are OPEN.

## Not verified and known gaps

- **Accepted deviation (draft review M1):** in the parent, "## Done when" starts after character 20,000 (byte 43,151), because the 921 Full order puts it late. `/sc:closeout` reads only the first 20,000 characters. The full close rule (a) to (e) is repeated word for word in the Quick reference, inside that window.
- **Known gap carried from the merge:** under card D3-b with D7 b or c, the quality eval G-Q1 has no host. The filed close rule and RP-10 (#1007) close RP-10 with the default left at `legacy` in that case. A D8-b answer was added to the same rule after draft review r1.
- **No tests were run.** Whether gate G-A passes today is unknown until RP-1 (#997) records it. The invariant probe ran `make verify-sync` alone and got exit 2, which is why G-A now starts with `make sync-dev`.
- **Volatile facts:** facts in the bodies were read against `origin/integration` at `a84c7af6f`, and it had moved to `488b1dda8` by filing time. The bodies mark these facts volatile and tell claimers to re-check them.
- **Unverified by the sources:** the 13 `ironbelly/shadow-runs` commit fates; #890's claims; the source of the stoprule report fixture for RP-5; whether stoprule's own tests exist; the PR that added the AC2 escalation.
- **Brainstorm token budget:** the skill's 1.25x token stop line was not enforced (about 4.3 million subagent tokens against a 54,000 estimate). This is recorded in the brainstorm return contract.
- **Write order:** the plan's write-order step 3 posted the cards comment before the children existed, and the comment was edited once afterwards to fill in their numbers.

## 2026-12-01: Task 3, enacting D1-a with the owner's condition (stopped before posting)

- **Goal:** create four "[Review Engine]" follow-ups (code review with `ledger/2`, Decide's engine edits, debate as a merge strategy, parser consolidation), add convergence work to #1001, #1002, #1006 and #1009, update #992's S9 row, out-of-scope line and check line, and post one #992 comment.
- **Result: nothing was written to GitHub.** Independent reviews r1, r2 and r3 each returned FAIL (1, 1 and 2 blocking findings). The owner's go allows at most 3 reviews, so the writes were not started.
- **Drafts:** all fixes, including those for r3, are on disk in `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task3/drafts/`; the r3 fixes have not been reviewed.
- **Full record:** `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task3/record.md` (facts verified, duplicate search, each review's findings and fixes, what is not verified). Reviews: `task3/review-r1.md`, `review-r2.md`, `review-r3.md`.

## 2026-12-01 (later): Task 3 posted after review 4

The owner answered "yes." to a fourth review with posting on PASS. Review 4 (`task3/review-r4.md`) passed with 0 blocking findings. Written, each after a fresh live read and read back afterwards:

| Issue | What | URL |
|---|---|---|
| F1 (new) | [Review Engine] Phase 2: code review on the shared finding core, with a file-aware ledger (ledger/2); blocked by #1009 | https://github.com/IronbellyOrg/IronClaude/issues/1040 |
| F2 (new) | [Review Engine] Decide as a required engine module: decide lens and shared hard-fail citation check; blocked by #1002 | https://github.com/IronbellyOrg/IronClaude/issues/1041 |
| F3 (new) | [Review Engine] Adversarial debate as an engine merge strategy; blocked by #1009 | https://github.com/IronbellyOrg/IronClaude/issues/1042 |
| F4 (new) | [Review Engine] Parser consolidation: one findings parser, reflect fields as a core-format extension; blocked by #1002 | https://github.com/IronbellyOrg/IronClaude/issues/1043 |
| #1001 RP-4 | Goal G6 Convergence section, Gate P part 3 | https://github.com/IronbellyOrg/IronClaude/issues/1001 |
| #1002 RP-5 | G4 shared citation check in the core, G5 the 4 rule differences with a test each | https://github.com/IronbellyOrg/IronClaude/issues/1002 |
| #1006 RP-9 | G3 telemetry names format, parser and ledger schema | https://github.com/IronbellyOrg/IronClaude/issues/1006 |
| #1009 RP-12 | G4 both callers parse through the core and obey the grading statement | https://github.com/IronbellyOrg/IronClaude/issues/1009 |
| #992 body | S9 condition, out-of-scope line links #1040 to #1043, check line updated; counts still 11 open, 1 answered | https://github.com/IronbellyOrg/IronClaude/issues/992 |
| #992 comment | "Why D1-a carries a condition" | https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7327451647 |

Not verified: the post-PASS Medium fixes were not re-reviewed; the new issues follow the older 921 Standard text, not the template shipped at 21:19 UTC (PR #1032).
