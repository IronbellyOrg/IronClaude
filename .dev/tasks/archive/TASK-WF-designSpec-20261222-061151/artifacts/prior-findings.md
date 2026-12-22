```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.76   # mean of the two blind reviewer-card calibrations (0.72, 0.80); the T1 card alone calibrated 0.66
citations_total: 81
citations_revalidated: 81
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report: plan TASK-WF-designSpec-20261222-053020 against its design spec (issue 1593)

Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-053020/TASK-WF-designSpec-20261222-053020.md`
Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-053020/source.md`
Output folder: `.dev/reflect/pre-designSpec1593-20261222053542/`

## In plain words

Background: before anyone builds the plan for issue 1593 (the pr-submit monitor reporting a merge, and the coordinator learning of every merge), it was checked against its design. Two independent reviewers read it, an adversarial merge compared their findings, and a validator re-read all 81 file citations (none dropped).
What each answer does: no decision is asked of a person. The plan has three Blocking defects that the plan repair step fixes before `/sc:implement` runs; if they were left, Task 6 and Task 4 or 5 could not pass their own test commands.
Risks: the plan is prose about a prose protocol (the coordinator contract), so tests show the rules agree with each other, not that a live coordinator obeys them. Status is `partial` because the adversarial fault-finder left one HIGH item (INV-001) that was not debated; its fix is adopted in finding M-1.

## Tier and coverage

- Tier 2 (rule 4: three domains, code, docs, tests; the parse-density guard also forbids a Tier 1 stop). The reviewer panel engine (`--t2-engine panel`, the default) fell back to the legacy rotation because the model aliases are gateway ids; reviewers: analyzer on the haiku class, qa on the opus class; the executor class (sonnet) was removed from the pool; calibrator on the sonnet class (disjoint from the reviewers).
- Coverage: 9 of 9 parsed requirements (REQ-1593001 to REQ-1593009) are mapped by exact `Covers:` match, `coverage_pct` 1.0. Union with 32 inferred rows: `coverage_pct_union` 0.8293, `S_dev_density` 0.1707. Seven inferred rows are unmapped (INF-021, 022, 023, 029, 030, 031, 032); all are Notes: gates and environment commands are executor-owned, RCV-8 not built is stated in Constraints and Task 9, the scope check and the never-staged copy are in the brief and Constraints.
- Merge: convergence 1.0, base `opus:qa`, merge_method adversarial (`adversarial/merged-verdict.yaml`).

## Inferred requirements (Pass 2)

32 quote-pinned rows (id, quote, spec line, match result) are in `artifacts/inferred-rows.json` and `artifacts/coverage-matrix.json`. No inferred row was dropped by the evidence validator.

## Findings (merged; each verified against the files by the advocates and the validator)

| Id | Grade | Defect | Fix in the plan |
|----|-------|--------|-----------------|
| R1-F1 / R2-F1 | Blocking | Task 6 replaces text of WORKER-CONTRACT.md:479 that five test entries still pin: `tests/skills/test_worker_contract.py:6359`, `:6360`, `:6660`, `:6776`, `:6783`. | Task 6 moves the five pins (delete :6359 and :6360, replace the :6660 pair, change :6776 and :6783 to new text) |
| R2-F2 | Blocking | Task 10 lists "two pull requests" among the rows that give zero questions on the old text; merged-requirements.md:274 says it gives 1. | Remove it from the zero list; say it gives 1 on the old text |
| M-1 | Blocking | `tests/skills/test_issue_protocol.py:2609-2623` pins `launch-prompt.md` by whole-file sha256; Tasks 4 and 5 edit that file and no task moves the digest or runs that test. | Move the digest in Task 4 and again in Task 5; add the test file to their commands |
| R2-F4 | Medium | Task 10's closeout-result criterion has no row. | Cite the existing walkthrough cases (:6792, :6828, :6832) |
| R2-F5 | Medium | Task 10's uncertain-delivery criterion has no row. | Move it to Task 4's check |
| M-2 | Medium | Task 4's wording can break pins in `test_launch_prompt_handoff.py` (:203, :452, :617-621) and `test_issue_protocol.py:358`. | State placement and forbidden words in Task 4 |
| M-3 | Medium | Task 7's reorder mutation pair cannot be flagged by `_pm_problems`. | Make the pair drop a pinned phrase |
| M-4 | Medium | The save step has no `pending-list` read at a start or wait timeout. | Add the sentence from RCV-1 to Task 6, in the Post-merge finish sub-bullet |
| M-5 | Medium | `UNKNOWN` both "reports nothing" and is "told once" with no told mark. | Reword and pin "recorded as a told mark" |
| R2-F3, R2-F6, M-6, M-7, M-8 | Note | Task 6 has no `Depends on:` line (executor ignores it); Task 2 cites tests that do not show the named commit; residual risk R9 unnamed; a stale design doc line; plan:22 wording. | Cheap wording fixes |

## Recommendations

- R-001 (P0): repair the plan for the three Blocking and six Medium findings above (Tasks 4, 5, 6, 7, 10 and the Constraints line), then re-review once. File: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-053020/TASK-WF-designSpec-20261222-053020.md`. Verifier: `/sc:reflect --mode pre` on the repaired package gives no Blocking finding.
- R-002 (P1): add the five pin locations to the spec's G3 list (source.md:118) in the follow-up record, so a re-plan does not lose them.

## Inferred-claim audit

- `citations_inferred: 0`; inferred fraction 0.00 of 81.

## Grounding Gaps

None (`grounding-gaps.yaml` not created).

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "Move the pins in `tests/skills/test_worker_contract.py` in the same step: remove the entry for", "refs": ["REQ-1593005", "REQ-1593006"], "claim": "R1-F1/R2-F1: Task 6 replaces the text of WORKER-CONTRACT.md:479 but lists only the pins at :6379, :6389 and :6798, so the five checks at test_worker_contract.py:6359, :6360, :6660, :6776 and :6783 fail and the task's own acceptance cannot pass."}
{"id": "F2", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "where the plan says so (partial without grant row, O3, two pull requests, stage start, Status move, two copies)", "refs": ["REQ-1593009"], "claim": "R2-F2: Task 10 says the two-pull-request row gives zero questions on the old text, but merged-requirements.md:274 says it gives 1 (the second number replaces the first and is asked about once)."}
{"id": "F3", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` edit block `submit` step 7 (about line 56)", "refs": ["REQ-1593002", "REQ-1593006"], "claim": "M-1: tests/skills/test_issue_protocol.py:2609-2623 pins launch-prompt.md by whole-file sha256 (test_stage_text_is_unchanged :2669-2676); Tasks 4 and 5 edit the file and neither moves the digest or runs that test, so the final full run fails."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "Not-done, unclear, partial or stopped closeout rows keep the hand-back and keep rules and request no removal", "refs": ["REQ-1593007", "REQ-1593008"], "claim": "R2-F4: Task 10's acceptance names closeout-result cases that no replay row defines; the existing walkthrough cases at test_worker_contract.py:6792, :6828 and :6832 cover them."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "an uncertain delivery stays visible and is never counted as success", "refs": ["REQ-1593006"], "claim": "R2-F5: Task 10's acceptance claims an uncertain-delivery check that no replay row performs; the rule is written and checked in Task 4."}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the completion call is sent once; when it fails or its result is unclear it is not sent again", "refs": ["REQ-1593006"], "claim": "M-2: Task 4's placement and wording can break pins in test_launch_prompt_handoff.py (:90-93, :203, :452, :617-621) and test_issue_protocol.py:358 that the task does not name."}
{"id": "F7", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "move \"sets the mark\" before \"prints the question\"", "refs": ["REQ-1593006"], "claim": "M-3: a reorder that keeps every pinned phrase returns no problem from _pm_problems (test_worker_contract.py:6535-6544), so this mutation pair cannot be flagged."}
{"id": "F8", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "right after the `pending-list` read and before step (1) of any issue", "refs": ["REQ-1593005"], "claim": "M-4: the save step is meant to run at every start and wait timeout but pending-list runs only at each wake (WORKER-CONTRACT.md:487); merged-requirements.md:137 has a sentence for a start that no task carries."}
{"id": "F9", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "is told to the person once per number and reason while `gh_failed` and `bad_json` are retried silently", "refs": ["REQ-1593006"], "claim": "M-5: the kept clause says UNKNOWN reports nothing while this sentence says it is told once, and no told mark is named."}
{"id": "F10", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "## Task 6: Add the collector step that saves every pull request number", "refs": [], "claim": "R2-F3: Task 6 has no Depends on line (the executor ignores it and runs in file order)."}
{"id": "F11", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "(existing tests `test_guard_closed_merged_or_moved_head_forbids_mutation` and `test_a_merged_pr_with_a_deleted_branch_halts_before_the_push` still pass)", "refs": [], "claim": "R2-F6: the two tests cited do not show that the local fix commit is named; test_static_grep.py:749 and :1130 pin it."}
{"id": "F12", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "A later completion for the same issue adds its number beside the saved ones", "refs": [], "claim": "M-6: two numbered results renamed onto one result.done with no coordinator turn between lose the first number (accepted risk R9); name it among Task 9's limits."}
{"id": "F13", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Add a section \"Open owner decisions\" with two entries", "refs": [], "claim": "M-7: docs/designs/issue-watcher-status-pipelines.md:195 still says the agent deletes result.md; name it as a stale design note in Task 12."}
{"id": "F14", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Edit the three test pins named in each task in the same step as their text", "refs": [], "claim": "M-8: Tasks 6 and 7 move or add more than ten pins each; write 'the test pins'."}
```
