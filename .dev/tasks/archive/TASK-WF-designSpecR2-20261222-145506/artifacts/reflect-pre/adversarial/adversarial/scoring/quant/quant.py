"""Deterministic quantitative layer (RC, IC, SR, DC, SC) for reviewer cards V1 and V2 (run 2).

Run: uv run python -I <this file>
Reads variant-1-original.md, variant-2-original.md, diff-analysis.md from D.
Writes D/scoring/quant.json and D/scoring/quant/detail.json. No randomness, no network.
Adapted from the run-1 script (shape reference); the card shape here has no `card_text: |`
wrapper and no "## Deviations and gaps" section, so RC reads the findings block instead.
"""
import json
import re
from pathlib import Path

D = Path(
    "/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/"
    "TASK-WF-designSpecR2-20261222-145506/artifacts/reflect-pre/adversarial/adversarial"
)
VARIANTS = {"V1": D / "variant-1-original.md", "V2": D / "variant-2-original.md"}
DIFF = D / "diff-analysis.md"

# IC input: X rows of diff-analysis.md whose "Truth per the live files" entry calls THIS variant's
# own statement false, overstated or mis-cited (the X-row ids are asserted to exist below).
# V1: X-001 (F4 "not in the Task 20 lead list" is false), X-004 (plan line ranges 55, 76, 97, 69 are wrong).
# V2: X-002 ("Tasks 16-17 carry them" is false for case-insensitive option matching),
#     X-003 (prose severity "Medium" against block MAJOR, an internal label conflict).
# X-005 says V1 is right and V2 silent, so it counts for neither.
CONTRADICTIONS = {"V1": ["X-001", "X-004"], "V2": ["X-002", "X-003"]}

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


def split_card(text):
    """Return (prose lines outside fences, findings-v2 JSON lines, all lines)."""
    lines = text.splitlines()
    prose, jsonl, in_fence, kind = [], [], False, ""
    for l in lines:
        if l.strip().startswith("```"):
            if not in_fence:
                in_fence, kind = True, l.strip()[3:]
            else:
                in_fence = False
            continue
        if in_fence:
            if kind == "findings-v2" and l.strip():
                jsonl.append(l.strip())
            continue
        prose.append(l)
    return prose, jsonl, lines


def sentences(prose):
    out = []
    for l in prose:
        s = l.strip()
        if not s or s.startswith("#") or s.startswith("persona:") or s.startswith("model"):
            continue
        s = re.sub(r"^(?:-|\d+\.|\*\*F\d+)\s*", "", s)
        for part in re.split(r"(?<=[.!?])\s+(?=[A-Z`\"(\'*])", s):
            part = part.strip()
            words = len(part.split())
            if words < 4:
                continue
            if part.endswith(":") and words <= 8:  # lead-in line, not a statement
                continue
            out.append(part)
    return out


def rc(prose, jsonl, full_text):
    # (a) a verdict word in the prose
    a = 1.0 if re.search(r"\b(PASS|FAIL)\b", "\n".join(prose)) else 0.0
    # (b) share of block findings that carry BOTH a plan citation and a spec-role citation
    ok_items = []
    for j in jsonl:
        try:
            o = json.loads(j)
        except Exception:
            ok_items.append(False)
            continue
        roles = {c.get("role") for c in o.get("citations", [])}
        ok_items.append("plan" in roles and "spec" in roles)
    b = (sum(ok_items) / len(ok_items)) if ok_items else 0.0
    # (c) block parses, every line has id, severity, blocking
    ok = bool(jsonl)
    for j in jsonl:
        try:
            o = json.loads(j)
            ok = ok and "severity" in o and "blocking" in o and "id" in o
        except Exception:
            ok = False
    c = 1.0 if ok else 0.0
    # (d) a statement of what was checked
    d = 1.0 if re.search(r"(?i)what i checked|\bi checked\b|\bi read\b", "\n".join(prose)) else 0.0
    # (e) reviewer_model_self_report line, non-empty
    e = 1.0 if re.search(r"^\s*reviewer_model_self_report:\s*\S", full_text, re.M) else 0.0
    parts = {"a_verdict": a, "b_plan_and_spec_citation": b, "c_findings_v2": c, "d_checked": d, "e_self_report": e}
    return sum(parts.values()) / 5, parts, {"findings": len(ok_items), "findings_with_plan_and_spec": sum(ok_items)}


def sr_ic(prose):
    sents = sentences(prose)
    concrete = [s for s in sents if CONCRETE.search(s)]
    vague = [s for s in sents if VAGUE.search(s)]
    sr = len(concrete) / (len(concrete) + len(vague)) if (concrete or vague) else 0.0
    return sents, concrete, vague, sr


def dc(prose, jsonl):
    ids = {json.loads(j)["id"] for j in jsonl}
    refs, resolved, detail = 0, 0, []
    for l in prose:
        for m in re.finditer(r"\bF\d+\b", l):
            if l.strip().startswith("- **" + m.group(0)) or l.strip().startswith("**" + m.group(0)):
                continue  # the definition itself
            refs += 1
            ok = m.group(0) in ids
            resolved += ok
            detail.append(("F-ref", m.group(0), ok))
    value = (resolved / refs) if refs else 1.0  # vacuous: no internal refs, none dangling
    return value, refs, resolved, detail


def sc(lines):
    in_fence, n = False, 0
    for l in lines:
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
    res, detail, sec = {}, {}, {}
    for v, p in VARIANTS.items():
        full = p.read_text()
        prose, jsonl, lines = split_card(full)
        RC, rc_parts, rc_info = rc(prose, jsonl, full)
        sents, concrete, vague, SR = sr_ic(prose)
        claims = len([s for s in sents if not VAGUE.search(s)])  # vague ones are not scorable claims
        IC = 1 - len(CONTRADICTIONS[v]) / claims
        DC, refs, resolved, dcd = dc(prose, jsonl)
        sec[v] = sc(lines)
        res[v] = {"RC": RC, "IC": IC, "SR": SR, "DC": DC}
        detail[v] = {
            "rc_parts": rc_parts, **rc_info,
            "substantive_sentences": len(sents), "concrete": len(concrete), "vague": len(vague),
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
        for k in r:
            r[k] = round(r[k], 9)
    (D / "scoring" / "quant.json").write_text(json.dumps(res, indent=2) + "\n")
    (D / "scoring" / "quant" / "detail.json").write_text(json.dumps(detail, indent=2) + "\n")
    print(json.dumps(res, indent=2))


main()
