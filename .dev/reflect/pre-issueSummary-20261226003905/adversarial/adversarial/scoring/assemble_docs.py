"""Assemble debate-transcript.md and base-selection.md from the files already on disk.

Usage: assemble_docs.py <adversarial-dir>
Advocate statements and the validated scoring block are copied, never retyped.
"""
import json
import sys
from pathlib import Path

adv = Path(sys.argv[1])
deb, sc = adv / "debate", adv / "scoring"


def demote(text):
    # Advocate files start at H2; nest them one level under the round heading.
    return "\n".join("#" + line if line.startswith("#") else line for line in text.splitlines())


MATRIX = """## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | equal | 90% | Both advocates: presentation only, no effect on truth. |
| S-002 | L1 | Variant 2 | 92% | Both advocates: a correction attached to every finding helps the reviser. |
| S-003 | L2 | Variant 1 | 95% | Three locks need three separate fixes; Variant 2's advocate withdrew "could be one" in round 2. |
| C-001 | L3 | Variant 1 | 95% | Same defect; Variant 1 names both unfixed files. Variant 2's citations and "Tasks 3 to 9" are added. |
| C-002 | L3 | Variant 2 | 92% | Same defect; Variant 2 cites the guide line in its block. Variant 1's advocate conceded the missing citation. |
| C-003 | L2 | Variant 1 | 95% | Five blockers stand on disk; Variant 2's advocate moved from "four or five" to five. |
| X-001 | L2 | Variant 1 | 97% | All three locks confirmed on disk by both advocates; Variant 2's advocate conceded in full. |
| A-001 | L3 | equal (QUALIFY by both) | 85% | Neither card checked the 500-word limit; the fault-finder measured the range as 0 to 6 words over (INV-001). |

### Unique contributions (merge decisions, outside the convergence count)

| Point | Decision | Agreed grade | Evidence Summary |
|-------|----------|--------------|------------------|
| U-001 | keep | blocking | Plan line 161 cannot pass against the whole-file checksum. |
| U-002 | keep | blocking | Locked section needs an owner approval the plan lacks; category relabelled from unpassable check to a lost rule (conceded by Variant 1's advocate). |
| U-003 | keep | blocking | 61 bytes of room, line 128 alone adds about 70; number corrected from "73 at most"; own remedy. |
| U-004 | keep | minor | Examples contradict the new warning; nothing fails. |
| U-005 | keep | minor | Real edge case with small reach. |
| U-006 | keep | note | Outside the issue's file list. |
| U-007 | keep | medium | Real gap of substance resting on an estimate row, not a requirement; CI runs lint and formatting, the whole-diff review stays uncarried. Variant 1's advocate moved from minor to medium in round 2. |
| U-008 | keep | note | Coverage statement, not rechecked. |
| U-009 | keep | note | Corrections are carried into the merged findings. |
"""

transcript = f"""# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe)
- Convergence achieved: 100%
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2
- Advocates: session model, personas analyzer (Variant 1) and qa (Variant 2); Mode A default
- Shared assumption responses: A-001 answered by both advocates (QUALIFY, QUALIFY); no omission
- Agent failures: none

## Round 1: Advocate Statements

{demote((deb / 'round1-variant-1.md').read_text())}

{demote((deb / 'round1-variant-2.md').read_text())}

## Round 2: Rebuttals

{demote((deb / 'round2-variant-1.md').read_text())}

{demote((deb / 'round2-variant-2.md').read_text())}

## Round 2.5: Invariant Probe

See `invariant-probe.md` (table) and `debate/invariant-probe-raw.md` (full evidence). 7 findings: 4 UNADDRESSED at MEDIUM (warnings, not blocking), 3 ADDRESSED at LOW, 0 HIGH.

Round 3 skipped: depth=standard.

{MATRIX}
## Convergence Assessment
- Points resolved: 8 of 8 (S 3, C 3, X 1, A 1)
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 2 points, L2 3 points, L3 3 points; all levels covered, no forced round
- Invariant gate: 0 HIGH-severity UNADDRESSED items; 4 MEDIUM warnings (INV-001 to INV-004)
- Status: CONVERGED
- Unresolved points: none
"""
(adv / "debate-transcript.md").write_text(transcript)

quant = json.loads((sc / "quant.json").read_text())
v1, v2 = quant["variant-1-original"], quant["variant-2-original"]
d1, d2 = v1["detail"], v2["detail"]
block = (sc / "rendered-block.md").read_text().rstrip("\n")
dis = json.loads((sc / "disagreements.json").read_text())
rec = json.loads((sc / "reconciliation.json").read_text())
rows = []
for vid, items in dis.items():
    final = {r["id"]: r["verdict"] for r in rec[vid]}
    for it in items:
        rows.append(
            f"| {it['id']} | {vid} | {it['pass_1']['verdict']} | {it['pass_2']['verdict']} | DISAGREE | {final[it['id']]} |"
        )

base = f"""# Base Selection Report

## Quantitative Scoring (50% weight)

Computed by `scoring/quant.py` from the variant text only; raw output in `scoring/quant.json`.

| Metric | Weight | variant-1-original | variant-2-original |
|--------|--------|--------------------|--------------------|
| requirement_coverage | 0.30 | {d1['requirements_total'] and len(d1['requirements_matched'])} of {d1['requirements_total']} source requirement ids matched by id or by three consecutive words | {len(d2['requirements_matched'])} of {d2['requirements_total']} matched |
| internal_consistency | 0.25 | {d1['contradictions']} contradictions in {d1['claims']} claims | {d2['contradictions']} contradictions in {d2['claims']} claims |
| specificity_ratio | 0.15 | {d1['concrete']} concrete items, {d1['vague']} vague | {d2['concrete']} concrete items, {d2['vague']} vague |
| dependency_completeness | 0.15 | {d1['internal_refs_resolved']} of {d1['internal_refs']} internal references resolve | no internal references (counts as complete) |
| section_coverage | 0.15 | one top-level section, equal to the maximum | one top-level section, equal to the maximum |

The quantitative totals appear once, in the validated block below.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Two independent passes (agent `debate-orchestrator`, alias `sonnet`): pass 1 in input order (`scoring/pass-1.json`), pass 2 in reverse order (`scoring/pass-2.json`). The block below is generated by `validate_scoring.py --render-report` from `scoring-record.json` and is the single authoritative scoring block.

{block}

**Scoring record validation**: `uv run --no-project python -I ~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py scoring-record.json --candidates candidate-inputs.json --report base-selection.md`; its output on exit 0 is saved as `validated-scoring.json`.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
{chr(10).join(rows)}

Disagreements re-evaluated: {len(rows)} of 60 criterion-variant pairs (third judge call, `scoring/reconciliation.json`)
Final verdicts changed: {len(rows)} (each re-evaluation overrides one of the two passes)

## Margin and Tiebreaker

**Margin**: the two combined scores in the block differ by less than the 5% threshold, so the tiebreaker applies.
**Tiebreaker applied**: Yes, level 1 (debate performance). In the scoring matrix of `debate-transcript.md` Variant 1 wins four diff points (S-003, C-001, C-003, X-001), Variant 2 wins two (S-002, C-002), and two are equal (S-001, A-001). Variant 1 is selected. Levels 2 and 3 were not needed.

## Selection Rationale

Variant 1 holds every defect that survived the debate except one (Variant 2's finding F3). Its three unique blocking findings (U-001, U-002, U-003) were confirmed on disk by both advocates and by the fault-finder, and Variant 2's advocate conceded that its own card missed them (X-001). Variant 2 scores higher on the rubric because it attaches a correction and fuller citations to each finding, but it carries only two of the five blocking defects, so it is the weaker base.

### Strengths to Preserve from Base
1. All seven findings and their grades (five blocking, two minor).
2. The note on `docs/user-guide/commands.md:1665` (outside the issue's file list).
3. The explicit list of what was checked.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2, finding 1 (lines 13 and 25): the citations of plan lines 195-198 and `start-worker.md:1-8`, and the correction "Tasks 3 to 9".
2. From Variant 2, finding 2 (lines 15 and 26): the block citation of `src/superclaude/core/HOW-WE-WORK.md:415` and the correction to keep the conditions.
3. From Variant 2, finding 3 (lines 17 and 27): added as a new finding at grade medium.
4. From Variant 2, line 19: the coverage statement (all eight numbered requirements map to tasks).
5. From the debate and the invariant probe: the corrected byte figure (61), the relabelled category of the two `CLAUDE.md` findings, and the conditions INV-001 to INV-004 on the corrections.
"""
(adv / "base-selection.md").write_text(base)
print("written")
