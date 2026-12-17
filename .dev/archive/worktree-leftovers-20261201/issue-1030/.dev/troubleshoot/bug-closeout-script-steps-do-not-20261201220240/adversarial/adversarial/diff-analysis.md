# Diff Analysis: fix proposals for issue 1030 (merge test in settle.sh)

## Metadata
- Generated: 2026-12-01T22:26:56Z (timestamp re-captured from the command clock after the fact; the file was first written a few minutes earlier)
- Variants compared: 3 (variant-1 = Fix 1, variant-2 = Fix 2, variant-3 = Fix 3)
- Total differences found: 18 (table rows: 2 + 6 + 3 + 4 + 3)
- Categories: structural (2), content (6), contradictions (3), unique (4), shared assumptions (3)
- Depth: quick; focus: correctness, risk, test-coverage
- Taxonomy tags: L1 surface (S-001), L2 structural (S-002, C-001, C-002), L3 state-mechanics (C-003 to C-006, X-001 to X-003, A-001 to A-003)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 (L1) | Document layout | Problem, change, evidence, risks, test plan (one change list per step) | Same sections; adds a per-step bullet list and a longer doc-anchor list | Same sections; opens with "placements chosen so pinned tests keep passing" and numbers four placements | Low |
| S-002 (L2) | Where the merge decision lives | One shared function `require_merged` called from five steps | No shared function; one jq predicate repeated per step | Same single predicate per step, inside `load_pr` for issue and audit; no new top-level function | Medium |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 (L2) | issue and audit gate | `require_merged "$PRJ"` after `load_pr` (:801, :875), before `find_issue` | jq test inside `load_pr` after the object test (:765), one PRJ read | Same as variant 2, with the literal `issue_out escalated why=not_merged` kept inside `load_pr` and `cmd_audit` body free of `gh `, `orca`, `git ` | Medium |
| C-002 (L2) | evidence gate | An extra `gh pr view ... --json mergedAt` read after `resolve_repo` (:944), before `mktemp` (:947) | Move the existing `tpr` read and its two `ev_fail` checks (:956-958) above `mktemp` (:947), then the jq test | Gate on the `tpr` already read at :956-958, after its object check, `rm -rf "$EV_DIR"` as `ev_fail` does, before the timeline read | High |
| C-003 (L3) | task gate position | After `resolve_repo` (:1186), before the `not_reached` branch (:1194) | After the usage check (:1190), before `not_reached` (:1194) | After `resolve_repo` and after `not_reached` (:1194-1197), before `make_work` and the orca checks | High |
| C-004 (L3) | entry `--pr` | Required `--pr N` at parse time, plus `resolve_repo` | Required `--pr`, `setfail usage "entry needs --pr"` (exit 2) | Optional at parse; `setfail usage` only after the `--match differs` check (:1103) | High |
| C-005 (L3) | Read failure tokens | Keep each step's lookup token | Keep each step's lookup token; entry gives `entry_command_failed`, task gives `task_lookup_failed` | Keep each step's lookup token; adds explicit unreadable-PR test cases per step | Low |
| C-006 (L3) | Documentation anchors named | refs/settle.md, refs/result.md, templates/result.md, SKILL.md, design doc (:187, :235, :285, :412), `AUDIT_WHY_TOKENS` | Same plus `docs/designs/sc-closeout.md:180` and `:359` and `SKILL.md:89` | Same files as variant 1; says to update entry callers (about ten) and task callers (about twenty) | Low |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Does the evidence change keep `calls[:5] == EXPECTED_EVIDENCE_CALLS` (tests/skills/test_closeout_protocol.py:2548-2607)? | V1 and V2 list this test as a risk of their own evidence change | V3 says its placement leaves it unchanged. Verified by Read: the pinned list is `issue view` (first), then `pr view` with the full seven-field `--json`, then the timeline, then two `pr list` calls. V1 inserts a new call after `resolve_repo`; V2 moves the PR read above the issue read at :953, swapping the first two calls. Only V3 keeps the order. | High |
| X-002 | Does the task gate before `not_reached` keep `:3013-3019`? | V1 and V2 place the gate before :1194 and list the test as a risk | V3 places it after :1197 so a task with no PR in the world still prints `not_reached` | High |
| X-003 | Does a required `--pr` keep `:2905` and `:3134` (`entry ... --match differs`, no `--pr`, expecting `merge_differs`)? | V1 and V2 require `--pr` at parse, which exits 2 before the differs check | V3 requires it only after the differs check | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | Variant 1 | Explicit rule for the pre-read: a failed read or non-object keeps the step's lookup token, and setting `ISSUE_N=$OPT_ISSUE` before the refusal | Medium |
| U-002 | Variant 2 | The `ev_fail` removes `EV_DIR` only when non-empty, so reordering is safe; extra doc anchors (:180, :359, SKILL.md:89); the whole-directory copy command for the plugin twin | Medium |
| U-003 | Variant 3 | Source-scan constraints: one `PRJ=$(gh pr view ...` line only, no `gh `, `orca`, `git ` inside the `cmd_audit` body (:4129-4136), audit token set pinned (:4106-4109) | High |
| U-004 | Variant 3 | The `--dispatch` task case reaches the gate because it skips `not_reached`; matrix includes `task --dispatch` and `entry --issue-open` | High |

## Shared Assumptions

| # | Assumption | Source Agreement | Classification | Impact | Status |
|---|------------|------------------|----------------|--------|--------|
| A-001 | `(.mergedAt // "") != ""` is true exactly when the PR merged (null for open or closed-unmerged; non-empty for merged) | All three use the same predicate | UNSTATED as a proven fact (behaviour-definitions.md row 1 gives the nullable type, no run) | A false negative would refuse a real merged PR | Promoted |
| A-002 | Adding a `gh pr view` call to entry (which today makes no gh call) and task is acceptable, and `entry --issue-open` should no longer return success on an open PR | All three | UNSTATED | Changes the entry and task call contract; entry becomes network-dependent | Promoted |
| A-003 | A required `entry --pr` can be absorbed by updating the existing entry callers and tests | All three | STATED (V3 lists the callers) | Test churn | Not promoted |

## Summary
- Total structural differences: 2
- Total content differences: 6
- Total contradictions: 3
- Total unique contributions: 4
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-002, C-003, C-004, X-001, X-002, X-003, U-003, U-004
