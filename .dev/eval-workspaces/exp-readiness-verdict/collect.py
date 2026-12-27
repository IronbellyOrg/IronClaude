"""Read-only GitHub collector. Every request goes through send()."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

FIELDS = {"query", "q", "owner", "name", "number", "oid", "id", "after"}


class Refused(Exception):
    """The request could write, so it was not sent."""


class ReadFailed(Exception):
    """The reply was an error or incomplete."""


def _is_read(args: list[str]) -> bool:
    """Allow two shapes only: a GraphQL query, or a plain REST GET."""
    if len(args) < 2 or args[0] != "api":
        return False
    if args[1] == "graphql":
        flags, values = args[2::2], args[3::2]
        if len(flags) != len(values) or any(f not in ("-f", "-F") for f in flags):
            return False
        pairs = [v.partition("=") for v in values]
        # "@" makes gh read a file, which would hide the text from this check.
        if any(not sep or value.startswith("@") for _, sep, value in pairs):
            return False
        # gh also reads "operationName", which picks what runs: fixed keys only.
        if any(key not in FIELDS for key, _, _ in pairs):
            return False
        queries = [value for key, _, value in pairs if key == "query"]
        if len(queries) != 1:
            return False
        text = queries[0].lstrip()
        # No comments at all: our queries have none, and stripping them hides text.
        return (
            text.startswith(("query", "{"))
            and "#" not in text
            and not re.search(r"\b(mutation|subscription)\b", text)
        )
    rest = args[1:]
    if rest[0] in ("-X", "--method"):
        if rest[1:2] != ["GET"]:
            return False
        rest = rest[2:]
    return len(rest) == 1 and not rest[0].startswith("-") and rest[0] != "graphql"


def send(args: list[str], run=subprocess.run) -> dict:
    if not _is_read(args):
        raise Refused(f"not a read request: {args[:3]}")
    try:
        done = run(["gh", *args], capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        raise ReadFailed("gh timed out") from None
    if done.returncode != 0:
        raise ReadFailed(f"gh exit {done.returncode}: {done.stderr.strip()[:300]}")
    try:
        reply = json.loads(done.stdout)
    except ValueError:
        raise ReadFailed("reply is not JSON") from None
    if isinstance(reply, dict) and reply.get("errors"):
        raise ReadFailed(f"reply holds errors: {str(reply['errors'])[:300]}")
    return reply


def save(out: Path, name: str, data: dict) -> None:
    out.mkdir(parents=True, exist_ok=True)
    body = json.dumps(data, sort_keys=True, indent=1).encode("utf-8")
    (out / name).write_bytes(body)
    sums = out / "SHA256SUMS"
    old = sums.read_text("utf-8").splitlines() if sums.exists() else []
    # One line per name: a re-collection replaces the old hash.
    kept = [line for line in old if line.partition("  ")[2] != name]
    kept.append(f"{hashlib.sha256(body).hexdigest()}  {name}")
    sums.write_text("\n".join(kept) + "\n", "utf-8")


# What is read, per GraphQL type: plain fields, then the lists (field -> item type).
SCALARS = {
    "PullRequest": "number createdAt mergedAt headRefOid",
    "PullRequestCommit": "commit{oid}",
    "HeadRefForcePushedEvent": "createdAt beforeCommit{oid} afterCommit{oid}",
    "ReadyForReviewEvent": "createdAt",
    "PullRequestReview": "author{login} commit{oid} state body submittedAt",
    "PullRequestReviewThread": "",
    "PullRequestReviewComment": "databaseId author{login} body path line originalLine "
    "originalCommit{oid} createdAt replyTo{databaseId}",
    "IssueComment": "author{login} body createdAt updatedAt",
    "UserContentEdit": "editedAt editor{login} diff",
    "Reaction": "content createdAt user{login}",
    "Commit": "oid committedDate",
    "CheckSuite": "app{slug}",
    "CheckRun": "name startedAt completedAt conclusion",
}
LISTS = {
    "PullRequest": {
        "commits": "PullRequestCommit",
        "timelineItems": "TimelineItem",
        "reviews": "PullRequestReview",
        "reviewThreads": "PullRequestReviewThread",
        "comments": "IssueComment",
    },
    "PullRequestReviewThread": {"comments": "PullRequestReviewComment"},
    "IssueComment": {"userContentEdits": "UserContentEdit", "reactions": "Reaction"},
    "Commit": {"checkSuites": "CheckSuite"},
    "CheckSuite": {"checkRuns": "CheckRun"},
}
EVENTS = ("HeadRefForcePushedEvent", "ReadyForReviewEvent")
ARGS = {
    "timelineItems": ",itemTypes:[HEAD_REF_FORCE_PUSHED_EVENT,READY_FOR_REVIEW_EVENT]",
    # GitHub's default drops the attempts a re-run replaced.
    "checkRuns": ",filterBy:{checkType:ALL}",
}


def selection(kind: str) -> str:
    if kind == "TimelineItem":
        return "__typename " + " ".join(f"... on {e}{{{SCALARS[e]}}}" for e in EVENTS)
    lists = " ".join(page(kind, field, "") for field in LISTS.get(kind, {}))
    return f"__typename id {SCALARS[kind]} {lists}"


def page(kind: str, field: str, after: str) -> str:
    args = f"first:30{after}{ARGS.get(field, '')}"
    items = selection(LISTS[kind][field])
    return f"{field}({args}){{pageInfo{{hasNextPage endCursor}} nodes{{{items}}}}}"


def graphql(run, query: str, **variables) -> dict:
    args = ["api", "graphql", "-f", f"query={query}"]
    for key, value in variables.items():
        args += ["-F" if isinstance(value, int) else "-f", f"{key}={value}"]
    try:
        return send(args, run=run)["data"]
    except (KeyError, TypeError):
        raise ReadFailed("reply has no data") from None


def complete(run, node: dict) -> None:
    """Read every further page of every list under node, or raise."""
    kind = node.get("__typename")
    for field in LISTS.get(kind, {}):
        try:
            conn = node[field]
            nodes, info = conn["nodes"], conn["pageInfo"]
            while info["hasNextPage"]:
                cursor = info["endCursor"]
                if not cursor:
                    raise ReadFailed(f"{kind}.{field}: next page has no cursor")
                body = page(kind, field, ",after:$after")
                data = graphql(
                    run,
                    f"query($id:ID!,$after:String!){{node(id:$id){{... on {kind}{{{body}}}}}}}",
                    id=node["id"],
                    after=cursor,
                )
                conn = data["node"][field]
                nodes += conn["nodes"]
                info = conn["pageInfo"]
        except (KeyError, TypeError):
            raise ReadFailed(f"{kind}.{field}: page missing or incomplete") from None
        for child in nodes:
            complete(run, child)


def read_pull(run, owner: str, name: str, number: int) -> dict:
    """One pull request with every list read to the end, checks included."""
    head = "query($owner:String!,$name:String!"
    repo = "repository(owner:$owner,name:$name)"
    data = graphql(
        run,
        f"{head},$number:Int!){{{repo}{{pullRequest(number:$number)"
        f"{{{selection('PullRequest')}}}}}}}",
        owner=owner,
        name=name,
        number=number,
    )
    try:
        pull = data["repository"]["pullRequest"]
        complete(run, pull)
        oids = [n["commit"]["oid"] for n in pull["commits"]["nodes"]]
        # A force push drops commits from the list above; its event still names them.
        for event in pull["timelineItems"]["nodes"]:
            for side in ("beforeCommit", "afterCommit"):
                if event.get(side):
                    oids.append(event[side]["oid"])
        # A reviewed commit can be replaced later and be in neither list above.
        for review in pull["reviews"]["nodes"]:
            if review.get("commit"):
                oids.append(review["commit"]["oid"])
        for thread in pull["reviewThreads"]["nodes"]:
            for comment in thread["comments"]["nodes"]:
                if comment.get("originalCommit"):
                    oids.append(comment["originalCommit"]["oid"])
    except (KeyError, TypeError):
        raise ReadFailed(f"pull request {number}: reply is incomplete") from None
    pull["checks"], pull["missingCommits"] = {}, []
    for oid in dict.fromkeys(oids):
        data = graphql(
            run,
            f"{head},$oid:GitObjectID!){{{repo}{{object(oid:$oid)"
            f"{{... on Commit{{{selection('Commit')}}}}}}}}}",
            owner=owner,
            name=name,
            oid=oid,
        )
        try:
            commit = data["repository"]["object"]
        except (KeyError, TypeError):
            raise ReadFailed(f"commit {oid}: reply is incomplete") from None
        if commit is None:
            pull["missingCommits"].append(oid)
            continue
        complete(run, commit)
        pull["checks"][oid] = commit
    return pull


def merged_numbers(run, repo: str, since: str, until: str) -> list[int]:
    query = (
        "query($q:String!){search(type:ISSUE,query:$q,first:100)"
        "{issueCount pageInfo{hasNextPage endCursor} nodes{... on PullRequest{number}}}}"
    )
    after_query = query.replace("$q:String!", "$q:String!,$after:String!").replace(
        "first:100", "first:100,after:$after"
    )
    q = f"repo:{repo} is:pr is:merged merged:{since}..{until}"
    try:
        found = graphql(run, query, q=q)["search"]
        total, nodes = found["issueCount"], found["nodes"]
        if total > 1000:
            raise ReadFailed(f"{total} pull requests: search returns at most 1000")
        while found["pageInfo"]["hasNextPage"]:
            after = found["pageInfo"]["endCursor"]
            found = graphql(run, after_query, q=q, after=after)["search"]
            nodes += found["nodes"]
        numbers = [n["number"] for n in nodes]
    except (KeyError, TypeError):
        raise ReadFailed("search reply is incomplete") from None
    if len(numbers) != total:
        raise ReadFailed(f"search listed {len(numbers)} of {total}")
    return numbers


def main(argv: list[str] | None = None, run=subprocess.run) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="OWNER/NAME")
    parser.add_argument("--since", help="merged on or after, YYYY-MM-DD")
    parser.add_argument("--until", help="merged on or before, YYYY-MM-DD")
    parser.add_argument("--pr", type=int, action="append", help="history check mode")
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args(argv)
    if not re.fullmatch(r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+", args.repo):
        parser.error("--repo must be OWNER/NAME")
    day = r"\d{4}-\d{2}-\d{2}"
    window = [args.since, args.until]
    if not args.pr and not all(d and re.fullmatch(day, d) for d in window):
        parser.error("give --pr numbers, or both --since and --until")
    owner, name = args.repo.split("/")
    try:
        numbers = args.pr or merged_numbers(run, args.repo, *window)
    except ReadFailed as error:
        print(f"list not read: {error}")
        return 1
    saved = 0
    for number in numbers:
        try:
            save(args.out, f"pr-{number}.json", read_pull(run, owner, name, number))
            saved += 1
        except ReadFailed as error:
            print(f"pull request {number} not read: {error}")
    print(f"found {len(numbers)} pull requests, saved {saved}")
    return 0 if saved == len(numbers) else 1


if __name__ == "__main__":
    sys.exit(main())
