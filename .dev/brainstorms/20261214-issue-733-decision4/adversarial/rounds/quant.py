"""Deterministic quantitative layer (scoring-protocol.md A.1) for four position papers.

Stdlib only, no randomness, no clock, no network. Same input gives byte-identical output.
Run: uv run --no-project python -I quant.py

Adaptations for position papers (the source question has no formal requirement IDs):
- RC uses section-level topic matching: 10 required topics, each with a heading keyword list
  and a phrase list (every phrase has at least 3 words). A topic is matched when a heading
  line contains a heading keyword, or any line contains a phrase.
- IC claims = lines with a file:line style citation. Contradictions are listed by hand below,
  each anchored to exact text on exact lines of the variant itself (the script asserts the anchors).
- SR counts sentences (not lines). A sentence with a concrete indicator counts once as concrete,
  a sentence with a vague indicator counts once as vague (a sentence can be both).
  Headings, blank lines, HTML comments, table rules and the preamble before the first H2 are excluded.
- DC counts only references to labels inside the same paper (see REF_SPECS). References to the
  issue's own IDs (UI-07, WC-4, MF-1, D2, S9) and to repository files or file aliases
  (plan, WC:343, source.md:41) point outside the paper and are excluded, as A.1 excludes external references.
- SC = H2 count / max H2 count over the four variants.
"""
import json
import re
from pathlib import Path

BASE = Path("/home/coder/workspaces/worktrees/IronClaude/issue-733/.dev/brainstorms/20261214-issue-733-decision4/adversarial")
OUT_JSON = BASE / "rounds" / "quant.json"

VARIANTS = [
    ("variant-1-opus-architect", "variant-1-opus-architect.md"),
    ("variant-2-sonnet-analyzer", "variant-2-sonnet-analyzer.md"),
    ("variant-3-opus-qa", "variant-3-opus-qa.md"),
    ("variant-4-sonnet-architect", "variant-4-sonnet-architect.md"),
]

WEIGHTS = {"rc": 0.30, "ic": 0.25, "sr": 0.15, "dc": 0.15, "sc": 0.15}

# ---------------------------------------------------------------- RC
# Each topic: heading keywords (matched inside heading lines) and phrases (>= 3 words, matched in any line).
TOPICS = {
    "R1_reads_named_repository_files": {
        "headings": ["evidence for my position"],
        "phrases": ["shared worker rules", "shared rules say", "shared contract already", "shared rules put"],
    },
    "R2_cites_file_line": {
        "headings": ["file:line"],
        "phrases": ["cite file and line", "cited file and line", "file and line for every"],
    },
    "R3_steelman_first": {
        "headings": ["steelman of the opposing"],
        "phrases": ["strongest honest case", "strongest honest version", "the strongest honest"],
    },
    "R4_recommended_answer": {
        "headings": ["recommended answer"],
        "phrases": ["the recommended rule", "yes stated exactly", "stated as a narrow rule"],
    },
    "R5_conditions_answer_would_change": {
        "headings": ["conditions under which"],
        "phrases": ["answer would change", "conditions under which my", "i would move to"],
    },
    "W1_safety_null_or_fabricated": {
        "headings": ["safety"],
        "phrases": ["null or fabricated", "null or invented", "fabricated value read as", "null or zero value"],
    },
    "W2_coordinator_no_record": {
        "headings": ["silent worker", "coordinator behaviour"],
        "phrases": ["worker leaves no record", "silent worker versus", "silent versus failed", "worker that left no record"],
    },
    "W3_cost_risk_helper_special_case": {
        "headings": ["cost and risk"],
        "phrases": ["cost and risk of", "special case in the helper", "special case in helper"],
    },
    "W4_consistency_other_worker_commands": {
        "headings": ["consistency with the other"],
        "phrases": ["consistency with the other", "consistency with other worker"],
    },
    "W5_departure_from_ui07_consumers_tests": {
        "headings": ["depart from ui-07", "departure from ui-07", "ui-07 and existing tests", "ui-07 and tests"],
        "phrases": ["depart from ui-07", "departure from ui-07", "ui-07 and existing tests", "from ui-07 in a way"],
    },
}


def norm(s):
    """Lowercase, drop markdown emphasis and punctuation except : - . / _ , collapse spaces."""
    s = s.lower().replace("`", " ").replace("*", " ")
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = re.sub(r"[^a-z0-9:\-./_ ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


for _t, _spec in TOPICS.items():
    for _p in _spec["phrases"]:
        assert len(_p.split()) >= 3, (_t, _p)

# ---------------------------------------------------------------- IC
CITATION_RE = re.compile(
    r"[\w.\-/]+\.(?:md|py|yaml|yml|json|sh|toml|txt):\d+"  # something.ext:digits
    r"|\blines?\s+\d+"                                       # line 73, lines 73 and 100
    r"|`:\d+(?:-\d+)?`"                                      # continuation citation `:38`
    r"|\b(?:WC|ISSUE|PLAN|SKILL):\d+"                       # file aliases the paper defines itself (variant 4, line 33)
)

# variant id -> list of contradictions. Each has a reason, the diff-analysis row that backs it,
# and two (line, anchor) pairs in the variant's own text; the script asserts every anchor is on its line.
CONTRADICTIONS = {
    "variant-1-opus-architect": [
        {
            "reason": "Main text says the freeze rule is empty for a pre-plan record; Concession 3 states that as written a failed pre-plan record 'freezes the plan' and a literal reader would freeze.",
            "diff_analysis": "X-001",
            "locations": [(90, "so the freeze is empty"), (113, "freezes the plan")],
        },
    ],
    "variant-2-sonnet-analyzer": [],
    "variant-3-opus-qa": [
        {
            "reason": "E8 offers workflow's 'no record of a thing never created' as precedent for NO; Concession C3 admits the direct analogue (workflow's worker record) is written.",
            "diff_analysis": "X-008",
            "locations": [(47, "no record of a thing that was never created"), (65, "workflow's worker record, and that one is written")],
        },
    ],
    "variant-4-sonnet-architect": [
        {
            "reason": "Position summary says the coordinator already has a defined way to handle a worker with no record because of a wrong brief; Concession 3 says the no-contract path is under-specified for non-guard refusals and needs a new sentence.",
            "diff_analysis": "A-012 (guard route names only the 'guard refused:' body)",
            "locations": [(14, "already has a defined way"), (91, "under-specified for non-guard refusals")],
        },
    ],
}

# ---------------------------------------------------------------- SR
CONCRETE_RES = [
    ("number", re.compile(r"\b\d+(?:\.\d+)?\b")),
    ("file_name", re.compile(r"[\w\-./]+\.(?:md|py|yaml|yml|json|sh|toml)\b")),
    ("stop_code", re.compile(r"\bE-[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*\b")),
    ("issue_id", re.compile(r"\b(?:UI|WC|MF)-\d+\b")),
    ("field_name", re.compile(r"\b(?:plan_sha256|plan_path|tasks_total|tasks_complete|worker_status|blocked_question|report_dir|ledger_path)\b")),
    ("threshold", re.compile(r"\b(?:at most|at least|exactly one|exactly|no more than|zero)\b", re.I)),
]
VAGUE_RE = re.compile(
    r"\b(?:appropriate(?:ly)?|as needed|properly|adequate(?:ly)?|should consider|might|various|etc\.?|best practices?|industry standard)\b",
    re.I,
)
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z`\"(*\[])")

# ---------------------------------------------------------------- DC
# Order matters: more specific patterns first; overlapping later matches are skipped.
REF_SPECS = [
    ("recommended_item", re.compile(r"\brecommended answer,?\s+items?\s+(\d+)\b", re.I)),
    ("steelman_point", re.compile(r"\bsteelman\s+points?\s+(\d+)\b", re.I)),
    ("weighing_n", re.compile(r"\bweighing\s+(\d+)\b", re.I)),
    ("concession_n", re.compile(r"\bconcessions?\s+(\d+)\b", re.I)),
    ("concession_C", re.compile(r"\bC(\d+)\b")),
    ("evidence_E", re.compile(r"\bE(\d+)\b")),
    ("see_section", re.compile(
        r"\bsee\s+(?:the\s+)?(steelman|concessions?|recommended (?:answer|rule)|position summary|terms used|evidence|weighing|conditions)\b",
        re.I)),
    ("line_of_paper", re.compile(r"\bline\s+\d+\s+of\s+this\s+(?:paper|file|document)\b", re.I)),
]
SECTION_KEYS = {
    "steelman": "steelman", "concession": "concession", "concessions": "concession",
    "recommended answer": "recommended", "recommended rule": "recommended",
    "position summary": "position summary", "terms used": "terms used",
    "evidence": "evidence", "weighing": "weighing", "conditions": "conditions",
}
E_DEF = re.compile(r"^\s*(?:#+\s*)?(?:[-*]\s*)?\*{0,2}E(\d+)[.:]")
C_DEF = re.compile(r"^\s*[-*]\s*\*\*C(\d+)\.")
ITEM_DEF = re.compile(r"^\s*(?:#{1,6}\s+)?(?:\*\*)?(\d+)\.\s")


def parse_headings(lines):
    out = []
    for i, ln in enumerate(lines, 1):
        m = re.match(r"^(#{1,6})\s+(.*)$", ln)
        if m:
            out.append((i, len(m.group(1)), m.group(2).strip()))
    return out


def h2_sections(lines, headings):
    h2 = [(i, t) for (i, lvl, t) in headings if lvl == 2]
    secs = []
    for k, (i, t) in enumerate(h2):
        end = h2[k + 1][0] - 1 if k + 1 < len(h2) else len(lines)
        secs.append((t, i, end))
    return secs


def section_items(lines, secs, key):
    """Numbered item set inside the first H2 section whose title contains key."""
    for (t, s, e) in secs:
        if key in t.lower():
            items = set()
            for ln in lines[s:e]:  # lines[s] is the line after the heading (1-indexed heading at s)
                m = ITEM_DEF.match(ln)
                if m:
                    items.add(int(m.group(1)))
            return items
    return set()


def score_variant(vid, text, h2max):
    lines = text.split("\n")
    headings = parse_headings(lines)
    secs = h2_sections(lines, headings)
    first_h2 = secs[0][1] if secs else 1

    # ---- RC
    topics_detail = {}
    matched = 0
    heading_lines = [(i, norm(t)) for (i, lvl, t) in headings]
    for tname in sorted(TOPICS):
        spec = TOPICS[tname]
        hits = []
        for (i, ht) in heading_lines:
            for kw in spec["headings"]:
                if kw in ht:
                    hits.append({"kind": "heading", "line": i, "keyword": kw})
                    break
        for i, ln in enumerate(lines, 1):
            nl = norm(ln)
            for p in spec["phrases"]:
                if p in nl:
                    hits.append({"kind": "phrase", "line": i, "phrase": p})
        hits.sort(key=lambda h: (h["line"], h["kind"], h.get("phrase", h.get("keyword", ""))))
        topics_detail[tname] = {"matched": bool(hits), "first_hit": hits[0] if hits else None, "hit_count": len(hits)}
        matched += 1 if hits else 0
    rc = matched / len(TOPICS)

    # ---- IC
    claim_lines = [i for i, ln in enumerate(lines, 1) if CITATION_RE.search(ln)]
    contr = CONTRADICTIONS[vid]
    for c in contr:
        for (ln_no, anchor) in c["locations"]:
            assert anchor.lower() in lines[ln_no - 1].lower().replace("\u2019", "'"), (vid, ln_no, anchor)
    ic = 1.0 - (len(contr) / len(claim_lines)) if claim_lines else 1.0

    # ---- SR
    concrete = 0
    vague = 0
    sentences = 0
    for i, ln in enumerate(lines, 1):
        if i < first_h2:
            continue
        s = ln.strip()
        if not s or s.startswith("#") or s.startswith("<!--") or re.match(r"^\|?[\s:\-|]+\|?$", s):
            continue
        s = re.sub(r"^(?:>\s*)?(?:[-*]\s+|\d+\.\s+)", "", s)
        for sent in SENT_SPLIT.split(s):
            if len(sent.split()) < 4:
                continue
            sentences += 1
            if any(rx.search(sent) for _, rx in CONCRETE_RES):
                concrete += 1
            if VAGUE_RE.search(sent):
                vague += 1
    sr = concrete / (concrete + vague) if (concrete + vague) else 1.0

    # ---- DC
    e_defs, c_defs = set(), set()
    def_spans = {}  # line -> end column of a leading definition label
    for i, ln in enumerate(lines, 1):
        m = E_DEF.match(ln)
        if m:
            e_defs.add(int(m.group(1)))
            def_spans[i] = m.end()
        m = C_DEF.match(ln)
        if m:
            c_defs.add(int(m.group(1)))
            def_spans[i] = max(def_spans.get(i, 0), m.end())
    steel_items = section_items(lines, secs, "steelman")
    weigh_items = section_items(lines, secs, "weighing")
    conc_items = section_items(lines, secs, "concession") | c_defs
    rec_items = section_items(lines, secs, "recommended")
    heading_texts_lower = [t.lower() for (_, _, t) in headings]
    refs = []
    for i, ln in enumerate(lines, 1):
        if ln.lstrip().startswith("#") and not re.search(r"\b(?:see|E\d|C\d)\b", ln):
            continue  # headings are definitions, not references
        taken = []
        for kind, rx in REF_SPECS:
            for m in rx.finditer(ln):
                a, b = m.span()
                if a < def_spans.get(i, 0):
                    continue  # the label being defined on this line
                if any(not (b <= x or a >= y) for (x, y) in taken):
                    continue
                taken.append((a, b))
                if kind == "recommended_item":
                    ok = int(m.group(1)) in rec_items
                elif kind == "steelman_point":
                    ok = int(m.group(1)) in steel_items
                elif kind == "weighing_n":
                    ok = int(m.group(1)) in weigh_items
                elif kind == "concession_n":
                    ok = int(m.group(1)) in conc_items
                elif kind == "concession_C":
                    ok = int(m.group(1)) in c_defs
                elif kind == "evidence_E":
                    ok = int(m.group(1)) in e_defs
                elif kind == "see_section":
                    key = SECTION_KEYS[m.group(1).lower()]
                    ok = any(key in h for h in heading_texts_lower)
                else:  # line_of_paper: needs the cited line to exist
                    ok = int(re.search(r"\d+", m.group(0)).group(0)) <= len(lines)
                refs.append({"line": i, "kind": kind, "text": m.group(0), "resolved": bool(ok)})
    refs.sort(key=lambda r: (r["line"], r["kind"], r["text"]))
    resolved = sum(1 for r in refs if r["resolved"])
    dc = resolved / len(refs) if refs else 1.0

    # ---- SC
    h2_titles = [t for (t, _, _) in secs]
    sc = len(h2_titles) / h2max

    quant = (WEIGHTS["rc"] * rc + WEIGHTS["ic"] * ic + WEIGHTS["sr"] * sr + WEIGHTS["dc"] * dc + WEIGHTS["sc"] * sc)
    return {
        "rc": round(rc, 8), "ic": round(ic, 8), "sr": round(sr, 8), "dc": round(dc, 8), "sc": round(sc, 8),
        "quant_score": round(quant, 8),
        "raw": {
            "rc_matched": matched, "rc_total": len(TOPICS), "rc_topics": topics_detail,
            "ic_claims": len(claim_lines), "ic_contradictions": len(contr), "ic_contradiction_detail": contr,
            "ic_claim_lines_first_5": claim_lines[:5],
            "sr_concrete_sentences": concrete, "sr_vague_sentences": vague, "sr_sentences_counted": sentences,
            "dc_resolved": resolved, "dc_total": len(refs), "dc_references": refs,
            "dc_no_references_defaulted_to_1": not refs,
            "sc_h2_count": len(h2_titles), "sc_h2_max": h2max, "sc_h2_titles": h2_titles,
        },
    }


def main():
    texts = {vid: (BASE / fn).read_text(encoding="utf-8") for vid, fn in VARIANTS}
    h2counts = {vid: sum(1 for ln in t.split("\n") if ln.startswith("## ")) for vid, t in texts.items()}
    h2max = max(h2counts.values())
    result = {
        "method": "scoring-protocol.md A.1 adapted to position papers; stdlib only; deterministic",
        "formula": "quant = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC",
        "variants": {vid: score_variant(vid, texts[vid], h2max) for vid, _ in VARIANTS},
    }
    for v in result["variants"].values():
        for k in ("rc", "ic", "sr", "dc", "sc", "quant_score"):
            assert 0.0 <= v[k] <= 1.0, (k, v[k])
    out = json.dumps(result, indent=2, sort_keys=True, ensure_ascii=True) + "\n"
    OUT_JSON.write_text(out, encoding="utf-8")
    print(out, end="")


if __name__ == "__main__":
    main()
