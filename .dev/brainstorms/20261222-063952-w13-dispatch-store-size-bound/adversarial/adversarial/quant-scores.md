# Quantitative layer (scoring-protocol A.1): W13 dispatch store size bound

Folder F: `/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/adversarial/adversarial/`
Inputs: `F/blind/variant-A.md` (193 lines), `F/blind/variant-B.md` (195 lines), `F/blind/variant-C.md` (125 lines). Source: `seed-brief.md`.
Formula: `quant_score = 0.30*RC + 0.25*IC + 0.15*SR + 0.15*DC + 0.15*SC`.
Counting script: `/tmp/w13_quant_metrics.py` (full text in the appendix). Re-run: `uv run --no-project python -I /tmp/w13_quant_metrics.py`. RC and the contradiction counts are manual inputs written in its `MANUAL` table.

## Results

| Variant | RC | IC | SR | DC | SC | quant_score |
|---|---|---|---|---|---|---|
| variant-A | 1.0000 (11/11) | 1.0000 (0 of 102) | 1.0000 (374 / 374+0) | 1.0000 (26/26) | 1.0000 (11/11) | 1.0000 |
| variant-B | 1.0000 (11/11) | 1.0000 (0 of 97) | 1.0000 (371 / 371+0) | 1.0000 (4/4) | 1.0000 (11/11) | 1.0000 |
| variant-C | 1.0000 (11/11) | 1.0000 (0 of 58) | 1.0000 (65 / 65+0) | 1.0000 (0/0, see note) | 0.9091 (10/11) | 0.9864 |

Read this with care: four of the five metrics hit the ceiling for all three variants, so the layer separates them only through SC (C has 10 H2 headings, A and B 11). Caveats and sensitivity are at the end.

## RC: requirement coverage (edge-case rule, section-level topic matching)

The source has no requirement IDs. The 11 items are the 5 "Success Criteria" bullets (S1 to S5) and the 6 "Open Questions" (Q1 to Q6). Covered means the variant states an explicit decision or names a test for the item.

| Item | Seed brief item | A | B | C |
|---|---|---|---|---|
| S1 | Real serialized store above 1,048,576 bytes with eligible and protected entries; protected survive; file shrinks | yes, section 7 `test_trim_over_a_real_one_mib_store_keeps_every_protected_entry__w13` | yes, section 7 `test_trim_store_drops_only_proof_carrying_entries_above_one_mib` | yes (decision), section 7 `test_w13_all_states_are_protected` seeds more than 1 MiB and checks every entry survives; the closing paragraph of section 7 decides there is no shrink test ("no honest seed", a release blocker) |
| S2 | Below and exact threshold untouched; idempotent; protected-only oversized store left intact with overflow reported | yes, section 7 `test_trim_leaves_a_store_at_or_below_the_bound_untouched__w13`, `test_trim_is_idempotent_and_does_not_mutate_its_input__w13`, `test_trim_over_a_protected_only_store_returns_it_whole__w13`; section 4 | yes, section 7 `test_trim_store_leaves_a_store_at_the_limit_untouched`, `test_trim_store_is_idempotent_pure_and_valid`, `test_a_protected_only_oversized_store_is_unchanged_and_reports_overflow`; section 4 | yes, section 7 `test_w13_threshold_is_strict` (1,048,575 / 1,048,576 / 1,048,577), repeat-and-compare in `test_w13_all_states_are_protected`; section 4 `store_size` status object |
| S3 | `day_cap_count` identical before and after at the 24-hour boundary | yes, section 7 `test_trim_keeps_the_day_cap_count_at_the_24h_boundary__w13`; section 5 | yes, section 7 `test_trim_store_keeps_the_day_cap_count_at_the_24_hour_boundary`; section 5 | yes, section 7 `test_w13_accounting_boundary_and_duplicates`; section 5 "Daily count" |
| S4 | Cycle tests: no second launch, re-arm, unknown retry, no dry-run write, coordinator discovery lists every claimed entry | yes, section 7 `test_a_trimmed_store_never_permits_a_second_launch__w13`, `test_the_rearm_still_works_after_a_trim__w13`, `test_the_unknown_replay_still_runs_after_a_trim__w13`, `test_a_dry_run_over_the_bound_writes_no_store__w13`, `test_claims_are_identical_before_and_after_a_trim__w13` | yes, section 7 `test_a_trim_never_permits_a_second_launch__w13`, `test_the_rearm_still_works_when_the_same_commit_trims__w13`, `test_an_unknown_entry_survives_a_trim_and_is_still_replayed__w13`, `test_a_dry_run_never_trims_the_real_store__w13`, `test_trimming_an_oversized_store_keeps_every_claim_row__w13` | yes, section 7 `test_w13_overflow_does_not_restart_claimed_work`, `test_w13_preserves_rearm_and_unknown_replay`, `test_w13_dry_run_and_status_do_not_write_store`, `test_w13_claim_discovery_survives_overflow` |
| S5 | A failed write leaves the prior file intact | yes, section 7 `test_a_failed_save_after_a_trim_keeps_the_old_file_and_logs_no_trim__w13`; section 3 | yes, section 7 `test_a_failed_save_after_a_trim_keeps_the_prior_file_and_adds_no_warning__w13`; REQ-W13-012 | yes, section 7 `test_w13_save_failure_preserves_previous_bytes` |
| Q1 | Eligibility rule | yes, section 2 (launch-free `failed` and `attempts_exhausted`, undiscovered, 24 h old) | yes, section 2 (same class, no age clause) | yes (decision), section 2: the deletion set is empty |
| Q2 | Reopen and re-approve | yes, section 2 paragraph "Open question 2" | yes, section 2 "Reopen and re-approve for eligible entries" | yes, section 5 "Reopen and marker window" |
| Q3 | Compaction versus deletion | yes, section 1 item 6 and section 9 (no compaction, needs schema 4) | yes, section 1 ("no compact tombstone") | yes, section 3 ("Compacting an entry ... is not selected") |
| Q4 | Where the trim runs; GitHub reads | yes, section 3 call site in `_commit_store`, section 1 item 6 (no GitHub read) | yes, section 3 call site, section 1 (no new GitHub read) | yes, section 3 (existing locked final commit, no maintenance verb, no extra remote reads) |
| Q5 | Overflow outcome | yes, section 4 (`store_over_bound` audit warning) | yes, section 4 (`store_size_limit` audit warning) | yes, section 4 (read-only status object `store_size`) |
| Q6 | Coordinator completion and on-disk adoption proof | yes, section 2 `claimed` bullet and Corrections | yes, section 2 "Why claimed is never dropped" and Corrections | yes, section 5 "Completion evidence" |

Covered: A 11, B 11, C 11. RC = 11/11 = 1.0000 for each.

## IC: internal consistency

Claim = a statement unit with a number, a `file:line`, a named function or a MUST. Units are sentences of prose and bullets, and one unit per table row. The script drops headings, fenced code, the preamble before the first H2, table header and separator rows. The `REQ-...`, `section N`, `Open question N` and `T-16`-style IDs are masked first so an ID alone is not a number.

| Variant | Statement units | Scorable claims | Contradictions | IC |
|---|---|---|---|---|
| A | 141 | 102 | 0 | 1 - 0/102 = 1.0000 |
| B | 181 | 97 | 0 | 1 - 0/97 = 1.0000 |
| C | 148 | 58 | 0 | 1 - 0/58 = 1.0000 |

Contradictions counted: none, in all three variants. I read each variant against the three categories (opposing claims, requirement versus constraint, impossible sequences) and checked the arithmetic claims too: A test counts 11 + 7 + 2 and the 10.25 h total; B 8 + 6 + 2 tests and the 14.0 h total; C the 9 h total; A's "about 1,200 claimed, 50 of each other protected kind, 600 eligible" is about 2,000 entries (above 1 MiB at the seed's about 619 bytes each) and about 1,400 after the trim (below 1 MiB).

Near-misses I looked at and did not count (a reviewer who disagrees can subtract them: each one lowers that variant's IC by 1/claims):

1. Variant-B, warning scope. Section 3 code: `if report.size_before > record.STORE_SIZE_LIMIT:` (line 86) warns after any trim that started above the limit, while section 4 (line 99) and REQ-W13-010 (line 124) describe the warning as carrying `store_bytes` "above 1,048,576". Not counted: section 4 describes the protected-only case, and the section 7 cycle test expects a warning after a successful trim.
2. Variant-C, scope of "only". Section 3 (line 35) "Introduce only `serialize_store(doc: StoreDoc) -> bytes` in the record module" versus section 4 (line 48) "add one read-only status object named `store_size`". Not counted: different module, and section 10 prices both.
3. Variants A and B, relaxation of the `attempts_exhausted` block. A section 2 / B section 2 say a launch after the issue returns is a first launch ("a trimmed entry never launched"; "No block is needed"), while A section 8 and B Corrections (line 194) say the tombstone was a launch block and dropping it relaxes that block. Not counted: both variants state this as the accepted outcome in their risk tables.

## SR: specificity ratio (script counts, indicator occurrences)

Substantive text = prose, bullets and table rows after the first H2, outside fenced code. Concrete indicators are counted once each, with these disjoint classes, in this order: `file:line` refs (a trailing range list such as `, 396-403` counts as one more); backtick tokens (a named function or test when it has parentheses, starts with `test_`, is a dotted `module.name`, or is snake_case outside the field and reason-code exclusion list; a line-range token counts as a file:line ref; a bare integer counts as a number; anything else is a named entity such as a state, field, constant or file); then plain-text numbers and thresholds outside backticks. Vague indicators: appropriate(ly), as needed, properly, adequate(ly), should consider, might, various, best practice(s), industry standard, etc.

| Variant | file:line | named function or test | named entity | number | Concrete total | Vague | SR |
|---|---|---|---|---|---|---|---|
| A | 79 | 82 | 174 | 39 | 374 | 0 | 374/374 = 1.0000 |
| B | 70 | 80 | 191 | 30 | 371 | 0 | 371/371 = 1.0000 |
| C | 25 | 13 | 15 | 12 | 65 | 0 | 65/65 = 1.0000 |

A `grep -oiE` over each file for the same vague words returns 0 hits for A, B and C, which agrees with the script. Plain-text named entities (product names) are not counted, so the concrete counts are a floor. SR is capped at 1.0 when no vague word occurs, so it does not rank the variants; the concrete counts above do show A and B are about 5.7 times as dense in indicators as C (374 and 371 versus 65).

## DC: dependency completeness

References counted: `section N` and `see section` pointers, `REQ-W13-NNN` mentions (A writes some as `REQ-001` or `REQ-002, 006`; each id counts once), `Change #N` (none in any variant), and `See below` / `See above`. The defining occurrence of a REQ id at the start of a requirement item is not a reference. Excluded as references to other documents: `design section 7.4`, `design 7.4`, `design 10.2`, `section 7.5` (a sentence that also names the design document), and `Open question N` (the seed brief).

| Variant | Internal references | Resolved | Other-document references excluded | REQ ids defined | DC |
|---|---|---|---|---|---|
| A | 26 (25 REQ mentions, 1 `section 2`) | 26 | 4 (`Open question 2`, `design section 7.4` twice, `design 10.2`) | 15 (001 to 015) | 26/26 = 1.0000 |
| B | 4 (3 `section 2`, 1 `See below`) | 4 | 3 (`design 7.4`, `section 7.5`, `Open question 6`) | 14 (001 to 014) | 4/4 = 1.0000 |
| C | 0 | 0 | 0 | 10 (001 to 010) | 0/0, set to 1.0000 |

Variant-B `See below` (line 37, the `claimed` row of the state table) resolves to the paragraph "Why claimed is never dropped" at line 39; this one was checked by hand and hard-coded as resolved in the script. Variant-C has no internal cross-reference at all. The protocol does not define 0/0; I set DC to 1.0 (no unresolved reference) and flag it here. If a reviewer prefers 0/0 as 0.0, C's quant_score drops by 0.15 to 0.8364.

## SC: section coverage (H2 headings)

| Variant | H2 count | Headings | SC |
|---|---|---|---|
| A | 11 | 1 Decision summary, 2 Eligibility rule, 3 Trim mechanism, 4 Outcome when protected entries alone exceed 1 MiB, 5 Interactions, 6 Requirements, 7 Acceptance tests, 8 Risks, 9 Out of scope, 10 Effort estimate, Corrections to the seed brief | 11/11 = 1.0000 |
| B | 11 | same eleven headings | 11/11 = 1.0000 |
| C | 10 | sections 1 to 10 (6 is "Requirements list", 10 is "Effort estimate in hours per piece"); its corrections are an H3 under section 2, so no H2 | 10/11 = 0.9091 |

Maximum across variants: 11.

## quant_score arithmetic

- A: 0.30*1 + 0.25*1 + 0.15*1 + 0.15*1 + 0.15*1 = 1.0000
- B: 0.30*1 + 0.25*1 + 0.15*1 + 0.15*1 + 0.15*1 = 1.0000
- C: 0.30*1 + 0.25*1 + 0.15*1 + 0.15*1 + 0.15*0.9091 = 0.9864

## Caveats and sensitivity

- Ceiling effect: RC, IC, SR and DC are 1.0000 for every variant, so the quantitative layer cannot rank A against B. It only shows C is slightly lower on section count. The real differences (A and B build the trim, C builds none and blocks the release; C has far fewer concrete references) belong to the qualitative layer.
- RC for C item S1 rests on an explicit decision to not shrink. The seed brief asks for a test that shows the file shrinks, and C refuses to write it. Under a strict reading (a decision against the item does not count) C's RC is 10/11 = 0.9091 and its quant_score is 0.9591.
- Counting rules (claim definition, function-name heuristic, field exclusion list, one unit per table row) are mine and are written into the script; a different but reasonable rule moves the counts, not the zero contradictions or the zero vague words.

## Appendix: counting script (`/tmp/w13_quant_metrics.py`)

~~~~python
"""Quantitative layer (scoring-protocol A.1) for the three W13 variants.

Counts IC claims, SR indicators, DC references and SC headings from the text.
RC coverage and the IC contradiction counts are manual inputs (MANUAL below).
Run: uv run --no-project python -I /tmp/w13_quant_metrics.py
"""
import json
import re
from pathlib import Path

BLIND = Path(
    "/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/brainstorms/"
    "20261222-063952-w13-dispatch-store-size-bound/adversarial/adversarial/blind"
)
VARIANTS = ["variant-A", "variant-B", "variant-C"]

# Manual inputs, justified in quant-scores.md (RC table, contradiction list).
MANUAL = {
    "variant-A": {"rc_covered": 11, "contradictions": 0},
    "variant-B": {"rc_covered": 11, "contradictions": 0},
    "variant-C": {"rc_covered": 11, "contradictions": 0},
}
RC_TOTAL = 11

# Stored fields, reason codes and report keys: named data, not functions.
EXCL = {
    "consumed_at", "pending_at", "operation_id", "updated_at", "launch_cwd",
    "launch_prompt", "retry_due", "approval_event_id", "attempts_exhausted",
    "spawn_error", "pending_orphan", "claim_not_observed", "already_dispatched",
    "state_dir_unwritable", "store_over_bound", "store_trimmed",
    "store_size_limit", "store_bytes", "trimmed_entries", "consumed_log",
    "seen_status", "discovery_count", "budget_exhausted", "serialized_bytes",
    "limit_bytes", "over_limit", "entry_deletion", "blocked_no_durable_proof",
    "not_needed", "store_size", "size_before", "size_after",
}
EXT = r"(?:py|md|json|jsonl|yml|yaml|toml)"
FILELINE = re.compile(
    r"[\w./-]+\." + EXT + r":\d+(?:-\d+)?(?:,\s*\d+(?:-\d+)?)*"
)
BACKTICK = re.compile(r"`([^`]*)`")
NUMBER = re.compile(r"(?<![\w.\-/#])\d+(?:[,.]\d+)*")
REQ = re.compile(r"REQ-(?:W13-)?(\d{3})((?:\s*,\s*\d{3})*)")
REFMASK = [
    re.compile(r"REQ-(?:W13-)?\d{3}(?:\s*,\s*\d{3})*"),
    re.compile(r"(?i)\b(?:design\s+)?(?:section|§)\s*\d+(?:\.\d+)*"),
    re.compile(r"(?i)\bdesign\s+\d+(?:\.\d+)+"),
    re.compile(r"(?i)\bopen question\s+\d+"),
    re.compile(r"\b[A-Z]{1,3}-\d+\b"),
]
VAGUE = re.compile(
    r"\b(?:appropriate(?:ly)?|as needed|properly|adequate(?:ly)?|"
    r"should consider|might|various|best practices?|industry[- ]standard)\b|\betc\.",
    re.I,
)
MARK = re.compile(r"^\s*(?:[-*]|\d+\.)\s+")


def is_func(tok: str) -> bool:
    t = tok.strip()
    if not t or t in EXCL or t.startswith("self."):
        return False
    if "(" in t or t.startswith("test_"):
        return True
    if re.fullmatch(r"[A-Za-z_]\w*\.[a-z_]\w*", t) and not re.search(r"\." + EXT + "$", t):
        return True
    if re.fullmatch(r"_?[a-z][a-z0-9]*(?:_[a-z0-9]+)+", t):
        return True
    return bool(re.fullmatch(r"_[a-z]\w*", t))


def parse(text: str):
    """Return (h2 headings, definition-ids, units). Units = substantive statements."""
    blocks, h2, in_code, seen_h2 = [], [], False, False
    cur, prev_table = None, False
    for raw in text.splitlines():
        s = raw.rstrip()
        if s.strip().startswith("```"):
            in_code, cur, prev_table = not in_code, None, False
            continue
        if in_code:
            continue
        if s.startswith("#"):
            if s.startswith("## "):
                h2.append(s)
                seen_h2 = True
            cur, prev_table = None, False
            continue
        if not s.strip():
            cur, prev_table = None, False
            continue
        if not seen_h2:  # preamble / metadata before the first H2
            continue
        if s.lstrip().startswith("|"):
            cells = [c.strip() for c in s.strip().strip("|").split("|")]
            sep = all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c)
            if not prev_table or sep:  # header row or separator row
                prev_table, cur = True, None
                continue
            blocks.append(("row", " ; ".join(c for c in cells if c)))
            cur = None
            continue
        prev_table = False
        body = s.replace("**", "")
        if MARK.match(body) or cur is None:
            cur = [MARK.sub("", body).strip()]
            blocks.append(("para", cur))
        else:
            cur.append(body.strip())
    units, defs = [], set()
    for kind, content in blocks:
        t = content if kind == "row" else " ".join(content)
        m = re.match(r"REQ-(?:W13-)?(\d{3})\b", t)
        if m:
            defs.add(m.group(1))
        if kind == "row":
            units.append((t, True))
        else:
            hold = {}
            masked = BACKTICK.sub(lambda mm: mm.group(0).replace(".", "\u0001"), t)
            for ab in ("e.g.", "i.e.", "etc.", "vs."):
                masked = masked.replace(ab, ab.replace(".", "\u0001"))
            for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z`(\[\"*])", masked):
                if sent.strip():
                    units.append((sent.replace("\u0001", "."), False))
    return h2, defs, units


def strip_refs(t: str) -> str:
    for rx in REFMASK:
        t = rx.sub(" ", t)
    return t


def indicators(t: str):
    """Disjoint concrete indicators in one unit: fileline, func, entity, num."""
    t = strip_refs(t)
    # count continuation ranges ("a.py:1-2, 5-6") as extra refs
    fl = sum(1 + m.group(0).count(",") for m in FILELINE.finditer(t))
    t = FILELINE.sub(" ", t)
    func = ent = 0
    num = 0
    for tok in BACKTICK.findall(t):
        tk = tok.strip()
        if not tk:
            continue
        if re.fullmatch(r"\d+(?:-\d+)+", tk):
            fl += 1
        elif re.fullmatch(r"\d+(?:[,.]\d+)*", tk):
            num += 1
        elif is_func(tk):
            func += 1
        else:
            ent += 1
    t = BACKTICK.sub(" ", t)
    num += len(NUMBER.findall(t))
    return {"fileline": fl, "func": func, "entity": ent, "num": num}


def is_claim(t: str) -> bool:
    ind = indicators(t)
    return bool(
        ind["fileline"] or ind["func"] or ind["num"] or re.search(r"\bMUST\b", t)
    )


def dc_refs(units, h2, defs, raw_blocks_text):
    secs = {m.group(1) for m in (re.match(r"## (\d+)\.", h) for h in h2) if m}
    rows = []
    for t, _ in units:
        # REQ references (definition occurrence at block start is not a reference)
        body = t
        if re.match(r"REQ-(?:W13-)?\d{3}\b", t):
            body = REQ.sub("", t, count=1)
        for m in REQ.finditer(body):
            ids = [m.group(1)] + re.findall(r"\d{3}", m.group(2))
            for i in ids:
                rows.append(("req", f"REQ-{i}", i in defs, False))
        ext_sentence = bool(re.search(r"(?i)design", t))
        for m in re.finditer(r"(?i)\b(design\s+)?(?:section|§)\s*(\d+(?:\.\d+)*)", t):
            ext = bool(m.group(1)) or ext_sentence
            num = m.group(2)
            ok = (num in secs) if "." not in num else False
            rows.append(("section", m.group(0), ok, ext))
        for m in re.finditer(r"(?i)\bdesign\s+(\d+(?:\.\d+)+)", t):
            if not re.search(r"(?i)design\s+(?:section|§)", m.group(0)):
                rows.append(("design-num", m.group(0), False, True))
        for m in re.finditer(r"(?i)\bopen question\s+\d+", t):
            rows.append(("seed-brief", m.group(0), False, True))
        # "See below" points at the next paragraph of the same document
        # (variant-B line 37 -> "Why claimed is never dropped", line 39): resolved, checked by hand.
        for m in re.finditer(r"(?i)\bsee (?:below|above)\b", t):
            rows.append(("see-below", m.group(0), True, False))
        for m in re.finditer(r"Change\s+#\d+", t):
            rows.append(("change", m.group(0), False, False))
    return rows


def main():
    out, results = {}, {}
    for v in VARIANTS:
        text = (BLIND / f"{v}.md").read_text()
        h2, defs, units = parse(text)
        claims = [t for t, _ in units if is_claim(t)]
        ind = {"fileline": 0, "func": 0, "entity": 0, "num": 0}
        for t, _ in units:
            for k, n in indicators(t).items():
                ind[k] += n
        concrete = sum(ind.values())
        vague_hits = [m.group(0) for t, _ in units for m in VAGUE.finditer(t)]
        vague = len(vague_hits)
        rows = dc_refs(units, h2, defs, text)
        internal = [r for r in rows if not r[3]]
        external = [r for r in rows if r[3]]
        resolved = sum(1 for r in internal if r[2])
        results[v] = dict(
            h2=len(h2), units=len(units), claims=len(claims), ind=ind,
            concrete=concrete, vague=vague, vague_hits=vague_hits,
            req_defs=sorted(defs), dc_internal=len(internal), dc_resolved=resolved,
            dc_external_excluded=len(external),
            dc_rows=rows, h2_list=h2,
        )
    max_h2 = max(r["h2"] for r in results.values())
    final = {}
    for v in VARIANTS:
        r, m = results[v], MANUAL[v]
        RC = m["rc_covered"] / RC_TOTAL
        IC = 1 - m["contradictions"] / r["claims"]
        SR = r["concrete"] / (r["concrete"] + r["vague"])
        DC = (r["dc_resolved"] / r["dc_internal"]) if r["dc_internal"] else 1.0
        SC = r["h2"] / max_h2
        q = 0.30 * RC + 0.25 * IC + 0.15 * SR + 0.15 * DC + 0.15 * SC
        final[v] = {k: round(x, 4) for k, x in
                    dict(RC=RC, IC=IC, SR=SR, DC=DC, SC=SC, quant_score=q).items()}
        print(f"=== {v} ===")
        print(f" H2 headings: {r['h2']} (max {max_h2}) -> SC {SC:.4f}")
        for h in r["h2_list"]:
            print("   ", h)
        print(f" statement units: {r['units']}; scorable claims: {r['claims']}; "
              f"contradictions (manual): {m['contradictions']} -> IC {IC:.4f}")
        print(f" concrete indicators: {r['ind']} total {r['concrete']}")
        print(f" vague indicators: {r['vague']} {r['vague_hits']} -> SR {SR:.4f}")
        print(f" REQ definitions: {r['req_defs']}")
        print(f" DC internal refs: {r['dc_internal']} resolved {r['dc_resolved']}; "
              f"external/other-document refs excluded: {r['dc_external_excluded']} -> DC {DC:.4f}")
        for kind, ref, ok, ext in r["dc_rows"]:
            print(f"    {kind:10s} {ref!r:34s} resolved={ok} external={ext}")
        print(f" RC covered {m['rc_covered']}/{RC_TOTAL} -> RC {RC:.4f}")
        print(" scores:", final[v])
    print("JSON", json.dumps(final))


main()
~~~~
