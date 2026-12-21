"""Tests for the judge prompt builder, reply parser and verdict combination (Task 8).

Every case, option, arm id and model name here is invented.
"""

from __future__ import annotations

import builtins
import hashlib
import io
import itertools
import json
import os
from pathlib import Path

import pytest

from superclaude.cli.review.decide.eval import cases, judge

FIXTURES = Path(__file__).resolve().parent / "fixtures"
DATA = Path(judge.__file__).resolve().parent / "data"

# Pinned sha256 of the three frozen prompt files (a change is a new freeze).
PROMPT_SHA256 = {
    # Reworded on 2026-12-20 (owner ruling "917 b"): the equal / insufficient_evidence sentences.
    "judge-prompt.md": "96063b40b9a1e9bd8bbf78554f48daf4bcab9a88fb4204e99e85a22935e3bfa0",
    "chair-prompt.md": "b9bc49cd01626be587b669d49676d4af9bc4a943b71e397fdabf17b28982ea32",
    "leak-audit-prompt.md": "cdda885a0507bd7a266506e99f43087a860f5ed2596653dd4f51f60035078ece",
}

ARM_ID = "arm-zeta-v0"
MODEL_NAME = "quillon-large-7"
RATIONALE = "RATIONALE-SENTINEL because reasons"
OPTIONS = [
    "Keep the cache small and evict early.",
    "Grow the cache to the whole data set so nothing is ever evicted.",
    "Drop the cache and read from disk.",
]
EXCERPT_TEXTS = ["The service has 512 MB of memory.", "Reads must finish in 20 ms."]


def write_case(root: Path) -> Path:
    """A synthetic public case plus a key folder holding a sentinel that must stay unread."""
    (root / "cases").mkdir(parents=True)
    (root / "keys").mkdir()
    (root / "keys" / "c01.key.json").write_text(
        '{"sentinel": "KEYS-SENTINEL"}', encoding="utf-8"
    )
    excerpts = []
    for n, text in enumerate(EXCERPT_TEXTS, start=1):
        path = root / "excerpts" / "c01" / f"x{n:02d}.txt"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        excerpts.append(
            {
                "id": f"x{n:02d}",
                "kind": "file",
                "origin_ref": f"notes{n}.txt@abc",
                "source_at": f"2026-01-0{n}T00:00:00Z",
                "text_file": str(path),
                "sha256": hashlib.sha256(text.encode()).hexdigest(),
                "text": text,
            }
        )
    public = {
        "schema": cases.CASE_SCHEMA,
        "case_id": "c01",
        "cutoff_at": "2026-02-01T00:00:00Z",
        "strata": {
            "option_count": 3,
            "binary": False,
            "override": False,
            "domain": "tooling",
            "week": "2026-W05",
        },
        "decision": {
            "id": "d1",
            "title": "Cache size",
            "question": "How large should the cache be?",
            "options": [
                {"id": f"o{i}", "text": t} for i, t in enumerate(OPTIONS, start=1)
            ],
            "source_refs": [],
            "context": cases.render_context(excerpts),
        },
        "excerpts": [{k: v for k, v in e.items() if k != "text"} for e in excerpts],
        "recommendation_stripped": True,
    }
    target = root / "cases" / "c01.public.json"
    target.write_text(json.dumps(public), encoding="utf-8")
    return target


@pytest.fixture
def case_path(tmp_path: Path) -> Path:
    return write_case(tmp_path / "study")


def pick(option_id, text="", **extra):
    return {"pick_option_id": option_id, "pick_text": text, **extra}


# ---------------------------------------------------------------- frozen prompt files


@pytest.mark.parametrize("name", sorted(PROMPT_SHA256))
def test_prompt_file_sha256_is_pinned(name):
    assert hashlib.sha256((DATA / name).read_bytes()).hexdigest() == PROMPT_SHA256[name]


def test_judge_prompt_holds_the_rubric_and_ends_with_the_layout_line():
    text = judge.read_prompt("judge-prompt.md")
    assert text.endswith(judge.LAYOUT_LINE + "\n")
    assert text.startswith("You are judging two decisions made on the same question")
    for phrase in (
        "do not assume later events or invent outcomes",
        "whether it can be undone if wrong",
        "Length, confidence and wording are not evidence.",
        'Answer "equal" only when the context gives enough to compare',
        'Answer "insufficient_evidence" when the context lacks facts the comparison needs',
        '"better":"1"|"2"|"equal"|"insufficient_evidence"',
        '"decisive_factor":"<at most 20 words>"',
        '"reason":"<at most 80 words>"',
        '"evidence_refs":["<excerpt id>"]',
    ):
        assert phrase in text


def test_chair_prompt_file_is_only_the_added_paragraph():
    text = judge.read_prompt("chair-prompt.md")
    assert text.count("\n") == 1
    assert text.startswith("Below are N independent analyses of the same decision")
    assert text.endswith("Weigh their reasoning, not their count, then decide.\n")


def test_leak_audit_prompt_holds_both_reader_prompts():
    readers = judge.leak_audit_prompts()
    assert set(readers) == {"leak_reader", "mapping_reader"}
    assert '"already_chosen":"<option id or NONE>"' in readers["leak_reader"]
    assert "anything the decision relies on is missing" in readers["leak_reader"]
    assert "{{CASE}}" in readers["leak_reader"]
    assert '"option_id":"<option id or NONE>"' in readers["mapping_reader"]
    for slot in ("{{QUESTION}}", "{{OPTIONS}}", "{{ANSWER}}"):
        assert slot in readers["mapping_reader"]
    assert (
        judge.LEAK_READER_MARK not in readers["leak_reader"] + readers["mapping_reader"]
    )


def test_unknown_prompt_name_is_refused():
    with pytest.raises(ValueError):
        judge.read_prompt("../judge.py")


# ---------------------------------------------------------------- chair prompt


@pytest.mark.parametrize("trailing", ["\n", ""])
def test_chair_prompt_starts_with_the_exact_v0_bytes(trailing):
    v0 = (FIXTURES / "v0-prompt-synthetic.md").read_bytes().decode("utf-8").rstrip(
        "\n"
    ) + trailing
    out = judge.build_chair_prompt(v0)
    assert out.encode("utf-8").startswith(v0.encode("utf-8"))
    assert out.endswith(judge.read_prompt("chair-prompt.md"))
    assert out[len(v0) :].lstrip("\n").startswith("Below are N independent analyses")


# ---------------------------------------------------------------- judge prompt builder


def test_pair_prompt_has_context_question_options_and_two_plain_decisions(case_path):
    built = judge.build_pair_prompts(case_path, pick("o1"), pick("o3"), seed="s1")
    assert built["pair_key"] == "o1-vs-o3"
    assert built["case_id"] == "c01"
    assert sorted(built["orders"][0]) == ["o1", "o3"]
    assert built["orders"][1] == built["orders"][0][::-1]
    for prompt, order in zip(built["prompts"], built["orders"]):
        assert prompt.startswith(
            judge.read_prompt("judge-prompt.md").removesuffix(judge.LAYOUT_LINE + "\n")
        )
        assert judge.LAYOUT_LINE not in prompt
        assert EXCERPT_TEXTS[0] in prompt and EXCERPT_TEXTS[1] in prompt
        assert "QUESTION:\nHow large should the cache be?" in prompt
        for i, text in enumerate(OPTIONS, start=1):
            assert f"o{i}: {text}" in prompt
        tail = prompt.rsplit("\n\n", 1)[1]
        assert tail == (
            f"Decision 1: {OPTIONS[int(order[0][1]) - 1]}\n"
            f"Decision 2: {OPTIONS[int(order[1][1]) - 1]}\n"
        )


def test_builder_output_never_names_human_owner_arm_or_model(case_path):
    arm_pick = pick(
        "o2", "free text", arm_id=ARM_ID, model=MODEL_NAME, rationale=RATIONALE
    )
    other = pick("o1", arm_id="arm-human-ref", model=MODEL_NAME, rationale=RATIONALE)
    built = judge.build_pair_prompts(case_path, arm_pick, other, seed=7)
    novel = judge.build_pair_prompts(
        case_path,
        pick(None, "a brand new idea", arm_id=ARM_ID, model=MODEL_NAME),
        pick("o1"),
        seed=7,
    )
    prompts = (
        built["prompts"] + novel["prompts"] + [judge.build_chair_prompt("v0 text\n")]
    )
    for prompt in prompts:
        low = prompt.lower()
        for banned in (
            "human",
            "owner",
            ARM_ID,
            MODEL_NAME,
            "rationale-sentinel",
            "keys-sentinel",
        ):
            assert banned.lower() not in low, banned
    assert RATIONALE not in "".join(prompts)


def test_builder_never_opens_the_key_folder(case_path, monkeypatch):
    seen: list[str] = []

    def guard(real):
        def wrapped(file, *args, **kwargs):
            if isinstance(file, (str, os.PathLike)):
                seen.append(os.fspath(file))
                assert "keys" not in Path(os.fspath(file)).parts, file
            return real(file, *args, **kwargs)

        return wrapped

    monkeypatch.setattr(builtins, "open", guard(builtins.open))
    monkeypatch.setattr(io, "open", guard(io.open))
    # Python 3.10's Path.open reaches `io.open` through a reference bound at import, so the
    # two patches above do not see `Path.read_text`; spy on Path.open as well.
    real_path_open = Path.open

    def path_open(self, *args, **kwargs):
        seen.append(os.fspath(self))
        assert "keys" not in self.parts, self
        return real_path_open(self, *args, **kwargs)

    monkeypatch.setattr(Path, "open", path_open)
    judge.build_pair_prompts(case_path, pick("o1"), pick("o2"), seed="s")
    assert seen and all("keys" not in Path(p).parts for p in seen)


def test_model_input_functions_are_registered():
    for name in ("build_judge_prompt", "build_pair_prompts", "build_chair_prompt"):
        assert f"{judge.__name__}.{name}" in cases.MODEL_INPUT_PATH


def test_same_decision_twice_is_refused(case_path):
    with pytest.raises(ValueError):
        judge.build_pair_prompts(case_path, pick("o1"), pick("o1"), seed="s")


# ---------------------------------------------------------------- seeded order


def test_order_is_deterministic_and_seed_dependent():
    again = [
        judge.first_order_is_swapped(f"seed{n}", "c01", "o1-vs-o2") for n in range(40)
    ]
    assert again == [
        judge.first_order_is_swapped(f"seed{n}", "c01", "o1-vs-o2") for n in range(40)
    ]
    assert True in again and False in again
    cases_ = {
        judge.first_order_is_swapped("s", f"c{n:02d}", "o1-vs-o2") for n in range(1, 31)
    }
    assert cases_ == {True, False}


def test_order_rule_is_the_documented_hash_bit():
    digest = hashlib.sha256(b"s1|c01|o1-vs-o2").digest()
    assert judge.first_order_is_swapped("s1", "c01", "o1-vs-o2") is bool(digest[0] & 1)


def test_pair_prompts_repeat_exactly_and_swap_as_the_rule_says(case_path):
    a = judge.build_pair_prompts(case_path, pick("o1"), pick("o2"), seed="s9")
    b = judge.build_pair_prompts(case_path, pick("o2"), pick("o1"), seed="s9")
    assert a == b
    swapped = judge.first_order_is_swapped("s9", "c01", "o1-vs-o2")
    assert a["orders"][0] == (["o2", "o1"] if swapped else ["o1", "o2"])


def test_judge_module_does_not_use_random():
    source = Path(judge.__file__).read_text(encoding="utf-8")
    assert "import random" not in source and "shuffle" not in source


# ---------------------------------------------------------------- novel pick


def test_novel_pick_is_cut_to_the_longest_option_and_keyed_novel_sha8(case_path):
    longest = max(len(t) for t in OPTIONS)
    long_text = "x" * (longest + 50)
    built = judge.build_pair_prompts(
        case_path, pick(None, long_text), pick("o1"), seed="s"
    )
    novel_id = next(i for i in built["texts"] if i.startswith("novel-"))
    assert len(built["texts"][novel_id]) == longest
    assert built["texts"][novel_id] == long_text[:longest]
    assert built["pair_key"] == novel_id
    assert len(novel_id) == len("novel-") + 8 and set(novel_id[6:]) <= set(
        "0123456789abcdef"
    )
    for prompt in built["prompts"]:
        assert "x" * longest in prompt and "x" * (longest + 1) not in prompt
    short = judge.build_pair_prompts(
        case_path, pick("zz", "short idea"), pick("o1"), seed="s"
    )
    assert (
        short["texts"][next(i for i in short["texts"] if i.startswith("novel-"))]
        == "short idea"
    )


def test_novel_key_depends_on_the_opponent_and_the_text(case_path):
    def key(text, other):
        return judge.build_pair_prompts(
            case_path, pick(None, text), pick(other), seed="s"
        )["pair_key"]

    assert key("idea", "o1") == key("idea", "o1")
    assert key("idea", "o1") != key("idea", "o2")
    assert key("idea", "o1") != key("other idea", "o1")


def test_pick_outside_the_options_needs_text(case_path):
    with pytest.raises(ValueError):
        judge.build_pair_prompts(case_path, pick(None, "  "), pick("o1"), seed="s")


# ---------------------------------------------------------------- parser

IDS = {"x01", "x02"}


def reply(**over):
    obj = {
        "better": "1",
        "decisive_factor": "fits the memory limit",
        "reason": "ok",
        "evidence_refs": ["x01"],
    }
    obj.update(over)
    return json.dumps(obj)


def test_parser_accepts_each_answer():
    for answer in ("1", "2", "equal", "insufficient_evidence"):
        out = judge.parse_reply(reply(better=answer, evidence_refs=[]), IDS)
        assert out["better"] == answer
    out = judge.parse_reply("  " + reply(evidence_refs=["x01", "x02"]) + "\n", IDS)
    assert out["evidence_refs"] == ["x01", "x02"] and out["reason"] == "ok"


def test_unknown_excerpt_id_is_unjudged():
    out = judge.parse_reply(reply(evidence_refs=["x01", "x99"]), IDS)
    assert out["better"] == judge.UNJUDGED
    assert "x99" in out["cause"]


@pytest.mark.parametrize(
    "refs", [["x01", "x99"], ["a", "b"], "x01", [1], None, {"x01": 1}]
)
def test_with_no_excerpts_any_cited_reference_is_dropped_not_an_error(refs):
    for ids in ([], set(), ()):
        out = judge.parse_reply(reply(evidence_refs=refs), ids)
        assert out["better"] == "1" and out["evidence_refs"] == []
        assert (
            out["decisive_factor"] == "fits the memory limit" and out["reason"] == "ok"
        )


def test_with_no_excerpts_a_missing_evidence_refs_field_is_accepted():
    text = json.dumps({"better": "equal", "decisive_factor": "a", "reason": "b"})
    out = judge.parse_reply(text, [])
    assert out == {
        "better": "equal",
        "decisive_factor": "a",
        "reason": "b",
        "evidence_refs": [],
    }


@pytest.mark.parametrize(
    "text",
    [
        "not json",
        reply(better="3"),
        reply(better=None),
        reply(decisive_factor=None),
        reply(reason=7),
        json.dumps({"better": "1", "reason": "b", "evidence_refs": ["x01"]}),
        '{"better":"1","better":"2","decisive_factor":"a","reason":"b","evidence_refs":["x01"]}',
    ],
)
def test_with_no_excerpts_the_verdict_fields_are_still_required(text):
    assert judge.parse_reply(text, [])["better"] == judge.UNJUDGED


def test_with_excerpts_a_reference_outside_them_stays_unjudged():
    assert (
        judge.parse_reply(reply(evidence_refs=["x99"]), {"x01"})["better"]
        == judge.UNJUDGED
    )
    assert judge.parse_reply(reply(evidence_refs=["x01"]), {"x01"})[
        "evidence_refs"
    ] == ["x01"]


@pytest.mark.parametrize(
    "text",
    [
        "",
        "not json",
        "[]",
        '```json\n{"better":"1"}\n```',
        reply(better="3"),
        reply(better=1),
        reply(better="Equal"),
        reply(evidence_refs="x01"),
        reply(evidence_refs=[1]),
        reply(reason=None),
        '{"better":"1","better":"2","decisive_factor":"a","reason":"b","evidence_refs":[]}',
        json.dumps({"better": "1", "decisive_factor": "a", "reason": "b"}),
    ],
)
def test_unparseable_or_malformed_reply_is_unjudged(text):
    assert judge.parse_reply(text, IDS)["better"] == judge.UNJUDGED


def test_verdict_of_maps_decisions_to_option_ids():
    order = ["o3", "o1"]
    assert judge.verdict_of({"better": "1"}, order) == "o3"
    assert judge.verdict_of({"better": "2"}, order) == "o1"
    assert judge.verdict_of({"better": "equal"}, order) == "equal"
    assert judge.verdict_of({"better": "unjudged"}, order) == "unjudged"


# ---------------------------------------------------------------- FR-A-064

A, B, EQ, INS, UNJ = "o1", "o2", "equal", "insufficient_evidence", "unjudged"


@pytest.mark.parametrize(
    ("first", "second", "verdict", "sensitive"),
    [
        (A, A, A, False),
        (B, B, B, False),
        (EQ, EQ, EQ, False),
        (INS, INS, INS, False),
        (A, B, EQ, True),
        (B, A, EQ, True),
        (A, EQ, EQ, True),
        (EQ, A, EQ, True),
        (B, EQ, EQ, True),
        (EQ, B, EQ, True),
        (A, INS, INS, False),
        (INS, A, INS, False),
        (EQ, INS, INS, False),
        (INS, EQ, INS, False),
        (B, INS, INS, False),
        (INS, B, INS, False),
        (UNJ, A, UNJ, False),
        (A, UNJ, UNJ, False),
        (UNJ, EQ, UNJ, False),
        (UNJ, UNJ, UNJ, False),
        (UNJ, INS, INS, False),
        (INS, UNJ, INS, False),
    ],
)
def test_per_judge_both_orders(first, second, verdict, sensitive):
    assert judge.combine_orders(first, second) == {
        "verdict": verdict,
        "order_sensitive": sensitive,
    }


def one(verdict, sensitive=False):
    return {"verdict": verdict, "order_sensitive": sensitive}


@pytest.mark.parametrize(
    ("j1", "j2", "verdict", "split"),
    [
        (A, A, A, False),
        (B, B, B, False),
        (EQ, EQ, EQ, False),
        (INS, INS, INS, False),
        (UNJ, UNJ, UNJ, False),
        (A, B, EQ, True),
        (B, A, EQ, True),
        (A, EQ, EQ, True),
        (EQ, A, EQ, True),
        (B, EQ, EQ, True),
        (INS, A, INS, False),
        (A, INS, INS, False),
        (INS, EQ, INS, False),
        (EQ, INS, INS, False),
        (INS, UNJ, INS, False),
        (UNJ, INS, INS, False),
        (UNJ, A, UNJ, False),
        (A, UNJ, UNJ, False),
        (UNJ, EQ, UNJ, False),
    ],
)
def test_across_judges(j1, j2, verdict, split):
    out = judge.combine_judges({"J1": one(j1), "J2": one(j2)})
    assert out["verdict"] == verdict
    assert out["judges_split"] is split
    assert out["order_sensitive"] is False


def test_order_sensitivity_is_carried_up_from_either_judge():
    out = judge.combine_judges({"J1": one(EQ, True), "J2": one(EQ)})
    assert out == {
        "verdict": EQ,
        "order_sensitive": True,
        "judges_split": False,
        "per_judge": {"J1": one(EQ, True), "J2": one(EQ)},
    }
    assert (
        judge.combine_judges({"J1": one(A), "J2": one(EQ, True)})["judges_split"]
        is True
    )


def test_combine_from_the_four_raw_verdicts():
    out = judge.combine({"J1": (A, A), "J2": (A, B)})
    assert (
        out["verdict"] == EQ
        and out["judges_split"] is True
        and out["order_sensitive"] is True
    )
    assert out["per_judge"]["J1"] == one(A) and out["per_judge"]["J2"] == one(EQ, True)
    assert judge.combine({"J1": (A, A), "J2": (A, A)})["verdict"] == A
    assert judge.combine({"J1": (B, B), "J2": (B, B)})["verdict"] == B


def test_combine_needs_a_judge():
    with pytest.raises(ValueError):
        judge.combine_judges({})


def test_unjudged_and_insufficient_evidence_are_never_equal():
    values = (A, B, EQ, INS, UNJ)
    for j1, j2 in itertools.product(itertools.product(values, repeat=2), repeat=2):
        out = judge.combine({"J1": j1, "J2": j2})
        flat = set(j1) | set(j2)
        if flat & {INS, UNJ}:
            assert out["verdict"] in (INS, UNJ), (j1, j2, out)
            assert out["verdict"] != EQ
        if INS in flat:
            assert out["verdict"] == INS
        elif UNJ in flat:
            assert out["verdict"] == UNJ
        # an `equal` result with no flip, split or equal input cannot come from agreement on A or B
        if out["verdict"] == EQ:
            assert not flat & {INS, UNJ}
