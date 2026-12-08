"""Static tests for refs/estimate.md of the sc-issue-protocol skill (issue 721, task 6).

Enforcement type: STATIC (skill package text). Pins the one machine-read constants
block (ten keys, valid JSON, the shipped state of phase 3 with the owner values Clay
set on 3 Dec 2026), the `Definition:` paragraphs and the FR-27 rule that no other
ref or agent file repeats one of their sentences, and the final text of the sections
`Phases` and `Shadow records`.

The shape checks run on fixture copies as well as on the shipped file, so a later
owner edit of the shipped block (Clay changes the floor, say) breaks only the one
test that pins the shipped state, and the checks themselves stay proven.
"""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = ROOT / "src/superclaude/skills/sc-issue-protocol"
SKILL = SKILL_DIR / "SKILL.md"
ESTIMATE = SKILL_DIR / "refs/estimate.md"
AGENTS = ROOT / "src/superclaude/agents"

# The files whose text must not repeat a definition sentence (FR-27). The estimate
# agent is checked once its file exists (a later task adds it).
OTHER_FILES = [
    SKILL_DIR / "refs/claim.md",
    SKILL_DIR / "refs/create.md",
    AGENTS / "issue-worker-t1.md",
    AGENTS / "issue-worker-t2.md",
    AGENTS / "issue-estimator.md",
]

KEYS = [
    "phase",
    "floor",
    "registry_path",
    "table_path",
    "primary_idle_s",
    "clock_end",
    "band_simple_medium_h",
    "range_quantiles",
    "allowance_form",
    "allowance",
]
FIXED = {
    "registry_path": ".dev/estimation/subsystems.json",
    "table_path": "data/estimate-table.json",
}
OWNER_KEYS = [k for k in KEYS if k not in ("phase", *FIXED)]
# The owner values Clay set on 3 Dec 2026 (owner-wrapup-1.md of issue 721).
SHIPPED_OWNER_VALUES = {
    "floor": 3,
    "primary_idle_s": 900,
    "clock_end": "merge",
    "band_simple_medium_h": 4,
    "range_quantiles": ["p25", "p75"],
    "allowance_form": "total_share",
    "allowance": 0,
}
ALLOWANCE_FORMS = (
    "share_per_component",
    "fixed_hours_per_day_per_component",
    "total_share",
)
DEFINITION_TERMS = ("subsystem", "complexity", "time basis")
SPAWN_RULE = "never pass the `model` parameter"
FORBIDDEN = ("git add", "git commit", "git push", "gh pr", "gh api")
ANCHOR_WORDS = (
    "First guesses",
    "sizes the issue",
    "complex claim",
)

_FENCE = re.compile(r"^```json[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def constants_blocks(text: str) -> list[str]:
    """Every fenced json block of `text` that holds the constants key."""
    return [b for b in _FENCE.findall(text) if "estimate_constants" in b]


def shape_problems(text: str) -> list[str]:
    """What is wrong with the constants block of `text` (empty: nothing).

    Owner values may be null or a well-formed value: this is the shape check that
    stays true after Clay sets a value.
    """
    blocks = constants_blocks(text)
    if len(blocks) != 1:
        return [f"{len(blocks)} fenced blocks hold the constants, not 1"]
    block = blocks[0]
    problems = []
    if "..." in block:
        problems.append("the block holds ...")
    try:
        data = json.loads(block)
    except ValueError as err:
        return [*problems, f"not valid JSON: {err}"]
    if not isinstance(data, dict) or list(data) != ["estimate_constants"]:
        return [*problems, "the top level is not exactly the estimate_constants key"]
    consts = data["estimate_constants"]
    if not isinstance(consts, dict) or list(consts) != KEYS:
        return [*problems, f"the keys are not exactly {KEYS}"]
    if consts["phase"] not in (1, 2, 3) or isinstance(consts["phase"], bool):
        problems.append("phase is not 1, 2 or 3")
    for key, value in FIXED.items():
        if consts[key] != value:
            problems.append(f"{key} is not {value}")
    problems += _owner_problems(consts)
    return problems


def _is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _owner_problems(consts: dict) -> list[str]:
    """Type rules for an owner value that is set (a null is always allowed)."""
    problems = []
    rules = {
        "floor": lambda v: isinstance(v, int) and not isinstance(v, bool) and v >= 1,
        "primary_idle_s": lambda v: _is_number(v) and v > 0,
        "clock_end": lambda v: v in ("merge", "close"),
        "band_simple_medium_h": lambda v: _is_number(v) and v > 0,
        "range_quantiles": lambda v: isinstance(v, list) and bool(v),
        "allowance_form": lambda v: v in ALLOWANCE_FORMS,
    }
    for key, ok in rules.items():
        if consts[key] is not None and not ok(consts[key]):
            problems.append(f"{key} is set to a value of the wrong kind")
    form, value = consts["allowance_form"], consts["allowance"]
    if (form is None) != (value is None):
        problems.append("allowance_form and allowance must be set together")
    elif form == "total_share" and not _is_number(value):
        problems.append("allowance of total_share is not a number")
    elif form in ALLOWANCE_FORMS[:2] and not (
        isinstance(value, dict)
        and sorted(value) == ["downtime", "human_wait", "interruption"]
        and all(_is_number(v) for v in value.values())
    ):
        problems.append("allowance of a per-component form is not the three numbers")
    return problems


def shipped_state_problems(text: str) -> list[str]:
    """What differs from the shipped state: phase 3, two fixed paths, Clay's owner values."""
    problems = shape_problems(text)
    if problems:
        return problems
    consts = json.loads(constants_blocks(text)[0])["estimate_constants"]
    if consts["phase"] != 3:
        problems.append("phase is not 3")
    problems += [
        f"{k} is not {json.dumps(v)}"
        for k, v in SHIPPED_OWNER_VALUES.items()
        if consts[k] != v
    ]
    return problems


def with_constants(text: str, **changes) -> str:
    """A copy of `text` whose constants block carries `changes`."""
    block = constants_blocks(text)[0]
    data = json.loads(block)
    data["estimate_constants"].update(changes)
    return text.replace(block, json.dumps(data, indent=2) + "\n")


def normalize(text: str) -> str:
    return " ".join(text.split())


def definition_paragraphs(text: str) -> list[tuple[str, str]]:
    """(term, body) of every paragraph that starts with `Definition:`."""
    found = []
    for para in re.split(r"\n\s*\n", text):
        para = para.strip()
        if para.startswith("Definition:"):
            match = re.match(r"Definition: ([^.]+)\. (.+)", para, re.S)
            assert match, f"a Definition paragraph has no term: {para[:60]}"
            found.append((match.group(1).strip(), normalize(match.group(2))))
    return found


def definition_sentences(text: str) -> list[str]:
    return [
        s
        for _, body in definition_paragraphs(text)
        for s in _SENTENCE_END.split(body)
        if s.strip()
    ]


def restated(definitions: str, others: dict[str, str]) -> list[tuple[str, str]]:
    """(file, sentence) for every definition sentence that another text repeats."""
    flat = {name: normalize(text) for name, text in others.items()}
    return [
        (name, sentence)
        for sentence in definition_sentences(definitions)
        for name, text in flat.items()
        if sentence in text
    ]


def section(text: str, heading: str) -> str:
    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    assert match, f"refs/estimate.md has no section {heading!r}"
    return match.group(1)


# --- the constants block (shipped file) -------------------------------------------


def test_shipped_block_is_valid_json_with_exactly_the_ten_keys():
    text = _text(ESTIMATE)
    assert len(constants_blocks(text)) == 1
    data = json.loads(constants_blocks(text)[0])
    assert list(data) == ["estimate_constants"]
    assert list(data["estimate_constants"]) == KEYS
    assert len(KEYS) == 10
    assert shape_problems(text) == []


def test_shipped_block_is_in_the_shipped_state():
    consts = json.loads(constants_blocks(_text(ESTIMATE))[0])["estimate_constants"]
    assert consts["phase"] == 3
    assert consts["registry_path"] == FIXED["registry_path"]
    assert consts["table_path"] == FIXED["table_path"]
    assert {k: consts[k] for k in OWNER_KEYS} == SHIPPED_OWNER_VALUES
    assert shipped_state_problems(_text(ESTIMATE)) == []


def test_shipped_block_holds_no_ellipsis():
    assert "..." not in constants_blocks(_text(ESTIMATE))[0]


# --- the same checks on fixture copies --------------------------------------------


def test_fixture_copy_with_other_owner_values_keeps_the_shape_and_loses_the_shipped_state():
    text = with_constants(
        _text(ESTIMATE),
        floor=5,
        primary_idle_s=1800,
        clock_end="close",
        band_simple_medium_h=6,
        range_quantiles=[0.25, 0.75],
        allowance_form="share_per_component",
        allowance={"human_wait": 0.1, "interruption": 0.2, "downtime": 0.0},
    )
    assert shape_problems(text) == []
    assert shipped_state_problems(text) == [
        f"{k} is not {json.dumps(SHIPPED_OWNER_VALUES[k])}" for k in OWNER_KEYS
    ]
    nulls = with_constants(_text(ESTIMATE), **dict.fromkeys(OWNER_KEYS))
    assert shape_problems(nulls) == []
    assert len(shipped_state_problems(nulls)) == len(OWNER_KEYS)


@pytest.mark.parametrize(
    ("changes", "needle"),
    [
        ({"phase": 4}, "phase is not 1, 2 or 3"),
        ({"phase": True}, "phase is not 1, 2 or 3"),
        ({"registry_path": "elsewhere.json"}, "registry_path is not"),
        ({"table_path": "x.json"}, "table_path is not"),
        ({"floor": 0}, "floor is set to a value of the wrong kind"),
        ({"clock_end": "never"}, "clock_end is set to a value of the wrong kind"),
        ({"primary_idle_s": "900"}, "primary_idle_s is set to a value"),
        ({"allowance_form": "other"}, "allowance_form is set to a value"),
        ({"allowance_form": None, "allowance": 0.1}, "must be set together"),
        (
            {"allowance_form": "total_share", "allowance": {"human_wait": 1}},
            "total_share is not a number",
        ),
        (
            {"allowance_form": "share_per_component", "allowance": 0.1},
            "per-component form is not the three numbers",
        ),
    ],
)
def test_fixture_copy_with_a_bad_value_is_reported(changes, needle):
    problems = shape_problems(with_constants(_text(ESTIMATE), **changes))
    assert any(needle in p for p in problems), problems


def test_fixture_copy_with_a_missing_extra_or_ellipsis_key_is_reported():
    text = _text(ESTIMATE)
    block = constants_blocks(text)[0]
    missing = json.loads(block)
    del missing["estimate_constants"]["allowance"]
    extra = json.loads(block)
    extra["estimate_constants"]["added"] = None
    for bad in (missing, extra):
        problems = shape_problems(text.replace(block, json.dumps(bad) + "\n"))
        assert problems and "the keys are not exactly" in problems[0]
    dotted = text.replace(block, '{"estimate_constants": {"phase": "..."}}\n')
    assert "the block holds ..." in shape_problems(dotted)
    broken = text.replace(block, '{"estimate_constants": {"phase": 1,}}\n')
    assert "not valid JSON" in shape_problems(broken)[0]
    assert "0 fenced blocks" in shape_problems(text.replace(block, ""))[0]


# --- the Definition paragraphs and the FR-27 grep test -----------------------------


def test_every_term_has_a_definition_paragraph():
    terms = [term for term, _ in definition_paragraphs(_text(ESTIMATE))]
    categories = {term.split(":")[0].strip().lower() for term in terms}
    assert set(DEFINITION_TERMS) <= categories, terms
    assert len(terms) == len(set(terms)), "a term is defined twice"


def test_definitions_are_found_by_the_paragraph_marker_only():
    paras = definition_paragraphs(_text(ESTIMATE))
    assert len(paras) >= 3
    assert all(body for _, body in paras)
    assert len(definition_sentences(_text(ESTIMATE))) >= 10


def test_no_other_file_repeats_a_definition_sentence():
    others = {path.name: _text(path) for path in OTHER_FILES if path.is_file()}
    assert {"claim.md", "create.md"} <= set(others)
    assert {"issue-worker-t1.md", "issue-worker-t2.md"} <= set(others)
    assert restated(_text(ESTIMATE), others) == []


def test_the_grep_test_catches_a_restated_sentence():
    text = _text(ESTIMATE)
    sentence = definition_sentences(text)[0]
    claim = _text(SKILL_DIR / "refs/claim.md")
    hits = restated(text, {"claim.md": claim + "\n\n" + sentence.upper(), "x": claim})
    assert hits == []  # a different case is a different sentence
    spaced = sentence.replace(" ", "  ", 3)
    hits = restated(text, {"claim.md": f"{claim}\n\n{spaced}\n", "x": claim})
    assert hits == [("claim.md", sentence)]


# --- the final text of Phases and Shadow records -----------------------------------


def test_phases_section_states_the_state_and_names_the_status_document():
    body = normalize(section(_text(ESTIMATE), "Phases"))
    assert "Phase 3, adoption, is live from the adoption commit" in body
    assert "Phase 2, the switch, came first" in body
    assert "Issue 772 merged on 3 Dec 2026" in body
    assert "no earlier estimator exists" in body
    assert "no back-test gate is built" in body
    assert "acceptance values" not in body  # adoption no longer waits for them
    assert "`estimator-status.md`" in body
    assert "evidence folder of the repository" in body
    assert ".dev/" not in body
    assert (
        "The lookup script now writes the headline line `- Effort estimate: N hours`"
        " as the class p50" in body
    )
    assert "else as the breakdown `Total:`" in body
    assert "starts with `no adopted reference class: worker breakdown total`" in body


def test_shadow_records_section_states_the_record_rules():
    body = normalize(section(_text(ESTIMATE), "Shadow records"))
    assert "plain JSON, one per run" in body
    assert "never edited" in body
    assert "shadow folder of the estimation folder" in body
    assert (
        "ignored by git until Clay decides whether shadow records are tracked" in body
    )
    assert "`isolation: instruction-only` when the guard hook did not run" in body
    assert "excluded from the primary evaluation" in body
    assert ".dev/" not in body


# --- file hygiene --------------------------------------------------------------------


def test_the_file_carries_the_spawn_rule_and_none_of_the_forbidden_text():
    text = _text(ESTIMATE)
    assert SPAWN_RULE in text
    assert [s for s in FORBIDDEN if s in text] == []
    assert "src/superclaude/" not in text
    assert "{owner}/{repo}" not in text


def test_the_file_holds_no_anchoring_text_for_the_estimate_agent_to_read():
    text = _text(ESTIMATE)
    assert [w for w in ANCHOR_WORDS if w.lower() in text.lower()] == []
    assert re.findall(r"\b(?:tiers?|routing)\b", text, re.I) == []


def test_the_skill_names_the_file_in_its_files_table():
    rows = [ln for ln in _text(SKILL).splitlines() if ln.startswith("| `refs/")]
    assert any(ln.startswith("| `refs/estimate.md` |") for ln in rows)
