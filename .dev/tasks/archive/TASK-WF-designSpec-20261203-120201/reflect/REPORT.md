# Reflection report (UC-1, pre-execution): plan TASK-WF-designSpec-20261203-120201

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.795
citations_total: 160
citations_revalidated: 125
citations_dropped: 2
citations_inferred: 2
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 125` of about 160 (every citation of the nine Blocking findings, over half of the rest).
> - `citations_dropped: 2` (UNFOUNDED, both corrected in the merged findings: a mislabelled plan line in M-08, and a half-false claim in M-18). Four more line numbers were off and were corrected.
> - `citations_dropped_extrapolated: 3`, recording only.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined.

Status is partial for three reasons: two citations were dropped by the evidence validator, the invariant probe left two HIGH items that no debate round resolved (they are incorporated as findings M-01 and M-11), and the spec's labelling is sparse (coverage was inference-assisted).

## Verdict

The plan is a sound, well-grounded plan with nine Blocking gaps. Do not run `/sc:implement` on it before they are fixed (plan edits only; no code). The three owner points stay open, as ordered. None of the nine gaps decides an owner point.

- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/TASK-WF-designSpec-20261203-120201.md`
- Design it implements: `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/source.md`
- Merged findings with evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/reflect/adversarial/merged-output.md` (26 findings: 9 Blocking, 11 Medium, 6 Note)

## Tier decision

Tier 2. Rule 4 fired (three domains: docs, code, tests); `coverage_degraded: parsed-sparse` also forbids a Tier 1 stop. Tier 1 card calibrated C = 0.69. Reviewers: Reviewer 1 (analyzer, haiku class, calibrated 0.81) and Reviewer 2 (qa, opus class, calibrated 0.78). The sonnet slot was excluded from the reviewer pool because the orchestrating session runs there (executor-class rule), so N = 2 and `t2_model_class_diversity` is degraded. The calibrator is sonnet class (disjoint from the reviewers, so `calibrator_diversity: full`; it shares a class with the executor). Single vendor (`t2_vendor_diversity: single`). Debate: 17 diff points, 12 agreed after Round 1, 17 after Round 2; base variant Reviewer 2. Details in `adversarial/adversarial/`.

## Inferred requirements (Pass 2)

The spec has no labelled requirement IDs (`parsed_count` 0), so 51 requirement-shaped statements were extracted with verbatim quotes and `source.md` line numbers. `coverage_pct_union` = 0.8235 (42 of 51), `S_dev_density` = 0.1765. Full table: `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/reflect/artifacts/coverage-matrix.md`. Nine rows had no containment match: INF-009, INF-018, INF-023, INF-035, INF-041 and INF-051 are covered in substance (Tasks 7, 10, 11, 12); INF-021 (age from `collected.end`), INF-022 (clock skew) and INF-033 (verbatim row facts) are real gaps (findings M-02 and M-03). No inferred row was dropped by the validator.

## Findings: Blocking (9)

Each is stated in plain words; the evidence and line numbers are in the merged findings file.

1. M-01 Q3 gate. Task 8 publishes the four dimension keys on the data-source answer alone. The design asks a separate question (Q3) and drops the keys when the answer is No. Plan line 116 says Q3 is part of the first DECISION NEEDED line; it is not. With Q3 = No, Tasks 12, 13 and 16 would build a lifecycle word that nothing produces.
2. M-02 Age and skew. No task owns the sweep file's age (`collected.end` is ISO text and needs converting), the clock-skew label, the "stale" label on a successfully read file over the limit, or the note "no age limit set".
3. M-03 Row facts. Task 13 omits the verbatim facts `policy` and `safe_to_close.reason` the design requires (FR-18). The design's own reader type also lacks them: the fix touches both documents.
4. M-04 Shape check. Task 10 checks only `schema_version`; the design also requires `observed_at`, `collected`, `scope` and `rows` with the right types.
5. M-05 Order. Task 12 exports the per-row lifecycle word, which exists only after Task 13's join, but depends only on Task 11.
6. M-06 Branch name. Task 7 would carry the whole git status header (`name...origin/name [ahead 1]`) as the branch, so the issue-number pattern would not match for tracked branches (`src/superclaude/cli/sweep/probes.py` 608 to 649).
7. M-07 No-worktree rows. Task 8 says a row with no worktree gives null `detail` fields; the design keeps dimension strings, source tags and the summary for such rows. Null should apply to path, branch, origin and issue link only.
8. M-08 Reader test. The design asks that the new JSON be fed through every reader of the sweep JSON. No task does that through the ask relay's successful read path, and Task 8 names `tests/sweep/test_asks.py`, which tests transcript extraction.
9. M-09 Q7 gate. The design gates the row-detail wording (WP-3) on the read-only-boundary answer (Q7). Tasks 13 and 14 do not.

## Findings: Medium (11) and Note (6)

Medium: M-10 owner answers the plan quotes ("1) A", "2) B", "3) B and c") are recorded in no readable file, and a gate that waits for "an answer with option (a)" passes on "1) A" even though the plan itself flags a conflict; M-11 Task 16 should depend on Task 14 only (Task 15 can end as a stop report); M-12 the ask-relay line sits in `SnapshotMeta` with no screen place and no snapshot rule; M-13 Task 11 puts staleness expiry in the collector, whose own contract says it decides nothing about staleness; M-14 "join switched on after the release gate" has no switch; M-15 items 5 and 7 wait for a decision they do not need; M-16 bad rows are not "skipped and counted" and the boundary grep omits `transcript`; M-17 scope-match wording on a failed read; M-18 the export marker test omits summary, branch, links and the two new facts; M-19 the size-limit fixture should include person rows, asks and `detail`; M-20 rows whose id does not start with `orca:` are not handled.

Note: M-21 plan line 26 wording on Q4; M-22 Task 17 lists only Task 16; M-23 `inspector_line_bound` probably needs no change; M-24 wrong builder line pointers in Task 12; M-25 Task 12 numbered before Task 13; M-26 Tasks 9 and 14 not read in full by either card.

## Grounding Gaps

None written (`grounding-gaps.yaml` empty). Not verified in this run: the owner's comments on issues 706 and 409 (including ruling D1); the runtime form of the observer's dispatch id (release check V-8); the code line numbers in M-10 to M-26 outside the sampled set.

## Inferred-claim audit

- `citations_inferred: 2` (R1-2's branch-header example, tagged [INFERRED] by its reviewer; the "Task 12 renumbering" remark in M-25)
- Inferred-fraction: 2 / 160 = 0.01

## Recommendations

### Recommendation R-001: Fix the nine Blocking gaps in the plan, then re-run the review

- **File:** `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/TASK-WF-designSpec-20261203-120201.md` (and `source.md` for M-03)
- **Change:** apply the "what changes if corrected" line of M-01 to M-09 in `reflect/adversarial/merged-output.md`; in the same pass apply M-10 and M-11, which are cheap.
- **Verifier:** `/sc:reflect --mode pre --spec <package>/source.md --tasklist <package>/<plan>.md` returns no Blocking finding for M-01 to M-09; a search of the plan finds "Q3" and "Q7" in the gates of Tasks 8, 13 and 14, "skew" in a task, and `Depends on: Task 13` in Task 12.
- **Linked deviation(s):** none (UC-1)
- **Priority:** P0

### Recommendation R-002: Record the owner answers where an executor can read them

- **File:** a decision record under `.dev/issues/706/` (not staged; the coordinator writes it)
- **Change:** record the answers to Q1 to Q7 and the issue 409 ruling with their dates, and make the DECISION NEEDED gates say "stop when two recorded answers conflict".
- **Verifier:** a Grep of that record for "1) A" and "D1" finds both with dates; gate text in Tasks 6 and 10 names the stop rule.
- **Linked deviation(s):** M-10
- **Priority:** P1

### Recommendation R-003: Decide whether the design or only the plan is corrected for M-03

- **File:** `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/brainstorms/20261203-0917-observer-followup-706/design-spec.md` (merged by pull request 1126)
- **Change:** the design's reader type lacks `policy` and `safe_to_close.reason` that its own FR-18 line requires; either amend the design or state in the plan that the plan's Task 10 overrides it.
- **Verifier:** `SweepRowFacts` (design lines 175 to 178) and line 194 agree.
- **Linked deviation(s):** M-03
- **Priority:** P1
