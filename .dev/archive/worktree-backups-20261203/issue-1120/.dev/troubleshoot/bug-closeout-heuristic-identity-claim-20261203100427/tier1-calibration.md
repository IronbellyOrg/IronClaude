# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-heuristic-identity-claim-20261203100427/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-03T10:11:57Z
(Third independent pass; passes 1 and 2, both 0.80 ESCALATE, are kept at tier1-calibration-1.md and tier1-calibration-2.md. Persisted by the parent from the calibrator's reply.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | E1 matches branch-landed.sh:171-173 (`git diff-tree -s --no-renames --format='%at %s'`, `[ -z "$a" ] \|\| [ "$a" != "$b" ]` returns 1); E2 matches lines 33-34; E3 matches docs/designs/sc-closeout.md:282; E4 matches (lines 164-166, 205-207 and design 284, 296 make no never claim). E5 and E7 (negative greps) and the plugin copy at line 34 not re-verified; they bear on fix scope, not the claim. |
| Runtime check | 1.0 | Cross-tab doc_contract x runtime_repro = 1.0. E9 is a captured run of the real script: /tmp/ic1120/test_collision.py uses the real Scratch fixture and BRANCH_LANDED; tier1-collision-run.log:1 holds `MERGED pr=70 ... match=same`, rc=0 at line 5. The calibrator traced the fixture and script by hand: K=1 gives differs, rebase_pairs 2 returns 0 (both pairs equal), same_sets 2 gives equal name sets, so match=same; the disputed pass through rebase_pairs is exercised. |
| Symptom coverage | 1.0 | The cause explains the overclaim; E9 shows the collision is reachable. |
| Reproducibility fit | 1.0 | A deterministic reproducer exists (fixed GIT_AUTHOR_DATE); the card's own 0.5 is stale after E9. The script sits outside the repository (/tmp/ic1120/). |
| Fix directness | 1.0 | Wording-only fix in three named places. The proposed phrase "a squash ... does not pass in practice" is not backed by anything on real GitHub squash commits (a wording risk, not a rubric anchor). |
| Domain coherence | 1.0 | Single domain: comment and design wording. |

## Stage-2 trace

arithmetic_mean 1.00; gate_M1 1.30; gate_M2 1.30; gated_min 1.00; verdict_cap none (claim_class doc_contract); **calibrated 1.00**; structural_flags none (C6 and C8 skipped for absent inputs).

## Confidence

- Self-reported (in card): 0.90 (not used). **Calibrated**: 1.00. Delta +0.10 (E9 supplies the reproducer; passes 1 and 2 sat at 0.80 only because of the Runtime check gate).

## Escalation recommendation

- **Verdict**: STOP. **Reason**: none. Rubric rule 4 (default): confidence >= 0.85, single domain, reproducible. Execution restriction: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline is not an enum token; calibrated 1.00 >= 0.50 |
| C2 | no | none | none | the card excludes no enum |
| C3 | no | none | none | no control arm cited |
| C3b | no | none | none | SAME-ENV: yes (execution-locus.md:5) |
| C4 | no | none | none | no measurement row or enabling task (card text only) |
| C5 | no | none | none | Timestamp 2026-12-03T10:08:04Z is not later than card_mtime 10:11:55Z + 5 min |
| C6 | skipped | none | none | input absent: tasklist_path |
| C7 | no | none | none | no environment property asserted (card text only) |
| C8 | skipped | none | none | input absent: behaviour_definitions_path |

## Notes (what E9 still does not show; these constrain the wording of the fix)

1. Real-world frequency: one engineered case (author second pinned on the pull request commits, the base commit and the squash; the base commit given the pull request commit's subject; an intervening base commit touching the same file name so the K=2 name sets agree). No survey of real merged pull requests.
2. GitHub squash commits: the squash was built locally with its message and author date overridden; nothing shows whether a GitHub squash could ever match. The wording "does not pass in practice" rests on the synthetic test E8 and on reasoning, not on GitHub observation.
3. The scratch test asserts only `in ("same", "differs")`; the proof is the printed line. It lives in /tmp, outside the repository.
4. The masking depends on an intervening commit: K=1 said differs and only the K=2 union of names released it. The card's text "never lowers the bar below what the script already trusts" and the proposed "stays names only, as in the K = 1 case" are looser than E9 shows: the K-commit net comparison can hide a lost file when another of the K commits touches the same name.
5. The no-code-change conclusion rests on cost and failure-direction reasoning, not on a test.
Risk named by the calibrator: the proposed "in practice" squash wording is the one claim in the planned edit that no run supports.
