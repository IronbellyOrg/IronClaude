# Issue 799: changes from orig to new

- Added at the top: the "Updated 2026-12-03 (owner ruling, C-items review): shrunk to its smallest version." block with the kept scope, the dropped parts with reasons and a pointer to `.dev/issuecleanup/c-items-review-20261203/`.
- "Done when" intro sentence: "The text is copied unchanged from #716." changed to say the text was shrunk on 2026-12-03 and the dropped lines are kept below.
- "What to build" rewritten: the agent (not a new worker) starts round n on `issue-<N>-r<n>` from the current base, merged branch untouched, written into the Not-done duty of `WORKER-CONTRACT.md`. Removed "the coordinator starts the new worker ... only after the old worker is final and its terminal released".
- S07-F33 rewritten: the existing worktree check also refuses on tracked changes shown by `git status --porcelain --untracked-files=no`; the fresh-branch half moved into "What to build".
- S07-F35 rewritten: `worktree_unusable` names the existing failed check, `replan_failed` names the agent's failed or blocked result after its own `/sc:workflow`; option A recording stated. Removed "as well as the three existing stops" and "Make `handback` return". Both exact `HANDBACK STOPPED` lines kept unchanged.
- "Done when" and its two "also" lines replaced by one line: the duty names both stops and the branch clause, and one contract test in `tests/skills/test_worker_contract.py` pins them.
- Kept unchanged: research and debate results, Watch out lines, the owner ruling note of 2026-12-03 (option A), Related items, What was tried, Relevant files and links, Pick-up note.
- Added heading "## Dropped by the 2026-12-03 review" holding the five removed lines (old What to build, old S07-F35 phrase, old Done when and its two "also" lines), each with a one-line reason.
- No headings removed or renamed; the issue had no template HTML comment markers.
