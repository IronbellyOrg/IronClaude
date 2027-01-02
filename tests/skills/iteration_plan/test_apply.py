# ruff: noqa: F811
"""`apply` (wave 11): the dry run, the refusals before any write, and the rows of an approved run with their log."""

import json
import os
import re
import sys
import types
from pathlib import Path
from urllib.parse import quote

import iterplan  # noqa: E402
import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import apply as applymod  # noqa: E402
from lib import gh as ghmod  # noqa: E402
from lib import live, qa, state, tables  # noqa: E402

from .conftest import FakeGh  # noqa: E402
from .snapworld import World, issue, item, single  # noqa: E402
from .test_ongoing_live import (  # noqa: E402,F401
    TRIGGER,
    build_live_box,
    run_live,
    write_cards,
)

APPROVED_AT = "2026-12-12T05:00:00Z"  # before the fixed clock of the fixtures (06:00): the live reads are later
ITERATION_IDS = {"IT3": "Iteration 3", "IT4": "Iteration 4", "IT5": "Iteration 5"}
FIELD_OPTIONS = {
    "F_status": ("Status", {"S_back": "Backlog", "S_ready": "Ready"}),
    "F_pipe": (
        "Pipeline",
        {
            "P_none": "None",
            "P_tree": "Worktree",
            "P_full": "Full",
            "P_submit": "Full Submit",
        },
    ),
}
WEB_ISSUES = "sample-org/web"
APPROVED_YES = [
    {"issue_field_name": "Approved", "single_select_option": {"name": "Yes"}}
]


def bare_item(number, repo="sample-org/web"):
    """A Project item with no Iteration."""
    return {
        "id": f"PVTI_{repo.replace('/', '-')}_{number}",
        "content": {
            "__typename": "Issue",
            "number": number,
            "repository": {"nameWithOwner": repo},
        },
        "fieldValues": {"nodes": []},
    }


def set_iteration(world, number, title):
    """Put an Iteration value on (or take it off) the Project item of WEB-<number>; its other values stay."""
    node = next(i for i in world.board if i["content"]["number"] == number)
    kept = [
        n
        for n in node["fieldValues"]["nodes"]
        if n["__typename"] != "ProjectV2ItemFieldIterationValue"
    ]
    value = {
        "__typename": "ProjectV2ItemFieldIterationValue",
        "title": title,
        "field": {"name": "Iteration"},
    }
    node["fieldValues"]["nodes"] = kept + ([value] if title else [])


@pytest.fixture
def apply_world(request):
    """The same world under a name of its own, for the test files whose own `world` fixture is another one."""
    return build_world(getattr(request, "param", {}))


def build_world(opts):
    """WEB-12 is on the board with no Iteration, WEB-13 is not on the board, WEB-123 and DOCS-5 are in Iteration 3.

    The options change WEB-12: `assignees` (its assignee logins), `nodes` (its other field values on the board),
    `iteration` (its Iteration on the board), `blocked` (the blockers GitHub lists for it), and `labelled` (that many
    more open stories of the owner that carry the trigger label)."""
    w = World()
    w.issues["sample-org/web"] = [
        issue(12, opts.get("assignees", ["lou-sample"])),
        issue(123),
        issue(13),
    ]
    w.issues["sample-org/docs"] = [issue(5)]
    for number in range(
        200, 200 + opts.get("labelled", 0)
    ):  # stories of the owner that already carry the label
        extra = issue(number, ["lou-sample"])
        extra["labels"] = [{"name": TRIGGER}]
        w.issues["sample-org/web"].append(extra)
    for rows in w.issues.values():
        for i in rows:
            i[
                "issue_field_values"
            ] = []  # the approval can be read: nothing is approved
    first = bare_item(12)
    first["fieldValues"]["nodes"] = list(opts.get("nodes", []))
    if "blocked" in opts:  # a list of blockers, or None for a read GitHub refuses
        w.blocked[(WEB_ISSUES, 12)] = opts["blocked"]
    w.board = [
        first,
        item(123, "sample-org/web", "Iteration 3"),
        item(5, "sample-org/docs", "Iteration 3"),
    ]
    if opts.get("iteration"):
        set_iteration(w, 12, opts["iteration"])
    for node in w.board:  # the item ids of a real Project hold no slash
        node["id"] = node["id"].replace("/", "-")
    return w


class Hub:
    """What the fake GitHub does with the writes; `mode` says how one call goes wrong:
    `refused` (HTTP 403), `error`, `timeout` (applied, then the call times out), `lost` (answers ok, applies nothing),
    `third` (applies another value), `unassignable` (answers ok, assigns nobody)."""

    APPROVED_AT = "2026-12-12T06:00:00Z"
    CLOCK = "Sat, 12 Dec 2026 06:00:00 GMT"  # GitHub's clock in every answer; the labels it adds are dated a minute earlier
    LABELED_AT = "2026-12-12T05:59:00Z"

    def __init__(self, world):
        self.world, self.mode, self.labels = world, {}, {TRIGGER}
        self.project_id = "PVT_sample"  # the Project the item reads name
        self.iteration_ids, self.field_options = (
            ITERATION_IDS,
            FIELD_OPTIONS,
        )  # a world with other ids sets its own

    @staticmethod
    def slot(path):
        m = re.match(r"repos/([^/]+/[^/]+)/issues/(\d+)", path)
        return m.group(1), int(m.group(2))

    def rest(self, args):
        """POST or DELETE of assignees, POST of labels and Approved values: applied to the issue the world holds."""
        method, path, file = args[2], args[3], args[5]
        m = re.match(
            r"repos/([^/]+/[^/]+)/issues/(\d+)/(assignees|labels|issue-field-values)$",
            path,
        )
        repo, number, what = m.group(1), int(m.group(2)), m.group(3)
        name = {
            "assignees": "assignee-" + ("add" if method == "POST" else "remove"),
            "labels": "trigger-label",
            "issue-field-values": "approved",
        }[what]
        body = json.loads(open(file, encoding="utf-8").read())
        if self.fail(name):
            return self.fail(name)
        found = next(i for i in self.world.issues[repo] if i["number"] == number)
        mode = self.mode.get(name)
        if mode != "lost":
            if what == "labels":
                found["labels"] += [{"name": x} for x in body["labels"]]
                event = {
                    "event": "labeled",
                    "label": {"name": body["labels"][0]},
                    "created_at": self.LABELED_AT,
                }
                self.world.events.setdefault((repo, number), []).append(event)
            elif what == "issue-field-values":
                value = body["issue_field_values"][0]["value"]
                found["issue_field_values"] = [
                    {
                        "issue_field_name": "Approved",
                        "single_select_option": {"name": value},
                    }
                ]
            elif method == "POST" and mode != "unassignable":
                found["assignees"] += [{"login": x} for x in body["assignees"]]
            elif method == "DELETE":
                gone = {x.lower() for x in body["assignees"]}
                found["assignees"] = [
                    a for a in found["assignees"] if a["login"].lower() not in gone
                ]
        return self.raised(name) or ghmod.Result(0, json.dumps(found), "")

    def handle(self, args):
        if args[:2] == [
            "api",
            "-i",
        ]:  # a read with the headers: only the Date matters to the skill
            body = json.dumps(self.world.events.get(self.slot(args[2]), []) or [])
            return ghmod.Result(
                0, f"HTTP/2.0 200 OK\r\nDate: {self.CLOCK}\r\n\r\n{body}", ""
            )
        if args[:1] == ["api"] and "-X" in args:
            self.world.calls.append(list(args))
            return self.rest(args)
        label = (
            re.match(r"repos/([^/]+/[^/]+)/labels/(.+)$", args[-1])
            if args[:1] == ["api"]
            else None
        )
        if label:
            known = label.group(2) in {quote(x, safe="") for x in self.labels}
            if known:
                return ghmod.Result(0, json.dumps({"name": label.group(2)}), "")
            return ghmod.Result(1, "", "gh: Not Found (HTTP 404)")
        if args[:2] in (["project", "item-add"], ["project", "item-edit"]):
            self.world.calls.append(
                list(args)
            )  # the world records every call, these included
            return self.add(args) if args[1] == "item-add" else self.edit(args)
        return None

    def fail(self, name):
        mode = self.mode.get(name)
        if mode == "refused":
            return ghmod.Result(1, "", "gh: Resource not accessible (HTTP 403)")
        if mode == "refused-token":
            return ghmod.Result(
                1, "", "gh: HTTP 403 for ghp_" + "a" * 30 + " \u202e `x`"
            )
        if mode == "error":
            return ghmod.Result(1, "", "gh: boom")
        return None

    def raised(self, name):
        """After a write was applied: the way the call then goes wrong (`timeout` raises, `connection` is a plain failure)."""
        mode = self.mode.get(name)
        if mode == "timeout":
            raise TimeoutError("timed out")
        if mode == "connection":
            return ghmod.Result(1, "", "gh: read tcp: connection reset by peer")
        return None

    def add(self, args):
        if self.fail("board-add"):
            return self.fail("board-add")
        url = args[6]
        number = int(url.rsplit("/", 1)[1])
        repo = url.split("github.com/")[1].rsplit("/issues", 1)[0]
        if self.mode.get("board-add") != "lost":
            self.world.board.append(bare_item(number, repo))
        return self.raised("board-add") or ghmod.Result(0, "PVTI_new", "")

    def edit(self, args):
        """`project item-edit --id I --project-id P --field-id F (--iteration-id X | --single-select-option-id X)`."""
        node = next(i for i in self.world.board if i["id"] == args[3])
        field_id, flag, value_id = args[7], args[8], args[9]
        name = (
            "iteration"
            if flag == "--iteration-id"
            else self.field_options[field_id][0].lower()
        )
        if self.fail(name):
            return self.fail(name)
        mode = self.mode.get(name)
        if mode != "lost":
            if name == "iteration":
                title = self.iteration_ids[value_id]
                if mode == "third":
                    title = "Iteration 5" if title != "Iteration 5" else "Iteration 3"
                set_iteration(self.world, node["content"]["number"], title)
            else:
                field, options = self.field_options[field_id]
                if mode == "third":  # another option than the one asked for
                    value_id = next(k for k in options if k != value_id)
                nodes = [
                    n
                    for n in node["fieldValues"]["nodes"]
                    if (n.get("field") or {}).get("name") != field
                ]
                nodes.append(
                    {
                        "__typename": "ProjectV2ItemFieldSingleSelectValue",
                        "name": options[value_id],
                        "field": {"name": field},
                    }
                )
                node["fieldValues"]["nodes"] = nodes
        return self.raised(name) or ghmod.Result(0, "", "")


def verb(capsys, run, *argv):
    code = iterplan.main([*argv, "--run", str(run.path)])
    out = capsys.readouterr().out.splitlines()
    return code, [ln for ln in out if ln.startswith("ITERPLAN ")][0]


def write_calls(world):
    return FakeGh.write_calls(types.SimpleNamespace(calls=world.calls))


@pytest.fixture
def apply_box(apply_world, tmp_path, monkeypatch, capsys):
    return build_live_box(apply_world, tmp_path, monkeypatch, capsys)


@pytest.fixture
def apply_planned(apply_world, apply_box, capsys, monkeypatch):
    return make_planned(apply_world, apply_box, capsys, monkeypatch)


def make_planned(world, live_box, capsys, monkeypatch):
    """A run with the live read and `apply-plan.tsv` of two watcher stories, and a gh whose account is the writer."""
    cfg = json.loads(live_box.p("config.lock.json").read_text())
    owner = next(p["id"] for p in cfg["people"] if p["role"] != "approver")
    write_cards(live_box, "none")
    stories = {
        k: {"owner": owner, "rank": i} for i, k in enumerate(("WEB-12", "WEB-13"))
    }
    live_box.p("plan", "map.json").write_text(
        json.dumps({"stories": stories}), encoding="utf-8"
    )
    for n, key in enumerate(
        ("WEB-12", "WEB-13"), 1
    ):  # a ruling makes the story a watcher story
        add_ruling(live_box, "launch", key, "watcher", f"R{n}", by=cfg["writer"])
    facts = json.loads(live_box.p("facts.json").read_text())
    facts["writer"] = {"person": cfg["writer"]}
    facts["project"] = {"id": "PVT_sample", "title": "Sample board", "number": 3}
    facts["release"]["approved"] = {"field_id": "IF_approved", "option": "Yes"}
    live_box.p("facts.json").write_text(json.dumps(facts))
    login = next(p["login"] for p in cfg["people"] if p["id"] == cfg["writer"])
    account = {"login": login}
    original = world.run
    hub = Hub(world)

    def run(args):
        done = hub.handle(args)
        if done is not None:
            return done
        if args[:2] == ["api", "user"] and "--jq" in args:  # Gh.login()
            return ghmod.Result(0, account["login"] + "\n", "")
        if args[:2] == ["api", "user"]:
            return ghmod.Result(
                0, json.dumps({"login": account["login"], "id": 1, "type": "User"}), ""
            )
        return original(args)

    monkeypatch.setattr(world, "run", run)
    assert run_live(live_box, capsys)[0] == 0
    assert verb(capsys, live_box, "plan-writes")[0] == 0
    live_box.account, live_box.world, live_box.hub = account, world, hub
    return live_box


def add_ruling(run, kind, key, value, rid, by="kim"):
    tables.append(
        run.p("rulings.tsv"),
        {"id": rid, "time": "t", "kind": kind, "key": key, "before": "", "value": value,
         "reason": "r", "source": "s", "by": by, "supersedes": ""},
    )  # fmt: skip


def approve(run, aid="A1", at=APPROVED_AT, without="", plan_code=None):
    tables.append(
        run.p("approvals.tsv"),
        {
            "id": aid,
            "time": at,
            "approver": "kim",
            "plan_code": plan_code or state.plan_code(run),
            "line": "approve run x plan code y `rm -rf /` \u202e",
            "channel": "chat",
            "relayed_by": "",
            "without": without,
        },
    )


def refused(capsys, run, code_word, exit_code=4, aid="A1"):
    before = run.p("apply-plan.tsv").read_bytes()
    code, line = verb(capsys, run, "apply", "--approved", aid)
    assert code == exit_code and code_word in line, line
    assert (
        not run.p("apply-log.tsv").exists()
        and run.p("apply-plan.tsv").read_bytes() == before
    )
    assert write_calls(run.world) == []  # a refusal reads GitHub at most, never writes


# ---------------------------------------------------------------- the helpers the other test files share
def rows_of(run):
    """The lines of the apply log, oldest first."""
    p = run.p("apply-log.tsv")
    return tables.read(p) if p.is_file() else []


def final_of(run, key, kind):
    """The last logged outcome of the one plan row of this story and kind (None when it has no line)."""
    plan = [
        r
        for r in tables.read(run.p("apply-plan.tsv"))
        if r["story key"] == key and r["kind"] == kind
    ]
    assert len(plan) == 1, (key, kind, plan)
    return applymod.outcomes(run).get(plan[0]["action id"])


def history(run, aid):
    return [r["outcome"] for r in rows_of(run) if r["action id"] == aid]


def states_of(run, key):
    """kind -> last outcome of every plan row of one story."""
    done = applymod.outcomes(run)
    return {
        r["kind"]: done.get(r["action id"])
        for r in tables.read(run.p("apply-plan.tsv"))
        if r["story key"] == key
    }


def detail_of(run, key, kind):
    return [
        r["detail"] for r in rows_of(run) if r["story key"] == key and r["kind"] == kind
    ][-1]


def go(capsys, run, aid="A1", code=0, **kw):
    """Approve and run `apply --approved`; the exit code is asserted (0 unless the case says a row failed)."""
    approve(run, aid, **kw)
    got, line = verb(capsys, run, "apply", "--approved", aid)
    assert got == code, line
    return line


def shapes(world):
    """Every write call, by what it does: (the call, the thing it writes to, the field and value for an item edit)."""
    out = []
    for c in write_calls(world):
        if c[0] == "api":
            out.append((c[2], c[3]))
        elif c[1] == "item-add":
            out.append(("item-add", c[-1].split("github.com/")[1]))
        else:
            out.append(("item-edit", c[3], c[7], c[9]))
    return out


E12, E13 = "PVTI_sample-org-web_12", "PVTI_sample-org-web_13"
LABELS12 = ("POST", "repos/sample-org/web/issues/12/labels")
LABELS13 = ("POST", "repos/sample-org/web/issues/13/labels")
APPROVED12 = ("POST", "repos/sample-org/web/issues/12/issue-field-values")
APPROVED13 = ("POST", "repos/sample-org/web/issues/13/issue-field-values")
CLEAN = [  # a whole run on the fixture, in the order of the plan: WEB-12 then WEB-13
    ("item-edit", E12, "F_iter", "IT4"),
    LABELS12,
    ("item-edit", E12, "F_pipe", "P_tree"),
    ("item-edit", E12, "F_status", "S_ready"),
    APPROVED12,
    ("item-add", "sample-org/web/issues/13"),
    ("item-edit", E13, "F_iter", "IT4"),
    ("POST", "repos/sample-org/web/issues/13/assignees"),
    LABELS13,
    ("item-edit", E13, "F_pipe", "P_tree"),
    ("item-edit", E13, "F_status", "S_ready"),
    APPROVED13,
]


def without(*gone):
    return [c for c in CLEAN if c not in gone]


def item_calls(world, sub):
    return [c for c in write_calls(world) if c[:2] == ["project", sub]]


def iteration_edits(world):
    return [c for c in item_calls(world, "item-edit") if "--iteration-id" in c]


def web_issue(world, number):
    return next(i for i in world.issues[WEB_ISSUES] if i["number"] == number)


def logins(world, number):
    return sorted(a["login"] for a in web_issue(world, number)["assignees"])


def api_calls(world, what):
    """The write calls of one issue endpoint: assignees or labels."""
    return [
        c for c in write_calls(world) if c[0] == "api" and c[3].endswith("/" + what)
    ]


def make_move(planned, capsys, title):
    """A `move` ruling for WEB-123 (on the board in Iteration 3), then the live read and the plan again."""
    add_ruling(planned, "move", "WEB-123", title, "R7")
    assert run_live(planned, capsys)[0] == 0
    assert verb(capsys, planned, "plan-writes")[0] == 0


# ---------------------------------------------------------------- the dry run and the refusals before any write
def test_the_dry_run_reads_every_row_writes_nothing_and_names_a_closed_issue(
    world, planned, capsys
):
    before = planned.p("apply-plan.tsv").read_bytes()
    n = len(tables.read(planned.p("apply-plan.tsv")))
    world.issues["sample-org/web"][0]["state"] = (
        "closed"  # WEB-12 closed since planning
    )
    code, line = verb(capsys, planned, "apply")
    assert code == 0 and "mode=dry-run" in line and f"rows={n}" in line, line
    assert (
        write_calls(world) == [] and planned.p("apply-plan.tsv").read_bytes() == before
    )
    assert not planned.p("apply-log.tsv").exists()
    text = planned.p("apply-dry.md").read_text(encoding="utf-8")
    assert all(
        text.count(f"- {r['action id']} ") == 1
        for r in tables.read(planned.p("apply-plan.tsv"))
    )
    assert "WEB-12 board-add: closed" in text and "WEB-13 board-add: write" in text
    planned.p("apply-plan.tsv").unlink()
    assert "run plan-writes first" in verb(capsys, planned, "apply")[1]


def test_no_approval_row_is_refused_with_not_approved(planned, capsys):
    refused(capsys, planned, "E-ITER-NOT-APPROVED", aid="A9")


def test_an_approval_for_another_plan_code_is_refused_as_stale(planned, capsys):
    approve(planned, plan_code="0" * 12)
    refused(capsys, planned, "E-ITER-APPROVAL-STALE")


def test_a_ruling_added_after_the_approval_is_refused(planned, capsys):
    approve(planned)
    add_ruling(planned, "note", "WEB-12", "later", "R9")
    refused(capsys, planned, "E-ITER-LIVE-STALE")


# ---------------------------------------------------------------- the board rows: read first, one write, read-back
def test_a_clean_run_writes_in_the_order_of_the_plan_reads_each_back_and_the_counts_add_up(
    world, planned, capsys
):
    line = go(capsys, planned)
    assert shapes(world) == CLEAN
    log = rows_of(planned)
    assert len(log) == 14 and {r["outcome"] for r in log} <= {
        "written",
        "already-correct",
    }
    done = [r for r in log if r["kind"] == "iteration"]
    assert {r["desired"] for r in done} == {"Iteration 4"} and {
        r["read back"] for r in done
    } == {"Iteration 4"}
    assert (
        final_of(planned, "WEB-12", "board-add") == "already-correct"
    )  # a re-read row: no call
    counts = applymod.board_counts(planned)
    assert counts == {
        "written": 12,
        "unchanged": 2,
        "closed": 0,
        "restricted": 0,
        "mismatches": 0,
    }
    assert all(f"{k}={v}" in line for k, v in counts.items()), line
    assert (
        states_of(planned, "WEB-12")["approved"]
        == states_of(planned, "WEB-13")["approved"]
        == "written"
    )
    assert (
        logins(world, 13) == ["lou-sample"]
        and "\u202e" not in planned.p("apply-notes.md").read_text()
    )


def test_a_repeat_run_writes_nothing_and_logs_nothing_new(world, planned, capsys):
    go(capsys, planned)
    n, rows = len(write_calls(world)), rows_of(planned)
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert (
        len(write_calls(world)) == n
        and rows_of(planned) == rows
        and shapes(world) == CLEAN
    )


def test_a_timeout_after_a_successful_add_is_read_again_and_not_repeated(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "timeout"
    go(capsys, planned)
    assert len(item_calls(world, "item-add")) == 1
    assert (
        final_of(planned, "WEB-13", "board-add")
        == final_of(planned, "WEB-13", "iteration")
        == "written"
    )


def test_a_value_set_since_planning_is_never_written_over_and_a_value_that_reads_back_wrong_is_failed(
    world, planned, capsys
):
    set_iteration(
        world, 12, "Iteration 5"
    )  # changed on the board after the plan was made
    planned.hub.mode["iteration"] = "third"  # and WEB-13's edit lands on another value
    line = go(capsys, planned, code=1)
    assert "E-ITER-WRITE-FAILED" in line
    assert final_of(
        planned, "WEB-12", "iteration"
    ) == "failed" and "now Iteration 5" in detail_of(planned, "WEB-12", "iteration")
    assert not [c for c in iteration_edits(world) if c[3] == E12]
    assert (
        final_of(planned, "WEB-13", "iteration") == "failed"
    )  # read back as another value
    assert APPROVED12 not in shapes(world) and APPROVED13 not in shapes(world)


def test_a_closed_issue_is_skipped_closed_for_every_row_with_no_call(
    world, planned, capsys
):
    world.issues["sample-org/web"][2]["state"] = "closed"  # WEB-13
    go(capsys, planned)
    assert set(states_of(planned, "WEB-13").values()) == {"skipped-closed"}
    assert detail_of(planned, "WEB-13", "board-add") == "the issue is closed"
    assert detail_of(planned, "WEB-13", "iteration").startswith(
        "requires a-"
    )  # a later row names the action it requires
    assert (
        item_calls(world, "item-add") == []
        and final_of(planned, "WEB-12", "iteration") == "written"
    )


def test_a_refused_write_is_restricted_with_its_dependents_and_listed_without_secrets(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "refused-token"
    go(capsys, planned)
    assert (
        final_of(planned, "WEB-13", "board-add")
        == final_of(planned, "WEB-13", "iteration")
        == "restricted"
    )
    assert len(iteration_edits(world)) == 1  # WEB-12's edit only
    assert "needs write access" in detail_of(planned, "WEB-13", "board-add")
    text = planned.p("apply-notes.md").read_text(encoding="utf-8") + planned.p(
        "apply-log.tsv"
    ).read_text(encoding="utf-8")
    assert (
        "WEB-13 board-add" in text
        and "ghp_" not in text
        and "\u202e" not in text
        and "`" not in text
    )


def test_a_failed_required_row_fails_its_dependents_with_the_reason_and_no_call(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "error"
    go(capsys, planned, code=1)
    assert (
        final_of(planned, "WEB-13", "board-add")
        == final_of(planned, "WEB-13", "iteration")
        == "failed"
    )
    assert detail_of(planned, "WEB-13", "iteration").startswith("requires a-")
    assert all(c[3] != E13 for c in iteration_edits(world))


def test_a_move_row_writes_over_the_set_iteration_and_an_unknown_iteration_is_failed(
    world, planned, capsys
):
    make_move(planned, capsys, "Iteration 5")
    go(capsys, planned)
    assert (
        final_of(planned, "WEB-123", "iteration") == "written"
        and final_of(planned, "WEB-123", "board-add") == "already-correct"
    )
    edits = [c for c in iteration_edits(world) if c[3] == "PVTI_sample-org-web_123"]
    assert len(edits) == 1 and edits[0][-1] == "IT5"
    assert [
        r["read back"]
        for r in rows_of(planned)
        if r["story key"] == "WEB-123" and r["outcome"] == "written"
    ] == ["Iteration 5"]


# ---------------------------------------------------------------- the issue rows and the watcher rows
def replan(run, capsys):
    assert run_live(run, capsys)[0] == 0 and verb(capsys, run, "plan-writes")[0] == 0


def test_an_assignee_is_added_once_and_a_login_github_does_not_assign_is_failed(
    world, planned, capsys
):
    planned.hub.mode["assignee-add"] = (
        "unassignable"  # the answer is ok and the login is not in the issue
    )
    go(capsys, planned, code=1)
    assert (
        final_of(planned, "WEB-13", "assignee-add") == "failed"
        and logins(world, 13) == []
    )
    assert shapes(world) == without(
        LABELS13, APPROVED13
    )  # the label and approved rows require the assignee row


def test_the_trigger_label_is_added_once_to_each_story(world, planned, capsys):
    go(capsys, planned)
    assert len(api_calls(world, "labels")) == 2 and TRIGGER in [
        x["name"] for x in web_issue(world, 12)["labels"]
    ]


def test_pipeline_and_status_are_written_from_empty_and_none_is_never_written(
    world, planned, capsys
):
    go(capsys, planned)
    edits = [
        c for c in item_calls(world, "item-edit") if "--single-select-option-id" in c
    ]
    assert len(edits) == 4 and "P_none" not in " ".join(" ".join(c) for c in edits)
    assert "None" not in json.dumps(world.calls) and {
        r["read back"] for r in rows_of(planned) if r["kind"] == "pipeline"
    } == {"Worktree"}


@pytest.mark.parametrize(
    "world", [{"nodes": [single("Status", "Research")]}], indirect=True
)
def test_a_status_set_to_another_word_is_left_alone_and_the_story_gets_no_approved(
    world, planned, capsys
):
    go(capsys, planned)
    assert (
        final_of(planned, "WEB-12", "status") == "left-alone"
        and final_of(planned, "WEB-13", "status") == "written"
    )
    assert shapes(world) == without(
        ("item-edit", E12, "F_status", "S_ready"), APPROVED12
    )


BLOCKER = {
    "number": 9,
    "state": "open",
    "repository_url": "https://api.github.com/repos/sample-org/web",
}


def test_a_closed_issue_and_a_read_only_repository_exit_0_and_are_counted_not_failed(
    world, planned, capsys
):
    world.issues["sample-org/web"][2]["state"] = "closed"  # WEB-13
    planned.hub.mode["trigger-label"] = "refused"  # the label on WEB-12 is refused
    line = go(capsys, planned)
    final = set(applymod.outcomes(planned).values())
    assert {"skipped-closed", "restricted"} <= final and "failed" not in final
    assert (
        states_of(planned, "WEB-12")["approved"] == "restricted"
    )  # it requires the label row
    counts = applymod.board_counts(planned)
    assert (
        counts["closed"] > 0 and counts["restricted"] > 0 and counts["mismatches"] == 0
    )
    assert all(f"{k}={v}" in line for k, v in counts.items()), line


def test_a_rebuilt_plan_does_not_reuse_the_receipts_of_the_old_one(
    world, planned, capsys
):
    go(capsys, planned)
    old = planned.p("apply-log.tsv").read_text(encoding="utf-8")
    assert old and applymod.outcomes(planned)
    code = state.plan_code(planned)
    mapfile = planned.p("plan", "map.json")
    mapfile.write_text(mapfile.read_text(encoding="utf-8") + " ", encoding="utf-8")
    assert state.plan_code(planned) != code
    applymod.scope_log(planned)
    assert applymod.outcomes(planned) == {}
    assert planned.p(f"apply-log.{code}.tsv").read_text(encoding="utf-8") == old
    applymod.scope_log(planned)  # the same plan again keeps what it logs
    assert planned.p("apply-log.code").read_text(encoding="utf-8").strip() == (
        state.plan_code(planned)
    )


def test_an_approval_whose_call_landed_and_whose_read_back_failed_is_settled_on_the_retry(
    world, planned, capsys
):
    go(capsys, planned)
    plan = [
        r
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12" and r["kind"] == "approved"
    ][0]
    sent = applymod.SENT + "; its read-back failed: E-ITER-GITHUB"
    tables.append(
        planned.p("apply-log.tsv"),
        {
            "action id": plan["action id"],
            "kind": "approved",
            "story key": "WEB-12",
            "desired": "",
            "outcome": "failed",
            "read back": "",
            "detail": sent,
        },
    )
    calls = shapes(world).count(APPROVED12)
    assert final_of(planned, "WEB-12", "approved") == "failed"
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert final_of(planned, "WEB-12", "approved") == "written"
    assert shapes(world).count(APPROVED12) == calls  # nothing was sent again


def test_a_recorded_approval_time_without_a_zone_is_refused_with_no_write(
    planned, capsys
):
    approve(planned, at="2099-01-01")
    refused(capsys, planned, "E-ITER-APPROVAL-REFUSED")


def test_the_apply_notes_get_one_heading(tmp_path):
    run = types.SimpleNamespace(p=lambda name: tmp_path / name)
    applymod.notes(run, "first")
    applymod.notes(run, "second")
    text = (tmp_path / "apply-notes.md").read_text(encoding="utf-8")
    assert text == "# Apply notes\nfirst\nsecond\n"


def test_a_stopped_write_of_a_changed_write_plan_leaves_wave_9_not_ended(
    planned, capsys, monkeypatch
):
    planned.p("apply-plan.tsv").write_text("another plan\n")
    state.end_wave(planned, 9)

    def stop(*args, **kwargs):
        raise RuntimeError("stopped")

    monkeypatch.setattr(tables, "write", stop)
    assert verb(capsys, planned, "plan-writes")[0] == 2
    assert not state.ended(planned, 9)


def _touch(run, seconds):
    for rel in ("plan/map.json", "rulings.tsv"):
        os.utime(run.p(rel), (seconds, seconds))
    newest = live.reads_in_order(run)[-1]
    os.utime(newest, (seconds, seconds))


def test_the_write_plan_is_current_by_content_not_by_file_time(planned):
    assert qa.plan_stale(planned) is None
    _touch(planned, 4_000_000_000)
    assert qa.plan_stale(planned) is None
    read = live.reads_in_order(planned)[-1]
    content = [planned.p("plan/map.json"), planned.p("rulings.tsv")]
    for path in [*content, read, read.with_suffix(".tsv")]:
        before, stamp = path.read_bytes(), path.stat().st_mtime_ns
        path.write_bytes(before + b"\n")
        os.utime(path, ns=(stamp, stamp))
        assert qa.plan_stale(planned) == qa.PLAN_STALE, path.name
        path.write_bytes(before)
    newest = read
    later = newest.with_name("29990101T000000Z.json")
    later.write_bytes(newest.read_bytes())
    assert qa.plan_stale(planned) == qa.PLAN_STALE
    later.unlink()
    assert qa.plan_stale(planned) is None
    planned.p("apply-plan.inputs.json").unlink()
    assert qa.plan_stale(planned) == qa.PLAN_STALE


def test_plan_writes_stopped_before_its_record_leaves_the_plan_stale(
    planned, capsys, monkeypatch
):
    add_ruling(planned, "note", "WEB-12", "later", "R9")
    assert run_live(planned, capsys)[0] == 0

    def stop(run):
        raise RuntimeError("stopped")

    monkeypatch.setattr(qa, "record_inputs", stop)
    assert verb(capsys, planned, "plan-writes")[0] == 2
    assert qa.plan_stale(planned) == qa.PLAN_STALE
