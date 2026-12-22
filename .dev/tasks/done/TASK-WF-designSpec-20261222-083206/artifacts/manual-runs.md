# Issue 1453: manual runs (evidence only, not a pass condition)

These are the two pieces of manual evidence the design names (spec question Q2, default: evidence, not a pass condition of this plan). A live run writes to GitHub and is the coordinator's, so both are recorded here as planned, with what to run and what to look for, so they can be filled in later without further design.

## AC-4: three manual runs

Status: not run in this change.

1. Claim from a second checkout.
   - Command: start a claim session (`/sc:issue --claim <number>`) in a checkout other than the one that holds an old `.dev/estimate-active-run.json`, in the checkout's own root folder.
   - Look for: the summary basis line has no `estimate job:` cause, and the new run folder `.dev/issues/<N>/estimate/<run-id>/` holds `output.md` and `guard.log`. The record names the root used.
2. Two-repository create, then the companion's own create run.
   - Command: `/sc:issue --create "<a request that needs changed work in two repositories>"`, then in a checkout whose origin is the second repository, the printed `cross-repo handoff:` line.
   - Look for: each body holds only its repository's work, both carry the `Merge order:` and `Linked issue:` lines, a `split-<owner>--<repo>.md` file exists, and the `cross-repo back-link:` line is printed and not run.
3. Claim of an already-combined issue.
   - Command: `/sc:issue --claim <number>` of an issue that already holds work for two repositories.
   - Look for: the normal verdict, one split file, and the limit "the estimator still sizes the full body" of `./out-of-scope.md`.

## AC-5: transcript review

Status: not run in this change.

- Command: read the transcripts of the claim and create runs above, and of one run for each case below.
- Look for: denied access, a missing return, a conflicting order, three repositories, a reference-only request, a stopped creation (`cross-repo handoff: <path> (no issue created)` printed) and a failed split write (`cross-repo handoff unwritten: <reason>` printed, run goes on).
- This review is not an automated pass condition of this plan.
