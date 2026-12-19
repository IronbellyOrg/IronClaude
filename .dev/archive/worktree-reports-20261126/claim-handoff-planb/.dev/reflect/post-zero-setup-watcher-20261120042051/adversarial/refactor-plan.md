# Refactor Plan (merge of variant-3 base with variant-1 and variant-2 strengths)

## Overview
Base: variant 3. Incorporate 7 changes, reject 3. Overall risk: Low (document merge only).

## Planned Changes
1. V3 Deviation 1 (runbook stale) stays blocking; add V1/V2/V3 agreement (90 percent) and the evidence list (setup.md:77, :94, :176, :182, :574, :721; issue-watcher.md:138; cycle.py:251-254).
2. NEW blocking item from the debate and a run: the host config /home/coder/.config/superclaude/issue-watch.json has `labels.approval: issue-watch:approved`; `check-config` exits 2 `config_invalid`. Source: V3 U-003, confirmed by advocate 3 and by a read-only run of check-config. Contradicts the statement of plan Task 16 that the hand-written config stays valid (plan line 255 context). Classification: Regression (blocking).
3. V2 D2 / U-001 (signal-killed child) becomes a Regression (Medium-High, L3): violates the plan constraint that a killed or timed-out child consumes the launch allowance unless the store proves nothing was pending. Confirmed by all three advocates (runner.py:122-129, dispatch.py:318 and :447-450).
4. V2 D1 + V3 Deviation 2 + X-007 merge into one Medium drift: the 270 s cap only stops starting children; setup and pre-checks are not bounded by it and each child gets a full 255 s; the design doc rewrote the rule to "stops starting children" without a recorded owner decision. Owner question, not a defect fix.
5. V2 D3 / U-002 (fractional-second since) kept as Medium (narrow: needs a pending entry written in the first second of the sweep).
6. V2 D4 / X-004 downgraded from Regression to Note: the Spec judgment is made by the claim worker (an agent), so only rendering and instruction text can be tested in code.
7. Notes kept: V1 X-003, X-005, X-006; V3 stale "Four blocks" header, unrelated untracked files in the diff, reuse misses, advisory gaps U-004 and U-005.

## Changes NOT Being Made
- V1 "No regressions found": rejected (T23, T26 and the host config were wrong or unchecked).
- V2 "FAIL, four regressions, three HIGH": severity rejected for D1 and D3 (debate: D1 is an owner-decision drift, D3 is narrow); D2 kept as a finding.
- V1/V3 grade "met [INFERRED]" rows: kept as unverified, not met (shared assumption A-003 rejected by 2 of 3 advocates).

## Risk Summary
Low: this is a report merge; no repository file changes.

## Review Status
Auto-approved (non-interactive).
