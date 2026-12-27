"""A made-up saved pull request, in the shape collect.py writes."""

HEAD = "a" * 40
NEXT = "b" * 40


def at(minute: float, day: int = 1) -> str:
    total = int(minute * 60)
    hours, rest = divmod(total, 3600)
    return f"2026-12-{day:02d}T{hours:02d}:{rest // 60:02d}:{rest % 60:02d}Z"


def nodes(*items):
    return {"nodes": list(items)}


def run(name="ci", start=0, end=1, conclusion="SUCCESS", ident=None):
    return {
        "id": ident or f"run-{name}-{start}",
        "name": name,
        "startedAt": at(start),
        "completedAt": None if end is None else at(end),
        "conclusion": conclusion,
    }


def checks(*runs, app="github-actions"):
    return nodes({"app": {"slug": app}, "checkRuns": nodes(*runs)})


def comment(body, minute, login="ironbelly", ident=None, edits=()):
    return {
        "id": ident or f"c-{minute}-{body[:8]}",
        "author": {"login": login},
        "body": body,
        "createdAt": at(minute),
        "updatedAt": at(minute),
        "userContentEdits": nodes(
            *[{"id": f"e-{m}", "editedAt": at(m), "diff": text} for m, text in edits]
        ),
    }


def review(login, minute, head=HEAD):
    return {
        "id": f"r-{login}-{minute}",
        "author": {"login": login},
        "commit": {"oid": head},
        "state": "COMMENTED",
        "body": "",
        "submittedAt": at(minute),
    }


def thread(login, minute, severity="high", reply=None, head=HEAD, number=7, day=1):
    root = {
        "id": f"tc-{number}",
        "databaseId": number,
        "author": {"login": login},
        "body": f"**Severity:** {severity}\nbroken",
        "path": "a.py",
        "line": 3,
        "originalLine": 3,
        "originalCommit": {"oid": head},
        "createdAt": at(minute, day),
        "replyTo": None,
    }
    items = [root]
    if reply is not None:
        items.append(
            {
                **root,
                "id": f"tc-{number}-reply",
                "databaseId": number + 1000,
                "author": {"login": "ironbelly"},
                "body": "done",
                "createdAt": at(reply),
                "replyTo": {"databaseId": number},
            }
        )
    return {"id": f"t-{number}", "comments": nodes(*items)}


def pull(
    *,
    comments=(),
    reviews=(),
    threads=(),
    runs=(),
    greptile=(),
    events=(),
    merged=600,
    number=1,
    extra=None,
):
    suites = checks(*(runs or (run(),)))
    suites["nodes"] += checks(*greptile, app="greptile-apps")["nodes"]
    return {
        "id": "pr",
        "number": number,
        "createdAt": at(0),
        "mergedAt": at(merged),
        "headRefOid": HEAD,
        "comments": nodes(*comments),
        "reviews": nodes(*reviews),
        "reviewThreads": nodes(*threads),
        "timelineItems": nodes(*events),
        "checks": {HEAD: {"checkSuites": suites}, **(extra or {})},
        "missingCommits": [],
    }


TRIGGER = comment("auggie review", 0.1)
