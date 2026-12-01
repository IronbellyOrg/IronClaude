"""Shared test harness: a recorded-response runner that checks every gh call.

``GhHarness`` is used as the ``runner`` of a tool. Each call is validated by
``check_gh_args`` the moment it is made (read only, repository named, no write
subcommand), then answered from the recorded routes.
"""

import json
import re

OWNER = "IronbellyOrg"
_GRAPHQL_REPO = re.compile(
    r'repository\(\s*owner:\s*"IronbellyOrg"\s*,\s*name:\s*"[^"]+"\s*\)'
)


def _flag_value(args, flag):
    return (
        args[args.index(flag) + 1]
        if flag in args and args.index(flag) + 1 < len(args)
        else None
    )


def check_gh_args(args):
    """Raise AssertionError unless ``args`` is an allowed read-only gh call."""
    a = list(args)
    text = " ".join(a).lower()
    assert a and a[0] == "gh", f"not a gh call: {a}"
    assert "superclaude-org" not in text, f"upstream repository named: {a}"
    assert "mutation" not in text, f"GraphQL mutation: {a}"
    assert len(a) >= 3, f"gh call too short: {a}"
    verb = (a[1], a[2])
    if verb == ("repo", "list"):
        assert len(a) > 3 and a[3] == OWNER, f"gh repo list must name the owner: {a}"
    elif a[1] == "api":
        _check_api(a)
    elif verb == ("search", "issues"):
        repo = _flag_value(a, "--repo")
        assert repo and repo.startswith(OWNER + "/"), (
            f"gh search issues needs --repo: {a}"
        )
    elif a[1] in ("pr", "issue") and a[2] in ("view", "list"):
        repo = _flag_value(a, "--repo")
        assert repo and repo.startswith(OWNER + "/"), (
            f"gh {a[1]} {a[2]} needs --repo: {a}"
        )
    else:
        raise AssertionError(f"gh call not on the read-only allowlist: {a}")


def _check_api(a):
    path = a[2]
    assert "-X" not in a and "--input" not in a, f"write-capable gh api flag: {a}"
    if path == "graphql":
        query = next((x[len("query=") :] for x in a if x.startswith("query=")), "")
        assert _GRAPHQL_REPO.search(query), (
            f"GraphQL text must name owner and repository: {a}"
        )
        return
    assert _flag_value(a, "--method") == "GET", f"gh api needs --method GET: {a}"
    if path.startswith("repos/"):
        parts = path.split("/")
        assert len(parts) >= 3 and parts[1] == OWNER and parts[2], (
            f"repository not named: {a}"
        )
    else:
        raise AssertionError(f"gh api path not allowed: {a}")


class GhHarness:
    """Callable runner: validates, records, and answers from recorded routes."""

    def __init__(self):
        self.routes = []
        self.calls = []

    def add(self, match, rc=0, payload=""):
        """``match`` is a substring of the joined args or a predicate on the args list."""
        self.routes.append((match, rc, payload))
        return self

    def __call__(self, args):
        check_gh_args(args)
        self.calls.append(list(args))
        joined = " ".join(args)
        for match, rc, payload in self.routes:
            hit = match(args) if callable(match) else match in joined
            if hit:
                body = payload(args) if callable(payload) else payload
                return rc, body if isinstance(body, str) else json.dumps(body)
        raise AssertionError(f"no recorded response for: {args}")
