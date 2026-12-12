"""iterclick: the driver of the iteration ClickUp skill. Increment C-0, read half: one verb.

    uv run --no-project python "<skill base>/scripts/iterclick.py" probe \
        --config <team file> --out <new folder> [read options]

``probe`` reads from ClickUp and GitHub, and only reads. It records what it saw as scrubbed
fixtures (every id, name, e-mail, url, description and timestamp replaced by a made-up
value, and every string it was not told to keep replaced too) and the facts the design
leaves UNVERIFIED, in ``<out>/recorded/*.json`` and ``<out>/probe-read-facts.json``.

Read options (each names something only the owner can choose; anything not named is
recorded as skipped):
    --parent-task <id>        a parent task that has a closed and an archived subtask
    --closed-subtask <id>     that closed subtask
    --archived-subtask <id>   that archived subtask
    --missing-task <id>       an id that does not exist
    --hidden-task <id>        a task the token cannot see
    --gh-issue <owner>/<repo>#<number>   repeatable; for one issue transferred and one
                              closed as a duplicate

It prints exactly one line, ``ITERCLICK probe <ok|wait|stop> key=value ...`` (with
``code=<E-CLK code>`` when not ok), and never a traceback. Exit codes: 0 done; 2 usage or
config; 3 a read failed; 4 refused by a guard (the token was refused).

Running the live read probe (by the owner only, once): put the ClickUp token in the
environment of that one command (the variable's name is in ``lib/clickup_api.py``), pass the
team file and a new empty output folder, and name the read options above. This build did
not run it: every case of the tests runs on a fake transport and made-up fixtures, so every
UNVERIFIED fact of ``data/api-surface.json`` stays UNVERIFIED until the owner runs it.
"""

import argparse
import json
import re
import stat
import subprocess
import sys
from pathlib import Path

CONFIG_LIMIT_BYTES = 64 * 1024
GH_TIMEOUT_SECONDS = 30
_ID = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
_GH_ISSUE = re.compile(
    r"^(?P<owner>[A-Za-z0-9._-]+)/(?P<repo>[A-Za-z0-9._-]+)#(?P<number>[0-9]{1,10})$"
)
_UUID = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)
_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+$")
_STATE_WORDS = {"open", "closed"}
_STATE_REASONS = {"completed", "not_planned", "duplicate", "reopened", "transferred"}
EXIT = {
    "E-CLK-CONFIG-MISSING": 2,
    "E-CLK-CONFIG-INVALID": 2,
    "E-CLK-NO-TOKEN": 2,
    "E-CLK-AUTH": 4,
    "E-CLK-RATE-LIMITED": 3,
    "E-CLK-READ": 3,
}

# --- the scrub ---------------------------------------------------------------------------

_TIME_BASE = 1_796_000_000_000  # a made-up millisecond timestamp
_KIND_BY_PARENT = {
    "user": "user",
    "creator": "user",
    "assignees": "user",
    "members": "user",
    "watchers": "user",
    "list": "list",
    "folder": "folder",
    "space": "space",
    "teams": "team",
    "team": "team",
    "statuses": "status",
    "status": "status",
    "subtasks": "sub",
    "comments": "comm",
    "tags": "tag",
    "custom_fields": "field",
}
_NAME_KEYS = {
    "name",
    "username",
    "title",
    "text_content",
    "description",
    "markdown_description",
    "comment_text",
}
_REFERENCE_KEYS = {"parent": "task", "top_level_parent": "task", "start_id": "comm"}


class _Scrubber:
    """Replaces every id, name, e-mail, url, description and timestamp by a made-up value.

    Kept as they are: booleans, null, small counts (0 to 999), the ``type`` words and the
    ``status.status`` words. Every other string is replaced as well (default-replace), so a
    real list, folder, tag or custom-field label never reaches a file."""

    def __init__(self):
        self.ids = {}
        self.kinds = {}
        self.texts = {}
        self.times = {}

    def made_up_id(self, real, kind, numeric):
        key = (kind, str(real))
        if key not in self.ids:
            self.kinds[kind] = self.kinds.get(kind, 0) + 1
            n = self.kinds[kind]
            if kind == "uuid":
                self.ids[key] = f"00000000-0000-4000-8000-{n:012d}"
            elif numeric or kind == "user":
                self.ids[key] = str(9000000 + n)
            else:
                self.ids[key] = f"{kind}{n:04d}"
        value = self.ids[key]
        return int(value) if numeric and isinstance(real, int) else value

    def text(self, real, label):
        if real not in self.texts:
            self.texts[real] = f"Example {label} {len(self.texts) + 1}"
        return self.texts[real]

    def timestamp(self, real):
        if real not in self.times:
            self.times[real] = _TIME_BASE + (len(self.times) + 1) * 60_000
        stamp = self.times[real]
        return stamp if isinstance(real, int) else str(stamp)

    @staticmethod
    def id_kind(path):
        key = path[-1]
        if key in _REFERENCE_KEYS:
            return _REFERENCE_KEYS[key]
        if key.endswith("_id") and key[:-3] in _KIND_BY_PARENT:
            return _KIND_BY_PARENT[key[:-3]]
        for ancestor in reversed(path[:-1]):
            if ancestor in _KIND_BY_PARENT:
                return _KIND_BY_PARENT[ancestor]
        return "task"

    def key(self, key):
        text = str(key)
        if _UUID.match(text):
            return self.made_up_id(text, "uuid", False)
        if text.isdigit() and len(text) >= 6:
            return self.made_up_id(text, "key", False)
        return key

    def scrub(self, value, path=()):
        if isinstance(value, dict):
            return {
                self.key(k): self.scrub(v, (*path, str(k))) for k, v in value.items()
            }
        if isinstance(value, list):
            return [self.scrub(item, path) for item in value]
        if value is None or isinstance(value, bool):
            return value
        key = path[-1] if path else ""
        if value == "":
            return value
        if (
            key.startswith("date")
            or key.endswith("_date")
            or key in {"updated", "created", "timestamp"}
        ):
            return self.timestamp(value)
        if isinstance(value, str) and _UUID.match(value):
            return self.made_up_id(value, "uuid", False)
        if key == "id" or key.endswith("_id") or key in _REFERENCE_KEYS:
            kind = self.id_kind(path)
            numeric = isinstance(value, int) or kind == "user"
            return self.made_up_id(value, kind, numeric)
        if isinstance(value, (int, float)):
            return value if isinstance(value, int) and 0 <= value < 1000 else 0
        if key == "type":
            return value
        if key == "status" and len(path) >= 2 and path[-2] in ("status", "statuses"):
            return value
        if _EMAIL.match(value):
            return (
                f"user{self.text(value, 'mail').rsplit(' ', 1)[1].zfill(4)}@example.com"
            )
        if value.startswith(("http://", "https://")):
            return f"https://example.com/{self.text(value, 'url').rsplit(' ', 1)[1]}"
        label = key if key in _NAME_KEYS else "text"
        return self.text(value, label)


# --- the team file -----------------------------------------------------------------------


class _Stop(Exception):
    def __init__(self, code, **fields):
        super().__init__(code)
        self.code = code
        self.fields = fields


def _walk_token_shaped(value, where="$"):
    """Yield the key path of every string value that starts with ``pk_`` (never the value)."""
    if isinstance(value, dict):
        for key, item in value.items():
            yield from _walk_token_shaped(item, f"{where}.{key}")
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from _walk_token_shaped(item, f"{where}[{index}]")
    elif isinstance(value, str) and value.strip().startswith("pk_"):
        yield where


def read_config(path):
    """The few keys the read probe needs from the team file; raises ``_Stop`` otherwise.

    A small private reader: the full team-file loader belongs to a later increment."""
    path = Path(path)
    try:
        info = path.stat()
    except FileNotFoundError:
        raise _Stop("E-CLK-CONFIG-MISSING") from None
    except OSError:
        raise _Stop("E-CLK-CONFIG-INVALID", key="$") from None
    if not stat.S_ISREG(info.st_mode) or info.st_size > CONFIG_LIMIT_BYTES:
        raise _Stop("E-CLK-CONFIG-INVALID", key="$")
    try:
        data = json.loads(path.read_bytes().decode("utf-8"))
    except (OSError, UnicodeDecodeError, ValueError, RecursionError):
        # RecursionError: a file under 64 KB can still nest deeper than the parser allows
        raise _Stop("E-CLK-CONFIG-INVALID", key="$") from None
    if not isinstance(data, dict):
        raise _Stop("E-CLK-CONFIG-INVALID", key="$")
    try:
        token_shaped = next(_walk_token_shaped(data), None)
    except RecursionError:
        raise _Stop("E-CLK-CONFIG-INVALID", key="$") from None
    if token_shaped is not None:
        raise _Stop("E-CLK-CONFIG-INVALID", key=token_shaped)
    config = {}
    for key in ("workspace_id", "list_id"):
        if not isinstance(data.get(key), str) or not _ID.match(data[key]):
            raise _Stop("E-CLK-CONFIG-INVALID", key=key)
        config[key] = data[key]
    if "department" in data:
        department = data["department"]
        if not isinstance(department, dict) or not isinstance(
            department.get("field_id"), str
        ):
            raise _Stop("E-CLK-CONFIG-INVALID", key="department.field_id")
        option = department.get("option_id")
        if option is not None and not isinstance(option, str):
            raise _Stop("E-CLK-CONFIG-INVALID", key="department.option_id")
        config["department"] = {"field_id": department["field_id"], "option_id": option}
    if "status_closed" in data:
        word = data["status_closed"]
        if not isinstance(word, str) or not word.strip() or len(word) > 100:
            raise _Stop("E-CLK-CONFIG-INVALID", key="status_closed")
        config["status_closed"] = word
    return config


# --- the reads ---------------------------------------------------------------------------


def _api():
    """Import ``lib.clickup_api`` with this file's folder first on ``sys.path``, so the
    script runs from any working directory (and under ``python -I``)."""
    here = str(Path(__file__).resolve().parent)
    if sys.path[:1] != [here]:
        sys.path.insert(0, here)
    from lib import clickup_api

    return clickup_api


def _gh_read(runner, owner, repo, number):
    """One read of a GitHub issue through the ``gh`` command; its argv is exactly three
    words and never holds a method or field flag. None on any failure."""
    argv = ["gh", "api", f"repos/{owner}/{repo}/issues/{number}"]
    try:
        done = runner(
            argv,
            capture_output=True,
            text=True,
            timeout=GH_TIMEOUT_SECONDS,
            shell=False,
            check=False,
        )
        if done.returncode != 0:
            return None
        data = json.loads(done.stdout)
    except (OSError, subprocess.SubprocessError, ValueError, AttributeError):
        return None
    return data if isinstance(data, dict) else None


def _stop_for(api, error, step):
    if error.reason == "auth":
        return _Stop("E-CLK-AUTH", step=step)
    if error.reason == "rate_limited":
        return _Stop("E-CLK-RATE-LIMITED", step=step)
    return _Stop("E-CLK-READ", step=step, reason=error.reason)


def run_reads(args, config, client, api, runner):
    """Make every read; return ``(raw answers, facts)``. Raises ``_Stop`` on a failed read."""
    raw = {}
    facts = {"schema": "iteration-clickup-probe-read/1", "skipped": {}}

    def read(step, call, *call_args, **kwargs):
        try:
            return call(*call_args, **kwargs)
        except api.ClickUpError as error:
            raise _stop_for(api, error, step) from None

    raw["user"] = read("user", client.get_user)
    facts["token_user_read"] = True

    listing = read("list", client.get_list, config["list_id"])
    raw["list"] = listing
    statuses = listing.get("statuses") or []
    words = [s.get("status") for s in statuses if isinstance(s, dict)]
    facts["list"] = {
        "status_count": len(words),
        "status_types": sorted(
            {s.get("type") for s in statuses if isinstance(s, dict) and s.get("type")}
        ),
        "status_closed_is_a_status": (
            config["status_closed"] in words
            if "status_closed" in config
            else "not_tested"
        ),
    }

    if args.parent_task:
        parent = read("parent_task", client.get_task, args.parent_task, subtasks=True)
        raw["parent-task"] = parent
        listed = {
            str(s.get("id"))
            for s in parent.get("subtasks") or []
            if isinstance(s, dict)
        }
        named = [args.closed_subtask, args.archived_subtask]
        if all(named):
            facts["include_subtasks_lists_closed_and_archived_subtasks"] = all(
                task_id in listed for task_id in named
            )
        else:
            facts["include_subtasks_lists_closed_and_archived_subtasks"] = "not_tested"
        field = (config.get("department") or {}).get("field_id")
        if field is None:
            facts["department_read_back"] = "not_tested"
        else:
            entries = [
                f
                for f in parent.get("custom_fields") or []
                if isinstance(f, dict) and f.get("id") == field
            ]
            option = config["department"].get("option_id")
            facts["department_read_back"] = {
                "present": bool(entries),
                "matches_option": (
                    str(entries[0].get("value")) == option
                    if entries and option is not None
                    else "not_tested"
                ),
            }
    else:
        facts["include_subtasks_lists_closed_and_archived_subtasks"] = "not_tested"
        facts["department_read_back"] = "not_tested"
        facts["skipped"]["parent_task"] = "not named by the owner"

    for label, task_id in (
        ("missing", args.missing_task),
        ("hidden", args.hidden_task),
    ):
        if not task_id:
            facts[f"{label}_task_answer"] = "not_tested"
            facts["skipped"][f"{label}_task"] = "not named by the owner"
            continue
        try:
            client.get_task(task_id)
            answer = "found"
        except api.ClickUpError as error:
            # only the two answer words of the table are answers; any other reason
            # (a 5xx, a lost connection, a rate limit, an auth refusal) is a failed read
            if error.reason not in ("not_found", "inaccessible"):
                raise _stop_for(api, error, f"{label}_task") from None
            answer = error.reason
        facts[f"{label}_task_answer"] = answer
        raw[f"task-{label}"] = {"answer": answer}

    issues = []
    for number, text in enumerate(args.gh_issue, start=1):
        match = _GH_ISSUE.match(text)
        data = _gh_read(runner, match["owner"], match["repo"], match["number"])
        if data is None:
            issues.append({"read": "failed"})
            continue
        reason = data.get("state_reason")
        repository = str(data.get("repository_url") or "")
        raw[f"github-issue-{number}"] = {
            "state": data.get("state")
            if data.get("state") in _STATE_WORDS
            else "other",
            "state_reason": reason if reason in _STATE_REASONS else None,
            "repository_url": repository,
            "assignees": [
                {"id": (a or {}).get("id")}
                for a in data.get("assignees") or []
                if isinstance(a, dict)
            ],
        }
        issues.append(
            {
                "read": "ok",
                "state": raw[f"github-issue-{number}"]["state"],
                "state_reason": raw[f"github-issue-{number}"]["state_reason"],
                "assignee_count": len(data.get("assignees") or []),
                "in_the_named_repository": repository.endswith(
                    f"/repos/{match['owner']}/{match['repo']}"
                ),
            }
        )
    facts["github_issues"] = issues
    if not args.gh_issue:
        facts["skipped"]["github_issues"] = "none named by the owner"
    return raw, facts


# --- the verb ----------------------------------------------------------------------------


def build_parser():
    parser = argparse.ArgumentParser(
        prog="iterclick.py",
        description="Driver of the iteration ClickUp skill (C-0 read half: probe).",
        allow_abbrev=False,
    )
    verbs = parser.add_subparsers(dest="verb", required=True)
    probe = verbs.add_parser(
        "probe",
        help="read from ClickUp and GitHub; write only scrubbed fixtures",
        allow_abbrev=False,
    )
    probe.add_argument("--config", required=True, help="the team file (JSON)")
    probe.add_argument(
        "--out", required=True, help="a new or empty folder for the fixtures"
    )
    probe.add_argument(
        "--parent-task", help="a parent task with a closed and an archived subtask"
    )
    probe.add_argument("--closed-subtask", help="its closed subtask")
    probe.add_argument("--archived-subtask", help="its archived subtask")
    probe.add_argument("--missing-task", help="a task id that does not exist")
    probe.add_argument("--hidden-task", help="a task id the token cannot see")
    probe.add_argument(
        "--gh-issue",
        action="append",
        default=[],
        metavar="OWNER/REPO#NUMBER",
        help="a GitHub issue to read (repeatable)",
    )
    return parser


def _line(status, **fields):
    parts = ["ITERCLICK", "probe", status]
    parts += [f"{key}={value}" for key, value in fields.items()]
    return " ".join(parts)


def _check_arguments(args):
    for name in (
        "parent_task",
        "closed_subtask",
        "archived_subtask",
        "missing_task",
        "hidden_task",
    ):
        value = getattr(args, name)
        if value is not None and not _ID.match(value):
            raise _Stop("E-CLK-CONFIG-INVALID", key=f"--{name.replace('_', '-')}")
    if args.closed_subtask and args.closed_subtask == args.archived_subtask:
        # one id cannot be both the closed and the archived subtask
        raise _Stop("E-CLK-CONFIG-INVALID", key="--archived-subtask")
    for text in args.gh_issue:
        match = _GH_ISSUE.match(text)
        if not match or {match["owner"], match["repo"]} & {".", ".."}:
            raise _Stop("E-CLK-CONFIG-INVALID", key="--gh-issue")


def _prepare_out(out):
    out = Path(out)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise _Stop("E-CLK-CONFIG-INVALID", key="--out", reason="not_empty")
    return out


def _write(out, raw, facts, api):
    scrubber = _Scrubber()
    files = {
        f"recorded/{name}.json": scrubber.scrub(body) for name, body in raw.items()
    }
    files["probe-read-facts.json"] = facts
    texts = {
        name: json.dumps(body, indent=2, sort_keys=True) + "\n"
        for name, body in files.items()
    }
    for text in texts.values():
        if "pk_" in text or api.holds_token(text):
            raise _Stop("E-CLK-READ", reason="unsafe_output")
    (out / "recorded").mkdir(parents=True, exist_ok=True)
    for name, text in texts.items():
        (out / name).write_text(text, encoding="utf-8")
    return len(files)


def probe(args, transport=None, runner=None):
    """Run the read probe; return the exit code after printing one line."""
    api = _api()
    try:
        _check_arguments(args)
        config = read_config(args.config)
        if not api.token_present():
            raise _Stop("E-CLK-NO-TOKEN")
        out = _prepare_out(args.out)
        client = api.Client(**({"transport": transport} if transport else {}))
        raw, facts = run_reads(args, config, client, api, runner or subprocess.run)
        count = _write(out, raw, facts, api)
    except _Stop as stop:
        fields = {"code": stop.code, **stop.fields}
        print(_line("stop", **fields))
        return EXIT[stop.code] if stop.code in EXIT else 2
    except (
        Exception
    ):  # never a traceback, and nothing the exception holds, on the output
        print(_line("stop", code="E-CLK-READ", reason="unexpected"))
        return 3
    print(
        _line(
            "ok",
            recorded=count,
            subtask_fact=str(
                facts["include_subtasks_lists_closed_and_archived_subtasks"]
            ).lower(),
        )
    )
    return 0


def main(argv=None, transport=None, runner=None):
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exit_:
        return int(exit_.code or 0)
    return probe(args, transport=transport, runner=runner)


if __name__ == "__main__":
    sys.exit(main())
