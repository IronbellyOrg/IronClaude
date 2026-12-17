```yaml
contract_version: 1.8.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.84
citations_total: 15
citations_revalidated: 15
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
merge_method: null          # see "Merge is not a real adversarial debate"
```

# Reflect report (pre-execution, Tier 2): issue-watcher claim handoff plan

Plan: `.dev/tasks/to-do/TASK-WF-planDecision6BFo-20261114-174909/TASK-WF-planDecision6BFo-20261114-174909.md`
Source: `.dev/tasks/to-do/TASK-WF-planDecision6BFo-20261114-174909/source.md`
Supersedes the Tier 1 report in `.dev/reflect/pre-planDecision6BFo-20261114175800/REPORT.md`.

## Result in one paragraph

Three reviewers on three model classes (sonnet, haiku, opus) reviewed the plan as it stood after the first round of fixes. Two reviewers returned FAIL and one PASS-WITH-NOTES. After adjudication, 2 findings were confirmed blocking, 7 confirmed or partly confirmed as medium, 6 as minor, and 2 were rejected. All 15 cited-and-kept findings passed an independent evidence re-read with 0 drops. The confirmed findings were applied to the plan afterwards (it now has 19 tasks).

## Honest status: why this is `partial`

- **Merge is not a real adversarial debate.** The orchestrating agent that `sc-adversarial-protocol` was delegated to did not dispatch the advocate agents or the merge agent. It adjudicated every finding alone by re-reading the code (its own transcript says so, and the evidence validator confirmed the folder holds no advocate output). The protocol allows only two merge methods: `adversarial`, or `single-reviewer-fallback` after the adversarial skill proves unavailable. Neither is true here, so `merge_method` is recorded as `null` and this state is MALFORMED by the Wave 4 rule. The content of the adjudication was evidence-checked, but the debate pressure that the protocol exists to apply did not happen. Its convergence score of 0.53 is the orchestrator's own measure (cards whose grade matched its ruling), not a debate result.
- **Calibration is degraded.** The three calibrators could not be a disjoint model class from the three reviewers (only three classes exist here), and the executor class was not resolved.
- **The plan changed after review.** The fixes were applied after the input snapshot, so `input_drift_detected` is true by intent (artifacts/input-snapshot.yaml holds the reviewed hashes). The revised plan has not been reviewed again.

## Reviewer cards and blind calibration

| Reviewer | Class | Persona | Verdict | Own confidence | Calibrated |
|---|---|---|---|---|---|
| 1 | sonnet | analyzer | PASS-WITH-NOTES | 0.80 | 0.85 |
| 2 | haiku | qa | FAIL (3 blocking) | 0.96 | 0.85 |
| 3 | opus | refactorer | FAIL (2 blocking) | 0.78 | 0.83 |

Cards: `reviewer-cards/reviewer-{1,2,3}-card.md`. Merged findings: `adversarial/adversarial/merged-findings.md`.

## Merged findings (adjudicated, evidence re-read)

| ID | Verdict | Severity | Task | Plan change made |
|---|---|---|---|---|
| M1 | CONFIRMED | blocking | 9 | Adoption now reads `dispatch.json` `claimed` entry and `issue-summary.md`, not `worktree.json` (a `--pipeline none` claim writes none) |
| M2 | CONFIRMED | blocking | 3, 9 | New adoption row keyed (issue, stage) before `worker-start`; plan-hash rows hang under it; `uncertain` launches are never restarted |
| M3 | PARTIAL | medium | 3, 9 | Tests assert at most one start and one continuation across crashes |
| M4 | CONFIRMED | medium | 3 | `init` creates the 0700 directory and 0600 lock file; `LockHeld` means retry |
| M5 | PARTIAL | medium | 4, 6, 17 | Status move is reported as `status_seen`, never required (it follows the owner's recorded approval-flow decision 3, answer A) |
| M6 | PARTIAL | minor | 5, 6 | Read-only test reworded: no mutation, fixed GraphQL allowed |
| M7 | PARTIAL | minor | 11 | Prompt constants and input lists named |
| M8 | PARTIAL | minor | 8 | The live run uses a throwaway brief |
| M9 | CONFIRMED | minor | 4 | Login-to-id mapping stated |
| M10, M11 | REJECTED | none | 17, 19 | None |
| M12 | PARTIAL | medium | 17 | `SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:261-268` added to the check list |
| M13 | PARTIAL | minor | 12 | `tests/commands/test_issue_command.py` added |
| M14 | CONFIRMED | medium | 14, 16 | Plugin guard copy and its byte-identity test named |
| M15 | CONFIRMED | medium | 14, 15 | `orca_worktree.py pending` subcommand; Task 14 split into two tasks |
| M16 | CONFIRMED | medium | 7, 9 | `WORKER-CONTRACT.md:304` Worktree slot extended; Task 7 template line test added |
| M17 | CONFIRMED | minor | 5 | `_argv_rest_page` reuse stated |

Wording overstated by the reviewers and corrected by the validator: M1 (the plan does name a source for the claim's own folder; the gap is in Task 9 only), M12 (only lines 262-264 become stale, not 265), M13 (the real exposure is test lines 172 and 174, not the default).

## Evidence validator

15 findings (M1 to M9, M12 to M17) re-read: 15 verified, 0 dropped, 3 with overstated wording (above). A zero-drop pass is recorded as a flag, not as a clean signal: the earlier Tier 1 pass dropped one clause, and these cards were produced by readers that had the repo open.

## Not done

- No debate rounds with advocates (see above). To get one: re-run `/sc:reflect --mode pre ... --tier 2` and require the advocate dispatch.
- The 19-task plan after the fixes has not been reviewed.
- Orca runtime facts (worker-start, ask and reply) are untested by design; they are the first live test.
