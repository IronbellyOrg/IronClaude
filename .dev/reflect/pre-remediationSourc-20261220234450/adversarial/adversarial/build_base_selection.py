"""Assemble base-selection.md: readable quantitative sections + the generated validated block (verbatim) + selection text."""
import json
import pathlib

ADV = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/reflect/pre-remediationSourc-20261220234450/adversarial/adversarial")
q = json.loads((ADV / "quant-metrics.json").read_text())
block = (ADV / "scoring-block.md").read_text().rstrip("\n")
rec = json.loads((ADV / "scoring-record.json").read_text())
v = {x["id"]: x for x in rec["variants"]}
v1, v2 = q["variant-1"], q["variant-2"]


def row(name, w, k):
    return f"| {name} | {w} | {v1[k]} | {v2[k]} |"


text = f"""# Base Selection

## Quantitative Scoring (50% weight)

Computed by `quant_metrics.py` in this folder (deterministic; heuristics are written in its header). Source requirements for RC are the eight acceptance bullets of source.md lines 26-33.

| Metric | Weight | Variant 1 | Variant 2 |
|--------|--------|-----------|-----------|
{row('Requirement coverage (RC)', 0.30, 'RC')}
{row('Internal consistency (IC)', 0.25, 'IC')}
{row('Specificity ratio (SR)', 0.15, 'SR')}
{row('Dependency completeness (DC)', 0.15, 'DC')}
{row('Section coverage (SC)', 0.15, 'SC')}
| **quant_score** | | **{v1['quant_score']}** | **{v2['quant_score']}** |

Computation notes: RC matched source.md bullet lines {v1['matched_bullet_lines']} for variant 1 and {v2['matched_bullet_lines']} for variant 2 (a card matches a bullet by citing a covering line range or by repeating 3 consecutive words). IC uses the intra-variant contradictions listed in diff-analysis.md (variant 1: 0 of {v1['claims']} findings; variant 2: 1 of {v2['claims']}, X-002). SR counted {v1['concrete']} concrete and {v1['vague']} vague sentences for variant 1, {v2['concrete']} and {v2['vague']} for variant 2. DC resolved {v1['refs']} of {v1['refs']} and {v2['refs']} of {v2['refs']} finding references.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

{block}

## Position-Bias Mitigation

Two independent evaluators scored both variants on the same 30 stable criterion ids: pass 1 in input order (variant 1, then variant 2), pass 2 in reverse order, files `scoring-pass-1.json` and `scoring-pass-2.json`.

| Variant | Pass 1 MET | Pass 2 MET | Disagreements | Verdicts changed by re-evaluation |
|---------|------------|------------|---------------|-----------------------------------|
| variant-1 | 22 | 22 | none | 0 |
| variant-2 | 16 | 18 | CORR-2, CORR-4 | 2 (pass 2's MET changed to NOT MET) |

Both disagreements were re-evaluated with the explicit comparison prompt and are recorded in `scoring-record.json` under `reconciliation`: CORR-2 NOT MET (no technical approach in the card; the quoted sentence states a consequence), CORR-4 NOT MET (findings graded blocking while the card's own Deviations table rates them MEDIUM; header model differs from the self-report). The validated block above holds the final verdicts.

## Combined Scoring

| Variant | quant (x0.50) | qual (x0.50) | Final score |
|---------|---------------|--------------|-------------|
| variant-1 | {v1['quant_score']} x 0.50 = {round(v1['quant_score']*0.5, 4)} | {v['variant-1']['total_met']}/30 x 0.50 = {round(v['variant-1']['qual_score']*0.5, 4)} | {round(v['variant-1']['variant_score'], 4)} |
| variant-2 | {v2['quant_score']} x 0.50 = {round(v2['quant_score']*0.5, 4)} | {v['variant-2']['total_met']}/30 x 0.50 = {round(v['variant-2']['qual_score']*0.5, 4)} | {round(v['variant-2']['variant_score'], 4)} |

Margin: {round(v['variant-1']['variant_score'] - v['variant-2']['variant_score'], 4)} (17.9 percent), above the 5 percent tiebreaker band. Tiebreaker applied: No. For the record, variant 1 also won more debate points (Round 1 and Round 2 advocates of both variants judged C-001, C-002, C-003, C-004 and C-005 in favour of variant 1's position or repair).

## Selected Base: Variant 1 (reviewer 1 card, analyzer persona, claude-sonnet-5-5 pin)

**Selection rationale.** Highest eligible combined score ({round(v['variant-1']['variant_score'], 4)} against {round(v['variant-2']['variant_score'], 4)}). Its findings rest on files it read: the line anchors of the plan were checked against fsm.py, conflicts.py, SKILL.md, conflict-mechanical.md and five test files, and two findings that only it reports (the fence first-word test and the fake gh output) were verified by both advocates against test_conflict_sync_protocol.py:724-746 and test_set_draft_state.py:41-46. Variant 2 read only the plan and spec, ran nothing, grades its own findings blocking in the findings block and MEDIUM in its table, and its self-report names a different model than its pin.

**Strengths to preserve (from the base).** The scope finding names both unlisted test files and states a repair; the fence first-word finding names the test, the allowed set and the repair (`git ls-remote ...`); the REQ-id traceability and fake gh points; the repository anchors list.

**Strengths to incorporate (from variant 2 and the debate; feeds Step 4).**
1. Variant 2 F3 (C-006): the coverage matrix has no row for source.md:48-50 and source.md:57; the plan carries both (plan lines 23 and 114-116). Add as a Note.
2. The debate outcome on grading (both advocates, confirmed in Round 2): the lint and type gap (source.md:33) is a real finding that is Medium, not blocking, because the implement protocol and the `--submit` tail run lint as a check but no plan task names it; Variant 1's F3 (REQ ids) and F4 (lint) and F5 are Medium or Note by consequence.
3. The scope contradiction repair chosen in Round 2: move the Task 4 pins into `test_pr_open_check.py` and `test_static_grep.py` (both listed at source.md:20 and :22), and move the Task 2 HALT_REASONS membership test into `tests/pr_submit/test_pre_pr_checks.py` (listed at source.md:19); widening the Files list needs the owner.
4. Variant 2's explicit per-finding grade reasoning (Missing / Decision) as the form of each merged finding.
"""
(ADV / "base-selection.md").write_text(text)
print(len(text.splitlines()), "lines")
