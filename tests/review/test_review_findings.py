"""findings-v1 / fixmap-v1 parsing and the anchor, fingerprint and cluster rules (PN1, C4-C5)."""

from __future__ import annotations

import difflib
import json

import pytest

from superclaude.cli.review import findings as fnd
from superclaude.cli.review import findings_v2 as fv2
from superclaude.cli.review import ledger_files as files

DOC = """# Title

## 1. Purpose

Intro text for the document.

## 2. Requirements

- **FR-1 Alpha.** The worker sends a request and waits at most
  10 seconds for a response from the endpoint.
- **FR-2 Beta.** A failed attempt is retried at most 5 times.

## 3. Operations

Retry the delivery up to 8 times with backoff, then mark it failed.
"""


def line(**kw):
    base = {
        "id": "F1",
        "severity": "CRITICAL",
        "blocking": True,
        "category": "contradiction",
        "anchor": "A failed attempt is retried at most 5 times",
        "refs": ["FR-2"],
        "claim": "c",
    }
    base.update(kw)
    return json.dumps(base)


def report(*lines, heading="## Findings block", info="findings-v1"):
    body = "\n".join(lines)
    return f"review: 1 of 3\n\nbody text\n\n{heading}\n\n```{info}\n{body}\n```\n"


# --- C4.1 -------------------------------------------------------------------


def test_parse_good_block():
    r = fnd.parse_block(report(line(), line(id="F2", severity="MINOR", blocking=False)))
    assert r["ok"] is True and r["errors"] == []
    assert [f["id"] for f in r["findings"]] == ["F1", "F2"]
    assert r["priors"] == []


def test_empty_block_means_no_findings():
    r = fnd.parse_block(report())
    assert r["ok"] is True and r["findings"] == []


def test_unclosed_findings_block_is_invalid_even_when_empty():
    """Review finding (Augment): a truncated report must not read as a clean empty block."""
    text = "review\n\n## Findings block\n\n```findings-v1\n"
    res = fnd.parse_block(text)
    assert res["ok"] is False and res["findings"] == []
    assert "not closed" in res["errors"][-1]["msg"]
    # the same block, closed, is the legitimate "no findings" report
    assert fnd.parse_block(text + "```\n")["ok"] is True


def test_unclosed_block_keeps_the_complete_lines_but_is_invalid():
    text = "review\n\n## Findings block\n\n```findings-v1\n" + line() + "\n"
    res = fnd.parse_block(text)
    assert res["ok"] is False and len(res["findings"]) == 1


def test_unclosed_fixmap_block_is_invalid():
    text = (
        '## Fix map\n\n```fixmap-v1\n{"id": "L1", "action": "applied", "reason": "r"}\n'
    )
    res = fnd.parse_fixmap(text)
    assert res["ok"] is False and len(res["items"]) == 1
    assert "not closed" in res["errors"][-1]["msg"]
    assert fnd.parse_fixmap(text + "```\n")["ok"] is True


def test_missing_heading_and_missing_block():
    assert fnd.parse_block("review: 1 of 3\nnothing here\n")["ok"] is False
    r = fnd.parse_block("review: 1 of 3\n\n## Findings block\n\nno fence\n")
    assert r["ok"] is False and r["findings"] == []
    r = fnd.parse_block(report(line(), info="json"))
    assert r["ok"] is False


def test_bad_json_line_keeps_good_lines():
    r = fnd.parse_block(report(line(), "{not json", line(id="F3")))
    assert r["ok"] is False
    assert [f["id"] for f in r["findings"]] == ["F1", "F3"]
    assert (
        len(r["errors"]) == 1 and "line" in r["errors"][0] and "msg" in r["errors"][0]
    )


def test_minor_blocking_is_an_error():
    r = fnd.parse_block(report(line(severity="MINOR", blocking=True)))
    assert r["ok"] is False and r["findings"] == []
    assert any("MINOR" in e["msg"] for e in r["errors"])


def test_field_validation():
    assert fnd.parse_block(report(line(anchor="short")))["ok"] is False  # < 12 chars
    assert fnd.parse_block(report(line(anchor="x" * 201)))["ok"] is False
    assert fnd.parse_block(report(line(category="weird")))["ok"] is False
    assert fnd.parse_block(report(line(severity="HIGH")))["ok"] is False
    assert fnd.parse_block(report(line(refs=["a"] * 9)))["ok"] is False
    assert fnd.parse_block(report(line(claim="x" * 301)))["ok"] is False
    assert fnd.parse_block(report(line(id="bad id")))["ok"] is False
    assert fnd.parse_block(report(line(), line()))["ok"] is False  # duplicate id
    assert fnd.parse_block(report(line(blocking="yes")))["ok"] is False
    ok = fnd.parse_block(report(line(anchor2="  another   quote here  ")))
    assert ok["ok"] is True


def test_last_of_two_blocks_wins():
    text = report(line(id="A1")) + "\n" + "```findings-v1\n" + line(id="B1") + "\n```\n"
    r = fnd.parse_block(text)
    assert [f["id"] for f in r["findings"]] == ["B1"]
    assert r["ok"] is False and any("more than one" in e["msg"] for e in r["errors"])


def test_prior_lines():
    prior = json.dumps({"prior": "L3", "status": "resolved"})
    r = fnd.parse_block(
        report(line(), prior, json.dumps({"prior": "L4", "status": "open"}))
    )
    assert r["ok"] is True
    assert r["priors"] == [
        {"prior": "L3", "status": "resolved"},
        {"prior": "L4", "status": "open"},
    ]
    bad = fnd.parse_block(report(json.dumps({"prior": "L3", "status": "maybe"})))
    assert bad["ok"] is False


# --- C4.2 -------------------------------------------------------------------


def test_parse_fixmap_block():
    items = [
        {"id": "L1", "action": "applied", "reason": "r"},
        {"id": "L2", "action": "rejected", "reason": "no"},
    ]
    text = (
        "Done.\n\n## Fix map\n\n```fixmap-v1\n"
        + "\n".join(json.dumps(i) for i in items)
        + "\n```\n"
    )
    r = fnd.parse_fixmap(text)
    assert r["ok"] is True and r["items"] == items


def test_fixmap_table_fallback():
    text = "| id | action |\n|---|---|\n| F1 | Applied in 2.1 |\n| F2 | rejected: no |\n| **F3** | applied |\n"
    r = fnd.parse_fixmap(text)
    assert r["ok"] is False
    assert [i["id"] for i in r["items"]] == ["F1", "F3"]
    assert all(i["action"] == "applied" for i in r["items"])


def test_fixmap_bad_action_is_an_error():
    text = '## Fix map\n\n```fixmap-v1\n{"id": "L1", "action": "maybe", "reason": "r"}\n{"id": "L2", "action": "applied", "reason": "r"}\n```\n'
    r = fnd.parse_fixmap(text)
    assert r["ok"] is False and [i["id"] for i in r["items"]] == ["L2"]


# --- C5 ---------------------------------------------------------------------


def test_flat_and_locate_across_a_line_wrap():
    assert fnd.flat("a  b\n c") == "a b c"
    spans = fnd.locate(DOC, "waits at most 10 seconds for a response")
    assert spans == [(8, 10)]
    assert fnd.locate(DOC, "no such text anywhere") == []
    assert fnd.locate(DOC, "") == []
    two = fnd.locate("x line\nx line\n", "x line")
    assert two == [(0, 1), (1, 2)]


def test_section_of():
    lines = DOC.splitlines()
    assert fnd.section_of(DOC, 0) == "top" or fnd.section_of(DOC, 0) == "title"
    assert fnd.section_of(DOC, lines.index("Intro text for the document.")) == "1"
    assert fnd.section_of(DOC, 9) == "2"
    text = "Preface\n\n## Open Questions (v2)\n\nbody\n\n### 3.2.1 Deep\n\nbody\n"
    assert fnd.section_of(text, 4) == "open-questions-v2-"
    assert fnd.section_of(text, 7) == "3.2.1"
    assert fnd.section_of("no heading at all\n", 0) == "top"


def test_refs_norm():
    f = {
        "anchor": "see ac-0.4 and AC-1.2.",
        "anchor2": "P1 and SHA-256 and WC-4",
        "claim": "FR-2 conflicts",
        "refs": ["5.1", "fr-9", "AC-0.4"],
    }
    got = fnd.refs_norm(f)
    assert got == sorted(set(got))
    assert "SHA-256" not in got
    assert {"5.1", "AC-0.4", "AC-1.2", "P1", "WC-4", "FR-2"} <= set(got)
    assert "FR-9" not in got  # lower-case ids are not matches


def test_annotate_and_fingerprint_stable_when_only_claim_wording_changes():
    a = fnd.annotate(json.loads(line(claim="first wording")), DOC)
    b = fnd.annotate(json.loads(line(claim="a completely different wording")), DOC)
    assert a["fp"] == b["fp"] and len(a["fp"]) == 16
    assert a["span"] is not None and a["anchor_status"] == "found"
    c = fnd.annotate(json.loads(line(refs=["FR-9"])), DOC)
    assert c["fp"] != a["fp"]
    m = fnd.annotate(json.loads(line(anchor="text that is not in the document")), DOC)
    assert m["anchor_status"] == "missing" and m["span"] is None
    assert m["fp"] == fnd.fingerprint("none", m["refs_norm"])


def test_anchor_ambiguous_flag():
    d = "alpha beta gamma delta\n\nalpha beta gamma delta\n"
    a = fnd.annotate(json.loads(line(anchor="alpha beta gamma delta", refs=[])), d)
    assert a["anchor_ambiguous"] is True and a["span"] == (0, 1)


def _no_anchor_line(**kw):
    obj = json.loads(line(**kw))
    del obj["anchor"]
    return json.dumps(obj)


CITATION = {"role": "spec", "path": "docs/a.md", "line_start": 3, "line_end": 4}


def test_core_finding_may_omit_the_anchor_when_a_citation_validates():
    """Grading rule 1: a findings-v1 line with citations and no anchor parses as ok."""
    r = fnd.parse_block(report(_no_anchor_line(citations=[CITATION])))
    assert r["ok"] is True and r["errors"] == []
    assert "anchor" not in r["findings"][0]


def test_core_finding_rejects_a_bad_citation_or_no_anchor_and_no_citation():
    bad_path = dict(CITATION, path="../x.md")
    bad_range = dict(CITATION, line_start=5, line_end=4)
    for cit in (bad_path, bad_range):
        r = fnd.parse_block(report(_no_anchor_line(citations=[cit])))
        assert r["ok"] is False
        assert r["errors"][0]["msg"] == fnd.check_citation_shape(cit)
    assert fnd.check_citation_shape(bad_path) == "citation path must be repo-relative"
    neither = fnd.parse_block(report(_no_anchor_line()))
    assert neither["ok"] is False
    assert neither["errors"][0]["msg"] == "a finding needs an anchor or citations"
    # v2 gives the same message for the same line
    from superclaude.cli.review import findings_v2 as fv2

    assert (
        fv2.check_finding(json.loads(_no_anchor_line()), set())
        == "a finding needs an anchor or citations"
    )
    from superclaude.cli.review import cluster

    assert cluster.check_citation_shape is fnd.check_citation_shape
    assert fv2.ROLES is fnd.ROLES


def test_annotate_tolerates_a_finding_with_no_anchor():
    a = fnd.annotate(json.loads(_no_anchor_line(citations=[CITATION], refs=[])), DOC)
    assert a["anchor_status"] == "no-anchor"
    assert a["span"] is None and a["span2"] is None and a["section"] == "none"
    assert a["fp"] == fnd.fingerprint("none", a["refs_norm"])


def test_same_defect_within_and_beyond_three_lines():
    def mk(start, refs, fp="x"):
        return {"fp": fp, "span": (start, start + 1), "span2": None, "refs_norm": refs}

    assert fnd.same_defect(mk(10, ["A-1"], "p"), mk(10, ["A-1"], "q"))
    assert fnd.same_defect(
        mk(10, ["A-1"], "p"), mk(14, ["A-1"], "q")
    )  # 10..11 and 14..15: 14 <= 11 + 3
    assert not fnd.same_defect(mk(10, ["A-1"], "p"), mk(15, ["A-1"], "q"))
    assert not fnd.same_defect(
        mk(10, ["A-1"], "p"), mk(10, ["B-2"], "q")
    )  # near but different refs
    assert fnd.same_defect(mk(10, [], "p"), mk(11, [], "q"))  # both empty
    assert not fnd.same_defect(mk(10, [], "p"), mk(11, ["A-1"], "q"))
    assert fnd.same_defect(
        mk(10, ["A-1"], "same"), mk(90, ["B-2"], "same")
    )  # same fingerprint
    far = {"fp": "p", "span": (50, 51), "span2": (11, 12), "refs_norm": ["A-1"]}
    assert fnd.same_defect(mk(10, ["A-1"], "q"), far)  # anchor2 counts


def test_clusters_are_deterministic_and_complete():
    found = []
    for i, (anchor, refs) in enumerate(
        [
            ("A failed attempt is retried at most 5 times", ["FR-2"]),
            ("Intro text for the document.", ["FR-2"]),
            ("waits at most 10 seconds for a response", ["FR-1"]),
            ("A failed attempt is retried at most 5 times", ["FR-2"]),
        ]
    ):
        found.append(
            fnd.annotate(
                {
                    "id": f"F{i}",
                    "severity": "MAJOR",
                    "blocking": True,
                    "category": "other",
                    "anchor": anchor,
                    "refs": refs,
                    "claim": "c",
                },
                DOC,
            )
        )
    c1 = fnd.cluster(found)
    c2 = fnd.cluster(found)
    assert [[f["id"] for f in c] for c in c1] == [[f["id"] for f in c] for c in c2]
    assert sum(len(c) for c in c1) == 4
    assert [f["id"] for f in c1[0]] == ["F0", "F3"]
    assert [[f["id"] for f in c] for c in c1][1:] == [["F1"], ["F2"]]


def test_map_span_and_hunks_touch():
    old = ["a", "b", "c", "d", "e", "f"]
    new = ["a", "b", "X", "Y", "d", "e", "f", "g"]
    ops = difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes()
    assert fnd.map_span((0, 2), ops) == (0, 2)
    assert fnd.map_span((3, 5), ops) == (4, 6)
    assert fnd.map_span((2, 3), ops) == (
        2,
        3,
    )  # replaced line maps to the start of its new range
    assert fnd.hunks_touch((2, 3), ops) is True
    assert fnd.hunks_touch((0, 2), ops) is False
    assert fnd.hunks_touch((3, 5), ops) is False
    assert (
        fnd.hunks_touch((4, 6), ops) is True
    )  # the zero-width insert at the end of the text touches a span ending there
    ins = difflib.SequenceMatcher(
        None, ["a", "b"], ["a", "N", "b"], autojunk=False
    ).get_opcodes()
    assert (
        fnd.hunks_touch((0, 1), ins) is True
    )  # zero-width hunk at p=1 touches spans with start <= 1 <= end
    assert fnd.hunks_touch((1, 2), ins) is True
    assert fnd.hunks_touch((2, 3), ins) is False


def test_shared_fingerprint_without_refs_is_not_one_defect():
    # No refs: the fingerprint is the section alone, so two far-apart findings must not merge on it.
    a = {"fp": "sec", "span": (10, 11), "span2": None, "refs_norm": []}
    b = {"fp": "sec", "span": (40, 41), "span2": None, "refs_norm": []}
    assert not fnd.same_defect(a, b)
    assert fnd.same_defect(a, dict(b, span=(12, 12)))  # still merged when near


@pytest.mark.parametrize("sep", ["\x0c", "\u2028", "\r"])
def test_locate_counts_lines_like_splitlines(sep):
    text = f"first{sep}second\nthe quoted words here\n"
    ((start, end),) = fnd.locate(text, "the quoted words here")
    assert text.splitlines()[start:end] == ["the quoted words here"]


def test_locate_spans_are_unchanged_for_newline_and_crlf():
    for nl in ("\n", "\r\n"):
        assert fnd.locate(
            nl.join(["a", "b", "the quoted words", "c"]), "the quoted words"
        ) == [(2, 3)]


def test_unusual_line_breaks_cannot_turn_a_missing_block_into_a_clean_one():
    tail = "```findings-v1\n```\n\n## Findings block\n"
    assert fnd.parse_block("intro\n" + tail)["ok"] is False
    assert fnd.parse_block("intro" + "\u2028" * 4 + "\n" + tail)["ok"] is False


@pytest.mark.parametrize(
    ("path_b", "span_b", "same"),
    [
        ("src/b.py", (9, 10), False),  # same lines, other file
        ("src/a.py", (12, 13), True),  # nearby lines, same file
    ],
)
def test_same_defect_compares_the_file_before_the_lines(path_b, span_b, same):
    a = {
        "path": "src/a.py",
        "span": (9, 10),
        "span2": None,
        "fp": None,
        "refs_norm": [],
    }
    b = {"path": path_b, "span": span_b, "span2": None, "fp": None, "refs_norm": []}
    assert fnd.same_defect(a, b) is same


def test_same_defect_ignores_fingerprint_and_ids_when_paths_are_known():
    a = {"path": "a.py", "span": (0, 1), "fp": "f", "refs_norm": ["UTF-8"]}
    assert not fnd.same_defect(a, dict(a, path="b.py"))
    assert not fnd.same_defect(a, dict(a, span=(50, 51)))
    assert fnd.same_defect(a, dict(a, fp="g", refs_norm=[]))
    assert not fnd.same_defect(dict(a, path=None), dict(a, path=None))
    assert not fnd.same_defect(a, dict(a, span=None))


def test_second_location_never_joins_two_groups():
    def at(fid, path, span, path2=None, span2=None):
        return {
            "id": fid,
            "path": path,
            "span": span,
            "path2": path2,
            "span2": span2,
            "refs_norm": [],
        }

    groups = fnd.cluster(
        [
            at("X", "a.py", (0, 1), "b.py", (40, 41)),
            at("Y", "a.py", (1, 2)),
            at("Z", "b.py", (40, 41)),
        ]
    )
    assert [[f["id"] for f in g] for g in groups] == [["X", "Y"], ["Z"]]


def _bound(texts, anchor=None, citations=None, **extra):
    finding = {"id": "F1", "claim": "c", **extra}
    if anchor is not None:
        finding["anchor"] = anchor
    if citations is not None:
        finding["citations"] = citations
    return files.bind(finding, texts)


def _cite(path, start, end=None, quote=None):
    out = {
        "role": "source",
        "path": path,
        "line_start": start,
        "line_end": end or start,
    }
    return {**out, "quote": quote} if quote else out


ONCE = "only once in file a"
TWICE = "twice in file a here"
BOTH = "present in both files"
TEXTS = {
    "src/a.py": f"{ONCE}\n{TWICE}\n\n{TWICE}\n{BOTH}\n",
    "src/b.py": f"other line in b\n{BOTH}\n",
}


@pytest.mark.parametrize(
    ("anchor", "citations", "path", "span"),
    [
        (ONCE, None, "src/a.py", (0, 1)),  # one copy
        (TWICE, [_cite("src/a.py", 4)], "src/a.py", (3, 4)),  # one overlapping citation
        (TWICE, None, "src/a.py", None),  # several copies, one file
        (BOTH, None, None, None),  # several copies, several files
        ("quote found nowhere", [_cite("src/b.py", 1)], "src/b.py", None),
        ("quote found nowhere", None, None, None),
        (None, [_cite("src/b.py", 2, quote=BOTH)], "src/b.py", (1, 2)),
        (None, [_cite("src/b.py", 2)], "src/b.py", None),  # citation without a quote
        (None, [_cite("src/b.py", 1, quote=BOTH)], None, None),  # quote check fails
        (None, [_cite("src/a.py", 1), _cite("src/b.py", 1)], None, None),
        (None, [_cite("elsewhere.py", 1)], None, None),
        (None, [_cite("./src//b.py", 2, quote=BOTH)], "src/b.py", (1, 2)),
    ],
)
def test_binding_cases(anchor, citations, path, span):
    out = _bound(TEXTS, anchor, citations, path="evil.py", path2="x", quote="x" * 20)
    assert (out["path"], out["span"], out["fp"]) == (path, span, None)
    assert out["path2"] is None
    assert out["quote"] == (anchor or (citations[0].get("quote")))


def test_binding_second_quote_needs_one_copy():
    out = _bound(TEXTS, ONCE, anchor2="other line in b")
    assert (out["path2"], out["span2"]) == ("src/b.py", (0, 1))
    assert _bound(TEXTS, ONCE, anchor2=BOTH)["path2"] is None


def test_binding_reads_the_listed_text_not_the_working_tree():
    listed = {"README.md": "a line that the real readme lacks\n"}
    cit = _cite("README.md", 1, quote="a line that the real readme lacks")
    assert _bound(listed, citations=[cit])["span"] == (0, 1)


def test_citation_picks_the_right_neighbouring_line():
    texts = {"a.py": "x\nsame line of code here\nsame line of code here\n"}
    out = _bound(texts, "same line of code here", [_cite("a.py", 3)])
    assert out["span"] == (2, 3)


def test_two_cited_copies_stay_unlocated():
    out = _bound(TEXTS, BOTH, [_cite("src/a.py", 5), _cite("src/b.py", 2)])
    assert (out["path"], out["span"]) == (None, None)


# --- reflect's extension (issue 1043) ---------------------------------------

REFLECT_ONLY = [  # (the name refused, the line's keys, more keys findings-v2 needs)
    ("deviation_class", {"deviation_class": "drift"}, {}),
    ("reflect_category", {"reflect_category": "contradiction"}, {}),
    ("lens 'reflect-pre'", {"lens": "reflect-pre"}, {}),
    ("lens 'reflect-post'", {"lens": "reflect-post"}, {"deviation_class": "none"}),
]


@pytest.mark.parametrize(("name", "keys", "more"), REFLECT_ONLY)
def test_a_v1_block_carrying_a_reflect_only_field_is_rejected(name, keys, more):
    res = fnd.parse_block(report(line(**keys)))
    assert res["findings"] == []
    assert res["errors"][0]["msg"] == f"{name} is only allowed in a findings-v2 block"
    assert fv2.parse_block(report(line(**keys, **more), info="findings-v2"))["ok"]


def test_the_refusal_samples_cover_the_extension_table():
    (ext,) = fnd.EXTENSIONS.values()
    names = {*ext.fields, *(f"lens '{lens}'" for lens in ext.lenses)}
    assert {name for name, *_ in REFLECT_ONLY} == names


LENS = "lens must be spec or decide"
ROWS = "coverage_rows must be a list of strings"
CLASS = "deviation_class is only allowed in a findings-v2 block"


@pytest.mark.parametrize(("keys", "message"), [
    ({"lens": "post"}, LENS), ({"lens": []}, LENS),
    ({"coverage_rows": "R1"}, ROWS), ({"coverage_rows": [1]}, ROWS),
    ({"refs": None}, "refs must be a list of at most 8 strings"),
    ({"claim": 5, "lens": "post"}, "claim must be a string"),
    ({"deviation_class": "x", "lens": "post"}, CLASS),
])  # fmt: skip
def test_new_core_checks_run_last_and_free_the_id(keys, message):
    res = fnd.parse_block(report(line(**keys), line()))
    assert [e["msg"] for e in res["errors"]] == [message]
    assert [f["id"] for f in res["findings"]] == ["F1"]


def test_null_reflect_fields_are_absent_in_the_core():
    keys = ("deviation_class", "reflect_category", "lens", "coverage_rows")
    assert fnd.parse_block(report(line(**dict.fromkeys(keys))))["ok"]
