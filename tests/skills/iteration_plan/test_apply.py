# ruff: noqa: F811
"""`apply` (wave 11): the action journal and, in later tasks, the verb itself, its dry run, its preconditions and its rows."""

import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import closeout, journal, state, tables  # noqa: E402

NOW = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)


def row(action="a-1", st="intent", **more):
    return {
        "action id": action,
        "story key": "WEB-1",
        "kind": "board-add",
        "state": st,
        **more,
    }


@pytest.fixture
def run(tmp_path):
    return state.Run(tmp_path)


def test_appending_a_row_keeps_every_earlier_row_byte_equal(run):
    journal.append(run, row("a-1", "intent"), NOW)
    before = run.p("apply-journal.tsv").read_bytes()
    out = journal.append(
        run, row("a-1", "verified", **{"observed after": "item PVTI_1"}), NOW
    )
    after = run.p("apply-journal.tsv").read_bytes()
    assert after.startswith(before) and after != before
    assert out["seq"] == "2" and out["time"] == "2026-12-14T10:00:00Z"
    assert [r["seq"] for r in tables.read(run.p("apply-journal.tsv"))] == ["1", "2"]


def test_an_open_intent_is_an_action_whose_last_row_is_intent_and_not_a_settled_one(
    run,
):
    journal.append(run, row("a-1", "intent"), NOW)
    journal.append(run, row("a-1", "verified"), NOW)
    journal.append(run, row("a-2", "intent"), NOW)
    journal.append(run, row("a-3", "intent"), NOW)
    journal.append(run, row("a-3", "failed", detail="timeout"), NOW)
    assert journal.open_intents(run) == ["a-2"]
    assert journal.last_states(run) == {
        "a-1": "verified",
        "a-2": "intent",
        "a-3": "failed",
    }
    assert journal.final(run, "a-1") == "verified"
    assert journal.final(run, "a-2") is None and journal.final(run, "a-9") is None
    assert journal.open_intents(state.Run(run.path / "nowhere")) == []


def test_a_value_with_a_line_break_or_a_tab_is_refused_and_nothing_is_written(run):
    for column in ("observed before", "desired", "observed after"):
        for bad in ("a\nb", "a\tb", "a\rb"):
            with pytest.raises(tables.TablesError):
                journal.append(run, row(**{column: bad}), NOW)
    assert not run.p("apply-journal.tsv").exists()
    good = journal.append(run, row(desired="Iteration 14 (id it14)"), NOW)
    assert good["desired"] == "Iteration 14 (id it14)"  # the real value stays as it is


def test_a_row_outside_the_closed_lists_or_with_a_wrong_column_is_refused(run):
    for bad in (
        row(st="done"),
        {**row(), "kind": "close-issue"},
        {**row(), "note": "x"},
        {k: v for k, v in row().items() if k != "story key"},
    ):
        with pytest.raises(tables.TablesError):
            journal.append(run, bad, NOW)
    assert not run.p("apply-journal.tsv").exists()


def test_a_detail_from_github_comes_out_neutral(run):
    out = journal.append(
        run,
        row(st="failed", detail="denied ‮gnp.exe `rm -rf` <b>x</b>\nsecond line"),
        NOW,
    )
    d = out["detail"]
    assert "‮" not in d and "`" not in d and "<" not in d and "\n" not in d
    assert tables.read(run.p("apply-journal.tsv"))[0]["detail"] == d


def test_the_board_counts_read_a_journal_made_by_the_writer(run):
    states = (
        ["verified"] * 3
        + ["already-correct"] * 2
        + ["skipped-closed", "restricted", "drift", "failed"]
        + ["left-alone"] * 4
        + ["intent"]
    )
    for i, s in enumerate(states):
        journal.append(run, row(f"a-{i}", s), NOW)
    assert closeout.board_counts(run) == {
        "written": 3,
        "unchanged": 2,
        "closed": 1,
        "restricted": 1,
        "mismatches": 2,
    }


def test_lib_journal_is_the_only_writer_of_the_journal_file():
    named = {
        p.relative_to(SKILL / "scripts").as_posix()
        for p in (SKILL / "scripts").rglob("*.py")
        if "apply-journal" in p.read_text(encoding="utf-8")
    }
    # closeout and state only read it, and the driver only names it in the `writes=` of the `apply` registration and in a receipt output
    assert named == {"lib/journal.py", "lib/closeout.py", "iterplan.py", "lib/state.py"}
    for rel in ("lib/closeout.py", "lib/state.py"):
        src = (SKILL / "scripts" / rel).read_text(encoding="utf-8")
        for ln in src.splitlines():
            if "apply-journal" in ln:
                assert not re.search(r"write|open\(|append|unlink|touch", ln), (rel, ln)
    text = (SKILL / "scripts" / "lib" / "closeout.py").read_text(encoding="utf-8")
    assert "write_text" not in text.split("def board_counts")[1].split("\ndef ")[0]
    driver = (SKILL / "scripts" / "iterplan.py").read_text(encoding="utf-8")
    for ln in driver.splitlines():
        if (
            "apply-journal" in ln and "writes=" not in ln
        ):  # the receipt names the file; nothing here opens it for writing
            assert not re.search(r"write|open\(|append|unlink|touch", ln), ln
    registration = driver.split('register(\n    "apply",')[1].split("\n)\n")[0]
    assert '"apply-journal.tsv"' in registration


# ---------------------------------------------------------------- the verb: the dry run and the refusals before any write
import json  # noqa: E402
import types  # noqa: E402

import iterplan  # noqa: E402
from lib import apply as applymod  # noqa: E402
from lib import gh as ghmod  # noqa: E402
from lib import review  # noqa: E402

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
    node["fieldValues"]["nodes"] = kept + (
        [
            {
                "__typename": "ProjectV2ItemFieldIterationValue",
                "title": title,
                "field": {"name": "Iteration"},
            }
        ]
        if title
        else []
    )


@pytest.fixture
def apply_world(request):
    """The same world under a name of its own, for the test files whose own `world` fixture is another one."""
    return build_world(getattr(request, "param", {}))


def build_world(opts):
    """WEB-12 is on the board with no Iteration, WEB-13 is not on the board, WEB-123 and DOCS-5 are in Iteration 3.

    The options change WEB-12: `assignees` (its assignee logins), `nodes` (its other field values on the board),
    `iteration` (its Iteration on the board), `blocked` (the blockers GitHub lists for it), and `labelled` (that many more open stories of the owner that carry the trigger label)."""
    w = World()
    w.issues["sample-org/web"] = [
        issue(12, opts.get("assignees", ["lou-sample"])),
        issue(123),
        issue(13),
    ]
    w.issues["sample-org/docs"] = [issue(5)]
    for number in range(
        200, 200 + opts.get("labelled", 0)
    ):  # stories of the owner that already carry the trigger label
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
    """What the fake GitHub does with the Project writes; `mode` says how one call goes wrong:
    `refused` (HTTP 403), `error`, `timeout` (applied, then the call times out), `lost` (answers ok, applies nothing), `third` (applies another value)."""

    def __init__(self, world):
        self.world, self.mode, self.labels = world, {}, {TRIGGER}
        self.project_id = "PVT_sample"  # the Project the item reads name
        self.iteration_ids, self.field_options = (
            ITERATION_IDS,
            FIELD_OPTIONS,
        )  # a world with other ids sets its own
        self.timeline: dict = {}  # (repo, number) -> the issue-field events of the issue
        self.edits: dict = {}  # (repo, number) -> {"createdAt", "lastEditedAt", "comments"} of the issue

    APPROVED_AT = "2026-12-12T06:00:00Z"

    def graphql(self, text):
        """The three reads `ready-check` makes with GraphQL: the Approved field events, the edit times and the Project items of one issue."""
        wanted = (
            "ISSUE_FIELD_ADDED_EVENT" in text
            or ("lastEditedAt" in text and "comments(first" in text)
            or "projectItems(first" in text
        )
        if not wanted:
            return None
        repo = (
            re.search(r"owner=(\S+)", text).group(1)
            + "/"
            + re.search(r"name=(\S+)", text).group(1)
        )
        number = int(re.search(r"number=(\d+)", text).group(1))
        slot = (repo, number)
        if "ISSUE_FIELD_ADDED_EVENT" in text:
            block = {
                "timelineItems": {
                    "nodes": self.timeline.get(slot, []),
                    "pageInfo": {"hasNextPage": False},
                }
            }
        elif "lastEditedAt" in text and "comments(first" in text:
            edits = self.edits.get(
                slot,
                {
                    "createdAt": "2026-11-01T00:00:00Z",
                    "lastEditedAt": None,
                    "comments": [],
                },
            )
            block = {
                "createdAt": edits["createdAt"],
                "lastEditedAt": edits["lastEditedAt"],
                "comments": {
                    "nodes": edits["comments"],
                    "pageInfo": {"hasNextPage": False},
                },
            }
        elif "projectItems(first" in text:
            node = next(
                (
                    i
                    for i in self.world.board
                    if i["content"]["number"] == number
                    and i["content"]["repository"]["nameWithOwner"] == repo
                ),
                None,
            )
            values = {
                (n.get("field") or {}).get("name"): n.get("name")
                for n in (node["fieldValues"]["nodes"] if node else [])
            }
            nodes = (
                [
                    {
                        "isArchived": False,
                        "project": {"id": self.project_id},
                        "status": {"name": values["Status"]}
                        if "Status" in values
                        else None,
                        "pipeline": {"name": values["Pipeline"]}
                        if "Pipeline" in values
                        else None,
                    }
                ]
                if node
                else []
            )
            block = {
                "projectItems": {"nodes": nodes, "pageInfo": {"hasNextPage": False}}
            }
        else:
            return None
        return ghmod.Result(
            0, json.dumps({"data": {"repository": {"issue": block}}}), ""
        )

    @staticmethod
    def slot(path):
        m = re.match(r"repos/([^/]+/[^/]+)/issues/(\d+)", path)
        return m.group(1), int(m.group(2))

    def rest(self, args):
        """POST or DELETE of assignees, POST of labels: applied to the issue the world holds, answered like GitHub answers."""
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
        issue = next(i for i in self.world.issues[repo] if i["number"] == number)
        mode = self.mode.get(name)
        if mode != "lost":
            if what == "labels":
                issue["labels"] += [{"name": x} for x in body["labels"]]
                self.world.events.setdefault((repo, number), []).append(
                    {
                        "event": "labeled",
                        "label": {"name": body["labels"][0]},
                        "created_at": self.LABELED_AT,
                    }
                )
            elif what == "issue-field-values":
                self.timeline.setdefault((repo, number), []).append(
                    {
                        "__typename": "IssueFieldAddedEvent",
                        "createdAt": self.APPROVED_AT,
                        "actor": {"__typename": "User", "login": "kim-sample"},
                        "issueField": {"name": "Approved"},
                        "value": body["issue_field_values"][0]["value"],
                    }
                )
                issue["issue_field_values"] = [
                    {
                        "issue_field_name": "Approved",
                        "single_select_option": {
                            "name": body["issue_field_values"][0]["value"]
                        },
                    }
                ]
            elif method == "POST" and mode != "unassignable":
                issue["assignees"] += [{"login": x} for x in body["assignees"]]
            elif method == "DELETE":
                gone = {x.lower() for x in body["assignees"]}
                issue["assignees"] = [
                    a for a in issue["assignees"] if a["login"].lower() not in gone
                ]
        return self.raised(name) or self.reply(name, issue)

    CLOCK = "Sat, 12 Dec 2026 06:00:00 GMT"  # GitHub's clock in every answer; the labels it adds are dated a minute earlier
    LABELED_AT = "2026-12-12T05:59:00Z"

    def handle(self, args):
        if args[:2] == [
            "api",
            "-i",
        ]:  # a read with the headers: only the Date matters to the skill
            body = json.dumps(self.world.events.get(self.slot(args[2]), []) or [])
            return ghmod.Result(
                0, f"HTTP/2.0 200 OK\r\nDate: {self.CLOCK}\r\n\r\n{body}", ""
            )
        if args[:2] == ["api", "graphql"]:
            answer = self.graphql(" ".join(args))
            if answer is not None:
                return answer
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
            return (
                ghmod.Result(0, json.dumps({"name": label.group(2)}), "")
                if known
                else ghmod.Result(1, "", "gh: Not Found (HTTP 404)")
            )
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

    def reply(self, name, issue):
        """The answer to an applied issue write: the issue as GitHub returns it (`empty`: an answer with nothing in it)."""
        if self.mode.get(name) == "empty":
            return ghmod.Result(0, "", "")
        return ghmod.Result(0, json.dumps(issue), "")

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
    code = iterplan.main([*argv, "--run", str(run.path), "--session", "s1"])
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
    live_box.p("plan", "map.json").write_text(
        json.dumps(
            {
                "stories": {
                    k: {"owner": owner, "rank": i}
                    for i, k in enumerate(("WEB-12", "WEB-13"))
                }
            }
        ),
        encoding="utf-8",
    )
    for n, key in enumerate(
        ("WEB-12", "WEB-13"), 1
    ):  # the owner is set to launch by hand: a ruling makes the story a watcher story
        tables.append(
            live_box.p("rulings.tsv"),
            {
                "id": f"R{n}",
                "time": "t",
                "kind": "launch",
                "key": key,
                "before": "",
                "value": "watcher",
                "reason": "r",
                "source": "s",
                "by": cfg["writer"],
                "supersedes": "",
            },
        )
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
    live_box.account = account
    live_box.world = world
    live_box.hub = hub
    return live_box


def approve(run, aid="A1", at=APPROVED_AT, without="", plan_hash=None):
    tables.append(
        run.p("approvals.tsv"),
        {
            "id": aid,
            "time": at,
            "approver": "kim",
            "plan_code": state.plan_code(run),
            "plan_hash": plan_hash or state.plan_hash(run),
            "line": "approve run x plan code y `rm -rf /` ‮",
            "channel": "chat",
            "relayed_by": "",
            "without": without,
            "no_publish": "no",
            "accept_findings": "",
        },
    )


def refused(capsys, run, code_word, exit_code=4, aid="A1"):
    before = run.p("apply-plan.tsv").read_bytes()
    code, line = verb(capsys, run, "apply", "--approved", aid)
    assert code == exit_code and code_word in line, line
    assert (
        not run.p("apply-journal.tsv").exists() and not run.p("apply-log.md").exists()
    )
    assert run.p("apply-plan.tsv").read_bytes() == before
    assert write_calls(run.world) == []  # a refusal reads GitHub at most, never writes


def test_the_dry_run_reads_every_row_writes_nothing_to_github_and_leaves_the_plan_byte_equal(
    world, planned, capsys
):
    before = planned.p("apply-plan.tsv").read_bytes()
    n = len(tables.read(planned.p("apply-plan.tsv")))
    assert n > 0
    code, line = verb(capsys, planned, "apply")
    assert code == 0 and "mode=dry-run" in line and f"rows={n}" in line, line
    assert write_calls(world) == []
    assert planned.p("apply-plan.tsv").read_bytes() == before
    assert not planned.p("apply-journal.tsv").exists()
    text = planned.p("apply-dry.md").read_text(encoding="utf-8")
    for r in tables.read(planned.p("apply-plan.tsv")):
        assert text.count(f"- {r['action id']} ") == 1
    assert text.count("\n- would") == 7 and "would write" in text


def test_the_dry_run_is_refused_without_a_plan_and_names_a_closed_issue_and_a_restricted_row(
    world, planned, capsys
):
    world.issues["sample-org/web"][0]["state"] = (
        "closed"  # WEB-12 closed since planning
    )
    assert verb(capsys, planned, "apply")[0] == 0
    text = planned.p("apply-dry.md").read_text(encoding="utf-8")
    assert "WEB-12 board-add: would skip: closed" in text
    assert (
        "WEB-13 board-add: would " in text
        and "WEB-13 board-add: would skip" not in text
    )
    planned.p("apply-plan.tsv").unlink()
    code, line = verb(capsys, planned, "apply")
    assert code == 1 and "run plan-writes first" in line


def test_an_approved_run_passes_every_check_and_logs_the_line_neutral_and_the_dropped_kind(
    world, planned, capsys
):
    approve(planned, without="iteration")
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 1 and "mode=approved" in line and "approval=A1" in line, line
    log = planned.p("apply-log.md").read_text(encoding="utf-8")
    assert log.startswith("# Apply log\n") and "approval A1" in log
    assert "‮" not in log and "`" not in log
    assert "not run:" in log and "iteration: the approval dropped iteration" in log
    dropped = {
        r["action id"]
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["kind"] == "iteration"
    }
    assert dropped and not dropped & set(
        journal.last_states(planned)
    )  # a dropped row is listed, never journaled
    assert not state.has_unbuilt_line(planned, 11)  # `apply` writes no wave 11 line
    receipts = [r for r in state.receipts(planned) if r["verb"] == "apply"]
    assert receipts[-1]["extra"]["approval"] == "A1"
    assert not [
        c for c in write_calls(world) if "--iteration-id" in c
    ]  # the iteration rows were taken out of the run


def test_no_approval_row_is_refused_with_not_approved(planned, capsys):
    refused(capsys, planned, "E-ITER-NOT-APPROVED", aid="A9")


def test_a_plan_that_changed_after_the_approval_is_refused_as_stale(planned, capsys):
    approve(planned, plan_hash="0" * 64)
    refused(capsys, planned, "E-ITER-APPROVAL-STALE")


def test_a_ruling_added_after_the_approval_is_refused_as_stale(planned, capsys):
    approve(planned)
    tables.append(
        planned.p("rulings.tsv"),
        {
            "id": "R9",
            "time": "t",
            "kind": "note",
            "key": "WEB-12",
            "before": "",
            "value": "later",
            "reason": "r",
            "source": "s",
            "by": "kim",
            "supersedes": "",
        },
    )
    refused(capsys, planned, "E-ITER-APPROVAL-STALE")


def test_a_live_read_made_after_the_plan_was_written_is_refused_as_stale(
    planned, capsys
):
    approve(planned)
    before = planned.p("apply-plan.tsv").read_bytes()
    assert (
        run_live(planned, capsys)[0] == 0
    )  # a newer read: `plan-writes` has not seen it
    refused(capsys, planned, "E-ITER-LIVE-STALE")
    assert planned.p("apply-plan.tsv").read_bytes() == before
    code, line = verb(
        capsys, planned, "plan-writes"
    )  # the passing order: live, plan-writes, apply
    assert code == 0 and "changed=no" in line, line
    assert planned.p("apply-plan.tsv").read_bytes() == before  # bytes unchanged
    assert (
        verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    )  # the first approval stands


def test_a_live_read_older_than_the_approval_is_refused(planned, capsys):
    approve(planned, at="2026-12-12T07:00:00Z")
    refused(capsys, planned, "E-ITER-LIVE-STALE")


def test_a_blocking_review_row_is_refused_with_exit_5(planned, capsys, monkeypatch):
    approve(planned)
    monkeypatch.setattr(
        review,
        "blocking_rows",
        lambda run: [
            {"target": "plan", "lid": "L1", "category": "safety", "status": "open"}
        ],
    )
    refused(capsys, planned, "E-ITER-REVIEW-CAP", exit_code=5)


def test_a_gh_account_that_is_not_the_writer_is_refused(planned, capsys):
    approve(planned)
    planned.account["login"] = "someone-else"
    refused(capsys, planned, "E-ITER-WRITER")


def test_a_blocked_by_row_in_the_plan_is_refused(planned, capsys, monkeypatch):
    approve(planned)
    rows = tables.read(planned.p("apply-plan.tsv"))
    monkeypatch.setattr(
        applymod, "plan_rows", lambda run: [{**rows[0], "kind": "blocked-by"}]
    )
    refused(capsys, planned, "E-ITER-KIND-NOT-APPROVED")


def test_kinds_the_approval_dropped_and_the_config_switched_off_are_taken_out_with_a_reason():
    rows = [{"kind": k} for k in ("board-add", "iteration", "status", "approved")]
    cfg = {"writes": {"status": False}}
    keep, out = applymod.filtered(rows, cfg, {"without": "approved"})
    assert [r["kind"] for r in keep] == ["board-add", "iteration"]
    assert [(r["kind"], why) for r, why in out] == [
        ("status", "the config switches status off"),
        ("approved", "the approval dropped approved (without)"),
    ]
    assert applymod.filtered(rows, {"writes": {}}, None)[1] == []


def test_decide_tells_a_write_from_a_re_read_a_left_alone_row_and_drift():
    row = {"blocks approved": "", "desired": "B", "observed before": "A"}
    assert applymod.decide(row, "A") == "write"
    assert applymod.decide(row, "B") == "already-correct"
    assert applymod.decide(row, "C") == "drift"
    assert applymod.decide({**row, "blocks approved": "no"}, "A") == "left-alone"
    assert (
        applymod.decide({**row, "observed before": "B"}, "A") == "drift"
    )  # a re-read row that changed


def test_a_kind_the_config_switched_off_and_a_kind_the_approval_dropped_are_listed_not_run_and_never_journaled(
    world, planned, capsys
):
    cfg = json.loads(planned.p("config.lock.json").read_text())
    cfg["writes"]["board-add"] = False
    planned.p("config.lock.json").write_text(json.dumps(cfg))
    approve(planned, without="iteration")
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 1 and "not_run=" in line, line
    log = planned.p("apply-log.md").read_text(encoding="utf-8")
    assert "board-add: the config switches board-add off" in log
    assert "iteration: the approval dropped iteration (without)" in log
    kept = {
        r["action id"]
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["kind"] in ("board-add", "iteration")
    }
    assert not kept & set(
        journal.last_states(planned)
    )  # both kinds were taken out: nothing of them is journaled
    assert not [
        c
        for c in write_calls(world)
        if c[:2] == ["project", "item-add"] or "--iteration-id" in c
    ]


# ---------------------------------------------------------------- the board rows: read first, intent, one write, read-back
def rows_of(run):
    p = run.p("apply-journal.tsv")
    return tables.read(p) if p.is_file() else []


def final_of(run, key, kind):
    """The last journal state of the one plan row of this story and kind."""
    plan = [
        r
        for r in tables.read(run.p("apply-plan.tsv"))
        if r["story key"] == key and r["kind"] == kind
    ]
    assert len(plan) == 1, (key, kind, plan)
    return journal.last_states(run).get(plan[0]["action id"])


def go(capsys, run, aid="A1", code=0, **kw):
    """Approve and run `apply --approved`; the exit code is asserted (0 unless the case says a row failed or drifted)."""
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


def project_writes(world):
    return [c for c in write_calls(world) if c[0] == "project"]


def iteration_edits(world):
    return [c for c in item_calls(world, "item-edit") if "--iteration-id" in c]


def item_calls(world, sub):
    return [c for c in write_calls(world) if c[:2] == ["project", sub]]


def test_a_write_that_succeeds_is_read_back_and_journaled_verified_after_its_intent(
    world, planned, capsys
):
    go(capsys, planned)
    assert len(item_calls(world, "item-add")) == 1  # WEB-13 only
    assert len(iteration_edits(world)) == 2  # WEB-12 and WEB-13
    for key, kind in (
        ("WEB-13", "board-add"),
        ("WEB-12", "iteration"),
        ("WEB-13", "iteration"),
    ):
        assert final_of(planned, key, kind) == "verified", (key, kind)
    assert (
        final_of(planned, "WEB-12", "board-add") == "already-correct"
    )  # a re-read row: no call
    rows = rows_of(planned)
    for (
        r
    ) in rows:  # an intent row stands before every write call, then the settling row
        if r["state"] == "verified":
            mine = [x for x in rows if x["action id"] == r["action id"]]
            assert [x["state"] for x in mine] == ["intent", "verified"]
            assert int(mine[0]["seq"]) < int(mine[1]["seq"])
    done = [r for r in rows if r["state"] == "verified" and r["kind"] == "iteration"]
    assert {r["desired"] for r in done} == {"Iteration 4"} and all(
        r["observed after"] == "Iteration 4" for r in done
    )
    assert set(journal.open_intents(planned)) == set()


def test_a_second_approved_run_writes_nothing_and_journals_every_board_row_already_correct(
    world, planned, capsys
):
    go(capsys, planned)
    n = len(write_calls(world))
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 0, line
    assert len(write_calls(world)) == n  # no new write call
    for key, kind in (
        ("WEB-13", "board-add"),
        ("WEB-12", "iteration"),
        ("WEB-13", "iteration"),
        ("WEB-12", "board-add"),
    ):
        assert final_of(planned, key, kind) == "already-correct", (key, kind)


def test_a_timeout_after_a_successful_add_is_read_again_and_journaled_verified_without_a_second_write(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "timeout"
    go(capsys, planned)
    assert len(item_calls(world, "item-add")) == 1
    assert final_of(planned, "WEB-13", "board-add") == "verified"
    assert final_of(planned, "WEB-13", "iteration") == "verified"


def test_a_timeout_that_changed_nothing_is_failed_and_not_tried_again(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "lost"
    planned.hub.mode["iteration"] = "timeout"  # the edit is applied, then times out
    go(capsys, planned, code=1)
    assert len(item_calls(world, "item-add")) == 1  # never retried
    assert final_of(planned, "WEB-13", "board-add") == "failed"  # the add did not take
    assert (
        final_of(planned, "WEB-12", "iteration") == "verified"
    )  # the timed-out edit did, and was found by the re-read
    assert (
        len(iteration_edits(world)) == 1
    )  # WEB-13's edit was not attempted: its add failed


def test_a_third_observed_value_is_drift_and_no_write_follows(world, planned, capsys):
    set_iteration(
        world, 12, "Iteration 5"
    )  # changed on the board after the plan was made
    go(capsys, planned, code=1)
    assert final_of(planned, "WEB-12", "iteration") == "drift"
    assert not [c for c in iteration_edits(world) if c[3] == "PVTI_sample-org-web_12"]
    assert (
        final_of(planned, "WEB-13", "iteration") == "verified"
    )  # an independent row carries on


def test_a_value_that_is_a_third_one_after_the_write_is_drift(world, planned, capsys):
    planned.hub.mode["iteration"] = "third"
    go(capsys, planned, code=1)
    assert final_of(planned, "WEB-12", "iteration") == "drift"


def test_a_closed_issue_is_skipped_closed_for_every_row_with_no_call(
    world, planned, capsys
):
    world.issues["sample-org/web"][2]["state"] = "closed"  # WEB-13
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "board-add") == "skipped-closed"
    assert final_of(planned, "WEB-13", "iteration") == "skipped-closed"
    details = {
        r["kind"]: r["detail"]
        for r in rows_of(planned)
        if r["story key"] == "WEB-13" and r["state"] == "skipped-closed"
    }
    assert details["board-add"] == "the issue is closed"
    assert details["iteration"].startswith(
        "requires a-"
    )  # the later row names the action it requires
    assert item_calls(world, "item-add") == []
    assert final_of(planned, "WEB-12", "iteration") == "verified"


def test_a_read_only_repository_is_restricted_and_its_dependent_rows_are_restricted(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "refused"
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "board-add") == "restricted"
    assert final_of(planned, "WEB-13", "iteration") == "restricted"
    assert len(iteration_edits(world)) == 1  # WEB-12's edit only
    detail = [
        r["detail"]
        for r in rows_of(planned)
        if r["state"] == "restricted" and r["kind"] == "board-add"
    ][0]
    assert "needs write access" in detail and "403" in detail


def test_a_row_the_plan_marks_restricted_is_journaled_restricted_with_no_call(
    world, planned, capsys
):
    facts = json.loads(planned.p("facts.json").read_text())
    facts["project_write"] = (
        "no"  # the writer cannot write to the Project: every Project row is planned restricted
    )
    planned.p("facts.json").write_text(json.dumps(facts))
    assert verb(capsys, planned, "plan-writes")[0] == 0
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "iteration") == "restricted"
    assert final_of(planned, "WEB-13", "board-add") == "restricted"
    assert final_of(planned, "WEB-13", "iteration") == "restricted"
    assert (
        final_of(planned, "WEB-12", "board-add") == "already-correct"
    )  # a re-read needs no permission
    assert (
        project_writes(world) == []
    )  # the issue rows need no Project permission and are written
    assert not [
        r
        for r in rows_of(planned)
        if r["state"] == "intent"
        and r["kind"] in ("board-add", "iteration", "pipeline", "status")
    ]


def test_a_row_whose_requirement_failed_is_failed_with_the_reason_and_no_call(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "error"
    go(capsys, planned, code=1)
    assert final_of(planned, "WEB-13", "board-add") == "failed"
    assert final_of(planned, "WEB-13", "iteration") == "failed"
    reason = [
        r["detail"]
        for r in rows_of(planned)
        if r["state"] == "failed" and r["kind"] == "iteration"
    ][0]
    assert reason.startswith("requires a-")
    assert all(c[3] != "PVTI_sample-org-web_13" for c in iteration_edits(world))


def test_the_item_edit_is_never_made_for_an_issue_that_is_not_on_the_board(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "lost"  # the add answers ok and applies nothing
    go(capsys, planned, code=1)
    assert final_of(planned, "WEB-13", "board-add") == "failed"
    assert final_of(planned, "WEB-13", "iteration") == "failed"
    assert [c[3] for c in iteration_edits(world)] == ["PVTI_sample-org-web_12"]


def test_a_row_whose_requirement_was_taken_out_of_the_run_is_failed_not_written(
    world, planned, capsys
):
    go(capsys, planned, code=1, without="board-add")
    assert final_of(planned, "WEB-13", "board-add") is None
    assert final_of(planned, "WEB-13", "iteration") == "failed"
    assert item_calls(world, "item-add") == []


def make_move(planned, capsys, title):
    """A `move` ruling for WEB-123 (on the board in Iteration 3), then the live read and the plan again."""
    tables.append(
        planned.p("rulings.tsv"),
        {
            "id": "R7",
            "time": "t",
            "kind": "move",
            "key": "WEB-123",
            "before": "",
            "value": title,
            "reason": "r",
            "source": "s",
            "by": "kim",
            "supersedes": "",
        },
    )
    assert run_live(planned, capsys)[0] == 0
    assert verb(capsys, planned, "plan-writes")[0] == 0


def test_a_move_row_writes_over_the_set_iteration_and_reads_it_back(
    world, planned, capsys
):
    make_move(planned, capsys, "Iteration 5")
    go(capsys, planned)
    assert final_of(planned, "WEB-123", "iteration") == "verified"
    assert final_of(planned, "WEB-123", "board-add") == "already-correct"
    edits = [c for c in iteration_edits(world) if c[3] == "PVTI_sample-org-web_123"]
    assert len(edits) == 1 and edits[0][-1] == "IT5"
    after = [
        r
        for r in rows_of(planned)
        if r["story key"] == "WEB-123" and r["state"] == "verified"
    ][0]
    assert (
        after["observed before"] == "Iteration 3"
        and after["observed after"] == "Iteration 5"
    )


def test_a_move_row_naming_an_iteration_the_board_does_not_list_is_failed_with_no_call(
    world, planned, capsys
):
    make_move(planned, capsys, "Iteration 99")
    go(capsys, planned, code=1)
    assert final_of(planned, "WEB-123", "iteration") == "failed"
    detail = [
        r["detail"]
        for r in rows_of(planned)
        if r["story key"] == "WEB-123" and r["state"] == "failed"
    ][0]
    assert detail == "iteration not on the board"
    assert not [c for c in iteration_edits(world) if c[3] == "PVTI_sample-org-web_123"]


def test_a_project_that_is_not_the_one_intake_recorded_refuses_before_any_write(
    world, planned, capsys
):
    facts = json.loads(planned.p("facts.json").read_text())
    facts["project"]["id"] = "PVT_other"
    planned.p("facts.json").write_text(json.dumps(facts))
    approve(planned)
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 4 and "E-ITER-REPO-REFUSED" in line, line
    assert write_calls(world) == []
    assert (
        not planned.p("apply-journal.tsv").exists()
        and not planned.p("apply-log.md").exists()
    )


def test_a_connection_error_reported_as_a_plain_failure_is_read_again_not_retried(
    world, planned, capsys
):
    planned.hub.mode["iteration"] = (
        "connection"  # applied, then the call fails with a connection error text
    )
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "iteration") == "verified"
    assert len(iteration_edits(world)) == 2  # one call each for WEB-12 and WEB-13


def test_a_read_that_raises_while_reading_back_leaves_the_row_failed_and_the_run_going(
    world, planned, capsys, monkeypatch
):
    real = applymod.Reader.current
    seen = {"n": 0}

    def current(self, row, fresh=False):
        if fresh and row["story key"] == "WEB-12" and row["kind"] == "iteration":
            seen["n"] += 1
            if seen["n"] == 2:  # the read-back
                raise applymod.snapshot.SnapshotError("E-ITER-GH-READ", "cut off", 3)
        return real(self, row, fresh)

    monkeypatch.setattr(applymod.Reader, "current", current)
    go(capsys, planned, code=1)
    assert final_of(planned, "WEB-12", "iteration") == "failed"
    assert (
        final_of(planned, "WEB-13", "iteration") == "verified"
    )  # the next independent row carried on
    assert not journal.open_intents(planned)


# ---------------------------------------------------------------- the issue rows and the watcher rows
WEB_ISSUES = "sample-org/web"
APPROVED_YES = [
    {"issue_field_name": "Approved", "single_select_option": {"name": "Yes"}}
]


def web_issue(world, number):
    return next(i for i in world.issues[WEB_ISSUES] if i["number"] == number)


def logins(world, number):
    return sorted(a["login"] for a in web_issue(world, number)["assignees"])


def api_calls(world, what):
    """The write calls of one issue endpoint: assignees or labels."""
    return [
        c for c in write_calls(world) if c[0] == "api" and c[3].endswith("/" + what)
    ]


def add_ruling(planned, kind, key, value, rid):
    tables.append(
        planned.p("rulings.tsv"),
        {
            "id": rid,
            "time": "t",
            "kind": kind,
            "key": key,
            "before": "",
            "value": value,
            "reason": "r",
            "source": "s",
            "by": "kim",
            "supersedes": "",
        },
    )


def states_of(run, key):
    """kind -> last journal state of every plan row of one story."""
    done = journal.last_states(run)
    return {
        r["kind"]: done.get(r["action id"])
        for r in tables.read(run.p("apply-plan.tsv"))
        if r["story key"] == key
    }


def test_an_assignee_is_added_once_and_verified_by_the_set_rule(world, planned, capsys):
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "assignee-add") == "verified"
    assert (
        final_of(planned, "WEB-12", "assignee-add") == "already-correct"
    )  # the owner is assigned already
    assert len(api_calls(world, "assignees")) == 1 and logins(world, 13) == [
        "lou-sample"
    ]
    mine = [
        r["state"]
        for r in rows_of(planned)
        if r["kind"] == "assignee-add" and r["story key"] == "WEB-13"
    ]
    assert mine == ["intent", "verified"]
    assert shapes(world) == CLEAN


def test_a_login_github_does_not_assign_is_failed_not_verified(world, planned, capsys):
    planned.hub.mode["assignee-add"] = (
        "unassignable"  # the answer is ok and the login is not in it
    )
    go(capsys, planned, code=1)
    assert final_of(planned, "WEB-13", "assignee-add") == "failed"
    detail = [
        r["detail"]
        for r in rows_of(planned)
        if r["kind"] == "assignee-add" and r["state"] == "failed"
    ][0]
    assert "did not assign" in detail and logins(world, 13) == []
    assert shapes(world) == without(
        LABELS13, APPROVED13
    )  # the label and approved rows require the assignee row


@pytest.mark.parametrize(
    "world", [{"assignees": ["lou-sample", "max-sample"]}], indirect=True
)
def test_a_ruled_removal_is_read_back_and_leaves_the_other_assignee(
    world, planned, capsys
):
    assert not any(
        states_of(planned, "WEB-12").values()
    )  # nothing is done before apply
    add_ruling(planned, "assignee-remove", "WEB-12", "max-sample", "R9")
    assert (
        run_live(planned, capsys)[0] == 0
        and verb(capsys, planned, "plan-writes")[0] == 0
    )
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "assignee-remove") == "verified"
    assert logins(world, 12) == [
        "lou-sample"
    ]  # the owner stays; only the ruled login went
    assert final_of(planned, "WEB-12", "assignee-add") == "already-correct"
    assert len([c for c in api_calls(world, "assignees") if c[2] == "DELETE"]) == 1
    assert shapes(world) == [
        CLEAN[0],
        ("DELETE", "repos/sample-org/web/issues/12/assignees"),
        *CLEAN[1:],
    ]


def test_a_removal_that_the_issue_ignores_is_failed(world, planned, capsys):
    planned.hub.mode["assignee-remove"] = "lost"
    add_ruling(planned, "assignee-remove", "WEB-12", "lou-sample", "R9")
    assert (
        run_live(planned, capsys)[0] == 0
        and verb(capsys, planned, "plan-writes")[0] == 0
    )
    go(capsys, planned, code=1)
    assert final_of(planned, "WEB-12", "assignee-remove") == "failed"
    assert logins(world, 12) == ["lou-sample"]
    assert shapes(world) == [
        CLEAN[0],
        ("DELETE", "repos/sample-org/web/issues/12/assignees"),
        *without(LABELS12, APPROVED12)[1:],
    ]


def test_the_trigger_label_is_added_once_to_each_story_and_a_second_run_adds_none(
    world, planned, capsys
):
    go(capsys, planned)
    assert (
        final_of(planned, "WEB-12", "trigger-label")
        == final_of(planned, "WEB-13", "trigger-label")
        == "verified"
    )
    assert len(api_calls(world, "labels")) == 2
    assert TRIGGER in [x["name"] for x in web_issue(world, 12)["labels"]]
    n = len(write_calls(world))
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert len(write_calls(world)) == n
    assert final_of(planned, "WEB-12", "trigger-label") == "already-correct"
    assert shapes(world) == CLEAN


def test_a_label_the_repository_lacks_is_failed_with_no_write_call(
    world, planned, capsys
):
    planned.hub.labels = set()
    go(capsys, planned, code=1)
    assert final_of(planned, "WEB-12", "trigger-label") == "failed"
    assert [
        r["detail"]
        for r in rows_of(planned)
        if r["kind"] == "trigger-label"
        and r["story key"] == "WEB-12"
        and r["state"] == "failed"
    ] == ["label missing"]
    assert api_calls(world, "labels") == []
    assert (
        final_of(planned, "WEB-12", "pipeline") == "verified"
    )  # the Pipeline does not need the label row
    assert shapes(world) == without(LABELS12, LABELS13, APPROVED12, APPROVED13)


def test_pipeline_and_status_are_written_from_empty_and_none_is_never_written(
    world, planned, capsys
):
    go(capsys, planned)
    for key in ("WEB-12", "WEB-13"):
        assert (
            final_of(planned, key, "pipeline")
            == final_of(planned, key, "status")
            == "verified"
        )
    edits = [
        c for c in item_calls(world, "item-edit") if "--single-select-option-id" in c
    ]
    assert len(edits) == 4 and "P_none" not in " ".join(" ".join(c) for c in edits)
    assert {c[-1] for c in edits if "F_status" in c} == {"S_ready"}
    row = [
        r for r in tables.read(planned.p("apply-plan.tsv")) if r["kind"] == "pipeline"
    ][0]
    after = [
        r["observed after"]
        for r in rows_of(planned)
        if r["action id"] == row["action id"] and r["state"] == "verified"
    ]
    assert after == [row["desired"]]
    assert shapes(world) == CLEAN


@pytest.mark.parametrize(
    "world", [{"nodes": [single("Status", "Backlog")]}], indirect=True
)
def test_a_status_of_backlog_is_written_over(world, planned, capsys):
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "status") == "verified"
    assert shapes(world) == CLEAN


@pytest.mark.parametrize(
    "world", [{"nodes": [single("Status", "Research")]}], indirect=True
)
def test_a_status_that_is_set_to_another_word_is_left_alone_and_never_written(
    world, planned, capsys
):
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "status") == "left-alone"
    assert final_of(planned, "WEB-13", "status") == "verified"
    assert not [
        c
        for c in item_calls(world, "item-edit")
        if c[3] == "PVTI_sample-org-web_12" and "F_status" in c
    ]
    assert shapes(world) == without(
        ("item-edit", E12, "F_status", "S_ready"), APPROVED12
    )  # the story has no approved row: its status is left alone


def test_the_pipeline_option_none_is_never_resolved_to_a_write(planned):
    reader = applymod.Reader(None, {"release": {}, "repositories": []})
    applier = applymod.Applier(
        planned,
        {"release": {"pipeline_field": "Pipeline"}},
        None,
        reader,
        {"fields": {"Pipeline": {"id": "F", "options": {"None": "X"}}}},
        [],
    )
    assert applier._field_option({"kind": "pipeline", "desired": "None"}) == (
        None,
        None,
    )


def test_a_story_approved_after_planning_gets_drift_on_every_watcher_row_and_no_write(
    world, planned, capsys
):
    web_issue(world, 12)["issue_field_values"] = (
        APPROVED_YES  # approved by someone since the plan was made
    )
    go(capsys, planned, code=1)
    mine = states_of(planned, "WEB-12")
    assert mine["trigger-label"] == mine["pipeline"] == mine["status"] == "drift"
    assert mine["iteration"] == "verified"  # not a watcher piece
    assert len([c for c in api_calls(world, "labels") if "issues/12/" in c[3]]) == 0
    assert not [
        c
        for c in item_calls(world, "item-edit")
        if c[3] == "PVTI_sample-org-web_12" and "--single-select-option-id" in c
    ]
    assert states_of(planned, "WEB-13")["trigger-label"] == "verified"
    why = [
        r["detail"]
        for r in rows_of(planned)
        if r["story key"] == "WEB-12" and r["kind"] == "trigger-label"
    ][0]
    assert "already approved" in why
    assert shapes(world) == without(
        LABELS12,
        ("item-edit", E12, "F_pipe", "P_tree"),
        ("item-edit", E12, "F_status", "S_ready"),
        APPROVED12,
    )


def test_an_approval_that_cannot_be_read_counts_as_approved(world, planned, capsys):
    del web_issue(world, 12)["issue_field_values"]
    go(capsys, planned, code=1)
    assert states_of(planned, "WEB-12")["trigger-label"] == "drift"
    why = [
        r["detail"]
        for r in rows_of(planned)
        if r["story key"] == "WEB-12" and r["kind"] == "trigger-label"
    ][0]
    assert "cannot be read" in why
    assert shapes(world) == without(
        LABELS12,
        ("item-edit", E12, "F_pipe", "P_tree"),
        ("item-edit", E12, "F_status", "S_ready"),
        APPROVED12,
    )
    assert (
        states_of(planned, "WEB-12")["pipeline"]
        == states_of(planned, "WEB-12")["status"]
        == "drift"
    )


def test_a_repeat_run_whose_journal_holds_a_verified_approved_action_reads_the_watcher_rows_again(
    world, planned, capsys
):
    go(capsys, planned)
    approved = [
        r
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12" and r["kind"] == "approved"
    ]
    assert len(approved) == 1  # the story has an approved row in the plan
    journal.append(
        planned,
        {
            "action id": approved[0]["action id"],
            "story key": "WEB-12",
            "kind": "approved",
            "state": "verified",
        },
    )
    web_issue(world, 12)["issue_field_values"] = APPROVED_YES  # this run's own approval
    n = len(write_calls(world))
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    mine = states_of(planned, "WEB-12")
    assert (
        mine["trigger-label"] == mine["pipeline"] == mine["status"] == "already-correct"
    )
    assert len(write_calls(world)) == n
    assert shapes(world) == CLEAN


def test_a_clean_run_makes_exactly_these_write_calls_in_this_order(
    world, planned, capsys
):
    go(capsys, planned)
    assert shapes(world) == CLEAN
    n = len(write_calls(world))
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert (
        shapes(world) == CLEAN and len(write_calls(world)) == n
    )  # a second run writes nothing


def test_a_timed_out_assignee_call_is_judged_by_the_read_back_alone(
    world, planned, capsys
):
    planned.hub.mode["assignee-add"] = "timeout"
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "assignee-add") == "verified"
    assert logins(world, 13) == ["lou-sample"]
    assert (
        len(api_calls(world, "assignees")) == 1
    )  # the timed-out call is never tried again
    assert shapes(world) == CLEAN


def test_an_assignee_answer_with_nothing_in_it_is_failed_even_when_the_read_back_shows_the_login(
    world, planned, capsys
):
    planned.hub.mode["assignee-add"] = "empty"
    go(capsys, planned, code=1)
    assert final_of(planned, "WEB-13", "assignee-add") == "failed"
    detail = [
        r["detail"]
        for r in rows_of(planned)
        if r["kind"] == "assignee-add" and r["state"] == "failed"
    ][0]
    assert "no assignee list" in detail and len(api_calls(world, "assignees")) == 1
    assert shapes(world) == without(LABELS13, APPROVED13)


def test_a_watcher_piece_the_repeat_run_finds_changed_is_drift_and_is_not_written_again(
    world, planned, capsys
):
    go(capsys, planned)
    approved = [
        r
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12" and r["kind"] == "approved"
    ][0]
    journal.append(
        planned,
        {
            "action id": approved["action id"],
            "story key": "WEB-12",
            "kind": "approved",
            "state": "verified",
        },
    )
    web_issue(world, 12)["issue_field_values"] = APPROVED_YES
    web_issue(world, 12)[
        "labels"
    ] = []  # the watcher took the trigger label off after picking the story up
    n = len(write_calls(world))
    assert (
        verb(capsys, planned, "apply", "--approved", "A1")[0] == 1
    )  # a drift is exit 1
    assert states_of(planned, "WEB-12")["trigger-label"] == "drift"
    assert (
        len(write_calls(world)) == n
    )  # the label is not added again after the approval
    assert shapes(world) == CLEAN


# ---------------------------------------------------------------- an interrupted journal, resumed, and restricted-writes.md
def plan_row(run, key, kind):
    return next(
        r
        for r in tables.read(run.p("apply-plan.tsv"))
        if r["story key"] == key and r["kind"] == kind
    )


def interrupt(run, key, kind):
    """A journal that ends on an `intent` row of this action: the run stopped after the intent."""
    r = plan_row(run, key, kind)
    journal.append(
        run,
        {
            "action id": r["action id"],
            "story key": key,
            "kind": kind,
            "state": "intent",
            "observed before": r["observed before"],
            "desired": r["desired"],
        },
    )
    return r["action id"]


def history(run, aid):
    return [r["state"] for r in rows_of(run) if r["action id"] == aid]


def test_an_intent_whose_write_did_succeed_is_settled_verified_with_no_second_write(
    world, planned, capsys
):
    aid = interrupt(planned, "WEB-13", "board-add")
    world.board.append(bare_item(13))  # the add reached GitHub before the run stopped
    go(capsys, planned)
    assert item_calls(world, "item-add") == []
    assert history(planned, aid) == ["intent", "verified"]
    assert (
        final_of(planned, "WEB-13", "iteration") == "verified"
    )  # the next row went on
    assert ("item-add", "sample-org/web/issues/13") not in shapes(world)
    detail = [
        r["detail"]
        for r in rows_of(planned)
        if r["action id"] == aid and r["state"] == "verified"
    ][0]
    assert "interrupted run" in detail


def test_an_intent_whose_write_did_not_happen_is_attempted_once_in_its_order(
    world, planned, capsys
):
    aid = interrupt(planned, "WEB-13", "board-add")
    go(capsys, planned)
    assert len(item_calls(world, "item-add")) == 1
    assert history(planned, aid) == ["intent", "intent", "verified"]
    assert shapes(world) == CLEAN


def test_an_intent_that_finds_a_third_value_is_drift_and_nothing_is_written_for_it(
    world, planned, capsys
):
    aid = interrupt(planned, "WEB-12", "iteration")
    set_iteration(world, 12, "Iteration 5")
    go(capsys, planned, code=1)
    assert history(planned, aid) == ["intent", "drift"]
    assert not [c for c in iteration_edits(world) if c[3] == E12]


def test_an_open_intent_for_an_assignee_is_settled_by_the_set_rule(
    world, planned, capsys
):
    aid = interrupt(planned, "WEB-13", "assignee-add")
    web_issue(world, 13)["assignees"] = [
        {"login": "lou-sample"},
        {"login": "max-sample"},
    ]  # added, and another beside it
    go(
        capsys, planned, code=1
    )  # the co-assignee blocks the approved row: condition (g)
    assert history(planned, aid) == ["intent", "verified"]
    assert api_calls(world, "assignees") == []


def test_a_row_an_earlier_run_verified_is_never_written_again_even_when_its_value_went_back(
    world, planned, capsys
):
    go(capsys, planned)
    set_iteration(world, 12, "")  # someone put the plan-time value back
    n = len(write_calls(world))
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 1
    assert final_of(planned, "WEB-12", "iteration") == "drift"
    assert len(write_calls(world)) == n


def test_restricted_writes_lists_each_restricted_row_with_the_permission_the_refusal_and_who_can_write(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "refused-token"
    go(capsys, planned)
    text = planned.p("restricted-writes.md").read_text(encoding="utf-8")
    assert "WEB-13 board-add" in text and "WEB-13 iteration" in text
    assert "needs write access to the organization Project" in text
    assert "who can make the write: an owner of the organization" in text
    assert "ghp_" not in text and "\u202e" not in text and "`" not in text
    assert "token removed" in text
    assert (
        text.count("\n- ") == 5 and text.count("- WEB-13 ") == 5
    )  # board-add, and the iteration, pipeline, status and approved rows that require it


def test_restricted_writes_says_so_when_nothing_was_restricted_and_is_written_every_run(
    world, planned, capsys
):
    go(capsys, planned)
    first = planned.p("restricted-writes.md").read_text(encoding="utf-8")
    assert "No row was restricted." in first
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert "No row was restricted." in planned.p("restricted-writes.md").read_text(
        encoding="utf-8"
    )


def test_only_apply_writes_restricted_writes_md():
    named = {
        p.relative_to(SKILL / "scripts").as_posix()
        for p in (SKILL / "scripts").rglob("*.py")
        if "restricted-writes" in p.read_text(encoding="utf-8")
    }
    assert named == {"iterplan.py", "lib/apply.py", "lib/closeout.py"}
    for ln in (
        (SKILL / "scripts" / "lib" / "closeout.py")
        .read_text(encoding="utf-8")
        .splitlines()
    ):
        if (
            "restricted-writes" in ln
        ):  # the status report names the file in an escalation, as text
            assert not re.search(r"write_text|open\(|append|unlink|touch", ln), ln
    driver = (SKILL / "scripts" / "iterplan.py").read_text(encoding="utf-8")
    assert driver.count("restricted-writes") == 1
    assert (
        "restricted-writes"
        in driver.split('register(\n    "apply",')[1].split("\n)\n")[0]
    )


# ---------------------------------------------------------------- the Approved rows, the count rule and the exit codes
FIVE = {"written": 12, "unchanged": 2, "closed": 0, "restricted": 0, "mismatches": 0}


def test_a_full_run_of_every_kind_exits_0_and_the_five_counts_add_up(
    world, planned, capsys
):
    line = go(capsys, planned)
    assert closeout.board_counts(planned) == FIVE
    for word, n in FIVE.items():
        assert f"{word}={n}" in line, line
    final = journal.last_states(planned)
    assert len(final) == 14 and set(final.values()) <= {"verified", "already-correct"}
    kinds = {r["kind"] for r in tables.read(planned.p("apply-plan.tsv"))}
    assert kinds == {
        "board-add",
        "iteration",
        "assignee-add",
        "trigger-label",
        "pipeline",
        "status",
        "approved",
    }
    for key in ("WEB-12", "WEB-13"):
        assert (
            logins(world, 13) == ["lou-sample"]
            and states_of(planned, key)["approved"] == "verified"
        )
    assert (
        "count rule: 2 of 2 counted stories are in Iteration 4"
        in planned.p("apply-log.md").read_text()
    )


def test_a_story_approved_after_planning_gets_drift_on_its_approved_row_and_the_exit_is_1_with_the_drift_code(
    world, planned, capsys
):
    web_issue(world, 12)["issue_field_values"] = APPROVED_YES
    line = go(capsys, planned, code=1)
    assert (
        "E-ITER-WRITE-DRIFT" in line
        and states_of(planned, "WEB-12")["approved"] == "drift"
    )
    assert APPROVED12 not in shapes(world) and APPROVED13 in shapes(
        world
    )  # the other story is approved


@pytest.mark.parametrize("world", [{"iteration": "Iteration 3"}], indirect=True)
def test_a_story_whose_iteration_stays_another_value_is_listed_in_the_subtraction_and_the_counts_add_up(
    world, planned, capsys
):
    line = go(capsys, planned)
    assert states_of(planned, "WEB-12")["iteration"] == "left-alone"
    log = planned.p("apply-log.md").read_text()
    assert "count rule: WEB-12 is not counted: its iteration row is left alone" in log
    assert "count rule: 1 of 1 counted stories are in Iteration 4" in log
    assert "E-ITER" not in line


def test_the_count_rule_fails_when_the_board_reads_another_value_even_with_every_row_verified(
    world, planned, capsys, monkeypatch
):
    real = applymod.count_rule

    def flipped(*a, **k):
        set_iteration(
            world, 12, "Iteration 3"
        )  # the board changes after the read-back of the row
        return real(*a, **k)

    monkeypatch.setattr(applymod, "count_rule", flipped)
    line = go(capsys, planned, code=1)
    assert (
        "E-ITER-WRITE-FAILED" in line
        and "WEB-12 is not in Iteration 4 on the board" in line
    )
    assert set(journal.last_states(planned).values()) <= {"verified", "already-correct"}


@pytest.mark.parametrize(
    "world",
    [
        {
            "blocked": [
                {
                    "number": 9,
                    "state": "open",
                    "repository_url": "https://api.github.com/repos/sample-org/web",
                }
            ]
        }
    ],
    indirect=True,
)
def test_a_story_held_back_at_planning_by_an_open_blocker_has_no_approved_row_is_listed_and_the_exit_is_0(
    world, planned, capsys
):
    kinds = {
        r["kind"]
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12"
    }
    assert (
        "approved" not in kinds and "trigger-label" in kinds
    )  # held back, not dropped
    receipt = [r for r in state.receipts(planned) if r["verb"] == "plan-writes"][-1]
    listed = [
        x
        for x in receipt["extra"]["start_left"]
        if x.startswith("WEB-12: start left to a person")
    ]
    assert listed and "waits for" in listed[0]
    go(capsys, planned)
    assert APPROVED12 not in shapes(world) and APPROVED13 in shapes(world)
    log = planned.p("apply-log.md").read_text(encoding="utf-8")
    assert (
        "- WEB-12: start left to a person: waits for" in log
    )  # apply lists it too, and it is not a failure


@pytest.mark.parametrize(
    "world",
    [
        {
            "blocked": [
                {
                    "number": 9,
                    "state": "open",
                    "repository_url": "https://api.github.com/repos/other-org/lib",
                }
            ]
        }
    ],
    indirect=True,
)
def test_an_external_prerequisite_that_closed_after_the_snapshot_does_not_abort_the_approval(
    world, planned, capsys
):
    # the snapshot holds the blocker of another organization as `other-org/lib#9`, open: the story is held back and the edge is kept
    assert "approved" not in {
        r["kind"]
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12"
    }
    world.blocked[(WEB_ISSUES, 12)] = []  # the blocker closes
    assert run_live(planned, capsys)[0] == 1  # the first read sees the drift
    map_file = planned.p("plan", "map.json")
    map_file.write_text(map_file.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    assert run_live(planned, capsys)[0] == 0  # the map was rebuilt: judged afresh
    assert verb(capsys, planned, "plan-writes")[0] == 0
    assert "approved" in {
        r["kind"]
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12"
    }  # the fresh read shows no open blocker
    go(capsys, planned)  # the retained edge names an identity without a display key
    assert APPROVED12 in shapes(world)


def test_a_closed_issue_and_a_read_only_repository_exit_0_both_escalated_with_no_failed_row(
    world, planned, capsys
):
    world.issues["sample-org/web"][2]["state"] = "closed"  # WEB-13
    planned.hub.mode["trigger-label"] = "refused"  # the label on WEB-12 is refused
    line = go(capsys, planned)
    final = journal.last_states(planned)
    assert "skipped-closed" in final.values() and "restricted" in final.values()
    assert "failed" not in final.values() and "drift" not in final.values()
    assert (
        states_of(planned, "WEB-12")["approved"] == "restricted"
    )  # it requires the label row
    five = closeout.board_counts(planned)
    assert five["closed"] > 0 and five["restricted"] > 0 and five["mismatches"] == 0
    assert all(f"{k}={v}" in line for k, v in five.items()), line
    assert (
        "WEB-13 is not counted: it has a skipped-closed row"
        in planned.p("apply-log.md").read_text()
    )


def test_an_approval_removed_between_runs_is_drift_on_the_repeat_run(
    world, planned, capsys
):
    go(capsys, planned)
    web_issue(world, 12)["issue_field_values"] = []  # someone took the approval off
    n = len(write_calls(world))
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 1 and "E-ITER-WRITE-DRIFT" in line
    assert states_of(planned, "WEB-12")["approved"] == "drift"
    assert len(write_calls(world)) == n  # the approval is not written again


def test_an_approval_removed_between_runs_is_still_not_written_on_a_third_run(
    world, planned, capsys
):
    go(capsys, planned)
    web_issue(world, 12)["issue_field_values"] = []  # someone took the approval off
    n = len(write_calls(world))
    for _ in range(2):  # the repeat run and the one after it
        code, line = verb(capsys, planned, "apply", "--approved", "A1")
        assert code == 1 and "E-ITER-WRITE-DRIFT" in line
        assert states_of(planned, "WEB-12")["approved"] == "drift"
        assert len(write_calls(world)) == n  # the person's removal is never overridden


def test_an_iteration_cleared_between_runs_is_still_not_written_on_a_third_run(
    world, planned, capsys
):
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "iteration") == "verified"
    set_iteration(world, 12, "")  # someone took the Iteration off
    n = len(iteration_edits(world))
    for _ in range(2):  # the repeat run and the one after it
        code, line = verb(capsys, planned, "apply", "--approved", "A1")
        assert code == 1 and "1 drifted" in line, line
        assert final_of(planned, "WEB-12", "iteration") == "drift"
        assert len(iteration_edits(world)) == n  # the person's change is never undone


def test_three_approved_runs_with_nothing_changed_never_report_drift(
    world, planned, capsys
):
    go(capsys, planned)
    n = len(write_calls(world))
    for _ in range(2):
        code, line = verb(capsys, planned, "apply", "--approved", "A1")
        assert code == 0, line
        assert states_of(planned, "WEB-12")["approved"] == "already-correct"
        assert "drift" not in journal.last_states(planned).values()
        assert len(write_calls(world)) == n


@pytest.mark.parametrize(
    "states,problems,code,error",
    [
        (
            [
                "verified",
                "already-correct",
                "left-alone",
                "skipped-closed",
                "restricted",
            ],
            [],
            0,
            "",
        ),
        (["verified", "failed"], [], 1, "E-ITER-WRITE-FAILED"),
        (["verified", "drift"], [], 1, "E-ITER-WRITE-DRIFT"),
        (["failed", "drift"], [], 1, "E-ITER-WRITE-FAILED"),
        (["verified", "intent"], [], 1, "E-ITER-WRITE-FAILED"),
        (
            ["verified", "already-correct"],
            ["WEB-1 is not in Iteration 4 on the board"],
            1,
            "E-ITER-WRITE-FAILED",
        ),
        ([], [], 0, ""),
    ],
)
def test_the_exit_code_of_each_state_combination(run, states, problems, code, error):
    for n, st in enumerate(states):
        journal.append(
            run,
            {
                "action id": f"a-{n}",
                "story key": "WEB-1",
                "kind": "board-add",
                "state": st,
            },
            NOW,
        )
    got = applymod.verdict(run, problems)
    assert got[0] == code and got[1] == error


def test_the_verdict_counts_only_the_actions_of_the_plan_this_run_applies(run):
    # a rebuilt map gives the actions new ids; the journal keeps the failed and drifted actions of the earlier plan as history
    for action, st in (
        ("a-old1", "failed"),
        ("a-old2", "drift"),
        ("a-new", "verified"),
    ):
        journal.append(run, row(action, st), NOW)
    assert applymod.verdict(run, [], {"a-new"})[:2] == (0, "")
    assert applymod.verdict(run, [], {"a-new", "a-old1"})[1] == "E-ITER-WRITE-FAILED"
    assert applymod.verdict(run, [], {"a-new", "a-old2"})[1] == "E-ITER-WRITE-DRIFT"
    assert applymod.verdict(run, [])[1] == "E-ITER-WRITE-FAILED"  # no plan given: all


@pytest.mark.parametrize(
    "world", [{"assignees": ["lou-sample", "max-sample"]}], indirect=True
)
def test_a_full_replay_with_all_eight_kinds_exits_0_and_the_counts_add_up(
    world, planned, capsys
):
    add_ruling(planned, "assignee-remove", "WEB-12", "max-sample", "R9")
    assert (
        run_live(planned, capsys)[0] == 0
        and verb(capsys, planned, "plan-writes")[0] == 0
    )
    kinds = {
        r["kind"]
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12"
    }
    assert kinds == {
        "board-add",
        "iteration",
        "assignee-remove",
        "assignee-add",
        "trigger-label",
        "pipeline",
        "status",
        "approved",
    }  # the eight kinds this build writes, on one story
    line = go(capsys, planned)
    mine = states_of(planned, "WEB-12")
    assert set(mine) == kinds and set(mine.values()) <= {"verified", "already-correct"}
    assert mine["approved"] == mine["assignee-remove"] == "verified"
    assert logins(world, 12) == ["lou-sample"]
    five = closeout.board_counts(planned)
    assert (
        sum(five.values()) == len(journal.last_states(planned))
        and five["mismatches"] == 0
    )
    assert all(f"{k}={v}" in line for k, v in five.items())


def test_the_count_rule_counts_a_moved_story_against_its_own_target(
    world, planned, capsys, monkeypatch
):
    make_move(planned, capsys, "Iteration 5")
    go(capsys, planned)
    assert (
        "1 of 1 counted stories are in Iteration 5 (1 planned)"
        in planned.p("apply-log.md").read_text()
    )
    # a moved story the board does not show in its target fails the rule, every row being verified
    real = applymod.count_rule

    def flipped(*a, **k):
        set_iteration(world, 123, "Iteration 3")
        return real(*a, **k)

    monkeypatch.setattr(applymod, "count_rule", flipped)
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 1 and "WEB-123 is not in Iteration 5 on the board" in line
