```yaml
contract_version: 1.9.0
status: partial               # one citation dropped by the evidence validator (Risks, bullet 1)
mode: pre
tier_reached: 1
confidence_calibrated: 0.67
citations_total: 15
citations_revalidated: 15
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report: plan TASK-WF-designSpec-20261212-224813 against its source (pre-execution)

Paths below are relative to `.dev/tasks/to-do/TASK-WF-designSpec-20261212-224813/` unless they start with `artifacts/` (this run's own folder).

> **WARN (explicit pin overrides the rubric).** The run was pinned to Tier 1 by `--depth quick`. The rubric would have escalated to Tier 2 on three counts: the calibrated confidence is 0.67 (below 0.85, rule 6), `S_dev_density` is 0.2727 (above 0.20, rule 5), and the parse-density guard fired (`coverage_degraded: parsed-sparse`, 24 inferred rows against 9 parsed). A single-reviewer card carries the same representational bias the protocol exists to avoid, so read this report as an advisory pass, not a verdict.

## Verdict

The plan covers every parsed requirement and, in a manual read, the whole design. It misses one verification check the design says the plan must keep, and one of its tasks is too large to review cheaply. Neither finding stops the plan from being used once the first is fixed.

- Parsed coverage: 9 of 9 requirement ids (`REQ-777001` to `REQ-777009`) sit on a `Covers:` line of a task (`TASK-WF-designSpec-20261212-224813.md:36`, `:52`, `:72`, `:91`, `:106`, `:128`; ids defined at `source.md:115-123`).
- Union coverage (parsed plus inferred): 24 of 33 rows, `coverage_pct_union` 0.7273. The 9 unmatched inferred rows are INF-D1, INF-D3, INF-D4, INF-D6, INF-D7, INF-C2, INF-C5, INF-C8 and INF-C11. The matcher is word containment, so it undercounts. A manual read finds each one covered by Task 1, Task 2 or Task 7, but that read is not itemized row by row (the blind calibrator scored coverage completeness 0.75 for this reason). See `artifacts/coverage.json`.

## Findings

### Finding F1 (blocking, Missing): design check 14 is not in the plan

- **Location:** `TASK-WF-designSpec-20261212-224813.md:140` and `:145-148` (Task 7).
- **Evidence:** `source.md:144` is check 14: on the day the pull request opens, every issue in a Filed proposal cell is OPEN and every issue cited as built has a merged pull request. `source.md:165` says the plan must keep the verification table of section 7. Task 7 runs checks 1 to 9, the scope check, the two test runs, `make lint`, `make verify-sync` and markdownlint, and re-fetches `origin/integration`, but it never names check 14. Task 5 reads the issue states once, when it writes the registers (`TASK-WF-designSpec-20261212-224813.md:98-112`), which can be days before the pull request opens.
- **Why it blocks:** the map's proposal links are only true if the issue states are re-read at open time. Without the check the implementer can ship stale states and every acceptance criterion still passes.
- **Default remediation:** add check 14 to the body and the acceptance criteria of Task 7.

### Finding F2 (medium): Task 6 is too large to review as one change

- **Location:** `TASK-WF-designSpec-20261212-224813.md:116-134` (Task 6, more than 800 words).
- **Evidence:** it delivers six sections (proposed order, open decisions, whole-chain section with the bounded search, conflicts, limits, change log) in one task.
- **Consequence:** the per-task review of `/sc:implement` cannot tell which section failed, and a retry redoes all six. It blocks nothing.
- **Default remediation:** split after the open decisions section into a second task and keep each `Covers:` id on the task that delivers it.

### Finding F4 (note): the matcher hides F1

- **Location:** `artifacts/coverage.json`.
- **Evidence:** INF-C14 (design check 14) is scored as covered by Task 5 at ratio 0.786 because Task 5 reads issue states. The matcher cannot tell a read at write time from a re-read on the day the pull request opens.

## Dropped before synthesis

The first draft of the card held a finding F3 (the glossary count in Task 4). The blind calibrator found that its citation did not say what the card claimed, and that the list does name the 34 pieces it states. It was dropped, not downgraded.

The evidence validator then dropped one citation of the report: the first risk said that "every task" reads the untracked merged-requirements file and cited `TASK-WF-designSpec-20261212-224813.md:23`, but that line only says the rule ids refer to that file (Task 7 names no merged-spec rule). The risk is reworded and tagged `[INFERRED]`. This is the one drop that makes `status: partial`.

## Risks

- [INFERRED] The tasks that cite merged-spec rule ids (Tasks 1 to 6) depend on `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/merged-requirements.md`, which is untracked, so those tasks cannot be run from a clean clone. The plan names the dependency once, as a constraint (`TASK-WF-designSpec-20261212-224813.md:23`).
- The risk surface here is thin (the calibrator scored it 0.50): the card does not carry over the label-ruling, row-splitting and size risks that the source itself lists.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 10` = 0.00

## Recommendations

### Recommendation R-1: add check 14 to Task 7

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-224813/TASK-WF-designSpec-20261212-224813.md`
- **Change:** in Task 7, add a body sentence and an acceptance criterion that re-read the state of every issue in a Filed proposal cell and every pull request cited as built (with `--repo IronbellyOrg/IronClaude`) on the day the pull request opens, and record the result in `./artifacts/map-checks.txt`.
- **Verifier:** `grep -n "check 14" .dev/tasks/to-do/TASK-WF-designSpec-20261212-224813/TASK-WF-designSpec-20261212-224813.md` returns a hit between the lines of Task 7.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-2: split Task 6

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-224813/TASK-WF-designSpec-20261212-224813.md`
- **Change:** make the whole-chain section, the conflicts, the limits and the change log a separate task that depends on the first half, and keep every `REQ-` id on exactly one `Covers:` line.
- **Verifier:** the plan has 8 `## Task` headings and each of the nine ids appears on one `Covers:` line.
- **Linked deviation(s):** F2
- **Priority:** P2

## Calibration

Blind calibration by the `confidence-calibrator` agent: C = 0.67 (citation grounding 0.70, coverage completeness 0.75, deviation-classification clarity 0.60, risk surface coverage 0.50, recommendation actionability 0.80). `calibrator_diversity: degraded` (one model class, inline card). Details are in `artifacts/calibration.yaml`.
