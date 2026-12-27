"""Behavior tests for the /sc:issue --prepare helper (issue 773, design section 8).

Enforcement type: EXECUTABLE (script behavior). The helper runs against a scripted
fake ``gh`` (``World``): no network, no sleep (the membership wait goes through an
injected no-op), no file written outside ``tmp_path``. Every value is made up.

Every test passes ``--config-dir`` pointing into ``tmp_path``, so the real
``~/.config/superclaude`` is never read.
"""

import contextlib
import importlib.util
import io
import json
import subprocess
from datetime import date
from pathlib import Path

import pytest

from superclaude.cli.issue_pipeline import complete
from superclaude.cli.issue_watch import github, launch, predicates

_SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py"
)
_spec = importlib.util.spec_from_file_location("issue_prepare", _SCRIPT)
ip = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ip)

REPO = "IronbellyOrg/IronClaude"
OWNER, NAME = REPO.split("/")
NUMBER = 773
FIELD_VALUES_PATH = f"repos/{REPO}/issues/{NUMBER}/issue-field-values"
LOGIN = "octocat"
TRIGGER = "issue-watch:trigger"
PROJECT = "PVT_kwDOtest0001"
STATUS_FIELD = "PVTSSF_status0001"
PIPELINE_FIELD = "PVTSSF_pipeline001"
ITEM = "PVTI_item0001"
ITERATION_FIELD = "PVTIF_iteration01"
PRIORITY_FIELD = "PVTSSF_priority001"
PRIORITY_OPTIONS = ["Urgent", "High", "Medium", "Low"]
TODAY = date(2026, 12, 16)
"""The date every test runs on, so no test reads the clock."""
TWO_ITERATIONS = [  # Dec 1 to Dec 14, then Dec 15 to Dec 28
    {"id": "it_one", "title": "Sprint 1", "startDate": "2026-12-01", "duration": 14},
    {"id": "it_two", "title": "Sprint 2", "startDate": "2026-12-15", "duration": 14},
]
STATUS_OPTIONS = ["Backlog", "Research", "Spec", "Plan", "Debug", "Ready", "Implement"]
PIPELINE_OPTIONS = ["None", "Worktree", "Full", "Full Submit"]

SEEN: list[list[str]] = []
"""Every argument list any ``World`` received since the last reset (safety scan)."""

WORLDS: list["World"] = []
"""Every ``World`` made since the last reset (safety scan of the mutations)."""

CANARY = "CANARY-issue-text-7f3a9c"
FORBIDDEN_TEXT = (
    "label create",
    "addProjectV2ItemById",
    "deleteProjectV2Item",
    "createProjectV2Field",
    "{owner}",
)
WRITE_METHODS = ("PUT", "PATCH", "DELETE", "-X")


def option_id(prefix: str, name: str) -> str:
    return prefix + name.replace(" ", "_")


def org_field(field_id: int, name: str, options: list[str]) -> dict:
    """One organization issue field; option ids are numbers, as the read-back's ``value``."""
    return {
        "id": field_id,
        "name": name,
        "data_type": "single_select",
        "options": [
            {"id": field_id * 10 + i, "name": o} for i, o in enumerate(options, 1)
        ],
    }


class World:
    """A scripted GitHub: one issue, its repository labels, Projects and Project items."""

    def __init__(
        self,
        state="OPEN",
        assignees=(),
        labels=(),
        repo_labels=(TRIGGER,),
        approved=False,
        approval_readable=True,
        status=None,
        pipeline=None,
        projects=(PROJECT,),
        items=None,
    ):
        self.state = state
        self.assignees = list(assignees)
        self.labels = list(labels)
        self.repo_labels = list(repo_labels)
        self.approved = approved
        self.approval_readable = approval_readable
        self.status = status
        self.pipeline = pipeline
        self.projects = list(projects)
        self.items = items  # callable(read_number) -> nodes, or None for one live item
        self.status_options = list(STATUS_OPTIONS)
        self.pipeline_options = list(PIPELINE_OPTIONS)
        self.pipeline_field = True
        self.iteration_field = True
        self.iterations = [dict(i) for i in TWO_ITERATIONS]
        self.iteration_id = None  # the item's current iteration
        self.priority_project_field = True  # the Project has a Priority field
        self.priority_project_options = list(PRIORITY_OPTIONS)
        self.project_priority = None  # the item's current Project Priority
        self.permissions: dict[str, str] = {}  # collaborator login -> permission
        # any of: assignee, label, mutation (both fields), pipeline_mutation, status_mutation
        self.deny = set()
        # the same names; a write that is accepted but not applied
        self.ignore = set()
        self.calls: list[list[str]] = []
        self.mutations: list[tuple[str, dict]] = []
        self.item_reads = 0
        self.more_from_read = 0  # from this item read on, every page says "more follow"
        self.pages_per_read = 1  # each complete item read is served in this many pages
        self._page = 0
        self.runs = 0
        self.canary = None
        self.canary_served = False
        # the organization's issue fields (shape assumed, see issue_prepare.read_org_fields)
        self.org_fields = [
            org_field(101, "Complexity", ["Simple", "Medium", "Complex"]),
            org_field(102, "Priority", ["Urgent", "High", "Medium", "Low"]),
        ]
        self.org_lookup_ok = True
        self.values_reads_ok = 99  # reads of the issue's values that succeed
        self.field_values: dict[int, str] = {}  # field id -> selected option name
        self.field_posts: list[tuple[list[str], dict]] = []  # argv, body of each POST
        WORLDS.append(self)

    # --- the fake gh -----------------------------------------------------------
    def node(self, project=PROJECT, archived=False, item=ITEM):
        pipeline_field = None
        if self.pipeline_field:
            pipeline_field = {
                "id": PIPELINE_FIELD,
                "options": [
                    {"id": option_id("P_", o), "name": o} for o in self.pipeline_options
                ],
            }
        priority_field = None
        if self.priority_project_field:
            priority_field = {
                "id": PRIORITY_FIELD,
                "options": [
                    {"id": option_id("PR_", o), "name": o}
                    for o in self.priority_project_options
                ],
            }
        return {
            "id": item,
            "isArchived": archived,
            "priority": {"name": self.project_priority}
            if self.project_priority
            else {},
            "project": {
                "id": project,
                "priorityField": priority_field,
                "statusField": {
                    "id": STATUS_FIELD,
                    "options": [
                        {"id": option_id("S_", o), "name": o}
                        for o in self.status_options
                    ],
                },
                "pipelineField": pipeline_field,
                "iterationField": {
                    "id": ITERATION_FIELD,
                    "configuration": {"iterations": self.iterations},
                }
                if self.iteration_field
                else None,
            },
            "status": {"name": self.status} if self.status else {},
            "pipeline": {"name": self.pipeline} if self.pipeline else {},
            "iteration": {"iterationId": self.iteration_id}
            if self.iteration_id
            else {},
        }

    def __call__(self, argv):
        self.calls.append(argv)
        SEEN.append(argv)
        head = argv[:3]
        if head == ["gh", "issue", "view"]:
            return 0, self._issue_json(), ""
        if head == ["gh", "api", "user"]:
            return 0, LOGIN + "\n", ""
        if head == ["gh", "label", "list"]:
            return 0, json.dumps([{"name": n} for n in self.repo_labels]), ""
        if head == ["gh", "issue", "edit"]:
            return self._edit(argv)
        if head == ["gh", "api", "--method"]:
            if argv[3] == "POST":
                return self._post_field_values(argv)
            if argv[4].startswith("orgs/"):
                if not self.org_lookup_ok:
                    return 1, "", "HTTP 404: Not Found"
                return 0, json.dumps(self.org_fields), ""
            if argv[4].endswith("/issue-field-values"):
                if self.values_reads_ok <= 0:
                    return 1, "", "HTTP 502: Bad Gateway"
                self.values_reads_ok -= 1
                return 0, json.dumps(self._field_rows()), ""
            if "/collaborators/" in argv[4]:
                permission = self.permissions.get(argv[4].split("/")[-2])
                if permission is None:
                    return 1, "", "HTTP 404: Not Found"
                return 0, permission + "\n", ""
            if not self.approval_readable:
                return 0, "not json", ""
            return 0, json.dumps({"approved": self.approved}), ""
        if head == ["gh", "api", "graphql"]:
            return self._graphql(argv)
        return 1, "", "unexpected call"

    def _issue_json(self):
        data = {
            "state": self.state,
            "assignees": [{"login": a} for a in self.assignees],
            "labels": [{"name": n} for n in self.labels],
        }
        if self.canary:
            data.update(title=self.canary, body=self.canary, comments=[self.canary])
            self.canary_served = True
        return json.dumps(data)

    def _edit(self, argv):
        if "--add-assignee" in argv:
            if "assignee" in self.deny:
                return 1, "", "HTTP 403: Must have push access\nsecond line"
            if "assignee" not in self.ignore:
                who = argv[argv.index("--add-assignee") + 1]
                who = LOGIN if who == "@me" else who
                if who not in self.assignees:  # GitHub keeps one entry per login
                    self.assignees.append(who)
                if "--remove-assignee" in argv:
                    gone = argv[argv.index("--remove-assignee") + 1].split(",")
                    self.assignees = [a for a in self.assignees if a not in gone]
            return 0, "", ""
        name = argv[argv.index("--add-label") + 1]
        if "label" in self.deny:
            return 1, "", "HTTP 403: Resource not accessible"
        if "label" not in self.ignore:
            self.labels.append(name)
        return 0, "", ""

    def _field_rows(self):
        """The issue's values as GitHub lists them: ``value`` is the option id."""
        rows = []
        for field in self.org_fields:
            chosen = self.field_values.get(field["id"])
            for option in field["options"]:
                if option["name"] == chosen:
                    rows.append(
                        {
                            "issue_field_id": field["id"],
                            "issue_field_name": field["name"],
                            "value": option["id"],
                            "single_select_option": {
                                "id": option["id"],
                                "name": chosen,
                            },
                        }
                    )
        return rows

    def _post_field_values(self, argv):
        # the body is in the file named after --input; it is read while the call runs
        body = json.loads(Path(argv[argv.index("--input") + 1]).read_text())
        self.field_posts.append((argv, body))
        if "field_write" in self.deny:
            return 1, "", "HTTP 403: Resource not accessible\nsecond line"
        if "field_write" not in self.ignore:
            for row in body["issue_field_values"]:
                self.field_values[row["field_id"]] = row["value"]
        return 0, "[]", ""

    def field_calls(self):
        return [c for c in self.calls if any("issue-field" in a for a in c)]

    def _graphql(self, argv):
        query = next(a for a in argv if a.startswith("query="))[len("query=") :]
        if "projectsV2" in query:
            nodes = [{"id": p, "number": i} for i, p in enumerate(self.projects)]
            page = {"nodes": nodes, "pageInfo": {"hasNextPage": False}}
            reply = {"data": {"repository": {"projectsV2": page}}}
            return 0, json.dumps(reply), ""
        if "projectItems" in query:
            self.item_reads += 1
            nodes = self.items(self.item_reads) if self.items else [self.node()]
            more = bool(self.more_from_read) and self.item_reads >= self.more_from_read
            if self.pages_per_read > 1:  # every item read comes in this many pages
                after = any(a.startswith("after=") for a in argv)
                self._page = self._page + 1 if after else 1
                more = self._page < self.pages_per_read
                if more:
                    nodes = []  # the item is on the last page
            info = {"hasNextPage": more, "endCursor": "cursor-1" if more else None}
            page = {"nodes": nodes, "pageInfo": info}
            reply = {"data": {"repository": {"issue": {"projectItems": page}}}}
            return 0, json.dumps(reply), ""
        variables = dict(
            a.split("=", 1) for a in argv if "=" in a and not a.startswith("query=")
        )
        self.mutations.append((query, variables))
        if "iterationId" in variables:
            if "iteration_mutation" in self.deny:
                return 1, "", "GraphQL: INSUFFICIENT_SCOPES"
            if "iteration_mutation" not in self.ignore:
                self.iteration_id = variables["iterationId"]
            return 0, json.dumps({"data": {"updateProjectV2ItemFieldValue": {}}}), ""
        if variables["fieldId"] == PRIORITY_FIELD:
            if "priority_project_mutation" in self.deny:
                return 1, "", "GraphQL: INSUFFICIENT_SCOPES"
            if "priority_project_mutation" not in self.ignore:
                self.project_priority = variables["optionId"][3:].replace("_", " ")
            return 0, json.dumps({"data": {"updateProjectV2ItemFieldValue": {}}}), ""
        field = "status" if variables["fieldId"] == STATUS_FIELD else "pipeline"
        if self.deny & {"mutation", f"{field}_mutation"}:
            return 1, "", "GraphQL: INSUFFICIENT_SCOPES"
        if not self.ignore & {"mutation", f"{field}_mutation"}:
            value = variables["optionId"][2:].replace("_", " ")
            if variables["fieldId"] == STATUS_FIELD:
                self.status = value
            else:
                self.pipeline = value
        return 0, json.dumps({"data": {"updateProjectV2ItemFieldValue": {}}}), ""

    # --- what the tests ask -----------------------------------------------------
    def issue_edits(self):
        return [c for c in self.calls if c[:3] == ["gh", "issue", "edit"]]

    def mutated_fields(self):
        return [variables["fieldId"] for _, variables in self.mutations]

    def permission_reads(self):
        return [c for c in self.calls if any("/collaborators/" in a for a in c)]


def run(world, tmp_path, *extra, config=None, reads=1, today=TODAY):
    """Run ``ip.main`` against ``world``; return ``(exit code, stdout lines)``."""
    config = config if config is not None else tmp_path / "config"
    argv = ["--repo", REPO, "--issue", str(NUMBER), "--config-dir", str(config)]
    argv += ["--membership-reads", str(reads), *extra]
    world.runs += 1
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = ip.main(argv, runner=world, sleep=lambda seconds: None, today=today)
    return code, buffer.getvalue().splitlines()


def write_config(tmp_path, defaults=None, watcher=None):
    """A config directory with an optional defaults file and watcher config."""
    config = tmp_path / "config"
    (config / "issue-watch.d").mkdir(parents=True, exist_ok=True)
    if defaults is not None:
        (config / ip.DEFAULTS_FILE).write_text(json.dumps(defaults))
    if watcher is not None:
        (config / "issue-watch.d" / "repo.json").write_text(json.dumps(watcher))
    return config


def check_argv(argv):
    """The helper may never send these, in any test (design section 4.3)."""
    text = " ".join(argv)  # one space, so a two-word phrase can match an argument list
    for word in FORBIDDEN_TEXT:
        assert word not in text, (word, argv)
    for index, arg in enumerate(argv):
        assert arg not in WRITE_METHODS, argv
        if arg == "--method":
            if argv[index + 1] == "POST":
                # the one allowed write over the REST API: the issue-field values POST
                assert argv[index + 2] == FIELD_VALUES_PATH, argv
                assert argv[index + 3] == "--input", argv
            else:
                assert argv[index + 1] == "GET", argv
        if arg == "--repo":
            assert argv[index + 1] == REPO, argv
        if arg.startswith("repos/"):
            assert arg.startswith(f"repos/{REPO}/"), argv
        if arg.startswith("orgs/"):  # the one allowed organization read
            assert arg == f"orgs/{OWNER}/issue-fields", argv
        if arg.startswith("owner="):
            assert arg == f"owner={OWNER}", argv
        if arg.startswith("name="):
            assert arg == f"name={NAME}", argv
    if "Approved" in text:
        # only the one read-only approval projection may name the field
        assert argv[:4] == ["gh", "api", "--method", "GET"], argv
        assert argv[4] == f"repos/{REPO}/issues/{NUMBER}", argv


def check_mutations(world):
    for query, _ in world.mutations:
        assert query in (complete.MOVE_MUTATION, ip.ITERATION_MUTATION)
    fields = world.mutated_fields()
    assert set(fields) <= {
        STATUS_FIELD,
        PIPELINE_FIELD,
        ITERATION_FIELD,
        PRIORITY_FIELD,
    }
    for field in set(fields):
        assert fields.count(field) <= world.runs, fields


@pytest.fixture(autouse=True)
def safety_scan():
    """After every test, scan every argument list and mutation the fake saw."""
    SEEN.clear()
    WORLDS.clear()
    yield
    for argv in SEEN:
        check_argv(argv)
    for world in WORLDS:
        check_mutations(world)


# --- the normal flow and its repeat -------------------------------------------------


def test_first_run_writes_pipeline_before_status(tmp_path):
    world = World()
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert code == 0
    assert lines == [
        f"prepared: assignee @{LOGIN}",
        f"prepared: label {TRIGGER}",
        "prepared: Status Research",
        "prepared: Pipeline Worktree",
        "note: watcher config: not found",
        "prepare: complete",
    ]
    assert world.mutated_fields() == [PIPELINE_FIELD, STATUS_FIELD]
    assert [v["optionId"] for _, v in world.mutations] == ["P_Worktree", "S_Research"]
    assert {v["projectId"] for _, v in world.mutations} == {PROJECT}
    assert {v["itemId"] for _, v in world.mutations} == {ITEM}
    assert len(world.issue_edits()) == 2


def test_second_run_makes_no_writes(tmp_path):
    world = World()
    run(world, tmp_path, "--status", "research", "--level", "worktree")
    writes_before = len(world.mutations)
    world.calls.clear()
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert code == 0
    assert lines[:4] == [
        f"already: assignee @{LOGIN}",
        f"already: label {TRIGGER}",
        "already: Status Research",
        "already: Pipeline Worktree",
    ]
    assert lines[-1] == "prepare: complete"
    assert len(world.mutations) == writes_before
    assert world.issue_edits() == []


def test_prepare_alone_reads_neither_approval_nor_project(tmp_path):
    world = World()
    code, lines = run(world, tmp_path)
    assert code == 0
    assert lines == [
        f"prepared: assignee @{LOGIN}",
        f"prepared: label {TRIGGER}",
        "prepare: complete",
    ]
    assert not [c for c in world.calls if c[:3] == ["gh", "api", "--method"]]
    assert not [c for c in world.calls if c[:3] == ["gh", "api", "graphql"]]


# --- --read-status: the read-only Project Status read of the start rule (issue 1101) ----


class ReadFails(World):
    """A World whose one GraphQL read (``projectsV2`` or ``projectItems``) fails."""

    def __init__(self, fail, **kwargs):
        super().__init__(**kwargs)
        self.fail = fail

    def _graphql(self, argv):
        query = next(a for a in argv if a.startswith("query="))
        if self.fail in query:
            return 1, "", "HTTP 502: Bad Gateway"
        return super()._graphql(argv)


def assert_only_the_two_read_queries(world):
    """No call but the Project and the Project-items read queries reached the runner."""
    assert world.calls, "the helper made no call"
    for argv in world.calls:
        assert argv[:3] == ["gh", "api", "graphql"], argv
        query = next(a for a in argv if a.startswith("query="))
        assert ("projectsV2" in query) != ("projectItems" in query), argv
        assert "mutation" not in query.lower(), argv
    assert world.mutations == []
    assert world.issue_edits() == []
    assert world.field_posts == []


@pytest.mark.parametrize(
    "option,word",
    [
        ("Plan", "plan"),
        ("plan", "plan"),
        ("Spec", "spec"),
        ("Research", "research"),
        ("Backlog", "none"),
        ("Ready", "none"),
        ("Done", "none"),
        ("Totally Unknown", "none"),
    ],
)
def test_read_status_maps_the_status_option_and_makes_only_read_calls(
    tmp_path, option, word
):
    world = World(status=option)
    code, lines = run(world, tmp_path, "--read-status")
    assert code == 0
    assert lines == [f"project-status: {word} - option {option}"]
    assert_only_the_two_read_queries(world)


def test_read_status_with_no_status_set_reads_none(tmp_path):
    world = World()
    code, lines = run(world, tmp_path, "--read-status")
    assert (code, lines) == (0, ["project-status: none - no Status set"])
    assert_only_the_two_read_queries(world)


@pytest.mark.parametrize("fail", ["projectsV2", "projectItems"])
def test_read_status_after_a_failed_read_is_none_and_never_a_stop(tmp_path, fail):
    world = ReadFails(fail, status="Plan")
    code, lines = run(world, tmp_path, "--read-status")
    assert (code, lines) == (0, ["project-status: none - lookup failed"])
    assert world.mutations == []
    assert world.issue_edits() == []


@pytest.mark.parametrize(
    "projects,reason",
    [
        ((PROJECT, "PVT_kwDOtest0002"), "project_ambiguous"),
        ((), "no_project"),
    ],
)
def test_read_status_with_an_unresolved_project_is_none_with_the_reason(
    tmp_path, projects, reason
):
    world = World(status="Plan", projects=projects)
    code, lines = run(world, tmp_path, "--read-status")
    assert code == 0
    assert lines == [f"project-status: none - project not resolved ({reason})"]
    assert world.mutations == []


def test_read_status_with_a_project_that_does_not_match_the_watcher_config_is_none(
    tmp_path,
):
    config = write_config(
        tmp_path, watcher={"repo": REPO, "project_id": "PVT_kwDOother0001"}
    )
    world = World(status="Plan")
    code, lines = run(world, tmp_path, "--read-status", config=config)
    assert code == 0
    assert lines == ["project-status: none - project not resolved (project_mismatch)"]
    assert world.mutations == []


def test_read_status_for_an_issue_that_is_not_in_the_project_is_none(tmp_path):
    world = World(items=lambda read: [])
    code, lines = run(world, tmp_path, "--read-status")
    assert (code, lines) == (0, ["project-status: none - issue is not in the Project"])
    assert world.mutations == []


@pytest.mark.parametrize(
    "flags",
    [
        ("--status", "plan"),
        ("--level", "full"),
        ("--assignee", LOGIN),
        ("--no-assign",),
        ("--no-label",),
        ("--complexity", "simple"),
        ("--priority", "high"),
        ("--iteration", "current"),
        ("--out", "prepare.json"),
    ],
)
def test_read_status_with_a_write_flag_exits_2_without_any_gh_call(tmp_path, flags):
    world = World()
    code, lines = run(world, tmp_path, "--read-status", *flags)
    assert code == 2
    assert lines == []
    assert world.calls == []


def test_the_json_out_file_holds_the_same_facts(tmp_path):
    world = World()
    out = tmp_path / "out" / "prepare.json"
    run(world, tmp_path, "--status", "research", "--out", str(out))
    data = json.loads(out.read_text())
    assert data["repo"] == REPO
    assert data["issue"] == NUMBER
    assert data["project_id"] == PROJECT
    assert data["prepare"] == "complete"
    assert [row["item"] for row in data["items"]] == ["assignee", "label", "Status"]
    assert all(row["state"] == "prepared" for row in data["items"])


# --- finding the live item -----------------------------------------------------------


def test_not_in_the_project_writes_nothing_after_all_membership_reads(tmp_path):
    world = World(items=lambda read: [])
    code, lines = run(world, tmp_path, "--status", "research", reads=3)
    assert code == 0
    assert world.item_reads == 3
    assert world.mutations == []
    assert "not set: Status Research: issue is not in the Project" in lines
    assert lines[-1] == "prepare: partial"


def test_an_item_that_appears_on_the_second_read_is_used(tmp_path):
    world = World()
    world.items = lambda read: [] if read < 2 else [world.node()]
    code, lines = run(world, tmp_path, "--status", "research", reads=3)
    assert "prepared: Status Research" in lines
    assert world.item_reads == 3  # two membership reads, then the read-back
    assert len(world.mutations) == 1


@pytest.mark.parametrize(
    ("make_items", "reason"),
    [
        (lambda w: lambda read: [w.node(archived=True)], "issue is not in the Project"),
        (
            lambda w: lambda read: [w.node(item="PVTI_a"), w.node(item="PVTI_b")],
            "more than one live item",
        ),
        (
            lambda w: lambda read: [w.node(project="PVT_kwDOother001")],
            "issue is not in the Project",
        ),
    ],
    ids=["all-archived", "two-live-items", "item-on-another-project"],
)
def test_items_that_are_not_the_one_live_item_are_refused(tmp_path, make_items, reason):
    world = World()
    world.items = make_items(world)
    code, lines = run(world, tmp_path, "--status", "research")
    assert f"not set: Status Research: {reason}" in lines
    assert world.mutations == []


# --- which Project ------------------------------------------------------------------


def test_one_project_is_used_and_the_missing_config_is_noted(tmp_path):
    world = World()
    code, lines = run(world, tmp_path, "--status", "research")
    assert "prepared: Status Research" in lines
    assert "note: watcher config: not found" in lines


def test_several_projects_use_the_defaults_entry(tmp_path):
    other = "PVT_kwDOother001"
    world = World(projects=(other, PROJECT))
    config = write_config(tmp_path, defaults={"projects": {REPO: PROJECT}})
    code, lines = run(world, tmp_path, "--status", "research", config=config)
    assert "prepared: Status Research" in lines
    assert {v["projectId"] for _, v in world.mutations} == {PROJECT}


def test_several_projects_without_a_defaults_entry_are_ambiguous(tmp_path):
    world = World(projects=("PVT_kwDOother001", PROJECT))
    code, lines = run(world, tmp_path, "--status", "research")
    reason = "project not resolved (project_ambiguous)"
    assert f"not set: Status Research: {reason}" in lines
    assert world.mutations == []


def test_no_project_is_refused(tmp_path):
    world = World(projects=())
    code, lines = run(world, tmp_path, "--status", "research", "--level", "full")
    reason = "project not resolved (no_project)"
    assert f"not set: Status Research: {reason}" in lines
    assert f"not set: Pipeline Full: {reason}" in lines
    assert world.mutations == []


def test_a_watcher_config_with_another_project_is_a_mismatch(tmp_path):
    world = World()
    config = write_config(
        tmp_path, watcher={"repo": REPO, "project_id": "PVT_kwDOelsewhere"}
    )
    code, lines = run(world, tmp_path, "--status", "research", config=config)
    reason = "project not resolved (project_mismatch)"
    assert f"not set: Status Research: {reason}" in lines
    assert "note: watcher config: not found" not in lines
    assert world.mutations == []


# --- the approval guard --------------------------------------------------------------


@pytest.mark.parametrize(
    ("kwargs", "reason"),
    [
        ({"approved": True}, "issue is already approved"),
        ({"approval_readable": False}, "approval unreadable"),
    ],
    ids=["approved", "unreadable"],
)
def test_no_project_write_when_approved_or_approval_unreadable(
    tmp_path, kwargs, reason
):
    world = World(**kwargs)
    code, lines = run(world, tmp_path, "--status", "research", "--level", "full")
    assert world.mutations == []
    assert f"not set: Status Research: {reason}" in lines
    assert f"not set: Pipeline Full: {reason}" in lines
    # the assignee and the label are still written
    assert f"prepared: assignee @{LOGIN}" in lines
    assert f"prepared: label {TRIGGER}" in lines


# --- the Status guard ----------------------------------------------------------------


@pytest.mark.parametrize("current", [None, "Backlog"])
def test_status_moves_from_empty_or_backlog(tmp_path, current):
    world = World(status=current)
    code, lines = run(world, tmp_path, "--status", "spec")
    assert "prepared: Status Spec" in lines
    assert world.status == "Spec"


@pytest.mark.parametrize("current", ["Research", "In review", "Implement"])
def test_status_is_never_moved_from_a_later_value(tmp_path, current):
    world = World(status=current)
    code, lines = run(world, tmp_path, "--status", "spec")
    assert f"not set: Status Spec: current Status is {current}" in lines
    assert world.mutations == []


def test_a_status_that_already_has_the_wanted_value_is_not_written(tmp_path):
    world = World(status="Research")
    code, lines = run(world, tmp_path, "--status", "research")
    assert "already: Status Research" in lines
    assert world.mutations == []


@pytest.mark.parametrize("word", ["implement", "in-progress", "in-review", "done"])
def test_statuses_that_belong_to_the_watcher_are_refused_as_arguments(capsys, word):
    world = World()
    code = ip.main(
        ["--repo", REPO, "--issue", str(NUMBER), "--status", word],
        runner=world,
        sleep=lambda seconds: None,
    )
    assert code == 2
    assert world.calls == []
    assert capsys.readouterr().out == ""


# --- fields and options ---------------------------------------------------------------


def test_a_missing_option_is_reported_and_never_created(tmp_path):
    world = World()
    world.status_options.remove("Research")
    code, lines = run(world, tmp_path, "--status", "research")
    assert "not set: Status Research: field or option not found" in lines
    assert world.mutations == []


def test_a_missing_pipeline_field_stops_the_status_write(tmp_path):
    world = World()
    world.pipeline_field = False
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert "not set: Pipeline Worktree: field or option not found" in lines
    assert "not set: Status Research: Pipeline not set" in lines
    assert "prepared: Status Research" not in lines
    assert lines[-1] == "prepare: partial"
    assert world.mutations == []


def test_a_missing_pipeline_option_stops_the_status_write(tmp_path):
    world = World()
    world.pipeline_options.remove("Worktree")
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert "not set: Pipeline Worktree: field or option not found" in lines
    assert "not set: Status Research: Pipeline not set" in lines
    assert world.mutations == []


def test_a_refused_pipeline_write_stops_the_status_write(tmp_path):
    world = World()
    world.deny = {"pipeline_mutation"}
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    denied = "write denied (GraphQL: INSUFFICIENT_SCOPES)"
    assert f"not set: Pipeline Worktree: {denied}" in lines
    assert "not set: Status Research: Pipeline not set" in lines
    assert "fix: gh auth refresh -s project" in lines
    assert f"prepared: assignee @{LOGIN}" in lines
    assert lines[-1] == "prepare: partial"
    assert world.mutated_fields() == [PIPELINE_FIELD]
    assert world.status is None


def test_a_pipeline_write_that_is_not_applied_stops_the_status_write(tmp_path):
    world = World()
    world.ignore = {"pipeline_mutation"}
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert "not set: Pipeline Worktree: not applied after write" in lines
    assert "not set: Status Research: Pipeline not set" in lines
    assert world.mutated_fields() == [PIPELINE_FIELD]
    assert world.status is None
    # membership and the read before Status; the Pipeline is not read a third time
    assert world.item_reads == 2


def test_a_pipeline_that_cannot_be_read_back_stops_the_status_write(tmp_path):
    world = World()
    world.items = lambda read: [world.node()] if read == 1 else []
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert "not set: Status Research: Pipeline not set" in lines
    assert "not set: Pipeline Worktree: lookup failed" in lines
    assert world.mutated_fields() == [PIPELINE_FIELD]


def run_with_budget(world, tmp_path, max_calls, *extra):
    """Run ``ip.main`` through the real runner, with a call budget, over the fake gh."""

    def fake_run(argv, **kwargs):
        rc, out, err = world(argv)
        return subprocess.CompletedProcess(argv, rc, out, err)

    argv = ["--repo", REPO, "--issue", str(NUMBER), "--config-dir", str(tmp_path / "c")]
    argv += ["--membership-reads", "1", *extra]
    world.runs += 1
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        runner = ip.make_runner(run=fake_run, max_calls=max_calls)
        code = ip.main(argv, runner=runner, sleep=lambda seconds: None, today=TODAY)
    return code, buffer.getvalue().splitlines()


def test_a_spent_call_budget_does_not_unset_a_verified_pipeline(tmp_path):
    both = ("--status", "research", "--level", "worktree")
    total = World()
    run(total, tmp_path, *both)
    world = World()
    # one call short of a full run: the last call, the read-back of Status, is refused
    code, lines = run_with_budget(world, tmp_path, len(total.calls) - 1, *both)
    assert "prepared: Pipeline Worktree" in lines  # checked by the read before Status
    assert "not set: Status Research: lookup failed" in lines
    assert world.mutated_fields() == [PIPELINE_FIELD, STATUS_FIELD]


def test_the_read_before_status_is_one_page_and_fails_closed(tmp_path):
    world = World()
    world.more_from_read = (
        2  # the membership read is complete; later reads have more pages
    )
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert "not set: Status Research: Pipeline not set" in lines
    assert world.mutated_fields() == [PIPELINE_FIELD]
    # membership 1 + the read before Status 1 (one page) + the read-back 5 (the page cap)
    assert world.item_reads == 7


def test_a_pipeline_already_in_place_does_not_hold_status_back(tmp_path):
    world = World(pipeline="Worktree")
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert "already: Pipeline Worktree" in lines
    assert "prepared: Status Research" in lines
    assert world.mutated_fields() == [STATUS_FIELD]
    assert world.item_reads == 2  # membership and the read-back, no extra read


def test_a_status_that_may_not_move_keeps_its_own_reason(tmp_path):
    world = World(status="Research")
    code, lines = run(world, tmp_path, "--status", "spec", "--level", "worktree")
    assert "prepared: Pipeline Worktree" in lines
    assert "not set: Status Spec: current Status is Research" in lines
    assert world.mutated_fields() == [PIPELINE_FIELD]
    assert world.item_reads == 2  # the Status guard runs before any extra read


def test_a_refused_status_write_leaves_the_pipeline_prepared(tmp_path):
    world = World()
    world.deny = {"status_mutation"}
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert "prepared: Pipeline Worktree" in lines
    assert (
        "not set: Status Research: write denied (GraphQL: INSUFFICIENT_SCOPES)" in lines
    )
    assert world.mutated_fields() == [PIPELINE_FIELD, STATUS_FIELD]


def test_a_status_write_that_is_not_applied_leaves_the_pipeline_prepared(tmp_path):
    world = World()
    world.ignore = {"status_mutation"}
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert "prepared: Pipeline Worktree" in lines
    assert "not set: Status Research: not applied after write" in lines


def test_notes_for_ready_without_a_pipeline_and_for_full_submit(tmp_path):
    world = World()
    code, lines = run(world, tmp_path, "--status", "ready")
    assert "note: Ready with no Pipeline never starts" in lines
    world = World()
    code, lines = run(world, tmp_path, "--level", "full-submit")
    assert (
        "note: Pipeline set to Full Submit: with Approved this is the push go "
        "for this issue" in lines
    )


# --- failures, read-back and the closed issue ------------------------------------------


def test_a_trigger_label_missing_in_the_repository_is_never_created(tmp_path):
    world = World(repo_labels=())
    code, lines = run(world, tmp_path)
    assert f"not set: label {TRIGGER}: label missing in repo" in lines
    assert lines[-1] == "prepare: partial"
    assert not [c for c in world.calls if "create" in c]
    assert world.labels == []


def test_a_full_label_list_is_a_failed_lookup(tmp_path):
    world = World(repo_labels=[f"label-{i}" for i in range(500)])
    code, lines = run(world, tmp_path)
    assert f"not set: label {TRIGGER}: lookup failed" in lines
    assert world.labels == []


def test_a_denied_assignee_write_does_not_stop_the_others(tmp_path):
    world = World()
    world.deny = {"assignee"}
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert "not set: assignee: write denied (HTTP 403: Must have push access)" in lines
    assert f"prepared: label {TRIGGER}" in lines
    assert "prepared: Status Research" in lines
    assert "prepared: Pipeline Worktree" in lines
    assert lines[-1] == "prepare: partial"
    assert not [line for line in lines if line.startswith("fix:")]


def test_a_denied_label_write_does_not_stop_the_others(tmp_path):
    world = World()
    world.deny = {"label"}
    code, lines = run(world, tmp_path, "--status", "research")
    want = f"not set: label {TRIGGER}: write denied (HTTP 403: Resource not accessible)"
    assert want in lines
    assert f"prepared: assignee @{LOGIN}" in lines
    assert "prepared: Status Research" in lines
    assert lines[-1] == "prepare: partial"


def test_a_denied_project_write_names_the_missing_scope(tmp_path):
    world = World()
    world.deny = {"mutation"}
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    denied = "write denied (GraphQL: INSUFFICIENT_SCOPES)"
    assert f"not set: Pipeline Worktree: {denied}" in lines
    assert "not set: Status Research: Pipeline not set" in lines
    assert "fix: gh auth refresh -s project" in lines
    assert f"prepared: assignee @{LOGIN}" in lines
    assert f"prepared: label {TRIGGER}" in lines
    assert lines[-1] == "prepare: partial"
    assert len(world.mutations) == 1  # one try, no retry; Status waits for Pipeline


@pytest.mark.parametrize(
    "item",
    [
        "assignee",
        "label",
        "mutation",
    ],
)
def test_a_write_that_is_not_applied_is_reported_after_the_read_back(tmp_path, item):
    world = World()
    world.ignore = {item}
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    joined = "\n".join(lines)
    assert "not applied after write" in joined
    assert lines[-1] == "prepare: partial"
    if item == "mutation":
        assert "not set: Pipeline Worktree: not applied after write" in lines
        assert "not set: Status Research: Pipeline not set" in lines


def test_a_closed_issue_gets_no_write(tmp_path):
    world = World(state="CLOSED")
    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
    assert code == 0
    assert lines == [
        "not set: assignee: issue is closed",
        f"not set: label {TRIGGER}: issue is closed",
        "not set: Status Research: issue is closed",
        "not set: Pipeline Worktree: issue is closed",
        "prepare: partial",
    ]
    assert world.issue_edits() == []
    assert world.mutations == []
    assert not [c for c in world.calls if c[:3] == ["gh", "api", "graphql"]]


def test_an_unreadable_issue_writes_nothing_and_exits_1(tmp_path):
    def broken(argv):
        return 1, "", "HTTP 404"

    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = ip.main(
            ["--repo", REPO, "--issue", str(NUMBER), "--config-dir", str(tmp_path)],
            runner=broken,
            sleep=lambda seconds: None,
        )
    assert code == 1
    assert buffer.getvalue().splitlines() == ["prepare: failed"]


# --- --assignee, --no-assign and --no-label (issue 1267) ----------------------------------

LEAD = "newlead"


def test_assignee_replaces_the_other_assignee_and_a_second_run_writes_nothing(tmp_path):
    world = World(assignees=["someone"])
    world.permissions[LEAD] = "write"
    code, lines = run(world, tmp_path, "--assignee", LEAD, "--no-label")
    assert code == 0
    assert lines == [f"prepared: assignee @{LEAD}", "prepare: complete"]
    assert world.assignees == [LEAD]
    (edit,) = world.issue_edits()
    assert edit[edit.index("--add-assignee") + 1] == LEAD
    assert edit[edit.index("--remove-assignee") + 1] == "someone"
    assert len(world.permission_reads()) == 1
    assert not [c for c in world.calls if c[:3] == ["gh", "api", "user"]]
    world.calls.clear()
    code, lines = run(world, tmp_path, "--assignee", LEAD, "--no-label")
    assert lines == [f"already: assignee @{LEAD}", "prepare: complete"]
    assert world.issue_edits() == []


def test_assignee_keeps_the_login_already_there_and_removes_the_rest(tmp_path):
    world = World(assignees=[LEAD, "a", "b"])
    world.permissions[LEAD] = "admin"
    code, lines = run(world, tmp_path, "--assignee", LEAD, "--no-label")
    assert lines == [f"prepared: assignee @{LEAD}", "prepare: complete"]
    assert world.assignees == [LEAD]
    assert world.issue_edits()[0][-1] == "a,b"


@pytest.mark.parametrize("permission", [None, "read", "none"])
def test_a_login_without_push_permission_is_refused_before_any_write(
    tmp_path, permission
):
    world = World(assignees=["someone"])
    if permission:
        world.permissions[LEAD] = permission
    code, lines = run(world, tmp_path, "--assignee", LEAD, "--no-label")
    assert code == 0
    assert lines == ["not set: assignee: assignee_refused", "prepare: partial"]
    assert world.issue_edits() == []
    assert world.assignees == ["someone"]
    assert len(world.permission_reads()) == 1


def test_a_refused_assignee_does_not_stop_the_label(tmp_path):
    world = World()
    code, lines = run(world, tmp_path, "--assignee", LEAD)
    assert "not set: assignee: assignee_refused" in lines
    assert f"prepared: label {TRIGGER}" in lines
    assert not [c for c in world.issue_edits() if "--add-assignee" in c]


def test_no_label_makes_no_label_write_and_no_assign_makes_no_assignee_write(tmp_path):
    world = World()
    code, lines = run(world, tmp_path, "--no-label")
    assert lines == [f"prepared: assignee @{LOGIN}", "prepare: complete"]
    assert not [c for c in world.calls if c[:3] == ["gh", "label", "list"]]
    assert not [c for c in world.issue_edits() if "--add-label" in c]
    world = World()
    code, lines = run(world, tmp_path, "--no-assign")
    assert lines == [f"prepared: label {TRIGGER}", "prepare: complete"]
    assert not [c for c in world.issue_edits() if "--add-assignee" in c]
    assert not [c for c in world.calls if c[:3] == ["gh", "api", "user"]]
    world = World()
    code, lines = run(world, tmp_path, "--no-assign", "--no-label")
    assert lines == ["prepare: complete"]
    assert world.issue_edits() == []


def test_without_the_new_flags_the_running_login_is_added_and_others_are_kept(tmp_path):
    world = World(assignees=["someone"])
    code, lines = run(world, tmp_path)
    assert lines == [
        f"prepared: assignee @{LOGIN}",
        f"prepared: label {TRIGGER}",
        "prepare: complete",
    ]
    assert world.assignees == ["someone", LOGIN]
    assert world.permission_reads() == []
    edits = world.issue_edits()
    assert edits[0][-2:] == ["--add-assignee", "@me"]
    assert not [c for c in edits if "--remove-assignee" in c]


@pytest.mark.parametrize(
    "extra",
    [
        ("--assignee", LEAD, "--no-assign"),
        ("--assignee", "-bad"),
        ("--assignee", "a b"),
    ],
)
def test_a_bad_assignee_request_is_a_usage_error_with_no_gh_call(capsys, extra):
    world = World()
    code = ip.main(
        ["--repo", REPO, "--issue", str(NUMBER), *extra],
        runner=world,
        sleep=lambda seconds: None,
    )
    assert code == 2
    assert world.calls == []
    assert capsys.readouterr().out == ""


def test_the_call_cap_is_70_and_the_71st_call_is_refused():
    # 70 covers the measured worst case of 63 calls (every flag, every read paginated)
    assert ip.MAX_CALLS == 70
    seen = []

    def fake_run(argv, **kwargs):
        seen.append(argv)
        return subprocess.CompletedProcess(argv, 0, "ok", "")

    runner = ip.make_runner(run=fake_run)
    results = [runner(["gh", "api", "user"]) for _ in range(71)]
    assert len(seen) == 70
    assert all(rc == 0 for rc, _, _ in results[:70])
    assert results[70] == (1, "", "call budget exhausted")


def test_a_closed_issue_gets_no_write_under_the_new_flags(tmp_path):
    world = World(state="CLOSED", assignees=["someone"])
    world.permissions[LEAD] = "write"
    code, lines = run(world, tmp_path, "--assignee", LEAD)
    assert code == 0
    assert lines == [
        "not set: assignee: issue is closed",
        f"not set: label {TRIGGER}: issue is closed",
        "prepare: partial",
    ]
    assert world.issue_edits() == []
    assert world.permission_reads() == []
    world = World(state="CLOSED")
    code, lines = run(world, tmp_path, "--no-assign", "--no-label")
    assert lines == ["prepare: complete"]
    assert world.issue_edits() == []


# --- --complexity and --priority (issue 1267) ----------------------------------------------

BOTH = ("--no-assign", "--no-label", "--complexity", "medium", "--priority", "high")
CHECK_AGREE = (
    "prepared: priority check: field High | project High | labels none"
    " | body High: agree"
)
CREATE_MODE = ("--no-assign", "--no-label", "--priority", "high")


def test_both_fields_go_in_one_post_and_are_read_back_by_option_name(tmp_path):
    world = World()
    code, lines = run(world, tmp_path, *BOTH)
    assert code == 0
    assert lines == [
        "prepared: field Complexity Medium",
        "prepared: field Priority High",
        "prepared: Project Priority High",
        CHECK_AGREE,
        "prepare: complete",
    ]
    (argv, body) = world.field_posts[0]
    assert len(world.field_posts) == 1
    assert argv[:5] == ["gh", "api", "--method", "POST", FIELD_VALUES_PATH]
    assert argv[5] == "--input"
    assert argv[4].startswith("repos/")
    assert "PUT" not in argv and "-X" not in argv
    assert body == {
        "issue_field_values": [
            {"field_id": 101, "value": "Medium"},
            {"field_id": 102, "value": "High"},
        ]
    }
    assert world.field_values == {101: "Medium", 102: "High"}
    # org read, issue read, one POST, one read back; nothing else for the fields
    assert len(world.field_calls()) == 4
    assert [c for c in world.calls if c[4:5] == ["orgs/IronbellyOrg/issue-fields"]]


def test_a_second_run_finds_the_values_in_place_and_posts_nothing(tmp_path):
    world = World()
    run(world, tmp_path, *BOTH)
    world.calls.clear()
    world.field_posts.clear()
    code, lines = run(world, tmp_path, *BOTH)
    assert lines == [
        "already: field Complexity Medium",
        "already: field Priority High",
        "already: Project Priority High",
        CHECK_AGREE,
        "prepare: complete",
    ]
    assert world.field_posts == []


def test_only_the_value_that_differs_is_posted(tmp_path):
    world = World()
    world.field_values = {101: "Medium"}
    code, lines = run(world, tmp_path, *BOTH)
    assert lines[:2] == [
        "already: field Complexity Medium",
        "prepared: field Priority High",
    ]
    assert world.field_posts[0][1] == {
        "issue_field_values": [{"field_id": 102, "value": "High"}]
    }


def test_a_field_the_organization_lacks_is_reported_and_the_other_is_still_set(
    tmp_path,
):
    world = World()
    world.org_fields = [f for f in world.org_fields if f["name"] != "Priority"]
    code, lines = run(world, tmp_path, *BOTH)
    assert lines == [
        "prepared: field Complexity Medium",
        "not set: field Priority High: field not found in org",
        "prepared: Project Priority High",
        "not set: priority check: field unset | project High | labels none"
        " | body High: mismatch (field)",
        "prepare: partial",
    ]
    assert world.field_posts[0][1]["issue_field_values"] == [
        {"field_id": 101, "value": "Medium"}
    ]


def test_a_missing_option_is_reported_and_nothing_is_posted(tmp_path):
    world = World()
    world.org_fields = [org_field(101, "Complexity", ["Simple", "Complex"])]
    code, lines = run(
        world, tmp_path, "--no-assign", "--no-label", "--complexity", "medium"
    )
    assert lines == [
        "not set: field Complexity Medium: option not found",
        "prepare: partial",
    ]
    assert world.field_posts == []


def test_a_failed_organization_lookup_writes_nothing(tmp_path):
    world = World()
    world.org_lookup_ok = False
    code, lines = run(world, tmp_path, *BOTH)
    assert "not set: field Complexity Medium: lookup failed" in lines
    assert "not set: field Priority High: lookup failed" in lines
    assert world.field_posts == []


def test_a_refused_write_is_reported_and_does_not_stop_the_other_items(tmp_path):
    world = World()
    world.deny = {"field_write"}
    code, lines = run(world, tmp_path, "--complexity", "simple", "--status", "research")
    denied = "write denied (HTTP 403: Resource not accessible)"
    assert f"not set: field Complexity Simple: {denied}" in lines
    assert f"prepared: assignee @{LOGIN}" in lines
    assert "prepared: Status Research" in lines
    assert lines[-1] == "prepare: partial"
    assert len(world.field_posts) == 1  # one try, no retry
    assert world.field_values == {}


def test_a_write_that_reads_back_different_is_not_applied(tmp_path):
    world = World()
    world.ignore = {"field_write"}
    code, lines = run(world, tmp_path, *BOTH)
    assert "not set: field Complexity Medium: not applied after write" in lines
    assert "not set: field Priority High: not applied after write" in lines
    assert lines[-1] == "prepare: partial"
    assert len(world.field_posts) == 1


def test_the_read_back_compares_the_option_name_not_the_numeric_value(tmp_path):
    world = World()
    world.field_values = {
        101: "Simple"
    }  # the row's numeric value is 1011, not "Simple"
    code, lines = run(
        world, tmp_path, "--no-assign", "--no-label", "--complexity", "simple"
    )
    assert lines == ["already: field Complexity Simple", "prepare: complete"]
    assert world.field_posts == []


def test_a_closed_issue_gets_no_field_read_or_write(tmp_path):
    world = World(state="CLOSED")
    code, lines = run(world, tmp_path, *BOTH)
    assert lines == [
        "not set: field Complexity Medium: issue is closed",
        "not set: field Priority High: issue is closed",
        "not set: Project Priority High: issue is closed",
        "prepare: partial",
    ]
    assert world.field_calls() == []
    assert not [c for c in world.calls if c[4:5] == ["orgs/IronbellyOrg/issue-fields"]]


@pytest.mark.parametrize(
    "extra",
    [("--complexity", "huge"), ("--complexity", "Simple"), ("--priority", "critical")],
)
def test_a_bad_field_word_is_a_usage_error_with_no_gh_call(capsys, extra):
    world = World()
    code = ip.main(
        ["--repo", REPO, "--issue", str(NUMBER), *extra],
        runner=world,
        sleep=lambda seconds: None,
    )
    assert code == 2
    assert world.calls == []
    assert capsys.readouterr().out == ""


def test_a_run_with_every_item_stays_inside_the_call_budget(tmp_path):
    world = World()
    world.permissions[LEAD] = "write"
    every = ("--assignee", LEAD, "--status", "research", "--level", "worktree")
    every += ("--iteration", "current")
    code, lines = run_with_budget(world, tmp_path, ip.MAX_CALLS, *every, *BOTH[2:])
    assert lines[-1] == "prepare: complete"
    assert len(world.calls) <= ip.MAX_CALLS
    assert "prepared: field Priority High" in lines
    assert "prepared: Project Priority High" in lines
    assert CHECK_AGREE in lines
    assert "prepared: Iteration current (Sprint 2)" in lines


def test_a_five_page_project_read_still_writes_status_inside_the_call_budget(tmp_path):
    # A run that finished on the parent (24 calls) must still write Status now that the
    # Priority path reads the Project too: with the old limit of 30 Status stayed at Backlog.
    every = (
        "--no-assign",
        "--no-label",
        "--complexity",
        "medium",
        "--priority",
        "high",
    )
    every += ("--iteration", "current", "--status", "research", "--level", "worktree")

    def paged_world():
        world = World(pipeline="Worktree")
        world.pages_per_read = 5
        return world

    world = paged_world()
    code, lines = run_with_budget(world, tmp_path, ip.MAX_CALLS, *every)
    assert "prepared: Status Research" in lines
    assert not any("call budget exhausted" in line for line in lines)
    assert len(world.calls) <= ip.MAX_CALLS
    assert STATUS_FIELD in world.mutated_fields()
    old = paged_world()  # the same run under the old limit loses Status
    code, lines = run_with_budget(old, tmp_path, 30, *every)
    assert "prepared: Status Research" not in lines


# --- the Project Priority field and the priority check (issue 1301) ------------------------


def priority_mutations(world):
    return [v for _, v in world.mutations if v["fieldId"] == PRIORITY_FIELD]


def test_project_priority_is_written_once_with_the_one_project_writer(tmp_path):
    world = World()
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert code == 0
    assert lines == [
        "prepared: field Priority High",
        "prepared: Project Priority High",
        CHECK_AGREE,
        "prepare: complete",
    ]
    ((query, variables),) = world.mutations
    assert query == complete.MOVE_MUTATION
    assert variables == {
        "projectId": PROJECT,
        "itemId": ITEM,
        "fieldId": PRIORITY_FIELD,
        "optionId": "PR_High",
    }
    assert world.project_priority == "High"


def test_a_second_run_finds_the_project_priority_in_place_and_writes_nothing(tmp_path):
    world = World()
    run(world, tmp_path, *CREATE_MODE)
    before = len(world.mutations)
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert lines == [
        "already: field Priority High",
        "already: Project Priority High",
        CHECK_AGREE,
        "prepare: complete",
    ]
    assert len(world.mutations) == before


def test_the_create_mode_call_writes_no_assignee_label_status_pipeline_or_iteration(
    tmp_path,
):
    world = World()
    run(world, tmp_path, *CREATE_MODE)
    assert world.issue_edits() == []
    assert world.permission_reads() == []
    assert world.mutated_fields() == [PRIORITY_FIELD]
    assert [c for c in world.calls if c[:3] == ["gh", "label", "list"]] == []


def test_an_issue_not_on_the_project_is_not_set_after_every_membership_read(tmp_path):
    world = World(items=lambda read: [])
    code, lines = run(world, tmp_path, *CREATE_MODE, reads=3)
    assert "not set: Project Priority High: issue is not in the Project" in lines
    assert world.item_reads == 3
    assert priority_mutations(world) == []
    assert (
        "prepared: priority check: field High | project n/a | labels none"
        " | body High: agree"
    ) in lines
    assert lines[-1] == "prepare: partial"


def test_no_project_is_not_set_with_its_code(tmp_path):
    world = World(projects=())
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert "not set: Project Priority High: project not resolved (no_project)" in lines
    assert world.mutations == []


def test_a_missing_project_field_or_option_is_reported_and_nothing_is_created(tmp_path):
    world = World()
    world.priority_project_field = False
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert "not set: Project Priority High: field not found" in lines
    assert world.mutations == []
    world = World()
    world.priority_project_options = ["Urgent", "Low"]
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert "not set: Project Priority High: option not found" in lines
    assert world.mutations == []


def test_an_existing_project_value_is_kept_in_the_check_when_the_option_is_missing(
    tmp_path,
):
    world = World()
    world.priority_project_options = ["Urgent", "Low"]
    world.project_priority = "Low"
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert (
        "not set: priority check: field High | project Low | labels none"
        " | body High: mismatch (project)"
    ) in lines
    assert lines[-1] == "prepare: partial"


def test_an_existing_field_value_is_kept_in_the_check_when_the_option_is_missing(
    tmp_path,
):
    world = World()
    world.org_fields = [
        org_field(101, "Complexity", ["Simple", "Medium", "Complex"]),
        org_field(102, "Priority", ["Urgent", "Low"]),
    ]
    world.field_values[102] = "Low"
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert "not set: field Priority High: option not found" in lines
    assert (
        "not set: priority check: field Low | project High | labels none"
        " | body High: mismatch (field)"
    ) in lines
    assert world.field_posts == []


def test_a_failed_project_read_is_unchecked_and_never_agrees(tmp_path):
    world = ReadFails("projectItems")
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert "not set: Project Priority High: lookup failed" in lines
    assert (
        "not set: priority check: field High | project unread | labels none"
        " | body High: unchecked (project not checked)"
    ) in lines
    assert not any("agree" in line for line in lines)
    assert lines[-1] == "prepare: partial"


UNCHECKED = (
    "not set: priority check: field High | project unread | labels none"
    " | body High: unchecked (project not checked)"
)


def test_an_ambiguous_project_is_unchecked_and_never_agrees(tmp_path):
    world = World(projects=(PROJECT, "PVT_kwDOother001"))
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert (
        "not set: Project Priority High: project not resolved (project_ambiguous)"
        in lines
    )
    assert UNCHECKED in lines
    assert not any("agree" in line for line in lines)
    assert world.mutations == []


def test_a_project_other_than_the_watchers_is_unchecked_and_never_agrees(tmp_path):
    world = World()
    config = write_config(
        tmp_path, watcher={"repo": REPO, "project_id": "PVT_kwDOelsewhere"}
    )
    code, lines = run(world, tmp_path, *CREATE_MODE, config=config)
    assert (
        "not set: Project Priority High: project not resolved (project_mismatch)"
        in lines
    )
    assert UNCHECKED in lines
    assert not any("agree" in line for line in lines)
    assert world.mutations == []


def test_two_live_items_are_unchecked_and_never_agree(tmp_path):
    world = World()
    world.items = lambda read: [world.node(item="PVTI_a"), world.node(item="PVTI_b")]
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert "not set: Project Priority High: more than one live item" in lines
    assert UNCHECKED in lines
    assert not any("agree" in line for line in lines)
    assert priority_mutations(world) == []


def test_an_unread_project_and_a_label_mismatch_are_both_named(tmp_path):
    world = ReadFails("projectItems", labels=["priority: low"])
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert (
        "not set: priority check: field High | project unread | labels low"
        " | body High: mismatch (labels); unchecked (project not checked)"
    ) in lines


def test_a_denied_project_write_and_an_ignored_one_are_reported(tmp_path):
    world = World()
    world.deny = {"priority_project_mutation"}
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert (
        "not set: Project Priority High: write denied (GraphQL: INSUFFICIENT_SCOPES)"
        in lines
    )
    assert world.project_priority is None
    assert (
        "not set: priority check: field High | project unset | labels none"
        " | body High: mismatch (project)"
    ) in lines
    world = World()
    world.ignore = {"priority_project_mutation"}
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert "not set: Project Priority High: not applied after write" in lines
    assert (
        "not set: priority check: field High | project unset | labels none"
        " | body High: mismatch (project)"
    ) in lines
    assert lines[-1] == "prepare: partial"


def test_a_priority_label_that_differs_is_a_mismatch_and_is_never_written(tmp_path):
    world = World(labels=["priority: low"])
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert (
        "not set: priority check: field High | project High | labels low"
        " | body High: mismatch (labels)"
    ) in lines
    assert lines[-1] == "prepare: partial"
    assert world.labels == ["priority: low"]
    assert world.issue_edits() == []


def test_a_priority_label_that_agrees_is_part_of_an_agreeing_check(tmp_path):
    world = World(labels=["Priority/High", "bug"])
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert (
        "prepared: priority check: field High | project High | labels high"
        " | body High: agree"
    ) in lines
    assert lines[-1] == "prepare: complete"


def test_an_ignored_field_write_is_a_field_mismatch_and_the_run_is_partial(tmp_path):
    world = World()
    world.ignore = {"field_write"}
    code, lines = run(world, tmp_path, *CREATE_MODE)
    assert "not set: field Priority High: not applied after write" in lines
    assert (
        "not set: priority check: field unset | project High | labels none"
        " | body High: mismatch (field)"
    ) in lines
    assert lines[-1] == "prepare: partial"


def test_an_unwritable_out_is_a_note_and_prepare_stays_last(tmp_path):
    """The GitHub writes are made by then, so no traceback and no exit 1."""
    (tmp_path / "file").write_text("x")
    out = tmp_path / "file" / "prepare.json"
    code, lines = run(World(), tmp_path, "--status", "research", "--out", str(out))
    assert code == 0
    (note,) = [line for line in lines if line.startswith("note: --out")]
    assert note.startswith("note: --out was not written (") and str(out) in note
    assert lines[-1] == "prepare: complete"


def test_the_json_out_carries_the_priority_rows(tmp_path):
    world = World()
    out = tmp_path / "priority.json"
    run(world, tmp_path, *CREATE_MODE, "--out", str(out))
    items = {row["item"]: row for row in json.loads(out.read_text())["items"]}
    assert items["Project Priority"]["state"] == "prepared"
    assert items["Priority check"]["state"] == "prepared"
    assert items["Priority check"]["detail"].endswith("body High: agree")


def test_a_run_without_priority_prints_no_project_priority_or_check_line(tmp_path):
    world = World()
    code, lines = run(
        world, tmp_path, "--no-assign", "--no-label", "--complexity", "medium"
    )
    assert lines == ["prepared: field Complexity Medium", "prepare: complete"]
    assert not [line for line in lines if "Project Priority" in line or "check" in line]
    assert priority_mutations(world) == []


# --- --iteration current (issue 1267) ----------------------------------------------------

ITER = ("--no-assign", "--no-label", "--iteration", "current")
NOTE = "note: watcher config: not found"  # printed whenever the Project is resolved


def test_today_in_the_second_of_two_iterations_picks_it_writes_and_reads_it_back(
    tmp_path,
):
    world = World()
    world.iteration_id = "it_one"  # carried over from the earlier iteration
    code, lines = run(world, tmp_path, *ITER)
    assert code == 0
    assert lines == [
        "prepared: Iteration current (Sprint 2)",
        NOTE,
        "prepare: complete",
    ]
    ((query, variables),) = world.mutations
    assert query == ip.ITERATION_MUTATION
    assert variables == {
        "projectId": PROJECT,
        "itemId": ITEM,
        "fieldId": ITERATION_FIELD,
        "iterationId": "it_two",
    }
    assert world.iteration_id == "it_two"
    assert world.item_reads == 2  # the read before the write, then the read-back
    assert not [c for c in world.calls if c[:3] == ["gh", "api", "--method"]]
    code, lines = run(world, tmp_path, *ITER)
    assert lines == ["already: Iteration current (Sprint 2)", NOTE, "prepare: complete"]
    assert len(world.mutations) == 1


@pytest.mark.parametrize(
    ("today", "expected"),
    [
        (date(2026, 12, 1), "it_one"),  # the first day is inside
        (date(2026, 12, 14), "it_one"),  # start + 14 days is outside: the 14th is last
        (date(2026, 12, 15), "it_two"),
        (date(2026, 12, 28), "it_two"),
    ],
)
def test_an_iteration_covers_its_first_day_and_not_the_day_its_length_ends(
    tmp_path, today, expected
):
    world = World()
    code, lines = run(world, tmp_path, *ITER, today=today)
    assert lines[-1] == "prepare: complete"
    assert world.iteration_id == expected


@pytest.mark.parametrize(
    ("today", "iterations", "reason"),
    [
        (date(2026, 11, 30), TWO_ITERATIONS, "no iteration covers today"),
        (date(2026, 12, 29), TWO_ITERATIONS, "no iteration covers today"),
        (date(2026, 12, 16), [], "no iteration covers today"),
        (
            date(2026, 12, 16),
            [*TWO_ITERATIONS, {**TWO_ITERATIONS[0], "id": "it_x", "duration": 30}],
            "more than one iteration covers today",
        ),
    ],
)
def test_no_single_iteration_covering_today_prints_the_reason_and_writes_nothing(
    tmp_path, today, iterations, reason
):
    world = World()
    world.iterations = iterations
    code, lines = run(world, tmp_path, *ITER, today=today)
    expected = [f"not set: Iteration current: {reason}", NOTE, "prepare: partial"]
    assert lines == expected
    assert world.mutations == []
    assert world.iteration_id is None


def test_the_iteration_is_set_on_an_approved_issue_while_status_is_refused(tmp_path):
    world = World(approved=True)
    code, lines = run(world, tmp_path, *ITER, "--status", "research")
    assert lines == [
        "not set: Status Research: issue is already approved",
        "prepared: Iteration current (Sprint 2)",
        NOTE,
        "prepare: partial",
    ]
    assert world.mutated_fields() == [ITERATION_FIELD]


@pytest.mark.parametrize(
    ("setup", "reason"),
    [
        (lambda w: setattr(w, "iteration_field", False), "field or option not found"),
        (lambda w: setattr(w, "items", lambda read: []), "issue is not in the Project"),
        (
            lambda w: setattr(w, "deny", {"iteration_mutation"}),
            "write denied (GraphQL: INSUFFICIENT_SCOPES)",
        ),
        (
            lambda w: setattr(w, "ignore", {"iteration_mutation"}),
            "not applied after write",
        ),
    ],
    ids=["no-iteration-field", "not-in-project", "write-denied", "not-applied"],
)
def test_an_iteration_that_cannot_be_set_is_reported_with_the_helpers_reasons(
    tmp_path, setup, reason
):
    world = World()
    setup(world)
    code, lines = run(world, tmp_path, *ITER)
    assert lines[0] == f"not set: Iteration current: {reason}"
    assert lines[-1] == "prepare: partial"
    assert len(world.mutations) <= 1  # one try, no retry


def test_a_closed_issue_gets_no_iteration_write_and_a_bad_word_is_a_usage_error(
    tmp_path, capsys
):
    world = World(state="CLOSED")
    code, lines = run(world, tmp_path, *ITER)
    assert lines == ["not set: Iteration current: issue is closed", "prepare: partial"]
    assert world.mutations == []
    assert not [c for c in world.calls if c[:3] == ["gh", "api", "graphql"]]
    world = World()
    argv = ["--repo", REPO, "--issue", str(NUMBER), "--iteration", "next"]
    assert ip.main(argv, runner=world, sleep=lambda seconds: None) == 2
    assert world.calls == []


# --- output hygiene --------------------------------------------------------------------


def test_no_issue_text_reaches_stdout_or_the_out_file(tmp_path):
    world = World()
    world.canary = CANARY
    out = tmp_path / "prepare.json"
    code, lines = run(world, tmp_path, "--status", "research", "--out", str(out))
    assert world.canary_served  # the fake did hand the text over
    assert CANARY not in "\n".join(lines)
    assert CANARY not in out.read_text()


# --- drift guards: the helper's copies still equal the watcher's ------------------------


def test_the_mutation_text_equals_the_one_project_writer():
    assert ip.MOVE_MUTATION == complete.MOVE_MUTATION


def test_the_items_query_reads_status_and_pipeline_as_the_watcher_does():
    for name in ("Status", "Pipeline"):
        phrase = f'fieldValueByName(name: "{name}")'
        assert phrase in github.PROJECT_ITEMS_QUERY
        assert phrase in ip.ITEMS_QUERY


def test_the_items_query_reads_the_project_priority_field_and_value():
    for text in ('fieldValueByName(name: "Priority")', 'field(name: "Priority")'):
        assert text in ip.ITEMS_QUERY


def test_the_iteration_mutation_is_the_project_writer_with_an_iteration_id():
    swapped = complete.MOVE_MUTATION.replace(
        "$optionId: String!", "$iterationId: String!"
    ).replace("singleSelectOptionId: $optionId", "iterationId: $iterationId")
    assert ip.ITERATION_MUTATION == swapped
    # the helper's query holds more than the watcher's: the Iteration reads are its own
    for text in ('field(name: "Iteration")', 'fieldValueByName(name: "Iteration")'):
        assert text in ip.ITEMS_QUERY


def test_the_approval_projection_uses_the_watchers_field_and_option():
    name = json.dumps(predicates.APPROVAL_FIELD_NAME)
    value = json.dumps(predicates.APPROVAL_FIELD_VALUE)
    match = f".issue_field_name == {name} and .single_select_option.name == {value}"
    assert ip.APPROVAL_FIELD_NAME == predicates.APPROVAL_FIELD_NAME
    assert ip.APPROVAL_FIELD_VALUE == predicates.APPROVAL_FIELD_VALUE
    assert match in ip.APPROVAL_JQ
    assert match in github.REREAD_JQ


def test_the_level_words_name_exactly_the_pipeline_options_the_watcher_reads():
    watcher = {name for name in launch.PIPELINE_ARGS if name is not None}
    assert set(ip.LEVEL_WORDS.values()) == watcher


def test_the_status_words_are_the_acting_set_minus_implement_plus_backlog():
    acting = (set(launch.STAGE_OF_STATUS) - {"Implement"}) | {launch.READY_STATUS}
    assert set(ip.STATUS_WORDS.values()) == acting | {"Backlog"}


# --- the watcher's closed prompt cannot carry the new flags ------------------------------


def accepted_claim_prompts():
    statuses = [*launch.STAGE_OF_STATUS, launch.READY_STATUS]
    prompts = []
    for status in statuses:
        for (
            pipeline
        ) in launch.PIPELINE_ARGS:  # None, "None", Worktree, Full, Full Submit
            try:
                prompts.append(launch.build_claim_prompt(9, status, pipeline))
            except ValueError:
                continue  # a Ready claim with no Pipeline is never built
    return prompts


def test_every_watcher_prompt_stops_matching_once_the_flags_are_appended():
    prompts = accepted_claim_prompts()
    assert len(prompts) >= 20  # every Status with every level, minus Ready with none
    for prompt in prompts:
        assert launch.prompt_allowed(prompt)
        assert not launch.prompt_allowed(prompt + " --prepare")
        tail = " --prepare --prepare-status research --prepare-level full"
        assert not launch.prompt_allowed(prompt + tail)


def test_a_prepare_flag_on_a_stage_prompt_is_not_allowed():
    prompt = "/sc:issue --claim 9 --pipeline none --stage research --prepare"
    assert not launch.prompt_allowed(prompt)


@pytest.mark.parametrize("watcher_repo", [REPO.upper(), REPO.lower()])
def test_a_watcher_config_in_another_letter_case_still_applies(tmp_path, watcher_repo):
    world = World()
    config = write_config(
        tmp_path, watcher={"repo": watcher_repo, "project_id": "PVT_kwDOelsewhere"}
    )
    _, lines = run(world, tmp_path, "--status", "research", config=config)
    reason = "project not resolved (project_mismatch)"
    assert f"not set: Status Research: {reason}" in lines
    assert world.mutations == []


def test_a_defaults_entry_in_another_letter_case_is_used(tmp_path):
    world = World(projects=("PVT_kwDOother001", PROJECT))
    config = write_config(tmp_path, defaults={"projects": {REPO.upper(): PROJECT}})
    _, lines = run(world, tmp_path, "--status", "research", config=config)
    assert "prepared: Status Research" in lines


@pytest.mark.parametrize("repo", [None, 7, ["x"]])
def test_a_watcher_config_whose_repo_is_not_text_is_ignored(tmp_path, repo):
    world = World()
    config = write_config(tmp_path, watcher={"repo": repo, "project_id": PROJECT})
    code, lines = run(world, tmp_path, "--status", "research", config=config)
    assert "note: watcher config: not found" in lines


@pytest.mark.parametrize("broken", ["fields", "values", "read-back"])
def test_a_failed_field_read_is_never_reported_as_unset(tmp_path, broken):
    world = World()
    if broken == "fields":
        world.org_lookup_ok = False
    else:
        world.values_reads_ok = 0 if broken == "values" else 1
    _, lines = run(world, tmp_path, *BOTH)
    if broken != "read-back":
        assert "not set: field Priority High: lookup failed" in lines
        assert world.field_posts == []
    check = next(line for line in lines if "priority check:" in line)
    assert "field unread" in check
    assert check.endswith("unchecked (field not checked)")
    assert "field unset" not in check and "mismatch (field)" not in check
