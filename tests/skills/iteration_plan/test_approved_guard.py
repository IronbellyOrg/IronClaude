"""The Approved write (design sections 11.1, 11.2 and 14): one function holds it, it is guarded, and a static scan keeps it the only one.

`Approved` starts agents on a watched repository. Every negative below refuses with no write call, beside the passing story."""

import ast
import json
import re
import shutil
from datetime import datetime, timezone

import pytest
from lib import gh
from lib import live as livemod

from .conftest import SKILL, FakeGh, ok

WEB = "sample-org/web"
APPROVED_YES = [
    {"issue_field_name": "Approved", "single_select_option": {"name": "Yes"}}
]
TEXT = "issue-field-values"
SCRIPTS = SKILL / "scripts"


# ---------------------------------------------------------------- the static scan
def _sites(source: str) -> list:
    """(first line, last line) of the two functions that may hold the text: `Gh.write` (a method of class Gh) and the module-level set_approved."""
    tree = ast.parse(source)
    out = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == "set_approved":
            out.append((node.lineno, node.end_lineno))
        if isinstance(node, ast.ClassDef) and node.name == "Gh":
            out += [
                (m.lineno, m.end_lineno)
                for m in node.body
                if isinstance(m, ast.FunctionDef) and m.name == "write"
            ]
    return out


def _json_hits(node, path=()):
    if isinstance(node, str):
        if TEXT in node:
            yield path
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from _json_hits(v, path + (k,))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _json_hits(v, path + (i,))


def scan(root) -> list:
    """Every place under the skill folder where the text of an issue-field-values write stands outside its three named sites:
    the `approved` entry of `write_calls` in data/release-pieces.json (by its key path), `Gh.write` and `set_approved()` in lib/gh.py."""
    found = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if TEXT not in text:
            continue
        rel = p.relative_to(root).as_posix()
        if rel == "data/release-pieces.json":
            for path in _json_hits(json.loads(text)):
                if path != ("write_calls", "approved", "path"):
                    found.append((rel, "/".join(map(str, path))))
        elif rel == "scripts/lib/gh.py":
            sites = _sites(text)
            for n, ln in enumerate(text.splitlines(), 1):
                if TEXT in ln and not any(a <= n <= b for a, b in sites):
                    found.append((rel, f"line {n}"))
        else:
            found.append((rel, "the text of the write"))
    return found


WRITE_LINE = re.compile(r"-X|--input|POST|PATCH|PUT|DELETE|\.post\(|\.put\(")


WRITE_WORDS = {"-X", "--input", "--method", "POST", "PATCH", "PUT", "DELETE"}


def approved_arguments(root) -> list:
    """Argument lists of the scripts that name the field `Approved` beside a write marker (a method flag, an input flag or a write verb):
    every other argument list that names it is a read. Each list or tuple literal and each call is judged whole, however it is laid out."""
    out = []
    for p in sorted((root / "scripts").rglob("*.py")):
        tree = ast.parse(p.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, (ast.List, ast.Tuple)):
                items = node.elts
            elif isinstance(node, ast.Call):
                items = [*node.args, *(k.value for k in node.keywords)]
            else:
                continue
            words = {
                i.value
                for i in items
                if isinstance(i, ast.Constant) and isinstance(i.value, str)
            }
            if "Approved" in words and words & WRITE_WORDS:
                out.append((p.relative_to(root).as_posix(), node.lineno))
    return out


def test_the_text_of_the_write_stands_at_its_three_named_sites_and_nowhere_else():
    assert scan(SKILL) == []
    table = json.loads((SKILL / "data" / "release-pieces.json").read_text())
    assert list(_json_hits(table)) == [("write_calls", "approved", "path")]
    gh_text = (SKILL / "scripts" / "lib" / "gh.py").read_text()
    assert TEXT in gh_text  # set_approved() names it in its own text
    assert approved_arguments(SKILL) == []


@pytest.fixture
def copy_of_skill(tmp_path):
    dest = tmp_path / "skill"
    shutil.copytree(SKILL, dest, ignore=shutil.ignore_patterns("__pycache__"))
    return dest


PLANT = f"gh api -X POST repos/o/r/issues/1/{TEXT} --input x.json"


@pytest.mark.parametrize(
    "rel",
    [
        "scripts/lib/render.py",  # a second write in a script
        "templates/build/status.md",  # in a template
        "refs/approve.md",  # in a ref
        "SKILL.md",  # in the skill file
    ],
)
def test_a_second_write_planted_in_a_script_a_template_a_ref_or_the_skill_file_fails_the_scan(
    copy_of_skill, rel
):
    p = copy_of_skill / rel
    p.write_text(p.read_text() + "\n" + PLANT + "\n")
    assert scan(copy_of_skill) == [(rel, "the text of the write")]


def test_a_second_entry_planted_in_the_release_table_fails_the_scan(copy_of_skill):
    p = copy_of_skill / "data" / "release-pieces.json"
    data = json.loads(p.read_text())
    data["write_calls"]["approved-again"] = dict(data["write_calls"]["approved"])
    p.write_text(json.dumps(data))
    assert scan(copy_of_skill) == [
        ("data/release-pieces.json", "write_calls/approved-again/path")
    ]


def test_a_second_function_of_gh_py_holding_the_text_fails_the_scan(copy_of_skill):
    p = copy_of_skill / "scripts" / "lib" / "gh.py"
    p.write_text(
        p.read_text() + f'\n\ndef second():\n    return "repos/o/r/issues/1/{TEXT}"\n'
    )
    found = scan(copy_of_skill)
    assert len(found) == 1 and found[0][0] == "scripts/lib/gh.py"


def test_an_argument_list_that_writes_the_approved_field_outside_the_sites_fails_the_scan(
    copy_of_skill,
):
    p = copy_of_skill / "scripts" / "lib" / "render.py"
    before = len(p.read_text().splitlines())
    p.write_text(
        p.read_text()
        + '\nARGS = [\n    "api",\n    "-X",\n    "POST",\n    "repos/o/r/x",\n    "--field",\n    "Approved",\n]\n'
    )
    assert approved_arguments(copy_of_skill) == [("scripts/lib/render.py", before + 2)]
    p.write_text(
        p.read_text()
        + '\nread_it(["api", "repos/o/r/issues/1", "--jq", "Approved"], "Approved")\n'
    )
    assert (
        len(approved_arguments(copy_of_skill)) == 1
    )  # a read that names the field is not a write


# ---------------------------------------------------------------- Gh.write("approved") is reachable from set_approved only
def clock(second):
    return datetime(2026, 12, 14, 10, 0, second, tzinfo=timezone.utc)


def make_fake(login="kim-sample"):
    fake = FakeGh()
    fake.on(lambda a: a[:2] == ["api", "user"], ok(login + "\n"))
    fake.on(
        lambda a: "-X" in a,
        ok(json.dumps({"number": 12, "issue_field_values": APPROVED_YES})),
    )
    fake.on(  # the issue reads Approved only once a write call has been made
        lambda a: (
            a[:2] == ["api", f"repos/{WEB}/issues/12"] and bool(fake.write_calls())
        ),
        ok(json.dumps({"number": 12, "issue_field_values": APPROVED_YES})),
    )
    fake.on(
        lambda a: a[:2] == ["api", f"repos/{WEB}/issues/12"],
        ok(json.dumps({"number": 12, "issue_field_values": []})),
    )
    return fake


def bound(team_config, fake):
    return gh.Gh(team_config, transport=fake, sleep=lambda s: None)


def good(**changes):
    """A context in which every condition holds: the story's other rows are written, the label is two seconds old, nothing blocks."""
    rows = [
        {"action id": "a-1", "kind": "trigger-label", "blocks approved": ""},
        {"action id": "a-2", "kind": "pipeline", "blocks approved": ""},
        {"action id": "a-3", "kind": "iteration", "blocks approved": "no"},
    ]
    base = dict(
        login="kim-sample",
        writer_login="kim-sample",
        writer_role="approver",
        writer_person="kim",
        owner_person="lou",
        owner_login="lou-sample",
        plan_hash="H1",
        approval={"id": "A1", "plan_hash": "H1", "without": "", "line": "approve"},
        kind_on=True,
        story_rows=rows,
        states={"a-1": "verified", "a-2": "already-correct", "a-3": "left-alone"},
        approved_value="",
        label_time=clock(1),
        clock=clock(3),
        approver_rule="yes",
        open_blockers=[],
        hard_prereqs=["WEB-3:closed"],
        blocker_read="ok",
        assignees=["lou-sample"],
        repo=WEB,
        number=12,
        field_id="FIELD_1",
    )
    base.update(changes)
    return gh.ApprovedCtx(**base)


def test_a_write_of_approved_from_anywhere_but_set_approved_raises_and_makes_no_call(
    team_config, tmp_path
):
    fake = make_fake()
    g = bound(team_config, fake)
    body = {"issue_field_values": [{"field_id": "FIELD_1", "value": "Yes"}]}
    args, text = g.build_write(
        "approved", repo=WEB, number=12, body=body, tmp_dir=tmp_path
    )
    with pytest.raises(gh.GhError) as ei:
        g.write("approved", args, text, tmp_path)
    assert ei.value.code == "E-ITER-REPO-REFUSED" and "set_approved" in ei.value.message
    assert fake.write_calls() == []


def test_the_passing_story_makes_exactly_one_write_call_and_reads_back_yes(
    team_config, tmp_path
):
    fake = make_fake()
    g = bound(team_config, fake)
    before = g.api_json(f"repos/{WEB}/issues/12")
    assert (
        livemod.approved_value(before, "Approved") == ""
    )  # nothing is approved until the write
    res = gh.set_approved(g, good(), tmp_path)
    assert res.rc == 0
    calls = fake.write_calls()
    assert len(calls) == 1
    assert calls[0][:4] == ["api", "-X", "POST", f"repos/{WEB}/issues/12/{TEXT}"]
    sent = json.loads((tmp_path / calls[0][5].split("/")[-1]).read_text())
    assert sent == {"issue_field_values": [{"field_id": "FIELD_1", "value": "Yes"}]}
    after = g.api_json(f"repos/{WEB}/issues/12")
    assert livemod.approved_value(after, "Approved") == "Yes"
    assert gh.approved_refusals(good()) == []


def test_the_write_sets_the_one_configured_option_and_nothing_else(
    team_config, tmp_path
):
    fake = make_fake()
    g = bound(team_config, fake)
    real = g.build_write
    for bad in (
        {"issue_field_values": []},
        {"issue_field_values": [{"field_id": "F", "value": "No"}]},
        {
            "issue_field_values": [
                {"field_id": "F", "value": "Yes"},
                {"field_id": "G", "value": "Yes"},
            ]
        },
        {"issue_field_values": [{"field_id": "F", "value": "Yes", "extra": 1}]},
        {"labels": ["x"]},
    ):
        g.build_write = lambda call, bad=bad, **kw: real(call, **{**kw, "body": bad})
        with (
            pytest.raises(gh.GhError) as ei
        ):  # the call is made from set_approved itself: only the body check can refuse it
            gh.set_approved(g, good(), tmp_path)
        assert "one configured Approved option" in ei.value.message
    assert fake.write_calls() == []


# ---------------------------------------------------------------- each condition refuses, beside the passing story
def refuses(team_config, tmp_path, code, **changes):
    fake = make_fake(changes.pop("account", "kim-sample"))
    g = bound(team_config, fake)
    with pytest.raises(gh.GhError) as ei:
        gh.set_approved(g, good(**changes), tmp_path)
    assert ei.value.code == code, ei.value.message
    assert fake.write_calls() == []
    return ei.value


def test_an_authenticated_account_other_than_the_writer_is_refused(
    team_config, tmp_path
):
    refuses(team_config, tmp_path, "E-ITER-WRITER", account="someone-else")


def test_a_writer_whose_person_is_not_the_approver_is_refused(team_config, tmp_path):
    refuses(team_config, tmp_path, "E-ITER-WRITER", writer_role="member")


def test_no_approvals_row_is_refused(team_config, tmp_path):
    refuses(team_config, tmp_path, "E-ITER-NOT-APPROVED", approval=None)


def test_a_stale_plan_hash_is_refused(team_config, tmp_path):
    refuses(team_config, tmp_path, "E-ITER-NOT-APPROVED", plan_hash="H2")


def test_an_approval_line_that_drops_approved_is_refused(team_config, tmp_path):
    refuses(
        team_config,
        tmp_path,
        "E-ITER-KIND-NOT-APPROVED",
        approval={"id": "A1", "plan_hash": "H1", "without": "status,approved"},
    )


def test_a_story_with_a_left_alone_row_that_blocks_approved_is_refused(
    team_config, tmp_path
):
    rows = [{"action id": "a-1", "kind": "assignee-add", "blocks approved": "yes"}]
    refuses(
        team_config,
        tmp_path,
        "E-ITER-WRITE-FAILED",
        story_rows=rows,
        states={"a-1": "left-alone"},
    )


def test_condition_a_an_earlier_row_that_failed_or_drifted_or_was_not_run_is_refused(
    team_config, tmp_path
):
    for st in ("failed", "drift", "restricted", "skipped-closed", "intent", None):
        states = {"a-1": "verified", "a-2": st, "a-3": "left-alone"}
        err = refuses(team_config, tmp_path, "E-ITER-WRITE-FAILED", states=states)
        assert err.message.startswith("(a)")


def test_condition_b_a_label_in_the_same_second_as_the_clock_is_refused_and_the_next_second_passes(
    team_config, tmp_path
):
    err = refuses(
        team_config,
        tmp_path,
        "E-ITER-WRITE-FAILED",
        label_time=clock(3),
        clock=clock(3),
    )
    assert err.message.startswith("(b)")
    assert (
        gh.approved_refusals(good(label_time=clock(3), clock=clock(4))) == []
    )  # a whole second later
    refuses(team_config, tmp_path, "E-ITER-WRITE-FAILED", label_time=None)
    refuses(team_config, tmp_path, "E-ITER-WRITE-FAILED", clock=None)


def test_condition_c_an_approved_issue_and_an_unreadable_approval_are_refused(
    team_config, tmp_path
):
    assert refuses(
        team_config, tmp_path, "E-ITER-WRITE-FAILED", approved_value="Yes"
    ).message.startswith("(c)")
    assert (
        "cannot be read"
        in refuses(
            team_config, tmp_path, "E-ITER-WRITE-FAILED", approved_value="unknown"
        ).message
    )


@pytest.mark.parametrize("rule", ["no", "unknown", ""])
def test_condition_d_an_approver_rule_that_is_not_yes_is_refused(
    team_config, tmp_path, rule
):
    assert refuses(
        team_config, tmp_path, "E-ITER-WRITE-FAILED", approver_rule=rule
    ).message.startswith("(d)")


def test_condition_d_a_story_the_writer_owns_is_refused(team_config, tmp_path):
    assert (
        "owner is the writer"
        in refuses(
            team_config, tmp_path, "E-ITER-WRITE-FAILED", owner_person="kim"
        ).message
    )


def test_condition_e_a_kind_switched_off_in_the_config_is_refused(
    team_config, tmp_path
):
    assert refuses(
        team_config, tmp_path, "E-ITER-WRITE-FAILED", kind_on=False
    ).message.startswith("(e)")


def test_condition_f_an_open_blocker_an_open_prerequisite_and_a_failed_blocker_read_are_refused(
    team_config, tmp_path
):
    for change in (
        {"open_blockers": ["WEB-9"]},
        {"hard_prereqs": ["WEB-3:open"]},
        {"blocker_read": "unknown"},
    ):
        assert refuses(
            team_config, tmp_path, "E-ITER-WRITE-FAILED", **change
        ).message.startswith("(f)")


def test_condition_g_a_co_assignee_and_nobody_assigned_are_refused(
    team_config, tmp_path
):
    for logins in (["lou-sample", "max-sample"], [], ["max-sample"]):
        assert refuses(
            team_config, tmp_path, "E-ITER-WRITE-FAILED", assignees=logins
        ).message.startswith("(g)")


def test_the_account_is_read_again_just_before_the_write(team_config, tmp_path):
    fake = make_fake("kim-sample")
    g = bound(team_config, fake)
    gh.set_approved(
        g, good(login="someone-else"), tmp_path
    )  # the context's login is replaced by the fresh read
    assert [c[:2] for c in fake.calls][0] == ["api", "user"]
    assert len(fake.write_calls()) == 1


def test_approved_refusals_lists_every_failed_condition_in_the_guard_order():
    codes = [
        c
        for c, _ in gh.approved_refusals(
            good(login="x", approval=None, approved_value="Yes", assignees=[])
        )
    ]
    assert codes == [
        "E-ITER-WRITER",
        "E-ITER-NOT-APPROVED",
        "E-ITER-WRITE-FAILED",
        "E-ITER-WRITE-FAILED",
    ]


def test_a_function_named_write_in_another_class_does_not_pass_as_the_site(
    copy_of_skill,
):
    p = copy_of_skill / "scripts" / "lib" / "gh.py"
    p.write_text(
        p.read_text()
        + f'\n\nclass Other:\n    def write(self):\n        return "repos/o/r/issues/1/{TEXT}"\n'
    )
    found = scan(copy_of_skill)
    assert len(found) == 1 and found[0][0] == "scripts/lib/gh.py"
