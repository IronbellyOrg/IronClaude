# Refactoring Plan

## Overview
- Base: Variant 3 (variant-3-original.md)
- Incorporated variants: Variant 1 (2 changes), Variant 2 (2 changes)
- Changes from the debate and advocate concessions on the base itself: 6
- Total planned changes: 10
- Overall risk: Low (all additive text; no change to the base's placements)

## Planned Changes

### Change #1: set `ISSUE_N=$OPT_ISSUE` before the `issue_out escalated why=not_merged` refusal in `load_pr`
- Source: Variant 1, "Proposed change" (issue and audit bullet); confirmed by the Variant 3 advocate's concession
- Target: base section "Proposed change", placement 1
- Integration: insert
- Rationale: `issue_out` appends `n=` only when `ISSUE_N` is non-empty (settle.sh:223); without it the refusal line omits the issue number. Debate point U-001; V3 advocate conceded.
- Risk: Low

### Change #2: name the failure tokens for a failed or unreadable PR read in entry and task
- Source: Variant 2, "Proposed change" (task and entry bullets)
- Target: base placements 3 and 4
- Integration: append (entry: `entry_command_failed`; task: `task_lookup_failed`; issue and audit: `issue_lookup_failed`; evidence: `EVIDENCE fail why=gh_failed` via `ev_fail`)
- Rationale: C-005; V2 is the only variant naming them; the closed sets already hold these tokens.
- Risk: Low

### Change #3: state the closed token and its fixed sentence in the base text
- Source: Variant 1 and the shared design (the base only says "same token and sentence as the other proposals")
- Target: base "Proposed change", new lead paragraph
- Integration: insert: token `not_merged`; sentence "The pull request has not merged, so nothing was checked and nothing was changed. Run closeout again after it merges."; rows to add in `refs/settle.md` (:25, :28, :32, :36, new `| any | not_merged | ... |` row after :61)
- Rationale: C1 and L1; the base must stand alone.
- Risk: Low

### Change #4: widen the documentation and caller list
- Source: Variant 2, "Proposed change" (anchor list) and its whole-directory plugin copy
- Target: base "Proposed change", file list
- Integration: append: `docs/designs/sc-closeout.md` :180, :187, :235, :285, :359, :412; `SKILL.md` :63-67 and :89; `refs/result.md:27`; `templates/result.md:12`; `AUDIT_WHY_TOKENS` (`tests/skills/test_closeout_protocol.py:4026-4034`); plugin twin by copying the whole skill directory from src (no Makefile target writes `plugins/`; five files already differ)
- Rationale: C-006 (V2 won unanimously)
- Risk: Low

### Change #5: add `tests/skills/test_closeout_protocol.py:2894` and widen the caller count
- Source: Variant 3 advocate's concession (self-found gap in the base)
- Target: base "Risks"
- Integration: append: entry calls with no `--pr` that need updating or a PR in their world include `:2886`, `:2894` (expects `surface_absent`, exit 1, becomes a usage failure, exit 2), `:2901`, `:3099`, `:3118`, `:3173`, `:3628`, `:3784`; count to be done when implemented ("at least ten")
- Rationale: the base's "about ten" undercounts.
- Risk: Low

### Change #6: add risk mitigations and the missing risks
- Source: advocate concessions across all three variants (R1, R2)
- Target: base "Risks"
- Integration: replace with a four-item list, each with a mitigation: (a) a merged PR whose answer has an empty `mergedAt` is refused: mitigation one live read-only `gh pr view <a merged PR> --json mergedAt` check on the origin repo during validation (A-001; pending permission); (b) entry and task become gh-dependent: mitigation keep the `--match differs` path network-free and document the contract change (A-002); (c) evidence still makes the issue read before refusing: mitigation read-only, accepted; (d) fixture churn: mitigation add a PR to each fixture world or pass `--pr`
- Rationale: R1 and R2 were NOT MET for all variants.
- Risk: Low

### Change #7: add an out-of-scope statement
- Source: C5 (NOT MET for all variants)
- Target: base, new short section
- Integration: insert: `branch-landed.sh` unchanged; no change to watcher, coordinator or Orca implementations; `check` stays an offline validator with no PR argument; no gating on the PR `state` field (the single predicate is `mergedAt`)
- Risk: Low

### Change #8: define the terms used
- Source: L4 (NOT MET for all variants)
- Target: base, new "Terms" lines
- Integration: insert one-line definitions of `PRJ` (the JSON of the PR read in `load_pr`), `tpr` (evidence's PR read at :956), `ev_fail` (evidence's failure exit, removes the evidence directory), `not_reached` (task's early exit when no `--dispatch` and no `--issue-done`)
- Risk: Low

### Change #9: make the test plan self-contained
- Source: V3 text ("same ... as the other proposals"), V2 text ("Same matrix as the other proposals")
- Target: base "Test plan" and "Proposed change"
- Integration: replace references to other proposals with the full matrix: the five steps plus `task --dispatch` and `entry --issue-open` times OPEN and CLOSED target PR asserting `escalated why=not_merged`, exit 1, only the PR read among gh calls, no orca call, no report-entry call, no marker note, no evidence directory; unreadable-PR cases keep each lookup token; `--match differs` on an open PR still prints `merge_differs` with zero gh calls; `entry` without `--pr` exits 2; `check` accepts `why=not_merged`; merged-path tests unchanged; plugin parity
- Risk: Low

### Change #10: record the open assumptions
- Source: unanimous QUALIFY on A-001 to A-003
- Target: base, new "Assumptions" section
- Integration: insert A-001 (the predicate matches real gh; one live check pending), A-002 (entry and task gain a gh read; `--issue-open` no longer succeeds on an unmerged PR), A-003 (a required `entry --pr` is absorbable because the differs check runs first)
- Risk: Low

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach is superior (debate evidence) |
|---|---|---|
| S-002 | V1 shared `require_merged` function | Four printers differ; a top-level function is invisible to the source scan at `tests/skills/test_closeout_protocol.py:4097-4109`; V1 advocate conceded (55%) |
| C-002 | V1 extra read before `mktemp`; V2 move the PR read above `mktemp` | Both change the first two pinned calls (`:2548-2607`); all three advocates verified (88-92%) |
| C-003 | V1, V2 task gate before `not_reached` | Breaks `:3013-3019`; verified (85-92%) |
| C-004 | V1, V2 `entry --pr` required at parse | Exits 2 before the `--match differs` check; breaks `:2905` and `:3134`; verified (85-90%) |
| A-001 option | add `state == MERGED` to the predicate | Two conditions double the fixture surface; the single `mergedAt` predicate is what all three variants share; recorded as an optional later hardening |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| #1-#10 | Low | text only in the merged proposal; the executable change happens later, in the plan | revert the merged proposal file |

## Review Status
- Approval: auto-approved (non-interactive)
- Timestamp: 2026-12-01T22:26:56Z
