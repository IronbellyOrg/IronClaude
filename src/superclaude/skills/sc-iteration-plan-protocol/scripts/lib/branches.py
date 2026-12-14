"""Branch role resolution (design D10, REQ 4.6 and 4.7).

Roles are the words `daily`, `staging` and `release`. A role resolves from, in order: (1) the repository's identity file,
(2) the config `repositories[].branches` map (refused once an identity file exists), (3) an approver `branch-role` ruling.
The live default branch never resolves a role: it is only a fact shown beside a wait. A role no source resolves is the
`E-ITER-ROLE-UNRESOLVED` wait (exit 5).

The identity file's name and format are UNVERIFIED (REQ 4.6); this module reads its text as a JSON object whose
`branch_roles` object maps a role word to a branch name, and leaves fetching the file to lib/gh.py.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

from . import render

ROLES = ("daily", "staging", "release")


class BranchError(Exception):
    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        self.exit_code = 2
        super().__init__(f"{code}: {message}")


@dataclass(frozen=True)
class Resolved:
    repo_key: str
    role: str
    name: str
    source: str  # "identity-file@<commit>", "config" or "ruling:<id>"


@dataclass(frozen=True)
class Unresolved:
    repo_key: str
    role: str
    default_branch: str | None  # a fact for the wait text, never a role

    code = "E-ITER-ROLE-UNRESOLVED"
    exit_code = 5

    def wait_text(self) -> str:
        shown = (
            f" The repository's live default branch is {render.fenced(self.default_branch)}; that is a fact, not a role."
            if self.default_branch
            else ""
        )
        return (
            f"Repository {self.repo_key} has no {self.role} branch: no identity file entry, no branches entry in the config.{shown}\n"
            f"DECISION NEEDED: name the {self.role} branch of {self.repo_key} in a branch-role ruling."
        )


def parse_identity_file(text: str, commit: str) -> dict:
    """{"roles": {role: name}, "commit": commit} from the identity file text; a malformed file is refused."""
    try:
        obj = json.loads(text)
        roles = obj["branch_roles"]
        if not isinstance(roles, dict):
            raise TypeError
    except (ValueError, KeyError, TypeError):
        raise BranchError(
            "E-ITER-CONFIG-INVALID",
            "the identity file does not hold a branch_roles object",
        ) from None
    clean = {}
    for role, name in roles.items():
        if role in ROLES and isinstance(name, str) and name:
            clean[role] = name
    return {"roles": clean, "commit": commit}


def resolve(
    repo_key: str,
    role: str,
    identity: dict | None,
    config_branches: dict | None,
    rulings: list[dict] | None,
    default_branch: str | None = None,
) -> Resolved | Unresolved:
    """Resolve one role of one repository. `rulings` are rows of rulings.tsv; only `branch-role` rulings for this key count."""
    if role not in ROLES:
        raise BranchError("E-ITER-CONFIG-INVALID", f"{role!r} is not a branch role")
    if identity is not None and config_branches:
        raise BranchError(
            "E-ITER-CONFIG-INVALID",
            f"repositories[{repo_key}].branches is refused because the repository has an identity file",
        )
    if identity is not None and role in identity.get("roles", {}):
        return Resolved(
            repo_key,
            role,
            identity["roles"][role],
            f"identity-file@{identity.get('commit', 'unknown')}",
        )
    if identity is None and config_branches and role in config_branches:
        return Resolved(repo_key, role, config_branches[role], "config")
    # a later ruling for the same key and role replaces an earlier one only when it names it as superseded; the last row wins
    hit = None
    for r in rulings or []:
        if (
            r.get("kind") == "branch-role"
            and r.get("key") == f"{repo_key}:{role}"
            and r.get("value")
        ):
            hit = r
    if hit is not None:
        return Resolved(repo_key, role, hit["value"], f"ruling:{hit['id']}")
    return Unresolved(repo_key, role, default_branch)


def resolve_all(
    repos: list[dict],
    needed: tuple[str, ...],
    identities: dict,
    rulings: list[dict] | None,
    default_branches: dict | None = None,
) -> tuple[list[Resolved], list[Unresolved]]:
    """Every needed role of every configured repository; the unresolved ones become the one wave 0 wait."""
    done, waits = [], []
    for repo in repos:
        key = repo["key"]
        for role in needed:
            got = resolve(
                key,
                role,
                identities.get(key),
                repo.get("branches"),
                rulings,
                (default_branches or {}).get(key),
            )
            (done if isinstance(got, Resolved) else waits).append(got)
    return done, waits
