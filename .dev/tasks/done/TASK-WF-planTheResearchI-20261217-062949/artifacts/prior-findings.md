```yaml
contract_version: 1.9.0
status: partial                        # forced by one dropped citation (see "Verified by evidence validator")
mode: pre
tier_reached: 2
confidence_calibrated: 0.72           # blind calibration of the Tier 1 card (self-reported 0.85 not used)
citations_total: 35                   # citation groups checked by the evidence validator
citations_revalidated: 35             # all re-read, although the count is above 20 (stricter than the sampled policy)
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
verdict: FAIL                          # merged reviewer verdict; 2 blocking findings
finding_counts: {blocking: 2, label_high: 0, medium: 2, note: 4}
```

# Reflect report (UC-1, pre-execution): plan for the reviewer-first PR template research (issue 961)

- Spec: `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-055127/source.md`
- Plan: `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-055127/TASK-WF-planTheResearchI-20261217-055127.md`
- Run folder: `.dev/reflect/pre-planTheResearchI-20261217055519/`
- Engine: panel (default), template `@wonsol`, 2 reviewers (sonnet class, haiku class), blind calibration on the opus class, debate by `sc-adversarial-protocol` Mode A, judge on the opus class.

## Verdict

The merged verdict is **FAIL**: two blocking findings, both in Task 10 of the plan, both about its one acceptance check (`git apply --check` of the recommended diff). The rest of the plan covers the spec: the one parsed requirement is covered on Task 11, and the 11 inferred requirement rows are each covered by one or more tasks when read by meaning.

Finding counts (after the evidence validator, merged findings): blocking 2, label_high 0, medium 2, note 4. One more merged row (M9) was withdrawn as false and is not counted.

## Coverage (Step 1B, deterministic)

- Parsed requirements: 1 (`REQ-961001`, `source.md:59`), matched exactly on Task 11 (plan `:151`). `coverage_pct = 1.0`.
- Inferred requirements (Pass 2): 11. The single-task containment rule matched 5; the other 6 are spread over several tasks and are covered by meaning (see the table). `coverage_pct_union = 0.5` by the rule. `S_dev_density = 0.50`, `S_scope = 11`, `S_domains = 2`.
- `coverage_degraded: parsed-sparse` (11 inferred rows against 1 parsed row), so Tier 1 could not stop the review and Tier 2 ran.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | compare at least three variants on the same real PRs, preserve evidence and checklist truth, and deliver an exact recommended template diff for review. | `source.md:11` | none by rule (0.529, Task 6); covered by meaning: Tasks 4, 5, 6, 10, 11 |
| INF-002 | Baseline the current PR template, human and automated authoring, and shipped issue-template conventions | `source.md:16` | containment, Task 1 (0.70) |
| INF-003 | Compare several maintained public or approved internal PR templates, link sources, and identify useful reviewer aids and conventions that do not fit this repository | `source.md:17` | containment, Task 3 (0.706) |
| INF-004 | Draft at least three variants, including minimal and size-aware versions, preserving required checklists, truthful verification, missing-evidence cases and references that do not close unfinished work | `source.md:18` | none by rule (0.429, Task 5); covered by meaning: Tasks 4, 5, 6 |
| INF-005 | Render the incumbent and variants against the merged example PR's recorded current body, a small fix and a larger change; preserve evidence and compare measured lookup steps, author effort and unnecessary text | `source.md:19` | none by rule (0.40, Task 7); covered by meaning: Tasks 7, 8, 9 |
| INF-006 | Post the baseline, rendered examples, comparison, tradeoffs and exact recommended template diff for review; explain automated use and the formatter boundary, with no repository edits, rollout or changes to old PRs before review | `source.md:20` | containment, Task 11 (0.739) |
| INF-007 | Separate measurements from judgments, preserve truthful evidence and checklists, and deliver tradeoffs plus an exact recommended diff for review. | `source.md:28` | none by rule (0.571, Task 11); covered by meaning: plan Constraints `:21`, Tasks 9, 10, 11 |
| INF-008 | This is research only: no template rollout, formatter implementation or edits to old PRs before recommendation review. | `source.md:28` | containment, Task 11 (0.636); also Constraints `:19` |
| INF-009 | A wording recommendation must account for this existing check. | `source.md:44` | containment, Task 10 (0.60) |
| INF-010 | Pins the two checkboxes added by PR 1337, including truthful unrun and not-applicable cases. | `source.md:45` | none by rule (0.455, Task 1); covered by meaning: Tasks 1 and 10 |
| INF-011 | Other scoring consumers remain proposals; do not copy the earlier document-only claim or assume a PR-size rule already exists. | `source.md:48` | none by rule (0.467, Task 2); covered by meaning: Constraints `:24`, Tasks 2 and 5 |

The review run's own coverage rows leave out `source.md:46` (the conditional exact-heading requirement); the plan covers it at `:23` (see M8).

## Merged findings

Source: `adversarial/merged-output.md` (merge of reviewer 1, analyzer, calibrated 0.76, and reviewer 2, qa, calibrated 0.73; convergence 0.9375; base variant 1). The two source cards are in `reviewer-cards/`.

### M1: Blocking (Decision). Task 10's acceptance check names a file the repository root does not hold

- Location: plan `:140` and `:143`. The check is "`git apply --check ./artifacts/recommended-template.diff` from the repository root" (`:140`, repeated as acceptance at `:143`), while `./artifacts/` is defined as the package folder (`:21`).
- What changes if corrected: the Task 10 acceptance check, a named required behaviour of the plan, cannot pass as written.
- Sources: reviewer 1 F1 and reviewer 2 F1 (same defect). Calibrated confidence 0.75.

### M2: Blocking (Decision). A `--no-prefix` diff fails a plain `git apply --check`

- Location: plan `:140` and `:143`. Measured in this run (`artifacts/git-apply-check-evidence.txt`): a diff made with `git diff --no-index --no-prefix` fails `git apply --check` with "No such file or directory" under the default `-p1`, also after the temp path is rewritten, and passes with `-p0`.
- What changes if corrected: the acceptance check at `:143` would pass only with `-p0` or with prefixed paths.
- Source: reviewer 1 F2. Calibrated confidence 0.70. (The sentence that the `diff --git` header is the cause was dropped as unproven; the header keeping the temp path is measured, its role as the cause is not.)

### M3: Medium. Task 8 lets a missing fact become `not run` or `not applicable`

- Location: plan `:116` and `:120`. A fact the sheet does not have "stays as `not run`, `not applicable` or `not known`", and the check at `:120` runs in one direction only. A truthful reading exists (`:110` tags unknowns `[NOT KNOWN]`; `:116` says "never an invented result"), so this is Medium, not blocking.
- Source: reviewer 2 F2 (graded blocking by its author; downgraded in the debate). Calibrated confidence 0.60.

### M4: Medium. Tasks 4 and 6 use Task 2's note but do not depend on it

- Location: plan `:43` to `:45` (Task 2), `:68` and `:90` (the `Depends on` lines of Tasks 4 and 6). The chain is 1, 3, 4, 5, 6; a dependency-order executor could draft variants before Task 2 exists.
- Source: reviewer 1 F3. Calibrated confidence 0.85.

### Notes (not graded as defects)

- M5: the plan words the must-survive checks more loosely than the tests do (plan `:23`; `tests/core/test_pr_template_launch_contexts.py:14`). Task 10 restates the real assertions. (A citation to the base-branch test line was dropped by the validator, see the last section.)
- M6: the plan counts "three existing checks" differently at `:23` and `:140`.
- M7: `:21` says every produced file lives under `./artifacts/`; `:140` builds a scratch copy in the system temp directory.
- M8: the review run's coverage record omits `source.md:46`; a review-record gap, not a plan defect (the plan covers it at `:23`).
- M9 (withdrawn, not counted): reviewer 1's claim that Task 3 has no fallback for a missing search tool is false; plan `:62` records "the search or fetch that failed" and `:57` says web search first.

## Dropped or downgraded

Reviewer 2's F2 went from blocking to Medium (M3). Reviewer 1's F3 went from minor to Medium (M4, a real defect in substance). Reviewer 1's F4 was dropped. The halves of F6 and F7 that the plan text already answers (`:116` requires a non-closing reference; `:45` cites lines 3-5 of the complexity framework, whose line 5 holds the statement) were dropped. The "Drift" label on reviewer 2's F2 was withdrawn (a post-execution class).

## Probe items the debate left open (not graded)

The fault-finder (`adversarial/adversarial/invariant-probe.md`) listed 13 items; 3 addressed, 10 unaddressed (1 HIGH, 7 MEDIUM, 2 LOW). The HIGH one, INV-001, blocked convergence: running the check from inside the package folder makes `git apply` print "Skipped patch" and exit 0, a false pass. It is carried into the M1 recommendation. Two more matter for the repair: INV-002 (the package moves from `.dev/tasks/to-do/` to `.dev/tasks/done/` when the plan completes, so a path check written with the full package path stops resolving) and INV-011 (a variant's change note inside the temp copy would end up in the diff).

## Recommendations

### R-001 (P0): Make Task 10's apply check runnable from the repository root
- **File:** `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-055127/TASK-WF-planTheResearchI-20261217-055127.md`, Task 10 (`:140`, `:143`)
- **Change:** name the diff by its package path, run `git apply --check -v` from the repository root, and require the recorded output to contain "Checking patch .github/PULL_REQUEST_TEMPLATE.md" and no "Skipped patch"; do not `cd` into the package to make `./artifacts/` resolve.
- **Verifier:** on a one-line throwaway diff the new command prints "Checking patch .github/PULL_REQUEST_TEMPLATE.md" and exits 0.
- **Linked findings:** M1, INV-001, INV-003
- **Priority:** P0

### R-002 (P0): Fix the strip level in Task 10
- **File:** same plan file, Task 10 (`:140`, `:143`)
- **Change:** add `-p0` to the check, or build the diff without `--no-prefix` and rewrite every line that names the temp path (header, `---`, `+++`); require the temp copy to hold template text only (change note removed), keep the file mode and the trailing newline; rerun Task 11's inline copy after any Task 10 rerun.
- **Verifier:** repeat the procedure in `artifacts/git-apply-check-evidence.txt` with the new text: exit 0, "Checking patch" line, no "old mode/new mode" lines.
- **Linked findings:** M2, INV-010, INV-011, INV-012
- **Priority:** P0

### R-003 (P1): Tighten Task 8's missing-fact rule
- **File:** same plan file, Task 8 (`:116`, `:120`)
- **Change:** render a fact the sheet does not have as `not known`; use `not run` or `not applicable` only when the fact sheet records that status with its source; add a reverse check at `:120` (every `not run` or `not applicable` in a rendering traces to a fact-sheet entry).
- **Verifier:** re-read Task 8; for each rendering, match each status to a fact-sheet line.
- **Linked findings:** M3, INV-008
- **Priority:** P1

### R-004 (P1): Declare Task 2 as a dependency of Tasks 4 and 6
- **File:** same plan file, Tasks 4 and 6 (`:68`, `:90`)
- **Change:** `Depends on: Task 2, Task 3` on Task 4 and `Depends on: Task 2, Task 5` on Task 6.
- **Verifier:** every `Depends on` line read; Task 2 is an ancestor of Tasks 4 and 6.
- **Linked findings:** M4
- **Priority:** P1

## Run quality and limits

- Executor class was not resolved (no flag, no `EXECUTOR_MODEL_CLASS`, no task-log hint): `executor_class_resolved: false`. The authoring session ran on the model the sonnet alias names, and the sonnet reviewer ran on that same model, so the independence guarantee between author and one reviewer is weakened.
- Reviewer 2's self-report named a different vendor from its pinned model (`identity_mismatch_suspected: true`); its findings were checked against the real plan lines by the debate and the validator, not taken on trust.
- Reviewer 1's findings block failed the panel parser (two claims over 300 characters) after one re-ask; the card text and findings still went to the debate. The re-ask was done by a fresh reviewer instance because `SendMessage` was blocked by the launch-level guard; the Round 2 rebuttals in the debate were done the same way (`fallback_mode: true`).
- No snapshot isolation was used (`reviewer_isolation: disabled`); the reviewers read the live worktree. They are read-only agents, and the repository is unchanged outside `.dev/` (checked with `git status --short`).
- The T1 card's one citation about `.gitignore:56` was too loose (the cache folders are ignored at other lines); it is a Note and changes no finding.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: 0 / 35 = 0.00

## Verified by evidence validator

The `evidence-validator` agent re-read every citation of the draft (35 citation groups: the 11 inferred-requirement rows, every plan and spec line cited, the coverage counts against `artifacts/coverage-matrix.json`, the measured evidence file, the probe table, and the 3 citations the panel pre-check had flagged). Result: 34 verified, 1 dropped, 1 command passed through (not re-run by policy).

- Dropped: the draft's citation `tests/core/test_default_branch_agreement.py:19` in note M5 (line-mismatch: line 19 is only `template = _find(`; the regex is on line 20). The claim is true; the citation was removed from M5 rather than corrected.
- The three pre-check flags were checked and are not defects: reviewer 1's F2 quote differs from the plan only by a closing backtick (tolerated); the two reviewer 2 F3 files exist, and its lines hold the coverage statements it describes (the "missing-file" flag meant they were outside the review snapshot).
- Two limits the validator named, kept here: `artifacts/git-apply-check-evidence.txt` records no exit status and no "Checking patch" line, so the verifier text in R-001 and R-002 ("exit 0, Checking patch line") is a proposed check, not something already measured; and `docs/reference/complexity-framework.md:21-24`, which the plan cites at `:45` for the status statement, are the scoring steps (the statement is at line 5; see M7 and the dropped list).
- Wording fix: the per-finding "calibrated confidence" numbers in M1 to M4 come from the blind calibrator's per-finding table (opus class); the card scores 0.76 and 0.73 are the calibrator's card-level scores.
- A pass that drops one item out of 35 is plausible here: every plan-line citation held.
