# Hypothesis: the retry unions first-parent steps and ignores merge kind, and the reopen guard drops a tie; smallest fix is a net-change retry behind a headline and one-parent check, plus `>=`

**Agent**: refactoring-expert (troubleshoot-analyst profile, Tier 2). Returned data persisted by the orchestrator.
**Tier**: 2
**Cause class**: wrong comparison logic (retry predicate not conditioned on merge kind; union compared with a net set) plus a boundary error (`>` where a tie must count)
**Claim class**: runtime_behavior
**Evidence class**: runtime_repro
**Verdict direction**: AFFIRM (Tier 1 diagnosis; the fix shape is replaced by a smaller one)
consistency_with_docs: aligned (code follows docs/designs/sc-closeout.md 279, 282, 332; that documented behaviour is the defect, so the doc is edited with the code)
runs-in=src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:150-198 and settle.sh:376-392 @ local bash in this worktree

## Claim

The retry at branch-landed.sh:190-198 compares a union of per-commit changes (`files_merged`, 156-162) with a net change (`files_held`, 150-152), producer P1 (branch-landed.sh:171, surviving=yes), whatever the merge kind. That mismatch causes the false differs for add-then-delete (case A) and the false same for squash and two-parent merges (cases B, C). Smallest correct fix: compare net with net, and prove the merge is a rebase before retrying.

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | source_citation | branch-landed.sh:190-198 | retry on `ncommits -gt 1`, no parent count or merge kind |
| E2 | source_citation | branch-landed.sh:151,156-162,171 | held is `merge~K...head`; merged is the union of `merge~i^1` to `merge~i`; P1 is the equality at 171 |
| E3 | executed_reproducer (parent-captured) | tier1-observation.md | A K=3 held keep.txt vs merged keep.txt tmp.txt (false differs); B and C K=2 same (false same) |
| E4 | executed_reproducer (parent-captured) | tier1-observation-fixcheck.md | headline pairing plus one-parent gate: A same, B differs, C differs; `diff-tree "<A3>^2" "<A3>"` rc=128 on a one-parent commit |
| E5 | source_citation | settle.sh:360,387 | scan_marker keeps MARK_AT as the latest counting marker; guard is `[[ "$at" > "$MARK_AT" ]]` |
| E6 | source_citation | tests/skills/test_closeout_protocol.py:753-780,817-823 | forbidden file text and git args; every diff-tree needs `--no-renames` |
| E7 | documentation | behaviour-definition: row 1, row 2, row 3 | rebase reuses each commit's data (headline preservation implied, not stated); gh `commits` capped at 100; `^2` on a one-parent commit exits non-zero (observed) |

## Proposed Fix

Shapes weighed:

| Shape | False same | False differs | Extra git calls on retry | Diff size |
|---|---|---|---|---|
| (a) Tier 1: gate + per-commit pairwise file sets + headlines + `>=` | none while gate and headlines hold; limit: squash titled like a PR commit whose per-commit sets pair up | highest (intermediate-commit moves, a base merge commit in the PR, dropped empty commit) | about 3N+1 | largest |
| (b) net `diff-tree merge~N merge` vs held + gate + headlines | none while gate and headlines hold (squash fails at i=0, two-parent at the gate) | low (dropped empty commit, more than 100 commits, multi-line subject) | N+3 | smallest, deletes the loop |
| (c) drop the retry | none | every multi-commit rebase differs; fails the issue's rebase acceptance and test_truth_rebase_merge_needs_the_second_try (862-878) | 0 | rejected |
| (d) net diff alone | B and C false same | low | 0 | rejected |

Choice (b): the contract (design line 275) compares file names of the net change; per-commit equality checks more than the contract. match values and the no-write `merge_differs` path are unchanged. The one-parent gate is the only mechanical guard against the two-parent case; headlines are author-controlled data.

- branch-landed.sh `files_merged`: replace the loop with one call `git diff-tree -r --no-renames --name-only "${merge}~$1" "$merge" </dev/null 2>/dev/null`; update its comment.
- new `rebase_pairs <K>`: return 1 when `git diff-tree --no-renames --name-only "${merge}^2" "$merge" </dev/null >/dev/null 2>&1` succeeds (a second parent exists); then for i in 0..K-1 return 1 unless the PR headline (`jf "(.commits // [])[$(($1 - 1 - i))].messageHeadline // \"\""`) equals the base headline (`git diff-tree -s --no-renames --format=%s "${merge}~${i}" </dev/null 2>/dev/null`) and is non-empty.
- branch-landed.sh:190: retry only when `[ "$ncommits" -gt 1 ] && rebase_pairs "$ncommits"`; a failed `rebase_pairs` leaves `match=differs`.
- settle.sh:387: `[[ "$at" >= "$MARK_AT" ]]`. An equal-second reopen is a tie the doc never decided; escalating writes nothing; with an empty MARK_AT both operators agree.

Files that change together: scripts/branch-landed.sh and scripts/settle.sh under src/superclaude/skills/sc-closeout-protocol/; their byte-identical copies under plugins/superclaude/skills/sc-closeout-protocol/scripts/ (pinned by the byte-copy test); docs/designs/sc-closeout.md lines 279, 282, 284, 296, 332 (and optional wording at 77, 234, 404, 429 seen by grep only); tests/skills/test_closeout_protocol.py (fake `commits` at 690 needs real oid and messageHeadline; test_truth_rebase_merge_needs_the_second_try diff-tree count 1+3 becomes 1 first try + 1 gate + 3 headlines + 1 net = 6, `merge~3...head` call stays; new tests A, B, C and the equal-timestamp reopen). refs/settle.md and SKILL.md carry no K or tie wording (optional wording at refs/settle.md:52, SKILL.md:117).

Text constraints: no `merge-base`, `--is-ancestor`, `rev-list`, `git log`; no dash characters; no `/home/`; every git call carries `</dev/null` and `--no-renames`.

## Confidence

Self-reported 0.74. Evidence grounding 1.0; runtime check 0.5 (defect 1 parent-captured; defect 2 source-only; variant (b) unrun); symptom coverage 1.0; reproducibility fit 1.0 / 0.5; fix directness 1.0; domain coherence 1.0.

## Risks

Headline preservation and `commits` order unconfirmed (every rebase would give differs, safe); more than 100 commits, a dropped empty commit or a multi-line subject give differs (safe); the `^2` probe cannot tell "one parent" from "second parent not fetched" (both fail the gate, safe); `>=` escalates a same-second reopen before the marker (writes nothing); the existing rebase test breaks until its fixture and count change.

## If I'm wrong, it's probably because

GitHub's rebase merge does not make the merge commit the last rebased commit, or rewrites headlines (design U2); then (a) and (b) both yield differs and the retry is dead code.

## Falsification standard

`uv run pytest tests/skills/test_closeout_protocol.py -k "truth or reopen"` with new A, B, C and equal-timestamp tests passes. A returning differs, or B or C returning same, refutes this card. A real rebase-merged PR in the origin repo with rewritten headlines also refutes the headline pairing.

## Grounding gaps

Nothing executed by this analyst; variant (b) code unrun; `diff-tree -s --format=%s` on one commit observed only through tier1-observation-fixcheck.md; headline preservation, `commits` order and the 100-commit cap unobserved on a real PR; design lines 77, 234, 404, 429 seen only by grep; settle.sh:387 not run against gh.
