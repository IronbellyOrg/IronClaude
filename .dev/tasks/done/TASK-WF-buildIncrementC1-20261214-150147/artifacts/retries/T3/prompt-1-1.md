f638d274e8f575301f9a7a75af018d88e5a3b046
Review one task for spec compliance.

Task brief: 
Depends on: Task 1, Task 2

Create `SB/scripts/lib/config.py` and `TD/test_config.py` from DESIGN section 13 (13.1 to 13.7) and section 14 ("`lib/config.py`" row). Public: `DEFAULT_PATH` (`~/.config/superclaude/iteration-clickup.json`), `DEFAULTS` (every default of 13.2, including `text_worker` `iterplan-worker`, `planning_scripts` `sc-iteration-plan-protocol/scripts/iterplan.py`, `max_pages` 20, `min_interval_seconds` 1.0, `receipt_imports` empty, `writes` defaults; this constant is the only place in the skill that names the planning skill's agent and driver), `class ConfigError(key_path, code)` with `code` `E-CLK-CONFIG-MISSING` or `E-CLK-CONFIG-INVALID` (it never echoes a value), and `load(path=None, home=None) -> dict` (`home` replaces the home folder used to expand `~`; tests pass a temporary one). It is pure (no network, no clock). It follows a pointer file `{"schema": "iteration-clickup-pointer/1", "config_path": ...}` one level only; refuses a pointer to a pointer, an extra pointer key, a relative `config_path` and a missing target; refuses any key outside 13.2 at any level, a wrong type or pattern, a file over 64 KB or not a regular file, non-JSON text, a token-shaped value (a string starting `pk_`) anywhere, a missing or relative `state_root`, a `writer` not in `people`, a duplicated user id or alias, `due_local_time` not `HH:MM`, `priority` outside 1 to 4, non-positive `max_pages` or `min_interval_seconds`, `writes.move` true, a `receipt_imports` entry with a relative path, a bad `default_repo`, a start after its end or a path listed twice, and a `text_worker` or `planning_scripts` that breaks its pattern (an absolute path, `..`, a path starting `src/`, a capital letter). Add the fixture `TD/fixtures/config/team-full.json` (the DESIGN 13.7 example with made-up digit-string ids; leave the C-0 fixture `team-example.json` untouched because `test_probe_read.py` reads it). Parity cases (DV-R4): load the planning loader `PLANSKILL/scripts/lib/config.py` by file path under a unique module name in the test (a test may do what a script may not; read the planning loader first to find its pointer function, and load it with `importlib.util.spec_from_file_location` so it does not touch `sys.modules["lib"]`) and show that the same four pointer cases (a chain, an extra key, a relative path, a missing target) give the same refusal kind (invalid or missing) from both loaders.

Acceptance criteria:
T3.AC1: `load()` of `team-full.json` returns the dict with defaults filled; leaving out `text_worker` and `planning_scripts` gives the `DEFAULTS` values; a team file without `state_root` raises `E-CLK-CONFIG-INVALID` naming `state_root` (witness INV-001).
T3.AC2: Each refusal above is its own passing negative in `TD/test_config.py`; the message and `key_path` never contain the offending value (a sentinel `pk_` value is absent from every exception text).
T3.AC3: The four pointer parity cases pass against both loaders; `grep -rn "iterplan" SB --include=*.py --include=*.json --include=*.md` finds the planning agent and driver names only in `DEFAULTS` of `lib/config.py`.
T3.AC4: `E0 uv run pytest TD/test_config.py TD/test_probe_read.py -q` passes.
Global constraints: 
- Scope. Only increment C-1 (design section 18, row C-1). Not built here: the C-0 write half (scratch task, `probe --cleanup`, probe journal and run folder, the `probe-delete` line, the `parse`, `record` and `current` parts of `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`), and C-2, C-3 and C-4 (`apply`, `ruling add`, `ruling approve`, any code that sends a ClickUp request other than a read, `recreate`, the push, rollover and hand-made writes, the nested call). The C-1 verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` (the C-0 verb `probe` stays and its tests must keep passing). Every C-1 verb passes no write allow-list entry to the ClickUp client; the fake transport must record no `POST`, `PUT` or `DELETE` in any test of a C-1 verb. Writing to the team's local state folder and to the run folder is not a ClickUp write and is in scope; so are the pieces of `writer.lock` and of the reconcile that S0 step 10 (import) and S2 (derive) need (the lock helper, and the reconcile's read side that adopts a task found by its recovery line); the send-side reconcile (`failed` with `not-sent` resend, `recreate`) and the push are C-2.
- Shorthand used by every task. SB is `src/superclaude/skills/sc-iteration-clickup-protocol`. TD is `tests/skills/iteration_clickup`. DESIGN is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (each task names the sections it needs). PLAN-DESIGN is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. C0-RESULT is `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md`. PLANSKILL is `src/superclaude/skills/sc-iteration-plan-protocol` (built by I-1, merged into this branch). IRONFLOW is `/home/coder/workspaces/IronFlow` (the IronFlow checkout; the real Iteration 3 and 4 files are under `IRONFLOW/.dev/onboarding-doc-20260831/clickup/`). E0 is the command prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`; every command, test run and script run of every task uses E0 and `uv run`.
- Hard limits for every task. No live ClickUp call and no live GitHub write. The variable `CLICKUP_API_TOKEN` is never printed, written to a file, put in a fixture, a log, a prompt or an argv; its name appears in no skill file but `SB/scripts/lib/clickup_api.py`. Never touch `~/.claude`, other worktrees or any real ClickUp list: a test that needs an installed agent or planning driver builds a temporary home folder and sets `HOME` to it, and lookups take an explicit `home` and `project_root` argument so tests never read the real ones. Fixtures hold made-up ids, names and urls only (the C-0 helper `TD/idrules.py` is the rule; read it before writing fixtures). The real Iteration 3 and 4 files in IRONFLOW may be read, read only, to copy a layout or a fixed wording; no real id, name, login or url is copied into the repository.
- Decisions the request already made (stated here so no task treats them as open, and so the result file can repeat them). First, the request orders C-1 built now, says the planning skill's I-1 is merged into this branch and says C-1 calls its `worker` verb. The built `worker` verb (`PLANSKILL/scripts/iterplan.py`, `_worker`, lines 834 to 896) takes `--wave` (an integer, required), works only inside a planning run and has no step name, caller run folder, end mode for a caller or cleanup form, which design section 15 (its "change request") says C-1 needs and design section 18 lists as a condition for starting C-1. The planning-side change is not C-1's to make and is not made here. C-1 builds `lib/texts.py` `worker_step` to the design's contract, with the argument names below, and tests it against a fake planning driver that records its argv; whether the real driver accepts those arguments is UNVERIFIED and the result file says so as its first open question. The arguments (constants in one place, documented as the request to the planning side): `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeatable) --root <dir> --caller-run <run dir> --caller-base <skill base> --caller-config <team file copy>`, the end mode `worker --step S3 --end-check --caller-run <run dir>` and the cleanup form `worker --cleanup --caller-run <run dir>`. Second, the live read probe (C-0 read half) was never run, so rows `get_list` and `get_task` of `SB/data/api-surface.json` stay UNVERIFIED and C-1 does not mark them verified; the request orders a fixtures-only C-1 ("C-1 runs on fixtures"), so task 24 keeps the raw guard of `test_api_facts.py` failing for any built verb and adds only an exact, shrinking table of the five pending read pairs, each printed by the preview as a finding.
- Where the design and the built code disagree, the built code and the facts here win, and the task records one line per deviation in `./artifacts/deviations.md` (package-relative file; append, never rewrite) with its reason, for the build's result file.
- Section 16 mixes cases that need a ClickUp write with cases that do not. C-1 builds the read-only cases of each test file and names the rest as not built: `test_reconcile_resume.py` (crash points of a push) and `test_inv001_fresh_state_root.py` (the refusal at S6) are C-2; the intent-before-send case of `test_mapping_journal.py`, the recording cases of `test_approvals.py` (`parse`, `record`, `current`, channels, the `probe-delete` line), the write cases of `test_drift.py` and the apply cases of `test_handmade.py` are C-2 or C-3. A C-1 `derive` that meets an unmapped match or an ambiguous recovery line reports it as a finding in part 4 of the preview and prints no push line, as design sections 7 and 12 say.
- Fixture folders. The folder `TD/fixtures/recorded/` and its `index.json` belong to the C-0 test `scan_fixtures` (`test_api_facts.py` lines 191 to 227: every file there must be listed once in `index.json` and pass the strict id rule); no C-1 task adds a file there. C-1 fixtures go in `TD/fixtures/planning/`, `TD/fixtures/receipts/`, `TD/fixtures/handoff/`, `TD/fixtures/preview/`, `TD/fixtures/golden/`, `TD/fixtures/result/` and `TD/fixtures/config/`. The strict id rule of `TD/idrules.py` refuses any token of four or more digits that is not a made-up form; keep provenance and prose text in fixtures free of such tokens (no calendar years), and where a fixture must hold a date or a millisecond value, scan that file in the non-strict mode as `scan_fixtures` does for `index.json` and say so in `./artifacts/deviations.md`.
- The read contract `iteration-plan-read/1` (design section 12.6) is not built on the planning side either: I-1 writes no `handoff/features/*.md` and no `schema` key in `plan/map.json`. `lib/inputs.py` reads the shapes the I-1 run really has (read the writers first: `PLANSKILL/scripts/lib/state.py`, `intake.py`, `workmap.py`, `data/tsv-schemas.json`), states the rest as the contract's keys, and the fixture planning runs follow the contract. Each key the real I-1 run lacks is named in `./artifacts/deviations.md` and as UNVERIFIED in the result.
- Notes carried from the review of the design (`.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, via C0-RESULT): the owner's "only the writer can open" statement is made once and not re-checked at cleanup; the approved sentence says "only you" where the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. All three concern the C-0 write half, not C-1; no C-1 task acts on them, and the result file repeats them.
- Repository rules. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copy only) and `.gitignore`; run `make sync-dev` after skill edits and never stage anything under `.claude/`. Skill text holds no `src/superclaude` path, no `orca ` command, no em dash or en dash, and avoids the words `gh api` and `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py` reads them; build the argv from separate words, as C-0 did). Data files that need a dash character hold it as a JSON escape. Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100. Scripts import only the standard library and their own `lib/`, and every `lib` import sits at the top of its module (task 1 explains why). Lint with the CI version: `uv run --no-project --with ruff==0.15.20 ruff check <paths>` and `ruff format --check <paths>`.
- Every task's tests run without network: the folder guard `TD/conftest.py` already clears the three variables and refuses real sockets; new test modules keep that guard. Acceptance commands never use `-x`: C0-RESULT records three environment failures that exist on the base commit (`tests/cli/eval/test_claude_process_adapter.py` two ruff-module tests and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); a task names any failure it meets that also fails on the base commit and does not fix it.
Start sha: f638d274e8f575301f9a7a75af018d88e5a3b046
Diff against the start snapshot: # diff against the start snapshot f638d274e8f575301f9a7a75af018d88e5a3b046 (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
```
"""The team file loader and validator (design section 13). Pure: standard library only, no network, no clock.

Every refusal is a ``ConfigError`` that carries only the closed code and the key path of the
offending value, never the value itself: ``E-CLK-CONFIG-MISSING`` (no file at the path, or a
pointer whose target is missing) or ``E-CLK-CONFIG-INVALID`` (every other rule of 13.6 that the
loader can check without the network, the planning run or the end date).

A key path is built only from fixed field names, list positions and keys that are plain
identifiers, so a token-shaped or otherwise odd key shows as ``?`` and is never echoed.
"""

import copy
import json
import math
import os
import re
from datetime import date
from pathlib import Path

SCHEMA = "iteration-clickup/1"
POINTER_SCHEMA = "iteration-clickup-pointer/1"
DEFAULT_PATH = "~/.config/superclaude/iteration-clickup.json"
MAX_BYTES = 64 * 1024
MISSING = "E-CLK-CONFIG-MISSING"
INVALID = "E-CLK-CONFIG-INVALID"
WRITE_KINDS = ("create", "update", "reassign", "close", "comment", "move")

# Every default of design 13.2, held once. This is the only place in the skill that names the
# planning skill's agent and driver.
DEFAULTS = {
    "receipt_imports": [],
    "max_pages": 20,
    "min_interval_seconds": 1.0,
    "writes": {
        "create": True,
        "update": True,
        "reassign": True,
        "close": True,
        "comment": True,
        "move": False,
    },
    "text_worker": "iterplan-worker",
    "planning_scripts": "sc-iteration-plan-protocol/scripts/iterplan.py",
}

_TOP_REQUIRED = (
    "schema",
    "team_slug",
    "item_prefix",
    "workspace_id",
    "folder_id",
    "list_id",
    "department",
    "priority",
    "status_open",
    "status_closed",
    "tags",
    "due_local_time",
    "approver",
    "writer",
    "people",
    "state_root",
)
_TOP_OPTIONAL = tuple(DEFAULTS)

_UUID = r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
RE_SLUG = re.compile(r"[a-z][a-z0-9-]{0,31}")
RE_DIGITS = re.compile(r"[0-9]{1,32}")
RE_UUID = re.compile(_UUID)
RE_PERSON = re.compile(r"[a-z][a-z0-9-]{0,23}")
RE_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")
RE_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
RE_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}")
RE_WORKER = re.compile(r"[a-z][a-z0-9-]{0,63}")
RE_SCRIPTS = re.compile(r"[a-z][a-z0-9-]{0,63}/scripts/[a-z][a-z0-9_]{0,63}\.py")
RE_PLAIN_KEY = re.compile(r"[A-Za-z0-9_-]{1,40}")
RE_CONTROL = re.compile(r"[\x00-\x1f\x7f]")


class ConfigError(Exception):
    """A refusal: the key path and the code, never the offending value."""

    exit_code = 2

    def __init__(self, key_path, code):
        self.key_path = key_path
        self.code = code
        super().__init__(f"{code}: {key_path}")


def _bad(path):
    raise ConfigError(path, INVALID)


def _k(key):
    """A key as it may appear in a key path: plain identifiers only, never a token-shaped one."""
    plain = isinstance(key, str) and RE_PLAIN_KEY.fullmatch(key)
    return key if plain and not key.startswith("pk_") else "?"


def _join(path, key):
    return f"{path}.{key}" if path else key


# ---------------------------------------------------------------- reading
def _expand(text, home):
    """Expand a leading ``~`` with ``home`` (when given) instead of the real home folder."""
    text = os.fspath(text)
    if text != "~" and not text.startswith("~/"):
        return text
    base = os.fspath(home) if home is not None else os.path.expanduser("~")
    return base if text == "~" else os.path.join(base, text[2:])


def _no_constant(_name):
    raise ValueError("not JSON")


def _read(path, label):
    try:
        p = Path(path)
        if not p.exists():
            raise ConfigError(label, MISSING)
        if not p.is_file():
            _bad(label)
        with p.open("rb") as fh:
            raw = fh.read(MAX_BYTES + 1)
    except OSError:
        _bad(label)
    if len(raw) > MAX_BYTES:
        _bad(label)
    try:
        obj = json.loads(raw.decode("utf-8"), parse_constant=_no_constant)
    except (ValueError, RecursionError):
        _bad(label)
    if not isinstance(obj, dict):
        _bad(label)
    return obj


def load(path=None, home=None):
    """Load and validate the team file at ``path`` (else the default path), following one pointer level.

    ``home`` replaces the home folder used to expand ``~`` (tests pass a temporary one).
    Returns the validated team file with every default filled.
    """
    obj = _read(_expand(path or DEFAULT_PATH, home), "config")
    if obj.get("schema") == POINTER_SCHEMA:
        if set(obj) != {"schema", "config_path"}:
            _bad("config")
        target = obj["config_path"]
        if not isinstance(target, str) or not (
            target.startswith("/") or target.startswith("~/")
        ):
            _bad("config_path")
        obj = _read(_expand(target, home), "config_path")
        if obj.get("schema") == POINTER_SCHEMA:
            _bad("config_path")
    return validate(obj)


# ---------------------------------------------------------------- checks
def _no_tokens(value, path):
    if isinstance(value, dict):
        for key, item in value.items():
            child = _join(path, _k(key))
            if isinstance(key, str) and key.lstrip().startswith("pk_"):
                _bad(child)
            _no_tokens(item, child)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            _no_tokens(item, f"{path}[{index}]")
    elif isinstance(value, str) and value.lstrip().startswith("pk_"):
        _bad(path)


def _obj(value, path, required, optional=()):
    if not isinstance(value, dict):
        _bad(path)
    allowed = set(required) | set(optional)
    for key in value:
        if key not in allowed:
            _bad(_join(path, _k(key)))
    for key in required:
        if key not in value:
            _bad(_join(path, key))
    return value


def _list(value, path):
    if not isinstance(value, list):
        _bad(path)
    return value


def _text(value, path, hi=200):
    """A non-blank one-line string of at most ``hi`` characters."""
    ok = isinstance(value, str) and 0 < len(value) <= hi and value.strip()
    if not ok or RE_CONTROL.search(value):
        _bad(path)
    return value


def _pat(value, path, rx):
    if not isinstance(value, str) or not rx.fullmatch(value):
        _bad(path)
    return value


def _int(value, path, lo, hi=None):
    ok = isinstance(value, int) and not isinstance(value, bool) and value >= lo
    if not ok or (hi is not None and value > hi):
        _bad(path)
    return value


def _positive(value, path):
    ok = isinstance(value, (int, float)) and not isinstance(value, bool)
    if not ok or not math.isfinite(value) or value <= 0:
        _bad(path)
    return value


def _abs_path(value, path):
    _text(value, path, 4096)
    if not value.startswith("/"):
        _bad(path)
    return value


def _day(value, path):
    _pat(value, path, RE_DATE)
    try:
        return date.fromisoformat(value)
    except ValueError:
        _bad(path)


def _people(value):
    if not isinstance(value, dict) or not value:
        _bad("people")
    users, aliases, out = set(), set(), {}
    for pid, entry in value.items():
        path = f"people.{_k(pid)}"
        if not isinstance(pid, str) or not RE_PERSON.fullmatch(pid):
            _bad(path)
        e = _obj(entry, path, ("clickup_user_id", "aliases"))
        uid = _int(e["clickup_user_id"], f"{path}.clickup_user_id", 1)
        if uid in users:
            _bad(f"{path}.clickup_user_id")
        users.add(uid)
        names = []
        for i, alias in enumerate(_list(e["aliases"], f"{path}.aliases")):
            apath = f"{path}.aliases[{i}]"
            key = _text(alias, apath).strip().casefold()
            if key in aliases:
                _bad(apath)
            aliases.add(key)
            names.append(alias)
        out[pid] = {"clickup_user_id": uid, "aliases": names}
    return out


def _receipts(value):
    seen, out = set(), []
    for i, entry in enumerate(_list(value, "receipt_imports")):
        path = f"receipt_imports[{i}]"
        e = _obj(
            entry,
            path,
            ("path", "iteration_id", "title", "start", "end", "handoff"),
            ("default_repo",),
        )
        item = {"path": _abs_path(e["path"], f"{path}.path")}
        norm = os.path.normpath(item["path"])
        if norm in seen:
            _bad(f"{path}.path")
        seen.add(norm)
        item["iteration_id"] = _text(e["iteration_id"], f"{path}.iteration_id", 80)
        item["title"] = _text(e["title"], f"{path}.title")
        start = _day(e["start"], f"{path}.start")
        end = _day(e["end"], f"{path}.end")
        if start > end:
            _bad(f"{path}.start")
        item["start"], item["end"] = e["start"], e["end"]
        item["handoff"] = _abs_path(e["handoff"], f"{path}.handoff")
        if "default_repo" in e:
            item["default_repo"] = _pat(
                e["default_repo"], f"{path}.default_repo", RE_REPO
            )
        out.append(item)
    return out


def _writes(value):
    w = _obj(value, "writes", (), WRITE_KINDS)
    out = {}
    for kind in WRITE_KINDS:
        flag = w.get(kind, DEFAULTS["writes"][kind])
        if not isinstance(flag, bool):
            _bad(f"writes.{kind}")
        out[kind] = flag
    if out["move"]:
        _bad("writes.move")
    return out


def validate(raw):
    """Validate a parsed team file and return it with every default filled; refuse with the key path."""
    if not isinstance(raw, dict):
        _bad("config")
    _no_tokens(raw, "")
    c = _obj(raw, "", _TOP_REQUIRED, _TOP_OPTIONAL)
    if c["schema"] != SCHEMA:
        _bad("schema")
    out = {"schema": SCHEMA}
    out["team_slug"] = _pat(c["team_slug"], "team_slug", RE_SLUG)
    out["item_prefix"] = _text(c["item_prefix"], "item_prefix", 40)
    for key in ("workspace_id", "folder_id", "list_id"):
        out[key] = _pat(c[key], key, RE_DIGITS)
    d = _obj(c["department"], "department", ("field_id", "option_id", "name"))
    out["department"] = {
        "field_id": _pat(d["field_id"], "department.field_id", RE_UUID),
        "option_id": _pat(d["option_id"], "department.option_id", RE_UUID),
        "name": _text(d["name"], "department.name"),
    }
    out["priority"] = _int(c["priority"], "priority", 1, 4)
    out["status_open"] = _text(c["status_open"], "status_open", 100)
    out["status_closed"] = _text(c["status_closed"], "status_closed", 100)
    t = _obj(c["tags"], "tags", ("common", "feature", "task"))
    out["tags"] = {
        "common": [
            _text(tag, f"tags.common[{i}]", 100)
            for i, tag in enumerate(_list(t["common"], "tags.common"))
        ],
        "feature": _text(t["feature"], "tags.feature", 100),
        "task": _text(t["task"], "tags.task", 100),
    }
    out["due_local_time"] = _pat(c["due_local_time"], "due_local_time", RE_TIME)
    out["approver"] = _pat(c["approver"], "approver", RE_PERSON)
    out["people"] = _people(c["people"])
    out["writer"] = _pat(c["writer"], "writer", RE_PERSON)
    if out["writer"] not in out["people"]:
        _bad("writer")
    out["state_root"] = _abs_path(c["state_root"], "state_root")
    out["receipt_imports"] = _receipts(
        c.get("receipt_imports", copy.deepcopy(DEFAULTS["receipt_imports"]))
    )
    out["max_pages"] = _int(c.get("max_pages", DEFAULTS["max_pages"]), "max_pages", 1)
    out["min_interval_seconds"] = _positive(
        c.get("min_interval_seconds", DEFAULTS["min_interval_seconds"]),
        "min_interval_seconds",
    )
    out["writes"] = _writes(c.get("writes", {}))
    out["text_worker"] = _pat(
        c.get("text_worker", DEFAULTS["text_worker"]), "text_worker", RE_WORKER
    )
    scripts = _pat(
        c.get("planning_scripts", DEFAULTS["planning_scripts"]),
        "planning_scripts",
        RE_SCRIPTS,
    )
    if scripts.split("/")[0] == "src":  # a source-tree path, never an installed skill
        _bad("planning_scripts")
    out["planning_scripts"] = scripts
    return out
```
## FILE tests/skills/iteration_clickup/fixtures/config/team-full.json
```
{
  "schema": "iteration-clickup/1",
  "team_slug": "sample",
  "item_prefix": "Sample",
  "workspace_id": "9000101",
  "folder_id": "9000102",
  "list_id": "9000103",
  "department": {
    "field_id": "00000000-0000-4000-8000-000000000011",
    "option_id": "00000000-0000-4000-8000-000000000012",
    "name": "Engineering"
  },
  "priority": 2,
  "status_open": "to do",
  "status_closed": "Closed",
  "tags": {"common": ["internal"], "feature": "story", "task": "subtask"},
  "due_local_time": "17:00",
  "approver": "kim",
  "writer": "kim",
  "people": {
    "kim": {"clickup_user_id": 9000201, "aliases": ["kim-sample", "Kim Sample"]},
    "lou": {"clickup_user_id": 9000202, "aliases": ["lou-sample"]}
  },
  "state_root": "/srv/team-share/clickup-state/sample",
  "receipt_imports": [
    {
      "path": "/srv/team-share/receipts/sample-iteration-7-receipt.json",
      "iteration_id": "8f3c2a1d",
      "title": "Iteration 7",
      "start": "2027-01-04",
      "end": "2027-01-15",
      "handoff": "/srv/team-share/handoffs/iteration-7",
      "default_repo": "sample-org/web"
    }
  ],
  "max_pages": 20,
  "min_interval_seconds": 1.0,
  "writes": {
    "create": true,
    "update": true,
    "reassign": false,
    "close": true,
    "comment": true,
    "move": false
  },
  "text_worker": "iterplan-worker",
  "planning_scripts": "sc-iteration-plan-protocol/scripts/iterplan.py"
}
```
## FILE tests/skills/iteration_clickup/test_config.py
```
"""The team file loader ``lib/config.py`` (design section 13).

Every refusal of 13.6 that the loader owns has its own passing negative here, and none of them
may echo the offending value. Tests pass an explicit ``home`` or a temporary path and never
read the real home folder.
"""

import ast
import importlib.util
import json
import sys

import pytest

from .idrules import problems
from .loader import DATA, FIXTURES, REPO, SKILL, load_lib

config = load_lib("config")

FULL = FIXTURES / "config" / "team-full.json"
PLAN_CONFIG = (
    REPO / "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py"
)
SENTINEL = "pk_sentinel0"
BAD_TEXT = "bad\nSENTINEL"  # fails every pattern, every one-line rule and every absolute-path rule


def raw():
    return json.loads(FULL.read_text(encoding="utf-8"))


def dotted(path):
    out = ""
    for part in path:
        out += f"[{part}]" if isinstance(part, int) else (f".{part}" if out else part)
    return out


def put(cfg, path, value):
    node = cfg
    for part in path[:-1]:
        node = node[part]
    node[path[-1]] = value
    return cfg


def drop(cfg, path):
    node = cfg
    for part in path[:-1]:
        node = node[part]
    del node[path[-1]]
    return cfg


def write(tmp_path, name, value):
    path = tmp_path / name
    path.write_text(
        value if isinstance(value, str) else json.dumps(value), encoding="utf-8"
    )
    return path


def refusal(code, key_path, call, *args, **kwargs):
    with pytest.raises(config.ConfigError) as caught:
        call(*args, **kwargs)
    assert (caught.value.code, caught.value.key_path) == (code, key_path)
    assert "SENTINEL" not in str(caught.value) and "pk_" not in str(caught.value)
    return caught.value


# ---------------------------------------------------------------- the good file and the defaults
def test_the_full_file_loads_with_its_own_values(tmp_path):
    cfg = config.load(FULL)
    assert cfg == raw()
    assert (
        cfg["writes"]["reassign"] is False
        and cfg["people"]["lou"]["clickup_user_id"] == 9000202
    )


def test_leaving_out_every_default_gives_the_defaults(tmp_path):
    data = raw()
    for key in config.DEFAULTS:
        del data[key]
    cfg = config.load(write(tmp_path, "t.json", data))
    for key, value in config.DEFAULTS.items():
        assert cfg[key] == value
    assert cfg["text_worker"] == "iterplan-worker"
    assert cfg["planning_scripts"] == "sc-iteration-plan-protocol/scripts/iterplan.py"
    assert (cfg["max_pages"], cfg["min_interval_seconds"], cfg["receipt_imports"]) == (
        20,
        1.0,
        [],
    )


def test_a_part_of_writes_is_filled_and_defaults_are_never_shared(tmp_path):
    data = raw()
    data["writes"] = {"comment": False}
    cfg = config.load(write(tmp_path, "t.json", data))
    assert cfg["writes"] == {**config.DEFAULTS["writes"], "comment": False}
    cfg["writes"]["create"] = False
    cfg["receipt_imports"].append("x")
    assert (
        config.DEFAULTS["writes"]["create"] is True
        and config.DEFAULTS["receipt_imports"] == []
    )


def test_the_defaults_and_constants_are_the_design_values():
    assert config.DEFAULT_PATH == "~/.config/superclaude/iteration-clickup.json"
    assert config.DEFAULTS["writes"]["move"] is False
    assert [k for k, v in config.DEFAULTS["writes"].items() if not v] == ["move"]
    vocabulary = json.loads((DATA / "vocabulary.json").read_text(encoding="utf-8"))
    assert list(config.WRITE_KINDS) == vocabulary["write_kinds"]


def test_the_fixture_follows_the_id_rule():
    data = raw()
    assert problems(data, strict=False) == []
    # dates hold a calendar year, which the strict rule refuses; every other value stays strict
    for entry in data["receipt_imports"]:
        del entry["start"], entry["end"]
    assert problems(data) == []


def test_the_default_path_is_read_under_the_given_home(tmp_path):
    refusal(config.MISSING, "config", config.load, home=tmp_path)
    target = tmp_path / ".config/superclaude/iteration-clickup.json"
    target.parent.mkdir(parents=True)
    target.write_text(FULL.read_text(encoding="utf-8"), encoding="utf-8")
    assert config.load(home=tmp_path) == raw()
    assert (
        config.load("~/.config/superclaude/iteration-clickup.json", home=tmp_path)
        == raw()
    )


# ---------------------------------------------------------------- the file checks
def test_a_missing_file_is_missing_not_invalid(tmp_path):
    refusal(config.MISSING, "config", config.load, tmp_path / "none.json")


def test_a_directory_is_not_a_regular_file(tmp_path):
    refusal(config.INVALID, "config", config.load, tmp_path)


@pytest.mark.parametrize(
    "text",
    ["not json", "", "[1, 2]", '{"schema": NaN}', "[" * 20000, '{"a": 1}{"b": 2}'],
)
def test_text_that_is_not_a_json_object_is_refused(tmp_path, text):
    refusal(config.INVALID, "config", config.load, write(tmp_path, "t.json", text))


def test_bytes_that_are_not_utf8_are_refused(tmp_path):
    path = tmp_path / "t.json"
    path.write_bytes(b'{"schema": "\xff"}')
    refusal(config.INVALID, "config", config.load, path)


def test_the_size_cap_is_64_kilobytes_exactly(tmp_path):
    text = FULL.read_text(encoding="utf-8")
    exact = write(tmp_path, "exact.json", text + " " * (64 * 1024 - len(text.encode())))
    assert exact.stat().st_size == 64 * 1024
    assert config.load(exact) == raw()
    over = write(
        tmp_path, "over.json", text + " " * (64 * 1024 + 1 - len(text.encode()))
    )
    assert over.stat().st_size == 64 * 1024 + 1
    refusal(config.INVALID, "config", config.load, over)


# ---------------------------------------------------------------- the pointer
def pointer(target):
    return {"schema": "iteration-clickup-pointer/1", "config_path": str(target)}


def test_a_pointer_is_followed_one_level(tmp_path):
    team = write(tmp_path, "team.json", raw())
    assert config.load(write(tmp_path, "p.json", pointer(team))) == raw()


def test_a_pointer_target_may_start_with_the_home_folder(tmp_path):
    write(tmp_path, "team.json", raw())
    assert (
        config.load(write(tmp_path, "p.json", pointer("~/team.json")), home=tmp_path)
        == raw()
    )


def test_a_pointer_to_a_pointer_is_refused(tmp_path):
    inner = write(tmp_path, "inner.json", pointer(write(tmp_path, "team.json", raw())))
    refusal(
        config.INVALID,
        "config_path",
        config.load,
        write(tmp_path, "p.json", pointer(inner)),
    )


def test_a_pointer_with_another_key_is_refused(tmp_path):
    team = write(tmp_path, "team.json", raw())
    extra = {**pointer(team), "note": "x"}
    refusal(config.INVALID, "config", config.load, write(tmp_path, "p.json", extra))


@pytest.mark.parametrize(
    "target", ["team.json", "./team.json", "../team.json", "", "pk_x"]
)
def test_a_pointer_with_a_relative_path_is_refused(tmp_path, target):
    refusal(
        config.INVALID,
        "config_path",
        config.load,
        write(tmp_path, "p.json", pointer(target)),
    )


def test_a_pointer_whose_path_is_not_text_is_refused(tmp_path):
    bad = {"schema": "iteration-clickup-pointer/1", "config_path": 5}
    refusal(config.INVALID, "config_path", config.load, write(tmp_path, "p.json", bad))


def test_a_pointer_with_a_missing_target_is_missing(tmp_path):
    p = write(tmp_path, "p.json", pointer(tmp_path / "gone.json"))
    refusal(config.MISSING, "config_path", config.load, p)


def test_a_pointer_target_that_is_too_large_or_not_json_is_refused(tmp_path):
    p = write(tmp_path, "p.json", pointer(write(tmp_path, "t.json", "not json")))
    refusal(config.INVALID, "config_path", config.load, p)


# ---------------------------------------------------------------- unknown, missing and mistyped keys
UNKNOWN_KEYS = [
    ("extra",),
    ("department", "extra"),
    ("tags", "extra"),
    ("people", "kim", "extra"),
    ("receipt_imports", 0, "extra"),
    ("writes", "extra"),
]


@pytest.mark.parametrize("path", UNKNOWN_KEYS, ids=dotted)
def test_a_key_outside_the_table_is_refused_at_every_level(tmp_path, path):
    cfg = put(raw(), path, "x")
    refusal(config.INVALID, dotted(path), config.load, write(tmp_path, "t.json", cfg))


REQUIRED = [
    ("schema",), ("team_slug",), ("item_prefix",), ("workspace_id",), ("folder_id",), ("list_id",),
    ("department",), ("priority",), ("status_open",), ("status_closed",), ("tags",),
    ("due_local_time",), ("approver",), ("writer",), ("people",), ("state_root",),
    ("department", "field_id"), ("department", "option_id"), ("department", "name"),
    ("tags", "common"), ("tags", "feature"), ("tags", "task"),
    ("people", "kim", "clickup_user_id"), ("people", "kim", "aliases"),
    ("receipt_imports", 0, "path"), ("receipt_imports", 0, "iteration_id"),
    ("receipt_imports", 0, "title"), ("receipt_imports", 0, "start"),
    ("receipt_imports", 0, "end"), ("receipt_imports", 0, "handoff"),
]  # fmt: skip


@pytest.mark.parametrize("path", REQUIRED, ids=dotted)
def test_a_required_key_that_is_missing_is_refused(tmp_path, path):
    cfg = drop(raw(), path)
    refusal(config.INVALID, dotted(path), config.load, write(tmp_path, "t.json", cfg))


def test_state_root_missing_is_refused_by_name(tmp_path):  # witness INV-001
    cfg = drop(raw(), ("state_root",))
    refusal(config.INVALID, "state_root", config.load, write(tmp_path, "t.json", cfg))


def test_the_optional_keys_may_all_be_left_out_one_by_one(tmp_path):
    for key in [*config.DEFAULTS, ("receipt_imports", 0, "default_repo")]:
        cfg = drop(raw(), key if isinstance(key, tuple) else (key,))
        assert config.load(write(tmp_path, "t.json", cfg))


BAD_VALUES = [
    (("schema",), "iteration-clickup/2"),
    (("team_slug",), "Sample"), (("team_slug",), "1sample"), (("team_slug",), "a" * 33),
    (("team_slug",), "sample\n"), (("team_slug",), 5),
    (("item_prefix",), ""), (("item_prefix",), "  "), (("item_prefix",), "x" * 41),
    (("item_prefix",), "two\nlines"), (("item_prefix",), 5),
    (("workspace_id",), "12ab"), (("workspace_id",), 9000101), (("workspace_id",), ""),
    (("folder_id",), "abc"), (("list_id",), "9000103\n"),
    (("department",), "x"), (("department", "field_id"), "not-a-uuid"),
    (("department", "option_id"), 5), (("department", "name"), "a\nb"),
    (("priority",), 0), (("priority",), 5), (("priority",), True), (("priority",), "2"),
    (("priority",), 2.5),
    (("status_open",), ""), (("status_closed",), "a\nb"), (("status_closed",), 3),
    (("tags",), []), (("tags", "common"), "internal"),
    (("tags", "feature"), ""), (("tags", "task"), ["x"]),
    (("due_local_time",), "5pm"), (("due_local_time",), "24:00"), (("due_local_time",), "9:30"),
    (("due_local_time",), "10:60"), (("due_local_time",), "10:00\n"),
    (("approver",), "Kim"), (("approver",), 5),
    (("writer",), "Kim"),
    (("people",), {}), (("people",), []), (("people", "kim"), []),
    (("people", "kim", "clickup_user_id"), 0), (("people", "kim", "clickup_user_id"), -3),
    (("people", "kim", "clickup_user_id"), "9000201"), (("people", "kim", "clickup_user_id"), True),
    (("people", "kim", "aliases"), "kim"),
    (("state_root",), "relative/dir"), (("state_root",), "~/state"), (("state_root",), ""),
    (("state_root",), 5), (("state_root",), "/ok\n"),
    (("receipt_imports",), {}), (("receipt_imports", 0), "x"),
    (("receipt_imports", 0, "path"), "relative.json"), (("receipt_imports", 0, "path"), "~/r.json"),
    (("receipt_imports", 0, "handoff"), "relative/dir"),
    (("receipt_imports", 0, "iteration_id"), ""), (("receipt_imports", 0, "title"), "a\nb"),
    (("receipt_imports", 0, "start"), "2027-1-4"), (("receipt_imports", 0, "start"), "2027-02-30"),
    (("receipt_imports", 0, "end"), "next friday"), (("receipt_imports", 0, "end"), "2027-01-15\n"),
    (("receipt_imports", 0, "default_repo"), "web"), (("receipt_imports", 0, "default_repo"), "a/b/c"),
    (("receipt_imports", 0, "default_repo"), "owner/ name"),
    (("max_pages",), 0), (("max_pages",), -1), (("max_pages",), 1.5), (("max_pages",), "20"),
    (("max_pages",), True),
    (("min_interval_seconds",), 0), (("min_interval_seconds",), -0.5),
    (("min_interval_seconds",), "1.0"), (("min_interval_seconds",), True),
    (("min_interval_seconds",), None),
    (("writes",), []), (("writes", "create"), "yes"), (("writes", "close"), 1),
    (("writes", "move"), True), (("writes", "move"), "false"),
    (("text_worker",), "/agents/iterplan-worker"), (("text_worker",), "Worker"),
    (("text_worker",), "a/b"), (("text_worker",), ""), (("text_worker",), "w" * 65),
    (("text_worker",), "worker\n"), (("text_worker",), 5),
    (("planning_scripts",), "/abs/skill/scripts/driver.py"),
    (("planning_scripts",), "../skill/scripts/driver.py"),
    (("planning_scripts",), "skill/../scripts/driver.py"),
    (("planning_scripts",), "src/superclaude/skills/plan/scripts/driver.py"),
    (("planning_scripts",), "src/scripts/driver.py"),
    (("planning_scripts",), "Skill/scripts/driver.py"), (("planning_scripts",), "skill/scripts/Driver.py"),
    (("planning_scripts",), "skill/driver.py"), (("planning_scripts",), "skill/scripts/driver.sh"),
    (("planning_scripts",), "skill/scripts/driver.py\n"), (("planning_scripts",), 5),
]  # fmt: skip


@pytest.mark.parametrize(
    "path,value",
    BAD_VALUES,
    ids=lambda x: dotted(x) if isinstance(x, tuple) else repr(x),
)
def test_a_wrong_type_pattern_or_range_is_refused_with_its_key_path(
    tmp_path, path, value
):
    cfg = put(raw(), path, value)
    refusal(config.INVALID, dotted(path), config.load, write(tmp_path, "t.json", cfg))


BAD_ELEMENTS = [  # a bad list entry is named by its position
    (("tags", "common"), [5], "tags.common[0]"),
    (("tags", "common"), ["ok", ""], "tags.common[1]"),
    (("people", "kim", "aliases"), [5], "people.kim.aliases[0]"),
    (("people", "kim", "aliases"), [""], "people.kim.aliases[0]"),
]


@pytest.mark.parametrize("path,value,expected", BAD_ELEMENTS)
def test_a_bad_list_entry_is_refused_by_its_position(tmp_path, path, value, expected):
    cfg = put(raw(), path, value)
    refusal(config.INVALID, expected, config.load, write(tmp_path, "t.json", cfg))


STRING_PATHS = [
    ("team_slug",), ("workspace_id",), ("folder_id",), ("list_id",), ("due_local_time",),
    ("approver",), ("writer",), ("state_root",), ("text_worker",), ("planning_scripts",),
    ("department", "field_id"), ("department", "option_id"), ("department", "name"),
    ("status_open",), ("status_closed",), ("tags", "feature"), ("tags", "task"),
    ("receipt_imports", 0, "path"), ("receipt_imports", 0, "handoff"),
    ("receipt_imports", 0, "iteration_id"), ("receipt_imports", 0, "title"),
    ("receipt_imports", 0, "start"), ("receipt_imports", 0, "end"),
    ("receipt_imports", 0, "default_repo"), ("people", "kim", "aliases", 0),
]  # fmt: skip


@pytest.mark.parametrize("path", STRING_PATHS, ids=dotted)
def test_a_refusal_never_echoes_the_offending_value(tmp_path, path):
    cfg = put(raw(), path, BAD_TEXT)
    error = refusal(
        config.INVALID, dotted(path), config.load, write(tmp_path, "t.json", cfg)
    )
    assert "bad" not in str(error) and "bad" not in error.key_path


# ---------------------------------------------------------------- rules that join two values
def test_the_writer_must_be_a_key_of_people(tmp_path):
    cfg = put(raw(), ("writer",), "max")
    refusal(config.INVALID, "writer", config.load, write(tmp_path, "t.json", cfg))


def test_a_person_the_approver_names_need_not_be_in_people(tmp_path):
    # the check against the planning run belongs to step S0, not to the loader
    cfg = put(raw(), ("approver",), "max")
    assert config.load(write(tmp_path, "t.json", cfg))["approver"] == "max"


def test_a_user_id_on_two_people_is_refused(tmp_path):
    cfg = put(raw(), ("people", "lou", "clickup_user_id"), 9000201)
    refusal(
        config.INVALID,
        "people.lou.clickup_user_id",
        config.load,
        write(tmp_path, "t.json", cfg),
    )


@pytest.mark.parametrize(
    "alias", ["kim-sample", "Kim Sample", "KIM SAMPLE", " kim-sample "]
)
def test_an_alias_on_two_people_is_refused(tmp_path, alias):
    cfg = put(raw(), ("people", "lou", "aliases"), ["lou-sample", alias])
    refusal(
        config.INVALID,
        "people.lou.aliases[1]",
        config.load,
        write(tmp_path, "t.json", cfg),
    )


def test_an_alias_twice_on_one_person_is_refused(tmp_path):
    cfg = put(raw(), ("people", "kim", "aliases"), ["kim-sample", "kim-sample"])
    refusal(
        config.INVALID,
        "people.kim.aliases[1]",
        config.load,
        write(tmp_path, "t.json", cfg),
    )


def test_a_person_id_that_breaks_its_pattern_is_refused(tmp_path):
    cfg = raw()
    cfg["people"]["Bad Id"] = cfg["people"].pop("lou")
    refusal(config.INVALID, "people.?", config.load, write(tmp_path, "t.json", cfg))


def test_a_receipt_that_starts_after_it_ends_is_refused(tmp_path):
    cfg = put(raw(), ("receipt_imports", 0, "start"), "2027-01-16")
    refusal(
        config.INVALID,
        "receipt_imports[0].start",
        config.load,
        write(tmp_path, "t.json", cfg),
    )


def test_a_receipt_that_starts_and_ends_on_one_day_is_allowed(tmp_path):
    cfg = put(raw(), ("receipt_imports", 0, "start"), "2027-01-15")
    assert (
        config.load(write(tmp_path, "t.json", cfg))["receipt_imports"][0]["start"]
        == "2027-01-15"
    )


@pytest.mark.parametrize("second", ["/srv/team-share/receipts/sample-iteration-7-receipt.json",
                                    "/srv/team-share/receipts/../receipts/sample-iteration-7-receipt.json"])  # fmt: skip
def test_a_receipt_path_listed_twice_is_refused(tmp_path, second):
    cfg = raw()
    cfg["receipt_imports"].append(
        {**cfg["receipt_imports"][0], "path": second, "iteration_id": "b"}
    )
    refusal(
        config.INVALID,
        "receipt_imports[1].path",
        config.load,
        write(tmp_path, "t.json", cfg),
    )


def test_two_receipts_with_different_paths_load(tmp_path):
    cfg = raw()
    cfg["receipt_imports"].append(
        {**cfg["receipt_imports"][0], "path": "/srv/other.json"}
    )
    assert len(config.load(write(tmp_path, "t.json", cfg))["receipt_imports"]) == 2


# ---------------------------------------------------------------- token-shaped values
TOKEN_PLACES = [
    ("item_prefix",), ("status_open",), ("department", "name"), ("tags", "common", 0),
    ("people", "kim", "aliases", 0), ("receipt_imports", 0, "title"), ("state_root",),
    ("text_worker",), ("planning_scripts",), ("receipt_imports", 0, "default_repo"),
]  # fmt: skip


@pytest.mark.parametrize("path", TOKEN_PLACES, ids=dotted)
@pytest.mark.parametrize("value", [SENTINEL, f"  {SENTINEL}"])
def test_a_token_shaped_value_anywhere_is_refused_and_not_echoed(tmp_path, path, value):
    cfg = put(raw(), path, value)
    refusal(config.INVALID, dotted(path), config.load, write(tmp_path, "t.json", cfg))


def test_a_token_shaped_key_is_refused_and_not_echoed(tmp_path):
    cfg = raw()
    cfg[SENTINEL] = "x"
    refusal(config.INVALID, "?", config.load, write(tmp_path, "t.json", cfg))
    cfg = raw()
    cfg["people"][SENTINEL] = cfg["people"]["lou"]
    refusal(config.INVALID, "people.?", config.load, write(tmp_path, "t.json", cfg))


def test_an_unknown_key_with_an_odd_name_shows_as_a_question_mark(tmp_path):
    cfg = raw()
    cfg["a very odd key SENTINEL"] = 1
    refusal(config.INVALID, "?", config.load, write(tmp_path, "t.json", cfg))


def test_a_token_in_a_pointer_file_is_never_echoed(tmp_path):
    p = write(tmp_path, "p.json", pointer(SENTINEL))
    refusal(config.INVALID, "config_path", config.load, p)


def test_a_token_in_a_nested_list_is_refused(tmp_path):
    cfg = put(raw(), ("tags", "common"), ["internal", [SENTINEL]])
    refusal(
        config.INVALID, "tags.common[1][0]", config.load, write(tmp_path, "t.json", cfg)
    )


# ---------------------------------------------------------------- the error class
def test_config_error_holds_the_key_path_and_the_code():
    error = config.ConfigError("state_root", "E-CLK-CONFIG-INVALID")
    assert (error.key_path, error.code) == ("state_root", "E-CLK-CONFIG-INVALID")
    assert str(error) == "E-CLK-CONFIG-INVALID: state_root" and error.exit_code == 2
    assert (config.MISSING, config.INVALID) == (
        "E-CLK-CONFIG-MISSING",
        "E-CLK-CONFIG-INVALID",
    )


def test_the_two_codes_are_in_the_error_table():
    table = json.loads((DATA / "error-codes.json").read_text(encoding="utf-8"))
    codes = {
        row["code"] for row in (table["codes"] if isinstance(table, dict) else table)
    }
    assert {config.MISSING, config.INVALID} <= codes


# ---------------------------------------------------------------- the loader is pure
def test_the_loader_imports_only_pure_standard_library_modules():
    tree = ast.parse((SKILL / "scripts/lib/config.py").read_text(encoding="utf-8"))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            names.add((node.module or "").split(".")[0])
    assert names <= {"copy", "json", "math", "os", "re", "datetime", "pathlib"}
    text = (SKILL / "scripts/lib/config.py").read_text(encoding="utf-8")
    assert (
        "date.today" not in text
        and "datetime.now" not in text
        and "environ" not in text
    )


# ---------------------------------------------------------------- parity with the planning loader (DV-R4)
def load_planning_config():
    spec = importlib.util.spec_from_file_location(
        "iterclick_parity_planning_config", PLAN_CONFIG
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def kind(error):
    return error.code.rsplit("-", 1)[1]


def refusal_kind(loader, path):
    """Return the kind (``INVALID`` or ``MISSING``) of the refusal a loader gives, or ``None``."""
    try:
        loader(str(path))
    except Exception as error:  # the two loaders have two error classes with a ``code``
        return kind(error)
    return None


def pointer_cases(tmp_path):
    team = write(tmp_path, "team.json", raw())
    inner = write(tmp_path, "inner.json", pointer(team))
    return {
        "chain": write(tmp_path, "chain.json", pointer(inner)),
        "extra key": write(tmp_path, "extra.json", {**pointer(team), "note": "x"}),
        "relative path": write(tmp_path, "relative.json", pointer("team.json")),
        "missing target": write(
            tmp_path, "missing.json", pointer(tmp_path / "gone.json")
        ),
    }


EXPECTED_KIND = {
    "chain": "INVALID",
    "extra key": "INVALID",
    "relative path": "INVALID",
    "missing target": "MISSING",
}


def test_the_planning_loader_is_loaded_without_touching_sys_modules():
    before = {n for n in sys.modules if n == "lib" or n.startswith("lib.")}
    planning = load_planning_config()
    assert "iterclick_parity_planning_config" not in sys.modules
    assert {n for n in sys.modules if n == "lib" or n.startswith("lib.")} == before
    assert planning.POINTER_SCHEMA == "iteration-plan-pointer/1"


@pytest.mark.parametrize("name", list(EXPECTED_KIND))
def test_the_four_pointer_cases_give_the_same_refusal_kind_from_both_loaders(
    tmp_path, name
):
    planning = load_planning_config()
    ours = pointer_cases(tmp_path)[name]
    # the planning loader follows its own pointer schema; the same four shapes with that schema
    theirs_dir = tmp_path / "planning"
    theirs_dir.mkdir()
    team_text = "{}"  # a target that is never reached by these four cases
    team = write(theirs_dir, "team.json", team_text)

    def plan_pointer(target, **extra):
        return {"schema": planning.POINTER_SCHEMA, "config_path": str(target), **extra}

    inner = write(theirs_dir, "inner.json", plan_pointer(team))
    shapes = {
        "chain": plan_pointer(inner),
        "extra key": plan_pointer(team, note="x"),
        "relative path": plan_pointer("team.json"),
        "missing target": plan_pointer(theirs_dir / "gone.json"),
    }
    theirs = write(theirs_dir, "p.json", shapes[name])
    assert refusal_kind(planning.load, theirs) == EXPECTED_KIND[name]
    assert refusal_kind(config.load, ours) == EXPECTED_KIND[name]
    assert refusal_kind(planning.load, theirs) == refusal_kind(config.load, ours)


# ---------------------------------------------------------------- the planning names live in DEFAULTS only
def test_the_planning_agent_and_driver_are_named_only_in_defaults():
    hits = {}
    for path in sorted(SKILL.rglob("*")):
        if path.suffix not in (".py", ".json", ".md") or "__pycache__" in path.parts:
            continue
        lines = [
            n for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
            if "iterplan" in line
        ]  # fmt: skip
        if lines:
            hits[path.relative_to(SKILL).as_posix()] = lines
    assert list(hits) == ["scripts/lib/config.py"], hits
    tree = ast.parse((SKILL / "scripts/lib/config.py").read_text(encoding="utf-8"))
    (span,) = [
        (n.lineno, n.end_lineno)
        for n in tree.body
        if isinstance(n, ast.Assign)
        and any(getattr(t, "id", "") == "DEFAULTS" for t in n.targets)
    ]
    assert hits["scripts/lib/config.py"] and all(
        span[0] <= n <= span[1] for n in hits["scripts/lib/config.py"]
    )


def test_the_loader_names_no_token_variable():
    # only lib/clickup_api.py may name it; the variable's name is built here from two halves
    name = "CLICKUP" + "_API_TOKEN"
    for path in [
        SKILL / "scripts/lib/config.py",
        FULL,
        FIXTURES.parent / "test_config.py",
    ]:
        assert name not in path.read_text(encoding="utf-8")


def test_the_skill_and_the_tests_hold_no_dash_characters():
    for path in [
        SKILL / "scripts/lib/config.py",
        FULL,
        FIXTURES.parent / "test_config.py",
    ]:
        text = path.read_text(encoding="utf-8")
        assert "\u2014" not in text and "\u2013" not in text, path
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
