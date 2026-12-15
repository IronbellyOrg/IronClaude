"""The three closed data files: ``vocabulary.json``, ``error-codes.json`` and ``jargon.json``.

Each file has one check function that returns a list of problems. The real file must give
an empty list; a paired negative breaks one thing in a copy and the same function must
report it. ``EXPECTED_CODES`` names every code literally with its exit and kind, so a
code missing from the data file, or missing from this table, fails.
"""

import ast
import copy
import json
import re

import pytest

from . import idrules
from .loader import DATA, SCRIPTS

# Characters are written as escapes so that no source file holds a literal dash.
EM_DASH = "\u2014"
EN_DASH = "\u2013"

# code: (exit, kind). The exits are those of design section 11.3.
EXPECTED_CODES = {
    "E-CLK-NOT-A-PERSON-SESSION": (None, "stop-no-block"),
    "E-CLK-RUN-NOT-FOUND": (2, "stop"),
    "E-CLK-RUN-LOCKED": (4, "stop"),
    "E-CLK-CONFIG-MISSING": (2, "stop"),
    "E-CLK-CONFIG-INVALID": (2, "stop"),
    "E-CLK-NO-TOKEN": (2, "stop"),
    "E-CLK-PLAN-NOT-READY": (4, "stop"),
    "E-CLK-PLAN-SHAPE": (2, "stop"),
    "E-CLK-NEEDS-PLAN-SKILL": (2, "stop"),
    "E-CLK-AUTH": (4, "stop"),
    "E-CLK-LIST": (2, "stop"),
    "E-CLK-NO-DUE-DATE": (2, "stop"),
    "E-CLK-WRITER": (4, "stop"),
    "E-CLK-STATE-INVALID": (4, "stop"),
    "E-CLK-ITERATION-KEY": (5, "wait"),
    "E-CLK-PREVIOUS-MISSING": (2, "stop"),
    "E-CLK-IMPORT-UNMATCHED": (4, "stop"),
    "E-CLK-PAGE-CAP": (3, "stop"),
    "E-CLK-RATE-LIMITED": (3, "stop"),
    "E-CLK-READ": (3, "stop"),
    "E-CLK-AMBIGUOUS": (5, "wait"),
    "E-CLK-WORKER-STALLED": (4, "stop"),
    "E-CLK-TEXT-CHECK": (4, "stop"),
    "E-CLK-APPROVAL-REFUSED": (4, "stop"),
    "E-CLK-APPROVAL-STALE": (4, "stop"),
    "E-CLK-NOT-APPROVED": (4, "stop"),
    "E-CLK-DELETE-REFUSED": (4, "stop"),
    "E-CLK-UNMAPPED-MATCH": (4, "stop"),
    "E-CLK-WRITE-UNKNOWN": (1, "stop"),
    "E-CLK-WRITE-FAILED": (1, "finding"),
    "E-CLK-DRIFT": (1, "finding"),
    "E-CLK-DUPLICATE-FOUND": (1, "finding"),
}
KINDS = {"stop", "wait", "finding", "stop-no-block"}
# Claims the driver cannot back (the C-1d audit): only a GET 429 is tried again, a stop still writes the run's own
# files, and no delete is sent by a step that stops before it. The sentences that say so about a delete, "Nothing is
# sent." and "Nothing is sent twice.", are true and do not match.
TOLD_CLAIMS_THE_SKILL_CANNOT_BACK = (
    "after its retries",
    "nothing was written",
    "nothing more was written",
    "nothing was sent",
)
CODE_KEYS = {"code", "exit", "kind", "steps", "meaning", "told"}
# the second fields, on exactly these codes
SECOND_FIELDS = {
    "E-CLK-AMBIGUOUS": ("kind_in_plan_run", "finding"),
    "E-CLK-UNMAPPED-MATCH": ("kind_in_derive", "finding"),
    "E-CLK-PAGE-CAP": ("note_in_s9", True),
    "E-CLK-CONFIG-MISSING": ("contract_status", "skipped"),
    "E-CLK-NO-TOKEN": ("contract_status", "skipped"),
}

# the lists whose members the task names exactly
EXACT_LISTS = {
    "story_outcomes": [
        "done",
        "cancelled",
        "rolled-over-unchanged",
        "rolled-over-reassigned",
        "newly-planned",
        "dropped",
        "handled-elsewhere",
    ],
    "unresolved_states": ["unclear", "unknown"],
    "how_words": ["duplicate", "replaced", "merged-into", "split-into", "moved"],
    "old_item_actions": ["close", "comment", "reassign", "leave", "close-duplicate"],
    "approval_kinds": ["push", "rollover", "handmade", "probe-delete"],
    "channels": ["chat", "relay"],
    "channels_not_yet_allowed": ["dashboard"],
}
# the lists that must also hold these words (and may hold more)
MUST_HOLD = {
    "journal_events": ["deleted-probe"],
    "item_states": ["deleted-probe"],
    "item_kinds": ["probe"],
    "op_words": ["delete"],
}
OTHER_LISTS = {
    "ruling_kinds",
    "outcomes",
    "waits",
    "write_kinds",
}
LIST_NAMES = set(EXACT_LISTS) | set(MUST_HOLD) | OTHER_LISTS

JARGON_SECTIONS = {
    "words": "word",
    "phrases": "phrase",
    "code_shapes": "regex",
    "characters": "char",
    "path_shapes": "regex",
    "link_shapes": "regex",
}
JARGON_WORDS = ["epic", "wave", "stub", "ruling", "lane"]


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def raw(name):
    return (DATA / name).read_text(encoding="utf-8")


def check_error_codes(data, expected=EXPECTED_CODES):
    problems = []
    codes = data.get("codes")
    if not isinstance(codes, list):
        return ["codes is not a list"]
    names = [c.get("code") for c in codes]
    for name in {n for n in names if names.count(n) > 1}:
        problems.append(f"{name}: listed twice")
    for name in set(expected) - set(names):
        problems.append(f"{name}: missing from the data file")
    for name in set(names) - set(expected):
        problems.append(f"{name}: not in the expected table")
    for item in codes:
        name = item.get("code")
        if not isinstance(name, str) or not name.startswith("E-CLK-"):
            problems.append(f"{name!r}: does not start with E-CLK-")
        code_exit = item.get("exit")
        in_range = isinstance(code_exit, int) and not isinstance(code_exit, bool)
        if code_exit is not None and not (in_range and 0 <= code_exit <= 5):
            problems.append(f"{name}: exit {code_exit!r} is not null or 0 to 5")
        kind = item.get("kind")
        if kind not in KINDS:
            problems.append(f"{name}: kind {kind!r} is not one of {sorted(KINDS)}")
        if name in expected and (code_exit, kind) != expected[name]:
            problems.append(
                f"{name}: exit and kind are {(code_exit, kind)}, expected {expected[name]}"
            )
        steps = item.get("steps")
        if not (
            isinstance(steps, list)
            and steps
            and all(isinstance(s, str) and s.strip() for s in steps)
        ):
            problems.append(f"{name}: steps is not a non-empty list of words")
        for field in ("meaning", "told"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                problems.append(f"{name}: {field} is empty")
                continue
            for phrase in TOLD_CLAIMS_THE_SKILL_CANNOT_BACK:
                if phrase in item[field].lower():
                    problems.append(
                        f"{name}: {field} says {phrase!r}, which the skill cannot back"
                    )
        extras = {k: v for k, v in item.items() if k not in CODE_KEYS}
        wanted = SECOND_FIELDS.get(name)
        if extras != ({wanted[0]: wanted[1]} if wanted else {}):
            problems.append(f"{name}: second fields are {extras}, expected {wanted}")
    return problems


def _list_problems(name, value):
    if not isinstance(value, list) or not value:
        return [f"{name}: not a non-empty list"]
    found = []
    if not all(isinstance(w, str) and w.strip() for w in value):
        found.append(f"{name}: holds a word that is not a non-empty string")
    for word in {w for w in value if value.count(w) > 1}:
        found.append(f"{name}: {word!r} is listed twice")
    return found


def check_vocabulary(data):
    problems = []
    for name in sorted(LIST_NAMES):
        if name not in data:
            problems.append(f"{name}: missing")
            continue
        problems += _list_problems(name, data[name])
    for name, words in EXACT_LISTS.items():
        if isinstance(data.get(name), list) and sorted(data[name]) != sorted(words):
            problems.append(f"{name}: is {data[name]}, expected {words}")
    for name, words in MUST_HOLD.items():
        for word in words:
            if isinstance(data.get(name), list) and word not in data[name]:
                problems.append(f"{name}: lacks {word!r}")
    priority = data.get("priority_words")
    if not isinstance(priority, dict) or set(priority) != {"1", "2", "3", "4"}:
        return problems + ["priority_words: keys are not exactly 1 to 4"]
    for key, entry in priority.items():
        if not isinstance(entry.get("word"), str) or not entry["word"].strip():
            problems.append(f"priority_words[{key}]: no word")
        wanted = "verified" if key == "2" else "UNVERIFIED"
        if entry.get("status") != wanted:
            problems.append(f"priority_words[{key}]: status is not {wanted}")
    if priority["2"].get("word") != "high":
        problems.append("priority_words[2]: word is not high")
    return problems


def _entry_label(entry):
    return entry.get("text") or entry.get("name") or entry.get("char")


def _sample_fails(kind, entry):
    """True when the entry's own sample is caught by the entry."""
    sample = entry["sample"]
    if kind in ("word", "phrase"):
        pattern = r"(?<!\w)" + re.escape(entry["text"]) + r"(?!\w)"
        return re.search(pattern, sample, re.IGNORECASE) is not None
    if kind == "regex":
        return re.search(entry["pattern"], sample) is not None
    return entry["char"] in sample


def check_jargon(data, text):
    problems = []
    if EM_DASH in text or EN_DASH in text:
        problems.append("the file holds a literal em or en dash")
    for section, kind in JARGON_SECTIONS.items():
        entries = data.get(section)
        if not isinstance(entries, list) or not entries:
            problems.append(f"{section}: not a non-empty list")
            continue
        for entry in entries:
            label = f"{section}[{_entry_label(entry)}]"
            if entry.get("kind") != kind:
                problems.append(f"{label}: kind is not {kind}")
                continue
            sample = entry.get("sample")
            if not isinstance(sample, str) or not sample.strip():
                problems.append(f"{label}: no sample")
            elif not _sample_fails(kind, entry):
                problems.append(f"{label}: its sample does not fail the entry")
    words = [e.get("text") for e in data.get("words", [])]
    if sorted(words) != sorted(JARGON_WORDS):
        problems.append(f"words are {words}, expected {JARGON_WORDS}")
    names = {e.get("name") for e in data.get("characters", [])}
    if names != {"backtick", "em dash", "en dash"}:
        problems.append(f"characters are {sorted(names)}")
    for escape in ("\\u2014", "\\u2013"):
        if escape not in text:
            problems.append(f"the file lacks the escape {escape}")
    return problems


# --- the real files ---


def test_error_codes_file_is_clean():
    assert check_error_codes(load("error-codes.json")) == []


def test_error_codes_second_fields_sit_on_exactly_the_named_codes():
    by_code = {c["code"]: c for c in load("error-codes.json")["codes"]}
    with_extras = {n for n, c in by_code.items() if set(c) - CODE_KEYS}
    assert with_extras == set(SECOND_FIELDS)
    for name, (field, value) in SECOND_FIELDS.items():
        assert by_code[name][field] == value


def test_vocabulary_file_is_clean():
    assert check_vocabulary(load("vocabulary.json")) == []


def test_vocabulary_priority_two_is_high_and_verified():
    priority = load("vocabulary.json")["priority_words"]
    assert priority["2"]["word"] == "high" and priority["2"]["status"] == "verified"
    assert {priority[k]["status"] for k in "134"} == {"UNVERIFIED"}


def test_jargon_file_is_clean():
    assert check_jargon(load("jargon.json"), raw("jargon.json")) == []


def test_jargon_file_holds_the_dashes_as_escapes_only():
    text = raw("jargon.json")
    assert EM_DASH not in text and EN_DASH not in text
    data = load("jargon.json")
    chars = {e["name"]: e["char"] for e in data["characters"]}
    assert chars["em dash"] == EM_DASH and chars["en dash"] == EN_DASH


@pytest.mark.parametrize("name", ["vocabulary.json", "error-codes.json", "jargon.json"])
def test_data_files_hold_no_id_like_token(name):
    assert idrules.problems(load(name)) == []


# --- paired negatives: each break must be caught by the same check function ---


def _codes(mutate):
    data = copy.deepcopy(load("error-codes.json"))
    mutate(data["codes"])
    return check_error_codes(data)


def _find(codes, name):
    return next(c for c in codes if c["code"] == name)


ERROR_CODE_BREAKS = {
    "duplicate code": lambda codes: codes.__setitem__(1, copy.deepcopy(codes[0])),
    "code not in the expected table": lambda codes: codes.append(
        {**copy.deepcopy(codes[1]), "code": "E-CLK-EXTRA"}
    ),
    "code without the prefix": lambda codes: codes[1].update(code="E-XXX-RUN"),
    "exit out of range": lambda codes: _find(codes, "E-CLK-AUTH").update(exit=6),
    "exit that is not an integer": lambda codes: _find(codes, "E-CLK-AUTH").update(
        exit="4"
    ),
    "kind changed to wait": lambda codes: _find(codes, "E-CLK-AUTH").update(
        kind="wait"
    ),
    "kind of a code changed": lambda codes: _find(codes, "E-CLK-LIST").update(
        kind="finding"
    ),
    "unknown kind": lambda codes: _find(codes, "E-CLK-AUTH").update(kind="halt"),
    "wrong exit": lambda codes: _find(codes, "E-CLK-AUTH").update(exit=3),
    "missing code": lambda codes: codes.pop(),
    "second field missing": lambda codes: _find(codes, "E-CLK-PAGE-CAP").pop(
        "note_in_s9"
    ),
    "second field on another code": lambda codes: _find(codes, "E-CLK-AUTH").update(
        note_in_s9=True
    ),
    # the driver stops on a rate limit and on a failed read at S9; only the page cap is a note there
    "S9 note on a rate limit": lambda codes: _find(codes, "E-CLK-RATE-LIMITED").update(
        note_in_s9=True
    ),
    "S9 note on a failed read": lambda codes: _find(codes, "E-CLK-READ").update(
        note_in_s9=True
    ),
    "empty told": lambda codes: _find(codes, "E-CLK-AUTH").update(told=""),
    # each phrase of TOLD_CLAIMS_THE_SKILL_CANNOT_BACK, put back on the code that had it
    "told says after its retries": lambda codes: _find(codes, "E-CLK-READ").update(
        told="A ClickUp read failed after its retries; run resume when ClickUp answers again."
    ),
    "told says nothing more was written": lambda codes: _find(
        codes, "E-CLK-READ"
    ).update(
        told="A ClickUp read failed, so nothing more was written; run resume when ClickUp answers again."
    ),
    "told says nothing was written (stale approval)": lambda codes: _find(
        codes, "E-CLK-APPROVAL-STALE"
    ).update(
        told="The files you approved have changed since, so nothing was written; read the new preview and approve again."
    ),
    "told says nothing was written (not approved)": lambda codes: _find(
        codes, "E-CLK-NOT-APPROVED"
    ).update(
        told="That part has no recorded approval, so nothing was written; send the approval line first."
    ),
    "told says nothing was sent": lambda codes: _find(
        codes, "E-CLK-DELETE-REFUSED"
    ).update(
        told="The scratch task was not deleted, for the condition shown; nothing was sent, so remove it by hand."
    ),
    "meaning says after its retries": lambda codes: _find(codes, "E-CLK-READ").update(
        meaning="A ClickUp read failed after its retries; the run stops."
    ),
    "a capital letter does not hide the phrase": lambda codes: _find(
        codes, "E-CLK-DELETE-REFUSED"
    ).update(meaning="Nothing was sent."),
}


@pytest.mark.parametrize("name", sorted(ERROR_CODE_BREAKS))
def test_error_code_check_fails_on(name):
    assert _codes(ERROR_CODE_BREAKS[name]) != []


def test_the_true_nothing_is_sent_sentences_are_not_flagged():
    data = load("error-codes.json")
    assert "Nothing is sent." in _find(data["codes"], "E-CLK-DELETE-REFUSED")["meaning"]
    assert (
        "Nothing is sent twice." in _find(data["codes"], "E-CLK-WRITE-UNKNOWN")["told"]
    )
    assert check_error_codes(data) == []


def test_every_expected_kind_is_a_known_kind():
    assert {kind for _, kind in EXPECTED_CODES.values()} <= KINDS


def test_a_new_valid_code_in_the_data_and_the_expected_table_is_not_a_problem():
    data = copy.deepcopy(load("error-codes.json"))
    data["codes"].append(
        {**copy.deepcopy(_find(data["codes"], "E-CLK-LIST")), "code": "E-CLK-NEW-ONE"}
    )
    expected = {**EXPECTED_CODES, "E-CLK-NEW-ONE": EXPECTED_CODES["E-CLK-LIST"]}
    assert check_error_codes(data, expected) == []
    # without the table entry the same data fails by name, never by a count
    assert check_error_codes(data) == ["E-CLK-NEW-ONE: not in the expected table"]


def _vocabulary(mutate):
    data = copy.deepcopy(load("vocabulary.json"))
    mutate(data)
    return check_vocabulary(data)


VOCABULARY_BREAKS = {
    "duplicate word": lambda d: d["story_outcomes"].append("done"),
    "empty list": lambda d: d.__setitem__("channels_not_yet_allowed", []),
    "missing list": lambda d: d.pop("waits"),
    "no deleted-probe event": lambda d: d["journal_events"].remove("deleted-probe"),
    "no probe kind": lambda d: d["item_kinds"].remove("probe"),
    "priority two unverified": lambda d: d["priority_words"]["2"].update(
        status="UNVERIFIED"
    ),
    "priority three verified": lambda d: d["priority_words"]["3"].update(
        status="verified"
    ),
    "priority four missing": lambda d: d["priority_words"].pop("4"),
}


@pytest.mark.parametrize("name", sorted(VOCABULARY_BREAKS))
def test_vocabulary_check_fails_on(name):
    assert _vocabulary(VOCABULARY_BREAKS[name]) != []


def _jargon(mutate, text=None):
    data = copy.deepcopy(load("jargon.json"))
    mutate(data)
    return check_jargon(data, raw("jargon.json") if text is None else text)


JARGON_BREAKS = {
    "word without a sample": lambda d: d["words"][0].pop("sample"),
    "phrase with an empty sample": lambda d: d["phrases"][0].update(sample=" "),
    "shape without a sample": lambda d: d["code_shapes"][0].pop("sample"),
    "sample the entry does not catch": lambda d: d["words"][0].update(sample="clear"),
    "regex sample the pattern does not catch": lambda d: d["link_shapes"][0].update(
        sample="plain words"
    ),
    "word dropped": lambda d: d["words"].pop(),
    "empty section": lambda d: d.__setitem__("path_shapes", []),
}


@pytest.mark.parametrize("name", sorted(JARGON_BREAKS))
def test_jargon_check_fails_on(name):
    assert _jargon(JARGON_BREAKS[name]) != []


@pytest.mark.parametrize("dash", [EM_DASH, EN_DASH])
def test_jargon_check_fails_on_a_literal_dash(dash):
    assert _jargon(lambda d: None, raw("jargon.json") + dash) != []


# --- a told sentence says "run resume" only where the driver resumes the run ---

DRIVER = SCRIPTS / "iterclick.py"
RUN_RESUME = "run resume"
# Codes whose told sentence says "run resume" although the driver names them nowhere in this version (their
# steps are not built). The check fails as soon as a script mentions one, so building the step ends the exception.
UNBUILT_MAY_SAY_RUN_RESUME = frozenset({"E-CLK-WRITE-UNKNOWN"})


def _module_constant(tree, name):
    """The value node of a module constant, also one set by a tuple assignment (a, b = x, y)."""
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id == name:
                return node.value
            if isinstance(target, ast.Tuple) and isinstance(node.value, ast.Tuple):
                for one, value in zip(target.elts, node.value.elts):
                    if isinstance(one, ast.Name) and one.id == name:
                        return value
    raise AssertionError(f"{name} is not a module constant of the driver")


def driver_resumable(tree):
    """The codes of RESUMABLE, read from the driver source (never a copied list)."""
    value = _module_constant(tree, "RESUMABLE")
    assert isinstance(value, ast.Call) and isinstance(value.args[0], ast.Set)
    return {element.value for element in value.args[0].elts}


def driver_blocked_code(tree):
    """The code that _block_run writes under the key blocked of a run (every later verb of that run refuses it)."""
    function = next(
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef) and n.name == "_block_run"
    )
    for node in ast.walk(function):
        if not (isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict)):
            continue
        if not any(
            isinstance(t, ast.Subscript)
            and getattr(t.slice, "value", None) == "blocked"
            for t in node.targets
        ):
            continue
        for key, value in zip(node.value.keys, node.value.values):
            if getattr(key, "value", None) == "code":
                if isinstance(value, ast.Name):
                    return _module_constant(tree, value.id).value
                return value.value
    raise AssertionError("_block_run writes no blocked code")


def driver_blocked_cause(tree):
    """The cause word after which the driver calls _block_run (the test `cause == <constant>` that guards the call)."""
    for node in ast.walk(tree):
        if not (isinstance(node, ast.If) and isinstance(node.test, ast.Compare)):
            continue
        calls = [
            c
            for part in node.body
            for c in ast.walk(part)
            if isinstance(c, ast.Call)
            and isinstance(c.func, ast.Name)
            and c.func.id == "_block_run"
        ]
        compared = node.test.comparators[0]
        if calls and isinstance(compared, ast.Name):
            return _module_constant(tree, compared.id).value
    raise AssertionError("no test of a cause guards the call of _block_run")


def check_run_resume(
    data, resumable, blocked, driver_text, blocked_cause, unbuilt=None
):
    """Problems of the told sentences that tell the person to run resume."""
    assert blocked_cause, "the cause that blocks a run must be read from the driver"
    unbuilt = UNBUILT_MAY_SAY_RUN_RESUME if unbuilt is None else unbuilt
    problems = []
    for item in data["codes"]:
        code, told = item["code"], item["told"].lower()
        if code == blocked and not any(
            "new run" in clause and blocked_cause in clause
            for clause in re.split(r"[;.]", told)
        ):
            problems.append(
                f"{code}: told does not say, in one clause, that the cause {blocked_cause!r} needs a new run"
            )
        if RUN_RESUME not in told:
            continue
        if code not in resumable and code not in unbuilt:
            problems.append(
                f"{code}: told says {RUN_RESUME!r} but the driver does not resume this code"
            )
    for code in sorted(unbuilt):
        if code in driver_text:
            problems.append(
                f"{code}: a script names it now, so it leaves the unbuilt set"
            )
    return problems


def _driver_tree():
    return ast.parse(DRIVER.read_text(encoding="utf-8"))


def _scripts_text():
    return "\n".join(
        p.read_text(encoding="utf-8") for p in sorted(SCRIPTS.rglob("*.py"))
    )


def _run_resume_problems(mutate=lambda codes: None, unbuilt=None, more_driver_text=""):
    data = copy.deepcopy(load("error-codes.json"))
    mutate(data["codes"])
    tree = _driver_tree()
    return check_run_resume(
        data,
        driver_resumable(tree),
        driver_blocked_code(tree),
        _scripts_text() + more_driver_text,
        driver_blocked_cause(tree),
        unbuilt,
    )


def test_the_told_sentences_say_run_resume_only_where_the_driver_resumes():
    assert _run_resume_problems() == []


def test_the_driver_facts_are_read_from_its_source():
    tree = _driver_tree()
    assert {"E-CLK-RATE-LIMITED", "E-CLK-WORKER-STALLED"} <= driver_resumable(tree)
    assert driver_blocked_code(tree) == "E-CLK-WORKER-STALLED"
    assert driver_blocked_cause(tree) == "install-changed"


RUN_RESUME_BREAKS = {
    # a new run is named, but not the cause that needs it
    "blocked code told a new run without the cause": lambda codes: _find(
        codes, "E-CLK-WORKER-STALLED"
    ).update(told="Fix the cause and run resume, or start a new run."),
    # the cause is named but with no new run
    "blocked code names the cause with no new run": lambda codes: _find(
        codes, "E-CLK-WORKER-STALLED"
    ).update(told="Fix the cause and run resume; the cause install-changed is shown."),
    # the sentence of C-1d, which told a blocked run to resume
    "blocked code told to run resume with no new run": lambda codes: _find(
        codes, "E-CLK-WORKER-STALLED"
    ).update(
        told="The text writer could not finish its job; fix the cause and run resume."
    ),
    "a code outside RESUMABLE told to run resume": lambda codes: _find(
        codes, "E-CLK-PLAN-NOT-READY"
    ).update(told="The planning run changed; run resume."),
    "the capital letters do not hide the phrase": lambda codes: _find(
        codes, "E-CLK-AUTH"
    ).update(told="Run Resume when the token works."),
}


@pytest.mark.parametrize("name", sorted(RUN_RESUME_BREAKS))
def test_the_run_resume_check_fails_on(name):
    assert _run_resume_problems(RUN_RESUME_BREAKS[name]) != []


def test_the_run_resume_check_fails_when_the_driver_raises_an_unbuilt_code():
    problems = _run_resume_problems(
        more_driver_text='raise _Stop("E-CLK-WRITE-UNKNOWN")'
    )
    assert problems == [
        "E-CLK-WRITE-UNKNOWN: a script names it now, so it leaves the unbuilt set"
    ]


def test_an_unbuilt_code_without_the_exception_fails():
    problems = _run_resume_problems(unbuilt=frozenset())
    assert problems == [
        "E-CLK-WRITE-UNKNOWN: told says 'run resume' but the driver does not resume this code"
    ]
