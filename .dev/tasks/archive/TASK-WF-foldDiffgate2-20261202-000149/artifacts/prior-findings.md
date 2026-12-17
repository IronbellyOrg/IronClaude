```yaml
contract_version: 1.9.0
status: partial                      # adversarial status partial (4 HIGH invariants dispositioned without a further debate round)
mode: pre
tier_reached: 2
confidence_calibrated: 0.92          # merged base card (reviewer 2) 0.92; reviewer 1 card 0.92; T1 card 0.30 (no declared claim class, see calibration.yaml)
citations_total: 72                  # distinct file:line locators in the report and the merged card; zero-drop-flag: true (audit-logged for spot check)
citations_revalidated: 72
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report (UC-1, pre-execution): regenerated plan for the Diffgate fold, issue 877 (change set 2 of 2)

Spec: `.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261201-230039/source.md` (57 lines)
Plan: `.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261201-230039/TASK-WF-foldDiffgate2-20261201-230039.md` (155 lines)
Merged review card: `.dev/reflect/pre-foldDiffgate2-20261201230459/adversarial/merged-verdict.md`

## Verdict

**FAIL: 3 Blocking, 4 Medium, 9 Note.** All 10 requirement ids are cited by the plan, the four blocking findings of the first review (B-1 to B-4) are addressed in task text, and the replacement wording for Review Loop bullets 5 and 6 still matches the real bullets and keeps every pinned phrase. Three problems remain, each local to the plan text. Nothing was run by the reviewers except read-only file reads; no test, no replay in a clone, no `make` target.

Tier 2 ran because inferred rows (12) outnumber parsed rows (10), so the parse-density guard forced it (`coverage_degraded: parsed-sparse`, `S_dev_density` 0.3182, rule 5). Parsed coverage is 1.0 by id; that figure hid two of the three blocking findings (MF-7).

## Blocking findings (full text and fixes in the merged card)

### MF-1 (Decision): the check that the unattended pin works cannot fail
`source.md:44` asks that removing one non-flag line of the `## Unattended mode` section makes the new test fail. Plan:96 deletes line 459 from the base text and asserts only that the sha256 differs from the pin: any deletion does that, so a pin that covered too little (the heading only) passes it and the revert probe. Fix: run the test's own section helper and pin: `helper(base) == PIN`, then for each non-flag, non-blank line of the section delete it and assert `helper(mutated) != PIN`; name these assertions in plan:101. Single edit for the block at plan:96-103.

### MF-2 (Decision): the checks other than pytest have no pre-existing path
R-009 (`source.md:19`) and plan:28 say a failing check that also fails on the base is pre-existing. Task 5 replays only pytest failures (plan:127), records only `PRE-EXISTING: <node id>` (plan:129) and requires `make lint`, `make verify-sync` and both front-matter checks to be passing (plan:132). Fix, one edit to plan:127-133: replay every failing check in the base clone with the same command form (`make lint`; `make sync-dev` then `make verify-sync` as one pair; the front-matter awk on the clone's copy); define "also fails on the base" per check type (pytest: base exit 1 with the node id collected; `make`: a recipe-error line in the base output and branch failure lines a subset of the base's, because GNU make exits 2; awk: exit 1); record `PRE-EXISTING: <node id or check command>`; let plan:132 accept "passing or listed as PRE-EXISTING".

### MF-3 (Missing): no task carries the pull request step or the body quote
`source.md:36` (owner direction: open with `/sc:pr-submit --monitor 3 --base integration`, `Refs #877` or `Fixes #877` only if it completes the issue, never merge) and `source.md:38-40` ("a requirement of the plan": the pull request body quotes the retirement record) are carried by no task; the plan mentions the pull request only at plan:25 and plan:129. One finding, one fix place. Fix: carried text, not a task that opens the pull request: after plan:149 add a hand-off for the owner's session (commit and push the changed files and the package to the branch; `/sc:pr-submit --monitor 3 --base integration` for `IronbellyOrg/IronClaude` with `Refs #877`; never merge; the body quotes `artifacts/retirements.md` and the closing `BASE:` / `PRE-EXISTING:` block of `artifacts/t5-checks.log`; re-run `git add .dev/tasks` after the archive move using located paths). Acceptance: compare the hand-off with the quoted line of `source.md:36`, check both quoted files exist, and after the pull request opens read it with `gh pr view --repo IronbellyOrg/IronClaude --json body,baseRefName,state`. Both reviewers were told about this item by the orchestrator mid-run, so their agreement on it is not independent evidence; both debate advocates decided it from the plan and spec text.

## Medium findings (one line each; full text in the merged card; warnings only)

- MF-4 Task 6's hash half compares `<hash>  <path>` lines with bare hashes through `comm -12` and cannot print a match (plan:148); cut the column, require non-empty lists, add a scratch demonstration.
- MF-5 The docstring naming the five script-only cases, the archive location in each retirement section and the base-commit comment have no acceptance line (plan:99-103, :113-115).
- MF-6 Task 5 keeps no log of the replay command, exit status, collected-or-not and failure lines; a pytest run that collects nothing passes the acceptance vacuously (plan:125-133).
- MF-7 (audit instrument, `consumer-unknown`) The coverage matcher drops inferred quotes on lines that hold a requirement id and counts a parsed id as covered wherever it appears, so 1.0 hid MF-1 and MF-2 (`artifacts/coverage_match.py:74`, `:86-88`). No plan edit; follow-up for the matcher.

## Notes

N-1 `RESTORE VERIFIED` required but never printed (plan:97, :101). N-2 "no edit to those test files" against the allowed listed edit (plan:64). N-3 unattended section range 453-463 in the spec, 453-464 in the plan (the plan's definition is operative). N-4 Task 2's pytest list omits `test_review_severity_rule.py`. N-5 the changed-test-file rider in Task 6 has no check. N-6 `./artifacts/` means `$PKG/artifacts/`. N-7 the ancestry half of the base-id check and `grep -c retire` cannot fail. N-8 the base replay in a fresh clone is unrun (UNVERIFIED). N-9 bullet pins use `_flat`, so a whitespace-only edit keeps the hash (byte identity is enforced by the Task 1 and 2 diff checks).

## Inferred requirements (Pass 2)

12 inferred rows, 5 matched by containment (INF-003, INF-006, INF-008, INF-010, INF-011). The 7 unmatched rows are covered by content except INF-005 (the owner direction), which is MF-3. Row ids and line numbers are in `artifacts/coverage-matrix.json`; the T1 card first mislabelled INF-005 and INF-009 and was corrected after the blind calibrator caught it (`t1-card.md`, CORRECTION paragraph).

## Recommendations

### Recommendation R-001: Make the unattended-pin check run the test's helper
- **File:** `.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261201-230039/TASK-WF-foldDiffgate2-20261201-230039.md` (Task 3, plan:92-103)
- **Change:** see MF-1.
- **Verifier:** the scratch log shows `helper(base) == PIN` true and `helper(mutated) != PIN` for each named line; a helper that pins the heading only fails the first assertion in a scratch run.
- **Linked deviation(s):** MF-1
- **Priority:** P0

### Recommendation R-002: Give every check a pre-existing path
- **File:** same plan (Task 5, plan:125-133)
- **Change:** see MF-2 and MF-6 (one edit).
- **Verifier:** re-read Task 5's acceptance: a `make lint` failure that also fails in the clone is listed as `PRE-EXISTING: make lint`; a main run that exits 2, 4 or 5 is not read as "no failures".
- **Linked deviation(s):** MF-2, MF-6
- **Priority:** P0

### Recommendation R-003: Carry the pull request hand-off and the body quote
- **File:** same plan (after Task 6, plan:149-154)
- **Change:** see MF-3.
- **Verifier:** `gh pr view --repo IronbellyOrg/IronClaude --json body,baseRefName,state` shows `Refs #877`, base `integration`, state open, and the quoted retirement sections and `BASE:` block.
- **Linked deviation(s):** MF-3
- **Priority:** P0

### Recommendation R-004: Repair the Medium items in the same pass if cheap
- **File:** same plan (Task 3 and Task 4 acceptance, Task 6 hash half)
- **Change:** see MF-4 and MF-5.
- **Verifier:** the scratch demonstration prints the copied archive file's hash.
- **Linked deviation(s):** MF-4, MF-5
- **Priority:** P1

## Inferred-claim audit

- `citations_inferred: 0`

## Run notes (deviations from the full protocol)

- Tier 2 reviewers: haiku (analyzer lens) and opus (qa lens); the session's own class (sonnet alias) was excluded as executor and used as calibrator (`calibrator_diversity: degraded`; `t2_vendor_diversity: single`, warn only).
- The T1 card was written by the same session that wrote the plan (self-review), calibrated blind at 0.30 because the card declares no claim class (0.75 with `doc_contract`/`doc_static`); it did not set the tier. The calibrator caught two mislabelled coverage rows in it; the corrected card was sent to both reviewers mid-run, which is why agreement on the pull request item (MF-3) is not independent.
- The adversarial merge was run by a `debate-orchestrator` agent with two advocates and one fault-finder; diff analysis, scoring (including the reversed pass), refactor plan and merge were inline in that agent, no merge-executor agent was dispatched, and 4 HIGH invariants were dispositioned without a further round (status `partial`, convergence 0.90, 18 of 20 diff points). All delegated agents were read-only.
- Before any reviewer started, the orchestrator reworded three acceptance lines of the plan (hunk-count check, unattended range, "single-hunk" wording) and refreshed `artifacts/input-hashes.txt` (the first copy is `input-hashes.initial.txt`); the coverage matrix was rerun with unchanged counts.
- Memory hydrate and persist were skipped so that no tracked file outside the plan's scope changes.
- The base replay in a fresh clone (`uv run --frozen`), every test and every `make` target are unrun by any reviewer.
