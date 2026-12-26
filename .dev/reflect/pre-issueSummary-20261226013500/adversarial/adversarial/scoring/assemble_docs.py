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
| S-001 | L1 | equal | 95% | Both advocates in both rounds: presentation only. |
| S-002 | L1 | Variant 1 | 95% | Both advocates: Variant 1 states what was not checked. |
| S-003 | L2 | Variant 1 | 95% | Six findings true on disk against one; conceded by Variant 2's advocate (round 2, point 2). |
| C-001 | L2 | Variant 2 | 88% | Variant 1's advocate conceded its blocker to medium (round 2, point 1) and moved to Variant 2's blocker; Variant 2's advocate holds it on the ground "a rule is lost", with medium named as the fallback. |
| C-002 | L1 | Variant 1 | 97% | Variant 1's mismatch is a label; Variant 2's flips the grade; conceded by Variant 2's advocate (round 2, point 1). |
| C-003 | L2 | Variant 1 | 95% | Measured values (498 words, 19 bytes) against an unsupported "relevant existing tests"; conceded (round 2, point 2). |
| X-001 | L2 | Variant 2 | 88% | Each card missed the other's main finding; Variant 1's blocker fell to medium and the item it missed is the blocker. |
| A-001 | L3 | Variant 2 | 85% | Plan line 29 omits the two clauses, so reading the Constraints does not deliver them (checked by both advocates). The fault-finder adds that nothing verifies delivery even after the correction (INV-007). |

### Unique contributions (merge decisions, outside the convergence count)

| Point | Decision | Agreed grade | Evidence Summary |
|-------|----------|--------------|------------------|
| U-001 | keep | medium | True mechanism (`tests/skills/test_worker_contract.py` 3282-3285, 3339-3346), but conditional on the implementer's wording; fails loudly in Task 7. Regraded from blocking by concession of Variant 1's advocate. |
| U-002 | keep | medium | `release.sh` 553-561 and 648-649 open pull requests from the staging or release branch; a false warning, the run continues. |
| U-003 | keep | minor | Wording tension with guide line 417; the paragraph's own words limit the ban to a pushed branch. |
| U-004 | keep | minor | Wrong line range (316 for 321) on a true statement. |
| U-005 | keep | minor | Placement of the sentence not stated. |
| U-006 | keep | minor | File outside the issue's list. |
| U-007 | keep | blocking | `decisions.md` 17 and 18 bind the plan (`source.md` 105); plan line 29 carries both decisions and drops both pull request clauses; no task, check or submit step restores them. Ground: a rule is lost. |
| U-008 | keep as context | not a finding | Confirms the earlier blocking findings are fixed. |
| U-009 | drop | none | About the review brief, not the plan; conceded by Variant 2's advocate (round 2, point 4). |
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

See `invariant-probe.md` (table) and `debate/invariant-probe-raw.md` (full evidence). 10 findings: 5 UNADDRESSED at MEDIUM (warnings, not blocking), 2 UNADDRESSED at LOW, 3 ADDRESSED at LOW, 0 HIGH.

Round 3 skipped: depth=standard.

{MATRIX}
## Convergence Assessment
- Points resolved: 8 of 8 (S 3, C 3, X 1, A 1)
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 3 points (S-001, S-002, C-002), L2 4 points (S-003, C-001, C-003, X-001), L3 1 point (A-001); all levels covered, no forced round
- Invariant gate: 0 HIGH-severity UNADDRESSED items; 5 MEDIUM warnings (INV-001, INV-002, INV-003, INV-005, INV-007)
- Status: CONVERGED
- Unresolved points: none
- Open note for the reader: both advocates named medium as the fallback grade of U-007 if "a rule is lost" is read as "the rule exists nowhere"; both rejected that reading, because nothing directs anyone to the decisions file.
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
| requirement_coverage | 0.30 | {len(d1['requirements_matched'])} of {d1['requirements_total']} source requirement ids matched by id or by three consecutive words | {len(d2['requirements_matched'])} of {d2['requirements_total']} matched |
| internal_consistency | 0.25 | {d1['contradictions']} contradictions in {d1['claims']} claims | {d2['contradictions']} contradictions in {d2['claims']} claim |
| specificity_ratio | 0.15 | {d1['concrete']} concrete items, {d1['vague']} vague | {d2['concrete']} concrete items, {d2['vague']} vague |
| dependency_completeness | 0.15 | no internal references (counts as complete) | no internal references (counts as complete) |
| section_coverage | 0.15 | 1 top-level section of the maximum 4 | 4 top-level sections, the maximum |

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

**Margin**: the two combined scores in the block differ by more than the 5% threshold.
**Tiebreaker applied**: No.

## Selection Rationale

Variant 1 is the base. It holds six of the seven defects that survived the debate, each confirmed on disk by both advocates, and it reports measured values and what it did not check. Variant 2 holds the one finding that stays blocking after the debate, but it is a single finding with a self-contradicting grade and a wrong-role citation, so it is the weaker base and its finding is merged in.

### Strengths to Preserve from Base
1. All six findings with their citations.
2. The measured confirmations (498 words, 19 bytes of 61) and the list of what was not checked.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2, its finding 1 (the two pull request statements): added as a new finding at grade blocking, ground "a rule is lost".
2. From Variant 2, its adherence statement: the eight numbered requirements and eleven inferred rows are addressed in substance.
3. From the debate: the regrade of the base's finding 1 from blocking to medium.
4. From the invariant probe: the conditions INV-001, INV-002, INV-003, INV-005, INV-006, INV-007 and INV-009 on the corrections.
"""
(adv / "base-selection.md").write_text(base)
print("written")
