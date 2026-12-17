## Live acceptance run after PR 937 (2026-11-29)

I ran the read-only sweep on the issue's own Run (`run_3c5063203944`, now 195 workers) with the code from PR 937: `superclaude sweep run --run run_3c5063203944 --window 6h`.

What now works:
- Both worker-list pages were followed (Orca accepted the cursor form), and all 195 worker-show calls were read, none unscanned.
- No row carries the note "session start not observable: transcript tail only", and no contract source is marked "outside root".
- The sweep took 15 seconds.

What still fails:
- 0 workers are `finished` and 344 rows are `could not determine`, although 165 of the 195 Orca workers report outcome succeeded.
- All 195 Orca rows carry "no contract read for this row; finished needs a parsed contract". No contract source row exists at all.

Likely cause: PR 937 fixed the false absolute path by skipping relative contract paths, so no contract is read for these workers and the `finished` rule cannot match. The issue's Expected Behavior 1 allowed "resolve or skip", but skipping leaves the symptom in place. I did not check whether the contract files exist at the briefed relative paths in the worker worktrees.

The issue stays open. Remaining work: resolve a relative contract path against the worker's worktree (both when reading and when attaching a contract to its worker), then repeat this sweep.

Full record: `.dev/issues/766/live-acceptance-result.md` (local, not committed).
