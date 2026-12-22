"""Deterministic quantitative layer (RC, IC, SR, DC, SC) for reviewer cards V1 and V2.

Run: uv run python -I <this file>
Reads variant-1-original.md, variant-2-original.md, diff-analysis.md from D.
Writes D/scoring/quant.json and D/scoring/quant/detail.json. No randomness, no network.
"""
import json
import re
from pathlib import Path

D = Path(
    "/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/"
    "TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/adversarial/adversarial"
)
VARIANTS = {"V1": D / "variant-1-original.md", "V2": D / "variant-2-original.md"}
DIFF = D / "diff-analysis.md"

# IC input: X rows whose truth statement (diff-analysis.md "Truth per the live files")
# calls THIS variant's own statement false, overstated, mis-cited or stale.
# V2: X-001 (PASS verdict premise wrong), X-002 (no-blocking-defect claim wrong),
#     X-004 (blanket "plan already includes the missing obligations" is incomplete = overstated).
# X-003 says only "A is TRUE" and calls no statement of V2 false, so it is not counted.
# V1: no X row calls a V1 statement false.
CONTRADICTIONS = {"V1": [], "V2": ["X-001", "X-002", "X-004"]}

VAGUE = re.compile(
    r"\b(appropriate|as needed|properly|adequate|should consider|might|various|"
    r"best practices|industry standard)\b|etc\.",
    re.I,
)
CONCRETE = re.compile(
    r"\d"                                   # numbers, line numbers, counts
    r"|`[^`]+`"                             # named code entities
    r'|"[^"]{3,}"'                          # quoted phrases
    r"|\b[\w./-]+\.(?:md|py|json|yaml)\b"   # file names
    r"|\b(?:PASS|FAIL|MAJOR|MINOR)\b"       # graded verdict tokens
)


def card_lines(text):
    """Return (card_text lines de-indented, findings-block JSON lines, header dict)."""
    lines = text.splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("card_text: |"))
    end = next(i for i, l in enumerate(lines) if l.lstrip().startswith("reviewer_model_self_report:"))
    body = [l[2:] if l.startswith("  ") else l for l in lines[start + 1 : end]]
    return body, lines


def split_body(body):
    """Split body into prose lines and findings-v2 JSON lines (fenced block)."""
    prose, jsonl, in_fence, fence_kind = [], [], False, ""
    for l in body:
        if l.strip().startswith("```"):
            if not in_fence:
                in_fence, fence_kind = True, l.strip()[3:]
            else:
                in_fence = False
            continue
        if in_fence:
            if fence_kind == "findings-v2" and l.strip():
                jsonl.append(l.strip())
            continue
        prose.append(l)
    return prose, jsonl


def sentences(prose):
    out = []
    for l in prose:
        s = l.strip()
        if not s or s.startswith("#"):
            continue
        s = re.sub(r"^(?:-|\d+\.|F\d+\.)\s+", "", s)
        for part in re.split(r"(?<=[.!?])\s+(?=[A-Z`\"(\'])", s):
            part = part.strip()
            words = len(part.split())
            if words < 4:
                continue
            if part.endswith(":") and words <= 8:  # lead-in line, not a statement
                continue
            out.append(part)
    return out


def rc(prose, jsonl, full_text):
    # (a) verdict
    a = 1.0 if re.search(r"^verdict:\s*(PASS|FAIL)", full_text, re.M) else 0.0
    # (b) every defect item in "Deviations and gaps" has plan AND spec file:line evidence
    sect = []
    in_sect = False
    for l in prose:
        if l.strip().startswith("## "):
            in_sect = l.strip() == "## Deviations and gaps"
            continue
        if in_sect:
            sect.append(l)
    items, cur = [], None
    for l in sect:
        if re.match(r"^(\d+\.|F\d+\.)\s", l):
            cur = [l]
            items.append(cur)
        elif re.match(r"^(What I checked|I checked)\b", l.strip()):
            cur = None  # the checked-statement ends the defect list
        elif cur is not None and l.strip():
            cur.append(l)
    plan_re = re.compile(r"plan lines? \d+|TASK-WF-[\w-]+\.md:\d+")
    spec_re = re.compile(r"source\.md:\d+|src/[\w./-]+\.\w+|[\w/.-]+\.py:\d+|ISSUE-FULL\.md`? \(?line \d+")
    item_ok = []
    for it in items:
        blob = "\n".join(it)
        item_ok.append(bool(plan_re.search(blob)) and bool(spec_re.search(blob)))
    b = (sum(item_ok) / len(item_ok)) if item_ok else 0.0
    # (c) findings-v2 block: >=1 line, each parses with severity and blocking
    ok = bool(jsonl)
    for j in jsonl:
        try:
            o = json.loads(j)
            ok = ok and "severity" in o and "blocking" in o and "id" in o
        except Exception:
            ok = False
    c = 1.0 if ok else 0.0
    # (d) statement of what was checked
    d = 1.0 if re.search(r"(?i)what i checked|\bi checked\b", "\n".join(prose)) else 0.0
    # (e) reviewer_model_self_report line, non-empty
    e = 1.0 if re.search(r"^\s*reviewer_model_self_report:\s*\S", full_text, re.M) else 0.0
    parts = {"a_verdict": a, "b_defect_evidence": b, "c_findings_v2": c, "d_checked": d, "e_self_report": e}
    return sum(parts.values()) / 5, parts, {"defect_items": len(items), "items_with_plan_and_spec": sum(item_ok)}


def sr_ic(prose):
    sents = sentences(prose)
    concrete = [s for s in sents if CONCRETE.search(s)]
    vague = [s for s in sents if VAGUE.search(s)]
    sr = len(concrete) / (len(concrete) + len(vague)) if (concrete or vague) else 0.0
    sr_table = len(concrete) / len(sents) if sents else 0.0  # table-variant, reported only
    return sents, concrete, vague, sr, sr_table


def dc(prose, jsonl):
    ids = set()
    for j in jsonl:
        ids.add(json.loads(j)["id"])
    for l in prose:
        m = re.match(r"^\s*(F\d+)\.", l)
        if m:
            ids.add(m.group(1))
    refs, resolved, detail = 0, 0, []
    seen_path = False
    for l in prose:
        for m in re.finditer(r"(?<!card's )\bF\d+\b", l):
            if l.strip().startswith(m.group(0) + "."):
                continue  # the definition itself
            refs += 1
            ok = m.group(0) in ids
            resolved += ok
            detail.append(("F-ref", m.group(0), ok))
        for m in re.finditer(r"\b(?:named|listed|stated|described) (above|below)\b", l):
            refs += 1
            ok = seen_path if m.group(1) == "above" else False
            resolved += ok
            detail.append(("above-ref", m.group(0), ok))
        if re.search(r"`[^`]*/[^`]*`", l):
            seen_path = True
    value = (resolved / refs) if refs else 1.0  # vacuous: no internal refs, none dangling
    return value, refs, resolved, detail


def sc(text_lines):
    in_fence, n = False, 0
    for l in text_lines:
        if l.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and re.match(r"^\s*## ", l):
            n += 1
    return n


def main():
    diff_text = DIFF.read_text()
    for xs in CONTRADICTIONS.values():
        for x in xs:
            assert re.search(r"^\| %s \|" % re.escape(x), diff_text, re.M), x
    res, detail = {}, {}
    sec = {}
    for v, p in VARIANTS.items():
        full = p.read_text()
        body, lines = card_lines(full)
        prose, jsonl = split_body(body)
        RC, rc_parts, rc_info = rc(prose, jsonl, full)
        sents, concrete, vague, SR, SR_tab = sr_ic(prose)
        # scorable claim = substantive sentence with no vague indicator (vague ones are not scorable)
        claims = len([s for s in sents if not VAGUE.search(s)])
        contra = len(CONTRADICTIONS[v])
        IC = 1 - contra / claims
        DC, refs, resolved, dcd = dc(prose, jsonl)
        sec[v] = sc(body)
        res[v] = {"RC": RC, "IC": IC, "SR": SR, "DC": DC}
        detail[v] = {
            "rc_parts": rc_parts, **rc_info,
            "substantive_sentences": len(sents), "concrete": len(concrete), "vague": len(vague),
            "SR_table_variant_concrete_over_substantive": SR_tab,
            "scorable_claims": claims, "contradictions": CONTRADICTIONS[v],
            "dc_refs": refs, "dc_resolved": resolved, "dc_detail": dcd,
            "vague_sentences": vague,
        }
    mx = max(sec.values())
    for v in res:
        res[v]["SC"] = sec[v] / mx
        detail[v]["h2_count"] = sec[v]
        r = res[v]
        r["quant_score"] = r["RC"] * 0.30 + r["IC"] * 0.25 + r["SR"] * 0.15 + r["DC"] * 0.15 + r["SC"] * 0.15
        d = detail[v]  # sensitivity only, not used in quant.json
        d["alt_quant_if_SR_table_variant"] = round(
            r["quant_score"] - 0.15 * r["SR"] + 0.15 * d["SR_table_variant_concrete_over_substantive"], 9
        )
        for k in r:
            r[k] = round(r[k], 9)
    (D / "scoring" / "quant.json").write_text(json.dumps(res, indent=2) + "\n")
    (D / "scoring" / "quant" / "detail.json").write_text(json.dumps(detail, indent=2) + "\n")
    print(json.dumps(res, indent=2))


main()
