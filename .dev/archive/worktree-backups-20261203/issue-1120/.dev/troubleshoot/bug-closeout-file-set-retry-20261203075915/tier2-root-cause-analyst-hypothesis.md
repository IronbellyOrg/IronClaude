# Hypothesis: both defects are wrong-boundary logic; the retry cannot tell a rebase from a squash, and the strict `>` drops a same-second reopen; the `>=` side-effect risk is nil on the normal path

**Agent**: root-cause-analyst (troubleshoot-analyst profile, Tier 2, independent re-derivation). Returned data persisted by the orchestrator.
**Tier**: 2
**Cause class**: wrong comparison logic (retry predicate not conditioned on merge kind; union where a net is meant) plus a boundary error (`>` where a tie must count)
**Claim class**: runtime_behavior
**Evidence class**: runtime_repro for defect 1 (Tier 1's captured run, not re-run by this analyst); source_static for defect 2
**Verdict direction**: AFFIRM
consistency_with_docs: aligned (the scripts follow docs/designs/sc-closeout.md; the documented behaviour is the defect; the fix bundle includes the doc edit)
runs-in=src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:150-198 and settle.sh:376-392 @ local bash in this worktree

## Claim

Agrees with Tier 1 on both causes. Producer P1 (branch-landed.sh:171, surviving=yes) compares the net three-dot set (`files_held`, 151) with a union of per-step diffs (`files_merged`, 156-162); the retry at 190-198 runs for every merge kind with `ncommits > 1`. Walking `merge~i^1 -> merge~i` is meaningful only if `merge~0..merge~K-1` are the rebased PR commits; for squash or two-parent merges they are unrelated base commits (false same); for a true rebase the union keeps an add-then-delete file the net set drops (false differs). Root error: nothing proves the K commits are the PR's own rebased commits, and the comparison is a union where a net is meant. settle.sh:387 uses strict `>` and drops a `reopened` event in the same second as the marker.

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | source_citation | branch-landed.sh:190-198 | retry on `ncommits -gt 1`; no parent count, author or headline consulted |
| E2 | source_citation | branch-landed.sh:151,159,171 | held `merge~K...head`; merged union of `merge~i^1 -> merge~i`; P1 equality at 171 |
| E3 | executed_reproducer | tier1-observation.md | A K=3 differs; B and C K=2 false same (not re-run by this analyst) |
| E4 | source_citation | settle.sh:387 | `[ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" ]]` |
| E5 | source_citation | settle.sh:824-830 | reopen_guard runs only when a counting marker exists and the issue read as OPEN (the CLOSED case exits at 814-821) |
| E6 | source_citation | settle.sh:733-737, 674, 700 | first run: write_done, then post_note (`gh issue comment`, 674), then do_close (`gh issue close`, 700); it never calls reopen_guard; no `gh issue reopen` anywhere in scripts/ |
| E7 | behaviour-definition | row 1 | rebase reuses each commit's data, changes SHAs and committer, drops originally-empty commits; headline and author-date preservation implied, not stated |
| E8 | behaviour-definition | row 2 | gh `commits` capped at 100 |
| E9 | behaviour-definition | row 3 | `^2` on a one-parent commit exits 128 (observed) |

## Findings on the three questions

1. Reopen guard: `>=` cannot raise a false `reopened` on the normal path (marker 674, close 700, closeout never reopens; the first-run path skips the guard). The guard fires only on a re-run that finds a marker with the issue OPEN: (a) closeout closed it, a person reopened it; they tie only when marker, close and reopen share a second, which `>` misses; (b) a failed close left it open; `>=` is a no-op. The one new false positive: a person's reopen in the same second before the marker, then a re-run; it escalates and writes nothing. An empty MARK_AT (marker without createdAt) trips the guard for any reopen under both operators.
2. Tier 1 amended design: the gate does not exclude squash (one parent); squash defence rests on headline equality alone. Contrived false same: a squash titled exactly like the newest PR commit, with older base commits coinciding in headline. False differs beyond Tier 1's list: a dropped empty commit shortens the run and misaligns every later pair; conflict-resolution edits shift per-commit sets but not the net set; gh `commits` order unverified and capped at 100; fake test oids `{i:040x}`; a merge commit from the base in the PR misaligns the counts. All outcomes are differs (safe).
3. Other consumers of `match=`: scripts/worktree_cleanup.py:1375-1382 reads only the first word (ignores `match=`); tests/worktree_cleanup/test_facts.py:931-935 fixtures parsed for the token only; settle.sh:98-101 (`set_match` accepts same/differs/unchecked), 799-802 and 1117-1120 (differs gate), 1109; PROVENANCE.md:79 describes the field. The grep over docs/, SKILL.md and refs/ hit omitted long lines, so further textual uses are not ruled out. The vocabulary does not change.

## Proposed Fix

Defect 1, branch-landed.sh: allow the retry only when the K newest landed commits are proven to be the PR's own rebased commits, and make the comparison net.
1. Identity from git, not from gh: for i in 0..K-1 (K=ncommits) compare `git diff-tree -s --no-renames --format='%at %s' "${merge}~i"` with the same call on `"${head}~i"`. `head~i` is the PR's first-parent chain, so pairing by newest does not depend on gh order, the 100 cap or fake oids. Unequal pair ends the retry (differs); a failed call gives unchecked (existing rc 2 handling).
2. `files_merged K` becomes one net call: `git diff-tree -r --no-renames --name-only "${merge}~K" "${merge}"` (K=1 meaning unchanged).
3. Retry only when the first try differed and `ncommits > 1`, as today.
4. No separate one-parent gate: the identity pairs already reject a two-parent merge commit (its headline and author time are the merge's own).

Files: src and plugins copies of branch-landed.sh (lines 154-162, 189-198), docs/designs/sc-closeout.md (279, 282), tests/skills/test_closeout_protocol.py. `--format` fits `_check_git_calls` (diff-tree needs `--no-renames`); FORBIDDEN_IN_SCRIPT words stay absent.

Defect 2, settle.sh:387: `[[ "$at" > "$MARK_AT" || "$at" == "$MARK_AT" ]]` (or an equivalent `>=`); one site; plugin mirror byte-identical; design line 332 "later than" becomes "at or after".

Tests: new A (rebase add-then-delete: same), B (squash lost a file, earlier base commit touched it: differs), C (two-parent merge dropped a file: differs), equal-timestamp reopen (`why=reopened`, no writes); adjust test_truth_rebase_merge_needs_the_second_try (862-878): the `1 + 3` diff-tree count and the `merge~3...head` call change; new call count 1 first try + 2K identity calls + 1 net.

## Confidence

Self-reported 0.68 diagnosis, 0.55 fix. Evidence grounding 1.0; runtime check 0.5 (defect 1 inherited, defect 2 source-only, `%at` format and net diff unrun by anyone); symptom coverage 1.0; reproducibility fit 0.5; fix directness 0.5 (identity rests on assumed GitHub behaviour); domain coherence 1.0.

## Risks

If GitHub rewrites author date or headline, a legitimate multi-commit rebase gives differs (safe); a dropped commit makes the count short (differs); U2 (which commit GitHub reports for a rebase) unverified; scratch fixtures may share an author second (equality still needs the headline); `>=` escalates a same-second reopen before the marker (safe); mirror byte test and design lines 279, 282, 332 must change with the code.

## If I'm wrong, it's probably because

GitHub's rebase merge does not preserve author date or headline (or reports a different commit as the merge commit); then drop the retry and accept differs for multi-commit rebases.

## Falsification standard

On scratch repos A returns same, B and C return differs, including an equal-second headline coincidence constructed for B; an equal-timestamp reopen escalates `why=reopened`; `uv run pytest tests/skills/test_closeout_protocol.py -k "truth or reopen"` passes with the new tests.

## Alternatives considered

Tier 1's per-commit pairwise design (relies on gh order, oids and the 100 cap; rejects rebases whose per-commit sets shift); net diff alone (keeps B and C false same); dropping the retry (rejects legitimate rebases).

## Grounding gaps

Nothing run by this analyst; GitHub's preservation of author date and headline unobserved (row 1 partial); `%at %s` and the net diff unrun; no real timeline `reopened` event observed; match= grep over docs/SKILL.md/refs truncated.
