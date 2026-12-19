# Troubleshoot Report

**Target**: closeout: the file-set retry in branch-landed.sh ignores the merge kind and a rebase add-then-delete reads as different, and the reopen guard in settle.sh misses a same-second reopen
**Type**: bug
**Tier reached**: 2
**Confidence**: 0.80
**Status**: success <!-- merged after validation pass 3: no citation dropped, no structural rule fired; the protocol deviations are listed in Grounding Gaps -->
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/doc-context.md
**Duration**: 1544
**Date**: 2026-12-03T08:24:59Z

---

## Summary

Closeout compares the files a pull request held with the files its merge changed. When that comparison differs on a multi-commit pull request, it retries by adding up the file lists of the newest K commits on the base branch, whatever the merge kind. A squash or two-parent merge that lost a file is then falsely called `same` (the added-up commits are unrelated base commits that can cover the lost file), and a correct rebase that adds then deletes a file is falsely called `differs`. Separately, the reopen guard ignores a reopen stamped in the same second as the marker note. Both causes are confirmed by captured runs: the first with the same git commands in scratch repositories, the second against the real `settle.sh` with the test suite's fake `gh`. The fix is small and local to two scripts, their plugin mirror, one design doc and the closeout tests.

## Documentation Context

- **Relevant refs**: docs/designs/sc-closeout.md, src/superclaude/skills/sc-closeout-protocol/refs/settle.md, SKILL.md, PROVENANCE.md, docs/designs/issue-watcher-status-pipelines.md
- **Documented behavior**: the design prescribes the retry at K=commits "which is what a rebase merge leaves" and a reopen guard that fires on a `reopened` event "later than" the marker; it does not decide a tie
- **Restrictions honored**: only git `diff`, `diff-tree`, `fetch`, `remote` in branch-landed.sh; no forbidden words in the file text; every git call with `</dev/null` and `--no-renames`; `match=differs` keeps its no-write `merge_differs` exit; `match` values unchanged
- **Restrictions overridden**: the design text itself (docs/designs/sc-closeout.md lines 279, 282, 332) changes with the code as part of the fix bundle
- **Card path**: .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/doc-context.md

## Diagnosability Context

**Verdict**: sufficient
**Complexity classification**: non-trivial
**Captured-bytes (failing run)**: n/a (audit-time only)

The failing behaviour is a deterministic set comparison reproduced directly in the same shell, so log-based observability was not needed. The two audit branches were not dispatched (see Grounding Gaps).

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/diagnosability-context.md)

## Diagnosis

**Root cause**: Two separate causes. (1) branch-landed.sh retries with K equal to the number of pull request commits for every merge kind and compares a union of per-commit file lists with the net three-dot set, so it neither proves the K base commits are the pull request's own rebased commits nor compares like with like. (2) settle.sh:387 uses a strict `>`, so a `reopened` event stamped in the same second as the marker note is not counted.

**Cause class**: wrong comparison logic (retry not conditioned on merge kind; union compared with net) plus a boundary error (`>` where a tie must count)

**Detailed explanation**: In `files_merged` the loop walks `merge~i^1 -> merge~i` for the K newest commits. That is meaningful only for a rebase merge, where those commits are the pull request's own. For a squash or two-parent merge they are unrelated base commits whose files can cover a file the merge lost (false `same`). For a true rebase the union includes a file added then deleted inside the pull request, while `files_held` is the net change and excludes it (false `differs`). The reopen guard compares `reopened` time with the latest counting marker time as text; an equal second is not "greater". See the Evidence section.

## Evidence

1. `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:190` — `if [ "$ncommits" -gt 1 ]; then` (the retry has no merge-kind or parent check)
2. `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:151` — `git diff --no-renames --name-only "${merge}~$1...${head}" </dev/null 2>/dev/null` (held is the net three-dot set)
3. `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:159` — `git diff-tree -r --no-renames --name-only "${merge}~${i}^1" "${merge}~${i}" </dev/null 2>/dev/null || return 1` (merged is the union over K first-parent steps)
4. `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:171` — `[ "$held" = "$merged" ]` (producer P1 of `match=same` and `match=differs`)
5. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:387` — `if [ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" ]]; then reopened=1; fi`
6. Command: `bash /tmp/ic1120/repro.sh` (captured in .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier1-observation.md) → case A K=3: `held: keep.txt  merged: keep.txt tmp.txt` (false differs); case B K=2: `same` (false same); case C K=2: `same` (false same)
7. Command: `PYTHONPATH=. uv run pytest /tmp/ic1120/test_equal_ts.py -k equal_second_reopen_is_missed_today -p no:cacheprovider -q -s --rootdir=.` (captured in .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-observation-defect2.md) → `WITNESS code=0 line='ISSUE settled n=12 links=closing how=closed_now note=already_there' writes=[['issue', 'close']]` (the real settle.sh closes the issue instead of `why=reopened`)
8. Command: `bash /tmp/ic1120/fix3.sh` (captured in .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-observation-variant.md) → A same; B, B2, C differs for the proposed git-only identity check plus net comparison
9. Command: `PYTHONPATH=. uv run pytest /tmp/ic1120/test_gte.py -p no:cacheprovider -q -s --rootdir=.` (captured in .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-observation-tie-rule.md) → `WITNESS2 code=1 line='ISSUE escalated n=12 links=closing why=reopened note=already_there' writes=[]` and `1 failed, 304 passed` (the one failure is an artifact of the temporary copy; it passes on the repository); also `bash -c '[[ "a" >= "b" ]]'` → `syntax error in conditional expression`

## Proposed Fix

**Files to change**:
- `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` — `files_merged <K>` becomes one net `git diff-tree -r --no-renames --name-only "${merge}~$1" "$merge"`; before the multi-commit retry (line 190), require that for every i below `ncommits` the author time and subject of `${merge}~i` equal those of `${head}~i` (`git diff-tree -s --no-renames --format='%at %s' <commit>`); any difference or failed call ends the retry (`differs`, or `unchecked` on a failed git step); no new git subcommand, no gh data
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` — line 387 only (the reopen guard): the test becomes `[[ "$at" > "$MARK_AT" || "$at" == "$MARK_AT" ]]` so a tie escalates (`why=reopened`) and writes nothing. A literal `>=` is a bash syntax error inside `[[ ]]` (Evidence 9). Line 360 (`scan_marker`, which picks the latest counting marker) has the same shorter text and must NOT change
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` and `settle.sh` — byte copies of the two src files (the mirror is byte-checked)
- `docs/designs/sc-closeout.md` — lines 279, 282, 284, 296, 332 (net comparison; retry only when the commits are proven to be the rebased pull request commits; "at or after" for the reopen tie)
- `tests/skills/test_closeout_protocol.py` — four failing-first regressions and the changed rebase test (below)

**Test to verify**:
- add `test_truth_squash_that_lost_a_file_is_differs` (fails today with `match=same`), `test_truth_two_parent_merge_that_dropped_a_file_is_differs` (fails today with `match=same`), `test_truth_rebase_that_adds_then_deletes_a_file_is_same` (fails today with `match=differs`) and an equal-timestamp reopen test (fails today: the close proceeds instead of `why=reopened`), each written and seen to fail before the script edits; `squash` and `merge_commit` helpers need a way to drop a file
- change `test_truth_rebase_merge_needs_the_second_try` (the diff-tree count 1 + 3 becomes 1 first try + 2 per commit identity checks + 1 net)
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v`, then `make sync-dev && make verify-sync` and `make lint`

**Apply with**: `/sc:implement <plan path>` from the `--fix` plan package (never auto-run), or apply manually.

## Alternative Fixes Considered

- **Per-commit file sets plus gh headline pairing plus one-parent gate** (from `quality-engineer`; also the Tier 1 design)
  - Rejected because: depends on gh `commits` order, oids and the 100-commit cap, needs new fake-gh fixtures, and rejects rebases whose per-commit sets shift under conflict resolution
- **Net diff plus gh headline per index plus one-parent gate** (from `refactoring-expert`)
  - Rejected because: same gh dependence, one extra gate that the identity check makes redundant; otherwise the closest to the chosen fix
- **Drop the retry** (all three)
  - Rejected because: it rejects legitimate multi-commit rebases and fails the issue's rebase add-then-delete acceptance
- **Net three-dot diff alone, no merge-kind proof**
  - Rejected because: it keeps the false `same` for squash and two-parent merges

No debate was run (see Grounding Gaps).

## Risk + Rollback

- **Likelihood of regression**: with the tie rule applied to a temporary copy, the whole closeout suite passed except one test that fails only because of the copy (Evidence 9); low in `match=` for squash and two-parent merges (they now stay `differs` after the first try); medium for multi-commit rebase merges because the identity check assumes GitHub keeps each commit's author time and subject (not observed on a real pull request); every failure gives `differs`, which escalates and writes nothing
- **Test coverage of the changed code**: partial today; the four regressions add the missing cases
- **Rollback**: revert the commit; the scripts, mirror, doc and tests change together, so revert them together

## Follow-up tasks

- Observe on one real rebase-merged pull request in the origin repo that the base commits keep the pull request commits' author time and subject (probe row carried in the plan). `Suggested type`: test.
- Design doc status line 3 ("Design only. Nothing is built") is stale. `Suggested type`: docs.

## Grounding Gaps

- Wave 1.6 diagnosability audit branches A and B were not dispatched; the verdict `sufficient` rests on the direct reproduction.
- Wave 4 (`sc:adversarial-protocol`) was not run although three differently shaped fixes existed; the mechanism disagreement was resolved by running the git-only variant on scratch repos (tier2-observation-variant.md). The loser proposals are listed above.
- The defect 1 repro replays the git commands in scratch repositories, not the production `branch-landed.sh`; defect 2 ran against the real `settle.sh` but with the test suite's fake `gh`, not against GitHub.
- GitHub keeping the author time and subject of each commit on a rebase merge is implied by its documentation (behaviour-definitions.md row 1), not stated and not observed on a real pull request.
- Codegraph and Augment were unavailable; grounding used Read and Grep.
- All four calibrations were below 0.85 (0.75 to 0.80), so confidence stays at 0.80.

## Next Steps

- Tier 2 with `--fix`: the launch prompt for issue 1120 orders the remediation chain, so no separate yes/no is asked; `sc:workflow` builds the plan package, then the next step in `.dev/issues/1120/next-steps.md` runs `/sc:implement <plan path>` (never auto-run by this skill).
- After `/sc:implement`: run `/sc:reflect --mode post --spec <REPORT.md> --tasklist <pkg-now>/<id>.md --task-log <pkg-now>/progress.md --diff <baseline_ref>` before committing.

## Audit

- **Hypothesis cards**: .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier1-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-quality-engineer-hypothesis.md, tier2-refactoring-expert-hypothesis.md
- **Adversarial artifacts** (Tier 2 only): Not invoked (recorded deviation, see Grounding Gaps)
- **Self-review** (Tier 2 only): not run (no debate merge to review)
- **Audit log**: .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/audit.log

## Pipeline Hardening Closure

HC0 not run — applicability unassessed. No authorization refusal was recorded, and no hardening card exists.
