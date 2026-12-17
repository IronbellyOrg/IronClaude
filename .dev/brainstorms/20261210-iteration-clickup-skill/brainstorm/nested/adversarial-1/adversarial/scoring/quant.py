"""Quantitative layer of base selection (RC, IC, SR, DC, SC), deterministic.

Usage: uv run --no-project python quant.py <adversarial-dir>
Writes <adversarial-dir>/scoring/quant.md and quant.json. Two runs on the same input give identical output.
Adapted from the quant.py of the planning-skill brainstorm run. The source has no formal requirement IDs, so RC
uses topic matching against the owner's eight questions, the fixed decisions and the constraints of the seed brief,
as the protocol allows. IC counts rows of diff-analysis.md where a variant's own statement is contradicted by
a file or by itself (listed in CONTRA with the row ids).
"""
import json
import re
import sys
from pathlib import Path

adv = Path(sys.argv[1])
out_dir = adv / "scoring"
files = {"A": adv / "variant-1-opus-architect.md", "B": adv / "variant-2-sonnet-analyzer.md", "C": adv / "variant-3-haiku-backend.md"}

REQS = {
    "Q1 steps say script or model": r"(?i)script or model|scripts?\b.{0,80}\bmodel|model\b.{0,80}\bscripts?",
    "Q1 file: preview": r"(?i)preview",
    "Q1 file: receipt": r"(?i)receipt",
    "Q1 file: mapping of GitHub issue to ClickUp item": r"(?i)mapping",
    "Q1 file: rollover report": r"(?i)rollover report|rollover\.md|rollover-report",
    "Q1 workers write files, no text-only return": r"(?i)stub|writes? (a|its) file|no text-only|never text only",
    "Q2 re-run creates no duplicate": r"(?i)duplicate",
    "Q2 half-finished push resumes": r"(?i)half-finished|resum",
    "Q3 outcome: done": r"(?i)\bdone\b",
    "Q3 outcome: cancelled": r"(?i)cancel",
    "Q3 outcome: rolled over unchanged": r"(?i)rolled over unchanged|rolled-over-unchanged|carried unchanged|\bunchanged\b",
    "Q3 outcome: rolled over to a different person": r"(?i)different person|reassign",
    "Q3 outcome: dropped": r"(?i)\bdropped\b",
    "Q3 handled in some other way": r"(?i)other way|duplicate of|replaced|superseded|moved to another",
    "Q3 never delete a task": r"(?i)never delete|no .?DELETE|not delete",
    "Q3 closing = closed status plus a comment saying why": r"(?i)closed status|close.{0,40}comment|comment.{0,40}close",
    "Q3 Iteration 3 parent 1dfj1yrxh1d": r"1dfj1yrxh1d",
    "Q3 Leandro subtask 1dfj1yrxh1e": r"1dfj1yrxh1e",
    "Q3 William subtask 1dfj1yrxh1f": r"1dfj1yrxh1f",
    "Q3 placeholder subtasks": r"(?i)placeholder",
    "Q4 hand-made tasks listed, never changed without a named approval": r"(?i)hand-made|made by hand|hand made",
    "Q5 approval as a plain-English file": r"(?i)plain.English",
    "Q5 approval line bound to a hash": r"(?i)hash",
    "Q6 failure: rate limit 429": r"\b429\b",
    "Q6 failure: authentication 401 or 403": r"\b40[13]\b|\bauth\b",
    "Q6 failure: item changed by hand since the preview": r"(?i)drift|changed by hand|hand edit",
    "Q6 failure: page cap": r"(?i)page cap|page_cap",
    "Q7 parameter clickup_skill and default": r"clickup_skill",
    "Q7 what the planning skill does when the call is skipped": r"(?i)skipp|not called|none",
    "Q8 increments": r"(?im)^#+ .*increments?|\bI-[0-9]\b",
    "decision: two levels, one assignee per subtask": r"(?i)subtask",
    "decision: push needs the owner's explicit approval": r"(?i)explicit approval|push approval|approved push",
    "constraint: token only in CLICKUP_API_TOKEN, never printed": r"CLICKUP_API_TOKEN",
    "constraint: thin command and protocol skill": r"(?i)thin command|protocol skill|sc-iteration-clickup-protocol",
    "constraint: never-as-worker / no unattended": r"(?i)never.as.worker|no .?--unattended|unattended",
    "constraint: planning skill writes nothing to ClickUp": r"(?i)writes? nothing to ClickUp|only ClickUp writer|only writer",
    "constraint: tests named": r"(?i)tests?/skills|test_[a-z_]+\.py",
    "constraint: Iteration 4 receipt adopted not recreated": r"(?i)1dfj1yrzvp|17 items|adopt",
    "constraint: list id 901715162567": r"901715162567",
    "constraint: Department field and AI option": r"(?i)department",
    "constraint: due date / last day of the iteration": r"(?i)due date|last day",
    "constraint: time entries never written or deleted": r"(?i)time (entries|already logged|logged)",
    "constraint: installed paths not src/superclaude": r"(?i)installed path|~/.claude/skills|dual.surface",
}

# IC: rows of diff-analysis.md where the variant's own statement is contradicted by a file or by itself.
# X-008 (stale reading of the planning design) V1 and V2; X-004 V2 (conflicts with the brief); X-007 V2 (internal
# inconsistency on HTTP 429); X-010 V1 (nested call paragraph matches neither current line); X-011 V1 (22 versus 6);
# X-012 V1 (imports one cross-skill file, refuses another). X-001, X-002, X-003, X-005, X-006 are position conflicts,
# X-009 is shared by all three (all follow the brief), so none of these are counted.
CONTRA = {
    "A": ["X-008 stale reading of the planning design", "X-010 nested call paragraph matches neither current line", "X-011 22 carried versus 6 in stories.json", "X-012 imports one cross-skill file and refuses another"],
    "B": ["X-004 reviews only tracked stories, against the brief", "X-007 429 retry rule inconsistent inside the variant", "X-008 stale reading of the planning design"],
    "C": [],
}
CLAIM_RX = r"\b(must|never|refuses?|stops?|exits?|fails?|only|at most|exactly)\b"

CONCRETE = [
    r"\b\d+(\.\d+)?\s?(ms|KB|MB|%|h|s|min|minutes|seconds|lines|files)\b",
    r"\b[\w./-]+\.(py|sh|json|md|jsonl|tsv):\d+",
    r"\bE-[A-Z]+-[A-Z-]+\b",
    r"\b1dfj1yr[a-z0-9]+\b",
    r"\bIronbellyOrg/[A-Za-z]+(#|\s+issue\s)\d+",
    r"\b(GET|POST|PUT)\s+/",
]
VAGUE = [r"as appropriate", r"as needed", r"\bproperly\b", r"\badequate", r"should consider", r"\bmight\b", r"\bvarious\b", r"\betc\.", r"best practices?", r"\bprobably\b", r"\bsomewhat\b"]


def count(patterns, text):
    return sum(len(re.findall(p, text, flags=re.I | re.M)) for p in patterns)


res = {}
sec_counts = {}
for v, p in files.items():
    sec_counts[v] = len(re.findall(r"^## ", p.read_text(), flags=re.M))
mx = max(sec_counts.values())
for v, p in files.items():
    t = p.read_text()
    matched = [k for k, rx in REQS.items() if re.search(rx, t, flags=re.M)]
    rc = len(matched) / len(REQS)
    claims = len(re.findall(CLAIM_RX, t, flags=re.I))
    ic = 1 - len(CONTRA[v]) / claims
    conc, vag = count(CONCRETE, t), count(VAGUE, t)
    sr = conc / (conc + vag) if (conc + vag) else 1.0
    heads = set(re.findall(r"^## (\d+)\.", t, flags=re.M))
    sec_refs = set()
    for m in re.finditer(r"\bsections?\s(\d{1,2})\b", t, flags=re.I):
        before = t[max(0, m.start() - 10):m.start()]
        # skip references that point into other documents (the planning design, the brief, WORKER-CONTRACT, REQ)
        if re.search(r"(\bPR|\bP|\bIC|\bSB|\bCC|\bID|\bd[A-H]|\bH|\bR|\bE|digest|PA|PB|SA|design|brief|planning|contract)\s*$", before, flags=re.I):
            continue
        sec_refs.add(m.group(1))
    total_refs = len(sec_refs)
    resolved = len(sec_refs & heads)
    dc = resolved / total_refs if total_refs else 1.0
    sc = sec_counts[v] / mx
    q = 0.30 * rc + 0.25 * ic + 0.15 * sr + 0.15 * dc + 0.15 * sc
    res[v] = dict(RC=rc, IC=ic, SR=sr, DC=dc, SC=sc, quant=q, rc_missing=[k for k in REQS if k not in matched], contradictions=CONTRA[v], claims=claims, concrete=conc, vague=vag, refs=total_refs, resolved=resolved, sections=sec_counts[v], bytes=len(t.encode()))

lines = ["# Quantitative scoring (50% weight), deterministic", "", "| Metric | Weight | Variant A (V1 opus architect) | Variant B (V2 sonnet analyzer) | Variant C (V3 haiku backend) |", "|---|---|---|---|---|"]
for k, w, d in [("requirement_coverage", 0.30, "RC"), ("internal_consistency", 0.25, "IC"), ("specificity_ratio", 0.15, "SR"), ("dependency_completeness", 0.15, "DC"), ("section_coverage", 0.15, "SC")]:
    lines.append(f"| {k} | {w:.2f} | " + " | ".join(f"{res[v][d]:.4f}" for v in "ABC") + " |")
lines.append("| **quant_score** | | " + " | ".join(f"**{res[v]['quant']:.4f}**" for v in "ABC") + " |")
lines += ["", "## Detail", ""]
for v in "ABC":
    r = res[v]
    lines.append(f"- {v}: RC {len(REQS) - len(r['rc_missing'])}/{len(REQS)} topics matched (missing: {r['rc_missing'] or 'none'}); IC {len(r['contradictions'])} contradictions over {r['claims']} claim words: {r['contradictions']}; SR concrete {r['concrete']} vs vague {r['vague']}; DC resolved {r['resolved']}/{r['refs']} section references; SC {r['sections']} H2 sections (max {mx}); {r['bytes']} bytes.")
out_dir.mkdir(exist_ok=True)
(out_dir / "quant.md").write_text("\n".join(lines) + "\n")
(out_dir / "quant.json").write_text(json.dumps(res, indent=1))
print("\n".join(lines[:9]))
