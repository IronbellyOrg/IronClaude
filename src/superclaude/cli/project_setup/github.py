"""GitHub, Orca and watcher commands: one ``read()`` and one ``write()``, both list-checked.

``check.py`` reads a checkout's origin with ``git`` through the runner, outside these lists.
``write()`` is the only function that changes anything on GitHub and only ``apply.py`` calls it.
There is no delete command. Reply shapes are read defensively: anything unexpected is unreadable.

[UNVERIFIED] The reply shapes were not checked against a live GitHub account; tests use
simulated replies.
"""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from urllib.parse import quote

from superclaude.cli.engine import allowlist
from superclaude.cli.issue_watch.dispatch import LOOP_CAP_S
from superclaude.cli.issue_watch.runner import CommandResult, Runner

TIMEOUT_S = 30.0
READ_TRIES = 2
PAGE = 100


class Unreadable(Exception):
    """A read failed, timed out, did not parse or filled a whole page."""


_OWNER_OF = "owner { __typename ... on Organization { login } ... on User { login } }"
LINKED_QUERY = (
    "query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) { "
    "projectsV2(first: 100) { nodes { id number title closed "
    + _OWNER_OF
    + " } pageInfo { hasNextPage } } } }"
)
OWNED_QUERY = (
    "query($owner: String!, $search: String!) { organization(login: $owner) { "
    "projectsV2(first: 100, query: $search) { nodes { id number title closed } "
    "pageInfo { hasNextPage } } } }"
)
NUMBER_QUERY = (
    "query($owner: String!, $number: Int!) { organization(login: $owner) { "
    "projectV2(number: $number) { id number title closed "
    + _OWNER_OF
    + " items { totalCount } } } }"
)
_PROJECT_OF = (
    "query($owner: String!, $number: Int!) { repositoryOwner(login: $owner) { "
    "... on ProjectV2Owner { projectV2(number: $number) { "
)
DETAIL_QUERY = (
    _PROJECT_OF + "items { totalCount } "
    "fields(first: 100) { nodes { ... on ProjectV2FieldCommon { id name dataType } "
    "... on ProjectV2SingleSelectField { options { id name color description } } } "
    "pageInfo { hasNextPage } } } } } }"
)
# Read apart from the fields, so that a refused automation read costs only P-6 and P-7.
FLOWS_QUERY = (
    _PROJECT_OF
    + "workflows(first: 50) { nodes { name enabled } pageInfo { hasNextPage } } } } } }"
)

_REPO = r"[A-Za-z0-9_.][A-Za-z0-9_.-]*/[A-Za-z0-9_.-]+"
_OWNER = r"[A-Za-z0-9][A-Za-z0-9-]{0,38}"
_PLACEHOLDERS = {
    "<repo>": _REPO,
    "<owner=>": "owner=" + _OWNER,
    "<name=>": r"name=[A-Za-z0-9_.-]+",
    "<search=>": r"search=[^\x00]{1,200}",
    "<number=>": r"number=[0-9]{1,9}",
    "<fields-path>": rf"orgs/{_OWNER}/issue-fields",
    "<types-path>": rf"orgs/{_OWNER}/issue-types",
    "<org-path>": rf"orgs/{_OWNER}",
    "<people-path>": rf"repos/{_REPO}/collaborators\?permission=maintain&per_page=100",
    "<contents-path>": rf"repos/{_REPO}/contents/[A-Za-z0-9_./-]*(\?ref=[A-Za-z0-9_./%-]+)?",
    "<superclaude>": r"(.*/)?superclaude",
}
_API = ("gh", "api", "--method", "GET")
_GQL = ("gh", "api", "graphql", "-f")
READS = allowlist.Policy(
    (
        ("gh", "repo", "view", "<repo>", "--json", "id,owner,defaultBranchRef,isPrivate,viewerPermission"),
        ("gh", "label", "list", "--repo", "<repo>", "--json", "name", "--limit", "500"),
        (*_API, "<fields-path>"),
        (*_API, "<types-path>"),
        (*_API, "<org-path>"),
        (*_API, "<people-path>"),
        (*_API, "<contents-path>"),
        (*_GQL, f"query={LINKED_QUERY}", "-f", "<owner=>", "-f", "<name=>"),
        (*_GQL, f"query={OWNED_QUERY}", "-f", "<owner=>", "-f", "<search=>"),
        (*_GQL, f"query={NUMBER_QUERY}", "-f", "<owner=>", "-F", "<number=>"),
        (*_GQL, f"query={DETAIL_QUERY}", "-f", "<owner=>", "-F", "<number=>"),
        (*_GQL, f"query={FLOWS_QUERY}", "-f", "<owner=>", "-F", "<number=>"),
        ("gh", "auth", "status"),
        ("orca", "repo", "list", "--json"),
        ("orca", "worktree", "list", "--limit", "500", "--json"),
        ("<superclaude>", "issue-watch", "run-all", "--dry-run"),
    ),
    _PLACEHOLDERS,
)  # fmt: skip

WRITE_LABEL = allowlist.Policy(
    (("gh", "label", "create", "<label>", "--repo", "<repo>", "--color", "<color>",
      "--description", "<text>"),),
    {"<label>": r"[^-\x00][^\x00]{0,49}", "<repo>": _REPO, "<color>": r"[0-9A-Fa-f]{6}",
     "<text>": r"[^\x00]{0,100}"},
)  # fmt: skip
WRITE_GRAPHQL = allowlist.Policy(
    (("gh", "api", "graphql", "--input", "<file>"),), {"<file>": r"/.+\.json"}
)

CREATE_PROJECT = (
    "mutation CreateProject($ownerId: ID!, $title: String!) { "
    "createProjectV2(input: {ownerId: $ownerId, title: $title}) "
    "{ projectV2 { id number } } }"
)
CREATE_FIELD = (
    "mutation CreateField($projectId: ID!, $name: String!, "
    "$options: [ProjectV2SingleSelectFieldOptionInput!]) { "
    "createProjectV2Field(input: {projectId: $projectId, dataType: SINGLE_SELECT, "
    "name: $name, singleSelectOptions: $options}) { clientMutationId } }"
)
UPDATE_OPTIONS = (
    "mutation UpdateOptions($fieldId: ID!, "
    "$options: [ProjectV2SingleSelectFieldOptionInput!]) { "
    "updateProjectV2Field(input: {fieldId: $fieldId, singleSelectOptions: $options}) "
    "{ clientMutationId } }"
)
LINK_PROJECT = (
    "mutation LinkProject($projectId: ID!, $repositoryId: ID!) { "
    "linkProjectV2ToRepository(input: {projectId: $projectId, repositoryId: $repositoryId}) "
    "{ clientMutationId } }"
)
MUTATIONS = (CREATE_PROJECT, CREATE_FIELD, UPDATE_OPTIONS, LINK_PROJECT)


def _ok(result: CommandResult) -> bool:
    return not (
        result.timed_out or result.spawn_error is not None or result.returncode != 0
    )


def read(runner: Runner, argv: list[str]) -> CommandResult:
    """Run one listed read; a changing or unknown command starts no process.

    The watcher dry run sweeps every repository, so it gets the sweep's cap and no retry.
    """
    allowlist.check(READS, argv)
    dry_run = argv[1:] == ["issue-watch", "run-all", "--dry-run"]
    limit, tries = (LOOP_CAP_S + 30, 1) if dry_run else (TIMEOUT_S, READ_TRIES)
    for _ in range(tries):
        result = runner.run(argv, limit)
        if _ok(result) or "HTTP 404" in result.stderr:
            break
    return result


def read_text(runner: Runner, argv: list[str]) -> str:
    result = read(runner, argv)
    if not _ok(result):
        raise Unreadable(argv[1] if len(argv) > 1 else argv[0])
    return result.stdout


def read_json(runner: Runner, argv: list[str]) -> object:
    try:
        return json.loads(read_text(runner, argv))
    except ValueError as exc:
        raise Unreadable("reply did not parse") from exc


def write(runner: Runner, argv: list[str]) -> dict | None:
    """Run one listed change, never retried: the reply's data on a clean exit, else None."""
    policy = WRITE_LABEL if argv[1:3] == ["label", "create"] else WRITE_GRAPHQL
    allowlist.check(policy, argv)
    result = runner.run(argv, TIMEOUT_S)
    if not _ok(result):
        return None
    if policy is WRITE_LABEL:
        return {}
    try:
        reply = json.loads(result.stdout or "{}")
    except ValueError:
        return None
    if not isinstance(reply, dict) or reply.get("errors"):
        return None
    return reply.get("data") or {}


def write_graphql(
    runner: Runner, query: str, variables: dict[str, object]
) -> dict | None:
    """One mutation; the body goes through a private temporary file (the runner has no stdin)."""
    if query not in MUTATIONS:
        raise ValueError("unknown mutation")
    fd, name = tempfile.mkstemp(suffix=".json", prefix="project-setup-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump({"query": query, "variables": variables}, handle)
        return write(runner, ["gh", "api", "graphql", "--input", name])
    finally:
        Path(name).unlink(missing_ok=True)


def label_create_argv(repo: str, label: str, color: str, text: str) -> list[str]:
    return ["gh", "label", "create", label, "--repo", repo, "--color", color,
            "--description", text]  # fmt: skip


# --- reads with their parsers -------------------------------------------------------------


def _graphql(runner: Runner, query: str, *pairs: str) -> dict:
    argv = ["gh", "api", "graphql", "-f", f"query={query}"]
    for flag, pair in zip(pairs[::2], pairs[1::2]):
        argv += [flag, pair]
    reply = read_json(runner, argv)
    if (
        not isinstance(reply, dict)
        or reply.get("errors")
        or not isinstance(reply.get("data"), dict)
    ):
        raise Unreadable("graphql reply")
    return reply["data"]


def _page(connection: object) -> list[dict]:
    if not isinstance(connection, dict):
        raise Unreadable("missing list")
    nodes = connection.get("nodes")
    if not isinstance(nodes, list) or not all(isinstance(n, dict) for n in nodes):
        raise Unreadable("malformed list")
    if (connection.get("pageInfo") or {}).get("hasNextPage"):
        raise Unreadable("list is longer than one page")
    return nodes


def named(rows: list, key: str = "name") -> list[dict]:
    """The rows, if each (and each of its options) carries the text it is matched on."""
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get(key), str):
            raise Unreadable(f"entry without a {key}")
        if isinstance(row.get("options"), list):
            named(row["options"])
    return rows


def repo_info(runner: Runner, repo: str) -> dict:
    data = read_json(
        runner,
        ["gh", "repo", "view", repo, "--json",
         "id,owner,defaultBranchRef,isPrivate,viewerPermission"],
    )  # fmt: skip
    if not (
        isinstance(data, dict)
        and isinstance(data.get("id"), str)
        and isinstance(data.get("owner"), dict)
        and isinstance(data["owner"].get("id"), str)
    ):
        raise Unreadable("repository")
    return data


def linked_projects(runner: Runner, repo: str) -> list[dict]:
    owner, name = repo.split("/")
    data = _graphql(runner, LINKED_QUERY, "-f", f"owner={owner}", "-f", f"name={name}")
    nodes = _page((data.get("repository") or {}).get("projectsV2"))
    for node in nodes:
        if not isinstance(node.get("id"), str) or not isinstance(
            node.get("number"), int
        ):
            raise Unreadable("project")
    return nodes


def projects_titled(runner: Runner, owner: str, title: str) -> list[dict]:
    data = _graphql(
        runner, OWNED_QUERY, "-f", f"owner={owner}", "-f", f"search={title}"
    )
    nodes = _page((data.get("organization") or {}).get("projectsV2"))
    for node in nodes:
        if not isinstance(node.get("title"), str) or not isinstance(
            node.get("number"), int
        ):
            raise Unreadable("project")
    return [n for n in nodes if n["title"].casefold() == title.casefold()]


def project_by_number(runner: Runner, owner: str, number: int) -> dict:
    data = _graphql(
        runner, NUMBER_QUERY, "-f", f"owner={owner}", "-F", f"number={number}"
    )
    node = (data.get("organization") or {}).get("projectV2")
    if not isinstance(node, dict) or not isinstance(node.get("id"), str):
        raise Unreadable("no such Project")
    return node


def _project(runner: Runner, query: str, owner: str, number: int) -> dict:
    data = _graphql(runner, query, "-f", f"owner={owner}", "-F", f"number={number}")
    node = (data.get("repositoryOwner") or {}).get("projectV2")
    if not isinstance(node, dict):
        raise Unreadable("project")
    return node


def project_detail(runner: Runner, owner: str, number: int) -> dict:
    """``{"items": int, "fields": [...]}``."""
    node = _project(runner, DETAIL_QUERY, owner, number)
    items = (node.get("items") or {}).get("totalCount")
    fields = named(_page(node.get("fields")))
    if not isinstance(items, int):
        raise Unreadable("item count")
    return {"items": items, "fields": fields}


def project_workflows(runner: Runner, owner: str, number: int) -> list[dict] | None:
    """The Project's automations, or None when they cannot be read."""
    try:
        node = _project(runner, FLOWS_QUERY, owner, number)
        return named(_page(node.get("workflows")))
    except Unreadable:
        return None


def orca_rows(runner: Runner, argv: list[str]) -> list[dict]:
    """The row list of an Orca ``list --json`` reply; a failed or cut-off one is unreadable."""
    data = read_json(runner, argv)
    result = data.get("result") if isinstance(data, dict) else None
    if not isinstance(result, dict) or data.get("ok") is not True:
        raise Unreadable("Orca reply")
    if result.get("truncated") is True:
        raise Unreadable("Orca list is cut off")
    rows = next((v for v in result.values() if isinstance(v, list)), None)
    if rows is None:
        raise Unreadable("Orca reply has no rows")
    return named(rows, "path")


def label_names(runner: Runner, repo: str) -> list[str]:
    data = read_json(
        runner,
        ["gh", "label", "list", "--repo", repo, "--json", "name", "--limit", "500"],
    )
    if not isinstance(data, list) or len(data) >= 500:
        raise Unreadable("labels")
    if not all(isinstance(d, dict) and isinstance(d.get("name"), str) for d in data):
        raise Unreadable("labels")
    return [d["name"] for d in data]


def api_list(
    runner: Runner, path: str, key: str, need: str = "name", full_page_ok: bool = False
) -> list[dict]:
    data = read_json(runner, ["gh", "api", "--method", "GET", path])
    if isinstance(data, dict):
        data = data.get(key)
    if not isinstance(data, list) or (len(data) >= PAGE and not full_page_ok):
        raise Unreadable(path)
    return named(data, need)


def contents(
    runner: Runner, repo: str, path: str, ref: str | None = None
) -> object | None:
    """The parsed contents reply, or None when GitHub answers 404 (not there)."""
    target = f"repos/{repo}/contents/{path}" + (f"?ref={quote(ref)}" if ref else "")
    result = read(runner, ["gh", "api", "--method", "GET", target])
    if not _ok(result):
        if "HTTP 404" in result.stderr:
            return None
        raise Unreadable(path)
    try:
        return json.loads(result.stdout)
    except ValueError as exc:
        raise Unreadable(path) from exc


def org_plan(runner: Runner, owner: str) -> str:
    data = read_json(runner, ["gh", "api", "--method", "GET", f"orgs/{owner}"])
    plan = data.get("plan") if isinstance(data, dict) else None
    if not isinstance(plan, dict) or not isinstance(plan.get("name"), str):
        raise Unreadable("plan")
    return plan["name"]
