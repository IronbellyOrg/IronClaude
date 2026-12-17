## Replaced by the Review Panel parent #992 (2026-12-01)

The work this issue tracked now lives in **#992** ("Review Panel: one re-usable panel for spec-panel, reflect and workflow"). The parent holds one ordered list of 14 sub-issues (RP-1 to RP-14, run one at a time, each with a test or checklist gate) and 12 owner decision cards in its first comment. #550 has been moved from this issue to #992 (nothing was written on #550 itself).

**Where every item of this issue went**

| Item here | Where it is now |
|---|---|
| AC1 run-2 report | Done: PR #581 |
| AC2 run-1 and run-2 compared and merged | Done, status partial (14 open points, 7 high-severity invariants): PR #581 |
| AC3 unification plan | #1001 (RP-4, a decision record with a plan review gate) |
| AC4 tasklist branch merged | Done: PR #873 |
| AC4 research branch (13 `ironbelly/shadow-runs` commits not in `integration`) | Accounting in #997 (RP-1), final check in #1011 (RP-14) |
| AC5 new unification worktree, AC6 old worktrees deleted, AC8 close condition | #1011 (RP-14). These stay the owner's own rules; card D11 on #992 asks whether a standing worktree is still wanted |
| AC7 sub-issue link | Done (#550, now under #992) |
| AC7 inventory, P5 fold in and re-test | Inventory in #1000 (RP-3); fold in and re-test in #1010 (RP-13) |
| P2 no-regression gates | Rewritten as gate G-A in #997: contract 1.9.0 with the recorded 1.8.0 fixtures still passing `panel_lint`, and 38 verdict tests |
| Thin reflect module | #1007 (RP-10, opt-in `panel` engine) |
| Thin workflow module | #1008 (RP-11, through reflect, card D2) |
| Spec review module | #1002, #1003, #1004 (finding model, spec-panel loop, stoprule commit) |
| PR review module (later) | Out of scope on #992 (no code, no owner yet) |
| P4 branch names and stacked PRs | Card D11 (branch names); stacked PRs dropped, because the sub-issues run one at a time from `integration` |

**Dropped as stale** (do not restore from this body): the "reflect contract 1.8.0 byte-identical" gate (the contract is 1.9.0), the "36-test" verdict count (38 today), "merge to `master`" (PRs go to `integration` since PR #824), the thin tasklist module (the tasklist command family was retired in PRs #632 and #633), and the run-2 pin to `6c0984326` (both commits are in `master`).

**Why this issue stays open.** AC8 is the owner's own close rule ("close only when the new worktree exists and both old worktrees are finished and deleted"), so this issue is not fully superseded yet. It closes when #1011 closes, unless the owner answers card D9 on #992 differently.

Evidence for the mapping: the 2026-12-01 status comment above, and the parent's "Relevant files and links" section.
