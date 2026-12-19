"""The names the release writes are the names the watcher reads (design section 14, "names match the watcher").

The skill copies the watcher's words into `data/release-pieces.json` and into the `release` block of the team config. This test compares those
copies with the watcher (`src/superclaude/cli/issue_watch/`) and with the `/sc:issue --prepare` helper, reading every file as text: nothing
of the watcher or the helper is imported, run or changed. A copied word that drifts makes `drift()` name it, and the paired negative cases below
show that each kind of drift is caught in a temporary copy of the data file.
"""

import ast
import json
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
SKILL = REPO / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
WATCH = REPO / "src" / "superclaude" / "cli" / "issue_watch"
HELPER = (
    REPO
    / "src"
    / "superclaude"
    / "skills"
    / "sc-issue-protocol"
    / "scripts"
    / "issue_prepare.py"
)
PIECES = SKILL / "data" / "release-pieces.json"
TEAM = Path(__file__).parent / "fixtures" / "team-sample.json"


def constants(path: Path) -> dict:
    """The module-level `NAME = <literal>` values of a file, read as text (an assignment that is not a literal is left out)."""
    found = {}
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        target = (
            node.targets[0]
            if isinstance(node, ast.Assign) and len(node.targets) == 1
            else getattr(node, "target", None)
        )
        if isinstance(target, ast.Name) and getattr(node, "value", None) is not None:
            try:
                found[target.id] = ast.literal_eval(node.value)
            except ValueError:
                pass
    return found


def drift(pieces: dict, release: dict) -> list[str]:
    """Every place a copied word differs from the watcher's or the helper's: an empty list means the names match."""
    predicates, cycle, launch, audit = (
        constants(WATCH / f"{n}.py") for n in ("predicates", "cycle", "launch", "audit")
    )
    helper = constants(HELPER)
    items_query = constants(WATCH / "github.py")["PROJECT_ITEMS_QUERY"]
    out = []

    def same(label: str, ours, theirs):
        if ours != theirs:
            out.append(f"{label}: {ours!r} is not {theirs!r}")

    # the release block of the team config
    same(
        "release.trigger_label",
        release["trigger_label"],
        cycle["DEFAULT_TRIGGER_LABEL"],
    )
    same(
        "release.approved_field",
        release["approved_field"],
        predicates["APPROVAL_FIELD_NAME"],
    )
    same(
        "release.approved_option",
        release["approved_option"],
        predicates["APPROVAL_FIELD_VALUE"],
    )
    for field in ("status_field", "pipeline_field"):
        if f'fieldValueByName(name: "{release[field]}")' not in items_query:
            out.append(
                f"release.{field}: {release[field]!r} is not read by the watcher's items query"
            )
    if release["status_word"] not in pieces["status_words"]:
        out.append(
            f"release.status_word: {release['status_word']!r} is not a status word"
        )

    # the Status and Pipeline vocabularies against the watcher
    same(
        "acting_statuses",
        pieces["acting_statuses"],
        list(predicates["ALLOWED_STATUSES"]),
    )
    same("stage_of_status", pieces["stage_of_status"], launch["STAGE_OF_STATUS"])
    same("ready_status", pieces["ready_status"], launch["READY_STATUS"])
    same(
        "pipeline_args",
        pieces["pipeline_args"],
        {k: v for k, v in launch["PIPELINE_ARGS"].items() if k is not None},
    )
    same(
        "level_words values",
        sorted(pieces["level_words"].values()),
        sorted(k for k in launch["PIPELINE_ARGS"] if k is not None),
    )
    same(
        "approval_field_name",
        pieces["approval_field_name"],
        predicates["APPROVAL_FIELD_NAME"],
    )
    same(
        "approval_field_value",
        pieces["approval_field_value"],
        predicates["APPROVAL_FIELD_VALUE"],
    )

    # the watcher's skip words: each one a `skip` row of the closed reason table, spelled the same
    table = audit["REASON_TABLE"]
    for word in pieces["watcher_skip_words"]:
        if word not in table:
            out.append(f"watcher_skip_words: {word!r} is not a row of REASON_TABLE")
        elif table[word][0] != "skip":
            out.append(
                f"watcher_skip_words: {word!r} is a {table[word][0]} row of REASON_TABLE, not a skip row"
            )

    # the constants copied from the helper of `/sc:issue --prepare`
    same("status_words", pieces["status_words"], helper["STATUS_WORDS"])
    same(
        "refused_status_words",
        pieces["refused_status_words"],
        list(helper["REFUSED_STATUS_WORDS"]),
    )
    same("level_words", pieces["level_words"], helper["LEVEL_WORDS"])
    same(
        "approval_field_name (helper)",
        pieces["approval_field_name"],
        helper["APPROVAL_FIELD_NAME"],
    )
    same(
        "approval_field_value (helper)",
        pieces["approval_field_value"],
        helper["APPROVAL_FIELD_VALUE"],
    )
    same(
        "builtin_trigger_label",
        pieces["builtin_trigger_label"],
        helper["BUILTIN_TRIGGER_LABEL"],
    )
    return out


def release_block() -> dict:
    return json.loads(TEAM.read_text(encoding="utf-8"))["release"]


def pieces_copy(tmp_path: Path, change) -> dict:
    """A temporary copy of `release-pieces.json` with one change applied; the real file is never touched."""
    data = json.loads(PIECES.read_text(encoding="utf-8"))
    change(data)
    copy = tmp_path / "release-pieces.json"
    copy.write_text(json.dumps(data), encoding="utf-8")
    return json.loads(copy.read_text(encoding="utf-8"))


def test_the_names_of_the_release_match_the_watcher_and_the_helper():
    assert drift(json.loads(PIECES.read_text(encoding="utf-8")), release_block()) == []


def test_the_constants_are_read_as_text_and_the_watcher_files_stay_unimported():
    watcher = constants(WATCH / "predicates.py")
    assert (
        watcher["APPROVAL_FIELD_NAME"] == "Approved"
        and watcher["ALLOWED_STATUSES"][0] == "Research"
    )
    assert constants(WATCH / "audit.py")["REASON_TABLE"]["not_approved"] == ("skip", 0)
    assert (
        None in constants(WATCH / "launch.py")["PIPELINE_ARGS"]
    )  # a literal with a `None` key reads fine as text


# each case changes one copied word in the data file; every one of them must be named by `drift`
CHANGES = {
    "status word": lambda d: d["status_words"].update(ready="Ready!"),
    "refused status word": lambda d: d["refused_status_words"].append("debug"),
    "acting status": lambda d: d["acting_statuses"].remove("Debug"),
    "stage of a status": lambda d: d["stage_of_status"].update(Plan="planning"),
    "ready status": lambda d: d.update(ready_status="Go"),
    "pipeline level word": lambda d: d["level_words"].update(full="Complete"),
    "pipeline argument": lambda d: d["pipeline_args"].update(Worktree="tree"),
    "approval field name": lambda d: d.update(approval_field_name="Approval"),
    "approval field value": lambda d: d.update(approval_field_value="Approved"),
    "trigger label": lambda d: d.update(builtin_trigger_label="issue-watch:go"),
    "skip word spelled differently": lambda d: d["watcher_skip_words"].__setitem__(
        0, "Unassigned"
    ),
    "skip word absent from REASON_TABLE": lambda d: d["watcher_skip_words"].append(
        "not_a_watcher_reason"
    ),
    "skip word that is a cycle row": lambda d: d["watcher_skip_words"].append(
        "disabled"
    ),
}


@pytest.mark.parametrize("name", sorted(CHANGES))
def test_a_changed_copy_of_one_word_is_named_by_the_drift_check(name, tmp_path):
    assert drift(pieces_copy(tmp_path, CHANGES[name]), release_block()) != []


def test_a_skip_word_absent_from_the_reason_table_is_named_in_the_report(tmp_path):
    report = drift(
        pieces_copy(tmp_path, CHANGES["skip word absent from REASON_TABLE"]),
        release_block(),
    )
    assert report == [
        "watcher_skip_words: 'not_a_watcher_reason' is not a row of REASON_TABLE"
    ]


@pytest.mark.parametrize(
    "field,word",
    [
        ("trigger_label", "issue-watch:go"),
        ("approved_field", "Approval"),
        ("approved_option", "Approved"),
        ("status_field", "State"),
        ("pipeline_field", "Level"),
        ("status_word", "go"),
    ],
)
def test_a_changed_release_name_of_the_team_config_is_named_by_the_drift_check(
    field, word
):
    release = {**release_block(), field: word}
    assert drift(json.loads(PIECES.read_text(encoding="utf-8")), release) != []
