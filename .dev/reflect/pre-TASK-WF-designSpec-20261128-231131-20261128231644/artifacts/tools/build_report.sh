#!/usr/bin/env bash
# Assemble REPORT.md from the merged card, the coverage matrix and the run telemetry.
# Counts that depend on the evidence validator are written as @@NAME@@ and filled by fill_report.sh.
set -u
cd /home/coder/workspaces/worktrees/IronClaude/issue-721 || exit 1
R=.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644
M=$R/adversarial/merged-output.md
MX=$R/artifacts/coverage-matrix.json
PLAN=.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md
SPEC=.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md
OUT=$R/REPORT.md

sect() { awk -v h="## $2" '$0==h{p=1;print;next} /^## /{p=0} p' "$1"; }

{
cat <<'EOF'
# Reflect report: pre-execution review (UC-1) of the P0 plan for issue 721

```yaml
contract_version: 1.9.0
status: @@STATUS@@
mode: pre
tier_reached: 2
confidence_calibrated: 0.86          # mean of the two blind-calibrated Tier 2 cards (0.82 and 0.90); the Tier 1 card calibrated at 0.73
citations_total: @@CITATIONS_TOTAL@@
citations_revalidated: @@CITATIONS_REVALIDATED@@
citations_dropped: @@CITATIONS_DROPPED@@
citations_inferred: @@CITATIONS_INFERRED@@
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
finding_counts: {blocking: 9, label_high: 6, medium: 9, note: 1}
```

> **Citation budget: sampled mode**
> - `citations_revalidated: @@CITATIONS_REVALIDATED@@`: size of the re-Read sample (at most `citations_total`).
> - `citations_dropped: @@CITATIONS_DROPPED@@`: drops observed in the sample only. This is the field that gates promotion.
> - `citations_dropped_extrapolated: @@CITATIONS_EXTRAPOLATED@@`: population estimate, recording only.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Summary

The plan is not ready to run as written. Nine findings are Blocking and nine are Medium; the review run is complete and its evidence was re-read (status above), so the plan needs the repairs listed under Recommendations before `/sc:implement` runs it.

- What was reviewed: the 14-task plan `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md` (phase P0, the evidence phase of the design for issue 721) against its spec `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md`.
- How: a Tier 1 grounded pass (calibrated 0.73), then two reviewers on different model classes (analyzer on haiku, qa on opus; the executor class sonnet was excluded), blind calibration of each card (0.82 and 0.90), a two-round debate between two advocates that ended in agreement on all 27 debated points, and an independent invariant probe that found 15 unaddressed risks, 6 of them HIGH.
- The coverage matrix is lexical and cannot judge a spec whose requirements are labelled `FR-n`: 0 labelled ids were parsed, 56 requirement-bearing spans were inferred and quote-checked, and 22 matched by word overlap (0.3929). 35 of the 56 belong to phases P1 to P3, which the plan defers on purpose (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:19`). Read in substance, every P0 item is delivered except where a finding below says otherwise.
- The debate did not formally converge: six HIGH invariant findings are open (see Debate outcome), so the merged result is marked partial by the adversarial step, although the diff-point agreement was 27 of 27.

EOF
cat /tmp/legend.txt
sect "$M" "Verdict" | tail -n +2 | sed '1,1d' | sed '1i ## Verdict (merged card)\n'
echo
sect "$M" "Findings"
echo
sect "$M" "Invariant probe findings (not debated)"
echo
sect "$M" "Debate outcome"
echo
sect "$M" "Withdrawn or not required"
echo
sect "$M" "Confirmed T1 findings"
echo
sect "$M" "Coverage verdict"
echo
cat $R/artifacts/gaps.txt
echo '## Inferred requirements (Pass 2)'
echo
echo "56 rows, each quote re-checked against its cited spec line by \`artifacts/tools/coverage_match.py\` (none dropped at emission). Match rule: case-folded content-word containment of at least 0.6 against one plan item (a \`## Task\` block or the \`## Constraints\` block). Scope P0 = delivered in this plan; P1 to P3 = deferred phases."
echo
echo '| INF id | Verbatim quote | Citation (file:line) | Match result |'
echo '|---|---|---|---|'
jq -r '.matrix[] | "| \(.requirement_id) | \(.quote|gsub("\\|";"\\\\|")) | \(.citation) | \(if (.matched_task_ids|length)>0 then "matched \(.matched_task_ids[0]) (\(.best_ratio)), scope \(.scope)" else "unmapped (best \(.best_item) \(.best_ratio)), scope \(.scope)" end) |"' "$MX"
cat <<'EOF'

## Review mechanics

- Tier decision (`artifacts/tier_decision.yaml`): Tier 2, first escalating rule 4 (the plan touches four domains: code, tests, docs, config); the parse-density guard (`coverage_degraded: parsed-sparse`) also forbade any Tier 1 stop; C 0.73 is below 0.85 (rule 6) and `S_dev_density` 0.6071 is above 0.20 (rule 5).
- Reviewers: reviewer 1 analyzer on haiku, reviewer 2 qa on opus. The session's own class (sonnet, the class that wrote the plan) was excluded from the reviewer pool. Reviewer 1's reply was cut by the harness at about 4000 characters and was re-assembled from three replies.
- Calibration: Tier 1 card 0.73 (opus calibrator); reviewer cards 0.82 and 0.90 (sonnet calibrators; the calibrator class is disjoint from the reviewers but equals the executor class, so `calibrator_diversity: degraded`).
- Debate: standard depth, Mode A of the adversarial skill, two advocates (haiku, opus), two judges for the scoring passes (sonnet), one fault-finder (opus), one merge executor (sonnet). Base variant: reviewer 2's card (0.8970 against 0.7622). Round 3 did not run (depth standard).
- Degraded components: `graph:unlisted` (codegraph not usable; the Glob, Grep and Read floor was used), `t2_model_class_diversity: degraded` (2 reviewers of 3 classes), `t2_vendor_diversity: single` (all aliases are one gateway), `calibrator_diversity: degraded`, `executor_class_source` taken from the session identity, not from a flag.

EOF
echo '## Recommendations'
echo
cat <<'EOF'
Priority P0 = repair before `/sc:implement` runs the plan; P1 = repair in the same pass if cheap.

### Recommendation R-01: Make the Task 14 scope check able to see new files
- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md` (Task 1 body and acceptance; Task 14 acceptance at line 189)
- **Change:** Task 1 saves the output of `git ls-files --others --exclude-standard` into the package `artifacts/`; Task 14 checks `git diff --name-only origin/integration` plus the current untracked list, minus the saved list, and allows only `.dev/estimation/`, the package, and an explicit `docs/memory/reflect/` allowance.
- **Verifier:** a dry run that creates a throwaway file under `src/` makes the check fail; remove the file afterwards.
- **Linked deviation(s):** M-01, M-19, INV-001
- **Priority:** P0

### Recommendation R-02: Test that the table rebuilds byte-identical
- **File:** same plan, Task 10 and Task 11 acceptance (lines 140 to 142, 154)
- **Change:** add that two builds from the same snapshot and registry give byte-identical `table.json` and `table-report.md`.
- **Verifier:** `cmp` of the two builds exits 0 in a test.
- **Linked deviation(s):** M-02
- **Priority:** P0

### Recommendation R-03: Give the proposal a version and a place to record approval
- **File:** same plan, Task 14 body and acceptance (lines 184 to 190)
- **Change:** `proposal.md` carries a version line; its closing step asks Clay to reply in the pull request and the story file naming the snapshot identifier and that version.
- **Verifier:** `proposal.md` contains a `version:` line, and its last section names both places.
- **Linked deviation(s):** M-03, INV-003
- **Priority:** P0

### Recommendation R-04: Connect the clock-start inputs
- **File:** same plan, Tasks 4, 5, 7, 8 (lines 67, 80, 104, 115)
- **Change:** acquire first-commit times in Task 4; resolve `start_at` after the transcript intervals exist (after Task 7) and recompute `elapsed_hours` and the `pre-claim` flag.
- **Verifier:** a test with a record whose first transcript event precedes the claim comment gives that event as the start and sets `pre-claim`; a second test covers the first-commit fallback.
- **Linked deviation(s):** M-04, INV-004
- **Priority:** P0

### Recommendation R-05: Move the Task 1 manifest check to Task 6
- **File:** same plan, Task 1 acceptance (line 38) and Task 6 acceptance
- **Change:** the third Task 1 acceptance line moves to Task 6 as: `manifest.json` holds the SHA-256 of `policy.json` and the builder refuses to run without it.
- **Verifier:** every Task 1 acceptance line can be checked from Task 1's own files.
- **Linked deviation(s):** M-05
- **Priority:** P0

### Recommendation R-06: Show thin status at the illustration floors, not at 10
- **File:** same plan, Task 12 and Task 13 acceptance (lines 163 and 177)
- **Change:** replace "n under 10 is labelled thin" by thin status at the floors 5, 10 and 15, labelled owner value O-3, in both lines (and in the Task 12 and Task 14 mentions of thin classes).
- **Verifier:** `grep -n "n under 10"` on the plan returns nothing.
- **Linked deviation(s):** M-06, INV-006
- **Priority:** P0

### Recommendation R-07: Put the gap rule and thresholds in the manifest header
- **File:** same plan, Task 6 body and acceptance (line 91)
- **Change:** `manifest.json` also holds the gap rule and the idle thresholds; each record's `idle_seconds` set must equal that list.
- **Verifier:** a test reads `manifest.json` and finds the gap rule and the three thresholds, and compares them with a record.
- **Linked deviation(s):** M-07, INV-007
- **Priority:** P0

### Recommendation R-08: Widen the Constraint on explicit repository names
- **File:** same plan, Constraints (line 22)
- **Change:** allow `gh repo list IronbellyOrg` and GraphQL queries that name the owner and repository inside the query.
- **Verifier:** the Constraint text names both calls; Tasks 3 and 4 then pass the final Constraint review.
- **Linked deviation(s):** M-08, M-16, INV-008
- **Priority:** P0

### Recommendation R-09: Say which module classifies, and test it dataset-wide
- **File:** same plan, Tasks 10 and 11 (lines 137, 148, 151, 154)
- **Change:** `table.py` calls `classify_paths.py` (the only classifier); Task 11 re-runs `build_dataset.py` so records carry `subsystems`; add the dataset-wide test that fails when a pull request path is neither mapped, ignored nor listed as unmapped; define where the security or data-migration flag comes from.
- **Verifier:** after Task 11 `table.json` contains a `feature|complex` row with n; the dataset-wide test fails on a planted unmapped path.
- **Linked deviation(s):** M-09, INV-009
- **Priority:** P0

### Recommendation R-10: Apply the Medium fixes
- **File:** same plan, as listed in the Fix column of M-10 to M-18
- **Change:** repository derivation for sessions (M-10); a known-positive search check (M-11); Task 9 depends on Task 6 (M-12); a provisional snapshot folder (M-13); transcript interval file hashed into the sources (M-14); owner marker on the clock end (M-15); `--method GET` and no `mutation` (M-16); hook-safe stored files (M-17); the test-location decision for Clay (M-18).
- **Verifier:** each Fix cell names its own check; re-run `/sc:reflect --mode pre` and expect no Medium finding left from this list.
- **Linked deviation(s):** M-10 to M-18
- **Priority:** P1

### Recommendation R-11: Close the HIGH invariant findings
- **File:** same plan, Tasks 4, 6, 7, 8
- **Change:** put the registry hash and the active-hours file hash into the snapshot identifier inputs, or version the snapshot (INV-010); read `<project>/<session>/subagents/` transcripts as well (INV-012); store or hash the transcript scan so a rebuild after retention cannot silently change the figures (INV-002).
- **Verifier:** a test shows two builds with a changed registry give different identifiers; a fixture with a subagent transcript raises summed agent-hours.
- **Linked deviation(s):** INV-002, INV-010, INV-012
- **Priority:** P1

## Inferred-claim audit

- `citations_inferred: @@CITATIONS_INFERRED@@`
- Inferred-fraction: `@@CITATIONS_INFERRED@@ / @@CITATIONS_TOTAL@@` = @@INFERRED_FRACTION@@

EOF
sect "$M" "Notes"
} > "$OUT"
wc -lw "$OUT"
grep -c '@@' "$OUT"
