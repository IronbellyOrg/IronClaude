"""Judge prompt builder, reply parser and verdict combination (CORE layer).

Requirements: section 7 (FR-A-061, FR-A-062, FR-A-064, FR-A-068), FR-A-040 (chair
paragraph), FR-A-031 and FR-A-033 (leak-audit reader prompts).

The three frozen prompt files live in `data/` beside this module and are pinned by
sha256 in the tests and by the freeze. Nothing here launches a process. The builders
on the model-input path (`build_judge_prompt`, `build_pair_prompts`,
`build_chair_prompt`) load a case only through `cases.load_public` and never name the
key folder.
"""

from __future__ import annotations

import hashlib
from collections.abc import Collection, Mapping, Sequence
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import cases

DATA_DIR = Path(__file__).resolve().parent / "data"
PROMPT_FILES = ("judge-prompt.md", "chair-prompt.md", "leak-audit-prompt.md")
# The last line of data/judge-prompt.md describes the layout; the builder replaces it.
LAYOUT_LINE = "CONTEXT: ... QUESTION: ... OPTIONS: ... Decision 1: ... Decision 2: ..."
LEAK_READER_MARK = "=== LEAK-READER ==="
MAPPING_READER_MARK = "=== MAPPING-READER ==="

EQUAL = "equal"
INSUFFICIENT = "insufficient_evidence"
UNJUDGED = "unjudged"
_ANSWERS = ("1", "2", EQUAL, INSUFFICIENT)


# ---------------------------------------------------------------- frozen prompt files


def read_prompt(name: str) -> str:
    """The exact text of one frozen prompt file (bytes decoded as UTF-8, nothing changed)."""
    if name not in PROMPT_FILES:
        raise ValueError(f"not a frozen prompt file: {name}")
    return (DATA_DIR / name).read_bytes().decode("utf-8")


def leak_audit_prompts() -> dict[str, str]:
    """The two reader prompt templates of `leak-audit-prompt.md` (consumed by `case-audit`)."""
    text = read_prompt("leak-audit-prompt.md")
    head, sep1, rest = text.partition(LEAK_READER_MARK + "\n")
    leak, sep2, mapping = rest.partition(MAPPING_READER_MARK + "\n")
    if head or not (sep1 and sep2):
        raise ValueError("leak-audit-prompt.md must hold the two marked reader prompts")
    return {"leak_reader": leak, "mapping_reader": mapping}


def build_chair_prompt(v0_text: str) -> str:
    """The v0 prompt text (passed in, read from the study's frozen copy) plus the chair paragraph.

    The output starts with the exact bytes of `v0_text`; the paragraph follows after a
    blank line. The v0 text has one source and is never copied into `chair-prompt.md`.
    """
    sep = "\n" if v0_text.endswith("\n") else "\n\n"
    return v0_text + sep + read_prompt("chair-prompt.md")


# ---------------------------------------------------------------- pair sides and order


def _novel_side(text: str, cap: int, other_ref: str) -> dict[str, str]:
    cut = text[:cap]
    sha8 = hashlib.sha256(f"{other_ref}|{cut}".encode()).hexdigest()[:8]
    return {"id": f"novel-{sha8}", "text": cut}


def resolve_sides(
    public: Mapping[str, Any], pick_a: Mapping[str, Any], pick_b: Mapping[str, Any]
) -> tuple[dict[str, str], dict[str, str]]:
    """Both sides of a pair as `{"id", "text"}` (FR-A-061, FR-A-062).

    A pick is `{"pick_option_id": ..., "pick_text": ...}`; other keys (arm id, model,
    rationale) are ignored. A pick whose option id is one of the case options is judged
    from the case's option text. Any other pick is judged from its `pick_text` cut to the
    length of the longest option, with id `novel-<sha8>`; the sha8 covers the opposing
    option id (or the opposing cut text) and the cut text, so one cache key never serves
    two different opponents.
    """
    options = {o["id"]: o["text"] for o in public["decision"]["options"]}
    cap = max(len(t) for t in options.values())
    refs: list[str] = []
    for pick in (pick_a, pick_b):
        oid = pick.get("pick_option_id")
        if oid in options:
            refs.append(oid)
        else:
            text = pick.get("pick_text")
            if not (isinstance(text, str) and text.strip()):
                raise ValueError("a pick outside the options needs a non-empty pick_text")
            refs.append(text[:cap])
    sides = []
    for i, pick in enumerate((pick_a, pick_b)):
        oid = pick.get("pick_option_id")
        if oid in options:
            sides.append({"id": oid, "text": options[oid]})
        else:
            sides.append(_novel_side(pick["pick_text"], cap, refs[1 - i]))
    return sides[0], sides[1]


def pair_key(first_id: str, second_id: str) -> str:
    """The two option ids sorted and joined by `-vs-`; one novel side gives its own `novel-<sha8>`."""
    novel = [i for i in (first_id, second_id) if i.startswith("novel-")]
    if len(novel) == 1:
        return novel[0]
    return "-vs-".join(sorted((first_id, second_id)))


def first_order_is_swapped(seed: str | int, case_id: str, key: str) -> bool:
    """Seeded presentation order (FR-A-068): the low bit of the first byte of
    `sha256("<seed>|<case id>|<pair key>")`. 0 shows the sorted ids as (low, high), 1 as
    (high, low). It does not use `random`, so it is stable across Python versions."""
    return bool(hashlib.sha256(f"{seed}|{case_id}|{key}".encode()).digest()[0] & 1)


# ---------------------------------------------------------------- prompt builders


def _judge_head() -> str:
    head, sep, tail = read_prompt("judge-prompt.md").rpartition(LAYOUT_LINE)
    if not sep or tail.strip():
        raise ValueError("judge-prompt.md must end with its layout line")
    return head


def build_judge_prompt(
    public: Mapping[str, Any], first: Mapping[str, str], second: Mapping[str, str]
) -> str:
    """One judge prompt: the frozen text, the case context, question, full option list,
    then `Decision 1:` and `Decision 2:` as plain option texts (FR-A-061). The two
    decisions have the same form; no rationale, arm id, model name or label is given."""
    decision = public["decision"]
    listed = "\n".join(f"{o['id']}: {o['text']}" for o in decision["options"])
    return (
        f"{_judge_head()}CONTEXT:\n{decision['context']}\n\n"
        f"QUESTION:\n{decision['question']}\n\n"
        f"OPTIONS:\n{listed}\n\n"
        f"Decision 1: {first['text']}\nDecision 2: {second['text']}\n"
    )


def build_pair_prompts(
    public_path: str | Path,
    pick_a: Mapping[str, Any],
    pick_b: Mapping[str, Any],
    *,
    seed: str | int,
) -> dict[str, Any]:
    """Both-order prompts of one pair. The mapping from Decision 1 and 2 to options is in
    `orders`; it stays with the supervisor and is never written into a prompt."""
    public = cases.load_public(public_path)
    first, second = resolve_sides(public, pick_a, pick_b)
    if first["id"] == second["id"]:
        raise ValueError("a pair needs two different decisions")
    key = pair_key(first["id"], second["id"])
    ids = sorted((first["id"], second["id"]))
    if first_order_is_swapped(seed, public["case_id"], key):
        ids.reverse()
    texts = {first["id"]: first["text"], second["id"]: second["text"]}
    orders = [[ids[0], ids[1]], [ids[1], ids[0]]]
    sides = {first["id"]: first, second["id"]: second}
    return {
        "case_id": public["case_id"],
        "pair_key": key,
        "orders": orders,
        "texts": texts,
        "prompts": [build_judge_prompt(public, sides[o[0]], sides[o[1]]) for o in orders],
    }


# ---------------------------------------------------------------- reply parser


def parse_reply(text: str, excerpt_ids: Collection[str]) -> dict[str, Any]:
    """Parse one judge reply. A reply that is not one JSON object of the frozen shape, or
    that cites an excerpt id outside `excerpt_ids`, gives `{"better": "unjudged", "cause": ...}`.
    When `excerpt_ids` is empty the cited references are ignored and `evidence_refs` is `[]`.

    Nothing is repaired. The word limits of the prompt are not enforced here: a clear
    verdict is not thrown away over a long reason.
    """
    try:
        obj = cases.loads_strict(text.strip())
    except cases.CaseError as exc:
        return {"better": UNJUDGED, "cause": f"does not parse: {exc}"}
    if not isinstance(obj, dict):
        return {"better": UNJUDGED, "cause": "not a JSON object"}
    better, refs = obj.get("better"), obj.get("evidence_refs")
    if better not in _ANSWERS or not isinstance(better, str):
        return {"better": UNJUDGED, "cause": "better is not 1, 2, equal or insufficient_evidence"}
    for key in ("decisive_factor", "reason"):
        if not isinstance(obj.get(key), str):
            return {"better": UNJUDGED, "cause": f"{key} is missing or not a string"}
    if not excerpt_ids:
        # No excerpts exist to cite (every built case and every calibration probe): whatever
        # the judge put in evidence_refs is dropped, never an error. The verdict stays required.
        refs = []
    if not (isinstance(refs, list) and all(isinstance(r, str) for r in refs)):
        return {"better": UNJUDGED, "cause": "evidence_refs is not a list of strings"}
    unknown = [r for r in refs if r not in excerpt_ids]
    if unknown:
        return {"better": UNJUDGED, "cause": f"unknown excerpt id: {unknown[0]}"}
    return {
        "better": better,
        "decisive_factor": obj["decisive_factor"],
        "reason": obj["reason"],
        "evidence_refs": list(refs),
    }


def verdict_of(reply: Mapping[str, Any], order: Sequence[str]) -> str:
    """A parsed reply as a verdict in option ids: the better option id, `equal`,
    `insufficient_evidence` or `unjudged`. `order` is (Decision 1 id, Decision 2 id)."""
    better = reply["better"]
    if better in ("1", "2"):
        return order[int(better) - 1]
    return better


# ---------------------------------------------------------------- verdict combination


def combine_orders(first: str, second: str) -> dict[str, Any]:
    """One judge, both orders (FR-A-064). `insufficient_evidence` in either order wins,
    then `unjudged`; equal verdicts stand; a direction flip or one `equal` is `equal`
    with `order_sensitive`."""
    if INSUFFICIENT in (first, second):
        return {"verdict": INSUFFICIENT, "order_sensitive": False}
    if UNJUDGED in (first, second):
        return {"verdict": UNJUDGED, "order_sensitive": False}
    if first == second:
        return {"verdict": first, "order_sensitive": False}
    return {"verdict": EQUAL, "order_sensitive": True}


def combine_judges(per_judge: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    """Across judges (FR-A-064): agreement stands; `insufficient_evidence` from either
    wins, then `unjudged`; otherwise `equal` with `judges_split`."""
    if not per_judge:
        raise ValueError("no judge verdicts to combine")
    verdicts = [r["verdict"] for r in per_judge.values()]
    split = False
    if INSUFFICIENT in verdicts:
        verdict = INSUFFICIENT
    elif UNJUDGED in verdicts:
        verdict = UNJUDGED
    elif len(set(verdicts)) == 1:
        verdict = verdicts[0]
    else:
        verdict, split = EQUAL, True
    return {
        "verdict": verdict,
        "order_sensitive": any(r["order_sensitive"] for r in per_judge.values()),
        "judges_split": split,
        "per_judge": {j: dict(r) for j, r in per_judge.items()},
    }


def combine(by_judge: Mapping[str, Sequence[str]]) -> dict[str, Any]:
    """`{judge id: (verdict in the first order, verdict in the second order)}` -> the pair verdict."""
    return combine_judges({j: combine_orders(*v) for j, v in by_judge.items()})
