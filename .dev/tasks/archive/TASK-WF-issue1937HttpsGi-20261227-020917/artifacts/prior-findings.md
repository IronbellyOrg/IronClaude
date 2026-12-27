```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.79
citations_total: 55
citations_revalidated: 55
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 55` (after the evidence validator's re-read)
> - `citations_dropped: 1`. The dropped citation is named under "Dropped citations" below; it forces `status: partial`.
> - `citations_dropped_extrapolated: 1`
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## In plain words

Background: This is the review of the replacement plan for issue 1937 (the plan-review step of the plan workflow skips its repair pass for the Medium findings of a review done by two reviewers and a debate, and its duplicate check drops distinct findings that share a first plan citation and category). The first plan failed its review with nine blocking findings and was replaced once. Two reviewers on different models read the replacement plan against its source text, a structured debate merged their cards, and a fault finder looked for cases neither reviewer raised. The result is FAIL: 2 blocking findings and 5 Medium findings. Nobody ran a test; everything comes from reading files.
What each answer does: No answer needed. The plan workflow acts on the findings by its own routing rule (repair of the two blocking findings on a copy of the plan, then a new review).
Risks: A repair can bring a new fault; it is reviewed again. The failing cases in N2 and N6 are traced from the code and were not observed in a run. One statement in N4 is marked UNVERIFIED. Two grades (N3 and N6) were decided Medium against the dissent of one debate advocate.

Verdict of the reviewed plan: **FAIL**. Coverage of the source by the plan (union of 27 inferred requirement rows): 20 of 27 matched mechanically (0.7407). The source carries no numbered requirement ids, so the parsed-only coverage figure is undefined (null) and the inferred rows are the denominator.

"Plan" means `.dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/TASK-WF-issue1937HttpsGi-20261227-011318.md`. "Source" means `.dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md`. "Reader" means `medium_ids` in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, the function that lists the Medium findings still to be repaired. "Report template" means `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md`. "Repair rules" means `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. "Findings list" means the machine-readable block of finding lines that the plan adds to the review report.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "make a full-panel review's Medium findings available to the repair pass without a hand step (either the full report carries the machine block, via src/superclaude/skills/sc-reflect-protocol/refs/report-template.md, or the merged card is read automatically), keeping report provenance and never counting one report twice" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Constraints |
| INF-002 | "keep distinct findings, and count repeated copies of the same finding once" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Task 1 |
| INF-003 | "when findings cannot be read, the package contract (return-contract.yaml) records their count in a counted field and keeps them listed under unresolved, also when none is readable" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Task 3 |
| INF-004 | "do not change the fix-cycle cap, do not repair Notes, do not change what counts as blocking" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Constraints |
| INF-005 | "two Medium rows with the same plan location and category but different ids and claims are both returned" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Task 1 |
| INF-006 | "full-panel automatic input" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | unmatched |
| INF-007 | "repeated-source deduplication" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Task 1 |
| INF-008 | "missing or malformed card" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | unmatched |
| INF-009 | "unreadable count in the final contract" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Task 3 |
| INF-010 | "all-unreadable" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Task 4 |
| INF-011 | "keep the single-reviewer, stale-anchor, cycle-cap and blocking regression checks" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | unmatched |
| INF-012 | "tests first, each failing first" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Constraints |
| INF-013 | "edit only under src/superclaude/ and tests/ (and the plugins/superclaude mirror the repository tests require), never .claude/ by hand (make sync-dev makes the copies)" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Constraints |
| INF-014 | "an installed primitive never tells an agent to read a src/superclaude/ path" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Constraints |
| INF-015 | "no full make test without the coordinator's word" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Constraints |
| INF-016 | "regression gate uv run pytest tests/skills/test_workflow_remediation.py, make lint, make verify-sync" | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:1 | matched: Task 5 |
| INF-017 | "The new plan drops that design: the review report itself carries the findings block (the first of the two ways point (1) above allows)." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:5 | matched: Constraints |
| INF-018 | "The first plan's duplicate rule made the existing test `test_medium_ids_findings_v2_keys_on_the_citation_when_it_has_no_quote` fail (two rows that differ only by id, with the same claim, must still count once) while the plan said that existing tests pass unedited." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:9 | matched: Task 1 |
| INF-019 | "The card lookup depended on a `merged_output_path:` line and on a card directly inside `adversarial/`. Nothing made the review step write them that way, and the plan's own test supplied them itself." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:10 | unmatched |
| INF-020 | "The folder layout of an unattended review (`nested/adversarial-<n>/`) was left out, so such a review stayed unreadable." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:11 | unmatched |
| INF-021 | "When the ids of the card did not match the report and no stated count was read, the result was a silent zero. The stated count is read only from the one-line form of `finding_counts`." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:12 | matched: Task 2 |
| INF-022 | "The filter "the id occurs in the report" let through findings that the report had dropped or had graded lower." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:13 | unmatched |
| INF-023 | "On the route that changes nothing, the count was recorded but no `unresolved` line was written, and the case of an incomplete final review named no `mark` call." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:14 | matched: Task 5 |
| INF-024 | "The duplicate rule worked by position: it could drop a distinct older finding, and it had no definition of "the same finding"." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:15 | unmatched |
| INF-025 | "A report passed twice added its stated count, its unreadable lines and its count gap once per occurrence." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:16 | matched: Task 1 |
| INF-026 | "A malformed row and a count gap were counted twice (9 stated, 8 readable and 1 malformed gave 10), and malformed lines were counted before the severity was known." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:17 | matched: Task 2 |
| INF-027 | "`refs/remediation.md` quotes the sentence "The ten remediation fields are additive" from `refs/return-contract.md`. The first plan changed the count in `refs/return-contract.md` only and left the quote stale." | .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/source.md:21 | matched: Task 5 |

## Findings

1. **N1, Blocking (Decision):** an acceptance check of Task 4 cannot pass. Task 4 (add the findings list to the review report) requires that a text search for `src/superclaude` in the report template "shows no hit" (plan line 143). The report template already has five hits in its worked examples, at lines 91, 94, 169, 177 and 236. The task adds a section and an overview mention and removes nothing. Task 4 therefore cannot pass as written: the implementer must either fail it or rewrite unrelated examples. Repair: use "no hit that this task added", as the same bullet already does for the skill file. Citations: plan 143; report template 91; report template 236.

2. **N2, Blocking (Missing):** the recorded unreadable count is the one taken before the Medium pass. Point 3 of the source requires unreadable findings to be recorded in the final result file. Plan line 160 selects the last unreadable count obtained before the Medium pass was placed. One final review always follows a placed pass, and further blocker reviews can follow it (repair rules, line 80). A failing case: the output before the pass has readable Medium findings and zero unreadable ones; the pass is placed; the final review contains a malformed findings line, so its reader output reports one unreadable finding; the final marking call follows plan line 160 and writes `medium_unreadable: 0`. The counted field then omits a finding that could not be read and was not repaired, and the automatic `unresolved` item of plan lines 100-103 is absent too, because the marking call receives zero. Two kinds of stopped run are affected as well: a run whose reviews all have blocking findings never calls the reader and records nothing, and a run that ends with blockers open after a final review records only the count taken before the pass, so the final review's unreadable findings are not recorded. Repair: keep earlier unreadable findings and also account for newly unreadable findings of the final and later reviews, without counting report copies twice, and add an acceptance case where the count before the pass is zero and the final-review count is positive. The repair has four bounds, each traced from the code and not observed. (a) "Use the run's last output" is not enough: the count given to `place` is stored as the saved report's stated count (`remediate.py` lines 1198 and 1741) and can be the combined count of several reports (repair rules, line 13), so after a repair cycle readable findings can be reported as unreadable. (b) The repair must name the call that supplies the number when a run ends with blockers open. (c) "Last output" must be limited to the current plan, because the run of a replaced plan can have an output of the old plan (plan line 33). (d) One test should run both reviews in sequence and check the recorded number, because no planned test runs two reviews and checks which number reaches `mark` (plan lines 106-112). Remark, not part of the finding: a later `mark` call with 0 keeps an older `unresolved` sentence. Citations: plan 160; plan 100-103; source 1.

3. **N3, Medium:** the severity rules conflict with the count check. The new report section fixes a Medium finding at severity MAJOR and a Note at MINOR (plan line 129). It then requires the lines to reproduce the run's finding counts (plan line 131). One of those counts, `label_high`, is the number of CRITICAL lines (`src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` line 82), whatever their grade (repair rules, line 12). The severity of a blocking line is not stated at all. A CRITICAL finding that does not block makes the two rules contradict each other, and a writer who keeps CRITICAL to make the count match drops the finding from the repair list, because the reader takes only MAJOR lines (`remediate.py` lines 1289-1290). The grade is Medium because no program reads the high-label count from the block: routing takes that number from the run's result file. Repair: leave the high-label count out of the check, or say which severity wins. Dissent: one debate advocate grades this blocking, because the check of plan line 131 is itself required text. Citations: plan 129-131; `remediate.py` 1289-1290.

4. **N4, Medium:** a run that falls back to the legacy reviewer set gets no findings list. The findings list is required only when one of the two review-panel engines ran; a report of the `legacy` engine carries none (plan line 127). When the panel cannot run, the review falls back to the older `legacy` reviewer set and still writes a full multi-reviewer report (`src/superclaude/skills/sc-reflect-protocol/SKILL.md` line 366). The plan declares this as an accepted limit (plan line 32). The reported failure persists for those runs. UNVERIFIED: one reviewer stated that two recorded plan reviews fell back this way; this review could not confirm it. Repair: the plan already says how to write the lines from the report when no merged list exists, so including `legacy` costs little. Citations: plan 127; plan 32; source 1.

5. **N5, Medium:** the added unresolved item names no report. The added `unresolved` sentence names no report (plan line 101). The only other line that names one is written when nothing at all is readable (repair rules, lines 76-77). Point 3 of the source asks for the count and the `unresolved` listing and does not ask for the report name. When only some findings are unreadable, nobody can tell from `unresolved` which report holds them. Repair: add the report path to the added line. Citations: plan 101; repair rules 76-77.

6. **N6, Medium:** skipping an identical report also drops its stated count. A second byte-identical report is skipped whole, including its stated count (plan line 48). The two copies take that count from different result files (`remediate.py` lines 1729-1741). A failing case: two identical report copies without a findings list, the first with no result file beside it, the second with one stating two Medium findings. The first copy contributes the fallback count of one and the second contributes nothing, so the result is one unreadable finding although a stated count of two was available. With an empty list the result is 0. The tests at plan lines 58-59 cover equal counts only. The grade is Medium because the saved copy always has a stated count and no documented step names the saved report again. Repair: take the known count from any identical copy, and test a copy with no stated count followed by a copy with a known count. Dissent: one debate advocate grades this blocking, because the reader accepts several reports. Remark, not part of the finding: taking the largest count among identical copies can be too high, for the reason in N2 (a). Citations: plan 48; plan 58-59; `remediate.py` 1729-1741.

7. **N7, Medium:** a non-JSON line of unknown severity is counted as an unreadable Medium finding. When a report has no stated count, a line that is not valid JSON is still counted as an unreadable Medium finding, although its severity is unknown (plan line 75). The earlier review's ninth finding objected to this; the other half of that finding, counting one line twice, is fixed. The recorded count can be wrong. Both debate advocates graded this Medium in the second round because it changes a count. Repair: list it under the plan's known limits. Citations: plan 75; source 17.

Checked and found sound: of the earlier review's ten findings, the test on two rows that differ only by id, the dependence on the merged debate file and folder layout, the dropped or downgraded findings, the matching by position and the stale "ten fields" quote are fixed in this plan; the silent zero is fixed except for the narrow case in N6; the missing `unresolved` line is addressed except for what N2 and N5 leave open. The four points of issue 1937 are restated in the source (line 1). Not checked: the two original recorded reports the issue names, and any live test run.

## Dropped citations

The evidence validator re-read all 55 citations and dropped one. No finding and no requirement row was dropped.

- N4, original claim: "When the panel cannot run, the review falls back to the older `legacy` reviewer set and still writes a full multi-reviewer report (plan line 127)." Plan line 127 says only when the findings list is required and that Tier 1 and `legacy` reports have none; it says nothing about falling back. The claim itself is true and now cites the review skill, line 366. Plan line 127 stays as the citation of the sentence before it.

Three wordings were corrected on the validator's reading, with no change of grade: in N2 the second kind of stopped run records the count taken before the pass (it does not record nothing), and bound (d) now says that no planned test runs two reviews in sequence; in N3 the words "findings the reviewer labelled high" were not on the cited line and are replaced by the field name `label_high`.

## Follow-up candidates

Medium findings, recorded as warnings; the plan workflow repairs them once in its separate Medium pass after no blocking finding is open.

- N3: severity rules against the count check (plan 129-131).
- N4: no findings list for a run that falls back to the legacy reviewer set (plan 127, plan 32).
- N5: the added `unresolved` item names no report (plan 101).
- N6: an identical report copy loses its stated count (plan 48).
- N7: a non-JSON line of unknown severity counts as an unreadable Medium finding (plan 75).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 55` = 0.00

## Recommendations

### Recommendation R-001: Repair the two blocking findings N1 and N2

- **File:** .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/TASK-WF-issue1937HttpsGi-20261227-011318.md
- **Change:** Change the Task 4 check at plan line 143 to "no hit that this task added", and rewrite the rule at plan line 160 so that unreadable findings of the final and later reviews are recorded within the four bounds stated in N2, with an acceptance case that runs both reviews in sequence.
- **Verifier:** A new review of the repaired plan against the same source reports neither N1 nor N2 open.
- **Linked deviation(s):** none
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings N3 to N7 in the one separate pass

- **File:** .dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-011318/TASK-WF-issue1937HttpsGi-20261227-011318.md
- **Change:** State which severity wins in the count check (N3), include the `legacy` engine or keep the limit by decision (N4), name the report in the added `unresolved` line (N5), keep the known count of an identical copy and test unequal counts (N6), and list the non-JSON line rule under known limits (N7).
- **Verifier:** The final review of the plan reports N3 to N7 closed.
- **Linked deviation(s):** none
- **Priority:** P1
