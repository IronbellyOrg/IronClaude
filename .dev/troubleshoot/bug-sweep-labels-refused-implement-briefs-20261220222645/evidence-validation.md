# Evidence Validation Report

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/REPORT.md.draft
**Timestamp**: 2026-12-20T22:36:52Z
**Source**: evidence-validator agent, persisted by the parent on receipt (validation: agent, not inline-fallback)
**Total citations**: 8 numbered Evidence items (14 distinct file:line locations counting sub-claims in Diagnosis and Proposed Fix)
**Verified**: all
**Dropped**: 0
**Passed through (command, no reexec)**: 1
**Suggested report status**: partial (the validator's only reason: A5 skipped for an absent input; see the parent disposition below)

## Verified citations

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line | src/superclaude/cli/sweep/classify.py:190 | verified: `return tuple(c for c in _stop_codes(contract) if c != _RESUME_CODE)`; `_freeze_codes` is at 189-190 |
| 2 | file:line | classify.py:538 | verified: `if other_codes or implement:` in the blocked branch (536-539); `implement` set at 537 |
| 3 | file:line | classify.py:305 | verified: `codes = _freeze_codes(contract)` inside rule 4 (304-311) |
| 4 | file:line | classify.py:1111 | verified: `and policy_of(b[0]) == POLICY_FROZEN` in the frozen_paths set (1106-1112) |
| 5 | file:line | src/superclaude/core/WORKER-CONTRACT.md:355 | verified word for word; the line also states failed or (panel FAIL) blocked, and that E-NO-RULING and E-NO-TASKS stay frozen |
| 6 | file:line | WORKER-CONTRACT.md:362 | verified word for word |
| 8 | file:line | tests/sweep/test_classify.py:455 | verified exactly |
| 9-18 | in-text locations | classify.py:304-311, 534-539, 709-742, 1105-1113, :105; report.py:652; tests :444, :453-455, :2207; docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:929-931 | all verified |

## Dropped citations

None.

## Passed-through citations (command, allow_command_reexec=false)

| # | Command | Note |
|---|---------|------|
| 7 | `uv run pytest .../artifacts/probe_policy.py -q -s` | Not re-executed by policy. The three quoted output lines match artifacts/probe_before.txt lines 1, 5 and 11 word for word. The draft's command omits `-p no:cacheprovider` (cosmetic). |

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | no | - | - | no definite enum-token headline; `frozen` is in captured failing-run output with provenance (probe_before.txt:1,5,6; probe_before_ref.txt:2,10,12); calibrated 0.92 |
| A2 | skipped | - | - | input absent: diff_path (no instrumentation or fix diff written) |
| A3 | no | - | - | Date 2026-12-20T22:36:04Z is earlier than the draft mtime 22:36:47Z and not T00:00:00Z |
| A4 | no | - | - | Closure verdict `not_applicable` is in the allowed set |
| A5 | skipped | - | validator recorded partial for the skipped input | input absent: candidate-fixes.md (a Tier 2 artifact); the calibration's evidence class is runtime_repro, so the static-class clause cannot fire |
| A6 | no | - | - | no Reference-context literal form exists in the tasklist |
| A7 | no | - | - | RUN-SITE is concrete (execution-locus.md:4); producers.md has 3 rows matching source (P1 :308, P2 :535, P3 :539) |
| A8 | no | - | - | OBSERVE-VIA is same-shell; no CI arm |
| A9 | no | - | - | no literal Reference-context value to compare |
| A10 | no | - | - | capability-verdict n/a; Emitter search shows usable-capture-routes: 2 |

## Notes

- A5 is the only item behind the suggested `partial`. The input is absent, not violated.
- A Grep of src for `POLICY_FROZEN|frozen plan` also finds classify.py:605 `return "no", "frozen plan"`: the removal-advice reason, a consumer of the frozen-worktree set, not a producer of the label. The draft does not cite it.
- One claim is deduced, not observed: a blocked panel-FAIL record "stays frozen even after (1) is fixed". The draft lists it under Grounding Gaps. It is not a headline enum token, so A1 does not fire.
- Upstream citations: zero line mismatches, no context mismatches.

## Parent disposition (step 3.25)

- Citations: none dropped; nothing removed from the draft.
- A5: not fired. Its trigger reads `candidate-fixes.md`, which only Tier 2 Wave 3 writes, so a Tier 1 run has no such input by design; the second clause (evidence class static or none) is false because the card's evidence class is `runtime_repro`. A skipped, not-applicable rule is not a violation and contributes no `partial`. Recorded in the report's Grounding Gaps.
- A2: skipped, no diff exists; no contribution.
- Status merge: success (no failed, blocked or partial contribution).
