"""The API-facts file ``data/api-surface.json`` and the recorded fixtures (design 14 and 16).

Static cases first, each beside a paired negative (break one thing in a temporary copy;
the check must fail). Then the cases that need the client: one row per ``Client`` method,
and the guard that holds back a built verb that uses an UNVERIFIED call or fact.
"""

import copy
import json
import re
import shutil

import pytest

from tests.skills.test_iteration_plan_protocol import DENY_NAMES, LITERAL_PATTERNS

from . import idrules
from .loader import DATA, RECORDED, REPO, load_api, load_iterclick

SURFACE = DATA / "api-surface.json"

ROW_KEYS = {"id", "method", "path", "keys", "write", "status", "evidence", "verbs"}
ROW_OPTIONAL = {"facts", "note"}
FACT_KEYS = {"name", "status", "evidence"}
FACT_OPTIONAL = {"verbs"}
STATUSES = {"verified", "UNVERIFIED"}
METHODS = {"GET", "POST", "PUT"}
MIN_FIXTURES = 11

EXPECTED = {
    "get_user": ("GET", "/user"),
    "get_members": ("GET", "/team"),
    "get_list": ("GET", "/list/{list_id}"),
    "list_tasks": ("GET", "/team/{team_id}/task"),
    "get_task": ("GET", "/task/{task_id}"),
    "create_task": ("POST", "/list/{list_id}/task"),
    "update_task": ("PUT", "/task/{task_id}"),
    "get_comments": ("GET", "/task/{task_id}/comment"),
    "post_comment": ("POST", "/task/{task_id}/comment"),
}
WRITE_ROWS = {"create_task", "update_task", "post_comment"}
UNVERIFIED_ROWS = {"get_list", "get_task", "post_comment"}
SUBTASK_FACT = "include_subtasks_lists_closed_and_archived_subtasks"
PROBE_ROWS = {"get_user", "get_list", "get_task"}

# words the cited lines of a repository file must contain, so a row cannot cite a line
# that says something else
CITED_LINES_SAY = {
    "get_user": ["/user"],
    "list_tasks": ["page", "subtasks", "include_markdown_description", "list_ids[]"],
    "update_task": ["assignees", "add"],
}

_REPO_FORM = re.compile(r"^(?P<path>[^\s:]+):(?P<a>\d+)(?:-(?P<b>\d+))?$")
_INSTALLED_FORM = re.compile(
    r"^installed:(?P<path>[^\s:]+):(?P<a>\d+)(?:-(?P<b>\d+))?$"
)
_FIXTURE_FORM = re.compile(r"^fixture:(?P<name>[A-Za-z0-9._-]+\.json)$")
_EXTERNAL_FORM = re.compile(
    r"^external:(?P<path>/[^\s:]+):(?P<a>\d+)-(?P<b>\d+) read (?P<day>\d{4}-\d{2}-\d{2})$"
)


def load_surface():
    return json.loads(SURFACE.read_text(encoding="utf-8"))


def _line_range(match):
    a = int(match.group("a"))
    b = int(match.group("b") or a)
    return a, b


def evidence_problem(evidence, recorded=RECORDED, repo=REPO):
    """Return why ``evidence`` is not one of the four allowed forms, else None."""
    if not isinstance(evidence, str) or not evidence.strip():
        return "evidence is empty"
    if evidence.startswith("installed:"):
        # format only: CI does not hold that skill
        match = _INSTALLED_FORM.match(evidence)
        if not match:
            return f"bad installed form {evidence!r}"
        a, b = _line_range(match)
        return None if 1 <= a <= b else f"bad line range in {evidence!r}"
    if evidence.startswith("fixture:"):
        match = _FIXTURE_FORM.match(evidence)
        if not match:
            return f"bad fixture form {evidence!r}"
        if not (recorded / match.group("name")).is_file():
            return f"no fixture named {match.group('name')}"
        return None
    if evidence.startswith("external:"):
        # format only: a file outside the repository and outside any install
        match = _EXTERNAL_FORM.match(evidence)
        if not match:
            return f"bad external form {evidence!r}"
        a, b = _line_range(match)
        return None if 1 <= a <= b else f"bad line range in {evidence!r}"
    match = _REPO_FORM.match(evidence)
    if not match:
        return f"evidence {evidence!r} is in none of the four allowed forms"
    path = repo / match.group("path")
    if not path.is_file():
        return f"no repository file {match.group('path')}"
    a, b = _line_range(match)
    count = len(path.read_text(encoding="utf-8").splitlines())
    if not 1 <= a <= b <= count:
        return f"lines {a}-{b} are outside {match.group('path')} ({count} lines)"
    return None


def cited_text(evidence, repo=REPO):
    match = _REPO_FORM.match(evidence)
    path = repo / match.group("path")
    lines = path.read_text(encoding="utf-8").splitlines()
    a, b = _line_range(match)
    return "\n".join(lines[a - 1 : b])


def _status_and_evidence_problems(owner, item, recorded, repo):
    problems = []
    if item.get("status") not in STATUSES:
        problems.append(
            f"{owner}: status {item.get('status')!r} is not verified or UNVERIFIED"
        )
        return problems
    if item["status"] == "verified" or item.get("evidence"):
        why = evidence_problem(item.get("evidence"), recorded, repo)
        if why:
            problems.append(f"{owner}: {why}")
    return problems


def check_rows(doc, recorded=RECORDED, repo=REPO):
    """Return every problem found in a loaded ``api-surface.json`` (empty when sound)."""
    problems = []
    rows = doc.get("rows")
    if not isinstance(rows, list):
        return ["rows is not a list"]
    ids = [row.get("id") for row in rows if isinstance(row, dict)]
    if (
        len(rows) != len(EXPECTED)
        or set(ids) != set(EXPECTED)
        or len(set(ids)) != len(ids)
    ):
        problems.append(f"rows are not exactly the {len(EXPECTED)} expected ids: {ids}")
    for row in rows:
        if not isinstance(row, dict):
            problems.append("a row is not an object")
            continue
        name = row.get("id", "?")
        missing = ROW_KEYS - set(row)
        unknown = set(row) - ROW_KEYS - ROW_OPTIONAL
        if missing:
            problems.append(f"{name}: missing keys {sorted(missing)}")
        if unknown:
            problems.append(f"{name}: unknown keys {sorted(unknown)}")
        if missing:
            continue
        if row["method"] not in METHODS:
            problems.append(
                f"{name}: method {row['method']!r} is outside GET, POST, PUT"
            )
        if name in EXPECTED and (row["method"], row["path"]) != EXPECTED[name]:
            problems.append(f"{name}: method and path are not {EXPECTED[name]}")
        if not isinstance(row["write"], bool) or row["write"] != (name in WRITE_ROWS):
            problems.append(f"{name}: write flag is wrong")
        if not isinstance(row["keys"], list) or not all(
            isinstance(k, str) for k in row["keys"]
        ):
            problems.append(f"{name}: keys is not a list of strings")
        problems += _verbs_problems(name, row["verbs"])
        problems += _status_and_evidence_problems(name, row, recorded, repo)
        for fact in row.get("facts", []):
            label = f"{name}.{fact.get('name', '?')}"
            if FACT_KEYS - set(fact) or set(fact) - FACT_KEYS - FACT_OPTIONAL:
                problems.append(f"{label}: fact keys are wrong")
                continue
            if "verbs" in fact:
                problems += _verbs_problems(label, fact["verbs"])
            problems += _status_and_evidence_problems(label, fact, recorded, repo)
    return problems


def _verbs_problems(owner, verbs):
    if not isinstance(verbs, list) or not all(
        isinstance(v, str) and v.strip() for v in verbs
    ):
        return [f"{owner}: verbs is not a list of non-empty strings"]
    return []


def scan_fixtures(folder=RECORDED):
    """Return every problem found in a folder of recorded fixtures (empty when sound)."""
    problems = []
    files = sorted(p for p in folder.glob("*.json"))
    fixtures = [p for p in files if p.name != "index.json"]
    if len(fixtures) < MIN_FIXTURES:
        problems.append(
            f"only {len(fixtures)} fixtures, at least {MIN_FIXTURES} are needed"
        )
    index = None
    for path in files:
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            problems.append(f"{path.name} does not parse as JSON")
            continue
        if path.name == "index.json":
            index = value
        # index.json is prose (dates, line numbers): only pk_ and real ids are refused there
        found = idrules.problems(value, strict=path.name != "index.json")
        problems += [f"{path.name} {where}: {why}" for where, why in found]
    if index is None:
        return [*problems, "no index.json"]
    listed = [entry.get("file") for entry in index.get("fixtures", [])]
    for entry in index.get("fixtures", []):
        if not str(entry.get("source", "")).strip():
            problems.append(f"index.json: {entry.get('file')} has no source")
        if entry.get("file") == "index.json":
            problems.append("index.json lists itself")
        elif not (folder / str(entry.get("file"))).is_file():
            problems.append(f"index.json lists a missing file {entry.get('file')}")
    for path in fixtures:
        if listed.count(path.name) != 1:
            problems.append(
                f"{path.name} is listed {listed.count(path.name)} times in index.json"
            )
    return problems


# --- the real file -------------------------------------------------------------------


def test_the_real_file_passes_every_row_check():
    assert check_rows(load_surface()) == []


def test_nine_rows_with_the_nine_ids_methods_and_paths():
    rows = load_surface()["rows"]
    assert {row["id"]: (row["method"], row["path"]) for row in rows} == EXPECTED
    assert len(rows) == 9


def test_no_row_is_a_delete_and_no_method_is_outside_the_three():
    rows = load_surface()["rows"]
    assert all(row["method"] in METHODS for row in rows)
    assert not [row for row in rows if row["method"] == "DELETE"]


def test_only_the_three_writes_are_marked_write():
    assert {r["id"] for r in load_surface()["rows"] if r["write"]} == WRITE_ROWS


def test_the_unverified_rows_and_the_subtask_fact():
    rows = {row["id"]: row for row in load_surface()["rows"]}
    assert {
        i for i, r in rows.items() if r["status"] == "UNVERIFIED"
    } == UNVERIFIED_ROWS
    facts = {f["name"]: f for f in rows["get_task"]["facts"]}
    assert facts[SUBTASK_FACT]["status"] == "UNVERIFIED"
    update_facts = {f["name"]: f["status"] for f in rows["update_task"]["facts"]}
    assert update_facts == {
        "status_change": "UNVERIFIED",
        "assignees_rem": "UNVERIFIED",
        "name": "UNVERIFIED",
        "markdown_description": "UNVERIFIED",
    }


def test_every_row_has_a_verbs_list_and_the_probe_rows_name_probe():
    rows = {row["id"]: row for row in load_surface()["rows"]}
    assert all(isinstance(r["verbs"], list) for r in rows.values())
    for name in PROBE_ROWS:
        assert "probe" in rows[name]["verbs"], name
    assert (
        "probe" not in rows["get_members"]["verbs"]
    )  # the read half does not list the roster


def test_repository_evidence_cites_lines_that_say_what_the_row_claims():
    rows = {row["id"]: row for row in load_surface()["rows"]}
    for name, words in CITED_LINES_SAY.items():
        text = cited_text(rows[name]["evidence"])
        for word in words:
            assert word in text, (name, word)


def test_every_evidence_string_is_in_one_of_the_four_forms():
    surface = load_surface()
    seen = set()
    for row in surface["rows"]:
        for item in [row, *row.get("facts", [])]:
            if item["evidence"]:
                assert evidence_problem(item["evidence"]) is None, item
                seen.add(
                    item["evidence"].split(":", 1)[0] if ":" in item["evidence"] else ""
                )
    # the repo form (a path), installed, fixture and external are all in use
    assert {"installed", "fixture", "external"} <= seen
    assert any(s.startswith("src/") for s in seen)


def test_the_recorded_fixtures_pass_the_scan():
    assert scan_fixtures(RECORDED) == []


# --- paired negatives: break one thing in a copy, the check must fail ----------------


def _row(doc, name):
    return next(row for row in doc["rows"] if row["id"] == name)


def _mutations():
    def blank_verified_evidence(doc):
        _row(doc, "get_user")["evidence"] = ""

    def create_task_in_no_form(doc):
        _row(doc, "create_task")["evidence"] = "read from the throwaway script"

    def create_task_without_the_day(doc):
        _row(doc, "create_task")["evidence"] = "external:/tmp/it4-clickup-push.py:17-24"

    def repo_evidence_outside_the_file(doc):
        _row(doc, "get_user")["evidence"] = (
            "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:99999"
        )

    def repo_evidence_in_a_missing_file(doc):
        _row(doc, "get_user")["evidence"] = "src/nowhere/missing.py:1"

    def fixture_evidence_of_a_missing_fixture(doc):
        _row(doc, "get_user")["facts"][0]["evidence"] = "fixture:nothing.json"

    def installed_without_lines(doc):
        _row(doc, "get_members")["evidence"] = "installed:~/.claude/skills/x/clickup.py"

    def verbs_removed(doc):
        del _row(doc, "get_user")["verbs"]

    def verbs_not_strings(doc):
        _row(doc, "get_user")["verbs"] = ["probe", 3]

    def delete_row(doc):
        doc["rows"].append(
            {
                "id": "delete_task",
                "method": "DELETE",
                "path": "/task/{task_id}",
                "keys": [],
                "write": True,
                "status": "UNVERIFIED",
                "evidence": "",
                "verbs": [],
            }
        )

    def a_tenth_row(doc):
        doc["rows"].append(copy.deepcopy(_row(doc, "get_user")) | {"id": "get_other"})

    def a_row_with_a_wrong_path(doc):
        _row(doc, "get_list")["path"] = "/folder/{list_id}"

    def a_row_with_an_unknown_key(doc):
        _row(doc, "get_list")["owner"] = "someone"

    def a_status_that_is_neither_word(doc):
        _row(doc, "get_list")["status"] = "maybe"

    return [
        blank_verified_evidence,
        create_task_in_no_form,
        create_task_without_the_day,
        repo_evidence_outside_the_file,
        repo_evidence_in_a_missing_file,
        fixture_evidence_of_a_missing_fixture,
        installed_without_lines,
        verbs_removed,
        verbs_not_strings,
        delete_row,
        a_tenth_row,
        a_row_with_a_wrong_path,
        a_row_with_an_unknown_key,
        a_status_that_is_neither_word,
    ]


@pytest.mark.parametrize("mutate", _mutations(), ids=lambda f: f.__name__)
def test_a_broken_copy_of_the_file_fails_its_check(mutate):
    assert check_rows(load_surface()) == []  # the passing case beside it
    broken = copy.deepcopy(load_surface())
    mutate(broken)
    assert check_rows(broken) != []


def _copy_fixtures(tmp_path):
    folder = tmp_path / "recorded"
    shutil.copytree(RECORDED, folder, ignore=shutil.ignore_patterns("__pycache__"))
    return folder


def _edit(folder, name, edit):
    path = folder / name
    value = json.loads(path.read_text(encoding="utf-8"))
    edit(value)
    path.write_text(json.dumps(value), encoding="utf-8")


def test_fixture_scan_passes_on_a_copy_and_fails_on_each_break(tmp_path):
    folder = _copy_fixtures(tmp_path)
    assert scan_fixtures(folder) == []

    def broken(name, edit):
        target = tmp_path / f"broken-{name}-{edit.__name__}"
        shutil.copytree(folder, target)
        _edit(target, name, edit)
        return scan_fixtures(target)

    def a_token(value):
        value["user"]["username"] = "pk_000000_NOTAREALTOKEN"

    def a_real_id(value):
        value["user"]["id"] = 14226392

    def an_eight_digit_id(value):
        value["user"]["id"] = 12345678

    def a_task_id_in_the_real_shape(value):
        value["tasks"][0]["id"] = "86abc0001"

    def a_uuid_that_is_not_made_up(value):
        value["tasks"][0]["id"] = "12345678-1234-1234-1234-123456789012"

    def a_thirteen_digit_number_that_is_no_timestamp(value):
        value["tasks"][0]["date_closed"] = "9999999999999"

    for name, edit in [
        ("user.json", a_token),
        ("user.json", a_real_id),
        ("user.json", an_eight_digit_id),
        ("tasks-page-flag.json", a_task_id_in_the_real_shape),
        ("tasks-page-flag.json", a_uuid_that_is_not_made_up),
        ("tasks-page-flag.json", a_thirteen_digit_number_that_is_no_timestamp),
    ]:
        assert broken(name, edit) != [], (name, edit.__name__)


def test_fixture_scan_fails_on_an_unparsable_unlisted_missing_or_too_few_file(tmp_path):
    folder = _copy_fixtures(tmp_path)
    (folder / "extra.json").write_text("{}", encoding="utf-8")
    assert any("extra.json is listed 0 times" in p for p in scan_fixtures(folder))
    (folder / "extra.json").write_text("{not json", encoding="utf-8")
    assert any("does not parse" in p for p in scan_fixtures(folder))
    (folder / "extra.json").unlink()

    (folder / "user.json").unlink()  # still listed, and only ten fixtures remain
    problems = scan_fixtures(folder)
    assert any("lists a missing file user.json" in p for p in problems)
    assert any("only 10 fixtures" in p for p in problems)

    empty = tmp_path / "empty"
    empty.mkdir()
    assert scan_fixtures(empty) != []  # an empty folder fails


def test_fixture_scan_fails_on_a_source_less_entry_and_on_an_index_listing_itself(
    tmp_path,
):
    folder = _copy_fixtures(tmp_path)

    def blank_source(index):
        index["fixtures"][0]["source"] = " "

    _edit(folder, "index.json", blank_source)
    assert any("has no source" in p for p in scan_fixtures(folder))

    folder2 = _copy_fixtures(tmp_path / "second")

    def self_listing(index):
        index["fixtures"].append({"file": "index.json", "source": "itself"})

    _edit(folder2, "index.json", self_listing)
    assert any("lists itself" in p for p in scan_fixtures(folder2))


def test_the_id_rule_accepts_the_made_up_forms_and_refuses_the_real_ones():
    ok = [
        "task0001",
        "https://app.clickup.com/t/task0001",
        9000001,
        9999999,
        "1796000000000",
        "00000000-0000-4000-8000-000000000001",
        "Example task number 3",
    ]
    assert idrules.problems(ok) == []
    for bad in [
        "pk_1",
        "14226392",
        "901715162567",
        8999999,
        10000000,
        "86abc0001",
        "9999999999999",
        "43bdc469-92f0-47b0-b4e0-b6f436734609",
        "00000000-0000-4000-8000-0000000000aa",
    ]:
        assert idrules.problems([bad]) != [], bad
    assert idrules.problems({"pk_key": 1}) != []  # keys are scanned too


# === the cases that need the client (Task 5) ====================================================

api = load_api()
iterclick = load_iterclick()

HELPER_METHODS = {"request", "allow"}  # helpers, not API calls: they have no row
# the verbs built so far: the probe (C-0) and the nine of increment C-1; later increments add theirs here
BUILT_VERBS = {
    "probe",
    "intake",
    "import",
    "resume",
    "read",
    "derive",
    "texts",
    "preview",
    "status",
    "finish",
}
EXEMPT_VERBS = {
    "probe"
}  # "the probe is the verb that records facts" (design section 14)
# These three built verbs call no ClickUp row, so no row names them: resume reads only the run folder, texts only the run
# folder and the planning skill's worker, preview only files of the run. The assertion that a built verb is named by some
# row (a typo guard) is made for the other verbs only.
NO_CLICKUP_ROW = {"resume", "texts", "preview"}

# DEPARTURE FROM DESIGN 16, which says this test "fails while any fact a built verb uses is UNVERIFIED". The live read
# probe (C-0 read half) was never run and the request orders increment C-1 built on fixtures, so rows get_list and get_task
# of data/api-surface.json stay UNVERIFIED while five built read verbs use them (the preview prints the same five as
# findings of its part 4: iterclick.pending_reads()). This table holds exactly those five (verb, row) pairs, each with its
# reason. The guard fails on every other UNVERIFIED call or fact a built verb uses, and the table can only shrink: a test
# fails for a pair that is no longer UNVERIFIED (the row was verified by a recorded read: remove the pair) and for a pair
# no built verb uses. Never mark a row verified without a recorded read just to empty it.
NOT_READ_YET = "the C-0 live read has not been run (result-build-c0.md)"
PENDING_READS = {
    ("intake", "get_list"): NOT_READ_YET,
    ("import", "get_task"): NOT_READ_YET,
    ("read", "get_task"): NOT_READ_YET,
    ("derive", "get_task"): NOT_READ_YET,
    ("status", "get_task"): NOT_READ_YET,
}


def api_call_methods(cls):
    """The public methods of ``cls`` that make an API call (all but the helpers)."""
    return {
        name
        for name in dir(cls)
        if not name.startswith("_")
        and callable(getattr(cls, name))
        and name not in HELPER_METHODS
    }


def method_row_problems(methods, row_ids):
    problems = []
    for name in sorted(set(methods) - set(row_ids)):
        problems.append(f"method {name} has no row")
    for name in sorted(set(row_ids) - set(methods)):
        problems.append(f"row {name} names no method")
    return problems


def verb_table(doc):
    """``{verb: {row id: [fact names the verb uses]}}`` read from the ``verbs`` lists of the
    file: a verb uses a row when the row's list names it, and a fact when the fact's own
    list names it, or, when the fact has none, when its row's list does."""
    table = {}
    for row in doc["rows"]:
        for verb in row["verbs"]:
            facts = [
                fact["name"]
                for fact in row.get("facts", [])
                if verb in fact.get("verbs", row["verbs"])
            ]
            table.setdefault(verb, {})[row["id"]] = facts
    return table


def unverified_calls_used(table, rows, verbs=None):
    """The UNVERIFIED rows and the UNVERIFIED facts (of any row) that the verbs of ``table``
    use, as ``(verb, "row")`` or ``(verb, "row.fact")`` pairs, sorted. ``rows`` is a list of
    rows with ``id``, ``status`` and ``facts``; ``verbs`` limits the verbs looked at."""
    by_id = {row["id"]: row for row in rows}
    found = []
    for verb, used in table.items():
        if verbs is not None and verb not in verbs:
            continue
        for row_id, fact_names in used.items():
            row = by_id[row_id]
            if row["status"] == "UNVERIFIED":
                found.append((verb, row_id))
            facts = {f["name"]: f for f in row.get("facts", [])}
            for name in fact_names:
                if facts[name]["status"] == "UNVERIFIED":
                    found.append((verb, f"{row_id}.{name}"))
    return sorted(found)


def guard_failures(table, rows, built=BUILT_VERBS, exempt=EXEMPT_VERBS, pending=()):
    """What the guard fails on: an UNVERIFIED call or fact used by a built verb that is
    not exempt and not in ``pending`` (the pairs of ``PENDING_READS``; none by default,
    the raw guard)."""
    used = unverified_calls_used(table, rows, verbs=set(built) - set(exempt))
    return [pair for pair in used if pair not in set(pending)]


def pending_problems(
    table, rows, pending=PENDING_READS, built=BUILT_VERBS, exempt=EXEMPT_VERBS
):
    """The pairs of ``pending`` that no longer hold: no built verb uses them as UNVERIFIED
    (the row or fact is verified now, or the verb does not use it, or is not built)."""
    used = set(unverified_calls_used(table, rows, verbs=set(built) - set(exempt)))
    return [
        f"({verb}, {what}) is listed as pending but no built verb uses it as UNVERIFIED: remove it"
        for verb, what in sorted(pending)
        if (verb, what) not in used
    ]


MADE_UP_ROWS = [
    {"id": "r_ok", "status": "verified", "facts": []},
    {"id": "r_new", "status": "UNVERIFIED", "facts": []},
    {
        "id": "r_part",
        "status": "verified",
        "facts": [
            {"name": "known", "status": "verified"},
            {"name": "status change", "status": "UNVERIFIED"},
        ],
    },
]


def test_every_public_client_method_but_the_helpers_has_exactly_one_row():
    ids = [row["id"] for row in load_surface()["rows"]]
    assert len(ids) == len(set(ids))
    assert method_row_problems(api_call_methods(api.Client), ids) == []
    assert api_call_methods(api.Client) == set(EXPECTED)
    assert "delete_task" not in api_call_methods(api.Client)


def test_a_method_without_a_row_and_a_row_without_a_method_are_found():
    methods = api_call_methods(api.Client)
    ids = [row["id"] for row in load_surface()["rows"]]
    assert method_row_problems(methods | {"get_other"}, ids) == [
        "method get_other has no row"
    ]
    assert method_row_problems(methods, [*ids, "delete_task"]) == [
        "row delete_task names no method"
    ]
    # the helpers are not API calls: counting them as methods would need two more rows
    assert len(method_row_problems(methods | HELPER_METHODS, ids)) == 2


def test_a_made_up_verb_that_uses_an_unverified_row_is_returned():
    table = {"other": {"r_ok": [], "r_new": []}}
    assert unverified_calls_used(table, MADE_UP_ROWS) == [("other", "r_new")]


def test_a_made_up_verb_that_uses_an_unverified_fact_of_a_verified_row_is_returned():
    table = {"other": {"r_part": ["known", "status change"]}}
    assert unverified_calls_used(table, MADE_UP_ROWS) == [
        ("other", "r_part.status change")
    ]


def test_a_made_up_verb_that_uses_only_verified_rows_and_facts_gives_nothing():
    table = {"other": {"r_ok": [], "r_part": ["known"]}}
    assert unverified_calls_used(table, MADE_UP_ROWS) == []


def test_the_probe_is_exempt_and_another_built_verb_is_not():
    table = {
        "probe": {"r_new": [], "r_part": ["status change"]},
        "other": {"r_new": []},
    }
    # the passing case: only the probe is built, and it records facts
    assert guard_failures(table, MADE_UP_ROWS, built={"probe"}) == []
    # a second built verb is held to the rule
    assert guard_failures(table, MADE_UP_ROWS, built={"probe", "other"}) == [
        ("other", "r_new")
    ]
    # a verb that is not built is not looked at
    assert guard_failures(table, MADE_UP_ROWS, built={"probe"}, exempt=set()) == [
        ("probe", "r_new"),
        ("probe", "r_part.status change"),
    ]


def test_the_verb_table_is_read_from_the_verbs_lists_of_the_real_file():
    table = verb_table(load_surface())
    assert {"get_user", "get_list", "get_task"} <= set(table["probe"])
    assert "get_members" not in table["probe"]
    # a fact with its own verbs list is used only by those verbs
    assert table["probe"]["get_task"] == [SUBTASK_FACT]
    assert table["apply"]["get_task"] == []
    # a fact with no list of its own follows its row
    assert table["apply"]["update_task"] == [
        "status_change",
        "assignees_rem",
        "name",
        "markdown_description",
    ]


def test_the_guard_reads_the_real_file_and_passes_today_with_the_pending_table():
    doc = load_surface()
    table = verb_table(doc)
    assert BUILT_VERBS == {"probe", *iterclick.VERBS}  # the nine of C-1 and the probe
    assert len(BUILT_VERBS) == 10
    # a built verb that calls ClickUp and that no row names would be a typo
    assert BUILT_VERBS - NO_CLICKUP_ROW <= set(table)
    assert guard_failures(table, doc["rows"], pending=PENDING_READS) == []
    assert pending_problems(table, doc["rows"]) == []


def test_the_three_verbs_without_a_clickup_row_are_named_by_no_row():
    # the list cannot go stale: a verb that a row names is no longer one of the three
    assert NO_CLICKUP_ROW <= BUILT_VERBS
    assert not NO_CLICKUP_ROW & set(verb_table(load_surface()))
    assert {
        v for v, _ in iterclick.C1_READS
    } == BUILT_VERBS - EXEMPT_VERBS - NO_CLICKUP_ROW


def test_the_table_of_the_file_agrees_with_the_reads_the_preview_lists():
    # the preview prints iterclick.pending_reads() (built from iterclick.C1_READS): the same five pairs as the table here,
    # and the C1_READS pairs are the rows the verbs lists of the file give the six verbs that call ClickUp
    doc = load_surface()
    shown = {(p["verb"], p["row"]) for p in iterclick.pending_reads(doc["rows"])}
    assert shown == set(PENDING_READS)
    calling = BUILT_VERBS - EXEMPT_VERBS - NO_CLICKUP_ROW
    from_file = {
        (verb, row)
        for verb, used in verb_table(doc).items()
        if verb in calling
        for row in used
    }
    assert from_file == set(iterclick.C1_READS)


def test_every_pending_pair_has_the_reason_and_is_a_pair_of_a_built_verb_and_a_row():
    ids = {row["id"] for row in load_surface()["rows"]}
    for (verb, row), reason in PENDING_READS.items():
        assert verb in BUILT_VERBS - EXEMPT_VERBS and row in ids
        assert reason == "the C-0 live read has not been run (result-build-c0.md)"
    assert set(PENDING_READS) == {
        ("intake", "get_list"),
        ("import", "get_task"),
        ("read", "get_task"),
        ("derive", "get_task"),
        ("status", "get_task"),
    }


def test_the_raw_guard_on_the_real_file_fails_for_the_five_pairs_without_the_table():
    doc = load_surface()
    table = verb_table(doc)
    assert guard_failures(table, doc["rows"]) == sorted(PENDING_READS)
    assert guard_failures(table, doc["rows"], built={"intake"}) == [
        ("intake", "get_list")
    ]


def test_the_guard_on_the_real_file_fails_for_a_verb_that_uses_an_unverified_call():
    # the negative beside the passing case: the same file, with later verbs counted as built
    doc = load_surface()
    table = verb_table(doc)
    failures = guard_failures(table, doc["rows"], built={"apply"})
    assert ("apply", "post_comment") in failures
    assert ("apply", "update_task.status_change") in failures
    assert ("apply", "get_task") in failures
    # the table does not hold them back
    failures = guard_failures(
        table, doc["rows"], built={"apply"}, pending=PENDING_READS
    )
    assert ("apply", "post_comment") in failures
    assert ("apply", "update_task.status_change") in failures
    assert ("apply", "get_task") in failures
    # a verb that uses only verified calls and facts passes
    assert guard_failures(table, doc["rows"], built={"finish"}) == []


def test_a_made_up_built_verb_that_uses_post_comment_or_an_update_fact_is_returned_with_the_table():
    doc = load_surface()
    table = verb_table(doc)
    built = BUILT_VERBS | {"other"}
    # the passing case: without the made-up verb the table holds everything back
    assert guard_failures(table, doc["rows"], built=built, pending=PENDING_READS) == []
    table["other"] = {"post_comment": [], "update_task": ["status_change"]}
    assert guard_failures(table, doc["rows"], built=built, pending=PENDING_READS) == [
        ("other", "post_comment"),
        ("other", "update_task.status_change"),
    ]
    # a made-up verb that reads the pending rows is held back by the table only when the pair is listed
    table["other"] = {"get_list": [], "get_task": []}
    assert guard_failures(table, doc["rows"], built=built, pending=PENDING_READS) == [
        ("other", "get_list"),
        ("other", "get_task"),
    ]


def test_an_unlisted_unverified_use_of_a_built_verb_fails_the_guard():
    doc = load_surface()
    table = verb_table(doc)
    shorter = {pair: why for pair, why in PENDING_READS.items() if pair[0] != "derive"}
    assert guard_failures(table, doc["rows"], pending=shorter) == [
        ("derive", "get_task")
    ]


def _verified_copy(doc, row_id):
    copy_ = copy.deepcopy(doc)
    _row(copy_, row_id)["status"] = "verified"
    return copy_


def test_a_pair_that_is_no_longer_unverified_fails_the_shrinking_check():
    doc = load_surface()
    assert pending_problems(verb_table(doc), doc["rows"]) == []  # the passing case
    # the live read recorded get_list: the row is verified, the intake pair has to go
    done = _verified_copy(doc, "get_list")
    problems = pending_problems(verb_table(done), done["rows"])
    assert len(problems) == 1 and "(intake, get_list)" in problems[0]
    # the same for get_task: four pairs
    done = _verified_copy(doc, "get_task")
    assert len(pending_problems(verb_table(done), done["rows"])) == 4
    # and the guard itself is still quiet (the verified row is fine), so only this check catches the stale table
    assert guard_failures(verb_table(done), done["rows"], pending=PENDING_READS) == []


def test_a_pair_that_no_built_verb_uses_fails_the_shrinking_check():
    doc = load_surface()
    table, rows = verb_table(doc), doc["rows"]
    for pair in [
        ("finish", "list_tasks"),  # a built verb, a verified row
        ("apply", "post_comment"),  # an UNVERIFIED row, a verb that is not built
        ("intake", "get_task"),  # a built verb that does not use the row
        ("probe", "get_list"),  # an exempt verb
    ]:
        problems = pending_problems(table, rows, pending={**PENDING_READS, pair: "x"})
        assert len(problems) == 1 and f"({pair[0]}, {pair[1]})" in problems[0], pair


def test_the_reworded_note_names_no_repository_person_or_workspace():
    text = SURFACE.read_text(encoding="utf-8")
    names = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(n) for n in DENY_NAMES), re.I)
    assert names.search(text) is None
    assert not [p for p in LITERAL_PATTERNS.values() if p.search(text)]
    note = _row(load_surface(), "get_members")["note"]
    assert "installed copy of the work report skill's script" in note
    assert (
        "verified live on 2026-10-30" in note
    )  # where the shapes were recorded is kept
    # the negative: the wording before the change names a repository and is found
    old = note.replace(
        "script;", "script (its source lives in the IronFlow repository);"
    )
    assert names.search(old)
