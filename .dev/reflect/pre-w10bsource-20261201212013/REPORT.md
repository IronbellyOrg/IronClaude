```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.70   # Tier 1 card of the plan's own author; reviewer cards calibrated 0.73 and 0.78
citations_total: 43
citations_revalidated: 43
citations_dropped: 0
citations_inferred: 6         # orchestrator facts (a) to (e) and INV-001, not checkable from repo files
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, Tier 2): plan for the live-test record, issue 818 W10b

Spec: `.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/source.md` (the plan was rebuilt twice; the review ran against the first plan and then re-reviewed on changed lines plus prior blockers).
Final plan: `/home/coder/workspaces/worktrees/IronClaude/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/TASK-WF-w10BSource-20261202-053413.md` (5 tasks, 3 phases). Run folder: `/home/coder/workspaces/worktrees/IronClaude/issue-818/.dev/reflect/pre-w10bsource-20261201212013/`.

## Verdict by review

| Review | Scope | Blocking | Medium | Note | Result |
|---|---|---|---|---|---|
| 1, Tier 2 full (2 reviewers, blind calibration, adversarial merge, evidence check) | first plan | 4 | 5 | 3 | FAIL, route regenerate |
| 2, re-review (2 reviewers) | regenerated plan | 2 | 3 | 0 | FAIL, route surgical |
| 3, re-review (1 reviewer) | repaired plan, changed lines plus prior blockers | 0 | 5 open | 0 | PASS |

Final finding counts: blocking 0, label_high 0, medium 5, note 0. Two fix cycles were used (the limit).

## Blocking findings found and repaired

- Review 1, M1: the plan cited line 18 of `docs/designs/issue-pipeline-fu1.md` as the owner's recorded acceptance. It is the sentence the owner is told to send, with `#<N>` still in it. The worker row now says "none recorded". Fixed in the regenerated plan.
- Review 1, M2 (Safety): the plan forbade printing the `--settings` JSON but prescribed the raw `ps -o args=`. The plan now uses one filtered loop that prints counts only. Fixed.
- Review 1, M3 and M4: the `grep -c` token check and the `git diff origin/integration` check could not prove what they claimed. Replaced by a token-list check and a fixed start commit plus `git status --porcelain`. Fixed.
- Review 2, N1 and N2: the replacement token-list check failed on an honest file (it swallowed the closing quote of the quoted loop), and the secrets check could pass a file holding a key. Both rewritten and tested against an honest and a dishonest sample (`artifacts/check-sample-honest.md`, `artifacts/check-sample-dishonest.md`). Fixed.

## Medium findings still open (follow-up candidates; no repair was made)

- N3: the second count of the filtered loop adds all other mode tokens into one number, counts any argv word equal to `plan`, and misses `--permission-mode=<mode>`. Context only, never a verdict.
- N4: Task 2, row 2 asks for a claim-marker count that is not one of the commands the Constraints allow; the first pattern also needs `grep -F` to be literal. Reviewer B graded this Blocking and reviewer A graded it Medium; kept Medium because the row is `unobserved` either way and no acceptance check rests on it.
- N5: the plan lets the executor use the 2026-12-01 planning-time process counts when it cannot read, while another bullet says not to freeze counts.
- N6: the secrets check flags a line that starts with `claude --`, so an honest file that lists `claude --version` on its own line fails loudly. Write the command inline in backticks.
- N7: the "no raw argv" claim is checked by a heuristic: a `ps -ef` paste, an argv quoted mid-sentence, or an environment line with no secret shape passes. No secret is exposed by it.
- Also: the source forbids a login name beyond what the repo already publishes; neither the Constraints nor any check covers it.

## Other things the coordinator should know

- Reviewer 1 of review 1 and one reviewer of review 2 self-report as an OpenAI model, not the pinned Claude alias. Identity is `requested-pinned` (unverified); `identity_mismatch_suspected: true`.
- The adversarial merge ran inline (see Skipped steps). Its 0.93 agreement is weaker evidence than a real two-agent debate.
- The conflict list with issue 818's text (six items, item 3 corrected) is in `source.md` section 7 and Revision 1; the plan makes it a reporting step of the run that executes the plan, not part of the file.
- `docs/designs/issue-watcher.md` line 775 still says the live-test record "is written by the owner during FU-1", which section 14.1.2 of the runbook contradicts. Out of this plan's scope; not changed.

## Skipped or weakened steps

- Wave 0 step 0.4: the input tree hash covers 6 files (the two plan files and the four repo files the plan quotes), not every file the plan names; the live-test file does not exist yet. Recorded in `artifacts/input-snapshot.yaml`. The Wave 5 re-hash of the input tree was not run (the plan and source were rebuilt on purpose between reviews, so a re-hash would have shown the drift by design).
- Wave 0 step 0.3: no `--help` probe of the adversarial skill; the skill loading at Wave 4 served as the probe.
- Wave 0 step 0.5b: the executor class was not given by flag or environment; recorded from self-knowledge (the plan's author is the sonnet class), which removed sonnet from the reviewer pool. The calibrator is also the sonnet class, so the three-way split of executor, reviewers and calibrator is degraded (`calibrator_diversity: degraded`).
- Wave 1B.0 and 1C: the requirement extraction and the Tier 1 card were done inline by the orchestrator, not by the `requirements-analyst` and `root-cause-analyst` agents. The Tier 1 card was written by the plan's own author.
- Wave 1D ran in parallel with Wave 3, not before the tier decision (the tier was pinned by `--tier 2`, so it changed nothing).
- Wave 3B.0: the reviewer briefs carry pointers and line ranges to the spec and plan files, not the inlined text (the three required sections are kept).
- Wave 4: advocates, Round 2 and the invariant probe ran inline in the orchestrator, because the two advocate sub-agents never returned. `fallback_mode: true`.
- Wave 5: `merged-verdict.yaml` was written from the adversarial return contract (`merge_method: adversarial`, with the inline caveat). The evidence-validator ran on review 1 only (43 citations, 0 dropped, 2 rows adjusted). Reviews 2 and 3 were not evidence-validated. The `audit-validator` and the memory write (`docs/memory/reflect/`) were not run.
- Reviews 2 and 3 used `reflect-reviewer` agents only: no blind calibration, no adversarial merge, no per-card calibrator for those cards.
- Wave 1A: no auggie search and no codegraph lookup (a docs-only plan; the files were Read directly).
- Wave 6 and Wave 7: not applicable (no `--remediate`; UC-1 has no promotion).
- No `metrics.json` and no `runs.jsonl` line were written.
