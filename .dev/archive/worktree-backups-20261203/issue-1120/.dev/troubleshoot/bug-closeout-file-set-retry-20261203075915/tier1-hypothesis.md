# Hypothesis: closeout's file-name retry and reopen guard have two separate causes

**Agent**: root-cause-analyst (troubleshoot-analyst profile). Returned data persisted by the orchestrator.
**Tier**: 1
**Cause class**: wrong comparison logic (retry predicate not conditioned on merge kind) plus a boundary error (`>` where a tie must count)
**Claim class**: runtime_behavior
**Evidence class**: runtime_repro
**Verdict direction**: AFFIRM
consistency_with_docs: aligned (the shipped code follows docs/designs/sc-closeout.md lines 279, 282, 332, but doc-context.md records that the documented behaviour is itself the defect; the fix edits the doc too)
runs-in=src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:150-198 and settle.sh:376-392 @ local bash in this worktree

## Claim

Two causes.

Cause 1, `branch-landed.sh`: the retry at lines 190-198 runs whenever `ncommits > 1`, whatever the merge kind. `files_merged K` (156-162) unions K first-parent steps from the merge commit. For a squash or two-parent merge those steps are unrelated base commits whose files can cover a file the merge lost: false `same`. For a true rebase merge the union includes a file added then deleted inside the PR, while `files_held` (151) is the net three-dot diff and leaves it out: false `differs`.

Cause 2, `settle.sh:387`: `[[ "$at" > "$MARK_AT" ]]` ignores a `reopened` event in the same second as the marker comment.

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | source_citation | branch-landed.sh:190-198 | `if [ "$ncommits" -gt 1 ]; then same_sets "$ncommits"`; no parent count or merge kind consulted |
| E2 | source_citation | branch-landed.sh:151,159,171 | held is `merge~K...head`; merged is the union of `merge~i^1 -> merge~i`; `[ "$held" = "$merged" ]` is producer P1 (surviving=yes) |
| E3 | executed_reproducer | `bash /tmp/ic1120/repro.sh`, tier1-observation.md | A K=3: held `keep.txt`, merged `keep.txt tmp.txt`, differs. B K=2: same. C K=2: same |
| E4 | source_citation | settle.sh:387 | `[ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" ]]` |

Defect 2 was read from source, not run (needs gh); the fake gh `stamp()` (test_closeout_protocol.py:94-97) advances one second per call, so the regression must set timestamps itself.

## Proposed Fix

Design as first stated, evaluated by the analyst against the repro: per-commit pairwise comparison, gated on one parent, fails case B (a squash that lost a file looks like a rebase by file names alone: PR commits {b.txt},{keep.txt} vs base commits {b.txt},{keep.txt}). Amendment: also require the i-th newest base commit's headline to equal the PR commit's `messageHeadline` (`git diff-tree -s --format=%s --no-renames`); a squash headline is the PR title. Gate the retry on one parent (`diff-tree "${merge}^2" "${merge}"` failing) and on the first try having differed. Reopen guard: `>` becomes `>=`. Files to change: branch-landed.sh, settle.sh, the plugin mirror (byte-checked), docs/designs/sc-closeout.md (279, 282, 332), tests/skills/test_closeout_protocol.py. MARK_AT is read only at settle.sh:387; the strict-0 scan_marker calls (683, 742) read only MARK_FOUND, so `>=` affects one call. `match=` vocabulary does not change.

## Confidence

Self-reported 0.72 for the diagnosis, 0.55 for the fix as designed. Dimensions: evidence grounding 1.0, runtime check 0.5 for defect 2 (source-only) and 1.0 for defect 1, symptom coverage 1.0, reproducibility fit 1.0/0.5, fix directness 0.5, domain coherence 1.0.

## Risks

GitHub rebase may drop commits that become empty; PRs containing base merge commits misalign the pairs (both give `differs`, the safe direction); gh may truncate `commits` at 100 (unverified); order of `commits` assumed oldest first; the parent probe cannot tell "no second parent" from "second parent not fetched"; the existing rebase test needs real oids and headlines (fake oids are `{i:040x}` at test_closeout_protocol.py:690; `test_truth_rebase_merge_needs_the_second_try` 862-878 asserts a diff-tree count of 1+3 and a `merge~3...head` call); a reopen in the same second but before the marker now escalates (writes nothing, safe).

## If I'm wrong, it's probably because

GitHub's rebase merge does not preserve the headline or commit count the pairing assumes; then drop the retry and accept `differs` for multi-commit rebases (unproven).

## Falsification standard

Case A with the pairwise and headline check must return same; B and C must return differs. `uv run pytest tests/skills/test_closeout_protocol.py -k "truth or reopen"` passes with new A, B, C and equal-timestamp tests.

## Alternatives considered

Net diff `merge~N...merge` (fixes A, keeps false same in B and C without a merge-kind gate); dropping the retry (safe, rejects legitimate rebases).

## Grounding gaps

Nothing was run by the analyst; the design doc lines were taken from doc-context.md; GitHub's headline preservation, `commits` order and truncation were not observed; defect 2 not run.
