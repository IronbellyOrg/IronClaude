"""Every GitHub call of the skill (design section 8, REQ 7.4).

Each call carries `--repo <configured owner/name>`, or a `repos/<owner>/<name>/...` path of a configured repository, or the
configured organization and Project number. A read is tried three times, then E-ITER-GH-READ (exit 3) and nothing is written.
A token is never printed. No Orca call. The transport is injectable, so tests use a fake and never reach GitHub.
`Gh.read` and `Gh.validate` refuse every write. The writes of increment I-2 are a closed set: `Gh.write` accepts only the named calls of
`write_calls` in `data/release-pieces.json`, each in its one exact form (`validate_write`), tries each once and never retries it.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass, field, replace
from datetime import datetime
from email.utils import parsedate_to_datetime
from pathlib import Path

from . import state

TRIES = 3
TIMEOUT_SECONDS = 60
with open(
    Path(__file__).resolve().parents[2] / "data" / "release-pieces.json",
    encoding="utf-8",
) as _fh:
    WRITE_CALLS = json.load(_fh)["write_calls"]
_ID = re.compile(r"^[A-Za-z0-9_=-]{1,200}$")
_READ_PATH = re.compile(
    r"^repos/([^/]+/[^/]+)/issues/[1-9][0-9]*(/events)?(\?per_page=[0-9]+)?$"
)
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


def _json(text: str):
    """The answer of a read as JSON; anything else is a failed read."""
    try:
        return json.loads(text)
    except ValueError:
        raise GhError("E-ITER-GH-READ", "a GitHub answer is not JSON", 3) from None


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
    """GitHub access for one team config (a validated config dict from lib/config.py): reads by `read`, the closed writes by `write`."""

    def __init__(self, cfg: dict, transport=None, tries: int = TRIES, sleep=time.sleep):
        self.cfg = cfg
        self.org = cfg["organization"]
        self.project = cfg["project_number"]
        self.project_id = None  # the id `apply` resolved live for that organization and number (set_project_id)
        self.trigger_label = (cfg.get("release") or {}).get("trigger_label")
        self.approved_option = (cfg.get("release") or {}).get("approved_option")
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
        if (
            args[0].lower() == "orca"
        ):  # a repository named IronOrca is fine; the Orca command is not
            raise GhError(
                "E-ITER-REPO-REFUSED",
                "a gh call runs Orca; this skill makes no Orca call",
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
        if any(re.match(r"-(?:[A-Za-z]+R|R.)", a) for a in args):
            raise GhError(
                "E-ITER-REPO-REFUSED",
                "a glued or grouped -R is refused: give --repo <configured repository>",
                4,
            )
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
            # -X may be glued to its value or grouped behind -i (`-iXDELETE`)
            glued = flag == "-X" and any(re.match(r"-i*X", a) for a in rest)
            if glued or flag in rest or any(a.startswith(flag + "=") for a in rest):
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    f"gh api {flag} is refused: this skill reads only",
                    4,
                )
        has_fields = any(
            a in ("--field", "--raw-field")
            or a.startswith(("--field=", "--raw-field="))
            or re.match(r"-i*[fF]", a)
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
        data = _json(out) if out and out.strip() else None
        if paginate and isinstance(data, list):  # --slurp gives a list of pages
            flat: list = []
            for page in data:
                flat.extend(page if isinstance(page, list) else [page])
            return flat
        return data

    def api_json(self, path: str, paginate: bool = False):
        out = self.read(["api", *(["--paginate", "--slurp"] if paginate else []), path])
        data = _json(out) if out.strip() else None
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
        return _json(self.read(args))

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

    def read_with_date(self, path: str):
        """(the parsed body, the `Date` header of the answer as an aware datetime) of one read of an issue or its events.

        The headers are asked for with -i. `apply` measures the whole second that must pass after a label by GitHub's clock, not the local one."""
        m = _READ_PATH.match(path)
        if not m or m.group(1) not in self.repos.values():
            raise GhError(
                "E-ITER-REPO-REFUSED",
                f"{path} is not an issue or an issue's events of a configured repository",
                4,
            )
        out = self.read(["api", "-i", path])
        parts = re.split(r"\r?\n\r?\n", out, maxsplit=1)
        head, body = parts[0], (parts[1] if len(parts) > 1 else "")
        date = re.search(r"^date:\s*(.+?)\s*$", head, re.IGNORECASE | re.MULTILINE)
        if not date:
            raise GhError("E-ITER-GH-READ", "the answer has no Date header", 3)
        return (_json(body) if body.strip() else None), parsedate_to_datetime(
            date.group(1)
        )

    # ------------------------------------------------------------ the closed writes
    def set_project_id(self, project_id: str) -> None:
        """The id of the configured Project, resolved live by `apply`; an item edit is refused for any other."""
        self.project_id = project_id

    def validate_write(
        self, args: list[str], tmp_dir=None, must_exist: bool = True
    ) -> str:
        """The name (a key of `write_calls`) of the one closed write that `args` is exactly, else E-ITER-REPO-REFUSED (exit 4).

        `must_exist=False` leaves out the check that the input file is already there: `write` uses it before it writes that file."""

        def refuse(why: str):
            raise GhError("E-ITER-REPO-REFUSED", f"a write call is refused: {why}", 4)

        if not args or not all(isinstance(a, str) for a in args):
            refuse("empty or not text")
        joined = " ".join(args)
        if _PLACEHOLDER.search(joined) or "--hostname" in joined or "GH_HOST" in joined:
            refuse("a placeholder or a host")
        if args[0].lower() == "orca":
            refuse("this skill makes no Orca call")
        if args[0] == "project":
            return self._validate_project_write(args, refuse)
        if (
            args[0] != "api"
            or len(args) != 6
            or args[1] != "-X"
            or args[4] != "--input"
        ):
            refuse("only the closed Project and issue writes are allowed")
        method, path, file = args[2], args[3], args[5]
        for name, entry in WRITE_CALLS.items():
            if "path" not in entry or entry["method"] != method:
                continue
            pattern = re.escape(entry["path"]).replace(
                r"\{repo\}", r"(?P<repo>[^/]+/[^/]+)"
            )
            m = re.fullmatch(pattern.replace(r"\{n\}", r"(?P<n>[1-9][0-9]*)"), path)
            if m:
                break
        else:
            refuse("the method and path are not one of the closed writes")
        if m.group("repo") not in self.repos.values():
            refuse(f"{m.group('repo')} is not a configured repository")
        if tmp_dir is None or os.path.islink(file):
            refuse("the input file must be a plain file in the run's tmp folder")
        if must_exist and not os.path.isfile(file):
            refuse("the input file must be a plain file in the run's tmp folder")
        if os.path.realpath(os.path.dirname(file)) != os.path.realpath(tmp_dir):
            refuse("the input file must sit directly in the run's tmp folder")
        return name

    def _validate_project_write(self, args: list[str], refuse) -> str:
        if args[1:2] == ["item-add"]:
            url = args[6] if len(args) == 7 else ""
            m = re.fullmatch(
                r"https://github\.com/([^/]+/[^/]+)/issues/[1-9][0-9]*", url
            )
            if args[:6] != [
                "project",
                "item-add",
                str(self.project),
                "--owner",
                self.org,
                "--url",
            ] or not (m and m.group(1) in self.repos.values()):
                refuse(
                    "an item add names the configured organization, Project and a configured issue"
                )
            return "board-add"
        if args[1:2] == ["item-edit"]:
            ok = (
                len(args) == 10
                and args[2] == "--id"
                and args[4] == "--project-id"
                and args[6] == "--field-id"
                and args[8] in ("--iteration-id", "--single-select-option-id")
                and all(_ID.match(args[i]) for i in (3, 5, 7, 9))
            )
            if not ok:
                refuse(
                    "an item edit has exactly an item, a Project, a field and one value"
                )
            if self.project_id is None or args[5] != self.project_id:
                refuse("an item edit names another Project than the configured one")
            return "item-edit"
        refuse("only an item add and an item edit are allowed")

    def build_write(
        self,
        call: str,
        *,
        url=None,
        item_id=None,
        project_id=None,
        field_id=None,
        iteration_id=None,
        option_id=None,
        repo=None,
        number=None,
        body=None,
        tmp_dir=None,
    ) -> tuple[list[str], str | None]:
        """(the arguments, the input text) of one closed write, ready for `write`. It writes nothing."""
        if call == "board-add":
            return [
                "project",
                "item-add",
                str(self.project),
                "--owner",
                self.org,
                "--url",
                str(url),
            ], None
        if call == "item-edit":
            flag, value = (
                ("--iteration-id", iteration_id)
                if iteration_id
                else ("--single-select-option-id", option_id)
            )
            return [
                "project",
                "item-edit",
                "--id",
                str(item_id),
                "--project-id",
                str(project_id),
                "--field-id",
                str(field_id),
                flag,
                str(value),
            ], None
        if call in WRITE_CALLS and "path" in WRITE_CALLS[call]:
            if repo not in self.repos.values() or tmp_dir is None:
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    "a write call needs a configured repository and the run's tmp folder",
                    4,
                )
            n = int(number)
            file = Path(tmp_dir) / f"{call}-{repo.replace('/', '_')}-{n}.json"
            entry = WRITE_CALLS[call]
            return [
                "api",
                "-X",
                entry["method"],
                entry["path"].format(repo=repo, n=n),
                "--input",
                str(file),
            ], json.dumps(body or {})
        raise GhError(
            "E-ITER-REPO-REFUSED", f"{call!r} is not one of the closed writes", 4
        )

    def write(
        self, call_name: str, args: list[str], input_text=None, tmp_dir=None
    ) -> Result:
        """One closed write, tried once and never retried: the caller reads the value again and decides (design section 11).

        `args` must be exactly the call `call_name` names. An API write also needs `input_text`, which is written to the file args[5] (mode 0600, directly in `tmp_dir`) before the call.
        Returns the transport's Result with any token removed from its text; a transport that raises gives rc 125."""
        entry = WRITE_CALLS.get(call_name)
        if entry is None:
            raise GhError(
                "E-ITER-REPO-REFUSED",
                f"{call_name!r} is not one of the closed writes",
                4,
            )
        if (
            call_name == "approved"
        ):  # the one write that starts agents: only set_approved() may make it, with its one body
            if sys._getframe(1).f_code is not set_approved.__code__:
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    "the Approved write is made by set_approved() and by nothing else",
                    4,
                )
            try:
                items = json.loads(input_text or "")["issue_field_values"]
            except (ValueError, KeyError, TypeError):
                items = None
            if (
                not isinstance(items, list)
                or len(items) != 1
                or not isinstance(items[0], dict)
                or set(items[0]) != {"field_id", "value"}
                or items[0]["value"] != self.approved_option
                or not self.approved_option
            ):
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    "the Approved write sets the one configured Approved option and nothing else",
                    4,
                )
        if "path" in entry:
            if input_text is None or tmp_dir is None:
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    "an API write needs its input text and the run's tmp folder",
                    4,
                )
            if self.validate_write(args, tmp_dir, must_exist=False) != call_name:
                raise GhError(
                    "E-ITER-REPO-REFUSED",
                    f"the arguments are not a {call_name} call",
                    4,
                )
            if call_name == "trigger-label":
                try:
                    labels = json.loads(input_text).get("labels")
                except (ValueError, AttributeError):
                    labels = None
                if not self.trigger_label or labels != [self.trigger_label]:
                    raise GhError(
                        "E-ITER-REPO-REFUSED",
                        "the label write adds the configured trigger label and nothing else",
                        4,
                    )
            file = Path(args[5])
            state.write_file(file, input_text)
            os.chmod(file, 0o600)
        if self.validate_write(args, tmp_dir) != call_name:
            raise GhError(
                "E-ITER-REPO-REFUSED", f"the arguments are not a {call_name} call", 4
            )
        try:
            res = self.transport.run(list(args))
        except Exception as exc:  # a transport that raises is a failed write: the caller reads the value again
            return Result(125, "", exc.__class__.__name__)
        return Result(res.rc, scrub(res.out), scrub(res.err))


# ---------------------------------------------------------------- the Approved write and its guard (design section 11.1 and 11.2)
@dataclass
class ApprovedCtx:
    """What the guard reads, all of it made by reads just before the call: `apply` builds it, this module only judges it."""

    login: str  # the authenticated account
    writer_login: str  # the config's writer
    writer_role: str  # the role of the writer's person: it must be `approver`
    writer_person: str
    owner_person: str  # the story's owner
    owner_login: str
    plan_code: str  # the plan code now
    approval: dict | None  # the row of approvals.tsv the run writes under
    kind_on: bool  # the config switches the kind on
    story_rows: list = field(
        default_factory=list
    )  # the story's other plan rows (action id, kind, blocks approved)
    states: dict = field(
        default_factory=dict
    )  # action id -> the last outcome in apply-log.tsv
    approved_value: str = (
        "unknown"  # the issue's Approved value read now: empty, a value, or `unknown`
    )
    label_time: datetime | None = (
        None  # the latest `labeled` event of the trigger label, GitHub's clock
    )
    clock: datetime | None = (
        None  # the Date header of the fresh events read, GitHub's clock
    )
    open_blockers: list = field(default_factory=list)
    hard_prereqs: list = field(default_factory=list)  # "KEY:open" or "KEY:closed"
    blocker_read: str = "unknown"
    assignees: list = field(
        default_factory=list
    )  # the logins read just before the call
    repo: str = ""
    number: int = 0
    field_id: str = ""


def approved_refusals(ctx: ApprovedCtx) -> list:
    """Every reason the Approved write must not be made, as (error code, reason) in the order of the guard; an empty list means every condition holds.

    The account and the approval come first (E-ITER-WRITER, E-ITER-NOT-APPROVED), then conditions (a) to (g) (E-ITER-WRITE-FAILED).
    Pure: it reads nothing and writes nothing."""
    out = []
    if (ctx.login or "").lower() != (ctx.writer_login or "").lower():
        out.append(
            ("E-ITER-WRITER", "the authenticated account is not the configured writer")
        )
    if ctx.writer_role != "approver":
        out.append(("E-ITER-WRITER", "the writer's person is not the approver"))
    if ctx.approval is None:
        out.append(("E-ITER-NOT-APPROVED", "no approval is recorded for this run"))
    elif ctx.approval.get("plan_code") != ctx.plan_code:
        out.append(
            ("E-ITER-NOT-APPROVED", "the approval was given for another plan code")
        )
    for row in ctx.story_rows:  # (a)
        st = ctx.states.get(row["action id"])
        if st in ("written", "already-correct"):
            continue
        if st == "left-alone" and row.get("blocks approved") == "no":
            continue
        out.append(
            (
                "E-ITER-WRITE-FAILED",
                f"(a) the {row['kind']} row is {st or 'not run'}, not written, already correct or a left-alone row that does not block",
            )
        )
    if ctx.label_time is None or ctx.clock is None:  # (b)
        out.append(
            (
                "E-ITER-WRITE-FAILED",
                "(b) the time of the trigger label's event or GitHub's clock is not known",
            )
        )
    elif int(ctx.clock.timestamp()) - int(ctx.label_time.timestamp()) < 1:
        out.append(
            (
                "E-ITER-WRITE-FAILED",
                "(b) less than a whole second has passed since the trigger label was added",
            )
        )
    if ctx.approved_value != "":  # (c)
        out.append(
            (
                "E-ITER-WRITE-FAILED",
                "(c) the approval of the issue cannot be read, so it counts as approved"
                if ctx.approved_value == "unknown"
                else "(c) the issue is already approved",
            )
        )
    if ctx.owner_person == ctx.writer_person:
        out.append(
            (
                "E-ITER-WRITE-FAILED",
                "(d) the story's owner is the writer, who cannot approve their own story",
            )
        )
    if not ctx.kind_on:  # (e)
        out.append(
            ("E-ITER-WRITE-FAILED", "(e) the config switches the approved kind off")
        )
    opens = [x for x in ctx.hard_prereqs if x.endswith(":open")]  # (f)
    if ctx.open_blockers:
        out.append(("E-ITER-WRITE-FAILED", "(f) the issue has an open blocker"))
    if opens:
        out.append(
            (
                "E-ITER-WRITE-FAILED",
                f"(f) a hard prerequisite is open: {opens[0].split(':')[0]}",
            )
        )
    if ctx.blocker_read != "ok":
        out.append(("E-ITER-WRITE-FAILED", "(f) the blocker read did not succeed"))
    if sorted(a.lower() for a in ctx.assignees) != [ctx.owner_login.lower()]:  # (g)
        out.append(
            (
                "E-ITER-WRITE-FAILED",
                "(g) the assignees are not exactly the story's owner",
            )
        )
    return out


def set_approved(g: Gh, ctx: ApprovedCtx, tmp_dir) -> Result:
    """The skill's only Approved mutation: one POST to issue-field-values, made after the account is read again and every condition holds.

    A refused write raises GhError (the caller logs the row `failed` with its code and reason) and no call is made. On success the
    transport's Result comes back and the caller reads the value from the issue again."""
    ctx = replace(ctx, login=g.login())
    refusals = approved_refusals(ctx)
    if refusals:
        code, reason = refusals[0]
        raise GhError(code, reason, 4 if code != "E-ITER-WRITE-FAILED" else 1)
    body = {
        "issue_field_values": [{"field_id": ctx.field_id, "value": g.approved_option}]
    }
    args, text = g.build_write(
        "approved", repo=ctx.repo, number=ctx.number, body=body, tmp_dir=tmp_dir
    )
    return g.write("approved", args, text, tmp_dir)
