/model claude-gw-tier1b

# Next steps for #1000

Plan boundary: after step 1
Stage: research
Level: full submit

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:research "Inventory of the tasklist review panel experiments after commit 6c0984326 in this repository: for each experiment name, evidence path (or lost), and whether it is proven, not proven or untested; read the evidence files under .dev/eval-workspaces/tasklist-review-panel/ and .dev/research/346-review-loop-experiments/ on origin/integration; cite every claim to a file" --depth standard`
   - Input: `@.dev/issues/1000/issue-summary.md` and `@.dev/issues/1000/accuracy-check.md`
   - This research is internal: read the repository, not the web. External search is not needed.
2. Write the inventory the issue asks for to the one allowed file `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md` (one row per experiment: evidence path that exists or is marked lost, and one class: proven, not proven or untested; Recipe Ledger and Sweep Sheet recorded as not adopted; carry the corrected-recall and lost-input caveats of issues 890 and RP-1). Touch no other product file. Check every path with `test -e`, reconcile the class totals, then run the G-A gate of the issue (`make sync-dev`, `make verify-sync`, `make lint`, the five pytest paths, the verdict-test count of at least 38) and record the output.
3. Post nothing on issue 550. Post the class counts on issue 1000 and a summary on issue 992 only after the pull request exists and only in the form the issue's Done when list names; the coordinator posts, not you.

- Effort estimate: 8 hours
- Owner note (2026-12-02): the owner lifted the rule that a step waits for the one before it to close; this claim started with RP-2's pull request 1058 already merged.
