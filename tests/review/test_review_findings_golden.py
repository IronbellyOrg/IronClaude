"""Golden results of both findings parsers and the card converter, recorded before issue 1043."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from superclaude.cli.review import card_convert as cc
from superclaude.cli.review import findings as fnd
from superclaude.cli.review import findings_v2 as fv2

# fmt: off
CARDS = Path(__file__).parent / "fixtures" / "reflect_cards"
PLAN, SPEC = ".dev/tasks/to-do/TASK-X/TASK-X.md", ".dev/tasks/to-do/TASK-X/source.md"
ANCHOR = "0123456789ab"
CIT = {"role": "plan", "path": "plan.md", "line_start": 1, "line_end": 2}


def obj(fid="F1", **changes):
    base = {"id": fid, "severity": "MAJOR", "blocking": True, "category": "other"}
    return {**base, "anchor": ANCHOR, "claim": "c", **changes}


def block(info, *lines, closed=True):
    """The fence opens on line 3, so the first body line is line 4."""
    body = "".join(f"{x if isinstance(x, str) else json.dumps(x)}\n" for x in lines)
    return f"## Findings block\n\n```{info}\n{body}" + ("```\n" if closed else "")


def kept(*objs):
    return [{**o, "refs": o.get("refs", [])} for o in objs]


BAD_JSON = (5, "not valid JSON: Expecting property name enclosed in double quotes")
NOT_OBJECT = (5, "a line must be a JSON object")
UNCLOSED = "the {} block is not closed: the {} ends inside it (truncated)"
NO_COVERAGE = "an empty block is complete only with a coverage observation for every assigned row"
EXTRA = obj(repeat_of="1:L1", regraded_of="1:L2")
TWO = block("{}", obj()) + block("{}", obj("F2")).split("\n\n", 1)[1]
PRIORS = [{"prior": "L3", "status": "open", "x": 1}, {"prior": "L4", "status": "no"}]
# name: (text with "{}" as the fence label, kept findings, [(line, message)], truncated)
SHARED = {
    "good": (block("{}", obj()), kept(obj()), [], False),
    "extra keys, no refs": (block("{}", EXTRA), kept(EXTRA), [], False),
    "no heading": ("text\n", [], [(0, "heading '## Findings block' is missing")], False),
    "no fence": ("## Findings block\n", [],
                 [(0, "no fenced block with info string {} after the heading")], False),
    "two blocks": (TWO, kept(obj("F2")), [(6, "more than one {} block; the last one is used")], False),
    "unclosed": (block("{}", obj(), "{bad", closed=False), kept(obj()),
                 [(3, "UNCLOSED"), BAD_JSON], True),
    "partial": (block("{}", obj(), "[]", obj("F2")), kept(obj(), obj("F2")), [NOT_OBJECT], False),
}


def fill(errors, info, noun):
    out = [(n, UNCLOSED.format(info, noun) if m == "UNCLOSED" else m) for n, m in errors]
    return [{"line": n, "msg": m.replace("{}", info)} for n, m in out]


def core(found, errors, priors=()):
    return {"ok": not errors, "findings": found, "priors": list(priors), "errors": errors}


def reflect(found, state, errors):
    return {"ok": state == "complete", "state": state, "findings": found, "errors": errors}


@pytest.mark.parametrize("name", SHARED)
def test_shared_cases(name):
    text, found, errors, truncated = SHARED[name]
    v1, v2 = fill(errors, "findings-v1", "report"), fill(errors, "findings-v2", "text")
    state = "truncated" if truncated else "invalid" if errors else "complete"
    assert fnd.parse_block(text.replace("{}", "findings-v1")) == core(found, v1)
    got = fv2.parse_block(text.replace("{}", "findings-v2"))
    assert got == reflect(found, state, v2)


def test_core_prior_lines_optional_parts_and_empty_block():
    msg = "prior line needs a prior id and status resolved, open or regressed"
    errors, priors = [{"line": 5, "msg": msg}], [{"prior": "L3", "status": "open"}]
    assert fnd.parse_block(block("findings-v1", *PRIORS)) == core([], errors, priors)
    full = obj(citations=[CIT], lens="spec", coverage_rows=["R1"])
    assert fnd.parse_block(block("findings-v1", full)) == core(kept(full), [])
    assert fnd.parse_block(block("findings-v1")) == core([], [])
    msg = "findings-v2 does not accept prior lines"
    want = reflect([], "invalid", [{"line": n, "msg": msg} for n in (4, 5)])
    assert fv2.parse_block(block("findings-v2", *PRIORS)) == want


@pytest.mark.parametrize(("assigned", "observed", "complete"), [
    (None, [], False), (["R1", "R2"], ["R1"], False), (["R1"], ["R1"], True)])
def test_reflect_empty_block(assigned, observed, complete):
    got = fv2.parse_block(block("findings-v2"), assigned_rows=assigned, observed_rows=observed)
    errors = [] if complete else [{"line": 3, "msg": NO_COVERAGE}]
    assert got == reflect([], "complete" if complete else "invalid", errors)


DROP = object()
BAD_CIT = [{**CIT, "path": "../x"}]
ID = "id must match ^[A-Za-z0-9][A-Za-z0-9._-]{0,15}$"
SHORT = "{} must have at least 12 characters after whitespace flattening"
# Each step of a ladder: (the message reported now, the key to repair, its new value).
IDENTITY = [
    (ID, "id", "F0"),
    ("duplicate id 'F0'", "id", "F1"),
    ("severity must be CRITICAL, MAJOR or MINOR", "severity", "MINOR"),
    ("blocking must be a boolean", "blocking", True),
    ("a MINOR finding cannot be blocking", "severity", "MAJOR"),
    ("category is not one of the allowed values", "category", "other"),
]
CLAIM = ("claim must be a string", "claim", "c")
REFS = ("refs must be a list of at most 8 strings", "refs", [])
EVIDENCE = [
    ("citation path must be repo-relative", "citations", [CIT]),
    (SHORT.format("anchor"), "anchor", ANCHOR),
    (SHORT.format("anchor2"), "anchor2", ANCHOR),
]
CLASSES = "authorized, necessary, drift, regression or none"
REFLECT_ONLY = [
    ("lens must be spec, reflect-pre, reflect-post or decide", "lens", "reflect-post"),
    ("deviation_class is required when the lens is reflect-post", "deviation_class", "x"),
    (f"deviation_class must be {CLASSES}", "deviation_class", "drift"),
    ("reflect_category is not one of the allowed values", "reflect_category", DROP),
    ("coverage_rows must be a list of strings", "coverage_rows", []),
]
WRONG = dict(id="", severity="x", blocking="x", category="x", claim=5, refs="x",
             citations=BAD_CIT, anchor="short", anchor2="short")


def climb(module, info, line, steps):
    """Repair one fault at a time; each parse must report exactly the next message."""
    for message, key, value in [*steps, (None, None, None)]:
        errors = module.parse_block(block(info, obj("F0"), line))["errors"]
        assert errors == ([{"line": 5, "msg": message}] if message else [])
        if value is DROP:
            line.pop(key)
        elif key:
            line[key] = value


def test_core_error_order():
    climb(fnd, "findings-v1", dict(WRONG), [*IDENTITY, *EVIDENCE, REFS, CLAIM])


def test_reflect_error_order():
    line = dict(WRONG, calibrated_confidence=1, lens="post",
                reflect_category="x", coverage_rows="x")
    first = ("calibrated_confidence is not allowed in a findings-v2 line",
             "calibrated_confidence", DROP)
    steps = [first, *IDENTITY, CLAIM, REFS, *EVIDENCE, *REFLECT_ONLY]
    climb(fv2, "findings-v2", line, steps)


HASHES = {
    "markdown-lines.md": "7a13e16e0538f4cf358c03c1c6b62f7dbfea49f5d106cee3980b696a241accce",
    "markdown-table.md": "549dfa964c30e56eca1cfd716c8634c6a6d4738348d308efc9f7e7392f38f774",
    "synthetic-stoprule.yaml": "bbe6266e0926324f079e3debbed4a4a9b8e55cec8a852db31652f0e40dcc122e",
    "yaml-blocking-minor.yaml": "32607b88560bef3c33e9cbd97037239d02e1f42696afc06cd21979ace80b38df",
    "yaml-deviation-class.yaml": "bf897d90307d177db68bf07f35233332c7b0e70fe0285ed44e3e78b59c5e3658",
    "yaml-priority.yaml": "75bd69502da17c387257e25b8b8c8a1a9d6af041d39074959d0abf0e444df1ec",
}


def test_converter_results_for_every_recorded_card():
    got = {}
    for card in sorted(CARDS.iterdir()):
        fmt = "markdown" if card.suffix == ".md" else "yaml"
        text = card.read_text(encoding="utf-8")
        result = cc.convert_card(text, fmt=fmt, plan_path=PLAN, spec_path=SPEC)
        dumped = json.dumps(result, sort_keys=True).encode()
        got[card.name] = hashlib.sha256(dumped).hexdigest()
    assert got == HASHES
