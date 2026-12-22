```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.77
citations_total: 42
citations_revalidated: 42
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread      # all 42 citations of the merged card were re-read, although the total is above 20
coverage_degraded: parsed-sparse
review_verdict: FAIL                     # two blocking findings (M1, M2); the contract status above is about the run, not the plan
```

# Reflect pre-review: plan for issue 1051 (comment recommendations in the related-issue merge)

Plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-002154/TASK-WF-remediationSourc-20261221-002154.md`. Spec: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-002154/source.md`. Run folder: `.dev/reflect/pre-issue1051-20261221002429/`.

## In plain words

Background: this is a check of a written plan, before any code is changed. The plan fixes a bug where two judge replies that both recommend commenting on one existing issue are merged into one line, and where a reply may recommend a comment on an issue it did not rule as overlapping. Two reviewers (one sonnet-class, one haiku-class) read the plan, a debate merged their cards, and a separate checker re-read every cited line.
What each answer does: No answer needed. The plan repair step of `/sc:workflow` takes the two blocking findings (M1, M2) and the two Medium findings (M3, M4) and repairs them on a copy of the plan.
Risks: if the plan runs unrepaired, its own re-validation check (plan line 76) cannot pass for the first test fixture, and the test that proves a mixed reply is never written. Also, the "recommended by N replies" note can only appear when a reply that failed validation is merged anyway (finding M5): the owner's ruling is kept, but the second agreement is recorded only in that case.

## Verdict

FAIL: two blocking findings. Tier 2 ran (reason: rule 4, three domains, and the parsed-sparse labelling of the spec). Seven further findings are Medium or Notes. Finding counts: blocking 2, label_high 0, medium 2, note 5.

## Coverage (UC-1)

- Parsed requirements: 3 of 3 matched (REQ-1051001, REQ-1051002, REQ-1051003): `coverage_pct` 1.0.
- Inferred requirements (Pass 2): 11 rows, 10 matched in substance; INF-010 (pipeline hardening proof) is unmapped in substance after the review: the replay and the positive and sibling-negative fixtures are mapped, the mixed whole-reply pair has no task (M2), the independent review is executor-owned. `coverage_pct_union` 0.9286 (13 of 14); `unmapped_requirements_union: [INF-010]`.
- INF-004 (the merged file re-validates) is matched to Tasks 3 and 4 but cannot pass on the Related fixture of plan line 70 (M1).
- Best-practice grade: null (no best-practice lookup was run; the plan was judged against the spec and the code only).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|--------|----------------|----------------------|--------------|
| INF-001 | "The merge keeps its refusal of two identical complete replies ... and never rejects a comment target that another reply ruled." | source.md:22 | matched (T3, T4) |
| INF-002 | "The validator reads a recommendation line with the same normalisation as the merge ... first target only" | source.md:23 | matched (T1); parity under an unknown heading: M3 |
| INF-003 | "A parity test shows that, for the line shapes bare, bullet, backtick, bold and trailing reason, the validator refuses a line exactly when the merge would keep it" | source.md:24 | matched (T4) |
| INF-004 | "The merged file re-validates with `check.problems_of(text) == []` for merged output that holds an annotated comment line." | source.md:25 | matched (T3, T4), unpassable on the Related fixture: M1 |
| INF-005 | "`refs/create.md` states that the unit that counts is the distinct existing issue ..." | source.md:26 | matched (T5) |
| INF-006 | "Edit only lines 34 and 109 of `refs/create.md`. Leave byte-identical every paragraph that contains the text `gh api`" | source.md:27 | matched (T5, Constraints) |
| INF-007 | "Existing tests keep passing: `tests/skills/test_issue_build_shortlist.py` lines 235, 260, 284 to 299 and 356" | source.md:28 | matched (T2, T3, T5) |
| INF-008 | "The change is limited to the files listed under Files; no change to `templates/related-issues.md`, `agents/issue-judge-t2.md`" | source.md:29 | matched (Constraints) |
| INF-009 | "The regression gate named by the repository passes: `make test`, `make lint` and `make verify-sync`" | source.md:30 | matched (T5) |
| INF-010 | "Pipeline hardening proof ... write the near-miss and full-artifact fixtures ... run an independent review ..." | source.md:31 | partly matched; unmapped in substance (M2) |
| INF-011 | "No new lint or type errors introduced." | source.md:32 | matched (T3, T4, T5) |

The orchestrator re-read the 11 quotes against `source.md` lines 22 to 32 (a row whose quote is condensed with "..." keeps the words of its line); the evidence validator's run covered the 42 citations of the merged findings, not these rows. No row was dropped. The spec line numbers in the first coverage draft were 9 too high; the matrix in this run folder was corrected (M7).

## Findings

Grades follow the review rule: Blocking only when a correction changes a named decision, acceptance check or required deliverable (Decision), a required item is absent (Missing) or a safety boundary breaks; Medium is a real defect that nothing named rests on; Note is form or information only. Each finding is the merge of the two reviewer cards and the debate, and each of its 42 citations was re-read by the evidence validator and verified. Full text with every citation: `.dev/reflect/pre-issue1051-20261221002429/adversarial/merged-card.md`.

### Finding M1: Blocking (Decision): the re-validation check cannot pass for its own fixture

- **Location:** plan line 76 (Task 3), plan lines 70, 90 and 95
- **Spec section:** source.md:25 (INF-004); the plan forbids quote-retention changes (plan line 19, issue 1080)
- **Evidence:** plan line 76 requires `check.problems_of(text) == []` on the merged text of the line 70 fixture where reply 2 rules #3 Related; the merge writes `-` for the quotes of a Related row (`src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py:104`, `QUOTED` at `:55-60`) and the validator refuses a Related row with no quote (`src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py:181-182`). Plan line 90 means the merge's own problem list and line 95 names no fixture, so only line 76 on that fixture is certain to fail.
- **Classification rationale:** both reviewers raised it; the debate agreed on the grade (92%); the probe confirmed the repaired fixture passes every gate (INV-001).
- **Default remediation:** the Related fixture asserts only the merge's own problem list, one recommendation line and the annotated text; a separate annotated-line fixture whose reply 2 rules #3 Duplicate or Blocks (with both quotes) or `| #3 | None |` carries `check.problems_of(text) == []`; line 76 says "on that named fixture only" (the test helper `_row` at `tests/skills/test_issue_build_shortlist.py:218` defaults to kind Related); the fixture is named in lines 76 and 95.

### Finding M2: Blocking (Missing): no task holds the mixed whole-reply test

- **Location:** plan Task 2 (lines 53-59) and Task 4 (lines 89-96)
- **Spec section:** source.md:31 and :50
- **Evidence:** `source.md:31` lists the "mixed whole reply" fixture and `source.md:50` says the plan carries each; `.dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/unmask-sweep-card.md:14` defines the pair (Overlap #2 with a bound comment, Related #3, Blocks #5 with its dependency line and a trailing None-style comment gives exit 0; the same reply with the comment on #3 gives exit 1 with one reason). Plan line 56 holds two comment lines only.
- **Classification rationale:** only the qa reviewer raised it; the analyzer conceded the grade in Round 1 (95%).
- **Default remediation:** add one bullet to the acceptance criteria of Task 2 requiring the pair, built with `_reply` and `_row` of `tests/skills/test_issue_post_guards.py`.

### Finding M3: Medium: flag reset parity between the validator and the merge

- **Location:** plan line 33 (Task 1)
- **Evidence:** the merge ends its recommendation section at any `#` line (`merge_related_issues.py:81-83`); Task 1 sets `in_recommendation` only on the three SECTIONS headings (`validate_related_issues.py:128-131`), so a comment under `### x` is refused by the validator and ignored by the merge, against `source.md:23`. The new check must also sit before the `continue` at `validate_related_issues.py:144-145`.
- **Default remediation:** reset the flag on any other line that starts with `#`, or drop the parity wording; place the check before the `continue`.

### Finding M4: Medium: the replay bullet is ambiguous and omits the expected exit 1

- **Location:** plan line 113 (Task 5)
- **Evidence:** the bullet allows "a bare line", but `cli_replay.py:77-79` merges both replies whatever the validator said, so only `comment on #2 instead (recommended by 2 replies)` is possible; the replay's last step (`cli_replay.py:82-86`) validates the merged file with its quoteless Related row and still exits 1 (issue 1080, `REPORT.md:112` of the troubleshoot run).
- **Default remediation:** state the exact merged line and that the final validate step exits 1 as expected; no fix of it is attempted.

### Finding M5: Note: reachability of the annotation

The "recommended by N replies" note arises only when a reply that failed validation is merged anyway: groups are disjoint slices (`build_shortlist.py:140-141`) and the validator binds a comment to a ruling of the same reply. The owner's ruling is kept as defence in depth. No plan change; the owner may want to know.

### Finding M6: Note: severity per consumer is mapped

Plan lines 58, 72, 90-91, 94-95 and 110 map the validator, the merge and the orchestrator consumers; the independent closing review is executor-owned and not counted as missing.

### Finding M7: Note: coverage matrix numbers

The first coverage draft marked INF-004 and INF-010 matched and its spec line numbers were 9 too high. Corrected in this run folder; no plan change.

### Finding M8: Note: a merged file merged again loses the count

`merge_related_issues.py:151` rebuilds the bare phrase. No production path merges a merged file.

### Finding M9: Note: reviewer 2 identity

Reviewer 2's self-report names another vendor than its pinned model (`identity_mismatch_suspected: true`). Telemetry only.

## Recommendations

### Recommendation R-001: Make plan line 76 passable by naming its fixture

- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-002154/TASK-WF-remediationSourc-20261221-002154.md` (Task 3 bullet at line 76, Task 4 bullets at lines 90 and 95)
- **Change:** scope the `check.problems_of(text) == []` assertion to a named annotated-line fixture whose reply 2 rules #3 Duplicate, Blocks or `| #3 | None |`; let the Related fixture assert only the merge's own problem list.
- **Verifier:** re-read the repaired bullets; `uv run --no-project ~/.claude/skills/sc-workflow-protocol/scripts/remediate.py gate --root . --package <package>` and a re-run of `/sc:reflect --mode pre` show no unpassable-check finding.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: Add the mixed whole-reply pair to Task 2

- **File:** same plan, Task 2 acceptance criteria (lines 53-59)
- **Change:** add one bullet that requires the whole-reply pair of `unmask-sweep-card.md:14` (exit 0, and exit 1 with one reason when the comment points at #3).
- **Verifier:** the repaired plan holds the bullet; the later test run of `tests/skills/test_issue_post_guards.py` includes the pair.
- **Linked deviation(s):** M2
- **Priority:** P0

### Recommendation R-003: Align the validator flag reset with the merge parse

- **File:** same plan, Task 1 (line 33)
- **Change:** say the flag also resets on any other `#` line, and that the check sits before the `continue` at `validate_related_issues.py:144-145`.
- **Verifier:** re-read of line 33 in the repaired plan.
- **Linked deviation(s):** M3
- **Priority:** P1

### Recommendation R-004: State the replay's exact merged line and its expected exit 1

- **File:** same plan, Task 5 (line 113)
- **Change:** name `comment on #2 instead (recommended by 2 replies)` as the only merged line and say the last validate step of the replay exits 1 (issue 1080).
- **Verifier:** re-read of line 113 in the repaired plan.
- **Linked deviation(s):** M4
- **Priority:** P1

## Tier 2 summary

- Reviewers: analyzer (sonnet class, claude-sonnet-5-5) and qa (haiku class, claude-haiku-5-5); calibrated 0.80 and 0.74 by an opus-class calibrator (calibrator_diversity: full); Tier 1 card calibrated 0.61.
- Debate: `sc-adversarial-protocol --compare` at depth standard; base variant reviewer-1 (0.8750 against 0.6667); convergence 100% (13 of 13 points); invariant probe: 8 findings, none HIGH and unaddressed; artifacts in `.dev/reflect/pre-issue1051-20261221002429/adversarial/`.
- Limits: all workers are Claude models (single vendor); the executor class is not resolved; the judge is not named by the debate's contract; the scorer shares a model class with reviewer 1. See `.dev/reflect/pre-issue1051-20261221002429/panel/notes.md`.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 42` = 0.00

## Evidence validation

42 of 42 citations of the merged card were re-read and verified; none dropped. A zero drop count was treated with suspicion: the validator re-read the thin ones (plan line 90 asserts only "no problem" and line 95 names no fixture) and kept them because they are the reason M1 is scoped to line 76. The assertion rules A1 to A10 were not run (no assertions file was supplied).
