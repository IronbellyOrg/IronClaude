Issue 799, changes from 799-orig2.md to 799-new2.md (owner ruling 2026-12-03: option A):

1. "Also in this item", S07-F35 line: replaced "return a named stop and write an entry line for a failed re-plan and for an unusable worktree" with a named stop for each case (`replan_failed`, `worktree_unusable`), written as one line in the coordinator's run note and sent to the person in chat, no worker started. Added the two exact line formats:
   - `HANDBACK STOPPED issue=<N> pr=<PR> round=<n> why=replan_failed: /sc:workflow --plan --remaining failed; no worker started`
   - `HANDBACK STOPPED issue=<N> pr=<PR> round=<n> why=worktree_unusable: the issue's worktree is missing or not clean; no worker started`
   "as well as the three existing stops" is kept.
2. "Done when", the failing re-plan and missing worktree test line (covers both stops): "each ends with a stop reason and one escalation line in the issue's entry, no worker started" became "each ends with the stop line in the run note and a message to the person, no worker started".
3. Added one dated note after "Watch out": records the 2026-12-03 owner ruling (entry gone since issues 720 and 795 closed not planned on 2026-12-02; stop recorded in the run note and chat, no entry line, no GitHub write) and says the stop names `replan_failed` and `worktree_unusable` go into `WORKER-CONTRACT.md` when the item is built.

Kept unchanged: branch `issue-<N>-r<n>`, the tracked-only check, the other tests, every heading and every other line. The line "The text is copied unchanged from #716" is kept as instructed, although C18 now differs from the 716 copy. The body has no HTML comment markers.
