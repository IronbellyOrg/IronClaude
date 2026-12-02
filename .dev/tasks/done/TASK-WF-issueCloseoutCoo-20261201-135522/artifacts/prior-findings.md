# Reflect report (UC-1, pre-execution), round 1: plan TASK-WF-issueCloseoutCoo-20261201-134126

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.77   # blind calibration of the three cards: 0.78, 0.71, 0.82 (calibrator opus, diversity degraded)
citations_total: 31
citations_revalidated: 14     # the orchestrator and the calibrator re-read the load-bearing ones; no separate evidence-validator run in this round
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
finding_counts: {blocking: 3, label_high: 2, medium: 6, note: 0}
```

Deviations from the full protocol in this round, stated plainly: the adversarial debate (Wave 4) and the evidence-validator agent run (Wave 5) were NOT run. Three reviewer replies reached the orchestrator cut off by a size cap, so each card carries a `transcript_note`. Each Blocking claim was instead verified on disk by the orchestrator or the blind calibrator (R2-1 by reading `tests/skills/test_worker_contract.py` lines 938 to 963 and 1200; R2-2 and A-1 by the calibrator against plan lines 106, 111, 113). The re-review after the repair (refs/remediation.md section 4) is the gate that counts. Spec: `.dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-134126/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-134126/TASK-WF-issueCloseoutCoo-20261201-134126.md`.

Coverage: 77 inferred requirements (`artifacts/coverage-matrix.md`), 0 unmapped, `coverage_pct_union` 1.0 after the plan's three partial rows were fixed before review.

## Blocking findings (3)

### A-1 Blocking (Missing): the mark rules are pinned by no phrase and no mutation

Plan Task 6 `_PM_PHRASES` and Task 7 mutations do not cover these clauses of the Task 1 text, so each can be deleted with every test still passing: (a) `and sets the mark for that number` after the MERGED question; (b) `that has no merge-asked mark for that number`; (c) `and set the mark` after the `CLOSED` and `NONE` clause; (d) `sets a cleanup-pending mark in the run note and`; (e) `it tells the person what to do`. Without (a) and (b) the merge question repeats at every wake (spec section 5 item 2: "repeated wake asks nothing"; item 4: the cleanup-pending mark).
Fix: in Task 6 add these phrases to the matching rule lists (`ask_and_mark`: (a) and (b); `tokens`: (c); `cleanup`: (d) and (e)), copied exactly from the Task 1 text, and in Task 7 add one mutation pair per clause (delete the clause; the `old in block` assertion holds). Also pin the green-checks condition and the no-notice-after-merge rule: add the phrases `shows at least one check and every bucket` and `No notice is sent for a number whose merge check already read` to the `notice` list, with a mutation that replaces `at least one check` by `zero checks`.

### R2-1 Blocking (Decision): the backticked script path trips an existing test

Task 1 Merge check holds the backticked span `~/.claude/skills/sc-closeout-protocol/scripts/branch-landed.sh <PR>`. `_REPO_CODE_SPAN_RE` in `tests/skills/test_worker_contract.py` (third alternative, line 942) matches a backticked token that ends in `.sh` and is followed by a space and text; `_check_repo_setup_gated` (lines 953 to 963, run on the whole contract by `test_every_repo_setup_line_is_gated` at line 1200) then requires the child-setup gate phrases on that line, which it does not hold. The full contract suite named in Tasks 1 and 7 cannot pass.
Fix: in Task 1 write the path without backticks, for example `the coordinator runs the read-only script ~/.claude/skills/sc-closeout-protocol/scripts/branch-landed.sh once, with <PR> as its argument`, and change the Task 6 `tokens` phrase `branch-landed.sh <PR>` once` to the same plain wording (no backticks around the path). Confirm no other backticked span in the Task 1 text ends in .sh, .py, .js, .ts, .rb or .pl, and none starts with a verb of the first alternative.

### R2-2 Blocking (Missing): the cleanup order markers do not include the commands

Task 6 `_pm_problems` orders the markers `Archive and then delete worktree`, `After the yes it runs`, `It then runs exactly`, which are sentence openers, so swapping the `archive <worktree>` and `retire <worktree> --apply` commands that follow them passes.
Fix: in Task 6 add two ordering markers after `After the yes it runs` and `It then runs exactly` respectively: the text `/sc:worktrees archive <worktree>` as it occurs right after `After the yes it runs ` and the text `/sc:worktrees retire <worktree> --apply` as it occurs right after `It then runs exactly `, using the plain phrases `After the yes it runs `/sc:worktrees archive <worktree>`` and `It then runs exactly `/sc:worktrees retire <worktree> --apply``, and in Task 7 add a mutation that swaps the two commands.

## Medium findings (6), follow-up candidates, not repaired

A-2 (no notice after merge, folded into the A-1 fix), R3-1 (two command-file lines say "the person's arguments"), R3-2 (guide routing row 304 still says person only; spec gap), R3-3 (cause values `lessons` or `pinned` not named in the plan text), R3-4 ("in the same turn" dropped from D3), the checks-read condition (folded into the A-1 fix).

## Discarded

R2-3 (idle check unpinned) is refuted: plan Task 6 `not_done` holds `when either check fails it tells the person and sends nothing` and Task 7 has a mutation for it.
