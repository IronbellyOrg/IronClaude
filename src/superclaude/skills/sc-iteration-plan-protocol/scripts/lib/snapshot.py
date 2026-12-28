"""Wave 1: the snapshot of GitHub and the two facts read from it (design section 5; REQ 7.5 `pull`, `carryover`, `ongoing`).

`pull` reads every configured repository (open issues, and the pull requests that are open or merged since the ending iteration
began) and the Project's items, counts again live, and only when the second count agrees writes `snapshot/<stamp>/` and the
TSVs and then, last, `snapshot/current`. A refused row leaves the previous snapshot and its tables as they were; a pull stopped while writing leaves no current
snapshot, never a mix of two. `carryover` and `ongoing`
read the current snapshot; the comments of a carried-over issue and the branch names of a repository are read live. Every call
is a read through `lib/gh.py`. No person, repository or branch name is typed here.
"""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

from . import gh as ghmod
from . import keys as keymod
from . import render, state, tables

SKILL_BASE = Path(__file__).resolve().parents[2]
with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    VOCAB = json.load(_fh)

COUNT_QUERY = "query($owner:String!,$name:String!){repository(owner:$owner,name:$name){issues(states:OPEN){totalCount}}}"
ITEM_FIELDS = (  # what one Project item is read as, on the whole board and alone
    "id "
    "content{__typename ... on Issue{number repository{nameWithOwner}} ... on PullRequest{number repository{nameWithOwner}}} "
    "fieldValues(first:100){pageInfo{hasNextPage} nodes{__typename "
    "... on ProjectV2ItemFieldIterationValue{title field{... on ProjectV2FieldCommon{name}}} "
    "... on ProjectV2ItemFieldSingleSelectValue{name field{... on ProjectV2FieldCommon{name}}} "
    "... on ProjectV2ItemFieldTextValue{text field{... on ProjectV2FieldCommon{name}}} "
    "... on ProjectV2ItemFieldNumberValue{number field{... on ProjectV2FieldCommon{name}}}}}"
)
BOARD_QUERY = (
    "query($org:String!,$number:Int!,$cursor:String){organization(login:$org){projectV2(number:$number){"
    "items(first:100,after:$cursor){totalCount pageInfo{hasNextPage endCursor} nodes{"
    + ITEM_FIELDS
    + "}}}}}"
)
ITEM_QUERY = "query($id:ID!){node(id:$id){... on ProjectV2Item{" + ITEM_FIELDS + "}}}"
CLOSEOUT_MARKER = re.compile(r"<!--\s*sc:closeout\s+pr=(\d+)\s+verdict=([a-z_]+)\s*-->")
CLOSEOUT_NOTE = re.compile(
    r"What remains:\n(.*?)\n\s*\nWhy:\s*(.*?)\n\s*\nThe issue stays open\.", re.DOTALL
)
CLOSING_WORDS = r"(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)"


class SnapshotError(Exception):
    def __init__(self, code: str, message: str, exit_code: int):
        self.code = code
        self.message = ghmod.scrub(message)
        self.exit_code = exit_code
        super().__init__(f"{code}: {self.message}")


def cell(text) -> str:
    """One TSV cell: line breaks and tabs become a single space."""
    return re.sub(r"\s+", " ", "" if text is None else str(text)).strip()


def _names(items, field: str) -> str:
    return ",".join(sorted(str(i.get(field, "")) for i in items or [] if i.get(field)))


# ---------------------------------------------------------------- the reads of a pull
def read_open_issues(g: ghmod.Gh, repo: str) -> list[dict]:
    rows = (
        g.api_json(f"repos/{repo}/issues?state=open&per_page=100", paginate=True) or []
    )
    return sorted(
        (i for i in rows if "pull_request" not in i), key=lambda i: i["number"]
    )


def read_pulls(g: ghmod.Gh, repo: str, since: date) -> list[dict]:
    """Pull requests that are open, or merged on or after `since` (the day the ending iteration began)."""
    open_rows = (
        g.api_json(f"repos/{repo}/pulls?state=open&per_page=100", paginate=True) or []
    )
    by_number = {p["number"]: p for p in open_rows}
    page = 1
    while (
        True
    ):  # newest update first: a page ending before `since` is the last useful one
        rows = (
            g.api_json(
                f"repos/{repo}/pulls?state=closed&sort=updated&direction=desc&per_page=100&page={page}"
            )
            or []
        )
        by_number.update({p["number"]: p for p in rows})  # the closed copy wins
        oldest = str(rows[-1].get("updated_at") or "")[:10] if rows else ""
        if len(rows) < 100 or oldest < since.isoformat():
            break
        page += 1
    keep = [
        p
        for p in by_number.values()
        if p.get("state") == "open"
        or (p.get("merged_at") and str(p["merged_at"])[:10] >= since.isoformat())
    ]
    return sorted(keep, key=lambda p: p["number"])


def live_open_count(g: ghmod.Gh, repo: str) -> int:
    owner, name = repo.split("/", 1)
    data = g.graphql(COUNT_QUERY, owner=owner, name=name)
    return int(
        (((data.get("data") or {}).get("repository") or {}).get("issues") or {}).get(
            "totalCount", -1
        )
    )


def read_board(g: ghmod.Gh, cfg: dict) -> tuple[list[dict], int]:
    """(items, the Project's own item count). Pages until none is left; there is no limit ceiling."""
    items: list[dict] = []
    total = 0
    cursor = None
    while True:
        variables = {"org": cfg["organization"], "number": cfg["project_number"]}
        if cursor:
            variables["cursor"] = cursor
        data = g.graphql(BOARD_QUERY, **variables)
        block = (
            ((data.get("data") or {}).get("organization") or {}).get("projectV2") or {}
        ).get("items") or {}
        total = int(block.get("totalCount", 0))
        items.extend(block.get("nodes") or [])
        page = block.get("pageInfo") or {}
        if not page.get("hasNextPage"):
            return items, total
        cursor = page.get("endCursor")


def read_blocked_by(g: ghmod.Gh, repo: str, number: int) -> list[dict] | None:
    """The blockers of one issue, or None when GitHub refuses the read: that is `unknown`, never no blocker."""
    try:
        got = g.api_json_optional(
            f"repos/{repo}/issues/{int(number)}/dependencies/blocked_by?per_page=100",
            paginate=True,
        )  # every page: the default page holds 30, and a blocker left out is read as no blocker
    except ghmod.GhError:
        return None
    return got if isinstance(got, list) else None


def blocker_repo(blocker: dict, default: str) -> str:
    """The repository of a blocker: the REST list gives `repository_url`; a nested `repository.full_name` and the blocked issue's own repository follow."""
    m = re.search(
        r"/repos/([^/]+/[^/]+)$", str(blocker.get("repository_url") or "").rstrip("/")
    )
    if m:
        return m.group(1).lower()
    return str((blocker.get("repository") or {}).get("full_name") or default).lower()


# ---------------------------------------------------------------- pull
def parent_key(issue: dict, repo_keys: dict) -> str:
    """The key of an issue's parent, from the `parent_issue_url` of its payload, when that repository is configured."""
    m = re.search(
        r"/repos/([^/]+/[^/]+)/issues/(\d+)$", str(issue.get("parent_issue_url") or "")
    )
    if m and m.group(1).lower() in repo_keys:
        return keymod.format_key(repo_keys[m.group(1).lower()], int(m.group(2)))
    return ""


def board_rows(
    items: list[dict], cfg: dict, repo_keys: dict
) -> tuple[dict, list[dict]]:
    """({key: board row}, field value rows). Only issues of configured repositories are kept; iteration and status are the
    Project's own values, size the one single-select field the vocabulary names."""
    release = cfg.get("release") or {}
    status_field = release.get("status_field", "")
    iteration_field = cfg.get("iteration_field", "")
    size_field = VOCAB["board_size_field"]
    by_key: dict = {}
    fields: list[dict] = []
    for it in items:
        content = it.get("content") or {}
        if content.get("__typename") != "Issue":
            continue
        repo = ((content.get("repository") or {}).get("nameWithOwner") or "").lower()
        if repo not in repo_keys:
            continue
        key = keymod.format_key(repo_keys[repo], int(content["number"]))
        row = {
            "key": key,
            "item_id": it.get("id", ""),
            "iteration": "",
            "status": "",
            "size": "",
        }
        values = it.get("fieldValues") or {}
        if (values.get("pageInfo") or {}).get(
            "hasNextPage"
        ):  # a Project has at most 50 fields, so a second page means a changed limit: never read a partial item
            raise SnapshotError(
                "E-ITER-GH-READ",
                f"the field values of {key} on the board are cut off after the first page",
                3,
            )
        for fv in values.get("nodes") or []:
            name = ((fv or {}).get("field") or {}).get("name")
            if not name:
                continue
            kind = fv.get("__typename", "")
            if kind.endswith("IterationValue"):
                if (
                    name == iteration_field
                ):  # a Project can hold several iteration fields: only the configured one is the plan's
                    row["iteration"] = fv.get("title", "")
                continue
            value = (
                fv.get("name")
                if kind.endswith("SingleSelectValue")
                else fv.get("text")
                if kind.endswith("TextValue")
                else fv.get("number")
            )
            if value is None:
                continue
            if name == status_field:
                row["status"] = str(value)
            if name == size_field:
                row["size"] = str(value)
            fields.append({"key": key, "field": cell(name), "value": cell(value)})
        by_key[key] = row
    return by_key, fields


def pull(g: ghmod.Gh, cfg: dict, facts: dict, stamp: str) -> dict:
    """Everything one pull reads, checked by a second live count. Raises SnapshotError (exit 1) when the count still differs
    after one re-pull; nothing is written by this function."""
    since = date.fromisoformat(
        (facts.get("ending_iteration") or facts["iteration"])["start"]
    )
    repo_keys = {r["repo"].lower(): r["key"] for r in cfg["repositories"]}
    last: list[str] = []
    for _attempt in (1, 2):
        data: dict = {}
        for r in cfg["repositories"]:
            data[r["key"]] = {
                "issues": read_open_issues(g, r["repo"]),
                "pulls": read_pulls(g, r["repo"], since),
            }
        items, board_total = read_board(g, cfg)
        last = []
        for r in cfg["repositories"]:
            live = live_open_count(g, r["repo"])
            if live != len(data[r["key"]]["issues"]):
                last.append(
                    f"{r['key']}: snapshot {len(data[r['key']]['issues'])}, live {live}"
                )
        if len(items) != board_total:
            last.append(f"board: read {len(items)}, Project says {board_total}")
        if not last:
            break
    else:
        raise SnapshotError(
            "E-ITER-SNAPSHOT-COUNT",
            "the second live count differs from the snapshot after one re-pull ("
            + "; ".join(last)
            + ")",
            1,
        )
    board, fields = board_rows(items, cfg, repo_keys)
    blocked, parents, known, issues_json = [], [], [], {}
    keys_rows, issue_rows = [], []
    for r in cfg["repositories"]:
        node_id = facts["repositories"][r["key"]]["node_id"]
        for issue in data[r["key"]]["issues"]:
            key = keymod.format_key(r["key"], issue["number"])
            b = board.get(key, {})
            assignees = _names(issue.get("assignees"), "login")
            issues_json[key] = issue
            keys_rows.append(
                {
                    "key": key,
                    "repo": r["repo"],
                    "repo_node_id": node_id,
                    "number": issue["number"],
                    "issue_node_id": issue.get("node_id", ""),
                    "state": "open",
                    "title": cell(issue.get("title")),
                    "assignees": assignees,
                    "board_item_id": b.get("item_id", ""),
                    "iteration": b.get("iteration", ""),
                }
            )
            parent = parent_key(issue, repo_keys)
            issue_rows.append(
                {
                    "key": key,
                    "title": cell(issue.get("title")),
                    "state": "open",
                    "labels": _names(issue.get("labels"), "name"),
                    "assignees": assignees,
                    "issue_type": cell((issue.get("type") or {}).get("name")),
                    "milestone": cell((issue.get("milestone") or {}).get("title")),
                    "parent": parent,
                    "created_at": issue.get("created_at", ""),
                    "updated_at": issue.get("updated_at", ""),
                }
            )
            if parent:
                parents.append({"child": key, "parent": parent})
            known.append({"key": key, "kind": "issue", "state": "open"})
            if r["in_scope"]:
                got = read_blocked_by(g, r["repo"], issue["number"])
                if got is None:
                    blocked.append(
                        {"key": key, "blocker": "", "blocker_state": "unknown"}
                    )
                for blk in got or []:
                    brepo = blocker_repo(blk, r["repo"])
                    bkey = (
                        keymod.format_key(repo_keys[brepo], int(blk["number"]))
                        if brepo in repo_keys
                        else f"{brepo}#{blk['number']}"
                    )
                    blocked.append(
                        {
                            "key": key,
                            "blocker": bkey,
                            "blocker_state": "closed"
                            if blk.get("state") == "closed"
                            else "open",
                        }
                    )
        for pr in data[r["key"]]["pulls"]:
            known.append(
                {
                    "key": keymod.format_key(r["key"], pr["number"]),
                    "kind": "pull-request",
                    "state": "merged"
                    if pr.get("merged_at")
                    else pr.get("state", "open"),
                }
            )
    repos_list = [
        {
            "key": r["key"],
            "repo": r["repo"],
            "node_id": facts["repositories"][r["key"]]["node_id"],
        }
        for r in cfg["repositories"]
    ]
    keymod.KeyTable(
        repos_list, keys_rows
    )  # refuses a duplicate or a key that disagrees with its repository
    return {
        "stamp": stamp,
        "keys": keys_rows,
        "issues": issue_rows,
        "board": sorted(board.values(), key=lambda b: b["key"]),
        "fields": fields,
        "parents": parents,
        "blocked_by": blocked,
        "known": known,
        "json": {
            "issues.json": issues_json,
            "pulls.json": {k: v["pulls"] for k, v in data.items()},
            "board.json": {"items": items, "total": board_total},
            "counts.json": {k: len(v["issues"]) for k, v in data.items()},
        },
    }


def write_pull(run, out: dict) -> list[str]:
    """Write the new snapshot folder and the TSVs, then `snapshot/current` last. Returns the run-relative files written."""
    files = {
        "keys.tsv": out["keys"],
        "issues.tsv": out["issues"],
        "board.tsv": out["board"],
        "fields.tsv": out["fields"],
        "parents.tsv": out["parents"],
        "blocked-by.tsv": out["blocked_by"],
        "known.tsv": out["known"],
    }
    for name, rows in files.items():
        tables.render(name, rows)  # every refusal happens before anything moves
    snap = run.p("snapshot", out["stamp"])
    snap.mkdir(parents=True)
    for name, body in out["json"].items():
        state.write_file(snap / name, json.dumps(body, indent=1, sort_keys=True) + "\n")
    run.p("snapshot", "current").unlink(missing_ok=True)
    for name, rows in files.items():
        tables.write(run.p(name), rows)
    state.write_file(run.p("snapshot", "current"), out["stamp"] + "\n")
    return list(files) + ["snapshot/current"]


def load_current(run) -> dict | None:
    """The current snapshot's JSON files by name, or None when no pull has finished."""
    cur = run.p("snapshot", "current")
    if not cur.is_file():
        return None
    stamp = cur.read_text(encoding="utf-8").strip()
    base = run.p("snapshot", stamp)
    return {
        "stamp": stamp,
        **{
            n: json.loads((base / n).read_text(encoding="utf-8"))
            for n in ("issues.json", "pulls.json", "board.json")
        },
    }


# ---------------------------------------------------------------- pull requests that name an issue
def pr_link(pr: dict, repo: str, number: int, pattern: str | None) -> str | None:
    """`closes` when the pull request's title or body closes the issue by a closing word, `names` when either text or its head
    branch names it, else None. The number match is exact: 12 never matches 123."""
    text = f"{pr.get('title') or ''}\n{pr.get('body') or ''}"
    refs = rf"(?:#|{re.escape(repo)}#|https://github\.com/{re.escape(repo)}/issues/)"
    if re.search(rf"(?i)\b{CLOSING_WORDS}:?\s+{refs}{number}(?!\d)", text):
        return "closes"
    if re.search(rf"(?<![\w/]){refs}{number}(?!\d)", text, re.IGNORECASE):
        return "names"
    if pattern and branch_matches(
        (pr.get("head") or {}).get("ref", ""), pattern, number
    ):
        return "names"
    return None


def branch_matches(name: str, pattern: str, number: int) -> bool:
    """A branch name that holds the pattern with the issue number put in, followed by `-` or the end of the name."""
    pre, _, post = pattern.partition("{number}")
    return (
        re.search(
            re.escape(pre) + str(int(number)) + re.escape(post) + r"(?:-|$)", name
        )
        is not None
    )


def branch_pattern(cfg: dict, facts: dict, key: str) -> str | None:
    """The config's branch pattern, else none (no branch name is read)."""
    pat = cfg.get("branch_issue_pattern")
    return pat if isinstance(pat, str) and "{number}" in pat else None


def read_branches(g: ghmod.Gh, repo: str) -> list[str]:
    rows = g.api_json(f"repos/{repo}/branches?per_page=100", paginate=True) or []
    return sorted(b["name"] for b in rows if b.get("name"))


# ---------------------------------------------------------------- ongoing
def ongoing_rows(g: ghmod.Gh, cfg: dict, facts: dict, snap: dict) -> list[dict]:
    """One row per open issue of an in-scope repository: assignees, closing and naming pull requests, matching remote branches,
    `picked-up` or `none`, and the evidence. Branch names are read only for a repository that has a pattern."""
    rows = []
    for r in cfg["repositories"]:
        if not r["in_scope"]:
            continue
        pattern = branch_pattern(cfg, facts, r["key"])
        branches = read_branches(g, r["repo"]) if pattern else []
        pulls = snap["pulls.json"].get(r["key"], [])
        for key, issue in sorted(
            snap["issues.json"].items(), key=lambda kv: kv[1]["number"]
        ):
            if keymod.parse_key(key)[0] != r["key"]:
                continue
            n = issue["number"]
            links = [(pr["number"], pr_link(pr, r["repo"], n, pattern)) for pr in pulls]
            closing = [str(num) for num, kind in links if kind == "closes"]
            naming = [str(num) for num, kind in links if kind == "names"]
            hit = (
                [b for b in branches if branch_matches(b, pattern, n)]
                if pattern
                else []
            )
            assignees = _names(issue.get("assignees"), "login")
            evidence = [
                w
                for w, present in (
                    ("assignee", assignees),
                    ("pull-request", closing or naming),
                    ("branch", hit),
                )
                if present
            ]
            rows.append(
                {
                    "key": key,
                    "state": "open",
                    "assignees": assignees,
                    "pull_requests": ",".join(
                        [f"closes:{x}" for x in closing]
                        + [f"names:{x}" for x in naming]
                    ),
                    "branches": ",".join(hit),
                    "picked_up": "picked-up" if evidence else "none",
                    "evidence": "+".join(evidence),
                }
            )
    return rows


# ---------------------------------------------------------------- carryover
def closeout_note(comments: list[dict]) -> tuple[str, str] | None:
    """(remaining, why) of the latest `/sc:closeout` not-done note among the comments, or None. A marker that names another
    verdict is not a not-done note."""
    hit = None
    for c in comments:
        body = str(c.get("body") or "")
        m = CLOSEOUT_MARKER.search(body)
        if not m or m.group(2) != "not_done":
            continue
        note = CLOSEOUT_NOTE.search(body)
        if note:
            hit = (note.group(1), note.group(2))
    if hit is None:
        return None
    items = [
        re.sub(r"^\s*(?:[-*]|\d+[.)])\s+", "", ln).strip() for ln in hit[0].split("\n")
    ]
    return " | ".join(i for i in items if i), cell(hit[1])


def carryover_rows(
    g: ghmod.Gh, cfg: dict, facts: dict, snap: dict, board_rows_: list[dict]
) -> list[dict]:
    """The open issues of the ending iteration and what each still needs. An issue with a not-done note gets its remaining list
    and reason copied and `needs status note: no`; any other needs one. Merged code means a route is needed."""
    ending = facts.get("ending_iteration")
    if not ending:
        return []
    repo_of = {r["key"]: r for r in cfg["repositories"] if r["in_scope"]}
    rows = []
    for b in sorted(
        board_rows_,
        key=lambda x: (keymod.parse_key(x["key"])[0], keymod.parse_key(x["key"])[1]),
    ):
        key = b["key"]
        prefix = keymod.parse_key(key)[0]
        if (
            b["iteration"] != ending["title"]
            or key not in snap["issues.json"]
            or prefix not in repo_of
        ):
            continue
        r, issue = repo_of[prefix], snap["issues.json"][key]
        n = issue["number"]
        pattern = branch_pattern(cfg, facts, prefix)
        mine = [
            pr
            for pr in snap["pulls.json"].get(prefix, [])
            if pr_link(pr, r["repo"], n, pattern)
        ]
        open_pr = [str(p["number"]) for p in mine if p.get("state") == "open"]
        merged = [p for p in mine if p.get("merged_at")]
        comments = (
            g.api_json(
                f"repos/{r['repo']}/issues/{n}/comments?per_page=100", paginate=True
            )
            or []
        )
        note = closeout_note(comments)
        rows.append(
            {
                "key": key,
                "iteration": ending["title"],
                "assignees": _names(issue.get("assignees"), "login"),
                "open_pr": ",".join(open_pr),
                "merged_pr": ",".join(str(p["number"]) for p in merged),
                "merged_branch": ",".join(
                    sorted(
                        {cell((p.get("base") or {}).get("ref")) for p in merged} - {""}
                    )
                ),
                "needs_status_note": "no" if note else "yes",
                "needs_route": "yes" if merged else "no",
                "remaining": note[0] if note else "",
                "why": note[1] if note else "",
                "source": "closeout-note" if note else "none",
            }
        )
    return rows


# ---------------------------------------------------------------- refresh
_REPO = r"[a-z0-9._-]+/[a-z0-9._-]+"
PR_NAMED = re.compile(
    rf"(?i)(?:(?P<a>{_REPO})\s+PRs?\s*#?|github\.com/(?P<b>{_REPO})/pull/"
    r"|\bPRs?\s*#?|\bpull requests?\s*#?|/pull/)(?P<n>\d+)"
)


def named_pull_requests(cards_by_key: dict, known: set | None = None) -> dict:
    """{(repository, pull request number): [card keys]} for every pull request a card names in its judgment lines. A reference that
    names its repository (`owner/repo PR 5`, a pull request URL) keeps that repository, read only when it is one of `known` (the
    configured repositories, when given); a bare number belongs to the card's own repository."""
    out: dict = {}
    for key, card in cards_by_key.items():
        text = " ".join(
            str(v)
            for f, v in card.items()
            if f not in ("Title", "Repository", "Input", "Input hash", "Card key")
            and f != "_line"
        )
        for m in PR_NAMED.finditer(text):
            repo = m.group("a") or m.group("b") or card.get("Repository", "")
            if known is not None and repo.lower() not in known:
                continue
            out.setdefault((repo, int(m.group("n"))), []).append(key)
    return out


def refresh_text(
    g: ghmod.Gh, cfg: dict, facts: dict, run_id: str, old: dict, new: dict, named: dict
) -> tuple[str, dict]:
    """(the text of `refresh.md`, the three counts). `old` is the snapshot that was current, `new` the pull that just finished: closed
    since, opened since, changed since (a later `updated_at`), the default branch read again, and the live state of every pull request
    a card names. Every GitHub read here is a read."""
    before, after = old["issues.json"], new["json"]["issues.json"]
    closed = sorted(set(before) - set(after), key=keymod.parse_key)
    opened = sorted(set(after) - set(before), key=keymod.parse_key)
    changed = sorted(
        (
            k
            for k in set(before) & set(after)
            if before[k].get("updated_at") != after[k].get("updated_at")
        ),
        key=keymod.parse_key,
    )

    def lines(keys: list, src: dict) -> list[str]:
        return [
            f"- {k}: {render.untrusted_title(src[k].get('title'))}" for k in keys
        ] or ["- none"]

    branches = []
    for r in cfg["repositories"]:
        was = (facts["repositories"].get(r["key"]) or {}).get("default_branch")
        try:
            body = g.api_json_optional(f"repos/{r['repo']}") or {}
        except ghmod.GhError:
            body = {}
        now = render.untrusted_title(body.get("default_branch") or "")
        was = render.untrusted_title(was or "")
        if not now:
            verdict = "not read"
        elif not was:
            verdict = f"`{now}` (none recorded at intake)"
        elif now == was:
            verdict = f"`{now}`, as at intake"
        else:
            verdict = f"`{now}`, changed from `{was}` at intake"
        branches.append(f"- {r['key']} `{r['repo']}`: {verdict}")
    prs = []
    for (repo, number), keys in sorted(named.items()):
        try:
            pr = g.api_json_optional(f"repos/{repo}/pulls/{number}")
        except ghmod.GhError:
            pr = None
        if not pr:
            what = "not read"
        elif pr.get("merged_at"):
            base = render.untrusted_title((pr.get("base") or {}).get("ref"))
            what = f"merged into `{base}`"
        else:
            what = str(pr.get("state", "unknown"))
        title = render.untrusted_title((pr or {}).get("title"))
        prs.append(
            f"- {render.pr_ref(repo, number, title)}: {what}; named by {', '.join(keys)}"
        )
    text = "\n".join(
        [
            "# Refresh",
            "",
            f"Run: {run_id}",
            f"Earlier snapshot: {old['stamp']}",
            f"New snapshot: {new['stamp']}",
            "",
            "## Counts",
            f"- Closed since: {len(closed)}",
            f"- Opened since: {len(opened)}",
            f"- Changed since (a later updatedAt): {len(changed)}",
            f"- Pull requests named by a card: {len(prs)}",
            "",
            "## Closed since",
            *lines(closed, before),
            "",
            "## Opened since",
            *lines(opened, after),
            "",
            "## Changed since",
            *lines(changed, after),
            "",
            "## Default branch",
            *(branches or ["- none"]),
            "",
            "## Pull requests named by a card",
            *(prs or ["- none"]),
            "",
        ]
    )
    return text, {"closed": len(closed), "opened": len(opened), "changed": len(changed)}
