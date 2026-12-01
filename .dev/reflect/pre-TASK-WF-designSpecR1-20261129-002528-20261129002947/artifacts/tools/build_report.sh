#!/usr/bin/env bash
# Assemble REPORT.md of the second review from the merged card, the coverage matrix and the run telemetry.
# Counts that depend on the evidence validator are written as @@NAME@@ and filled by fill_report.sh.
set -u
cd /home/coder/workspaces/worktrees/IronClaude/issue-721 || exit 1
R=.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947
M=$R/adversarial/merged-output.md
MX=$R/artifacts/coverage-matrix.json
CONS=$R/adversarial/adversarial/consensus-after-round2.md
OUT=$R/REPORT.md

sect() { awk -v h="## $2" '$0==h{p=1;print;next} /^## /{p=0} p' "$1"; }

{
cat <<'EOF'
# Reflect report: pre-execution review (UC-1) of the regenerated P0 plan for issue 721

```yaml
contract_version: 1.9.0
status: @@STATUS@@
mode: pre
tier_reached: 2
confidence_calibrated: 0.87          # mean of the two blind-calibrated Tier 2 cards (0.86 and 0.88); the Tier 1 card calibrated at 0.72
citations_total: @@CITATIONS_TOTAL@@
citations_revalidated: @@CITATIONS_REVALIDATED@@
citations_dropped: @@CITATIONS_DROPPED@@
citations_inferred: @@CITATIONS_INFERRED@@
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
finding_counts: {blocking: 5, label_high: 3, medium: 6, note: 2}
```

> **Citation budget: sampled mode**
> - `citations_revalidated: @@CITATIONS_REVALIDATED@@`: size of the re-Read sample (at most `citations_total`).
> - `citations_dropped: @@CITATIONS_DROPPED@@`: drops observed in the sample only. This is the field that gates promotion.
> - `citations_dropped_extrapolated: @@CITATIONS_EXTRAPOLATED@@`: population estimate, recording only.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Summary

The regenerated plan is much closer than the first one but is still not ready to run as written. Five findings are Blocking and six are Medium. The review run is complete and its evidence was re-read (status above). The five Blocking findings are small repairs to acceptance lines, one constraint and one test; all nine Blocking findings of the first review are fixed in the new text.

- What was reviewed: the 14-task plan `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md` (phase P0, the evidence phase of the design for issue 721; it replaces `TASK-WF-designSpec-20261128-231131`) against its spec `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md` (the design plus section 12, the revision list from the first review).
- How: a Tier 1 grounded pass (calibrated 0.72), then two reviewers on different model classes (analyzer on haiku, qa on opus; the executor class sonnet was excluded), blind calibration of each card (0.86 and 0.88), a two-round debate between two advocates that ended in agreement on 22 of 23 debated points (the last one settled by the orchestrator), and an independent invariant probe that found 12 unaddressed risks, 3 of them HIGH.
- The coverage matrix is lexical and cannot judge a spec whose requirements are labelled `FR-n`: 0 labelled ids were parsed, 81 requirement-bearing spans were inferred and quote-checked, and 47 matched by word overlap (0.5802). 35 of the 81 belong to phases P1 to P3, which the plan defers on purpose (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:19`). Of the 46 P0 rows, 38 matched (0.8261); the other 8 are delivered in substance (see Coverage verdict).
- The debate did not formally converge: three HIGH invariant findings are open (see Debate outcome), so the merged result is marked partial by the adversarial step, although the diff-point agreement was 22 of 23. The three HIGH items refine fixes of findings already graded; they add no new Blocking finding.

**Citation keys used in the tables below:** `P:N` and `plan:N` = line N of `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; `S:N` and `spec:N` = line N of `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md`; `R:N` and `merged-requirements.md:N` = line N of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. A path written out in full is cited as written.

## Verdict (merged card)

FAIL. The plan cannot be accepted as written: five findings are Blocking.

| Grade | Count | Findings |
|---|---|---|
| Blocking (Decision) | 3 | C-005, C-006, X-001 |
| Blocking (Missing) | 2 | C-002, C-004 |
| Medium | 6 | C-001, C-003, C-007, C-010, C-011, C-012 |
| Note | 2 | C-008, C-014 |

Total: 13 findings (5 Blocking, 6 Medium, 2 Note). Ten further debated points are not defects or are descriptive only (see Debate outcome and Withdrawn or not required). The debate did not fully converge: 12 invariant probe findings are unaddressed, 3 of them HIGH (see Invariant probe and Debate outcome).

EOF
sect "$M" "Findings"
echo
sect "$M" "Invariant probe (Round 2.5)"
echo
echo '## Debate outcome'
echo
echo 'Standard depth, two rounds. Agreement on the 23 debated points was 15 of 23 after round 1 and 22 of 23 after round 2 (convergence 0.9565); the one split (C-008, a defect against a Note) was settled by the orchestrator as a Note because the plan follows S:260. The invariant gate is BLOCKED_BY_INVARIANTS: three HIGH items are unaddressed (INV-003, INV-010, INV-011), so the adversarial status is `partial` and round 3 did not run (depth standard). Base variant: reviewer 2 card (0.8357 against 0.7371).'
echo
sed -n '/^| Point/,/^$/p' "$CONS"
echo
sect "$M" "Dropped (not carried as findings)" | sed 's/^## Dropped (not carried as findings)/## Withdrawn or not required/'
echo
sect "$M" "Confirmed T1 findings"
echo
sect "$M" "Coverage verdict"
echo
echo '@@GAPS@@'
echo '## Inferred requirements (Pass 2)'
echo
echo "81 rows (56 of the first review, whose spec lines are unchanged, plus 25 for section 12 of the revised spec), each quote re-checked against its cited spec line by \`artifacts/tools/coverage_match.py\` (none dropped at emission). Match rule: case-folded content-word containment of at least 0.6 against one plan item."
echo
echo '| INF id | Verbatim quote | Citation (file:line) | Match result |'
echo '|---|---|---|---|'
jq -r '.matrix[] | "| \(.requirement_id) | \(.quote|gsub("\\|";"\\\\|")) | \(.citation) | \(if (.matched_task_ids|length)>0 then "matched \(.matched_task_ids[0]) (\(.best_ratio)), scope \(.scope)" else "unmapped (best \(.best_item) \(.best_ratio)), scope \(.scope)" end) |"' "$MX"
cat <<'EOF'

## Review mechanics

- Tier decision (`artifacts/tier_decision.yaml`): Tier 2, first escalating rule 4 (the plan touches four domains: code, tests, docs, config); the parse-density guard (`coverage_degraded: parsed-sparse`) also forbade any Tier 1 stop; C 0.72 is below 0.85 (rule 6) and `S_dev_density` 0.4198 is above 0.20 (rule 5).
- Reviewers: reviewer 1 analyzer on haiku (3 findings), reviewer 2 qa on opus (14 findings). The session's own class (sonnet, the class that wrote the plan) was excluded from the reviewer pool.
- Calibration: Tier 1 card 0.72 (opus calibrator); reviewer cards 0.86 and 0.88 (sonnet calibrators; the calibrator class is disjoint from the reviewers but equals the executor class, so `calibrator_diversity: degraded`).
- Debate: standard depth, Mode A of the adversarial skill, two advocates (haiku, opus), two judges for the scoring passes (sonnet; 9 of 60 verdicts disagreed and were resolved in `base-selection.md`), one fault-finder (opus), one merge executor (sonnet). Round 3 did not run (depth standard).
- Input drift guard: `snapshot.py check` before synthesis printed `NO_DRIFT files=7`.
- Degraded components: `graph:unlisted` (codegraph not usable; the Glob, Grep and Read floor was used), `t2_model_class_diversity: degraded` (2 reviewers of 3 classes), `t2_vendor_diversity: single` (all aliases are one gateway), `calibrator_diversity: degraded`, `executor_class_source` taken from the session identity, not from a flag.

## Recommendations

Priority P0 = repair before `/sc:implement` runs the plan; P1 = repair in the same pass if cheap. Every P0 item is a small text edit to the plan or its source; none needs a new task.

### Recommendation R-01: Check every module that calls `gh`, at run time
- **File:** `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md` (Task 3 acceptance near line 65; Task 4 acceptance at lines 75 and 52)
- **Change:** one test that covers every `tools/*.py` by glob and checks the argument lists of each `gh` call at run time through the recorded-response harness: the repository is named, `--method GET` is present, no GraphQL `mutation`; allow the two exceptions of line 22.
- **Verifier:** a planted `gh api -X POST` call in a throwaway tool module makes the test fail; remove the module afterwards.
- **Linked deviation(s):** C-002, INV-009
- **Priority:** P0

### Recommendation R-02: Save the policy hash and add a re-freeze rule
- **File:** same plan, Task 1 body and acceptance (line 37) and the builder check at line 99
- **Change:** Task 1 saves the SHA-256 of `policy.json` into the package `artifacts/`; the builders of Tasks 6, 8 and 11 refuse on a mismatch; a deliberate policy change gets a new hash, a new snapshot and a recorded reason.
- **Verifier:** a test edits `policy.json` after Task 1 and the build refuses; a second test applies the re-freeze rule and the build runs.
- **Linked deviation(s):** C-004, INV-010
- **Priority:** P0

### Recommendation R-03: Stop forcing an illustration value for the Task 13 acceptance fields
- **File:** same plan, Constraints (line 26) and Task 1 acceptance (line 40)
- **Change:** exempt the acceptance margin, confusion cap and minimum evaluable coverage (owner decision O-9): store them as `illustration: null` with a reason, in both lines.
- **Verifier:** the Constraint and the Task 1 check no longer demand a value for O-9; Task 13 (line 181) and R:625 agree.
- **Linked deviation(s):** C-005, INV-011
- **Priority:** P0

### Recommendation R-04: Derive the repository from worded worktree folders too
- **File:** same plan, Task 7 body and tests (lines 109 and 112)
- **Change:** accept a path component `issue-<N>` or `issue-<N>-<words>` with the number boundary kept (`issue-72` must not match `issue-721`); add a worded folder and a prefix-collision test.
- **Verifier:** the two new tests pass; a fixture with `issue-834-clean` gives repository `IronbellyOrg/IronClaude`, not `ambiguous`.
- **Linked deviation(s):** C-006, INV-012
- **Priority:** P0

### Recommendation R-05: Make the planted-path test of Task 11 able to fail
- **File:** same plan, Task 11 acceptance (lines 155, 158, 159)
- **Change:** plant a path that is missing from all three accounting outputs (mapped, ignored, unmapped); add a per-pull-request check that mapped plus ignored plus unmapped equals the acquired paths; handle `files_truncated`.
- **Verifier:** the planted-path test fails on the corrupted output and passes on the real one.
- **Linked deviation(s):** X-001, INV-013
- **Priority:** P0

### Recommendation R-06: Apply the Medium fixes
- **File:** same plan, as listed in the Fix column of C-001, C-003, C-007, C-010, C-011 and C-012
- **Change:** a tracked-file baseline in Task 1 (C-001); the rebuild input after `finalize` (C-003); the source and read time of "claimed issue" (C-007, INV-003); the snapshot identifier beside every reused figure (C-010); a board section in Task 9 (C-011); the registry hash in the manifest and the proposal's list (C-012).
- **Verifier:** each Fix cell names its own check; re-run `/sc:reflect --mode pre` and expect no Medium finding left from this list.
- **Linked deviation(s):** C-001, C-003, C-007, C-010, C-011, C-012
- **Priority:** P1

### Recommendation R-07: Settle the open invariant questions
- **File:** same plan, Tasks 5, 6, 8, 10, 11 and 13
- **Change:** say which `pending` folders `finalize` moves and how Task 13 picks its snapshot (INV-001, INV-002); name the quantile rule correctly (INV-005); state the effect of owner decision O-15 on pooled figures (INV-004); say what a re-run of Task 8 does (INV-007); say what a record of another repository gets for `subsystems` (INV-006).
- **Verifier:** each question has one sentence in the plan and, where it changes a figure, one test.
- **Linked deviation(s):** INV-001, INV-002, INV-004, INV-005, INV-006, INV-007
- **Priority:** P1

## Inferred-claim audit

- `citations_inferred: @@CITATIONS_INFERRED@@`
- Inferred-fraction: `@@CITATIONS_INFERRED@@ / @@CITATIONS_TOTAL@@` = @@INFERRED_FRACTION@@

EOF
sect "$M" "Notes"
echo
sect "$M" "Calibration (blind, confidence-calibrator, sonnet class) of the base card"
echo
sect "$M" "Overall verdict"
} > "$OUT"
wc -lw "$OUT"
grep -c '@@' "$OUT"
# Fix the one drifted statement of the base card (the calibrator found it): P:26 does not say the plan reports to Clay.
sed -i -e 's/and P:26 reports it to Clay\./and P:26 says such values are reported at the illustration value or at several values./' \
  -e 's/row 3 says P:26 "reports it to Clay" but P:26 says values are reported at the illustration value or several values/row 3 said P:26 reports it to Clay, but P:26 says values are reported at the illustration value or at several values (corrected in this report)/' "$OUT"
