# Hypothesis: the retry unions unrelated base commits for squash and two-parent merges and over-counts for rebases; four failing regressions plus a pairwise-with-headline retry fix it

**Agent**: quality-engineer (troubleshoot-analyst profile, Tier 2, edge cases and test plan). Returned data persisted by the orchestrator.
**Tier**: 2
**Cause class**: wrong comparison logic (retry predicate not conditioned on merge kind) plus a boundary error (`>` where a tie must count)
**Claim class**: runtime_behavior
**Evidence class**: runtime_repro (consumed: parent-captured tier1-observation.md and tier1-observation-fixcheck.md; this analyst ran nothing; the new tests are not run)
**Verdict direction**: AFFIRM
consistency_with_docs: aligned (docs/designs/sc-closeout.md 279, 282, 332 prescribe the union retry and the strict "later than"; the doc is edited with the fix)
runs-in=src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:150-198 and settle.sh:376-392 @ local bash in this worktree

## Claim

The retry at branch-landed.sh:190-198 runs for any `ncommits > 1`; `same_sets K` (165-172) compares the net three-dot diff with the union of K first-parent steps. For squash or two-parent merges those steps are unrelated base commits whose files can cover a lost file (false same); for a real rebase the union keeps a file added then deleted (false differs). settle.sh:387 uses strict `>`, so a `reopened` event in the same second as the marker is ignored.

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | source_citation | branch-landed.sh:171 (P1, surviving=yes), 190, 100-101 | `[ "$held" = "$merged" ]` produces match=same and match=differs for every K; retry gate `if [ "$ncommits" -gt 1 ]`; the `gh pr view` call already requests `commits` |
| E2 | executed_reproducer (parent-captured) | tier1-observation.md | A K=3 differs (want same); B K=2 same (want differs); C K=2 same (want differs) |
| E3 | executed_reproducer (parent-captured) | tier1-observation-fixcheck.md | pairwise file sets + headline per pair + one-parent gate: A same, B differs, C differs; `^2` probe rc=128 on a one-parent commit |
| E4 | source_citation | settle.sh:387, 360 | `[ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" ]]`; MARK_AT assigned at 360, read at 387 |
| E5 | source_citation | test_closeout_protocol.py:690, 612-624, 626-655, 862-878 | fake `commits` is `[{"oid": f"{i:040x}"}]`; `pr_branch` returns only the head oid; `rebase_merge` cherry-picks (keeps messages); `squash` and `merge_commit` offer no way to drop a file |
| E6 | documentation | behaviour-definition: row 1 | rebase creates a modified commit from each original, changes SHAs, drops originally-empty commits |
| E7 | documentation | behaviour-definition: row 2 | gh `commits` shows only the first 100 |
| E8 | observed | behaviour-definition: row 3 | `diff-tree <merge>^2` exits non-zero without a second parent |

## Proposed Fix

Scripts: branch-landed.sh replaces the `same_sets "$ncommits"` retry with `rebase_same` (skip unless the first try differed, `ncommits` is below 100, and `diff-tree --no-renames "${merge}^2" "$merge"` fails; read oid and messageHeadline from jq, oldest first; drop PR commits whose own diff-tree is empty; compare per-commit file sets and `git diff-tree -s --no-renames --format=%s` headlines for the newest K' commits; any mismatch differs; any failed step rc 2 unchecked). settle.sh:387 `>` becomes `>=`. Copy both scripts byte for byte to plugins/superclaude/skills/sc-closeout-protocol/scripts/ (mode 0755). Edit docs/designs/sc-closeout.md 279, 282, 332. Keep the guard rules (no rev-list, git log, merge-base, python3, dashes or /home/ in the script text; every git call `</dev/null` and `--no-renames`).

Fixtures in tests/skills/test_closeout_protocol.py: (1) `Scratch.pr_commit_log` filled by `pr_branch` with `{oid, messageHeadline}` per commit; (2) `add_pr(commits=int | list[dict])`; (3) `_merged_state` passes the recorded commits (the existing `commits=2` callers at 829, 853, 886, 906, 3723 stay valid because their first try is same); (4) `squash` and `merge_commit` get `drop=(names,)` (merge with check=False, `git checkout -q HEAD -- <name>`, commit with today's message); (5) `rebase_merge` skips a sha whose `diff-tree --no-commit-id --name-only -r` is empty.

New tests (each runs `scratch.run(BRANCH_LANDED, N)`, `_expect_line`, then `_check_git_calls`):
- test_truth_squash_that_lost_a_file_is_differs (PR 50): two-commit PR, base commit touching old.txt, `squash(50, drop=("old.txt",))`; asserts differs; fails today at _expect_line line 813 with match=same (K=2 union holds old.txt from the base commit).
- test_truth_two_parent_merge_that_dropped_a_file_is_differs (PR 51): same with `merge_commit(51, drop=...)`; fails today with match=same.
- test_truth_rebase_that_adds_then_deletes_a_file_is_same (PR 52): `pr_branch(52, [{"tmp.txt": "t\n"}, {"keep.txt": "k52\n"}, {"tmp.txt": None}])`, moved base, `rebase_merge(52)`; fails today with match=differs.
- test_rerun_with_a_reopen_in_the_same_second_as_the_marker_stops_and_writes_nothing: `make_world(scratch, comments=[comment(DONE, at=REOPENED_EVENT["created_at"])], timeline=[CLOSED_EVENT, REOPENED_EVENT])`; asserts `ISSUE` exit 1 `why=reopened note=already_there` and `writes(scratch) == []`; fails today at line 808 (`0 != 1`, the close proceeds).

Existing tests that change: test_truth_rebase_merge_needs_the_second_try (862-878): line 876 (`len(trees) == 1 + 3`) cannot stay, replace with: first diff-tree call is the one-step try, some diff-tree call contains `{merge}^2`, count above 1+3 but not pinned; line 877 (the `merge~3...head` diff) goes, replaced by a check that no such three-dot call exists. test_truth_merge_commit_is_same_with_one_try (850-859) keeps `len(trees) == 1`.

Edge-case tests: gh cap at 100 (padded JSON, expect differs and one diff-tree); originally-empty commit dropped by GitHub (`pr_branch(53, [{"keep.txt": "k\n"}, {}, {"old.txt": "o\n"}])`, expect same after the fix); unchecked path (unresolvable oids, expect unchecked). A squash whose headline equals a PR commit headline is a documented unclosed limit.

Mirror and validation: tests/commands/test_closeout_command.py:135-152 requires every file under plugins/superclaude/skills/sc-closeout-protocol to be a byte copy of src/ with executable scripts (hand-maintained mirror). `make sync-dev` (Makefile:109) and `make verify-sync` (Makefile:166) cover the gitignored `.claude/`; never stage it. Commands in order: (1) `uv run pytest tests/skills/test_closeout_protocol.py -k "truth or reopen or rerun" -v` before the script edits (expect the four new tests plus the changed rebase test to fail); (2) the same after the fix; (3) `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v`; (4) `make sync-dev && make verify-sync`; (5) `make lint`; (6) `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` only if a primitive text changed.

## Confidence

Self-reported 0.7. Evidence grounding 1.0; runtime check 0.5 (parent-captured runs for defect 1; new tests unrun; defect 2 source-only); symptom coverage 1.0; reproducibility fit 0.5 (whether `checkout HEAD -- <path>` resolves the conflicted squash was not run); fix directness 0.5 (new jq reads and a new helper); domain coherence 1.0.

## Risks

Assumed oldest-first `commits` order (a wrong order gives differs, safe); an exact diff-tree count in tests would be brittle (not pinned); forbidden words in script text, comments included, break test 817-823; `>=` escalates a same-second reopen before the marker (writes nothing).

## If I'm wrong, it's probably because

GitHub's rebase and merge does not keep the commit headline, or the `commits` order differs; then the pairing yields differs for real rebases and the retry should be dropped.

## Falsification standard

On the unfixed scripts the four new tests fail with the quoted assertions; after the fix `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v` passes; a squash or two-parent fixture that still returns same falsifies the fix.

## Alternatives considered

Drop the retry (rejects legitimate rebases such as case A); net three-dot diff `merge~N...merge` (fixes A, keeps the false same in B and C without a merge-kind gate); `diff-tree -s --format=%P` for the parent count (not observed).

## Grounding gaps

Not run: the new tests, the fixture helpers (`drop`, the empty-commit skip), the 100-commit padding. Not read: docs/designs/sc-closeout.md (cited via doc-context.md). Not observed: GitHub headline preservation for a rebase merge, the `commits` order and cap in a live repo. No diagnosability card supplied.
