```yaml
contract_version: 1.9.0
status: partial   # forced by the 2 dropped citations (evidence validator), see artifacts/evidence-validation.md
mode: pre
tier_reached: 2
confidence_calibrated: 0.75   # mean of the two calibrated reviewer cards (0.74, 0.76); the Tier 1 card calibrated 0.58 and escalated
citations_total: 40
citations_revalidated: 40
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is an advisory review of the plan that `/sc:workflow` wrote for issue 1367 (fix the billing wording in the private-repo protection decision record, add failing-case tests for its nine rules, and write down why two review notes are not defects). The plan was compared with its source text (`source.md`) by two independent reviewers on different model classes, their disagreement was debated, and every quoted line was re-read in the live files.
What each answer does: No answer needed from a person. The plan has 2 blocking and 2 medium findings; the workflow repairs the blocking ones on a copy, then repairs the medium ones in one pass, and the plan is implemented only after that.
Risks: One of the two blocking grades (M2, plan line 32) is the closest call of the debate and might later be read as medium; the verdict stays FAIL on M1 alone. The 26 new test cases were checked by hand-tracing, not by running them; `/sc:implement` runs them.

## Verdict

FAIL: 2 blocking findings are open (M1, M2). Merge method `adversarial`, convergence 0.947, base card reviewer 1 (reviewer 1 said PASS, reviewer 2 said FAIL; the settled grades below decide). Counts: blocking 2, medium 2, note 2, dropped 4.

## Findings

### Deviation M1: Task 3 acceptance check cannot pass

- **Location:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/TASK-WF-remediationSourc-20261221-205611.md`:59
- **Mapped tasklist item:** Task 3
- **Spec section:** source.md "Summary" and "Acceptance criteria"
- **Evidence:** "the existing tests and constants are unchanged, and no repository name appears in the file" (plan:59). The existing test file already contains "The #900 choice to keep the approvers list in public IronClaude" (`tests/docs/test_private_repo_protection_decision.py`:19-25). Spec line 44 says "Do not name any repository." and so applies to the new block, not to the pinned sentence.
- **Classification:** drift (plan check contradicts its own "constants unchanged" clause)
- **Classification rationale:** Blocking (Decision): correct execution cannot satisfy this acceptance check, and no edit can clear it without breaking the pinned tests.
- **Default remediation:** At plan line 59 replace "and no repository name appears in the file" with "and the inserted block names no repository (the pinned sentence already in the test file is left as it is)".

### Deviation M2: Task 1 acceptance check contradicts the replacement it orders

- **Location:** plan:32 (also :28 and :33)
- **Mapped tasklist item:** Task 1
- **Spec section:** source.md "Files to change" item 1
- **Evidence:** plan:32 "are still present on the line that follows the new text"; plan:28 "revision 2 continues with two more sentences that stay"; plan:33 "shows only those two paragraph lines changed". `docs/developer-guide/private-repo-protection-decision.md`:186-187: line 186 holds the paragraph and both trailing sentences on one physical line; line 187 is blank.
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): the exact replacement keeps the trailing sentences on the same line, so a literal reading of the bullet fails after correct execution, and a fix that splits the line breaks plan:33. Closest call of the debate (both advocates said Medium; the judge graded Decision because the rule counts an acceptance check that correct execution would fail).
- **Default remediation:** At plan line 32 replace "on the line that follows the new text" with "on the same physical line, immediately after the new text (record line 186); the line is not split".

### Deviation M3: Task 4 does not name the hand-off of notes 1 and 3

- **Location:** plan:63-70
- **Mapped tasklist item:** Task 4
- **Spec section:** REQ-1367001 (source.md:143)
- **Evidence:** source.md:143 "in this plan's progress notes and in the pull request body"; Task 4 (plan:63-70) only creates `./artifacts/notes-1-and-3-not-defects.md` and its reusable paragraph.
- **Classification:** drift
- **Classification rationale:** Medium (not Missing): a managed package keeps its ledger in `<pkg>/progress.md` (`~/.claude/skills/sc-implement-protocol/refs/ledger.md`:3), and a compliant ledger line needs file-and-line evidence (`ledger.md`:50), so Task 4 will leave a progress record that cites its artifact; only the hand-off wording in the plan is absent. (An earlier wording of this sentence claimed the ledger line "must cite the artifact"; the evidence validator dropped it as unsupported by `ledger.md`:50-57, and it is replaced by the two verified lines.)
- **Default remediation:** Add one sentence to the Task 4 body and one acceptance bullet naming the ledger line and the "For the pull request body" paragraph as the two hand-offs. Do not change Constraints line 21.

### Deviation M4: Task 3 collection check selects all tests

- **Location:** plan:56
- **Mapped tasklist item:** Task 3
- **Spec section:** REQ-1367002 (source.md:144)
- **Evidence:** the `-k` words in plan:56 include `decision`, which also matches the module file name `test_private_repo_protection_decision.py`, so the listing selects all 50 tests.
- **Classification:** drift
- **Classification rationale:** Medium: the 50-passed check backstops it; nothing named rests on this listing alone.
- **Default remediation:** At plan line 56 replace the `-k` listing with `-k test_each_rule_fails_when_its_input_is_broken --collect-only -q` and require 26 ids with per-rule counts 5, 2, 2, 3, 2, 5, 1, 4, 2; keep the 50-passed check.

### Note M5: "the three" names in Task 4

- **Location:** plan:69; `docs/developer-guide/private-repo-protection-decision.md`:3-7
- **Evidence:** plan:69 "names no repository other than the three the record itself names"; the record names one repository and two organizations.
- **Classification:** drift (form only)
- **Default remediation:** At plan line 69 replace "the three the record itself names" with "the names the record itself uses (one repository and two organizations, record lines 3, 7 and 44)".

### Note M6: line-number anchors shift after Task 2

- **Location:** plan:51-53; `tests/docs/test_private_repo_protection_decision.py`:108-110
- **Evidence:** Task 3 anchors on "line 258" and "line 261"; Task 2 adds two lines first, so they become 260 and 263. The function names stay unambiguous.
- **Classification:** drift (form only)
- **Default remediation:** At plan line 53 keep the names and drop the line numbers.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | The accepted decision (the owner's "839 - C": no branch protection, nothing bought, moved or applied) must not change. Name no private or sibling repository. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/source.md:14 | unmapped by the matcher (0.375); covered by plan Constraints lines 19-20 (info ratio 0.875) |
| INF-002 | Replace this exact text (identical in both places; use replace-all): | .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/source.md:20 | Task 1 (containment 0.75) |
| INF-003 | Do not touch record lines 136 and 138 (pinned byte for byte by the test), any `ASSUMPTION` or `UNVERIFIED` marker, option C, or `.markdownlint.json`. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/source.md:32 | Task 1 (containment 0.75) |
| INF-004 | In `check_staleness` (line 110) give the assertion a message so a failing-case test can match it: | .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/source.md:36 | Task 2 (containment 0.8) |
| INF-005 | Add the following after `test_rules_on_strings` (after line 258) and before `_FIGURE`. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/source.md:44 | Task 3 (containment 0.833) |
| INF-006 | if one fails on the first run, fix the case (its input or its match string), never weaken the rule it tests. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/source.md:139 | unmapped by the matcher (0.538); covered by plan Constraints line 22 (info ratio 0.846) |
| INF-007 | `npx markdownlint-cli@0.38.0 docs/developer-guide/private-repo-protection-decision.md` exits 0 after the edit | .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/source.md:145 | Task 1 (containment 1.0) |
| INF-008 | `uv run ruff check tests/docs/test_private_repo_protection_decision.py` passes. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/source.md:146 | Task 3 (containment 1.0) |
| INF-009 | The page still has the not-authorized sentence first and once, the staleness line after it, no new id token, no repository name | .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/source.md:147 | unmapped by the matcher (0.538); covered by plan Constraints lines 19-20 and Task 1 acceptance at plan:34 (an earlier attribution to plan:33-34 was dropped by the validator: those lines do not mention the repository-name clause) |

## Coverage

`coverage_pct` 0.0 (parsed REQ-1367001 and REQ-1367002 are never cited by the plan; the spec has no `sc:issue:criteria` block, so no Covers line is required). `coverage_pct_union` 0.5455. `S_dev_density` 0.4545. Parse-density guard fired (`parsed-sparse`), so the review ran at Tier 2. The three union rows the matcher left unmapped (INF-001, INF-006, INF-009) are covered by the plan's Constraints and Task 1 acceptance bullets, so they are not defects.

## Dropped findings (not defects)

- reviewer 1 F5 (plan cites neither REQ id): no rule requires it; no criteria block exists.
- reviewer 2 F4 (matrix truncates clauses): about the Tier 1 card, not the plan; its one true seed (the delivery clause) is carried in M3.
- reviewer 2 F6 (no command-plus-result format): no source requires that format.
- debate item N-1 (new paragraph adds token FU-1): FU-1 is defined by table rows, so the id test still passes.

## Recommendations

### Recommendation R-1: Make Task 3's repository-name check passable

- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/TASK-WF-remediationSourc-20261221-205611.md`
- **Change:** Replace "and no repository name appears in the file" at plan line 59 with "and the inserted block names no repository (the pinned sentence already in the test file is left as it is)".
- **Verifier:** Re-read plan line 59; the new text names the inserted block only.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-2: Make Task 1's trailing-sentence check match the replacement

- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/TASK-WF-remediationSourc-20261221-205611.md`
- **Change:** Replace "on the line that follows the new text" at plan line 32 with "on the same physical line, immediately after the new text (record line 186); the line is not split".
- **Verifier:** Re-read plan lines 32 and 33; the two bullets agree.
- **Linked deviation(s):** M2
- **Priority:** P0

### Recommendation R-3: Name the hand-off of notes 1 and 3 in Task 4, and isolate the Task 3 listing

- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/TASK-WF-remediationSourc-20261221-205611.md`
- **Change:** In Task 4 add the ledger-line and pull-request-description hand-off sentence and one acceptance bullet (M3); at plan line 56 use the new-test-only `-k` listing with the 26 ids and counts (M4).
- **Verifier:** Re-read Task 4 and plan line 56; each hand-off and the 26-id listing are stated.
- **Linked deviation(s):** M3, M4
- **Priority:** P1

### Recommendation R-4: Fix the two form-only notes

- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205611/TASK-WF-remediationSourc-20261221-205611.md`
- **Change:** M5 at plan line 69 and M6 at plan line 53 as stated above. Not repaired by the workflow (Note findings are never repaired); listed for the record.
- **Verifier:** Re-read plan lines 53 and 69.
- **Linked deviation(s):** M5, M6
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 40` = 0.00

## Run notes

- Evidence validation (full re-read, 40 citations): 38 verified, 2 dropped, both already corrected above: the M3 ledger claim (`ledger.md`:50-57) and the INF-009 coverage attribution (plan:33-34). Details: `artifacts/evidence-validation.md`. The two pre-check flags (`t1-card.md` lines 13-23, `artifacts/t1-calibration.md` line 34) were re-read and verified. The validator had no shell, so it re-ran nothing.
- Panel engine `@wonsol`, environment anthropic-only: 2 reviewers (sonnet, haiku). The vendor mix is single. Executor class unknown (`executor_class_resolved: false`); no claim of verified independence is made.
- Reviewer 2's card names a different model than its pin (`identity_mismatch_suspected: true`, `identity_source: requested-pinned`).
- The merge judge ran on the same model class as the debaters (no model override on any call), so judge independence is not established.
- Citation pre-check flagged 2 of 29 citations (`missing-file`, not in the input snapshot): `.dev/reflect/pre-remediationSourc-20261221205935/t1-card.md` lines 13-23 and `.dev/reflect/pre-remediationSourc-20261221205935/artifacts/t1-calibration.md` line 34. Both files exist; both joined the evidence-validator re-read set.
- Nobody ran pytest, ruff or markdownlint on the plan's proposed test code; the 26 cases are hand-traced.
