# Fix log for the Review Panel issue drafts (task 2)

Date: 2026-12-01. Folder D: /home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task2/drafts/

## Findings applied

| Finding | Files changed |
|---|---|
| B1 | parent-body.md (Quick reference close rule, Part A item 3 close rule, risk 16), parent-cards-comment.md (cards D3, D7, D8), rp-10-body.md (N2, What was tried), rp-13-body.md (N2, third Done-when box). The two parent copies of the close rule are identical (checked with a string compare). |
| B2 | rp-10-body.md (Pick-up re-check 3) |
| M1 | No file change; the orchestrator records the accepted deviation (Done when starts after character 20,000; the Quick reference copy of the close rule is inside the window and equals Part A item 3) |
| M2 | rp-04-body.md (re-check 3 requires D1, D4, D5; D11 may be provisional; duplicate sentence removed in the D11 status cell) |
| M3 | rp-14-body.md (re-check 3 requires D11 only; D9 decides what happens to #549 after RP-14 closes) |
| M4 | All files with tables (script: every bare `\|` inside a backtick span on a table row became `\|`). Checked afterwards: every table row has the same column count as its header, in all 20 files. Extra: parent F11 now reads `grep -nE "sync-dev\|verify-sync"` so the rendered pipe is a real regex alternation. |
| M5 | rp-01 to rp-14 (shell spans now use `NUM_PARENT` and `NUM_RPn`). Left unchanged on purpose: the explanatory span "links `#RP1` to `#RP14`" in parent-cards-comment.md line 9, which is not a shell command. |
| M6 | parent-body.md index (D7-d, D8-d, D11-d, D12-d); rp-04 (D11-d), rp-09 (D12-d), rp-10 (D7-d, D8-d), rp-13 (D7-d, D8-d), rp-14 (D11-d). Cards comment already had them; D7-b, D7-c, D8 wait line also updated for B1. |
| M7 | parent-cards-comment.md (card D7 "Needs first") |
| M8 | parent-cards-comment.md (intro "S1 to S4"; D9 premise 2 cites S4). Checked against the settled table: S1 template, S2 #550 move, S3 write limit, S4 close only if fully superseded. D10's use of S2 is correct and unchanged. |
| M9 | comment-487.md; parent-body.md (Out of scope and the #487 row of the related table) |
| M10 | rp-01 to rp-14 (one bullet at the end of the Case bans list in the Pick-up note) |
| N1 | parent-body.md |
| N2 | Not applied (title file is not in the named list; confirm the title at filing) |
| N3 | rp-06-body.md, rp-12-body.md, rp-14-body.md (one Done-when box each) |
| N4 | parent-body.md (G-Q line; related table rows for #346, #488, PR #519 as context only) |
| N5 | parent-cards-comment.md (card D6 "17, 23, 38 and 40") |
| N6, N9 | No change asked |
| N7 | rp-01 to rp-14 ("Rejected" line) |
| N8 | parent-body.md (TL;DR cut to 4 sentences; section 3 stoprule wording), parent-cards-comment.md (card D1), rp-05-body.md (TL;DR) |

## Character counts (`wc -m`)

| File | Characters |
|---|---|
| parent-body.md | 61,092 (limit 64,000) |
| parent-cards-comment.md | 37,871 |
| comment-549.md | 2,713 |
| comment-520.md | 2,598 |
| comment-487.md | 2,189 |
| rp-01-body.md | 10,656 |
| rp-02-body.md | 9,740 |
| rp-03-body.md | 9,608 |
| rp-04-body.md | 12,286 |
| rp-05-body.md | 11,358 |
| rp-06-body.md | 9,313 |
| rp-07-body.md | 10,725 |
| rp-08-body.md | 10,293 |
| rp-09-body.md | 9,453 |
| rp-10-body.md | 11,910 |
| rp-11-body.md | 9,636 |
| rp-12-body.md | 9,884 |
| rp-13-body.md | 11,143 |
| rp-14-body.md | 10,373 |

Checks run after the edits: no em dash or en dash, no `{{`, no `sc:issue:claim`, no `sc:issue:accuracy-check`, no SuperClaude-Org in any draft; closing markers are still last in the parent, the cards comment and every child.
