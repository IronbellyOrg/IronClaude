"""iterclick: the driver of the iteration ClickUp skill.

Two parts. The verb framework (below ``probe``) is shared by the nine verbs of the run
(``intake``, ``import``, ``resume``, ``read``, ``derive``, ``texts``, ``preview``,
``status``, ``finish``): one parser, one registry ``VERBS`` that maps a verb word to its
handler, the one ``ITERCLICK`` line, the run lock, the record, the result block, the
contract of a ``--plan-run`` start and the exit codes. Each later increment adds its
handler to ``VERBS`` and touches nothing else. No verb of this increment writes to
ClickUp: ``Context.client`` never passes a write entry to the client.

The C-0 read half, ``probe``, is a verb of its own and is described next.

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
import os
import re
import stat
import subprocess
import sys
import time
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

# this file's folder goes first on sys.path so the script runs from any working directory
# (and under ``python -I``); every ``lib`` import of this skill sits here, never in a function
_HERE = str(Path(__file__).resolve().parent)
if sys.path[:1] != [_HERE]:
    sys.path.insert(0, _HERE)
from lib import (  # noqa: E402
    approvals,
    clickup_api,
    gh_read,
    inputs,
    journal,
    rollover,
    state,
    texts,
)
from lib import config as team_config  # noqa: E402
from lib import preview as previews  # noqa: E402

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
    """A stop or a wait: a closed ``E-CLK`` code and the ``key=value`` fields of its line.

    ``detail`` and ``message`` carry what a typed error held (never printed on the line)."""

    def __init__(self, code, **fields):
        super().__init__(code)
        self.code = code
        self.fields = fields
        self.detail = None
        self.message = None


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
    """The module ``lib.clickup_api``, imported at the top of this file."""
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


def _who_flags(parser):
    """The flags that carry the person's quoted words (a ruling given with a start, or a take-over)."""
    parser.add_argument("--source", help="the person's quoted words")
    parser.add_argument("--by", help="the person id of who said them")
    parser.add_argument("--channel", choices=("chat", "relay"))
    parser.add_argument("--relayed-by", help="the coordinator's name, for a relay")
    parser.add_argument("--at", help="the time the words were said")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="iterclick.py",
        description="Driver of the iteration ClickUp skill: the nine verbs of a run and probe.",
        allow_abbrev=False,
    )
    verbs = parser.add_subparsers(dest="verb", required=True)
    parser.verb_parsers = {}

    def add(name, help_text):
        sub = verbs.add_parser(name, help=help_text, allow_abbrev=False)
        parser.verb_parsers[name] = sub
        return sub

    intake = add("intake", "S0: check the inputs and make the run folder")
    intake.add_argument(
        "--plan-run", required=True, help="absolute planning run folder"
    )
    intake.add_argument("--iteration", required=True, help="the iteration id")
    intake.add_argument("--previous", help="absolute previous handoff folder, or none")
    intake.add_argument("--config", help="the team file")
    intake.add_argument("--ruling", help="the iteration-key line the person gave")
    _who_flags(intake)
    resume = add("resume", "continue a run at its first unfinished or stale step")
    resume.add_argument("--run-id", required=True)
    resume.add_argument("--config", help="the team file the run started with")
    resume.add_argument("--refresh", action="store_true", help="take new live reads")
    resume.add_argument("--take-over", action="store_true", help="take both locks over")
    _who_flags(resume)
    status = add("status", "reread live state and write a status file")
    status.add_argument("--run-id", required=True)
    status.add_argument("--config", help="the team file the run started with")
    for name, step in (
        ("import", "S0"),
        ("read", "S1"),
        ("derive", "S2"),
        ("texts", "S3"),
        ("preview", "S4"),
        ("finish", "S9"),
    ):
        sub = add(name, f"{step}: the {name} verb")
        sub.add_argument("--run", required=True, help="the run folder")
    texts = parser.verb_parsers["texts"]
    mode = texts.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--prepare", action="store_true", help="write the prompt and stub"
    )
    mode.add_argument("--check", action="store_true", help="check the filled stub")
    texts.add_argument("--retry", action="store_true", help="a replacement job")
    probe = add("probe", "read from ClickUp and GitHub; write only scrubbed fixtures")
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


# --- the verb framework ------------------------------------------------------------------

_CODES = {
    c["code"]: c
    for c in json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text(encoding="utf-8")
    )["codes"]
}
COMMAND = "/sc:iteration-clickup"
# Verb word -> handler(ctx). A handler returns a dict (the fields of its ``ok`` line) or raises
# ``_Stop(code, **fields)`` to stop or wait. A later increment adds its verb here and nothing else.
VERBS = {}
# The verbs that print the result block when they end well (every stop and wait prints it).
BLOCK_ON_OK = ("finish", "status")
# The verbs that end an invocation: they release the run lock they hold (a stop releases it too).
TERMINAL = ("finish", "status")
# The verbs that change nothing in the run folder but their own report: no record line, no state.json entry, no result.md.
READ_ONLY = ("status",)
# Stops that a person fixes and then continues with ``--resume`` (the rest start a new run).
RESUMABLE = frozenset(
    {
        "E-CLK-RATE-LIMITED",
        "E-CLK-READ",
        "E-CLK-WORKER-STALLED",
        "E-CLK-TEXT-CHECK",
        "E-CLK-AMBIGUOUS",
    }
)
# What a handler may set in ``ctx.values``: the keys of the result block.
BLOCK_KEYS = (
    "outcome",
    "step",
    "preview",
    "codes",
    "counts",
    "waits",
    "escalations",
    "next",
)


def register(word):
    """Decorator: ``@register("read")`` puts a handler in ``VERBS``."""

    def put(handler):
        VERBS[word] = handler
        return handler

    return put


class Context:
    """What one verb run knows: its arguments, the injected pieces and the run folder and lock it holds.

    A handler reads ``args``, makes reads through ``client()``, takes the run lock with ``take_lock`` when it is the
    first verb of an invocation (``intake``, ``resume`` and ``status`` make or find their run folder themselves; the
    verbs with ``--run`` are attached and locked before they start), lists the files it read and wrote in ``inputs``
    and ``outputs`` (paths under the run folder; their SHA-256 go to ``state.json``), and sets keys of ``values`` that
    the result block takes over. ``line_status`` and ``exit_code`` let an ``ok`` verb end as a wait or exit non-zero.
    """

    def __init__(
        self, args, transport, runner, now, sleep, clock, env, home, project_root
    ):
        self.args = args
        self.verb = args.verb
        self.transport = transport
        self.runner = runner
        self.now = now
        self.sleep = sleep
        self.clock = clock
        self.env = env
        self.home = home
        self.project_root = project_root
        self.run_dir = None
        self.run_id = None
        self.form = "plan-run" if args.verb == "intake" else None
        self.lock = None
        self.inputs = []
        self.outputs = []
        self.values = {}
        self.line_status = "ok"
        self.exit_code = 0
        # None: the step ends when the verb ends ``ok``. A verb that ends ``ok`` before its step is done (``texts
        # --prepare``, a first ``texts --check`` that gives blocks back) sets False.
        self.step_ended = None
        # one-line remarks the verb makes: ``notes`` go after the block in ``result.md`` (``finish`` only), ``note`` is the
        # word group the verb's record line carries when it ends well
        self.notes = []
        self.note = None

    def utcnow(self):
        return datetime.fromtimestamp(self.now(), timezone.utc)

    def client(self):
        """A ClickUp client with the injected time pieces and no write entry: it can only read."""
        kwargs = {"sleep": self.sleep, "clock": self.clock, "now": self.now}
        if self.transport is not None:
            kwargs["transport"] = self.transport
        return clickup_api.Client(**kwargs)

    def attach(self, run_dir):
        self.run_dir = Path(os.path.abspath(run_dir))
        current = state.read_state(self.run_dir)
        self.run_id = current.get("run")
        self.form = self.form or current.get("form")

    def take_lock(self, run_dir, form):
        """Attach the run folder and take ``run.lock`` as the first verb of an invocation of this ``form``."""
        run_dir = Path(os.path.abspath(run_dir))
        owner = {
            "run": state.read_state(run_dir).get("run"),
            "verb": self.verb,
            "form": form,
            **({"session": _session(self.env)} if _session(self.env) else {}),
        }
        # a verb that cannot take the lock is not attached: it writes nothing in the run it does not hold
        self.lock = state.lock(run_dir / "run.lock", owner)
        self.form = form
        self.attach(run_dir)

    def start_flags(self):
        """``plan_run``, ``iteration``, ``previous`` and ``config`` of the start: the flags of ``intake``, else the
        run's ``facts.json``."""
        if self.verb == "intake":
            names = ("plan_run", "iteration", "previous", "config")
            return {name: getattr(self.args, name, None) for name in names}
        try:
            facts = json.loads((self.run_dir / "facts.json").read_text("utf-8"))
            flags = facts["flags"]
        except (AttributeError, OSError, ValueError, KeyError, TypeError):
            return {}
        return flags if isinstance(flags, dict) else {}


def _value(value):
    if value is None:
        return "none"
    if isinstance(value, bool):
        return str(value).lower()
    return re.sub(r"\s+", "_", str(value).strip()) or "none"


def _verb_line(verb, status, fields):
    parts = ["ITERCLICK", verb, status]
    parts += [f"{key}={_value(value)}" for key, value in fields.items()]
    return " ".join(parts)


def _iso(epoch):
    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _as_stop(error, verb):
    """The ``_Stop`` a typed error stands for, or None when the error is not one this skill names."""
    if isinstance(error, _Stop):
        return error
    if isinstance(error, state.StateError):
        stop = _Stop(
            error.code, **({"iteration": error.iteration} if error.iteration else {})
        )
        stop.detail, stop.message = error.detail, error.message
        return stop
    if isinstance(error, team_config.ConfigError):
        return _Stop(error.code, key=error.key_path)
    if isinstance(error, inputs.InputError):
        return _Stop(error.code, detail=error.detail)
    if isinstance(error, clickup_api.ClickUpError) and error.reason != "not_allowed":
        stop = _stop_for(clickup_api, error, verb)
        if error.retry_at:
            stop.fields["retry_after"] = _iso(error.retry_at)
        return stop
    return None


def _session(env):
    """The word that names this person's Claude Code session (its ``CLAUDE_CODE_SESSION_ID``), or None when the
    environment has none. The verbs of one run are separate processes of one session, so the session word is what
    tells the later verbs of a run from another session's verbs.

    shortcut: with no session word on either side the lock cannot tell sessions apart and is adopted as before; upgrade
    when every host this skill runs on sets one."""
    word = (env.get("CLAUDE_CODE_SESSION_ID") or "").strip()
    return word or None


def _prepare(ctx):
    """Attach a verb that names its run folder, and take ``run.lock`` when no verb of this invocation holds it.

    First, refuse typed words that hold the ClickUp token: ``--source`` and ``--ruling`` are written to the run record,
    the journal and ``iterations.jsonl`` as given, so the token must never get that far."""
    for name in ("source", "ruling"):
        typed = getattr(ctx.args, name, None)
        if isinstance(typed, str) and clickup_api.holds_token(typed):
            raise _Stop("E-CLK-APPROVAL-REFUSED")
    run = getattr(ctx.args, "run", None)
    if run is None:
        return
    run_dir = Path(os.path.abspath(run))
    if not (run_dir / "state.json").is_file():
        raise _Stop("E-CLK-RUN-NOT-FOUND")
    held = state.held_lock(run_dir / "run.lock")
    if held is None:
        ctx.take_lock(run_dir, state.read_state(run_dir).get("form") or "resume")
    else:
        # the lock is the earlier verbs' of this session, or another session's: only the first is adopted
        if held.get("session") != _session(ctx.env):
            raise state.StateError(
                state.RUN_LOCKED,
                f"{run_dir / 'run.lock'} is held by verb {held.get('verb')} of run {held.get('run')} "
                f"on {held.get('host')} since {held.get('started')}",
                detail={"held": held},
            )
        ctx.attach(run_dir)
        ctx.lock = held
        ctx.form = held.get("form") or ctx.form
    if ctx.verb != "finish":  # finish refuses a blocked run itself, after its cleanup
        refuse_if_blocked(ctx)


def refuse_if_blocked(ctx):
    """A run that ``texts --check`` found changed under it (``state.json`` key ``blocked``) refuses every later verb.

    The person reinstalls and starts a new run, so the ``next`` of the block is the start command, never ``--resume``."""
    blocked = state.read_state(ctx.run_dir).get("blocked")
    if isinstance(blocked, dict) and blocked.get("code") in _CODES:
        ctx.values["next"] = _command(ctx)
        cause = blocked.get("cause")
        raise _Stop(blocked["code"], **({"cause": cause} if cause else {}))


def _execute(ctx):
    """Run the handler; return ``(status, stop, fields)``. Every exception ends here: no traceback leaves."""
    try:
        _prepare(ctx)
        fields = VERBS[ctx.verb](ctx) or {}
        if not isinstance(fields, dict):
            raise TypeError("a handler returns a dict")
        return ctx.line_status, None, fields
    except Exception as error:
        try:
            stop = _as_stop(error, ctx.verb)
        except (
            Exception
        ):  # a typed error that cannot be turned into its stop is unexpected
            stop = None
        if stop is None or stop.code not in _CODES:
            return "stop", _Stop(None, reason="unexpected"), {}
        kind = _CODES[stop.code]["kind"]
        return ("wait" if kind == "wait" else "stop"), stop, {}


def _command(ctx):
    """The ``--plan-run`` command of this run's start, or None when its flags are not known."""
    flags = ctx.start_flags()
    if not (flags.get("plan_run") and flags.get("iteration")):
        return None
    parts = [
        COMMAND,
        "--plan-run",
        flags["plan_run"],
        "--iteration",
        flags["iteration"],
    ]
    if flags.get("previous"):
        parts += ["--previous", flags["previous"]]
    if flags.get("config"):
        parts += ["--config", flags["config"]]
    return " ".join(parts)


def _resume_command(ctx):
    config = getattr(ctx.args, "config", None) or ctx.start_flags().get("config")
    return f"{COMMAND} --resume {ctx.run_id}" + (
        f" --config {config}" if config else ""
    )


def _next(ctx, code):
    if code in RESUMABLE and ctx.run_id:
        return _resume_command(ctx)
    return _command(ctx)


def _values(ctx, status, stop):
    """The values of the result block: what the run folder records, then what the stop means, then the handler's own."""
    code = stop.code if stop else None
    current = state.read_state(ctx.run_dir) if ctx.run_dir is not None else None
    steps = (current or {}).get("steps", {})
    ended = [s for s in state.STEPS if steps.get(s, {}).get("ended")]
    codes = {}
    for key in state.CODE_KEYS:
        entry = ((current or {}).get("codes") or {}).get(key)
        codes[key] = entry.get("code") if isinstance(entry, dict) else None
    preview = ctx.run_dir / "preview.md" if ctx.run_dir is not None else None
    values = {
        "run": ctx.run_id,
        "step": ended[-1] if ended else None,
        "preview": str(preview) if preview is not None and preview.is_file() else None,
        "codes": codes,
        "counts": {},
        "waits": [],
        "escalations": [],
        "stop": code,
        "next": None,
    }
    if status != "ok":
        values["outcome"] = "skipped" if code in state.SKIPPED_REASONS else "stopped"
        values["next"] = _next(ctx, code)
    if code == state.ITERATION_KEY:
        ruling = (stop.detail or {}).get("ruling")
        said = (
            stop.message or "The iteration key is bound to another iteration"
        ).rstrip(".")
        values["waits"] = ["iteration-key ruling"]
        values["escalations"] = [
            f"{said}. To bind this iteration to that key, send the line: {ruling}"
            if ruling
            else said
        ]
        if ruling and _command(ctx):
            values["next"] = f'{_command(ctx)} with the line "{ruling}"'
    values.update({k: v for k, v in ctx.values.items() if k in BLOCK_KEYS})
    if "outcome" not in values:
        raise ValueError("a verb that prints the result block sets its outcome")
    return values


def _write_contract(ctx, values):
    flags = ctx.start_flags()
    plan_run = flags.get("plan_run")
    if not plan_run or not Path(plan_run).is_dir():
        return  # no planning folder: nothing can be written and the caller sees no contract
    report = None
    if values["stop"] != state.ITERATION_KEY:
        if values["preview"]:
            report = values["preview"]
        elif ctx.run_dir is not None and (ctx.run_dir / "result.md").is_file():
            report = str(ctx.run_dir / "result.md")
    full = dict(
        values, command=_command(ctx), report_path=report
    )  # intake: flags known
    try:
        state.write_contract(plan_run, state.contract_text(full))
    except state.StateError:
        pass  # the planning folder cannot be written: the caller sees no contract and says so


def _release(ctx, status):
    if ctx.lock is not None and (status != "ok" or ctx.verb in TERMINAL):
        held, ctx.lock = (
            ctx.lock,
            None,
        )  # cleared first: a failed release is never tried twice
        try:
            state.release(ctx.run_dir / "run.lock", held)
        except (OSError, state.StateError):
            pass  # the lock stays on disk; the next invocation reports it as held


def _conclude(ctx, status, stop, fields):
    """Record, write ``result.md`` and the contract, release the lock; return ``(line, block, exit code)``."""
    code = stop.code if stop else None
    if stop is None:
        shown, exit_code = fields, ctx.exit_code
    else:
        shown = ({"code": code} if code else {}) | stop.fields
        exit_code = (_CODES[code]["exit"] or 2) if code else 1
    if ctx.run_dir is not None and ctx.verb not in READ_ONLY:
        step = state.STEP_OF.get(ctx.verb)
        stopped = (
            {
                "code": code,
                "step": step,
                "retry_after": stop.fields.get("retry_after"),
                **({} if code else {"reason": "unexpected"}),
            }
            if stop
            else None
        )
        note = (
            ctx.note
            if stop is None
            else (f"code={code}" if code else "reason=unexpected")
        )
        state.record(
            ctx.run_dir,
            ctx.verb,
            ctx.inputs,
            ctx.outputs,
            "ok" if stop is None else status,
            ended=ctx.step_ended if stop is None else None,
            note=note,
            stop=stopped,
        )
    line = _verb_line(ctx.verb, status, shown)
    block = ""
    if status != "ok" or ctx.verb in BLOCK_ON_OK:
        values = _values(ctx, status, stop)
        block = state.result_block(values)
        if clickup_api.holds_token(line + block + "\n".join(ctx.notes)):
            raise ValueError("the output holds the token")
        if ctx.run_dir is not None and ctx.verb not in READ_ONLY:
            state.write_result(ctx.run_dir, values, ctx.notes)
        if ctx.form == "plan-run" and (status != "ok" or ctx.verb == "finish"):
            _write_contract(ctx, values)
    _release(ctx, status)
    return line, block, exit_code


def _unexpected(ctx):
    """Conclude a verb whose own ending failed: every step is guarded on its own, nothing escapes.

    Prints the closed line, then the block of an unexpected stop (outcome stopped, stop null, built without reading
    the run folder again), and on a plan-run start writes the contract row failed/unexpected. Returns exit code 1."""
    try:
        _release(ctx, "stop")
    except Exception:
        pass
    line = _verb_line(ctx.verb, "stop", {"reason": "unexpected"})
    values = {"outcome": "stopped", "stop": None, "run": ctx.run_id, "preview": None}
    try:
        block = state.result_block(values)
        if clickup_api.holds_token(line + block):
            block = ""
    except Exception:
        block = ""
    if block:
        if ctx.run_dir is not None and ctx.verb not in READ_ONLY:
            try:
                state.write_result(ctx.run_dir, values)
            except Exception:
                pass
        if ctx.form == "plan-run":
            try:
                _write_contract(ctx, values)
            except Exception:
                pass
    print(line)
    if block:
        print(block, end="")
    return 1


def run_verb(ctx):
    """Run one verb of the run: print its one line (and the result block when it has one) and return the exit code."""
    if ctx.verb not in VERBS:
        # a verb no increment has built yet: one closed line, nothing written, no lock, no block
        print(_verb_line(ctx.verb, "stop", {"reason": "unexpected"}))
        return 1
    status, stop, fields = _execute(ctx)
    try:
        if clickup_api.holds_token(_verb_line(ctx.verb, status, fields)):
            raise ValueError("the output holds the token")
        line, block, exit_code = _conclude(ctx, status, stop, fields)
    except Exception:
        return _unexpected(ctx)
    print(line)
    if block:
        print(block, end="")
    return exit_code


# --- the import verb (S0 steps 9 and 10, design 6 and 7) ---------------------------------


def _run_file(run_dir, name):
    """One JSON object of the run folder; anything else is ``E-CLK-STATE-INVALID``."""
    try:
        data = json.loads((run_dir / name).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = None
    if not isinstance(data, dict):
        raise state.StateError(state.STATE_INVALID, f"cannot read {name} of the run")
    return data


def _import_people(config, plan):
    """``{person id: {names, clickup_user_id}}``: the planning name (when the plan has the person) and the aliases."""
    planned = {p["id"]: p["name"] for p in plan.get("people") or []}
    return {
        pid: {
            "names": ([planned[pid]] if pid in planned else []) + list(e["aliases"]),
            "clickup_user_id": e["clickup_user_id"],
        }
        for pid, e in config["people"].items()
    }


def _read_receipts(config):
    """Every receipt of ``receipt_imports``, read before anything is written, so one that cannot be read stops the verb."""
    found = []
    for entry in config["receipt_imports"]:
        receipt = inputs.read_receipt(entry["path"], entry.get("default_repo"))
        if not receipt["entries"]:
            raise state.StateError(
                state.STATE_INVALID, f"receipt {Path(entry['path']).name} lists no item"
            )
        found.append((entry, receipt))
    return found


def _check_recorded(folder, receipt):
    """The import counts as recorded only when every listed id has an ``imported`` event of this receipt's SHA-256."""
    have = {
        e["clickup_id"]
        for e in journal.events(folder)
        if e["ev"] == "imported"
        and e.get("receipt_sha256") == receipt["sha256"]
        and not e.get("duplicate_id")
    }
    absent = [
        e["clickup_id"] for e in receipt["entries"] if e["clickup_id"] not in have
    ]
    if absent:
        raise state.StateError(
            state.STATE_INVALID,
            f"the import of {Path(receipt['path']).name} left {len(absent)} listed items without an imported event",
            iteration=Path(folder).name,
        )


def import_receipts(ctx, config, plan, own, state_root):
    """Import every ``receipt_imports`` entry whose content SHA-256 is not yet recorded; return the counts.

    The caller holds ``<state_root>/writer.lock`` (the ``import`` verb takes it; ``intake`` may hold it already).
    ``own`` is the run's iteration (``id`` and ``key``): the entry for that id is matched against ``plan``, every
    other entry becomes legacy items. Each task is read live with one ``GET`` (``Client.get_task``) and nothing else is
    sent. ``mapping.json`` is rebuilt after every entry, also when nothing new was imported, so a stop between the last
    event and the rebuild is repaired by the next run.
    """
    receipts = _read_receipts(config)
    people = _import_people(config, plan)
    client = ctx.client()

    def read_task(task_id):
        try:
            return client.get_task(task_id)
        except clickup_api.ClickUpError as error:
            if error.reason in ("not_found", "inaccessible"):
                return error.reason
            raise

    imported = skipped = 0
    for entry, receipt in receipts:
        # the handoff folder is read only for a receipt with bare numbers, and before the index is touched
        has_bare = any(i["bare"] for e in receipt["entries"] for i in e["issues"])
        bare = (
            inputs.previous_projection(entry["handoff"])["bare_files"]
            if has_bare
            else ()
        )
        iteration = {
            "id": entry["iteration_id"],
            "title": entry["title"],
            "start": entry["start"],
            "end": entry["end"],
            "handoff": entry["handoff"],
            "run": ctx.run_id,
            "receipt_sha256": receipt["sha256"],
        }
        key = state.iteration_key(state_root, iteration, config["team_slug"])
        is_own = entry["iteration_id"] == own["id"]
        if is_own and key != own["key"]:
            raise state.StateError(
                state.STATE_INVALID,
                f"the index gives the run's iteration the key {key}, not {own['key']}",
            )
        folder = state_root / key
        done = journal.import_receipt(
            folder,
            receipt,
            ctx.run_id,
            people,
            read_task,
            plan=plan if is_own else None,
            bare_files=bare,
            workspace_id=config["workspace_id"],
        )
        _check_recorded(folder, receipt)
        journal.rebuild(folder)
        imported += done["imported"]
        skipped += done["skipped"]
    return {"imported": imported, "skipped": skipped, "unmatched": 0}


@register("import")
def _import(ctx):
    """``import --run <dir>``: S0 step 10 under ``writer.lock``. Any entry that matches nothing for the run's own
    iteration stops the verb (``E-CLK-IMPORT-UNMATCHED``), so ``unmatched`` on an ``ok`` line is always 0."""
    run_dir = ctx.run_dir
    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
    facts = _run_file(run_dir, "facts.json")
    plan = _run_file(run_dir, "inputs/plan-projection.json")
    iteration = facts.get("iteration")
    if not (isinstance(iteration, dict) and isinstance(iteration.get("id"), str)):
        raise state.StateError(state.STATE_INVALID, "facts.json has no iteration")
    state_root = state.check_state_root(config["state_root"])
    if state_root not in Path(os.path.realpath(run_dir)).parents:
        raise state.StateError(
            state.STATE_INVALID, "the run folder is not under the state root"
        )
    own = {"id": iteration["id"], "key": state.read_state(run_dir)["iteration_key"]}
    ctx.inputs += ["config.lock.json", "facts.json", "inputs/plan-projection.json"]
    with state.writer_lock(state_root, ctx.run_id, "import"):
        return import_receipts(ctx, config, plan, own, state_root)


# --- the intake verb (S0, design 6 and 13) -----------------------------------------------


def due_ms(end, due_local_time, time_zone):
    """The due date in milliseconds since 1970 UTC: ``end`` (yyyy-mm-dd) at ``due_local_time`` (HH:MM) in ``time_zone``.

    A time the zone does not have on that date (a clock change skips it) or has twice is ``E-CLK-CONFIG-INVALID``
    naming ``due_local_time``: the two readings of such a time (``fold`` 0 and 1) have different UTC offsets."""
    try:
        day = date.fromisoformat(end)
        zone = ZoneInfo(time_zone)
    except ValueError:
        raise inputs.InputError(
            state.PLAN_SHAPE, "the end date or time zone is not one this skill reads"
        ) from None
    except (KeyError, OSError):
        raise inputs.InputError(
            state.PLAN_SHAPE,
            "config.lock.json: time_zone is not a time zone known here",
        ) from None
    naive = datetime(
        day.year, day.month, day.day, int(due_local_time[:2]), int(due_local_time[3:])
    )
    first = naive.replace(tzinfo=zone, fold=0)
    if first.utcoffset() != naive.replace(tzinfo=zone, fold=1).utcoffset():
        raise _Stop("E-CLK-CONFIG-INVALID", key="due_local_time")
    return int(first.timestamp()) * 1000


def _put(path, text):
    """Write one run file whole (temporary file, then rename); a text that holds the token is never written."""
    if clickup_api.holds_token(text):
        raise ValueError("a run file would hold the token")
    state._atomic_write(path, text)


def _put_json(path, obj):
    _put(path, state._dump(obj))


def _team_copy(args, home, config):
    """``(team file path, pointer path or None, bytes)`` of the file ``load`` accepted; the bytes validate to ``config``."""
    source, pointer = team_config.resolve(args.config, home)
    try:
        raw = source.read_bytes()
        same = team_config.validate(json.loads(raw.decode("utf-8"))) == config
    except (OSError, ValueError):
        same = False
    if not same:  # the file changed between the two reads
        raise _Stop("E-CLK-CONFIG-INVALID", key="config")
    return source, pointer, raw


def _needs_plan_skill(config, ctx):
    """The agent file and the planning driver the team file names must be installed (design 6 S0 step 3)."""
    agent = f"{config['text_worker']}.md"
    if not any(
        (root / ".claude" / "agents" / agent).is_file()
        for root in (ctx.project_root, ctx.home)
    ):
        raise _Stop("E-CLK-NEEDS-PLAN-SKILL", missing="worker-agent")
    driver = texts.find_driver(config, ctx.home)
    if driver is None:
        raise _Stop("E-CLK-NEEDS-PLAN-SKILL", missing="planning-driver")
    if not texts.driver_speaks_worker_form(driver):
        raise _Stop("E-CLK-NEEDS-PLAN-SKILL", missing="worker-form")


def _ruling(args, config):
    """The ``iteration-key`` ruling given with the start, or None; only the approver may give it."""
    if args.ruling is None:
        return None
    if args.by != config["approver"]:
        raise _Stop("E-CLK-APPROVAL-REFUSED")
    return {
        "line": args.ruling,
        "quoted": args.source,
        "channel": args.channel,
        "relayed_by": args.relayed_by,
        "by": args.by,
    }


def _env_differs(env, config):
    """Names (never values) of the claim script's variables that are set and differ from the team file."""
    mine = {
        "CLICKUP_WORKSPACE_ID": {config["workspace_id"]},
        "CLICKUP_LIST_IDS": {config["list_id"]},
        "CLICKUP_MAX_PAGES": {str(config["max_pages"])},
    }
    found = []
    for name, want in mine.items():
        got = {p.strip() for p in (env.get(name) or "").split(",") if p.strip()}
        if got and got != want:
            found.append(name)
    return found


def _check_list(client, config):
    """``GET /list/{id}``: it must read, sit in ``folder_id`` and hold both status words. Returns what ``facts.json`` keeps."""
    try:
        listing = client.get_list(config["list_id"])
    except clickup_api.ClickUpError as error:
        if error.reason in ("not_found", "bad_response") or error.reason.startswith(
            "http_4"
        ):
            raise _Stop("E-CLK-LIST") from None
        raise
    folder = listing.get("folder")
    folder_id = str(folder.get("id")) if isinstance(folder, dict) else None
    if folder_id != config["folder_id"]:
        raise _Stop("E-CLK-LIST")
    words = [
        s["status"]
        for s in listing.get("statuses") or []
        if isinstance(s, dict) and isinstance(s.get("status"), str)
    ]
    for key in ("status_open", "status_closed"):
        if config[key] not in words:
            raise _Stop("E-CLK-CONFIG-INVALID", key=key)
    return {
        "id": config["list_id"],
        "name": listing.get("name") if isinstance(listing.get("name"), str) else None,
        "folder_id": folder_id,
        "statuses": words,
        "department_on_list": None,
    }


def _check_people(config, plan, roster):
    """The refusals of design 13.6 that need the planning run: the approver, a person with a task and no ``people``
    entry, and a user id that is not on the workspace roster. Each names its key path."""
    approvers = [p["id"] for p in plan["people"] if p["role"] == "approver"]
    if config["approver"] not in approvers:
        raise _Stop("E-CLK-CONFIG-INVALID", key="approver")
    for person in sorted({t["person"] for t in plan["tasks"]}):
        shown = person if team_config.RE_PERSON.fullmatch(person) else "?"
        if person not in config["people"]:
            raise _Stop("E-CLK-CONFIG-INVALID", key=f"people.{shown}")
        if config["people"][person]["clickup_user_id"] not in roster:
            raise _Stop("E-CLK-CONFIG-INVALID", key=f"people.{shown}.clickup_user_id")


def _index_entry(state_root, iteration_id):
    """The last ``iterations.jsonl`` line of an iteration id (it gives the key and the handoff folder)."""
    return next(
        e
        for e in reversed(state.read_index(state_root))
        if e["iteration_id"] == iteration_id
    )


def _previous(ctx, state_root, plan):
    """Resolve the previous iteration (S0 steps 11 and 12): ``(facts entry, previous projection)``.

    ``--previous none`` and "not named" give an empty projection. An iteration the index names whose handoff folder is
    not recorded cannot give one, so it is ``E-CLK-PREVIOUS-MISSING`` (never read as no previous iteration)."""
    found = state.previous_iteration(state_root, plan["start"], ctx.args.previous)
    empty = {"v": 1, "handoff": None, "stories": [], "bare_files": [], "warnings": []}
    if found is None:
        command = _command(ctx)
        said = (
            "The previous iteration is not named: no earlier iteration is recorded. To name it, start again with "
            f"{command} --previous <handoff folder>, or with {command} --previous none."
        )
        ctx.values["escalations"] = [said]
        entry = {
            "from": "not-named",
            "iteration_id": None,
            "key": None,
            "escalation": said,
        }
        return entry, empty
    entry = {k: found[k] for k in ("from", "iteration_id", "key")}
    if found["from"] == "none":
        return entry, empty
    handoff = _index_entry(state_root, found["iteration_id"]).get("handoff")
    if not handoff:
        raise state.StateError(
            state.PREVIOUS_MISSING,
            "the previous iteration has no handoff folder on record",
            iteration=found["key"],
        )
    try:
        mapping = json.loads(
            (state_root / found["key"] / "mapping.json").read_text(encoding="utf-8")
        )
    except (OSError, ValueError):
        raise state.StateError(
            state.STATE_INVALID,
            "cannot read the previous mapping.json",
            iteration=found["key"],
        ) from None
    entry["handoff"] = handoff
    return entry, inputs.previous_projection(handoff, mapping)


@register("intake")
def _intake(ctx):
    """``intake``: S0 in the order of design 6, so that a run that should have stopped earlier writes nothing.

    ``import_receipts`` runs inside the verb's own hold of ``<state_root>/writer.lock`` (the second of two: the first
    covers the iteration key and the run folder, which need the lock before the run id exists). ``S0`` is recorded as
    ended by the framework only when this handler returns, that is after every step has run."""
    args = ctx.args
    config = team_config.load(args.config, home=ctx.home)  # 1
    source, pointer, raw = _team_copy(args, ctx.home, config)
    if not clickup_api.token_present():  # 2: the value is never read here
        raise _Stop("E-CLK-NO-TOKEN")
    _needs_plan_skill(config, ctx)  # 3
    plan = inputs.plan_projection(
        args.plan_run, args.iteration
    )  # 4: the intake test, shapes
    if plan["end"] is None:
        raise _Stop("E-CLK-NO-DUE-DATE")
    state_root = state.check_state_root(config["state_root"])  # 5
    iteration = {k: plan[k] for k in ("title", "start", "end")}
    iteration.update(id=plan["iteration_id"], handoff=None, run=None)
    ruling = _ruling(args, config)
    with state.writer_lock(state_root, None, "intake"):
        key = state.iteration_key(state_root, iteration, config["team_slug"], ruling)
        run_dir = state.new_run(  # 6
            state_root,
            key,
            state.make_run_id(state_root, key, ctx.utcnow()),
            form="plan-run",
            plan_hash=plan["plan_hash"],
        )
    ctx.take_lock(run_dir, "plan-run")
    _put(run_dir / "config.lock.json", raw.decode("utf-8"))
    facts = {
        "v": 1,
        "run": ctx.run_id,
        "at": _iso(ctx.now()),
        "flags": {
            name: getattr(args, name)
            for name in ("plan_run", "iteration", "previous", "config")
        },
        "team_file": {
            "path": str(source),
            "pointer": None if pointer is None else str(pointer),
            "sha256": state.sha256(source),
        },
        "state_root": str(state_root),
        "plan": {"run_dir": args.plan_run, "plan_hash": plan["plan_hash"]},
        "env_differs": _env_differs(ctx.env, config),
    }
    _put_json(run_dir / "facts.json", facts)
    ctx.outputs += ["config.lock.json", "facts.json"]

    client = ctx.client()  # 7 and 8: reads only
    token_user = (client.get_user().get("user") or {}).get("id")
    if token_user is None:
        raise _Stop("E-CLK-READ", step="intake", reason="bad_response")
    if str(token_user) != str(config["people"][config["writer"]]["clickup_user_id"]):
        raise _Stop("E-CLK-WRITER")
    listed = _check_list(client, config)
    roster = client.get_members(config["workspace_id"])
    if not roster:
        raise _Stop("E-CLK-CONFIG-INVALID", key="workspace_id")
    _check_people(config, plan, roster)
    due = due_ms(plan["end"], config["due_local_time"], plan["time_zone"])
    facts.update(
        token_user_id=token_user,
        list=listed,
        roster=sorted(roster),
        iteration={
            "id": plan["iteration_id"],
            "key": key,
            "title": plan["title"],
            "start": plan["start"],
            "end": plan["end"],
            "time_zone": plan["time_zone"],
            "due_ms": due,
        },
    )
    _put_json(run_dir / "facts.json", facts)
    _put_json(run_dir / "inputs" / "plan-projection.json", plan)  # 9
    ctx.outputs.append("inputs/plan-projection.json")

    own = {"id": plan["iteration_id"], "key": key}
    with state.writer_lock(state_root, ctx.run_id, "intake"):
        done = import_receipts(ctx, config, plan, own, state_root)  # 10
        previous, projection = _previous(ctx, state_root, plan)  # 11
    facts["previous"] = previous
    _put_json(run_dir / "facts.json", facts)
    _put_json(run_dir / "inputs" / "previous-projection.json", projection)  # 12
    ctx.outputs.append("inputs/previous-projection.json")
    return {"run": ctx.run_id, "key": key, **done, "previous": previous["from"]}


# --- the read verb (S1, design 6 and 8) --------------------------------------------------

_ISSUE_LINK = re.compile(
    r"https://github\.com/([A-Za-z0-9._-]+)/([A-Za-z0-9._-]+)/issues/([0-9]+)(?![0-9])",
    re.IGNORECASE,
)
_LIVE_FILE = re.compile(r"(?:clickup|github)-([0-9]+)\.json")


def _search_scope(config, state_root):
    """The list ids to search: the target list, then every list a mapping under the state root names.

    Read from the mappings (a journal whose mapping is not rebuilt yet gives its events' lists), never typed."""
    scope = [config["list_id"]]
    for folder in journal._iteration_folders(state_root):
        mapping = journal._read_mapping(folder)
        if mapping is not None:
            named = [(mapping.get("list") or {}).get("id")]
        else:
            named = [e.get("list") for e in journal.events(folder)]
        scope += [str(n) for n in named if n and str(n) not in scope]
    return scope


def _description(task):
    text = task.get("markdown_description") or task.get("description") or ""
    return text if isinstance(text, str) else ""


def _task_row(task, task_id, how):
    """One task of ``live/clickup-<n>.json``: the fields of design 5.2, never the description text.

    ``closed`` is the rule of design 8 (``rollover.is_closed``), whichever listing or read returned the task."""
    status = task.get("status") if isinstance(task.get("status"), dict) else {}
    text = _description(task)
    # The hand-made link rule also reads custom field values (``rollover._linked``), so their links are kept as well;
    # only the links are kept, never the field text.
    searched = [text] + [
        s
        for field in task.get("custom_fields") or []
        if isinstance(field, dict)
        for s in rollover._strings(field.get("value"))
    ]
    links = []
    for part in searched:
        for owner, repo, number in _ISSUE_LINK.findall(part):
            ref = f"{owner}/{repo}#{number}"
            if ref not in links:
                links.append(ref)
    line = next(
        (
            ln.strip()
            for ln in text.splitlines()
            if journal.parse_recovery_line(ln) is not None
        ),
        None,
    )
    tags = [t.get("name") if isinstance(t, dict) else t for t in task.get("tags") or []]
    return {
        "id": task_id,
        "read": how,
        "name": task.get("name"),
        "parent": str(task["parent"]) if task.get("parent") else None,
        "list": rollover._list_id(task),
        "status": rollover._status_word(task),
        "status_type": status.get("type"),
        "date_closed": task.get("date_closed"),
        "closed": rollover.is_closed(task),
        "assignee_ids": rollover.assignee_ids(task),
        "tags": [t for t in tags if isinstance(t, str)],
        "url": task.get("url"),
        "description_sha256": journal._digest(text),
        "issue_links": links,
        "recovery_line": line,
        "creator_id": rollover._creator_id(task),
    }


def _read_listing(client, config, scope):
    """The whole listing of the scope as task rows (a task listed twice counts once), or the page cap stop."""
    tasks, complete = client.list_tasks(
        config["workspace_id"], scope, config["max_pages"]
    )
    if not complete:
        raise _Stop("E-CLK-PAGE-CAP", max_pages=config["max_pages"])
    rows = {}
    for task in tasks:
        if isinstance(task, dict) and task.get("id") is not None:
            rows.setdefault(str(task["id"]), _task_row(task, str(task["id"]), "listed"))
    return rows


def _read_mapped(client, rows, mapped):
    """Read by id each mapped task the listing did not show: a refused read is ``inaccessible`` and a not-found read is
    ``missing`` (the helper's own rule, which asks ``GET /user`` to tell a hidden task from a bad token). Neither stops."""
    for task_id in sorted(mapped - rows.keys()):
        try:
            task = client.get_task(task_id)
        except clickup_api.ClickUpError as error:
            if error.reason not in ("not_found", "inaccessible"):
                raise
            rows[task_id] = {
                "id": task_id,
                "read": "missing" if error.reason == "not_found" else "inaccessible",
            }
        else:
            rows[task_id] = _task_row(task, task_id, "direct")


def _story_refs(*projections):
    """``Owner/Repo#N`` of every story of the projections and every issue of their items, once each.

    The rollover review reads the union of the handoff stories and the issues of the previous mapping items, so an issue
    that only an item names still gets its GitHub read. A bare story has no ``ref`` and no read."""
    refs = []
    for projection in projections:
        named = [
            story.get("ref") if isinstance(story, dict) else None
            for story in projection.get("stories") or []
        ]
        for item in projection.get("items") or []:
            named += (item.get("issues") if isinstance(item, dict) else None) or []
        for ref in named:
            if isinstance(ref, str) and ref not in refs:
                refs.append(ref)
    return refs


def _read_issue(ref, runner, sleep):
    """One GitHub issue through ``lib/gh_read.py``: its four fields, or ``read: failed`` (never a stop)."""
    try:
        repo, number = ref.rsplit("#", 1)
        found = gh_read.issue(repo, int(number), runner, sleep)
    except ValueError:  # a ref that forms no allowed path (GhRefused is a ValueError)
        found = None
    return {"read": "ok", **found} if found else {"read": "failed"}


def _next_generation(live):
    live.mkdir(exist_ok=True)
    found = [int(m.group(1)) for m in map(_LIVE_FILE.fullmatch, os.listdir(live)) if m]
    return max(found, default=0) + 1


@register("read")
def _read(ctx):
    """``read --run <dir>``: S1. Lists the whole search scope, reads the mapped ids the listing lacks and the GitHub
    state of every story of both iterations, then writes the next generation ``<n>`` of ``live/github-<n>.json`` and
    ``live/clickup-<n>.json`` (an earlier generation is kept). Nothing is written when a read stops the verb; the
    ClickUp file is written last, so a generation that has both files is complete. No write is ever sent."""
    run_dir = ctx.run_dir
    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
    plan = _run_file(run_dir, "inputs/plan-projection.json")
    previous = _run_file(run_dir, "inputs/previous-projection.json")
    ctx.inputs += [
        "config.lock.json",
        "inputs/plan-projection.json",
        "inputs/previous-projection.json",
    ]
    state_root = state.check_state_root(config["state_root"])
    scope = _search_scope(config, state_root)
    client = ctx.client()
    rows = _read_listing(client, config, scope)
    listed = len(rows)
    _read_mapped(client, rows, journal._mapped_ids(state_root, {}))
    refs = _story_refs(plan, previous)
    runner = ctx.runner or subprocess.run
    stories = {ref: _read_issue(ref, runner, ctx.sleep) for ref in refs}

    number = _next_generation(run_dir / "live")
    head = {"v": 1, "generation": number, "read_at": _iso(ctx.now())}
    github = f"live/github-{number}.json"
    clickup = f"live/clickup-{number}.json"
    _put_json(run_dir / github, {**head, "stories": stories})
    _put_json(
        run_dir / clickup,
        {
            **head,
            "workspace_id": config["workspace_id"],
            "scope": scope,
            "max_pages": config["max_pages"],
            "listed": listed,
            "tasks": list(rows.values()),
        },
    )
    ctx.outputs += [github, clickup]
    reads = [row["read"] for row in rows.values()]
    return {
        "generation": number,
        "tasks": listed,
        "direct": reads.count("direct"),
        "missing": reads.count("missing"),
        "inaccessible": reads.count("inaccessible"),
        "stories": len(refs),
        "github_failed": sum(s["read"] == "failed" for s in stories.values()),
    }


# --- the derive verb (S2, design 6 to 9) -------------------------------------------------
#
# desired.json   {v, run, iteration, live_generation, list_id, due_ms, writes, total_issues, items, reconcile, findings,
#                 no_push}; an item is {key, kind, name, feature, feature_id, person_id, person, parent_key, parent,
#                 person_counts (feature), stories [{ref, title, url}], issues [ref], fields, fixed, mapping, write,
#                 planned}: the shape lib/texts.py render, make_stub and check read, plus what preview needs.
# rollover.json  {run} + the whole of rollover.review (one row per story of the union, one per old item).
# handmade.json  {v, run, handmade, others, unmapped_matches} (rollover.handmade; a row holds desc_sha256, never text).
# A finding is {code, ...}: E-CLK-AMBIGUOUS (item_key, iteration, tasks, ruling), E-CLK-UNMAPPED-MATCH (item_key, task,
# found_by) or, with code None, kind ruling-task-not-found (item_key, iteration, clickup_id).

_AMBIGUOUS = "E-CLK-AMBIGUOUS"
_UNMAPPED = "E-CLK-UNMAPPED-MATCH"
_ITEM_TEMPLATES = {"feature": "item-parent.md", "task": "item-subtask.md"}
# a worker's block is not known at S2; the name of an item does not depend on it
_NO_BLOCK = {"what_why": "-", "acceptance": ["-"]}


def _live_generation(run_dir):
    """``(n, github, clickup)`` of the highest read generation that has BOTH files (``read`` writes the ClickUp file last)."""
    live = run_dir / "live"
    found = {}
    for name in os.listdir(live) if live.is_dir() else ():
        match = _LIVE_FILE.fullmatch(name)
        if match:
            found.setdefault(int(match.group(1)), set()).add(name.split("-", 1)[0])
    whole = [n for n, kinds in found.items() if kinds == {"clickup", "github"}]
    if not whole:
        raise state.StateError(
            state.STATE_INVALID,
            "the run has no complete read generation in live/ (run read first)",
        )
    number = max(whole)
    github = _run_file(run_dir, f"live/github-{number}.json")
    clickup = _run_file(run_dir, f"live/clickup-{number}.json")
    tasks = clickup.get("tasks")
    if not (
        isinstance(github.get("stories"), dict)
        and isinstance(clickup.get("scope"), list)
        and isinstance(tasks, list)
        and all(
            isinstance(t, dict)
            and isinstance(t.get("id"), str)
            and t.get("read") in ("listed", "direct", "missing", "inaccessible")
            for t in tasks
        )
    ):
        raise state.StateError(
            state.STATE_INVALID,
            f"live generation {number} has a shape this skill does not know",
        )
    return number, github, clickup


def _issue_url(ref):
    owner_repo, _, number = ref.rpartition("#")
    return f"https://github.com/{owner_repo}/issues/{number}"


def _live_task(row):
    """A snapshot row as a live task, the shape the reconcile and the rollover read.

    The snapshot never held a description, so the description here is only the GitHub links the row records (the hand-made
    link rule reads links); the real digest stays in ``description_sha256``. Nothing built here is written to a file."""
    return {
        "id": row["id"],
        "name": row.get("name"),
        "parent": row.get("parent"),
        "url": row.get("url"),
        "list": {"id": row.get("list")},
        "status": {"status": row.get("status"), "type": row.get("status_type")},
        "date_closed": row.get("date_closed"),
        "assignees": [{"id": n} for n in row.get("assignee_ids") or []],
        "creator": {"id": row.get("creator_id")},
        "recovery_line": row.get("recovery_line"),
        "markdown_description": "\n".join(
            _issue_url(ref) for ref in row.get("issue_links") or []
        ),
    }


def _listing(rows):
    """The tasks the snapshot read (listed or by id), as live tasks; a missing or refused one has no fields to search."""
    return [_live_task(r) for r in rows.values() if r["read"] in ("listed", "direct")]


def _plan_shape(message):
    return inputs.InputError(state.PLAN_SHAPE, message)


def _check_plan(plan, config):
    """The shape checks of S2 on the plan projection; ``E-CLK-PLAN-SHAPE`` for each, before anything is locked or written.

    Feature items equal the features that hold a story, task items equal the plan's tasks (one per feature and person),
    the issues the tasks list equal the plan's stories, and every issue is on exactly one task."""
    features = [f["id"] for f in plan["features"]]
    people = {p["id"] for p in plan["people"]}
    tasks = plan["tasks"]
    if len(set(features)) != len(features):
        raise _plan_shape("a feature is listed twice")
    keys = [(t["feature"], t["person"]) for t in tasks]
    if len(set(keys)) != len(keys):
        raise _plan_shape("one person has two tasks in one feature")
    for task in tasks:
        if task["feature"] not in features or task["person"] not in people:
            raise _plan_shape(
                f"task {task['id']} names a feature or person the plan lacks"
            )
        if task["person"] not in config["people"]:
            shown = (
                task["person"]
                if team_config.RE_PERSON.fullmatch(task["person"])
                else "?"
            )
            raise _Stop("E-CLK-CONFIG-INVALID", key=f"people.{shown}")
    if {t["feature"] for t in tasks if t["stories"]} != set(features):
        raise _plan_shape("the feature items are not the features that hold a story")
    planned = Counter(s["ref"] for s in plan["stories"])
    wanted = Counter(r for t in tasks for r in t["stories"])
    twice = sorted(r for r, n in wanted.items() if n > 1)
    if twice:
        raise _plan_shape(f"story {twice[0]} is on more than one wanted task")
    if any(n > 1 for n in planned.values()) or set(wanted) != set(planned):
        raise _plan_shape("the issues of the wanted tasks are not the plan's stories")


def _item_templates():
    base = state.SKILL_BASE / "templates" / "build"
    return {
        k: (base / n).read_text(encoding="utf-8") for k, n in _ITEM_TEMPLATES.items()
    }


def _render_facts(config, plan, iteration, iteration_key):
    """The ``facts`` argument of ``texts.render``: derive and preview fill the item templates from the same values."""
    return {
        "team_slug": config["team_slug"],
        "iteration_key": iteration_key,
        "iteration_title": plan["title"],
        "item_prefix": config["item_prefix"],
        "status_open": config["status_open"],
        "priority": config["priority"],
        "tags": config["tags"],
        "department": config["department"]["name"],
        "end": iteration["end"],
        "due_local_time": config["due_local_time"],
        "time_zone": plan["time_zone"],
    }


def _build_items(config, plan, iteration, iteration_key):
    """The desired items: each feature that holds a story (then its tasks, in the plan's order), without a mapping yet."""
    templates = _item_templates()
    shown = _render_facts(config, plan, iteration, iteration_key)
    names = {p["id"]: p["name"] for p in plan["people"]}
    order = [p["id"] for p in plan["people"]]
    story_of = {
        s["ref"]: {k: s[k] for k in ("ref", "title", "url")} for s in plan["stories"]
    }
    items = []

    def finish(item, extra):
        slug, kind = config["team_slug"], item["kind"]
        item["name"] = texts.render(item, _NO_BLOCK, shown, templates[kind])["name"]
        item["issues"] = [s["ref"] for s in item["stories"]]
        person = item["person_id"]
        item["fields"] = {
            "status": config["status_open"],
            "priority": config["priority"],
            "tags": [*config["tags"]["common"], config["tags"][kind]],
            "department": config["department"],
            "due_ms": iteration.get("due_ms"),
            "assignees": [config["people"][person]["clickup_user_id"]]
            if person
            else [],
        }
        item["fixed"] = {
            "recovery_line": journal.recovery_line(
                slug, iteration_key, kind, item["feature_id"], person
            ),
            "issue_count": len(item["issues"]),
            **extra,
        }
        items.append(item)
        return item

    for feature in plan["features"]:
        fid = feature["id"]
        mine = [t for t in plan["tasks"] if t["feature"] == fid]
        by_person = sorted(mine, key=lambda t: order.index(t["person"]))
        counts = [[names[t["person"]], len(t["stories"])] for t in by_person]
        parent = finish(
            {
                "key": ["feature", fid],
                "kind": "feature",
                "feature": feature["name"],
                "feature_id": fid,
                "person_id": None,
                "person": None,
                "parent_key": None,
                "parent": None,
                "person_counts": counts,
                "stories": [story_of[r] for t in mine for r in t["stories"]],
            },
            {"person_counts": ", ".join(f"{n} {k}" for n, k in counts)},
        )
        for task in mine:
            stories = [story_of[r] for r in task["stories"]]
            finish(
                {
                    "key": ["task", fid, task["person"]],
                    "kind": "task",
                    "feature": feature["name"],
                    "feature_id": fid,
                    "person_id": task["person"],
                    "person": names[task["person"]],
                    "parent_key": ["feature", fid],
                    "parent": parent["name"],
                    "stories": stories,
                },
                {
                    "issue_lines": [
                        texts._issue_line(s)
                        for s in sorted(stories, key=texts._story_order)
                    ]
                },
            )
    return items


def _receipt_ids(config):
    """The ClickUp ids the imported receipts name (an id in a receipt is mapped even before its import is read)."""
    found = set()
    for entry in config["receipt_imports"]:
        receipt = inputs.read_receipt(entry["path"], entry.get("default_repo"))
        found |= {e["clickup_id"] for e in receipt["entries"]}
    return found


def _repair_mappings(state_root):
    """After a failed reconcile: rebuild each mapping from its journal, so an event appended before the failure shows."""
    try:
        folders = journal._iteration_folders(state_root)
    except state.StateError:
        return
    for folder in folders:
        try:
            journal.rebuild(folder)
        except (state.StateError, OSError, ValueError):
            pass


def _reconcile(ctx, state_root, own, rows, clickup, rulings):
    """The read side of the reconcile (design 7). The caller holds ``writer.lock``. Reads only ``GET /task/{id}``."""
    client = ctx.client()

    def read_back(task_id):
        try:
            return client.get_task(task_id)
        except clickup_api.ClickUpError as error:
            if error.reason in ("not_found", "inaccessible"):
                return None
            raise

    try:
        return journal.reconcile(
            own,
            _listing(rows),
            rulings,
            {"run": ctx.run_id, "scope": clickup["scope"]},
            read_back,
        )
    except Exception:
        _repair_mappings(state_root)
        raise


def _mapping_entries(own, rows):
    """``{item key as JSON text: entry}`` for the run's iteration: state (a snapshot read of ``missing`` or ``inaccessible``
    wins), the state the mapping holds, origin (``imported`` when the item's journal holds an ``imported`` event), the
    ClickUp id and what the snapshot read of it."""
    mapping = journal._read_mapping(own)
    if mapping is None:
        return {}
    imported = {
        journal._key_text(e["item_key"])
        for e in journal.events(own)
        if e["ev"] == "imported" and not e.get("duplicate_id")
    }
    found = {}
    for item in mapping["items"]:
        text = journal._key_text(item["item_key"])
        row = rows.get(str(item["clickup_id"])) if item.get("clickup_id") else None
        read = row["read"] if row else None
        found[text] = {
            "state": read if read in ("missing", "inaccessible") else item["state"],
            "mapped_state": item["state"],
            "origin": "imported" if text in imported else "skill",
            "clickup_id": item.get("clickup_id"),
            "url": item.get("url"),
            "name": item.get("name"),
            "issues": item.get("issues") or [],
            "live_name_sha256": item.get("live_name_sha256"),
            "live_desc_sha256": item.get("live_desc_sha256"),
            "read": read,
            "closed": row.get("closed") if read in ("listed", "direct") else None,
        }
    return found


def _attach_mapping(items, entries, writes):
    """Put each item's mapping entry on it, and say which write kind it could need and whether the team file allows it.

    ``write`` is ``create`` for an item with no mapping entry and ``update`` for one that has an entry (whether it is
    unchanged, and whether a missing or unknown item is written at all, is for ``preview``). A kind switched off in
    ``writes`` is never planned: ``planned`` is False."""
    for item in items:
        item["mapping"] = entries.get(journal._key_text(item["key"]))
        item["write"] = "create" if item["mapping"] is None else "update"
        item["planned"] = bool(writes[item["write"]])


def _create_rows(items):
    """The create rows the pre-create search looks for: each planned item with no mapping entry, under its planned parent
    (no parent condition when the parent feature is itself a create row)."""
    by_key = {journal._key_text(i["key"]): i for i in items}
    rows = []
    for item in items:
        if item["write"] != "create" or not item["planned"]:
            continue
        parent = (
            by_key.get(journal._key_text(item["parent_key"]))
            if item["parent_key"]
            else None
        )
        held = (parent or {}).get("mapping") or {}
        rows.append(
            {
                "name": item["name"],
                "parent_clickup_id": held.get("clickup_id") if parent else None,
                "item_key": item["key"],
            }
        )
    return rows


def _previous_items(state_root, facts):
    """The ``items`` of the previous iteration's mapping (none when the previous iteration is none or not named)."""
    key = (facts.get("previous") or {}).get("key")
    if not key:
        return []
    mapping = journal._read_mapping(state_root / key)
    if mapping is None:
        raise state.StateError(
            state.PREVIOUS_MISSING,
            "the previous iteration has no mapping.json",
            iteration=key,
        )
    return [i for i in mapping["items"] if isinstance(i, dict)]


def _findings(reconciled, matches):
    found = []
    for result in reconciled:
        if result["outcome"] == "ambiguous":
            found.append(
                {
                    "code": _AMBIGUOUS,
                    "item_key": result["item_key"],
                    "iteration": result["iteration"],
                    "tasks": result["tasks"],
                    "ruling": result["ruling"],
                }
            )
        elif result["outcome"] == "ruling-task-not-found":
            found.append(
                {
                    "code": None,
                    "kind": "ruling-task-not-found",
                    "item_key": result["item_key"],
                    "iteration": result["iteration"],
                    "clickup_id": result["clickup_id"],
                }
            )
    # a task an ambiguous finding already names is reported there, not a second time as an unmapped match
    named = {
        t["clickup_id"] for f in found if f["code"] == _AMBIGUOUS for t in f["tasks"]
    }
    for match in matches:
        if match["clickup_id"] in named:
            continue
        found.append(
            {
                "code": _UNMAPPED,
                "item_key": match["item_key"],
                "found_by": match["found_by"],
                "task": {k: match[k] for k in ("clickup_id", "url", "name", "created")},
            }
        )
    return found


def _review(config, plan, previous, previous_items, rows, github, rulings, key):
    """``rollover.review`` over the snapshot: the old items' live tasks (and their subtasks) come from the listing."""
    names = {p["id"]: p["name"] for p in plan["people"]}
    people = {
        pid: {
            "clickup_user_id": entry["clickup_user_id"],
            "names": [names[pid]] if pid in names else [],
            "aliases": entry["aliases"],
        }
        for pid, entry in config["people"].items()
    }
    tasks, subtasks = {}, {}
    for item in previous_items:
        row = rows.get(str(item.get("clickup_id")))
        if row is None:
            continue
        cid = item["clickup_id"]
        tasks[cid] = (
            _live_task(row)
            if row["read"] in ("listed", "direct")
            else ("not_found" if row["read"] == "missing" else "inaccessible")
        )
        if item.get("kind") in rollover.PARENT_KINDS:
            subtasks[cid] = [
                _live_task(r)
                for r in rows.values()
                if r.get("parent") == str(cid) and r["read"] in ("listed", "direct")
            ]
    vocabulary = json.loads(
        (state.SKILL_BASE / "data" / "vocabulary.json").read_text(encoding="utf-8")
    )
    return rollover.review(
        {**previous, "items": previous_items},
        plan,
        github,
        {
            "tasks": tasks,
            "subtasks": subtasks,
            "comments": {},
            "people": people,
            "iteration_key": key,
        },
        rulings,
        vocabulary,
        reassign_allowed=False,
    )


def _handmade(config, plan, previous, previous_items, rows, mapped, imports, scope):
    """``rollover.handmade`` over the snapshot; each row's ``desc_sha256`` is the snapshot's own digest of the description."""
    listed = {r["id"]: r for r in rows.values() if r["read"] in ("listed", "direct")}
    old_ids = {str(i["clickup_id"]) for i in previous_items if i.get("clickup_id")}
    before = sorted(
        {n for i in old_ids for n in (listed.get(i) or {}).get("assignee_ids") or []}
    )
    stories = [
        {"ref": s["ref"], "url": s.get("url")}
        for s in (plan.get("stories") or []) + (previous.get("stories") or [])
        if isinstance(s, dict) and s.get("ref")
    ]
    result = rollover.handmade(
        _listing(rows),
        mapped,
        imports,
        scope,
        {
            p: {"clickup_user_id": e["clickup_user_id"]}
            for p, e in config["people"].items()
        },
        before,
        stories=stories,
        team_slug=config["team_slug"],
    )
    for row in result["handmade"]:
        row["desc_sha256"] = listed[row["task_id"]]["description_sha256"]
    return result


def _wait_for_ruling(ctx, ambiguous):
    """A wait under ``--resume``: nothing more is written, and the escalations say which task to keep."""
    ctx.values["escalations"] = [
        f"Tasks {', '.join(t['clickup_id'] for t in f['tasks'])} all carry the recovery line of "
        f"{json.dumps(f['item_key'])}. To keep one, say: adopt {json.dumps(f['item_key'])} <task id>."
        for f in ambiguous
    ]
    raise _Stop(_AMBIGUOUS, items=len(ambiguous))


@register("derive")
def _derive(ctx):
    """``derive --run <dir>``: S2. Builds ``desired.json``, runs the read side of the reconcile and the search for
    unmapped matches (under ``writer.lock``, with ``GET /task/{id}`` as the only request), the rollover review into
    ``rollover.json`` and the hand-made listing into ``handmade.json``. It does not decide create against unchanged:
    that needs the rendered text and belongs to ``preview``. The journal gets reconcile events and nothing else."""
    run_dir = ctx.run_dir
    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
    facts = _run_file(run_dir, "facts.json")
    plan = _run_file(run_dir, "inputs/plan-projection.json")
    previous = _run_file(run_dir, "inputs/previous-projection.json")
    iteration = facts.get("iteration")
    if not (isinstance(iteration, dict) and iteration.get("end")):
        raise state.StateError(
            state.STATE_INVALID, "facts.json has no iteration with an end date"
        )
    key = state.read_state(run_dir)["iteration_key"]
    number, github, clickup = _live_generation(run_dir)
    state_root = state.check_state_root(config["state_root"])
    own = state_root / key
    _check_plan(plan, config)
    items = _build_items(config, plan, iteration, key)
    imports = _receipt_ids(config)
    rows = {r["id"]: r for r in clickup["tasks"]}
    rulings = state.read_rulings(own)
    ctx.inputs += [
        "config.lock.json",
        "inputs/plan-projection.json",
        "inputs/previous-projection.json",
        f"live/github-{number}.json",
        f"live/clickup-{number}.json",
        str(own / "rulings.tsv"),
    ]
    with state.writer_lock(state_root, ctx.run_id, "derive"):
        reconciled = _reconcile(ctx, state_root, own, rows, clickup, rulings)
        _attach_mapping(items, _mapping_entries(own, rows), config["writes"])
        matches = journal.unmapped_matches(
            _listing(rows),
            state_root,
            imports,
            _create_rows(items),
            config["team_slug"],
        )
        previous_items = _previous_items(state_root, facts)
        mapped = journal._mapped_ids(state_root, {})
    findings = _findings(reconciled, matches)
    ambiguous = [f for f in findings if f["code"] == _AMBIGUOUS]
    if ambiguous and ctx.form != "plan-run":
        _wait_for_ruling(ctx, ambiguous)
    review = _review(
        config, plan, previous, previous_items, rows, github["stories"], rulings, key
    )
    handmade = _handmade(
        config, plan, previous, previous_items, rows, mapped, imports, clickup["scope"]
    )
    no_push = bool(findings)
    desired = {
        "v": 1,
        "run": ctx.run_id,
        "iteration": {
            k: iteration.get(k)
            for k in ("id", "key", "title", "start", "end", "time_zone")
        },
        "live_generation": number,
        "list_id": config["list_id"],
        "due_ms": iteration.get("due_ms"),
        "writes": config["writes"],
        "total_issues": len(plan["stories"]),
        "items": items,
        "reconcile": reconciled,
        "findings": findings,
        "no_push": no_push,
    }
    _put_json(run_dir / "desired.json", desired)
    _put_json(run_dir / "rollover.json", {**review, "run": ctx.run_id})
    _put_json(run_dir / "handmade.json", {**handmade, "run": ctx.run_id})
    ctx.outputs += ["desired.json", "rollover.json", "handmade.json"]
    return {
        "features": sum(i["kind"] == "feature" for i in items),
        "tasks": sum(i["kind"] == "task" for i in items),
        "issues": desired["total_issues"],
        "findings": len(findings),
        "no_push": no_push,
        "stories": len(review["stories"]),
        "old_items": len(review["items"]),
        "handmade": len(handmade["handmade"]),
    }


# --- the texts verbs (S3, design 15) -----------------------------------------------------
#
# texts --prepare writes, under the run folder, ``prompts/clickup-text.md`` (``-r2`` for the replacement job), ``texts.md``
# (the stub) and its byte copy ``texts-stub.md``, then asks the planning skill's worker verb (through ``lib/texts.py``) to
# start its guard, and only then records ``texts-prepared.json``:
#   {v, run, job (1 or 2), worker_id, agent, prompt, inputs [absolute paths, desired.json first], omitted_features [ids],
#    snapshot {files {relative path: sha256}, state {name: sha256}}, complete_sha256 (after a pass only)}
# texts --check writes ``texts-failures.json`` when it gives blocks back once:
#   {v, run, job, cause (check, no-output or guard-not-run), restore (blocks or all), failures [{key, rule, detail}]}
# The session starts the worker; no verb here does. The skill text reads only the lines these verbs print.

_WORKER_STALLED = "E-CLK-WORKER-STALLED"
_TEXT_CHECK = "E-CLK-TEXT-CHECK"
_STUB, _STUB_COPY = "texts.md", "texts-stub.md"
_PREPARED, _FAILURES = "texts-prepared.json", "texts-failures.json"
_PROMPT_FILES = ("prompts/clickup-text.md", "prompts/clickup-text-r2.md")
_WORKER_IDS = ("clickup-text-1", "clickup-text-2")
# the verbs' own bookkeeping: what ``--prepare`` records is every other file of the run folder, outside ``guard/``
_BOOKKEEPING = frozenset(
    {"state.json", "record.md", "result.md", "run.lock", _STUB, _PREPARED, _FAILURES}
)
# the words the planning skill's worker verb answers with (design 15) and this verb's own
_INSTALL_CHANGED, _GUARD_NOT_RUN = "install-changed", "guard-not-run"
_NO_OUTPUT, _FOREIGN_CHANGE, _PROMPT_MARKER = (
    "no-output",
    "foreign-change",
    "prompt-marker",
)
_NAMED_FILES = 20


def _stalled(cause, **fields):
    return _Stop(_WORKER_STALLED, cause=cause, **fields)


def _digest(path):
    try:
        return state.sha256(path)
    except OSError:
        return "absent"


def _read_text(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except (OSError, ValueError):
        return None


def _texts_desired(run_dir):
    desired = _run_file(run_dir, "desired.json")
    items = desired.get("items")
    if not (
        isinstance(items, list)
        and items
        and all(
            isinstance(i, dict)
            and isinstance(i.get("key"), list)
            and isinstance(i.get("name"), str)
            for i in items
        )
    ):
        raise state.StateError(state.STATE_INVALID, "desired.json has no items")
    return desired


def _feature_files(facts, desired):
    """``(paths, omitted ids)``: the planning run's ``handoff/features/<feature id>.md`` that exist, and the ids that have none.

    The planning skill's first increment writes none of these files (design 12.6), so a missing file is the usual case
    and is recorded, never an error."""
    flags = facts.get("flags")
    plan_run = flags.get("plan_run") if isinstance(flags, dict) else None
    found, omitted = [], []
    for item in desired["items"]:
        if item["key"][0] != "feature":
            continue
        fid = item["key"][1]
        path = None
        if isinstance(fid, str) and _ID.fullmatch(fid) and plan_run:
            path = Path(plan_run) / "handoff" / "features" / f"{fid}.md"
        if path is not None and path.is_absolute() and path.is_file():
            found.append(str(path))
        else:
            omitted.append(fid)
    return found, omitted


def _people_for_check(config, plan):
    """``{person id: {name, aliases}}`` in the plan's order: the planning name, then the team file's aliases."""
    planned = {p["id"]: p["name"] for p in plan.get("people") or []}
    out = {}
    for pid in [*planned, *(p for p in config["people"] if p not in planned)]:
        aliases = list(config["people"].get(pid, {}).get("aliases", []))
        name = planned.get(pid) or (aliases.pop(0) if aliases else None)
        if name:
            out[pid] = {"name": name, "aliases": aliases}
    return out


def _snapshot(run_dir, state_root, key):
    """What ``--check`` compares: every file of the run folder but the verbs' own and ``guard/``, and the records of the
    iteration and of the state root that a worker has no business with."""
    files = {}
    for folder, dirs, names in os.walk(run_dir):
        rel_dir = Path(folder).relative_to(run_dir).as_posix()
        if rel_dir == "guard":
            dirs[:] = []
            continue
        for name in names:
            rel = name if rel_dir == "." else f"{rel_dir}/{name}"
            if rel not in _BOOKKEEPING:
                files[rel] = _digest(Path(folder) / name)
    outside = {
        f"{key}/{name}": _digest(state_root / key / name)
        for name in ("journal.jsonl", "mapping.json", "rulings.tsv")
    }
    outside["iterations.jsonl"] = _digest(state_root / "iterations.jsonl")
    return {"files": files, "state": outside}


def _changed(before, after):
    out = []
    for part in ("files", "state"):
        old, new = before.get(part) or {}, after[part]
        prefix = "" if part == "files" else "state:"
        out += [prefix + n for n in sorted({*old, *new}) if old.get(n) != new.get(n)]
    return out


def _restore(filled, stub, keys):
    """``stub`` with the fill markers of the blocks of ``keys`` put back; every other block keeps the worker's text.

    A filled file whose text outside the markers is not the stub's cannot be split, so the whole stub comes back."""
    frags = texts._fragments(filled, stub) if filled is not None else None
    if frags is None:
        return stub
    pieces = texts._FILL_MARKER.split(stub)
    markers = texts._FILL_MARKER.findall(stub)
    blocks = [json.loads(h) for h in re.findall(r"(?m)^## (.*)$", stub)]
    out = [pieces[0]]
    for index, marker in enumerate(markers):
        out.append(marker if blocks[index // 2] in keys else frags[index])
        out.append(pieces[index + 1])
    return "".join(out)


def _prepared_record(run_dir):
    data = None
    text = _read_text(run_dir / _PREPARED)
    if text is not None:
        try:
            data = json.loads(text)
        except ValueError:
            data = None
    if not (isinstance(data, dict) and data.get("job") in (1, 2)):
        raise state.StateError(
            state.STATE_INVALID, "texts --prepare has not run for this run"
        )
    return data


def _worker_runner(ctx):
    return ctx.runner or subprocess.run


def _jargon():
    return json.loads(
        (state.SKILL_BASE / "data" / "jargon.json").read_text(encoding="utf-8")
    )


def _texts_prepare(ctx):
    run_dir, args = ctx.run_dir, ctx.args
    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
    facts = _run_file(run_dir, "facts.json")
    desired = _texts_desired(run_dir)
    try:
        stub = texts.make_stub(desired)
    except texts.TextError as error:
        raise _plan_shape(str(error)) from None
    job, failures, filled = 1, [], None
    if args.retry:
        before = _prepared_record(run_dir)
        doc = _read_json_file(run_dir / _FAILURES)
        if (
            before["job"] != 1
            or doc is None
            or doc.get("job") != 1
            or not doc["failures"]
            or _read_text(run_dir / _STUB_COPY) != stub
        ):
            raise state.StateError(
                state.STATE_INVALID,
                "there is no first check to give back (run texts --prepare, then texts --check)",
            )
        job, failures = 2, doc["failures"]
        if doc.get("restore") == "all":
            filled = None
        else:
            keys = [f["key"] for f in failures if f["key"] is not None]
            filled = _restore(_read_text(run_dir / _STUB), stub, keys)
    found, omitted = _feature_files(facts, desired)
    paths = [str(run_dir / "desired.json"), *found]
    prompt_rel = _PROMPT_FILES[job - 1]
    template = (
        state.SKILL_BASE / "templates" / "prompts" / "prompt-clickup-text.md"
    ).read_text(encoding="utf-8")
    values = {
        "STUB": str(run_dir / _STUB),
        "INPUTS": "\n".join(f"- {p}" for p in paths),
        "ITEM_COUNT": str(len(desired["items"])),
        "RULES": texts.rules_text(_jargon()),
        "TITLES": texts.data_block(desired),
        "REPLACEMENT": texts.failure_notes(failures),
    }
    prompt = texts.fill_prompt(template, values)
    if (
        "@@" in prompt
    ):  # a title or a path that holds a marker: nothing is written and no worker starts
        raise _stalled(_PROMPT_MARKER)
    _put(run_dir / prompt_rel, prompt)
    _put(run_dir / _STUB_COPY, stub)
    _put(run_dir / _STUB, stub if filled is None else filled)
    if (
        not args.retry and (run_dir / _FAILURES).exists()
    ):  # a new job forgets an old check
        _put_json(
            run_dir / _FAILURES,
            {"v": 1, "run": ctx.run_id, "job": 0, "failures": []},
        )
    ctx.inputs += [str(p) for p in paths]
    ctx.outputs += [prompt_rel, _STUB, _STUB_COPY]
    ctx.step_ended = False
    worker_id = _WORKER_IDS[job - 1]
    done = texts.worker_step(
        "prepare",
        "S3",
        run_dir,
        worker_id,
        {
            "prompt": run_dir / prompt_rel,
            "stub": run_dir / _STUB,
            "inputs": paths,
            "root": ctx.project_root,
        },
        config,
        runner=_worker_runner(ctx),
        home=ctx.home,
    )
    if not done["ok"]:
        raise _stalled(done["cause"])
    state_root = state.check_state_root(config["state_root"])
    key = state.read_state(run_dir)["iteration_key"]
    _put_json(
        run_dir / _PREPARED,
        {
            "v": 1,
            "run": ctx.run_id,
            "job": job,
            "worker_id": worker_id,
            "agent": config["text_worker"],
            "prompt": prompt_rel,
            "inputs": paths,
            "omitted_features": omitted,
            "items": len(desired["items"]),
            "state_root": str(state_root),
            "iteration_key": key,
            "snapshot": _snapshot(run_dir, state_root, key),
        },
    )
    ctx.outputs.append(_PREPARED)
    return {"agent": config["text_worker"]}


def _read_json_file(path):
    text = _read_text(path)
    try:
        data = json.loads(text) if text is not None else None
    except ValueError:
        data = None
    ok = isinstance(data, dict) and isinstance(data.get("failures"), list)
    return data if ok else None


def _give_back(ctx, prepared, cause, failures, restore):
    """The first failure of a job is given back once; the second stops the run."""
    if prepared["job"] == 2:
        if cause != "check":
            raise _stalled(cause)
        first = failures[0]
        raise _Stop(
            _TEXT_CHECK,
            item="/".join(first["key"]) if first["key"] else None,
            rule=first["rule"],
            failures=len(failures),
        )
    _put_json(
        ctx.run_dir / _FAILURES,
        {
            "v": 1,
            "run": ctx.run_id,
            "job": 1,
            "cause": cause,
            "restore": restore,
            "failures": failures,
        },
    )
    ctx.outputs.append(_FAILURES)
    ctx.step_ended = False
    blocks = {json.dumps(f["key"]) for f in failures}
    given = {"result": "retry", "failing": len(blocks)}
    return given if cause == "check" else {**given, "cause": cause}


def _block_run(ctx, cause):
    """Record in ``state.json`` that this run cannot go on, so every later verb of it refuses; then stop."""
    current = state.read_state(ctx.run_dir)
    current["blocked"] = {"code": _WORKER_STALLED, "cause": cause}
    state._write_state(ctx.run_dir, current)
    ctx.values["next"] = _command(ctx)
    raise _stalled(cause)


def _trusted_config(ctx, prepared):
    """The team file copy of the run, or None when it is not the file ``--prepare`` saw (or cannot be read).

    The planning driver is found through it, so a copy that changed is never used to find one."""
    path = ctx.run_dir / "config.lock.json"
    if _digest(path) != prepared["snapshot"]["files"].get("config.lock.json"):
        return None
    try:
        return team_config.load(path, home=ctx.home)
    except team_config.ConfigError:
        return None


def _texts_check(ctx):
    run_dir = ctx.run_dir
    # Only what the end call and the comparison need is read first: the verbs' own record, and the team file copy
    # (through its hash). The files a worker could have changed are read after the comparison has named them.
    prepared = _prepared_record(run_dir)
    ctx.inputs += prepared["inputs"]
    stub_path = run_dir / _STUB
    state_root, key = Path(prepared["state_root"]), prepared["iteration_key"]
    if prepared.get("complete_sha256") == _digest(stub_path) and not _changed(
        prepared["snapshot"], _snapshot(run_dir, state_root, key)
    ):  # a second check of a passed job, nothing else changed
        ctx.step_ended = True
        return {"result": "pass", "items": prepared["items"]}
    config = _trusted_config(ctx, prepared)
    ended = {"ok": True, "cause": ""}
    if config is not None:
        ended = texts.worker_step(
            "end",
            "S3",
            run_dir,
            prepared["worker_id"],
            {},
            config,
            runner=_worker_runner(ctx),
            home=ctx.home,
        )
    cause = ended["cause"]
    if cause == _INSTALL_CHANGED:
        _block_run(ctx, cause)
    changed = _changed(prepared["snapshot"], _snapshot(run_dir, state_root, key))
    if changed:
        named = json.dumps(changed[:_NAMED_FILES])
        more = len(changed) - _NAMED_FILES
        state._append_record(
            run_dir,
            f"{_iso(ctx.now())} texts {_FOREIGN_CHANGE} files={named}"
            + (f" and {more} more" if more > 0 else ""),
        )
        raise _stalled(_FOREIGN_CHANGE, files=len(changed))
    if config is None:  # the copy cannot be read although it is the one that was saved
        raise state.StateError(state.STATE_INVALID, "config.lock.json cannot be read")
    if not ended["ok"] and cause != _GUARD_NOT_RUN:
        raise _stalled(cause)
    desired = _texts_desired(run_dir)
    plan = _run_file(run_dir, "inputs/plan-projection.json")
    stub = _read_text(run_dir / _STUB_COPY)
    if stub is None:
        raise state.StateError(state.STATE_INVALID, "texts-stub.md cannot be read")
    jargon, people = _jargon(), _people_for_check(config, plan)
    filled = _read_text(stub_path)
    judged = (
        texts.check(filled, stub, desired, people, jargon) if filled is not None else []
    )
    if (
        filled is None
        or texts.MARK_WHAT_WHY in filled
        or texts.MARK_ACCEPTANCE in filled
    ):
        left = [f for f in judged if f["detail"] == "a fill marker is left"]
        return _give_back(
            ctx,
            prepared,
            _NO_OUTPUT,
            left
            or [{"key": None, "rule": _NO_OUTPUT, "detail": "the stub was not filled"}],
            "blocks",
        )
    if not ended["ok"]:
        gone = {
            "key": None,
            "rule": _GUARD_NOT_RUN,
            "detail": "the guard logged no allowed edit, so the whole stub is written again",
        }
        return _give_back(ctx, prepared, _GUARD_NOT_RUN, [gone], "all")
    if judged:
        return _give_back(ctx, prepared, "check", judged, "blocks")
    whole = "Status: complete" + filled[len("Status: incomplete") :]
    _put(stub_path, whole)
    _put_json(run_dir / _PREPARED, {**prepared, "complete_sha256": _digest(stub_path)})
    ctx.outputs += [_STUB, _PREPARED]
    ctx.step_ended = True
    return {"result": "pass", "items": len(desired["items"])}


@register("texts")
def _texts(ctx):
    """``texts --prepare|--check --run <dir>``: S3 (design 15). ``--prepare`` ends ``ok`` with the step still open; only a
    pass of ``--check`` ends the step. Neither verb reads or writes ClickUp, and neither starts the worker."""
    return _texts_prepare(ctx) if ctx.args.prepare else _texts_check(ctx)


# --- the preview verb (S4, design 10.5) --------------------------------------------------
#
# preview makes no ClickUp request. It reads desired.json, rollover.json, handmade.json, the filled texts.md, the read
# snapshot the desired items name and the iteration's mapping.json, and writes (each by temporary file and rename):
#   preview.json  {v, run, list_id, due_ms, unchanged [item key], rows [{action p-nn, item_key, kind, parent_key,
#                  requires [p-nn], issues, recovery_line, body {name, markdown_description, status, priority, tags,
#                  due_date, assignees, custom_fields}}]}
#   changes.json  {v, run, rows [{action r-nn, task_id, item_key, iteration_key, kind (close, comment, close-duplicate or
#                  update-text), list, seen {status, assignee_ids, name, parent_clickup_id, desc_sha256}, new, comment
#                  {text, sha256, marker} or null, requires [action ids]}]}
#   handmade.json derive's file with a ``comment`` {text, sha256, marker} added to each offer {id, action}
#   preview.md, rollover.md, handmade.md  each ending with its one approval-lines block
# and puts the three digests in state.json ``codes`` ({kind: {code, digest} or null}). The block says that approvals are
# not built in this version.

_PREVIEW_TEMPLATES = (
    "preview.md",
    "rollover.md",
    "handmade.md",
    "close-comment.md",
    "parent-close-comment.md",
)
_OWNER_KINDS = (
    ("preview.md", ("push", "rollover", "handmade")),
    ("rollover.md", ("rollover",)),
    ("handmade.md", ("handmade",)),
)
# The ClickUp read rows each verb of increment C-1 uses (design 14). A row still UNVERIFIED in data/api-surface.json is a
# finding of part 4 of the preview; the list shrinks as C-0's live read records a row.
C1_READS = (
    ("intake", "get_user"),
    ("intake", "get_members"),
    ("intake", "get_list"),
    ("import", "get_task"),
    ("read", "list_tasks"),
    ("read", "get_task"),
    ("derive", "get_task"),
    ("status", "list_tasks"),
    ("status", "get_task"),
    ("finish", "list_tasks"),
)


def pending_reads(rows=None):
    """``[{verb, method, path, row, note}]``: each read of ``C1_READS`` whose row of ``data/api-surface.json`` is UNVERIFIED."""
    if rows is None:
        rows = json.loads(
            (state.SKILL_BASE / "data" / "api-surface.json").read_text(encoding="utf-8")
        )["rows"]
    by_id = {r["id"]: r for r in rows}
    return [
        {
            "verb": verb,
            "method": by_id[row]["method"],
            "path": by_id[row]["path"],
            "row": row,
            "note": by_id[row].get("note", ""),
        }
        for verb, row in C1_READS
        if row in by_id and by_id[row]["status"] == "UNVERIFIED"
    ]


def _previous_info(state_root, facts):
    """What the preview says of the previous iteration: its key, title and list id (read from its mapping)."""
    prev = facts.get("previous") or {}
    info = {
        "key": prev.get("key"),
        "from": prev.get("from"),
        "escalation": prev.get("escalation"),
        "title": None,
        "list_id": None,
    }
    mapping = (
        journal._read_mapping(state_root / prev["key"]) if prev.get("key") else None
    )
    if mapping:
        info["title"] = (mapping.get("iteration") or {}).get("title")
        info["list_id"] = (mapping.get("list") or {}).get("id")
    return info


@register("preview")
def _preview(ctx):
    """``preview --run <dir>``: S4. See the block above for what it writes; it never reads or writes ClickUp."""
    run_dir = ctx.run_dir
    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
    facts = _run_file(run_dir, "facts.json")
    plan = _run_file(run_dir, "inputs/plan-projection.json")
    desired = _texts_desired(run_dir)
    rollover_ = _run_file(run_dir, "rollover.json")
    handmade = _run_file(run_dir, "handmade.json")
    live = f"live/clickup-{desired['live_generation']}.json"
    clickup = _run_file(run_dir, live)
    filled = _read_text(run_dir / _STUB)
    if filled is None:
        raise state.StateError(state.STATE_INVALID, "texts.md cannot be read")
    ctx.inputs += [
        "config.lock.json",
        "facts.json",
        "inputs/plan-projection.json",
        "desired.json",
        "rollover.json",
        "handmade.json",
        _STUB,
        live,
    ]
    key = desired["iteration"]["key"]
    blocks = previews.read_blocks(filled, desired)
    rendered = previews.render_items(
        desired,
        blocks,
        _render_facts(config, plan, desired["iteration"], key),
        _item_templates(),
    )
    base = state.SKILL_BASE / "templates" / "build"
    state_root = Path(facts.get("state_root") or config["state_root"])
    own = journal._read_mapping(state_root / key) or {}
    pending = pending_reads()
    result = previews.build(
        {
            "run": ctx.run_id,
            "config": config,
            "plan": plan,
            "facts": facts,
            "desired": desired,
            "rollover": rollover_,
            "handmade": handmade,
            "rows": {r["id"]: r for r in clickup["tasks"]},
            "scope": clickup["scope"],
            "rendered": rendered,
            "templates": {
                n: (base / n).read_text(encoding="utf-8") for n in _PREVIEW_TEMPLATES
            },
            "mapped_people": {
                journal._key_text(i["item_key"]): i.get("person_id")
                for i in own.get("items", [])
            },
            "duplicates": [
                {"item_key": i["item_key"], "clickup_id": str(d["clickup_id"])}
                for i in own.get("items", [])
                for d in i.get("duplicates", [])
                if d.get("closed_at") is None
            ],
            "previous": _previous_info(state_root, facts),
            "pending": pending,
        }
    )
    machine = {
        "preview.json": result["preview"],
        "changes.json": result["changes"],
        "handmade.json": result["handmade"],
    }
    for name, value in machine.items():
        approvals.check_machine(value)
        _put_json(run_dir / name, value)
    for (
        name,
        _,
    ) in _OWNER_KINDS:  # a block with no codes yet: the digests ignore the block
        _put(run_dir / name, previews.with_codes(result["docs"][name], ""))
    full = {}
    for kind, (machine_name, owners) in approvals.BINDS.items():
        full[kind] = (
            approvals.digest(
                kind,
                ctx.run_id,
                run_dir / machine_name,
                {name: run_dir / name for name in owners},
            )
            if result["parts"][kind]
            else None
        )
    codes = {kind: (d[:12] if d else None) for kind, d in full.items()}
    no_push = bool(desired["no_push"])
    for name, kinds in _OWNER_KINDS:
        text = previews.with_codes(
            result["docs"][name], previews.code_lines(kinds, codes, no_push)
        )
        approvals.check_codes_only_in_block(text, [c for c in codes.values() if c])
        _put(run_dir / name, text)
    current = state.read_state(run_dir)
    current["codes"] = {
        kind: ({"code": codes[kind], "digest": full[kind]} if full[kind] else None)
        for kind in state.CODE_KEYS
    }
    state._write_state(run_dir, current)
    ctx.outputs += [*machine, *(name for name, _ in _OWNER_KINDS)]
    ctx.inputs.append(
        "handmade.json"
    )  # hashed again after this verb rewrote it, so a repeat finds it unchanged
    counts = result["counts"]
    return {
        "items": counts["items"],
        "creates": counts["creates"],
        "unchanged": counts["unchanged"],
        "updates": counts["updates"],
        "changes": counts["changes"],
        "handmade": counts["handmade"],
        "findings": counts["findings"],
        "no_push": no_push,
        "pending_reads": len(pending),
    }


# --- the resume and status verbs (design 3, 6 and 14) ------------------------------------
#
# Both name their run by id. The team file, read only for its ``state_root``, says where
# ``<state_root>/<iteration key>/runs/<run id>`` is, and it must be the very file the run started with (its bytes equal
# the run's ``config.lock.json``). Neither goes through ``_prepare``: each finds its run, takes ``run.lock`` itself (or
# both locks with ``--take-over``) and calls ``refuse_if_blocked``. ``resume`` makes no request at all. ``status`` makes
# GET requests only and writes ``status/<stamp>.md`` and nothing else (``READ_ONLY``: no record line, no state.json entry,
# no result.md). Neither writes the planning run's contract: the lock they take has the form ``resume`` or ``status``.

_STEP_NAME = {
    "S0": "intake",
    "S1": "read",
    "S2": "derive",
    "S3": "texts",
    "S4": "preview",
    "S5": "approve",
    "S6": "push",
    "S7": "rollover",
    "S8": "hand-made",
    "S9": "finish",
}
# The verb that runs a step again. S5 to S8 are not built in this version, so a run goes from S4 to ``finish``.
_STEP_VERB = {step: _STEP_NAME[step] for step in ("S0", "S1", "S2", "S3", "S4")}
_NOT_BUILT = ("S5", "S6", "S7", "S8")
_NO_APPROVALS = (
    "approvals are not built in this version, so this preview is a report only"
)


def _find_run(ctx):
    """The run folder of ``--run-id`` under the team file's state root, when the team file is the run's own."""
    args = ctx.args
    config = team_config.load(args.config, home=ctx.home)
    if not state.RE_RUN_ID.fullmatch(args.run_id):
        raise _Stop("E-CLK-RUN-NOT-FOUND")
    state_root = state.check_state_root(config["state_root"])
    found = [
        p
        for p in sorted(state_root.glob(f"*/runs/{args.run_id}"))
        if not p.parent.parent.name.startswith("_") and (p / "state.json").is_file()
    ]
    if not found:
        raise _Stop("E-CLK-RUN-NOT-FOUND")
    source, _ = team_config.resolve(args.config, ctx.home)
    try:
        same = state.sha256(source) == state.sha256(found[0] / "config.lock.json")
    except OSError:
        same = False
    if not same:  # a team file the run did not start with
        raise _Stop("E-CLK-CONFIG-INVALID", key="config")
    return found[0]


def _lock_run(ctx, run_dir):
    """Take ``run.lock`` as the first verb of this invocation; with ``--take-over``, move both locks first.

    A held lock without ``--take-over`` is ``E-CLK-RUN-LOCKED`` and is left as it was found: nothing is attached and
    nothing is written in the run. After a take-over this verb keeps ``run.lock`` and lets ``writer.lock`` go at once."""
    args = ctx.args
    ctx.run_id = args.run_id  # the block of a stop names the run
    if not getattr(args, "take_over", False):
        ctx.take_lock(run_dir, ctx.verb)
        return
    held = state.held_lock(run_dir / "run.lock")
    owner = state.take_over(run_dir, args.source, _session(ctx.env))
    who = {"by": args.by, "channel": args.channel, "at": args.at}
    if args.relayed_by:
        who["relayed_by"] = args.relayed_by
    state._append_record(
        run_dir,
        f"{state._iso(state._now())} take-over "
        + " ".join(f"{k}={json.dumps(v, ensure_ascii=False)}" for k, v in who.items()),
    )
    if held is None:  # no run.lock was there to move
        ctx.take_lock(run_dir, "resume")
    else:
        ctx.lock, ctx.form = owner, "resume"
        ctx.attach(run_dir)
    writer = run_dir.parents[2] / "writer.lock"
    moved = state.held_lock(writer)
    if moved and moved.get("verb") == "take-over" and moved.get("run") == ctx.run_id:
        state.release(writer, owner)


def _later_steps(current, first):
    """``first`` and every later step that is recorded or required (the rule of ``state.stale``)."""
    if first is None:
        return []
    return [
        s
        for s in state.STEPS[state.STEPS.index(first) :]
        if s == first or s in current["steps"] or s in state.REQUIRED_STEPS
    ]


@register("resume")
def _resume(ctx):
    """``resume --run-id <id>``: find the run, take its lock, check the plan, mark what is stale, say what runs next.

    It recomputes, never trusts a recorded end: the planning run's plan hash against the one S0 recorded
    (``E-CLK-PLAN-NOT-READY`` when it differs) and every recorded input hash (``state.stale``). The first unfinished or
    stale step and every later one are marked unfinished in ``state.json``; with ``--refresh`` the marks start at S1 and
    the generation counter goes up, so the next ``read`` writes the next live generation. It makes no request, records no
    approval or ruling and writes nothing in ClickUp. S3 is sent to ``texts --prepare`` and never to ``--check``: after a
    ``preview`` the new files of S4 would look like foreign changes to a check. S5 to S8 are not built: from S4 on the
    next verb is ``finish``."""
    args = ctx.args
    run_dir = _find_run(ctx)
    _lock_run(ctx, run_dir)
    refuse_if_blocked(ctx)
    current = state.read_state(run_dir)
    recorded, plan_run = current.get("plan_hash"), ctx.start_flags().get("plan_run")
    if not (isinstance(recorded, str) and recorded and plan_run):
        raise state.StateError(
            state.STATE_INVALID, "the run holds no plan hash or planning run"
        )
    if inputs.plan_hash(plan_run) != recorded:
        raise _Stop("E-CLK-PLAN-NOT-READY", condition="plan hash changed")
    first = state.stale(run_dir)
    if args.refresh and (first is None or state.STEPS.index(first) > 1):
        first = "S1"
    later = _later_steps(current, first)
    # a step that never ran has no entry to mark: ``state.stale`` counts the required ones as unfinished already
    marked = [s for s in later if (current["steps"].get(s) or {}).get("ended")]
    if marked or args.refresh:
        for step in marked:
            current["steps"][step]["ended"] = False
        if args.refresh:
            current["gen"] = current.get("gen", 1) + 1
        state._write_state(run_dir, current)
    fields = {
        "run": ctx.run_id,
        "next": None if first is None else _STEP_VERB.get(first, "finish"),
        "stale": ",".join(later) or None,
    }
    if first == "S3":
        fields["mode"] = "prepare"
    fields["refresh"] = bool(args.refresh)
    if args.take_over:
        fields["take_over"] = True
    return fields


def _optional_json(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _known_assignees(run_dir, state_root):
    """``{task id: assignee ids the run knew or planned}``, or None when there is no preview to compare with.

    Union of the ids a mapping holds, the ids the preview planned for an item (``desired.json``) and the ids the live
    snapshot the preview was built on showed (design 7: the value seen at preview)."""
    desired = _optional_json(run_dir / "desired.json")
    if desired is None or not (run_dir / "preview.json").is_file():
        return None
    known = {}

    def add(task_id, ids):
        known.setdefault(str(task_id), set()).update(str(i) for i in ids or [])

    for folder in journal._iteration_folders(state_root):
        for item in (journal._read_mapping(folder) or {}).get("items") or []:
            if isinstance(item, dict) and item.get("clickup_id"):
                add(item["clickup_id"], item.get("assignee_ids"))
    for item in desired.get("items") or []:
        mapped = item.get("mapping") or {}
        if mapped.get("clickup_id"):
            add(mapped["clickup_id"], (item.get("fields") or {}).get("assignees"))
    snapshot = _optional_json(
        run_dir / f"live/clickup-{desired.get('live_generation')}.json"
    )
    for row in (snapshot or {}).get("tasks") or []:
        add(row["id"], row.get("assignee_ids"))
    return known


def _item_names(state_root):
    """``{task id: "task alpha ceri"}`` for every item a mapping names."""
    names = {}
    for folder in journal._iteration_folders(state_root):
        for item in (journal._read_mapping(folder) or {}).get("items") or []:
            if isinstance(item, dict) and item.get("clickup_id"):
                names[str(item["clickup_id"])] = " ".join(map(str, item["item_key"]))
    return names


def _status_counts(run_dir):
    """The counts of the machine files the preview wrote (the ones a status can state exactly)."""
    counts = {}
    preview = _optional_json(run_dir / "preview.json")
    if preview is not None:
        counts["create"] = len(preview.get("rows") or [])
        counts["unchanged"] = len(preview.get("unchanged") or [])
    changes = _optional_json(run_dir / "changes.json")
    if changes is not None:
        kinds = [r.get("kind") for r in changes.get("rows") or []]
        counts.update(
            update=kinds.count("update-text"),
            close=kinds.count("close"),
            comment=kinds.count("comment"),
        )
    handmade = _optional_json(run_dir / "handmade.json")
    if handmade is not None:
        counts["handmade"] = sum(
            len(r.get("offers") or []) for r in handmade.get("handmade") or []
        )
    return counts


def _step_lines(current, later):
    lines = []
    for step in state.STEPS:
        entry = current["steps"].get(step)
        if step in _NOT_BUILT and entry is None:
            word = "not built in this version"
        elif step in later:
            word = (
                "not run yet"
                if entry is None
                else "started, not finished"
                if not entry.get("ended")
                else "finished, but an input changed, so it must run again"
            )
        else:
            word = "finished"
        lines.append(f"- {step} {_STEP_NAME[step]}: {word}")
    return "\n".join(lines)


@register("status")
def _status(ctx):
    """``status --run-id <id>``: read ClickUp again (GET requests only) and write ``status/<stamp>.md``, nothing else.

    A mapped task whose live assignees hold an id that the preview neither planned nor saw is listed as live drift: this
    skill never plans to remove it (design 7, N1). With no preview yet there is nothing to compare, and the file says so."""
    run_dir = _find_run(ctx)
    _lock_run(ctx, run_dir)
    refuse_if_blocked(ctx)
    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
    facts = _run_file(run_dir, "facts.json")
    current = state.read_state(run_dir)
    state_root = state.check_state_root(config["state_root"])
    client = ctx.client()
    rows = _read_listing(client, config, _search_scope(config, state_root))
    listed = len(rows)
    mapped = journal._mapped_ids(state_root, {})
    _read_mapped(client, rows, mapped)
    known, names = _known_assignees(run_dir, state_root), _item_names(state_root)
    drift = []
    if known is not None:
        for task_id, row in sorted(rows.items()):
            extra = [
                str(i)
                for i in row.get("assignee_ids") or []
                if task_id in mapped
                and task_id in known
                and str(i) not in known[task_id]
            ]
            if extra:
                drift.append((task_id, row, extra))
    unreadable = sorted(
        i for i, r in rows.items() if r["read"] in ("missing", "inaccessible")
    )
    first = state.stale(run_dir)
    later = _later_steps(current, first)
    if drift:
        drift_text = "\n".join(
            f"- {previews.one_line(row.get('name'))} ({names.get(task_id, 'task')}, "
            f"{row.get('url') or task_id}) has assignee id {', '.join(extra)} that the preview did not plan. "
            "It is left alone: this skill never plans to remove an assignee."
            for task_id, row, extra in drift
        )
    elif known is None:
        drift_text = "There is no preview yet, so there is nothing to compare with."
    else:
        drift_text = "None."
    reads = [r["read"] for r in rows.values()]
    live = (
        f"{previews.plural(listed, 'task')} listed in the lists searched; "
        f"{previews.plural(reads.count('direct'), 'mapped task')} read by id; "
        f"{previews.plural(len(unreadable), 'mapped task')} that could not be read."
    )
    verb = _STEP_VERB.get(first, "finish") if first else None
    if first is None:
        outcome, waits, escalations = "complete", [], []
    elif first == "S9" and any((current.get("codes") or {}).values()):
        outcome, waits, escalations = (
            "awaiting-approval",
            ["preview approval"],
            [_NO_APPROVALS.capitalize()],
        )
    else:
        outcome, waits, escalations = "partial", [], []
    ctx.values.update(
        outcome=outcome,
        waits=waits,
        escalations=escalations,
        counts=_status_counts(run_dir),
        next=None if first is None else _resume_command(ctx),
    )
    stamp = ctx.utcnow().strftime("%Y%m%d-%H%M%S")
    path = run_dir / "status" / f"{stamp}.md"
    for number in range(2, 100):  # a status file is never overwritten
        if not path.exists():
            break
        path = run_dir / "status" / f"{stamp}-{number}.md"
    template = (state.SKILL_BASE / "templates" / "build" / "status.md").read_text(
        encoding="utf-8"
    )
    iteration = (facts.get("iteration") or {}).get("title") or current["iteration_key"]
    text = previews.fill(
        template,
        {
            "RUN": ctx.run_id,
            "ITERATION": previews.one_line(iteration),
            "AT": _iso(ctx.now()),
            "STEPS": _step_lines(current, later),
            "LIVE": live,
            "DRIFT": drift_text,
            "UNREADABLE": "\n".join(
                f"- task {i} ({rows[i]['read']})" for i in unreadable
            )
            or "None.",
            "NEXT": f"The next verb is {verb}. Resume with: {_resume_command(ctx)}"
            if verb
            else "Every step has finished.",
        },
    )
    path.parent.mkdir(exist_ok=True)
    _put(path, text)
    return {
        "file": path.relative_to(run_dir).as_posix(),
        "tasks": listed,
        "drift": len(drift),
        "unreadable": len(unreadable),
    }


# --- the finish verb (S9, design 6, 7 and 12.3) ------------------------------------------
#
# ``finish --run <dir>`` ends a run. It takes one fresh listing of the search scope (GET requests only: it sends no
# write and deletes nothing), reports a duplicate (``E-CLK-DUPLICATE-FOUND``, a finding: outcome ``partial``), rebuilds
# ``receipt.json`` whole from the iteration's ``mapping.json`` and the journal events that carry this run's id, writes
# ``result.md`` (the block, then remarks as comment lines), sets the first line of ``record.md``, runs the planning
# ``worker`` verb's cleanup form once and ends the invocation: the framework releases ``run.lock``, writes the contract on
# a ``--plan-run`` start and prints the block last. A run that ``texts --check`` blocked still gets its cleanup before
# the block is reported as the stop. Exit: 0 ``complete``, 5 ``awaiting-approval``, 1 ``partial``, the stop's own code
# for a stop.

_DUPLICATE = "E-CLK-DUPLICATE-FOUND"
_RECEIPT = "receipt.json"
_STORY_KINDS = ("feature", "legacy-parent")
_WAIT_OF_CODE = {
    "push": "push approval",
    "rollover": "rollover approval",
    "handmade": "hand-made approval",
}


def _key_words(item_key):
    return previews.one_line(" ".join(str(part) for part in item_key))


def _link(task):
    """A task's link as one line (a link comes from ClickUp, so it is cleaned like any name), or its id."""
    return previews.one_line(task["url"]) or f"task {task['clickup_id']}"


def _cleanup(ctx, config):
    """The planning ``worker`` verb's cleanup form, once, for this run's folder. None when it answered ok, else the cause."""
    try:
        done = texts.worker_step(
            "cleanup",
            "S3",
            ctx.run_dir,
            "",
            {},
            config,
            runner=_worker_runner(ctx),
            home=ctx.home,
        )
    except Exception:
        return "driver-failed"
    return None if done["ok"] else done["cause"]


def _cleanup_note(cause):
    return (
        f"cleanup: the worker verb's cleanup form did not finish (cause {cause}); "
        "a guard pointer of this run may be left"
    )


def _journals(state_root, own_key, notes):
    """``{iteration key: {"folder", "events", "mapping"}}`` for every iteration folder that can be read.

    The run's own iteration must be readable (``E-CLK-STATE-INVALID`` otherwise); another iteration that cannot be read is
    left out and named in a note, because its closed and changed rows are then not in the receipt."""
    loaded = {}
    for folder in journal._iteration_folders(state_root):
        try:
            loaded[folder.name] = {
                "folder": folder,
                "events": journal.events(folder),
                "mapping": journal._read_mapping(folder) or {},
            }
        except state.StateError:
            if folder.name == own_key:
                raise
            notes.append(
                f"records of iteration {folder.name} cannot be read, so its closed and changed items are not in the receipt"
            )
    return loaded


def _duplicate_ids(loaded):
    """Every task id that an item's ``duplicates`` already names, closed or not, in any iteration."""
    ids = set()
    for found in loaded.values():
        for item in found["mapping"].get("items") or []:
            for dup in (item.get("duplicates") or []) if isinstance(item, dict) else []:
                if isinstance(dup, dict) and dup.get("clickup_id"):
                    ids.add(str(dup["clickup_id"]))
    return ids


def _duplicate_scan(ctx, config, state_root, key, loaded, items):
    """One fresh listing of the search scope and the duplicates in it.

    Returns ``(duplicates, scan)``. A duplicate group is one item (an iteration key and an item key) that two or more open
    tasks stand for: tasks carrying this team's recovery line of the item, and, for an item of this iteration, tasks with
    its exact name and parent that no mapping holds. A task that an item's ``duplicates`` already names, a task a person
    closed and any task of another team is left out. A listing stopped by the page cap is not a stop: ``scan`` says it was
    incomplete and the tasks that were listed are still scanned."""
    scope = _search_scope(config, state_root)
    tasks, complete = ctx.client().list_tasks(
        config["workspace_id"], scope, config["max_pages"]
    )
    rows, raw = {}, {}
    for task in tasks:
        if isinstance(task, dict) and task.get("id") is not None:
            task_id = str(task["id"])
            if task_id not in rows:
                rows[task_id], raw[task_id] = _task_row(task, task_id, "listed"), task
    skip = _duplicate_ids(loaded)
    mapped = journal._mapped_ids(state_root, {})
    live = {t: r for t, r in rows.items() if t not in skip and not r["closed"]}
    parsed = {
        t: journal.parse_recovery_line(r["recovery_line"] or "")
        for t, r in live.items()
    }
    groups = {}

    def group(iteration, item_key):
        return groups.setdefault(
            (iteration, json.dumps(item_key)),
            {"iteration_key": iteration, "item_key": item_key, "ids": set()},
        )

    for task_id, line in parsed.items():
        if line and line[0] == config["team_slug"]:
            group(line[1], journal._item_key_of_line(line))["ids"].add(task_id)
    for item in items:
        own_id = str(item["clickup_id"]) if item.get("clickup_id") else None
        if own_id is None or item.get("state") == "deleted-probe":
            continue
        parent = (
            str(item["parent_clickup_id"]) if item.get("parent_clickup_id") else None
        )
        for task_id, row in live.items():
            line = parsed[task_id]
            same_name = row["name"] == item.get("name") and row["parent"] == parent
            other = line and (
                line[1] != key or journal._item_key_of_line(line) != item["item_key"]
            )
            if task_id != own_id and task_id not in mapped and same_name and not other:
                group(key, item["item_key"])["ids"].add(task_id)
        found = groups.get((key, json.dumps(item["item_key"])))
        if found and own_id in live:
            found["ids"].add(own_id)
    duplicates = []
    for _, found in sorted(groups.items()):
        if len(found["ids"]) < 2:
            continue
        ordered = sorted(
            found["ids"], key=lambda t: (journal._created_ms(raw[t]) or 0, t)
        )
        duplicates.append(
            {
                "item_key": found["item_key"],
                "iteration_key": found["iteration_key"],
                "tasks": [
                    {
                        "clickup_id": t,
                        "url": rows[t]["url"],
                        "created_at": journal._created(raw[t]),
                    }
                    for t in ordered
                ],
            }
        )
    return duplicates, {"complete": bool(complete), "listed": len(rows), "lists": scope}


def _item_order(items):
    """Features first, each followed by its tasks (the order the push makes them), then anything left in mapping order."""
    by_key = {json.dumps(i["item_key"]): i for i in items}
    by_id = {str(i["clickup_id"]): i for i in items}
    children, roots = {}, []
    for item in items:
        # the parent is named by its item key, or only by its ClickUp id (an item made before its key was recorded)
        parent = by_key.get(json.dumps(item.get("parent_key"))) or by_id.get(
            str(item.get("parent_clickup_id"))
        )
        if parent is not None and parent is not item:
            children.setdefault(json.dumps(parent["item_key"]), []).append(item)
        else:
            roots.append(item)
    roots.sort(key=lambda i: i.get("kind") not in _STORY_KINDS)  # stable
    ordered = []
    for root in roots:
        ordered.append(root)
        ordered += children.get(json.dumps(root["item_key"]), [])
    ordered += [i for i in items if not any(i is o for o in ordered)]
    return ordered


def _imported_names(events):
    """``{item key as JSON: assignee names}`` of the last ``imported`` event of each item (a receipt keeps the names)."""
    names = {}
    for e in events:
        entry = e.get("entry") if e["ev"] == "imported" else None
        if isinstance(entry, dict) and not e.get("duplicate_id"):
            names[json.dumps(e["item_key"])] = [
                n for n in entry.get("assignees") or [] if isinstance(n, str)
            ]
    return names


def _created_entries(items, people, imported):
    by_key = {json.dumps(i["item_key"]): i for i in items}
    out = []
    for item in _item_order(items):
        parent = item.get("parent_clickup_id")
        if not parent and item.get("parent_key") is not None:
            parent = (by_key.get(json.dumps(item["parent_key"])) or {}).get(
                "clickup_id"
            )
        if item.get("person_id") in people:
            names = [people[item["person_id"]]]
        else:
            names = list(imported.get(json.dumps(item["item_key"])) or [])
        out.append(
            {
                "clickup_id": str(item["clickup_id"]),
                "url": item.get("url"),
                "name": item.get("name"),
                "parent": str(parent) if parent else None,
                "assignees": names,
                # as in the Iteration 4 receipt: a story (feature) item lists no issues, so each issue is counted once
                "issues": []
                if item.get("kind") in _STORY_KINDS
                else list(item.get("issues") or []),
                "type": "story" if item.get("kind") in _STORY_KINDS else "subtask",
                "item_key": item["item_key"],
                "assignee_ids": list(item.get("assignee_ids") or []),
            }
        )
    return out


def _run_changes(loaded, run_id):
    """``(closed, changed)``: each close and each other change that a ``verified`` event of this run settled.

    An item's ``verified`` after an ``intent`` with ``op: close`` is a close (also of a duplicate: its events carry a
    ``duplicate_id``); after ``reassign`` or ``update-text`` it is a change. The comment's SHA-256 is that of the last
    ``comment`` intent of the same item in this run."""
    closed, changed = [], []
    for name, found in sorted(loaded.items()):
        items = {
            json.dumps(i["item_key"]): i for i in found["mapping"].get("items") or []
        }
        pending, comment = {}, {}
        for e in found["events"]:
            if e["run"] != run_id:
                continue
            slot = (json.dumps(e["item_key"]), e.get("duplicate_id"))
            if e["ev"] == "intent":
                pending[slot] = e
                if e.get("op") == "comment":
                    comment[slot] = e.get("sent_sha256")
            elif e["ev"] == "verified":
                intent = pending.pop(slot, None) or {}
                item = items.get(slot[0]) or {}
                task_id = e.get("duplicate_id") or item.get("clickup_id")
                source = intent if e.get("duplicate_id") else item
                if intent.get("op") == "close":
                    closed.append(
                        {
                            "clickup_id": str(task_id) if task_id else None,
                            "url": source.get("url"),
                            "name": source.get("name"),
                            "iteration_key": name,
                            "at": e["at"],
                            "comment_sha256": comment.get(slot),
                        }
                    )
                elif intent.get("op") in ("reassign", "update-text"):
                    changed.append(
                        {
                            "clickup_id": str(task_id) if task_id else None,
                            "url": source.get("url"),
                            "kind": intent["op"],
                            "at": e["at"],
                        }
                    )
    return closed, changed


def _json_block(value):
    """A value as JSON for a template marker: nested lines are indented to sit under the key."""
    text = json.dumps(value, indent=2, ensure_ascii=False)
    return text.replace("\n", "\n  ")


def _receipt_text(values):
    template = (state.SKILL_BASE / "templates" / "build" / _RECEIPT).read_text(
        encoding="utf-8"
    )
    text = previews.fill(
        template, {name: _json_block(value) for name, value in values.items()}
    )
    json.loads(text)  # a receipt that is not JSON is never written
    return text


def _set_first_line(run_dir, complete):
    """``Status: complete`` when the outcome is complete, else ``Status: incomplete``: a later finish can undo an earlier one."""
    path = run_dir / "record.md"
    word = "Status: complete" if complete else "Status: incomplete"
    try:
        first, newline, rest = path.read_text(encoding="utf-8").partition("\n")
    except FileNotFoundError:
        first, newline, rest = None, "\n", ""
    if first != word:
        state._atomic_write(path, word + newline + rest)


def _sentences(duplicates, unknown, rulings, unfinished, resume):
    """One sentence per thing that waits on a person (the ``escalations`` of the block)."""
    out = []
    for found in duplicates:
        links = " and ".join(_link(t) for t in found["tasks"])
        out.append(
            f"{_DUPLICATE}: {_key_words(found['item_key'])} exists {len(found['tasks'])} times ({links}). "
            "Close one of them with a comment; do not delete it, because it may hold logged time."
        )
    for item in unknown:
        out.append(
            f"{_key_words(item['item_key'])} was sent to ClickUp but no answer came back and no task carries its "
            "recovery line; look for it in ClickUp by hand before anything is pushed."
        )
    for finding in rulings:
        what = _key_words(finding["item_key"]) if finding.get("item_key") else "an item"
        out.append(
            f"{finding['code']}: {what} needs a ruling before anything can be pushed; the finding is in part 4 of the preview."
        )
    if unfinished:
        out.append(
            f"Steps {', '.join(unfinished)} have not finished; continue with {resume}."
        )
    return out


@register("finish")
def _finish(ctx):
    """``finish --run <dir>``: S9. See the block above. The cleanup form runs once on every path that can find the driver."""
    done = {"cleanup": False}
    config = None
    try:
        refuse_if_blocked(ctx)
        config = team_config.load(ctx.run_dir / "config.lock.json", home=ctx.home)
        return _finish_run(ctx, config, done)
    except Exception:
        if not done["cleanup"]:
            done["cleanup"] = True
            try:
                config = config or team_config.load(
                    ctx.run_dir / "config.lock.json", home=ctx.home
                )
            except Exception:
                config = None
            cause = _cleanup(ctx, config) if config is not None else None
            if cause:
                ctx.notes.append(_cleanup_note(cause))
        raise


def _finish_run(ctx, config, done):
    run_dir = ctx.run_dir
    facts = _run_file(run_dir, "facts.json")
    plan = _run_file(run_dir, "inputs/plan-projection.json")
    current = state.read_state(run_dir)
    key = current["iteration_key"]
    state_root = state.check_state_root(config["state_root"])
    ctx.inputs += ["config.lock.json", "facts.json", "inputs/plan-projection.json"]
    loaded = _journals(state_root, key, ctx.notes)
    own = loaded.get(key) or {"events": [], "mapping": {}}
    items = [i for i in own["mapping"].get("items") or [] if isinstance(i, dict)]
    duplicates, scan = _duplicate_scan(ctx, config, state_root, key, loaded, items)
    people = {
        p["id"]: p["name"] for p in plan.get("people") or [] if isinstance(p, dict)
    }
    held = [
        i for i in items if i.get("clickup_id") and i.get("state") != "deleted-probe"
    ]
    closed, changed = _run_changes(loaded, ctx.run_id)
    iteration = facts.get("iteration") or {}
    flags = facts.get("flags") or {}
    receipt = {
        "LIST_ID": (own["mapping"].get("list") or {}).get("id") or config["list_id"],
        "SOURCE": {
            "plan_run": flags.get("plan_run"),
            "plan_hash": current.get("plan_hash"),
        },
        "RUN": ctx.run_id,
        "DUE": iteration.get("end"),
        "STATUS": config["status_open"],
        "CREATED": _created_entries(held, people, _imported_names(own["events"])),
        "CLOSED": closed,
        "CHANGED": changed,
        "DUPLICATES": duplicates,
    }
    _put(run_dir / _RECEIPT, _receipt_text(receipt))
    ctx.outputs.append(_RECEIPT)

    desired = _optional_json(run_dir / "desired.json") or {}
    rulings = [
        f
        for f in desired.get("findings") or []
        if isinstance(f, dict) and f.get("code") in (_AMBIGUOUS, _UNMAPPED)
    ]
    codes = current.get("codes") or {}
    pending = [
        k
        for k in state.CODE_KEYS
        if isinstance(codes.get(k), dict) and codes[k].get("code")
    ]
    unknown = [i for i in items if i.get("state") == "unknown"]
    unfinished = [s for s in state.stale(run_dir, every=True) if s != "S9"]
    if ctx.form == "plan-run":
        waits = ["preview approval"] if pending or rulings else []
    else:
        waits = [_WAIT_OF_CODE[k] for k in pending] or (
            ["preview approval"] if rulings else []
        )
    if duplicates or unknown or unfinished:
        outcome, status, exit_code = "partial", "ok", 1
    elif waits:
        outcome, status, exit_code = "awaiting-approval", "wait", 5
    else:
        outcome, status, exit_code = "complete", "ok", 0
    resume = _resume_command(ctx)
    escalations = [_NO_APPROVALS.capitalize()] if waits else []
    escalations += _sentences(duplicates, unknown, rulings, unfinished, resume)
    counts = _status_counts(run_dir)
    counts["unknown"] = len(unknown)
    preview = run_dir / "preview.md"
    follow = None
    if outcome != "complete":
        follow = resume + (f" (read {preview} first)" if preview.is_file() else "")
    ctx.values.update(
        outcome=outcome,
        counts=counts,
        waits=waits,
        escalations=escalations,
        next=follow,
    )
    ctx.line_status, ctx.exit_code = status, exit_code
    _set_first_line(run_dir, outcome == "complete")

    if scan["complete"]:
        ctx.notes.append(
            f"scan complete: {previews.plural(scan['listed'], 'task')} listed in {previews.plural(len(scan['lists']), 'list')}"
        )
    else:
        ctx.notes.append(
            f"scan incomplete: the listing stopped at the page cap (max_pages={config['max_pages']}), "
            f"so a duplicate on a page that was not read could not be seen ({previews.plural(scan['listed'], 'task')} were scanned)"
        )
    for found in duplicates:
        ctx.notes.append(
            f"duplicate: {_key_words(found['item_key'])} of iteration {found['iteration_key']} is held by "
            + ", ".join(
                f"task {t['clickup_id']} ({previews.one_line(t['url']) or 'no link'}, created {t['created_at'] or 'at an unknown time'})"
                for t in found["tasks"]
            )
        )
    for item in unknown:
        ctx.notes.append(
            f"unknown: {_key_words(item['item_key'])} has no ClickUp id and is not in the receipt"
        )
    ctx.notes.append(
        f"receipt to copy beside the published handoff: {run_dir / _RECEIPT}"
    )
    done["cleanup"] = True
    cause = _cleanup(ctx, config)
    if cause:
        ctx.notes.append(_cleanup_note(cause))
    ctx.note = f"receipt={json.dumps(str(run_dir / _RECEIPT))} outcome={outcome}"
    return {
        "outcome": outcome,
        "created": len(held),
        "closed": len(closed),
        "changed": len(changed),
        "duplicates": len(duplicates),
        "unknown": len(unknown),
        "scan": "complete" if scan["complete"] else "incomplete",
    }


def _check_usage(parser, args):
    """The usage stops that argparse cannot say (design 3): each one prints usage and writes nothing."""
    fail = parser.verb_parsers[args.verb].error
    for name in ("plan_run", "previous"):
        value = getattr(args, name, None)
        if value is not None and not (
            os.path.isabs(value) or (name == "previous" and value == "none")
        ):
            fail(f"--{name.replace('_', '-')} must be an absolute path")
    for name in ("iteration", "run_id", "run", "ruling"):
        value = getattr(args, name, None)
        if value is not None and not value.strip():
            fail(f"--{name.replace('_', '-')} must not be empty")
    flag = given = None
    if args.verb == "intake":
        flag, given = "--ruling", args.ruling is not None
    elif args.verb == "resume":
        flag, given = "--take-over", args.take_over
    if flag:
        words = ("source", "by", "channel", "at")
        if given and not all((getattr(args, name) or "").strip() for name in words):
            fail(f"{flag} needs --source, --by, --channel and --at")
        if given and args.verb == "resume" and args.channel == "relay":
            if not (args.relayed_by or "").strip():
                fail("--channel relay needs --relayed-by")
        if not given and any(getattr(args, n) for n in (*words, "relayed_by")):
            fail(
                f"--source, --by, --channel, --relayed-by and --at go only with {flag}"
            )
    if args.verb == "texts" and args.retry and not args.prepare:
        fail("--retry goes only with --prepare")


def main(
    argv=None,
    transport=None,
    runner=None,
    *,
    now=None,
    sleep=None,
    clock=None,
    env=None,
    home=None,
    project_root=None,
):
    """Run one verb. The C-0 positional order stays; the keyword arguments inject time, the environment and the
    two folders a lookup uses, so a test never reads the real ones. ``now`` is a ``time.time`` stand-in."""
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
        _check_usage(parser, args)
    except SystemExit as exit_:
        return int(exit_.code or 0)
    if args.verb == "probe":
        return probe(args, transport=transport, runner=runner)
    ctx = Context(
        args,
        transport,
        runner,
        now or time.time,
        sleep or time.sleep,
        clock or time.monotonic,
        os.environ if env is None else env,
        Path(home) if home is not None else Path.home(),
        Path(project_root) if project_root is not None else Path.cwd(),
    )
    return run_verb(ctx)


if __name__ == "__main__":
    sys.exit(main())
