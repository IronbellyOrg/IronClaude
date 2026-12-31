#!/usr/bin/env python3
"""Report chat models newly listed by the gateway, one stable name each.

Standard library only, so a scheduled job can run it from a plain checkout.
It reads the gateway's model list and local catalog files. It never calls a
model and never writes to a repository or issue.
"""

from __future__ import annotations

import argparse
import contextlib
import fcntl
import http.client
import json
import os
import re
import sys
import tempfile
import urllib.parse
import urllib.request
from datetime import datetime, timezone

CANDIDATES_SCHEMA = "gateway-model-candidates/1"
PARENT = "https://github.com/IronbellyOrg/IronClaude/issues/1455"
USUAL_NAME = re.compile(r"[A-Za-z0-9._/:-]{1,128}")
URL_VAR = "MODEL_WATCH_GATEWAY_URL"
KEY_VAR = "MODEL_WATCH_API_KEY"
TIMEOUT_SECONDS = 30
MENU_PREFIX = "claude-gw-"  # names of the local picker, never upstream names
MENU_SUFFIX = "[1m]"  # client-side context marker
CHAT_MODES = frozenset({"chat", "responses"})


class SettingError(Exception):
    """Bad usage, setting or file. The message never holds a value."""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # a redirect would carry the key elsewhere


# No proxy: only the two settings decide where the key goes. Certificate
# checks are the library default and there is no option to turn them off.
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())


def gateway_settings(environ=os.environ) -> tuple[str, str]:
    url = environ.get(URL_VAR, "")
    key = environ.get(KEY_VAR, "")
    bad = SettingError(f"missing or invalid {URL_VAR} or {KEY_VAR}")
    if not all("!" <= char <= "~" for char in url + key):
        raise bad
    try:
        parts = urllib.parse.urlsplit(url)
        parts.port  # raises for a port that is not a number in range
    except ValueError:
        raise bad from None
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise bad
    if parts.query or parts.fragment or not key:
        raise bad
    return url.rstrip("/"), key


def _fetch(url: str, key: str) -> bytes | None:
    request = urllib.request.Request(
        f"{url}/v1/models", headers={"Authorization": f"Bearer {key}"}
    )
    try:
        with OPENER.open(request, timeout=TIMEOUT_SECONDS) as response:
            return response.read() if response.status == 200 else None
    except (OSError, http.client.HTTPException, ValueError):
        return None


def parse_listing(body: bytes) -> tuple[str, set[str]]:
    """Return ("ok" | "incomplete" | "failed", names). Only "ok" has names."""
    failed = ("failed", set())
    try:
        reply = json.loads(body)
    except (ValueError, RecursionError):
        return failed
    rows = reply.get("data") if isinstance(reply, dict) else None
    if not isinstance(rows, list) or not rows:
        return failed
    names = [row.get("id") if isinstance(row, dict) else None for row in rows]
    if not all(isinstance(name, str) and name for name in names):
        return failed
    # Checked before the [1m] drop: a menu reply may mark all its rows [1m].
    if any(name.startswith(MENU_PREFIX) for name in names):
        return failed
    kept = {name for name in names if not name.endswith(MENU_SUFFIX)}
    if not kept:
        return failed
    if reply.get("has_more"):
        return "incomplete", set()
    return "ok", kept


def read_listing(listing_file=None, environ=os.environ) -> tuple[str, set[str]]:
    if listing_file is None:
        body = _fetch(*gateway_settings(environ))
    else:
        try:
            with open(listing_file, "rb") as handle:
                body = handle.read()
        except OSError:
            body = None
    return ("failed", set()) if body is None else parse_listing(body)


def load_catalogs(paths) -> list[dict] | None:
    """Return the catalogs in order, or None when any of them is unreadable."""
    catalogs = []
    for path in paths:
        try:
            with open(path, "rb") as handle:
                catalog = json.loads(handle.read())
        except (OSError, ValueError, RecursionError):
            return None
        if not isinstance(catalog, dict):
            return None
        if not all(isinstance(entry, dict) for entry in catalog.values()):
            return None
        catalogs.append(catalog)
    return catalogs


def _mode(entry) -> str | None:
    mode = entry.get("mode") if entry else None
    return mode if isinstance(mode, str) and mode else None


def kind_of(name: str, catalogs: list[dict]) -> str:
    """Return "chat", "not_chat" or "unknown" from exact, else qualified, keys."""
    exact = None
    for catalog in catalogs:  # a later file overrides an earlier one
        exact = _mode(catalog.get(name)) or exact
    if exact:
        modes = [exact]
    else:
        modes = [
            _mode(entry)
            for catalog in catalogs
            for key, entry in catalog.items()
            if key.endswith(f"/{name}")
        ]
        if not modes or None in modes:
            return "unknown"
    chat = [mode in CHAT_MODES for mode in modes]
    if all(chat):
        return "chat"
    return "unknown" if any(chat) else "not_chat"


HELD_REASONS = frozenset(
    {"visibility_changed", "kind_unknown", "not_chat", "unusual_name"}
)
STATE_FIELDS = frozenset(
    {
        "schema",
        "reference_observed_at",
        "access",
        "proposed_access",
        "known",
        "pending",
        "delivered",
        "held",
    }
)


def _is_names(value) -> bool:
    return isinstance(value, list) and all(
        isinstance(name, str) and name for name in value
    )


def _is_time(value) -> bool:
    """True for an ISO time with an offset; "Z" counts (Python 3.10 lacks it)."""
    if not isinstance(value, str):
        return False
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    try:
        return datetime.fromisoformat(value).utcoffset() is not None
    except ValueError:
        return False


def _read_json(path: str, what: str):
    try:
        with open(path, "rb") as handle:
            return json.loads(handle.read())
    except (OSError, ValueError, RecursionError):
        raise SettingError(f"{what} is missing or unreadable") from None


def write_private(path: str, payload: dict) -> None:
    """Replace path atomically with an owner-only JSON file."""
    handle_number, temporary = tempfile.mkstemp(
        dir=os.path.dirname(path) or ".", prefix=".model-watch-"
    )  # mkstemp creates the file readable by its owner only
    try:
        with os.fdopen(handle_number, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=1, sort_keys=True)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(temporary)
        raise


@contextlib.contextmanager
def locked(state_path: str):
    """Hold the state lock; yield the real state path, links resolved."""
    path = os.path.realpath(state_path)
    descriptor = os.open(path + ".lock", os.O_CREAT | os.O_RDWR, 0o600)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        yield path
    finally:
        os.close(descriptor)


def load_state(path: str) -> dict:
    state = _read_json(path, "state file")
    text_or_none = (str, type(None))
    if not (
        isinstance(state, dict)
        and set(state) == STATE_FIELDS
        and type(state["schema"]) is int
        and state["schema"] == 1
        and _is_time(state["reference_observed_at"])
        and isinstance(state["access"], text_or_none)
        and isinstance(state["proposed_access"], text_or_none)
        and _is_names(state["known"])
        and isinstance(state["pending"], dict)
        and all(_is_time(seen) for seen in state["pending"].values())
        and _is_names(state["delivered"])
        and len(state["delivered"]) == len(set(state["delivered"]))
        and set(state["delivered"]) <= set(state["pending"])
        and isinstance(state["held"], dict)
        and all(reason in tuple(HELD_REASONS) for reason in state["held"].values())
    ):
        raise SettingError("state file is wrongly shaped")
    # A name is in exactly one of the three sets. Anything else is damage, and
    # guessing which entry is right could report an old name as new.
    names = [*state["known"], *state["pending"], *state["held"]]
    if len(names) != len(set(names)) or "" in names:
        raise SettingError("state file contradicts itself")
    return state


def _require_label(access) -> None:
    if access is not None and not access.strip():
        raise SettingError("--access is empty")


def init(state_path: str, reference_path: str, access: str | None) -> None:
    """Write the first state from the reference. Reads no gateway."""
    _require_label(access)
    reference = _read_json(reference_path, "reference file")
    if not isinstance(reference, dict):
        raise SettingError("reference file is wrongly shaped")
    ids, history = reference.get("ids"), reference.get("history", [])
    if not (_is_names(ids) and ids and _is_names(history)):
        raise SettingError("reference ids and history must be lists of names")
    observed_at = reference.get("observed_at")
    if not _is_time(observed_at):
        raise SettingError("reference observed_at must be a time with an offset")
    with locked(state_path) as path:
        if os.path.lexists(path):
            raise SettingError("state file already exists")
        write_private(
            path,
            {
                "schema": 1,
                "reference_observed_at": observed_at,
                "access": access,
                "proposed_access": None,
                "known": sorted({*ids, *history}),
                "pending": {},
                "delivered": [],
                "held": {},
            },
        )


def _judge(state, scope: set, access: str, catalogs, now: str, full: bool) -> dict:
    """Return the state after one complete read. Nothing is ever removed.

    scope is what may be judged: the whole list, or the one named model.
    """
    known = set(state["known"])
    pending = dict(state["pending"])
    held = dict(state["held"])
    unseen = scope - known - set(pending) - set(held)
    proposed = state["proposed_access"]
    if access != state["access"]:  # not verified: judge nothing
        held.update(dict.fromkeys(unseen, "visibility_changed"))
        if full:
            proposed = access
    else:
        if full:
            proposed = None
        again = {n for n in scope if held.get(n) in ("kind_unknown", "not_chat")}
        for name in sorted(unseen | again):
            if name not in held and not USUAL_NAME.fullmatch(name):
                held[name] = "unusual_name"
            elif name.endswith("-contributor"):
                known.add(name)
                held.pop(name, None)
            elif catalogs is None:  # an unreadable file may change the answer
                held.setdefault(name, "kind_unknown")
            else:
                kind = kind_of(name, catalogs)
                if kind == "chat":
                    pending[name] = now
                    held.pop(name, None)
                else:
                    held[name] = "not_chat" if kind == "not_chat" else "kind_unknown"
    return {
        **state,
        "proposed_access": proposed,
        "known": sorted(known),
        "pending": pending,
        "held": held,
    }


def _entry(name: str, **fields) -> dict:
    return {"candidate_id": f"gateway-model:{name}", "upstream_id": name, **fields}


def _guard_output(out: str, protected: list) -> None:
    for path in protected:
        same_file = (
            os.path.exists(out) and os.path.exists(path) and os.path.samefile(out, path)
        )
        if same_file or os.path.realpath(out) == os.path.realpath(path):
            raise SettingError("--out names the state or an input file")


def _status(name: str, listed: set, candidates: list, held: dict, state: dict) -> str:
    """What a by-hand run says about its name; the first that applies."""
    if name not in listed:
        return "not_listed"
    if any(entry["upstream_id"] == name for entry in candidates):
        return "candidate"
    reason = held.get(name)
    if name.endswith("-contributor") or reason == "not_chat":
        return "ineligible"
    if reason or name in state["pending"]:  # waiting but not reported
        return "held"
    return "known"


def check(state_path, access, out, catalog_paths=(), listing=None, name=None) -> int:
    """One scheduled or by-hand run. Returns 0, or 1 for a failed read."""
    name = name or None  # an empty input on a scheduled run means every name
    lock_path = os.path.realpath(state_path) + ".lock"
    inputs = [state_path, lock_path, *catalog_paths]
    _guard_output(out, inputs if listing is None else [*inputs, listing])
    with contextlib.suppress(FileNotFoundError):
        os.unlink(out)  # an older result must never reach a consumer
    _require_label(access)
    if not os.path.isfile(state_path):
        raise SettingError("state file is missing")
    result, listed = read_listing(listing)
    catalogs = load_catalogs(catalog_paths)
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    candidates, held, named = [], [], {}
    newly_held = 0
    with locked(state_path) as path:
        state = load_state(path)
        if result == "ok" and not listed & set(state["known"]):
            result = "failed"  # wrong gateway or key
        if result == "ok":
            scope = listed if name is None else listed & {name}
            after = _judge(state, scope, access, catalogs, now, full=name is None)
            newly_held = len(set(after["held"]) - set(state["held"]))
            if after != state:
                write_private(path, after)
            reasons = {
                found: after["held"][found] for found in scope & set(after["held"])
            }
            if access == state["access"]:
                # A waiting name is reported only while today's catalog still
                # says chat. It keeps its place and first_seen either way.
                for found in sorted(scope & set(after["pending"])):
                    kind = kind_of(found, catalogs or [])
                    if kind == "chat":
                        entry = _entry(
                            found,
                            first_seen=after["pending"][found],
                            delivered=found in after["delivered"],
                        )
                        candidates.append(entry)
                    else:
                        reasons[found] = (
                            "not_chat" if kind == "not_chat" else "kind_unknown"
                        )
            held = [_entry(found, reason=reasons[found]) for found in sorted(reasons)]
            if name is not None:
                status = _status(name, listed, candidates, reasons, after)
                named = {"named": {"upstream_id": name, "status": status}}
    write_private(
        os.path.abspath(out),
        {
            "schema": CANDIDATES_SCHEMA,
            "checked_at": now,
            "result": result,
            "candidates": candidates,
            "held": held,
            "parent": PARENT,
            **named,
        },
    )
    catalog = "unreadable" if catalogs is None else "ok" if catalog_paths else "none"
    print(f"result={result}")
    print(f"candidates={len(candidates)}")
    print(f"undelivered={sum(not entry['delivered'] for entry in candidates)}")
    print(f"held={len(held)}")
    print(f"newly_held={newly_held}")
    print(f"catalog={catalog}")
    return 0 if result == "ok" else 1


@contextlib.contextmanager
def _updating(state_path: str):
    """Load the state under its lock and save it only when it changed."""
    if not os.path.isfile(state_path):
        raise SettingError("state file is missing")
    with locked(state_path) as path:
        state = load_state(path)
        before = json.dumps(state, sort_keys=True)
        yield state
        if json.dumps(state, sort_keys=True) != before:
            write_private(path, state)


def mark(state_path: str, name: str, kind: str) -> None:
    """Record a confirmed hand-over ("delivered"), finished work ("known"), or
    ask for a name to be handed over or judged again ("new")."""
    with _updating(state_path) as state:
        others = [found for found in state["delivered"] if found != name]
        if kind == "delivered":
            if name not in state["pending"]:
                raise SettingError("that name is not waiting")
            state["delivered"] = sorted([*others, name])
        elif kind == "new" and name in state["pending"]:
            state["delivered"] = others
        elif kind == "new":
            if name not in state["held"]:
                raise SettingError("that name is not held")
            state["held"][name] = "kind_unknown"  # the next check judges it
        elif name not in state["known"]:
            if name not in state["held"] and name not in state["pending"]:
                raise SettingError("that name is neither waiting nor held")
            state["held"].pop(name, None)
            state["pending"].pop(name, None)
            state["delivered"] = others
            state["known"] = sorted([*state["known"], name])


def accept_access(state_path: str, access: str) -> None:
    """Store the label a complete full check proposed. Held names stay held."""
    _require_label(access)
    with _updating(state_path) as state:
        if access != state["proposed_access"]:
            raise SettingError("no complete check has proposed that label")
        state["access"] = access
        state["proposed_access"] = None


class _Parser(argparse.ArgumentParser):
    def error(self, message):  # argparse messages repeat the given values
        self.print_usage(sys.stderr)
        self.exit(2, "error: invalid arguments\n")


def _run_init(args) -> int:
    init(args.state, args.reference, args.access)
    return 0


def _run_check(args) -> int:
    return check(args.state, args.access, args.out, args.catalog, args.listing, args.id)


def _run_mark(args) -> int:
    mark(args.state, args.id, args.kind)
    return 0


def _run_accept_access(args) -> int:
    accept_access(args.state, args.access)
    return 0


def _parser() -> argparse.ArgumentParser:
    parser = _Parser(description=__doc__.splitlines()[0], allow_abbrev=False)
    commands = parser.add_subparsers(required=True, metavar="command")

    command = commands.add_parser("init", allow_abbrev=False)
    command.add_argument("--state", required=True)
    command.add_argument("--reference", required=True)
    command.add_argument("--access")
    command.set_defaults(run=_run_init)

    command = commands.add_parser("check", allow_abbrev=False)
    command.add_argument("--state", required=True)
    command.add_argument("--access", required=True)
    command.add_argument("--out", required=True)
    command.add_argument("--id")
    command.add_argument("--catalog", action="append", default=[])
    command.add_argument("--listing")
    command.set_defaults(run=_run_check)

    command = commands.add_parser("mark", allow_abbrev=False)
    command.add_argument("--state", required=True)
    command.add_argument("--id", required=True)
    command.add_argument(
        "--as", dest="kind", required=True, choices=["delivered", "known", "new"]
    )
    command.set_defaults(run=_run_mark)

    command = commands.add_parser("accept-access", allow_abbrev=False)
    command.add_argument("--state", required=True)
    command.add_argument("--access", required=True)
    command.set_defaults(run=_run_accept_access)
    return parser


def main(argv=None) -> int:
    try:
        args = _parser().parse_args(argv)
        return args.run(args)
    except SettingError as error:
        print(f"error: {error}", file=sys.stderr)
    except Exception as error:  # its message may hold a name, address or key
        print(f"error: unexpected {type(error).__name__}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
