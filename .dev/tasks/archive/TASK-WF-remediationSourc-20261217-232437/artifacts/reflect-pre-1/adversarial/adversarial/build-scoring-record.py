"""Build scoring-record.json (schema adversarial-scoring/1) from the orchestrator's evaluation table.

The table below IS the evaluation: it holds every verdict and its evidence for pass 1 (input order
V1, V2, V3), the pass 2 differences (reverse order V3, V2, V1) and the reconciliation of each
disagreement. The script only expands the table into the validator's record format and computes
the arithmetic. Output goes next to this file. Read-only on everything else.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
IDS = [
    "COMP-1", "COMP-2", "COMP-3", "COMP-4", "COMP-5",
    "CORR-1", "CORR-2", "CORR-3", "CORR-4", "CORR-5",
    "STR-1", "STR-2", "STR-3", "STR-4", "STR-5",
    "CLR-1", "CLR-2", "CLR-3", "CLR-4", "CLR-5",
    "RISK-1", "RISK-2", "RISK-3", "RISK-4", "RISK-5",
    "INV-1", "INV-2", "INV-3", "INV-4", "INV-5",
]
DIMS = {
    "COMP": "Completeness", "CORR": "Correctness", "STR": "Structure",
    "CLR": "Clarity", "RISK": "Risk Coverage", "INV": "Invariant & Edge Case Coverage",
}
M, N = "MET", "NOT MET"

# (verdict, evidence) per criterion; "v1:" etc. cite the card file variant-N-original.md.
V1 = {
    "COMP-1": (M, "v1:6-34 producer pin A1; v1:73-80 Part A premise and seeding; v1:77 unread negatives; v1:81 detect interaction. Covers the spec acceptance areas 24-30."),
    "COMP-2": (M, "v1:76-78 failure scenarios: the exit-note exemption cannot hide an unreadable transcript; an unscanned contract source forces could not determine."),
    "COMP-3": (M, "v1:88 'Existing test helpers named in the plan exist ... All eight test files named in Task 6's acceptance exist'."),
    "COMP-4": (M, "v1:6-71 each finding states grade, blocking_reason, consequence_if_corrected and suggested_fix."),
    "COMP-5": (M, "v1:4 'It is outside the Tasks 4 and 6 lens'; v1:93-95 'Not covered: exact line numbers in test_classify.py, and whether the positive replay prints as the plan expects'."),
    "CORR-1": (M, "round-2-advocate-1.md:43 and round-1-advocate-3.md:34 found no outright false claim; the A1 mechanism was confirmed by probe-lifecycle.py output (settled, settled, settled, unknown, running)."),
    "CORR-2": (M, "v1:29-34 A1 suggested_fix to_json(run(sweep_input(..., orca_rows=[orca(outcome='succeeded')]), ctx), ctx, '') was run in probe-lifecycle.py and printed settled for succeeded, partial and failed."),
    "CORR-3": (M, "v1:7-71 lifecycle, to_json, dimensions, Row and unread are used with one meaning throughout."),
    "CORR-4": (N, "v1:4 and v1:32-34 grade A1 Blocking yet say it 'can be argued down' and to 'downgrade this to Medium' (diff point X-003, conceded in round-1-advocate-1.md:30)."),
    "CORR-5": (M, "v1:15-22, v1:42, v1:55 and v1:67 each finding has an evidence field with file and line."),
    "STR-1": (M, "v1:1-96 verdict, findings, verified_ok, checked, self_confidence in the card order."),
    "STR-2": (M, "v1:6-71 four findings at the same depth with the same keys."),
    "STR-3": (M, "v1:5 findings, v1:72 verified_ok and v1:89 checked are separate keys."),
    "STR-4": (M, "v1:4 '(see A1)' cross-reference; findings carry ids A1 to A4."),
    "STR-5": (M, "v1:1-96 follows the reviewer-card schema (reviewer, persona, verdict, findings, verified_ok, checked, self_confidence)."),
    "CLR-1": (N, "v1:4 'can be argued down' and v1:32-34 'If the orchestrator accepts the explicit fallback as a recorded deviation, downgrade this to Medium' give A1 two grades."),
    "CLR-2": (M, "v1:29-34 A1 fix names the exact call and assertion."),
    "CLR-3": (M, "v1:9-14, v1:38-45, v1:50-56, v1:61-67 each finding opens with one claim."),
    "CLR-4": (N, "No evidence found: searched v1:1-96; to_json, lifecycle, gone_only, UNREAD_NOTES and Part B are used without definition."),
    "CLR-5": (M, "v1:29, v1:46, v1:57, v1:69 each finding ends with a suggested_fix."),
    "RISK-1": (M, "v1:5-71 four findings each with a grade (impact); v1:96 self_confidence 'about 0.9 on no Blocking defect in Tasks 4 and 6; about 0.55 on the grade of A1'."),
    "RISK-2": (M, "v1:29-34, v1:46, v1:57, v1:69-71 a suggested_fix per finding."),
    "RISK-3": (M, "v1:78 an unscanned contract source forces could not determine, which is why a finished row flips class after cleanup; v1:81 unread freezes a candidate while an empty diff pops it."),
    "RISK-4": (M, "v1:76 fenced_evidence is never assigned (dependence on the producer); v1:79 WORKTREE_GONE_REASON at probes.py:2133 and the kept-copy answer."),
    "RISK-5": (M, "v1:29-34 an executable to_json assertion; v1:89-95 'checked' lists what was read and what was not."),
    "INV-1": (M, "v1:80 'Reduced live payload: 23 rows ... (3 of them with duplicated sources, so set equality is needed)' addresses duplicated collection members."),
    "INV-2": (M, "v1:81 a cleaned row pops unread_ticks; new_decision runs before diff_fields; an empty diff pops the candidate."),
    "INV-3": (M, "v1:73-74 lifecycle is added outside the ok clause so an absent or non-string value never makes the payload unusable; the Unusable checks are untouched."),
    "INV-4": (M, "v1:84 HYSTERESIS_S is 240 so scans 300 s apart confirm; v1:87 Task 7 member count 2+5+4+1+1 = 13."),
    "INV-5": (M, "v1:81 Part A and changes.detect interaction; v1:83 the terminal_ask ordering at changes.py:266-271 versus :288."),
}
V2 = {
    "COMP-1": (M, "v2:32 'Reviewed all ten acceptance bullets and all seven tasks'; v2:28-31 verified_ok spans observation, tick, cleaned-row and replay areas."),
    "COMP-2": (M, "v2:28 verified_ok lists invalid lifecycle values, mixed reasons, look-alike sources, cut worker output and source gaps as covered edge cases."),
    "COMP-3": (N, "No evidence found: searched v2:1-33 for task order, dependencies or prerequisites."),
    "COMP-4": (M, "v2:5-26 Q1 to Q3 each carry grade, consequence_if_corrected and suggested_fix."),
    "COMP-5": (M, "v2:32 'No commands or tests were run. Type-error verification remains unconfirmed'."),
    "CORR-1": (M, "round-1-advocate-2.md:21 and diff-analysis C-004: Q2's pointer correction is true (test_observation.py:286-327 builds rows through as_row); Q1 citations hold."),
    "CORR-2": (N, "No evidence found: v2:12 Q1 suggested_fix names no mechanism, so feasibility inside the allowed files is not shown by the card (searched v2:5-26)."),
    "CORR-3": (M, "v2:10, v2:17, v2:24 use 'tasklist' for the plan consistently."),
    "CORR-4": (M, "v2:5-31 no statement of Q1 to Q3 or verified_ok contradicts another."),
    "CORR-5": (M, "v2:10, v2:17, v2:24 each finding cites file and line evidence."),
    "STR-1": (M, "v2:1-33 verdict, findings, verified_ok, checked, self_confidence."),
    "STR-2": (M, "v2:5-26 three findings at one depth."),
    "STR-3": (M, "v2:5, v2:27, v2:32 separate keys."),
    "STR-4": (N, "No evidence found: searched v2:1-33 for cross-references between findings or an index."),
    "STR-5": (M, "v2:1-33 follows the reviewer-card schema."),
    "CLR-1": (M, "v2:5-33 no hedging phrases (grep for vague terms: 0)."),
    "CLR-2": (N, "No evidence found: v2:12 'a mandatory test that builds a settled Orca row' names no helper, call or file."),
    "CLR-3": (M, "v2:9, v2:16, v2:23 one-sentence claims."),
    "CLR-4": (M, "v2:9-16 plain-language phrases ('settled Orca row', 'real JSON producer', 'classifier test') with no undefined identifiers."),
    "CLR-5": (M, "v2:12, v2:19, v2:26 each finding ends with a suggested_fix."),
    "RISK-1": (N, "No evidence found: searched v2:5-26 and v2:33; three findings (one Blocking, two Notes) with no per-risk probability or confidence."),
    "RISK-2": (M, "v2:12, v2:19, v2:26 a suggested_fix per finding."),
    "RISK-3": (N, "No evidence found: v2:11 gives only Q1's consequence; no failure mode or recovery discussed (searched v2:5-33)."),
    "RISK-4": (N, "No evidence found: external tooling or file dependencies are not discussed beyond the one-line v2:32."),
    "RISK-5": (M, "v2:12 Q1 fix is a mandatory test asserting lifecycle equal to settled."),
    "INV-1": (N, "No evidence found: searched v2:27-32 for empty, single-element or maximum collection cases."),
    "INV-2": (M, "v2:30 'The cleaned-row tests distinguish a finished baseline from a working baseline and preserve notification of a new decision'."),
    "INV-3": (N, "No evidence found: searched v2:1-33 for guard-condition gaps or unguarded type assumptions."),
    "INV-4": (N, "No evidence found: searched v2:1-33 for count, off-by-one or range checks."),
    "INV-5": (N, "No evidence found: searched v2:1-33 for interaction effects between combined changes."),
}
V3 = {
    "COMP-1": (M, "v3:41-51 allowed-file scope, task order, Part B scope, keep-incomplete cases and Task 7 count; v3:52 'checked' list names every plan task and the spec."),
    "COMP-2": (M, "v3:19 'a strict verifier fails correct code, or the check has to be waived by judgment'; v3:44 without Part B a finished to could-not-determine flip becomes a class_changed candidate."),
    "COMP-3": (M, "v3:43 'Dependencies are not circular and the order works: 1 -> 2 -> 4, 3 -> 4, 4 -> 5 -> 6 -> 7'."),
    "COMP-4": (M, "v3:5-40 each finding has grade, blocking_reason, consequence_if_corrected and suggested_fix."),
    "COMP-5": (M, "v3:54 'Not checked: whether the sweep test world can actually produce a settled Orca row through to_json without touching a file outside the allowed list'."),
    "CORR-1": (M, "round-2-advocate-3.md:51 and round-2-advocate-1.md:43 found no false citation; probe-lifecycle.py output confirms R1's mechanism (lifecycle settled)."),
    "CORR-2": (M, "v3:19 and v3:26 give concrete rewordings and a rules mapping; v3:12 flags the R1 world-fixture route as [INFERRED]."),
    "CORR-3": (M, "v3:5-51 terms used with one meaning."),
    "CORR-4": (M, "v3:5-54 no finding contradicts another; the closing note v3:54 agrees with R2's grade rationale."),
    "CORR-5": (M, "v3:10, v3:17, v3:24, v3:31, v3:38 every finding cites file and line evidence."),
    "STR-1": (M, "v3:1-54 card order."),
    "STR-2": (M, "v3:5-40 five findings at one depth."),
    "STR-3": (M, "v3:5, v3:41, v3:52 separate keys."),
    "STR-4": (M, "v3:54 closing note refers to R1 and R2; v3:12 cites plan lines and the spec."),
    "STR-5": (M, "v3:1-54 follows the reviewer-card schema."),
    "CLR-1": (M, "v3:12 and v3:54 tag uncertainty as [INFERRED] once, explicitly; grep for vague terms: 0."),
    "CLR-2": (M, "v3:19 quotes the replacement wording; v3:26 names the rules mapping."),
    "CLR-3": (M, "v3:9, v3:16, v3:23, v3:30, v3:37 one-sentence claims."),
    "CLR-4": (N, "No evidence found: searched v3:1-54; Part B, world fixture, gone_only and to_json are used without definition."),
    "CLR-5": (M, "v3:12, v3:19, v3:26, v3:33, v3:40 each finding ends with a suggested_fix."),
    "RISK-1": (N, "No evidence found: five findings with grades and v3:53 self_confidence 0.75, but no per-risk probability."),
    "RISK-2": (M, "v3:12, v3:19, v3:26, v3:33, v3:40 a suggested_fix per finding."),
    "RISK-3": (M, "v3:19 a strict verifier fails correct code or the check is waived; v3:44 detect would turn finished to could-not-determine into a class_changed candidate."),
    "RISK-4": (M, "v3:12 and v3:54 allowed-file dependence; v3:47 probes.WORKTREE_GONE_REASON pinned through test_probes_allowlist.py, which is not edited."),
    "RISK-5": (M, "v3:12 R1 fix asserts dimensions.lifecycle equal to settled; v3:19 R2 gives a runnable rewording of the check."),
    "INV-1": (N, "No evidence found: searched v3:41-51 for empty, single or duplicated collections beyond the fixture's empty worker-list at v3:10."),
    "INV-2": (M, "v3:44 the Part B guard in diff_fields makes detect pop the candidate; the new_decision path runs before diff_fields."),
    "INV-3": (M, "v3:48 existing unread tests keep passing because lifecycle defaults to absent; v3:46 a defaulted cleaned field keeps keyword-built Row helpers valid."),
    "INV-4": (M, "v3:51 'Task 7's thirteen members add up: 2 + 5 + 4 + 1 + 1 = 13'; v3:43 equality pin ordering."),
    "INV-5": (M, "v3:44 Part B versus changes.detect ordering; v3:43 the equality pin fails until Task 4 adds the constant."),
}

# Pass 2 (reverse order V3, V2, V1) differences from pass 1: id -> (verdict, evidence).
P2 = {
    "reviewer-1-card": {
        "CLR-1": (M, "v1:33 the hedge is an explicit stated condition, not vague wording; grep finds one vague hit in v1:4."),
    },
    "reviewer-2-card": {
        "INV-2": (N, "No evidence found beyond a list of plan tests (v2:30); the card does not itself analyse a state interaction."),
    },
    "reviewer-3-card": {
        "CORR-1": (N, "v3:16 R3 'cannot build either case' and v3:39 R5 'no named way' are overstated (conceded in round-2-advocate-3.md:21 and round-1-advocate-3.md:30)."),
        "INV-1": (M, "v3:10 the fixture's worker-list is answered with {'workers': []}, an empty collection."),
    },
}
# Final verdict for each disagreement: (verdict, reconciliation evidence).
FINAL = {
    "reviewer-1-card": {
        "CLR-1": (N, "Comparison of both passes: v1:4 and v1:32-34 state two grades for A1; the V1 advocate conceded 'A finding should state one grade' (round-2-advocate-1.md:8). A stated hedge on a grade is still ambiguous, so NOT MET."),
    },
    "reviewer-2-card": {
        "INV-2": (M, "Comparison of both passes: v2:30 cites a specific interaction (finished versus working baseline with a new decision) tied to cleaned-row tests; the evidence is specific, so MET."),
    },
    "reviewer-3-card": {
        "CORR-1": (M, "Comparison of both passes: the overstated words concern grade and wording of true statements ('as described' for the helper; the replay prints no count). No false citation or fabricated fact was found by any advocate, so MET."),
        "INV-1": (N, "Comparison of both passes: the empty worker-list at v3:10 is incidental fixture evidence for R1's fix, not an analysis of a collection boundary in the plan, so NOT MET."),
    },
}

CANDIDATES = [("reviewer-1-card", V1), ("reviewer-2-card", V2), ("reviewer-3-card", V3)]
# Quantitative layer (orchestrator-computed; see base-selection.md for the working).
QUANT = {
    "reviewer-1-card": dict(RC=8 / 10, IC=1 - 1 / 19, SR=29 / 30, DC=1.0, SC=1.0),
    "reviewer-2-card": dict(RC=9 / 10, IC=1.0, SR=6 / 6, DC=1.0, SC=1.0),
    "reviewer-3-card": dict(RC=7 / 10, IC=1.0, SR=38 / 38, DC=1.0, SC=1.0),
}


def row(cid, name, tag, verdict, evidence):
    state = "met" if verdict == M else "not met"
    return {
        "id": cid,
        "claim": f"{cid} (applied to the card as a review artifact) is {state} in {name}",
        "evidence": evidence,
        "verdict": verdict,
    }


variants = []
for name, table in CANDIDATES:
    pass1 = [row(c, name, "p1", *table[c]) for c in IDS]
    p2_over = P2.get(name, {})
    pass2 = [row(c, name, "p2", *(p2_over.get(c, table[c]))) for c in IDS]
    recon = []
    for c in IDS:
        a, b = pass1[IDS.index(c)], pass2[IDS.index(c)]
        if a["verdict"] != b["verdict"]:
            v, ev = FINAL[name][c]
            recon.append(
                {
                    "id": c,
                    "claim": f"{c} reconciled after comparing both passes for {name}",
                    "evidence": ev,
                    "verdict": v,
                    "pass_1_evidence": a["evidence"],
                    "pass_2_evidence": b["evidence"],
                }
            )
    assert {r["id"] for r in recon} == set(FINAL.get(name, {})), name
    final = {r["id"]: r["verdict"] for r in pass1}
    for r in recon:
        final[r["id"]] = r["verdict"]
    subtotals = {d: sum(final[c] == M for c in IDS if c.startswith(p + "-")) for p, d in DIMS.items()}
    total = sum(subtotals.values())
    q = QUANT[name]
    quant = 0.30 * q["RC"] + 0.25 * q["IC"] + 0.15 * q["SR"] + 0.15 * q["DC"] + 0.15 * q["SC"]
    qual = total / 30
    variants.append(
        {
            "id": name,
            "pass_1": pass1,
            "pass_2": pass2,
            "reconciliation": recon,
            "subtotals": subtotals,
            "total_met": total,
            "denominator": 30,
            "qual_score": qual,
            "quant_score": quant,
            "variant_score": (quant + qual) / 2,
            "eligible": subtotals["Invariant & Edge Case Coverage"] >= 1,
        }
    )

record = {
    "schema": "adversarial-scoring/1",
    "variants": variants,
    "floor_suspended": False,
    "floor_warning": None,
    "selected_base": "reviewer-3-card",
}
(HERE / "scoring-record.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
for v in variants:
    print(v["id"], v["total_met"], round(v["quant_score"], 6), round(v["qual_score"], 6), round(v["variant_score"], 6), v["subtotals"])
