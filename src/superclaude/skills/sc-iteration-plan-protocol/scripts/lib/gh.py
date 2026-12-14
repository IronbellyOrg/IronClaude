"""Every GitHub call of the skill (design section 8, REQ 7.4). Increment I-1 has read calls only.

Each call carries `--repo <configured owner/name>`, or a `repos/<owner>/<name>/...` path of a configured repository, or the
configured organization and Project number. A read is tried three times, then E-ITER-GH-READ (exit 3) and nothing is written.
A token is never printed. No Orca call. The transport is injectable, so tests use a fake and never reach GitHub.
There is no write call of any kind in this module; the one guarded `Approved` write arrives in increment I-2.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import time
from dataclasses import dataclass

TRIES = 3
TIMEOUT_SECONDS = 60
_TOKEN = re.compile(
    r"(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|(?i:bearer)\s+[A-Za-z0-9._-]{20,})"
)
_PLACEHOLDER = re.compile(r"\{owner\}|\{repo\}|:owner|:repo")
_QUERY_WRITE = re.compile(r"\bmutation\b", re.IGNORECASE)
_NOT_FOUND = re.compile(r"\b404\b|Not Found", re.IGNORECASE)
_API_OK = [re.compile(p) for p in (r"^user$", r"^graphql$", r"^rate_limit$")]


class GhError(Exception):
    def __init__(self, code: str, message: str, exit_code: int):
        self.code = code
        self.message = scrub(message)
        self.exit_code = exit_code
        super().__init__(f"{code}: {self.message}")


def scrub(text: str) -> str:
    return _TOKEN.sub("[token removed]", text or "")


@dataclass
class Result:
    rc: int
    out: str
    err: str = ""


class SubprocessTransport:
    """Runs the real `gh`. Tests never use it: conftest replaces `default_transport`."""

    def run(self, args: list[str]) -> Result:
        exe = shutil.which("gh")
        if exe is None:
            return Result(127, "", "gh is not installed")
        env = {**os.environ, "GH_PROMPT_DISABLED": "1", "NO_COLOR": "1"}
        try:
            p = subprocess.run(
                [exe, *args],
                capture_output=True,
                text=True,
                timeout=TIMEOUT_SECONDS,
                env=env,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return Result(124, "", "gh timed out")
        return Result(p.returncode, p.stdout, p.stderr)


def default_transport():
    return SubprocessTransport()


class Gh:
    """Read-only GitHub access for one team config (a validated config dict from lib/config.py)."""

    def __init__(self, cfg: dict, transport=None, tries: int = TRIES, sleep=time.sleep):
        self.cfg = cfg
        self.org = cfg["organization"]
        self.project = cfg["project_number"]
        self.repos = {r["key"]: r["repo"] for r in cfg["repositories"]}
        self.transport = transport if transport is not None else default_transport()
        self.tries = tries
        self.sleep = sleep

    # ------------------------------------------------------------ what a call may be
    def validate(self, args: list[str]) -> None:
        """Refuse any call that is not a read of the configured organization, repositories or Project."""
        if not args or not all(isinstance(a, str) for a in args):
            raise GhError("E-ITER-CONFIG-INVALID", "an empty or non-text gh call", 2)
        joined = " ".join(args)
        if _PLACEHOLDER.search(joined):
            raise GhError(
                "E-ITER-REPO-REFUSED",
                "a gh call uses the {owner}/{repo} placeholder form",
                4,
            )
        if "://" in joined or "--hostname" in joined or "GH_HOST" in joined:
            raise GhError(
                "E-ITER-REPO-REFUSED",
                "a gh call names a host; only the default GitHub host is used",
                4,
            )
        if "orca" in joined.lower():
            raise GhError(
                "E-ITER-REPO-REFUSED",
                "a gh call names Orca; this skill makes no Orca call",
                4,
            )
        cmd = args[0]
        rest = args[1:]
        if cmd == "api":
            self._validate_api(rest)
        elif cmd == "auth":
            if rest[:1] != ["status"]:
                raise GhError(
                    "E-ITER-REPO-REFUSED", "only `gh auth status` is allowed", 4
                )
        elif cmd in ("issue", "pr"):
            if not rest or rest[0] not in ("list", "view"):
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    f"gh {cmd} {rest[:1]} is not a read this skill makes",
                    4,
                )
            self._need_repo_flag(args)
        elif cmd == "repo":
            if rest[:1] != ["view"]:
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    "only `gh repo view` is allowed (never set-default)",
                    4,
                )
            self._need_repo_flag(args, positional_ok=True)
        elif cmd == "project":
            if not rest or rest[0] not in ("view", "field-list", "item-list"):
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    "only the project read commands are allowed",
                    4,
                )
            self._need_org_and_number(rest)
        else:
            raise GhError(
                "E-ITER-REPO-REFUSED", f"gh {cmd} is not a command this skill uses", 4
            )

    def _repo_values(self, args: list[str]) -> list[str]:
        vals = []
        for i, a in enumerate(args):
            if a in ("--repo", "-R") and i + 1 < len(args):
                vals.append(args[i + 1])
            elif a.startswith("--repo="):
                vals.append(a.split("=", 1)[1])
        return vals

    def _need_repo_flag(self, args: list[str], positional_ok: bool = False) -> None:
        vals = self._repo_values(args)
        if (
            positional_ok
            and not vals
            and len(args) >= 3
            and "/" in args[2]
            and not args[2].startswith("-")
        ):
            vals = [args[2]]
        if len(vals) != 1:
            raise GhError(
                "E-ITER-REPO-REFUSED",
                "a gh call must carry exactly one --repo <configured repository>",
                4,
            )
        if vals[0] not in self.repos.values():
            raise GhError(
                "E-ITER-REPO-REFUSED", f"{vals[0]} is not a configured repository", 4
            )

    def _need_org_and_number(self, rest: list[str]) -> None:
        owners = [
            rest[i + 1]
            for i, a in enumerate(rest)
            if a == "--owner" and i + 1 < len(rest)
        ]
        if owners != [self.org]:
            raise GhError(
                "E-ITER-REPO-REFUSED",
                "a Project call must carry --owner <configured organization>",
                4,
            )
        # the Project number is the argument right after the subcommand; other numbers (`--limit 200`) are not it
        if rest[1:2] != [str(self.project)]:
            raise GhError(
                "E-ITER-REPO-REFUSED",
                "a Project call must name the configured Project number",
                4,
            )

    def _validate_api(self, rest: list[str]) -> None:
        takes_value = {
            "-f",
            "-F",
            "--field",
            "--raw-field",
            "-H",
            "--header",
            "--jq",
            "-q",
            "-t",
            "--template",
            "--cache",
        }
        path, skip = None, False
        for a in rest:
            if skip:
                skip = False
            elif a in takes_value:
                skip = True
            elif not a.startswith("-"):
                path = a
                break
        if path is None:
            raise GhError("E-ITER-REPO-REFUSED", "a gh api call has no path", 4)
        for flag in ("-X", "--method", "--input"):
            if flag in rest or any(a.startswith(flag + "=") for a in rest):
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    f"gh api {flag} is refused: this skill reads only",
                    4,
                )
        # the attached short forms (`-XDELETE`, and clusters such as `-iXPOST`) name the method too
        skip = False
        for flag in rest:
            if skip:
                skip = False
            elif flag in takes_value:
                skip = True
            elif re.match(r"^-[A-Za-z]*X", flag):
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    f"gh api {flag} is refused: this skill reads only",
                    4,
                )
        has_fields = any(
            a in ("-f", "-F", "--field", "--raw-field")
            or a.startswith(("-f", "-F", "--field=", "--raw-field="))
            for a in rest
        )
        bare = path.split("?", 1)[0].strip("/")
        if bare == "graphql":
            for a in rest:
                if _QUERY_WRITE.search(a):
                    raise GhError(
                        "E-ITER-REPO-REFUSED",
                        "a GraphQL query that writes is refused: this skill reads only",
                        4,
                    )
            return
        if has_fields:
            raise GhError(
                "E-ITER-REPO-REFUSED",
                "field flags turn a gh api call into a write; only graphql reads use them",
                4,
            )
        if any(p.match(bare) for p in _API_OK):
            return
        m = re.match(r"^repos/([^/]+)/([^/?]+)(/|$)", bare)
        if m:
            if f"{m.group(1)}/{m.group(2)}" not in self.repos.values():
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    f"{m.group(1)}/{m.group(2)} is not a configured repository",
                    4,
                )
            return
        m = re.match(r"^orgs/([^/]+)(/|$)", bare)
        if m and m.group(1) == self.org:
            return
        raise GhError(
            "E-ITER-REPO-REFUSED", f"gh api {bare} is not a path this skill reads", 4
        )

    # ------------------------------------------------------------ reads
    def read(self, args: list[str], not_found_ok: bool = False) -> str | None:
        """Run one validated read, three tries, then E-ITER-GH-READ (exit 3). Nothing is written.

        With `not_found_ok`, a 404 answer is an answer, not a failure: it returns None at once (a missing file or label)."""
        self.validate(args)
        last = ""
        for attempt in range(self.tries):
            try:
                res = self.transport.run(list(args))
            except Exception as exc:  # a transport that raises counts as a failed try
                last = f"{exc.__class__.__name__}"
            else:
                if res.rc == 0:
                    return res.out
                if not_found_ok and _NOT_FOUND.search(res.err):
                    return None
                last = scrub(
                    res.err.strip().splitlines()[-1]
                    if res.err.strip()
                    else f"exit {res.rc}"
                )
            if attempt + 1 < self.tries:
                self.sleep(min(2**attempt, 4))
        raise GhError(
            "E-ITER-GH-READ",
            f"a GitHub read failed {self.tries} times: gh {args[0]} ({last})",
            3,
        )

    def api_text(self, path: str, *extra: str) -> str:
        return self.read(["api", path, *extra])

    def api_json_optional(self, path: str, paginate: bool = False):
        """The JSON at `path`, or None when GitHub answers 404 (no such file, label or branch). With `paginate`, every page of a list."""
        out = self.read(
            ["api", *(["--paginate", "--slurp"] if paginate else []), path],
            not_found_ok=True,
        )
        data = json.loads(out) if out and out.strip() else None
        if paginate and isinstance(data, list):  # --slurp gives a list of pages
            flat: list = []
            for page in data:
                flat.extend(page if isinstance(page, list) else [page])
            return flat
        return data

    def api_json(self, path: str, paginate: bool = False):
        out = self.read(["api", *(["--paginate", "--slurp"] if paginate else []), path])
        data = json.loads(out) if out.strip() else None
        if paginate and isinstance(data, list):  # --slurp gives a list of pages
            flat = []
            for page in data:
                flat.extend(page if isinstance(page, list) else [page])
            return flat
        return data

    def graphql(self, query: str, **variables) -> dict:
        args = ["api", "graphql", "-f", f"query={query}"]
        for k, v in variables.items():
            args += ["-F" if isinstance(v, (int, bool)) else "-f", f"{k}={v}"]
        return json.loads(self.read(args))

    def login(self) -> str:
        return self.read(["api", "user", "--jq", ".login"]).strip()

    def auth_status(self) -> bool:
        try:
            self.read(["auth", "status"])
            return True
        except GhError:
            return False

    def repo(self, key: str) -> dict:
        return self.api_json(f"repos/{self.repos[key]}")

    def issue(self, key: str, number: int) -> dict:
        return self.api_json(f"repos/{self.repos[key]}/issues/{int(number)}")
