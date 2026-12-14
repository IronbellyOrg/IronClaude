# Variant 3: design spec for issue 1319

## 1. Route model

This variant treats routing as a small, testable decision table, not a count-only heuristic. The acceptance criteria are fixed inputs, not questions to reopen (/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/issues/1319/issue-summary.md:52-61).

Proposed signature, preserving the seven existing positional inputs and adding keyword-only state:
```python
def route(blocking, label_high, medium, regenerated_already=False,
          forced=None, regenerations=0, owner_order=False, *,
          review_number=1, fix_cycles=0, medium_pass_used=False):
```
`blocking`, `label_high`, `medium`, `regenerations`, and `fix_cycles` are non-negative integers, excluding booleans; `review_number` is a positive integer, excluding booleans. The three boolean inputs require actual booleans. Invalid inputs raise `ValueError`; the CLI converts these to a nonzero argument error without JSON success output.

`route()` remains pure and returns `(route_name, accepted_force)`. The CLI prints exactly `{"route": <name>, "forced": <boolean>}` and writes nothing. Preserve that existing JSON surface (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:125-136).

Add `medium` as an internal route name, meaning a Medium-only surgical operation. Keep public forced choices `none|surgical|regenerate`; do not expose a force that can bypass Medium eligibility. `escalate` is an output, not a forceable choice. Separate the forced-choice tuple from the output-route vocabulary.

Definitions: B/H/M = the three counts; R = review_number; C = fix_cycles; U = medium_pass_used; A = regenerated_already; G = regenerations; O = owner_order. Eligible first review F means `R == 1 and C == 0 and not A and G == 0 and not U`. Any contrary historical evidence makes this a later review, even if R was omitted. H alone does not require regeneration when B and M are zero: retain the clean-plan behavior, while adding the owner's explicit zero-blocker M>=10 exception.

The following two tables are exhaustive, first matching row wins. A dash means any valid value. Apply the force table first, then the automatic table wherever it says automatic.

| Situation | B | M | F | C | U | forced | O | Printed route; forced |
|---|---:|---:|---|---:|---|---|---|---|
| Blocker budget exhausted, including a blocker found in the final review | >0 | - | - | >=2 | - | any | - | escalate; false |
| First-review more-than-six guard | >6 | - | yes | 0 | no | any | false, or no force | regenerate; false |
| Explicit first-review owner opt-out | >6 | - | yes | 0 | no | none | true | none; true; FAIL must still be marked |
| Explicit first-review owner targeted repair | >6 | - | yes | 0 | no | surgical | true | surgical; true |
| Explicit first-review owner regeneration | >6 | - | yes | 0 | no | regenerate | true | regenerate; true |
| Opt-out, except the preceding guard/cap | - | - | - | - | - | none | - | none; true; blockers are not waived |
| Requested regeneration is no longer legal | - | - | no | - | - | regenerate | - | automatic; false |
| Legal requested regeneration | - | - | yes | 0 | no | regenerate | - | regenerate; true |
| Requested targeted blocker repair | >0 | - | - | <2 | - | surgical | - | surgical; true |
| Requested targeted Medium repair | 0 | >0 | - | - | false | surgical | - | medium; true |
| Nothing eligible to target | 0 | 0, or >0 with U | - | - | - | surgical | - | none; false |
| No force | - | - | - | - | - | absent | - | automatic; false |

| Automatic situation | B | H | M | F | C | U | Printed route |
|---|---:|---:|---:|---|---:|---|---|
| Any exhausted blocker process | >0 | - | - | - | >=2 | - | escalate |
| First review crosses Medium threshold, including zero blockers | >=0 | - | >=10 | yes | 0 | no | regenerate |
| First review crosses blocker or HIGH threshold | >0 | >=6 or B>=4 | <10 | yes | 0 | no | regenerate |
| First review below all thresholds | 1..3 | <=5 | <=9 | yes | 0 | no | surgical |
| Later review after surgery | >0 | any | any | no | <2 | - | surgical |
| Later review after regeneration; includes B=7 and G=3 legacy input | >0 | any | any | no | <2 | - | surgical |
| No blockers, eligible first review | 0 | any | 1..9 | yes | 0 | false | medium |
| No blockers, any later review | 0 | any | >=1 | no | any | false | medium |
| Medium pass already consumed, including the final review | 0 | any | >=1 | no | any | true | none |
| Clean review, including after either kind of repair | 0 | any | 0 | either | any | either | none |

`owner_order` cannot defeat later-review regeneration prohibition, Medium single-use, or the blocker budget. It retains only the first-review exception to the more-than-six guard. A force accepted earlier is not sticky: later reviews recompute the route.

Remove `REGEN_CAP`, not merely change 3 to 1. Keep G as compatible historical metadata and a nonzero-history veto on regeneration; it is not a remaining allowance. The old guard and counter are independent branches today (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:65-112). Replacing them with one first-review condition avoids a second threshold policy.

Budget definition: the blocker process has at most two replacement cycles and three reviews including the initial review. A first-review regeneration consumes one replacement cycle, even when M alone triggered it; a later blocker surgery consumes another. The separate Medium surgery and its final review consume neither. Never reset the budget on a new package or a new invocation. R counts all completed reviews; C, not R alone, enforces the blocker cap.

## 2. State

Persist state in the package contract, not in coordinator memory. The existing contract documents additive fields, text edits, and contract version 1.1 (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:19-35). Keep version 1.1.

| Contract key | Proposed meaning and writer |
|---|---|
| `review_number` (new) | Ordinal of the latest completed, valid review in this lineage, including a Medium final review; `mark` writes it. A new unreviewed package may carry 0 until its first review. |
| `medium_pass_used` (new) | Boolean; false until a Medium replacement is placed, then permanently true throughout that lineage; `mark` writes it. |
| `review_pending` (new) | Boolean; true on a replacement until its required review completes; `mark` writes it. It makes an interrupted placement fail the publish gate. |
| `fix_cycles` (clarified) | Replacement cycles charged to the blocker process, 0..2; never incremented for Medium surgery; only `mark` writes it. |
| `regenerations` (retained) | Historical count; the regeneration link call derives old count plus one, repeated link calls are idempotent; surgery carries it unchanged. No numerical regeneration cap. |
| `remediation_route` (expanded) | `surgical|regenerate|medium`; `place` writes the two surgical variants; `mark` writes regeneration links. |
| Existing verdict keys | `review_verdict`, `open_blockers`, and `reviewed_plan_sha256` remain owned by `mark`. A new replacement never inherits a verdict or a reviewed digest. |

CLI additions: `route --review-number <positive-int> --fix-cycles <nonnegative-int> [--medium-pass-used]`; defaults remain 1, 0, false for direct legacy callers, but the coordinator must pass reconstructed state explicitly. Existing `--regenerated-already`, `--regenerations`, `--owner-order`, `--forced`, and count flags remain accepted.

Add `place --route surgical|medium`, default surgical. It reads the old contract before writing any new file, checks eligibility and budget, carries history, and calls `mark` internally for the new state keys and `fix_cycles`; it must not become a second writer of verdict keys. Medium placement requires zero blockers, positive Medium count, and U=false; surgical placement requires blockers and remaining budget. Preserve existing validation of identifiers, paths and counts.

Add `mark --review-number <n> --medium-pass-used true|false --review-pending true|false --review-pass`; retain all existing mark flags. `--review-pass` and `--review-fail` are mutually exclusive. PASS writes `review_verdict: PASS` and empty `open_blockers`, so a genuinely reviewed correction can clear stale FAIL state without manual YAML editing. Completed verdict updates require `--review-digest` and pending=false; pending=true cannot claim PASS or add a reviewed digest. Reject a decrease of R, C or U, duplicate state keys, malformed booleans, and out-of-range C before changing anything.

After each valid review, the coordinator calls `mark` with that review's R, C, U, pending=false, digest, and PASS or FAIL plus the actual blocker ids. After a replacement is placed, its link/state call retains R, sets pending=true, carries U or consumes it for Medium, and increments C only for the blocker process. A regeneration link call applies this same transition before its new review. Repeating a link call derives the same values from its predecessor, never increments twice.

`place` must carry state through its existing file construction rather than copying the entire contract. That construction currently carries only regeneration history, not old verdicts (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:734-763). Wave 5 must merge and preserve all state keys.

Old packages remain readable by `gate`: absent new keys are not a contract error. For new contracts, gate validates state types/duplicates and refuses pending=true as `E-PLAN-CONTRACT`, independently of verdict and digest. This extends, rather than replaces, its existing digest/open-blocker checks (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1019-1078).

For `--revise`, use explicit contract state first; otherwise reconstruct from report ordinals and predecessor contracts. A package with no remediation history and a supplied first report starts at R=1, C=0, U=false. G>0 or a predecessor proves it is not first; G=3 never authorizes another regeneration. Missing Medium state in a genuinely old package means false because the prior protocol had no Medium pass. Preserve an existing C; otherwise reconstruct replacement cycles from links. If lineage evidence is missing or contradictory, refuse automatic remediation with `E-REMEDIATE-STATE`, name the missing evidence, and do not guess a fresh budget. Gate compatibility is not permission to invent remediation history.

## 3. Wave 4R sequencing

The protected copy/archive/place order is already explicit (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:41-57). Keep it for both surgical variants.

1. Obtain a valid first review or the supplied external review; incomplete, unreadable, or unavailable review is not zero findings. Record the review state and digest through `mark`, then call `route` with explicit history.
2. On `none`, change no plan text. If B>0 because repair was disabled, keep FAIL and the blocker ids; do not hand off or publish. A clean result may finish after the gate. U=true with only Medium findings reports them and finishes without another repair.
3. On first-review `regenerate`, create a replacement through Waves 0..3 using the old source and relevant findings. A failed generation archives nothing. Once its gate passes, archive the original, link the replacement immediately with `mark`, set pending=true and C=1, then run its review. Do not run `place` for regeneration. All subsequent routes are later-review routes.
4. On blocker `surgical`, call `reserve`, `prepare`, then the blocker-only reviser. Check original/report/checkout integrity, validate its fix map, run the Wave 3 gate on the copy, `archive` the predecessor and `place --route surgical`. The placement state's internal `mark` increments C and carries R/U/G, with pending=true and no reviewed digest.
5. Run the independent blocker re-review, using the supplied whitespace-insensitive diff and prior blocker ids. Mark its actual verdict/digest and increment R once. Only this re-review can establish that blocker repairs finished. If blockers remain, reroute: another surgery when C<2, otherwise escalate. Medium findings never replace this required blocker re-review.
6. When the current valid review has zero blockers and M>0, and U=false, take `medium` unless the first-review regeneration threshold applied. Run `reserve`, `prepare`, the Medium-only reviser, integrity/fix-map checks, and the Wave 3 gate; then `archive` and `place --route medium`. Reuse `release` and `restore` on the same failures as blocker surgery. C is unchanged; `mark` inside placement sets U=true and pending=true. No state on the predecessor is consumed by a failed placement.
7. Run exactly one fresh, read-only final review of this Medium replacement. The brief includes the placed candidate, archived baseline, coordinator-supplied diff, prior Medium ids, source requirements, and a statement that Medium is non-blocking. Check prior Medium repairs and changed behavior/dependencies for new blockers; retain unchanged context without widening the review into unrelated cleanup. Mark R+1, U=true, pending=false, actual verdict, and candidate digest. This review is outside the blocker budget even when it is the fourth review overall.
8. If that final review finds a blocker, return to step 4 only with remaining C budget; otherwise escalate immediately. A later blocker re-review is a blocker-process review, not a second Medium final review. Carry U=true forever; new or surviving Medium findings are reported, never sent to another Medium reviser.
9. On success, gate the final package, merge Wave 5 fields without overwriting state, and perform the requested handoff. Pending review, failed review, or digest mismatch prevents publication. A snapshot failure stops the run, not an opportunity to publish the old reviewed hash for the new plan.
10. On escalation, mark FAIL with the real open ids, C and digest; retain the last package. For unattended work, end partial with blockers in unresolved. For a worker with no user, keep one stop definition: no push and no `/sc:pr-submit`; the issue result stays three lines, outcome partial, and the final response ends with `DECISION NEEDED:` naming blockers and head sha. Broaden its trigger from the removed regeneration cap to any exhausted blocker budget or refused plan gate. The current definition supplies these outward-action safeguards (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:91-93).

## 4. Reviser design

Keep one agent and its exact `Read, Edit, Grep, Glob` allowlist; no new tool or agent. The current role, method and output restrict ids to blockers (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/agents/workflow-reviser.md:15-35). Replace those parts word for word as follows:

- Description opening: “Restricted reviser for workflow Wave 4R. Repairs only the finding ids selected by a blocker-only or Medium-only brief, on a private copy of a plan, one finding per Edit call, and returns a fixmap-v1 block.” Keep the existing safety explanation and other metadata unchanged.
- Trigger: “Always invoked with a brief naming pass_kind (blocker or medium), the copy path, the review report, and selected finding ids.”
- Role: “Repair only the selected finding ids of the stated pass_kind, on the copy path given in the brief and nowhere else. Missing pass_kind, mixed grades, an unknown id, or a Medium pass with an open blocker is invalid: make no edit and return the reason.”
- Method 2: “Prefer deleting or narrowing text. Cite the finding id on every addition. In a blocker pass leave Medium and Note findings alone. In a Medium pass leave blocking and Note findings alone; never turn an unselected finding into extra repair work.”
- Output: “End with a fixmap-v1 block: one line per selected id, applied or rejected, and one sentence of reason; also report bytes added and deleted per finding id. Do not grade your own work.”

In the remediation ref section 3, replace the single brief bullet with two locally scoped briefs, not a global edit to another loop's prompt. The existing shared prompt is specifically for the critique loop and explicitly says to leave Medium alone (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/document_review_loop_prompts.md:3,54-67). Keep that shared file unchanged.

Blocker brief: “pass_kind: blocker. Repair only the blocking findings {{IDS}} in {{CANDIDATE}}. Leave Medium and Note findings alone. Prefer deleting or narrowing text; add only what a selected finding requires, cite its id on every addition, and report bytes added and deleted per id. Use one exact unique Edit per finding. Return a fixmap-v1 block with exactly the selected ids and applied or rejected actions; do not award yourself a PASS.”

Medium brief: “pass_kind: medium. The current completed review has zero blocking findings. Repair only the Medium findings {{IDS}} in {{CANDIDATE}}. Leave blocking and Note findings alone. Prefer deleting or narrowing text; add only what a selected finding requires, cite its id on every addition, and report bytes added and deleted per id. Use one exact unique Edit per finding. Return a fixmap-v1 block with exactly the selected ids and applied or rejected actions; do not award yourself a PASS.”

Both briefs also carry the existing untrusted-report rule, no-command rule, candidate-only boundary, fresh-context boundary, and integrity checks. The coordinator builds disjoint blocker and Medium id sets from graded rows, rejects duplicated or ambiguous ids, and rejects a fix map with extra/missing ids, duplicate rows, or unsupported actions before archive. A rejected selected Medium finding is reported; it does not create another Medium pass. A rejected blocker stays open for its re-review and budget decision.

Refresh /home/coder/workspaces/worktrees/IronClaude/issue-1319/plugins/superclaude/agents/workflow-reviser.md byte for byte. Preserve the permission, fail-closed, untrusted-data and mirror tests; add tests for both pass kinds and invalid/mixed briefs in /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/agents/test_workflow_reviser_readonly.py. Its existing checks cover tool widening and the plugin twin, not pass selection (/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/agents/test_workflow_reviser_readonly.py:22-55).

## 5. Shared wording

Use these exact replacement bullets; keep each a single physical line in the source, with the existing five-bullet order. Existing pins require the S2 opening, three substrings, and unchanged S4 (/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_implement_severity_static.py:504-515).

S2:
> - Minor findings never fail a review: the reviewer records them in its report as notes, the verdict is PASS (with notes), and work proceeds. Everything else is recorded and never blocks; outside the workflow plan-review exception below, it never starts a fix pass and never appears in a reviser brief. A real defect in substance that nothing named rests on is **Medium**. A defect of form only (wording, formatting that changes no value a reader or a program uses, a wrong tag, label, citation or line number on a true statement) is a **Note**. Apart from the unknown-consumer case, the label a reviewer used (CRITICAL, IMPORTANT, MAJOR, High) is information and never the grade. Only blocking findings produce FAIL. Outside that workflow exception, Medium and Note findings are not rechecked in later rounds. In `/sc:workflow` plan review, Medium findings count toward first-review regeneration; otherwise, after a completed review confirms zero blockers, repair Medium findings once in a separate Medium-only surgical pass and run exactly one final review. Further Medium findings are reported, not fixed. This exception does not change `/sc:implement`.

S3, needed to avoid contradicting an allowed fourth overall review:
> - A review loop (review, fix, re-review) runs at most 2 fix cycles (3 reviews), then escalate to the user with the open blocking findings; never run a fourth blocker-process review and never pass open blocking findings. Only `/sc:workflow` plan review adds one separate Medium-only pass and its single final review outside that cap; a new blocker returns to the remaining blocker budget, without resetting it.

Medium bullet:
> - Among minor findings, one that describes a real but non-blocking weakness (not wording, formatting or style) is Medium. A Medium finding never fails a review. In `/sc:workflow` plan review, it counts toward first-review regeneration and otherwise is repaired once in the separate Medium-only surgical pass after a completed review confirms zero blockers, followed by exactly one final review; further Medium findings are reported, not fixed. Outside that workflow exception, a Medium finding never triggers a fix pass and never appears in a reviser brief. The reviewer lists remaining Medium findings under `follow-up candidates` with evidence; the top-level session asks the user once per run, and again at any escalation halt, whether to open an issue for the list, and creates no issue without the user's answer. A review run without a user present (such as `--unattended`) only records the list. The `/sc:implement` severity model is unchanged.

Replace S2 and S3 identically in all eleven copies below; their other loops acquire no Medium repair permission. Do not change S1, S4 or S5. The verbatim-copy test locates S1..S3 dynamically, so it continues to pass without weakening assertions (/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_rule.py:181-204). Source inventory, also the change list, is:

| File read and affected source lines | Rough changed lines |
|---|---:|
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/output-styles/pragmatic.md:319-323 | 3 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/agents/reflect-reviewer.md:120-121 | 2 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/agents/rf-qa.md:109-110 | 2 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/agents/rf-qa-qualitative.md:109-110 | 2 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md:12-13 | 2 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md:28-29 | 2 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/documentation_expert_qa_prompt.md:29-30 | 2 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md:28-29 | 2 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/templates/documents/agent_template_qa.md:162-163 | 2 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/templates/documents/skill_template.md:830-831 | 2 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:645-646 | 2 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:656-657 | 2 |

Other listed wording dispositions:
- /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:3,19: replace the introduction with “Workflow repairs blocking findings first and, once a completed review confirms zero blockers, repairs Medium findings once in a separate surgical pass followed by one final review. Every repair is on a copy placed as a new package; Note findings are never repaired.” Replace the table with section 1's ordered rule, not an exception footnote attached to the old zero-blocker row.
- /home/coder/workspaces/worktrees/IronClaude/issue-1319/docs/designs/surgical-remediation.md:45-73,130-158: update active route table, sequence, diagram labels and acceptance statements together; add “The routing and Medium-pass rules below supersede the earlier blocker-only design under issue 1319.” Keep the historical problem and dated owner-decision records labelled historical, not rewritten as new decisions.
- /home/coder/workspaces/worktrees/IronClaude/issue-1319/docs/developer-guide/review-severity-rule.md:22-30,104-109: retain the explicitly historical table as history, and immediately add “Workflow plan review now has one separate Medium-only surgical pass and one final review after a completed review confirms zero blockers, outside the blocker cap; first-review routing may instead regenerate, and later Medium findings are reported without another pass. Other review loops and `/sc:implement` keep their own rules.” Add the workflow exception to the change recipe and current-rule introduction, so the historical table cannot be mistaken for today's policy. Do not refresh unrelated historical line references.
- /home/coder/workspaces/worktrees/IronClaude/issue-1319/docs/user-guide/commands.md:826-829 and /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/commands/workflow.md:44,54,95,100-102: use “Workflow can regenerate only after the first review. Later blocker repairs are surgical within the remaining two-cycle blocker budget. After a completed review confirms zero blockers, remaining Medium findings receive one separate Medium-only surgical pass and exactly one final review outside that budget; further Medium findings are reported, not fixed, and Note findings are never repaired.” Explain force clamping alongside the flags, including that opt-out never clears blockers.

Leave the implementation-severity tests and protocol unchanged. Preserve the exact required S2 substrings through scoped sentences, not a misleading quoted legacy assertion. Leave the edit-table fixture rows untouched: the proposed edits do not change their cap/at-cap fragments or other-loop repair instructions; sweep rows pin those separately (/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/fixtures/review_severity_sweep_edits.yaml:31-190). Keep /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_mapping.py unchanged: its cited no-Medium-reviser wording belongs to the separate critique loop (/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_mapping.py:47-81).

## 6. Other prose

In the remediation ref, sections 1/5 lose all regeneration-cap precedence and second-regeneration escalation language; sections 2/3/4 gain separate scopes and final-review wording; section 6 gains state transitions, one mark per completed review plus replacement-state calls, and the common stop definition. Keep archive rollback and integrity controls. The existing “mark once after the last cycle” statement must change, because persisted review state must precede replacement (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:51-57).

In the workflow skill, change the advisory-review boundary, Wave 4R, Wave 5 preservation list, Will and Will Not together. Those currently prohibit all Medium edits and list a limited contract preservation set (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/SKILL.md:95-117). Will Not becomes “Never edit a plan in place, repair Note findings, combine blocker and Medium ids in a reviser brief, regenerate after the first review, repeat a Medium pass, or exceed the remaining blocker budget.”

Update the return-contract reference with the fields and writer table in section 2, plus pending-review gate behavior. No new top-level workflow option is needed: review-number and state flags belong to the helper, not to source parsing. The command file explains restored state on `--revise`; its public remediation choices remain unchanged.

Replace O8 word for word, preserving its original date and order id while recording the superseding decision date:
> - 2026-12-03 (O8), revised by the owner's 2026-12-12 decision: no plan is pushed with any open blocker. `/sc:workflow` may regenerate only after the first review; four or more blockers, six or more HIGH labels on a blocked plan, or ten or more Medium findings choose regeneration, including ten Medium findings with zero blockers. Every later blocker repair is surgical, whatever the counts, within the remaining cap of 2 fix cycles and 3 blocker-process reviews. One separate Medium-only surgical pass and exactly one final review run after a completed review confirms zero blockers, outside that cap. A new blocker in that final review returns to the remaining blocker budget; further Medium findings are reported, not fixed. The cap of three regenerations is removed.

Update O8's pinned fragments rather than changing unrelated orders; its existing assertion explicitly pins three regenerations (/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_worker_contract.py:4593-4599), matching the standing sentence being replaced (/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/core/WORKER-CONTRACT.md:325).

## 7. Tests

No tests run in this design-only task. Proposed tests use existing temporary-checkout fixtures, not a live model harness. Static text assertions prove documented instructions, not actual obedience by a reviser.

| Test to add or change | Assertion and current-code expectation |
|---|---|
| `test_route_first_review_boundaries` | Cross B=0/1/3/4/6/7, H=5/6, M=0/1/9/10. B=0,M=10 regenerates; H alone with B=M=0 stays none. New zero-blocker cases fail today. REQ-1319002/7/8. |
| `test_route_later_reviews_never_regenerate` | Both later-after-surgery and later-after-regeneration, B=1/4/7/100, H=0/6, M=0/10/100, with C=0/1; all blocked outputs surgical. Include A=true with default R and G=3 legacy history. Fails today. REQ-1319001/2/8. |
| `test_route_medium_eligibility_and_single_use` | B=0,M=3 gives medium, later M=10 gives medium, U=true gives none, B>0 never gives medium. Include C=2 to prove Medium sits outside cap. New behavior fails today. REQ-1319003/4/7. |
| `test_route_forced_precedence_matrix` | Every row of force table, O=true/false, all three forces, A/G contradictions, cap and U combinations. O cannot force later regeneration or replenish C. New barriers fail today. |
| `test_route_rejects_invalid_state` | Negative, bool-as-int, float, string and null counters; R=0; non-boolean A/O/U; unsupported forced route; CLI errors do not print success JSON. New inputs fail today. |
| `test_review_sequence_routes_and_budgets` | Run each sequence below through real route calls while carrying a state dict; assert every route, forced bit, C and U. No duplicated expected implementation predicate. Fails today. REQ-1319001..8. |
| `test_medium_place_carries_state_without_consuming_blocker_budget` | Full reserve/prepare/archive/place/mark sequence; old bytes unchanged, new id, medium route, U=true, C/G/R retained, pending=true, no inherited digest or FAIL. Fails today. REQ-1319003/6. |
| `test_completed_final_review_unlocks_gate` | Pending Medium replacement refuses; valid final review and mark allow gate; edit after digest refuses; final B>0 refuses. Missing/failed review never clears pending. New pending case fails today. REQ-1319005/6. |
| `test_state_links_are_idempotent_and_legacy_safe` | Repeated link/mark has one key each and no double increment; surgery and regeneration preserve U/C/R; missing new keys pass legacy gate; malformed/duplicated present state refuses before writes; missing lineage evidence cannot reset remediation. New cases fail today. |
| `test_medium_failure_restores_predecessor` | Gate, archive, place, and mark failure injection; release/restore preserves original bytes/state and no half-placed publishable package. Include a review report moved inside archive. Existing rollback regressions must remain green; Medium variant fails today. |
| `test_reviser_briefs_have_disjoint_scopes` | Assert the two exact brief headings, selected-id boundaries, no commands, unchanged allowlist/fallback checks, and plugin equality. New scope assertions fail today. |
| `test_workflow_exception_is_scoped_and_copied` | Pin workflow-only repair, single final review, no second Medium pass, unchanged implementation-model precedence, and all eleven verbatim copies. Add to existing remediation test module; fails today. REQ-1319009/10. |

Scenario rows, where `review(B,M) -> route` is a real route call and repair advances only its specified budget:
- First review (7,0) -> regenerate [C=1]; second (7,10) -> surgical [C=2]; third (0,10) -> medium [C=2,U=true]; final (0,4) -> none. Exactly one final review; Medium remains reported.
- First (1,3) -> surgical [C=1]; second (4,12) -> surgical [C=2], never regeneration; third (0,1) -> medium; final (1,0) -> escalate. No new blocker cycle is available.
- First (0,3) -> medium [C=0,U=true]; final (1,5) -> surgical [C=1]; blocker re-review (0,5) -> none, never another Medium pass.
- First (0,10) -> regenerate [C=1]; second (0,10) -> medium [C=1,U=true]; final (0,0) -> none.
- First (0,0) -> none; first (1,0) -> surgical; second (1,0) -> surgical; third (1,0) -> escalate. No fourth blocker-process review.

Replace the old regeneration-cap tests and prose pins, not their safety coverage. Today's old expectations include escalation after regeneration and a cap-equals-three assertion (/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_workflow_remediation.py:20-117), and its link-chain test actively expects repeated regeneration (/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_workflow_remediation.py:1172-1200). Change that chain case to verify historical counter carry without authorizing another regeneration.

## 8. Files and sync

Implementation order: write failing table/sequence tests; implement route and state validation; wire package transitions and pending gate; update reviser and sequencing; replace shared wording and O8/docs; refresh mirrors; run targeted and broad checks. Do not implement a generic workflow engine.

All proposed source changes outside the section 5 inventory are listed below. Counts are estimates of changed physical lines, not commitments to a 200-line ceiling.

| File | Rough changed lines |
|---|---:|
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py | 180-260 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md | 80-110 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/SKILL.md | 12-20 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md | 15-25 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/agents/workflow-reviser.md | 8-12 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/commands/workflow.md | 8-15 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/core/WORKER-CONTRACT.md | 1 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/docs/designs/surgical-remediation.md | 25-40 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/docs/developer-guide/review-severity-rule.md | 8-12 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/docs/user-guide/commands.md | 3-6 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_workflow_remediation.py | 250-350 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_worker_contract.py | 5-10 |
| /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/agents/test_workflow_reviser_readonly.py | 25-45 |

Refresh these plugin files byte for byte, each with the same rough changed-line count as its source: /home/coder/workspaces/worktrees/IronClaude/issue-1319/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py; /home/coder/workspaces/worktrees/IronClaude/issue-1319/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md; /home/coder/workspaces/worktrees/IronClaude/issue-1319/plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md; /home/coder/workspaces/worktrees/IronClaude/issue-1319/plugins/superclaude/skills/sc-workflow-protocol/SKILL.md; /home/coder/workspaces/worktrees/IronClaude/issue-1319/plugins/superclaude/agents/workflow-reviser.md; /home/coder/workspaces/worktrees/IronClaude/issue-1319/plugins/superclaude/commands/workflow.md. Their prior byte equality is UNVERIFIED except as a test requirement; do not claim it was checked here.

Do not assume development sync refreshes tracked plugin sources. Its read recipe targets development copies (/home/coder/workspaces/worktrees/IronClaude/issue-1319/Makefile:108-166); the build script copies existing plugin sources into distribution output rather than regenerating them from package source (/home/coder/workspaces/worktrees/IronClaude/issue-1319/scripts/build_superclaude_plugin.py:15-18,74-77). Refresh the six explicit plugin twins from their sources as an implementation step, then check byte equality.

Outside the issue's explicit allowed-plus-added list: the return-contract ref and its plugin twin (new additive state must be documented), the public command guide (otherwise user-facing behavior contradicts the feature), and plugin agent/command twins (required shipping/safety consistency). Obtain scope clearance before implementation if the original stop-and-ask restriction still applies. The eleven shared copies and two design/rule docs are already named by the issue addition. No implementation-severity file, shared critique prompt, or fixture edit is proposed. Generated development copies are not authored or staged.

Verification commands for the implementation session, from this checkout, not executed by this variant:
```text
uv run pytest /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_workflow_remediation.py /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/agents/test_workflow_reviser_readonly.py /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_worker_contract.py -q
uv run pytest /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_rule.py /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_implement_severity_static.py /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_review_severity_mapping.py -q
uv run pytest /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills /home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/agents -q
make lint
make sync-dev
make verify-sync
```
Finish with full `uv run pytest` and a diff/scope inspection proving the implementation-severity tests/protocol are untouched. Demonstrate the new tests fail against the pre-change routing and pass after, not merely that changed expectations pass. Keep this design task itself read-only except for its one requested specification file.

## 9. Risks and rejected alternatives

1. Highest risk: losing C or U across replacement, resume, or external revision permits endless repair or a hidden extra blocker cycle. Reject memory-only flags; persist and validate state, test complete sequences and failures.
2. Reject keeping REGEN_CAP=1 as a routing guard: it still makes legacy G=3 look like an exhausted regeneration allowance instead of a later surgical review. Consequence: incorrect escalation or another policy branch.
3. Reject using only regenerated_already to identify first review: a later surgical review might still regenerate. R plus historical vetoes handles both paths.
4. Reject resetting the blocker budget after regeneration or after the Medium final review: it permits extra blocker-process reviews. The Medium exception adds only its one pass/review, not a fresh blocker allowance.
5. Reject `surgical` with an implicit Medium scope inferred by the reviser: a missing count or stale brief could repair the wrong grade. A distinct internal route and explicit pass_kind make the boundary testable.
6. Reject adding another reviser agent or a Bash permission: it duplicates safety instructions or expands the untrusted-report attack surface. Keep the existing allowlist and integrity checks.
7. A Medium repair can introduce a safety blocker. Its one final review must inspect changed behavior and dependencies, not just whether old Medium wording disappeared; new blockers use only remaining budget.
8. An interrupted placed package must not look ready merely because it lacks a FAIL key. Reject digest carry-forward and add pending-state refusal; legacy absence remains accepted to avoid breaking old packages.
9. Reject a global “fix Medium” rewrite: other review loops and implementation QA would change without authority. Keep a workflow-only exception and prove the old implementation pins still pass unchanged.
10. Text pins alone do not prove orchestration works. Pair exact wording checks with pure route sequences and temporary-checkout state/gate tests; do not claim the restricted agent's real behavior was evaluated here.
11. Exact single-use across a crash inside a running review cannot be proven by contract counters alone. On ambiguous recovery, stop for evidence rather than silently launch a second final review; automatic replay is not part of this change.

## 10. Open questions you could not settle

- The original issue allows a narrow file list and says to stop before leaving it; this design needs the three categories of additions listed in section 8. Evidence needed: coordinator confirmation that implementation scope includes them, not a new policy decision about Medium repair.
- A legacy package may lack both predecessor contracts and a reliable supplied review ordinal. There is no safe way to reconstruct consumed cycles from counts alone. This variant settles the behavior as refusal; actual package/report evidence would determine whether a particular legacy resume can proceed.
- The overlapping opt-in request in issue 905 is recorded in the local issue summary (/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/issues/1319/issue-summary.md:44). Its live disposition is UNVERIFIED and outside this variant; the coordinator can reconcile that issue without changing this feature's default-on decision.
- No owner policy question is reopened. No application code, repository configuration, external service, or generated mirror was changed or tested by this variant.
