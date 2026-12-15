099f58c57ada0a870ca3bb719d5dc0cdb9c0e5be
Review one task for spec compliance.

Task brief: 
Depends on: Task 1, Task 2

Create `SB/scripts/lib/state.py` and `TD/test_state_root.py` from DESIGN sections 5 (5.1 to 5.4), 6 ("What `--resume` recomputes"), 12.3 and 14 ("`lib/state.py`" row). Public (design signatures; add private helpers only): `slug(text)` (lowercase, runs of other characters become one hyphen, trimmed, cut at 48), `sha256(path)`, `new_run(state_root, iteration_key, run_id)` and the run id rule `icu-<key>-<yyyymmdd-hhmm>` (UTC) with `-2`, `-3` for the lowest free number (DV-A1), `lock(path, owner)`/`release(path, owner)` by exclusive create (a verb releases only a lock with its own `host` and `started`; a lock is never removed for its age), `writer_lock(state_root, run_id, verb)` as a context manager that releases also after a failure, `take_over(run_dir, quoted)` (moves `run.lock` and `writer.lock` and records the quoted words in `record.md`), `record(run_dir, verb, inputs, outputs, status)` (appends one line to `record.md` and the input and output SHA-256 and the step end to `state.json`), `stale(run_dir)` (the first unfinished or stale step by recorded hashes; a refresh marks S1 stale), `iteration_key(state_root, iteration, team_slug, ruling=None)` (assign `<team slug>-<slug(title)>` once per iteration id in `<state_root>/iterations.jsonl`, keep it after a title change; a key bound to another id, or another id with the same start and end dates, is the wait `E-CLK-ITERATION-KEY` and makes no run folder and no index line; a ruling `iteration-key <id> <key>` given with the start binds it, recorded with the quoted words), the index reader (`new`, `iteration-key`, `imported` events; the previous iteration is the entry with the latest `end` before this start), a state-root check (exists, writable, not inside a git checkout by a `.git` entry in it or any folder above, else `E-CLK-STATE-INVALID`), a rulings reader for `rulings.tsv` (read only; C-1 has no `ruling add`), and `write_contract(planning_run_dir, text)` that makes `clickup/` when absent, writes `clickup/return-contract.yaml.tmp` and renames it over the contract (the only file the skill writes in the planning run folder; never any other planning file). Every error carries a `code` from `SB/data/error-codes.json`. Standard library only.

Acceptance criteria:
T4.AC1: `TD/test_state_root.py` cases pass: a known iteration id keeps its key after a title change; a key bound to another id, and another id with the same dates, give `E-CLK-ITERATION-KEY` with no run folder and no index line, and the same start repeated with the ruling binds it; the previous iteration is found by dates and `previous none` is recorded; an unreadable mapping gives `E-CLK-STATE-INVALID` for that iteration only; a held `writer.lock` refuses a second writer with `E-CLK-RUN-LOCKED` and is not removed after a long fake age; `take_over` moves both locks and writes the quoted words; a changed input hash marks that step and every later one stale; a refresh marks S1 stale; a `state_root` inside a temporary git checkout is refused.
T4.AC2: `write_contract` leaves only `return-contract.yaml` in `clickup/` after each write, and a test that scans the planning run folder before and after finds no other changed file.
T4.AC3: `slug()` and the run id rule have a passing case and a failing negative each (a title of only symbols; a second start in the same minute gets `-2`).
T4.AC4: Under E0 `uv run pytest TD/test_state_root.py -q` passes and pinned ruff is clean on the new files.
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
Start sha: 099f58c57ada0a870ca3bb719d5dc0cdb9c0e5be
Diff against the start snapshot: # diff against the start snapshot 099f58c57ada0a870ca3bb719d5dc0cdb9c0e5be (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
```
"""The run folder, the two locks, the iteration key and the planning-run contract file (design sections 5, 6 and 12.3).

Standard library only. This module is the only owner of the run folder's ``state.json`` and ``record.md``, of both
locks, of ``iterations.jsonl`` and of the read side of ``rulings.tsv``; it also writes the one file the skill may write
in a planning run folder, ``clickup/return-contract.yaml``. It sends no ClickUp request and deletes nothing: a temporary
file is renamed over its target, and a lock is only ever released by the verb that took it (or moved by ``take_over``).

Every refusal is a ``StateError`` whose ``code`` is one of ``data/error-codes.json`` (the constructor refuses any other)
and whose ``exit_code`` is that code's exit value. Callers that hold ``<state_root>/writer.lock`` (``writer_lock``) for
their step are the ones that call ``iteration_key``: this module does not take the lock a second time.

Layout it assumes: ``<state_root>/<iteration key>/runs/<run id>/`` for a run folder.
"""

import hashlib
import json
import os
import re
import socket
from contextlib import contextmanager
from datetime import date, datetime, timezone
from pathlib import Path

SKILL_BASE = Path(__file__).resolve().parents[2]


def _load(name):
    with open(SKILL_BASE / "data" / name, encoding="utf-8") as fh:
        return json.load(fh)


_CODES = {c["code"]: c for c in _load("error-codes.json")["codes"]}
_VOCAB = _load("vocabulary.json")

VERSION = 1
MAP_SCHEMA = "iteration-clickup-map/1"
STEPS = ("S0", "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9")
# Steps a run is unfinished without, whatever its form: a plan-run start reaches S0 to S4 and then S9 (design 6).
# S5 to S8 count only once a verb has recorded them.
REQUIRED_STEPS = ("S0", "S1", "S2", "S3", "S4", "S9")
STEP_OF = {
    "intake": "S0",
    "import": "S0",
    "read": "S1",
    "derive": "S2",
    "texts": "S3",
    "preview": "S4",
    "finish": "S9",
}
INDEX_EVENTS = ("new", "iteration-key", "imported")
RULINGS_HEADER = (
    "at",
    "run",
    "kind",
    "key",
    "value",
    "quoted",
    "channel",
    "relayed_by",
    "by",
)

RUN_LOCKED = "E-CLK-RUN-LOCKED"
STATE_INVALID = "E-CLK-STATE-INVALID"
ITERATION_KEY = "E-CLK-ITERATION-KEY"
PREVIOUS_MISSING = "E-CLK-PREVIOUS-MISSING"
PLAN_SHAPE = "E-CLK-PLAN-SHAPE"
PLAN_NOT_READY = "E-CLK-PLAN-NOT-READY"
APPROVAL_REFUSED = "E-CLK-APPROVAL-REFUSED"
# Every code this module can raise (a test checks each against the data file).
CODES = (
    RUN_LOCKED,
    STATE_INVALID,
    ITERATION_KEY,
    PREVIOUS_MISSING,
    PLAN_SHAPE,
    PLAN_NOT_READY,
    APPROVAL_REFUSED,
)

RE_KEY = re.compile(r"[a-z0-9][a-z0-9-]*")
RE_RUN_ID = re.compile(r"icu-[a-z0-9][a-z0-9-]*-[0-9]{8}-[0-9]{4}(-[0-9]+)?")
RE_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
RE_RULING = re.compile(r"iteration-key ([^\s]+) ([^\s]+)")
RE_ESCAPE = re.compile(r"\\(.?)", re.DOTALL)
ESCAPES = {"t": "\t", "n": "\n", "\\": "\\"}


class StateError(Exception):
    """A refusal: a closed code, a plain sentence, and (where it applies) the iteration it concerns."""

    def __init__(self, code, message, iteration=None, detail=None):
        if code not in _CODES:
            raise ValueError(f"unknown error code {code!r}")
        self.code = code
        self.message = message
        self.iteration = iteration
        self.detail = detail or {}
        self.exit_code = _CODES[code]["exit"]
        super().__init__(f"{code}: {message}")


# ---------------------------------------------------------------- clock, host, hashes
def _now():
    return datetime.now(timezone.utc)


def _host():
    return socket.gethostname()


def _utc(moment):
    if moment.tzinfo is None:
        raise ValueError("a time needs its time zone")
    return moment.astimezone(timezone.utc)


def _iso(moment):
    return _utc(moment).strftime("%Y-%m-%dT%H:%M:%SZ")


def slug(text):
    """Lower-case ASCII letters and digits; every other run becomes one hyphen; trimmed; cut at 48 and trimmed again."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:48].strip("-")


def sha256(path):
    """The SHA-256 (hex) of one file's bytes."""
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _hash_now(path):
    try:
        return sha256(path)
    except (
        OSError
    ):  # a missing file (or a folder) compares as different from any recorded hash
        return "absent"


# ---------------------------------------------------------------- small file helpers
def _atomic_write(path, text):
    """Write ``text`` to ``<path>.tmp`` and rename it over ``path``; the temporary file is never left."""
    tmp = path.with_name(path.name + ".tmp")
    try:
        with open(tmp, "wb") as fh:
            fh.write(text.encode("utf-8"))
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    except BaseException:
        if tmp.exists():
            tmp.unlink()
        raise


def _append(path, text):
    """Append ``text`` and flush it to disk before returning."""
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
    with os.fdopen(fd, "ab") as fh:
        fh.write(text.encode("utf-8"))
        fh.flush()
        os.fsync(fh.fileno())


def _read_json(path, iteration=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise StateError(
            STATE_INVALID, f"cannot read {path}", iteration=iteration
        ) from None


def _dump(obj):
    return json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


# ---------------------------------------------------------------- state root
def check_state_root(state_root):
    """The state root must be absolute, exist, be writable and sit in no git checkout; return its resolved path.

    A ``.git`` entry (a folder or a file) in the folder or in any folder above it means a checkout.
    """
    raw = Path(os.fspath(state_root))
    if not raw.is_absolute():
        raise StateError(STATE_INVALID, f"state root {raw} is not an absolute path")
    try:
        real = raw.resolve(strict=True)
    except OSError:
        raise StateError(STATE_INVALID, f"state root {raw} does not exist") from None
    if not real.is_dir():
        raise StateError(STATE_INVALID, f"state root {raw} is not a folder")
    if not os.access(real, os.W_OK | os.X_OK):
        raise StateError(STATE_INVALID, f"state root {raw} cannot be written")
    for folder in (real, *real.parents):
        if (folder / ".git").exists():
            raise StateError(
                STATE_INVALID, f"state root {raw} is inside the git checkout {folder}"
            )
    return real


# ---------------------------------------------------------------- locks
def _lock_text(owner):
    return json.dumps(owner, sort_keys=True) + "\n"


def _read_lock(path):
    """The lock's record; ``{}`` when it exists but cannot be read; None when there is no lock."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    except OSError:
        return {}
    try:
        held = json.loads(text)
    except ValueError:
        return {}
    return held if isinstance(held, dict) else {}


def lock(path, owner):
    """Take the lock at ``path`` by an exclusive create and return the full owner record.

    ``owner`` holds ``run`` (or None), ``verb`` and, for a run lock, ``form``; ``host`` and ``started`` are filled in.
    A lock that exists is ``E-CLK-RUN-LOCKED`` whatever its age.
    """
    path = Path(path)
    full = dict(owner)
    full.setdefault("run", None)
    full["host"] = _host()
    full["started"] = _iso(_now())
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        held = _read_lock(path) or {}
        raise StateError(
            RUN_LOCKED,
            f"{path} is held by verb {held.get('verb')} of run {held.get('run')} "
            f"on {held.get('host')} since {held.get('started')}",
            detail={"held": held},
        ) from None
    except OSError:
        raise StateError(STATE_INVALID, f"cannot make the lock {path}") from None
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(_lock_text(full))
    return full


def release(path, owner):
    """Remove the lock at ``path`` only when it carries this owner's ``host`` and ``started``; say whether it did."""
    held = _read_lock(path)
    if not held or any(held.get(k) != owner.get(k) for k in ("host", "started")):
        return False
    Path(path).unlink()
    return True


@contextmanager
def writer_lock(state_root, run_id, verb):
    """Hold ``<state_root>/writer.lock`` for one step and release it afterwards, also after a failure."""
    path = Path(state_root) / "writer.lock"
    owner = lock(path, {"run": run_id, "verb": verb})
    try:
        yield owner
    finally:
        release(path, owner)


def take_over(run_dir, quoted):
    """Move ``run.lock`` and this run's ``writer.lock`` to a fresh owner and record the person's quoted words.

    A ``writer.lock`` held by another run (or with no run id) is left where it is. Returns the new owner, which the
    caller releases (the verb that resumes keeps ``run.lock`` and lets ``writer.lock`` go at once).
    """
    run_dir = Path(os.path.abspath(run_dir))
    if not str(quoted).strip():
        raise ValueError("a take-over needs the person's quoted words")
    state = _read_state(run_dir)
    state_root = run_dir.parents[2]
    owner = {
        "run": state["run"],
        "verb": "take-over",
        "host": _host(),
        "started": _iso(_now()),
    }
    moved = []
    for path in (run_dir / "run.lock", state_root / "writer.lock"):
        held = _read_lock(path)
        if held is None:
            continue
        if path.name == "writer.lock" and held.get("run") != state["run"]:
            continue
        body = dict(owner, form="resume") if path.name == "run.lock" else owner
        _atomic_write(path, _lock_text(body))
        moved.append(path.name)
    _append_record(
        run_dir,
        f"{_iso(_now())} take-over moved={','.join(moved) or 'none'} "
        f"quoted={json.dumps(str(quoted), ensure_ascii=False)}",
    )
    return dict(owner, form="resume")


# ---------------------------------------------------------------- the run folder
def make_run_id(state_root, iteration_key, now=None):
    """``icu-<iteration key>-<yyyymmdd-hhmm>`` (UTC), with ``-2``, ``-3`` for the lowest free number."""
    base = f"icu-{iteration_key}-{_utc(now or _now()):%Y%m%d-%H%M}"
    runs = Path(state_root) / iteration_key / "runs"
    number = 1
    while True:
        run_id = base if number == 1 else f"{base}-{number}"
        if not (runs / run_id).exists():
            return run_id
        number += 1


def new_run(state_root, iteration_key, run_id, form=None, plan_hash=None):
    """Make the run folder with its ``record.md`` stub and its first ``state.json``; an existing folder is refused."""
    if not RE_KEY.fullmatch(iteration_key):
        raise ValueError(f"bad iteration key {iteration_key!r}")
    if not RE_RUN_ID.fullmatch(run_id) or not run_id.startswith(
        f"icu-{iteration_key}-"
    ):
        raise ValueError(f"bad run id {run_id!r}")
    if not Path(state_root).is_dir():
        raise StateError(STATE_INVALID, f"state root {state_root} is not a folder")
    run_dir = Path(state_root) / iteration_key / "runs" / run_id
    try:
        run_dir.mkdir(parents=True, mode=0o700)
    except FileExistsError:
        raise StateError(
            RUN_LOCKED,
            f"the run folder {run_id} already exists",
            iteration=iteration_key,
        ) from None
    except OSError:
        raise StateError(
            STATE_INVALID, f"cannot make {run_dir}", iteration=iteration_key
        ) from None
    for sub in ("inputs", "live", "prompts", "status"):
        (run_dir / sub).mkdir(mode=0o700)
    _atomic_write(
        run_dir / "record.md", f"Status: incomplete\n# Record of run {run_id}\n"
    )
    _write_state(
        run_dir,
        {
            "v": VERSION,
            "run": run_id,
            "iteration_key": iteration_key,
            "form": form,
            "plan_hash": plan_hash,
            "gen": 1,
            "steps": {},
            "codes": {"push": None, "rollover": None, "handmade": None},
            "stop": None,
        },
    )
    return run_dir


def _read_state(run_dir):
    state = _read_json(Path(run_dir) / "state.json")
    if not isinstance(state, dict) or not isinstance(state.get("steps"), dict):
        raise StateError(STATE_INVALID, f"{run_dir}/state.json has no steps")
    return state


def _write_state(run_dir, state):
    _atomic_write(Path(run_dir) / "state.json", _dump(state))


def _append_record(run_dir, line):
    path = Path(run_dir) / "record.md"
    if not path.exists():
        _atomic_write(path, "Status: incomplete\n")
    _append(path, line.rstrip("\n") + "\n")


def _hashes(run_dir, paths):
    """``{path: sha256}`` for each path; a path under the run folder is kept relative to it."""
    base = os.path.abspath(run_dir)
    out = {}
    for raw in paths:
        full = os.path.abspath(raw if os.path.isabs(raw) else os.path.join(base, raw))
        inside = full.startswith(base + os.sep)
        out[os.path.relpath(full, base).replace(os.sep, "/") if inside else full] = (
            _hash_now(full)
        )
    return out


def record(run_dir, verb, inputs, outputs, status, step=None, ended=None):
    """Append one line to ``record.md`` and record the verb's input and output hashes and its step end in ``state.json``.

    ``inputs`` and ``outputs`` are paths (relative to the run folder, or absolute); the files are hashed now. The step is
    the verb's (``STEP_OF``) unless ``step`` is given; a step has ended when ``status`` is ``ok`` unless ``ended`` is
    given. The hashes of several verbs of one step are merged. ``record(run_dir, "resume", [], [], "refresh")`` marks
    S1 and every later recorded step unfinished and raises the preview generation (design 6, ``--refresh``).
    """
    run_dir = Path(run_dir)
    state = _read_state(run_dir)
    at = _iso(_now())
    if step is None:
        step = STEP_OF.get(verb)
    if step is not None and step not in STEPS:
        raise ValueError(f"unknown step {step!r}")
    if verb == "resume" and status == "refresh":
        for name in STEPS[1:]:
            if name in state["steps"]:
                state["steps"][name]["ended"] = False
        state["gen"] = state.get("gen", 1) + 1
        step = None
    elif step is not None:
        entry = state["steps"].setdefault(
            step, {"ended": False, "at": None, "inputs": {}, "outputs": {}}
        )
        entry["ended"] = (status == "ok") if ended is None else bool(ended)
        entry["at"] = at
        entry["inputs"].update(_hashes(run_dir, inputs))
        entry["outputs"].update(_hashes(run_dir, outputs))
    _write_state(run_dir, state)
    _append_record(
        run_dir,
        f"{at} {verb} {status}" + (f" step={step}" if step else ""),
    )


def stale(run_dir, every=False):
    """The first unfinished or stale step, or None; with ``every`` the list of it and every later step.

    A step is unfinished when it is recorded but did not end, or when it is one of ``REQUIRED_STEPS`` and not recorded.
    It is stale when an input file's hash today differs from the one recorded. A step that is neither is current until
    an earlier one is found, and then every later step (recorded or required) is stale with it.
    """
    state = _read_state(run_dir)
    base = os.path.abspath(run_dir)
    first = None
    for step in STEPS:
        entry = state["steps"].get(step)
        if entry is None:
            bad = step in REQUIRED_STEPS
        else:
            bad = not entry.get("ended") or any(
                _hash_now(rel if os.path.isabs(rel) else os.path.join(base, rel)) != sha
                for rel, sha in entry.get("inputs", {}).items()
            )
        if bad:
            first = step
            break
    if first is None:
        return [] if every else None
    if not every:
        return first
    later = STEPS[STEPS.index(first) :]
    return [
        s for s in later if s == first or s in state["steps"] or s in REQUIRED_STEPS
    ]


# ---------------------------------------------------------------- the iteration index and the iteration key
def _check_entry(entry, where):
    ok = (
        isinstance(entry, dict)
        and entry.get("v") == VERSION
        and entry.get("ev") in INDEX_EVENTS
        and isinstance(entry.get("iteration_id"), str)
        and entry["iteration_id"]
        and isinstance(entry.get("key"), str)
        and RE_KEY.fullmatch(entry["key"])
        and all(
            isinstance(entry.get(k), str) and RE_DATE.fullmatch(entry[k])
            for k in ("start", "end")
        )
    )
    if not ok:
        raise StateError(STATE_INVALID, f"iterations.jsonl is unreadable at {where}")
    return entry


def read_index(state_root):
    """Every line of ``<state_root>/iterations.jsonl`` in order (an absent file is an empty index)."""
    path = Path(state_root) / "iterations.jsonl"
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    except OSError:
        raise StateError(STATE_INVALID, f"cannot read {path}") from None
    entries = []
    for number, line in enumerate(text.split("\n"), 1):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except ValueError:
            raise StateError(
                STATE_INVALID, f"iterations.jsonl is unreadable at line {number}"
            ) from None
        entries.append(_check_entry(entry, f"line {number}"))
    return entries


def _latest_by_id(entries):
    """The last line of each iteration id gives its key (design 5.4)."""
    latest = {}
    for entry in entries:
        latest[entry["iteration_id"]] = entry
    return latest


def _day(value):
    ok = isinstance(value, str) and RE_DATE.fullmatch(value)
    try:
        return date.fromisoformat(value) if ok else None
    except ValueError:
        return None


def _parse_ruling(ruling, iteration_id, known_keys):
    """The key an ``iteration-key <iteration id> <key>`` ruling binds; refuse anything that is not exact."""
    if not isinstance(ruling, dict):
        raise StateError(APPROVAL_REFUSED, "the iteration-key ruling is not a ruling")
    match = RE_RULING.fullmatch(str(ruling.get("line", "")))
    if not match or match.group(1) != iteration_id:
        raise StateError(
            APPROVAL_REFUSED,
            "the ruling is not 'iteration-key <iteration id> <key>' for this iteration",
        )
    if match.group(2) not in known_keys:
        raise StateError(APPROVAL_REFUSED, "the ruling names a key no iteration has")
    channel = ruling.get("channel")
    if channel not in _VOCAB["channels"]:
        raise StateError(
            APPROVAL_REFUSED, "the ruling came by a channel that is not allowed"
        )
    if (
        not str(ruling.get("quoted", "")).strip()
        or not str(ruling.get("by", "")).strip()
    ):
        raise StateError(
            APPROVAL_REFUSED, "the ruling has no quoted words or no person"
        )
    if channel == "relay" and not str(ruling.get("relayed_by", "")).strip():
        raise StateError(
            APPROVAL_REFUSED, "a relayed ruling needs the coordinator's name"
        )
    return match.group(2)


def iteration_key(state_root, iteration, team_slug, ruling=None):
    """The key of ``iteration`` (a dict of ``id``, ``title``, ``start``, ``end``, optional ``handoff`` and ``run``).

    A known iteration id keeps its key whatever its title now says. A new id gets ``<team slug>-<slug(title)>`` and one
    ``new`` line in ``iterations.jsonl``. When that key already belongs to another id, or another id has the same start
    and end dates, nothing is written and ``E-CLK-ITERATION-KEY`` (a wait) names the entry found and the ruling to give.
    A ``ruling`` (a dict of ``line``, ``quoted``, ``channel``, ``relayed_by``, ``by``) of the form
    ``iteration-key <iteration id> <key>`` binds the id to an existing key and is recorded with its quoted words; the
    caller has already checked that ``by`` is the approver. The caller holds ``writer_lock``.
    """
    iteration_id = iteration.get("id")
    title = iteration.get("title")
    start, end = iteration.get("start"), iteration.get("end")
    if not (isinstance(iteration_id, str) and iteration_id and isinstance(title, str)):
        raise StateError(PLAN_SHAPE, "the iteration has no id or no title")
    d_start, d_end = _day(start), _day(end)
    if d_start is None or d_end is None or d_start > d_end:
        raise StateError(PLAN_SHAPE, "the iteration has no valid start and end dates")
    entries = read_index(state_root)
    latest = _latest_by_id(entries)
    if iteration_id in latest:
        return latest[iteration_id]["key"]
    path = Path(state_root) / "iterations.jsonl"
    entry = {
        "v": VERSION,
        "ev": "new",
        "iteration_id": iteration_id,
        "title": title,
        "start": start,
        "end": end,
        "handoff": iteration.get("handoff"),
        "at": _iso(_now()),
        "run": iteration.get("run"),
    }
    if ruling is not None:
        key = _parse_ruling(ruling, iteration_id, {e["key"] for e in latest.values()})
        entry.update(
            ev="iteration-key",
            key=key,
            quoted=str(ruling["quoted"]),
            channel=ruling["channel"],
            relayed_by=ruling.get("relayed_by") or None,
            by=ruling["by"],
        )
        _append(path, json.dumps(entry, ensure_ascii=False) + "\n")
        return key
    words = slug(title)
    if not words:
        raise StateError(
            PLAN_SHAPE,
            "the iteration title has no letters or digits to make a key from",
        )
    key = f"{team_slug}-{words}"
    found = next((e for e in latest.values() if e["key"] == key), None) or next(
        (e for e in latest.values() if (e["start"], e["end"]) == (start, end)), None
    )
    if found is not None:
        raise StateError(
            ITERATION_KEY,
            f"the key {key} cannot be given to iteration {iteration_id}: iteration "
            f"{found['iteration_id']} ({found['title']}) already has {found['key']} "
            f"for {found['start']} to {found['end']}",
            detail={
                "found": found,
                "key": key,
                "ruling": f"iteration-key {iteration_id} {found['key']}",
            },
        )
    entry["key"] = key
    _append(path, json.dumps(entry, ensure_ascii=False) + "\n")
    return key


def _check_mapping(state_root, key):
    """The previous iteration's mapping must exist (else PREVIOUS-MISSING) and be readable (else STATE-INVALID for it)."""
    path = Path(state_root) / key / "mapping.json"
    if not path.exists():
        raise StateError(
            PREVIOUS_MISSING, f"iteration {key} has no mapping.json", iteration=key
        )
    mapping = _read_json(path, key)
    if not isinstance(mapping, dict) or mapping.get("schema") != MAP_SCHEMA:
        raise StateError(
            STATE_INVALID, f"{path} is not a mapping this skill knows", iteration=key
        )


def previous_iteration(state_root, start, previous=None):
    """The previous iteration of one starting on ``start``, as a dict, or None when none is named.

    ``previous`` is ``"none"`` (recorded as ``from: none``), a published handoff folder (matched against the index), or
    None (the entry whose ``end`` is the latest before ``start``). The found iteration's mapping must exist and read.
    """
    if previous == "none":
        return {"from": "none", "iteration_id": None, "key": None, "title": None}
    if _day(start) is None:
        raise StateError(PLAN_SHAPE, "the iteration has no valid start date")
    entries = list(_latest_by_id(read_index(state_root)).values())
    if previous is not None:
        want = os.path.normpath(previous)
        hits = [
            e
            for e in entries
            if e.get("handoff") and os.path.normpath(e["handoff"]) == want
        ]
        if not hits:
            raise StateError(
                PREVIOUS_MISSING,
                "no iteration of the index or of a receipt import has that handoff folder",
            )
        found, source = hits[-1], "flag"
    else:
        earlier = sorted(
            (e for e in entries if e["end"] < start), key=lambda e: e["end"]
        )
        if not earlier:
            return None
        found, source = earlier[-1], "index"
    _check_mapping(state_root, found["key"])
    return {
        "from": source,
        "iteration_id": found["iteration_id"],
        "key": found["key"],
        "title": found["title"],
        "start": found["start"],
        "end": found["end"],
    }


# ---------------------------------------------------------------- rulings (read side only)
def _unescape(text):
    def one(match):
        if match.group(1) not in ESCAPES:
            raise ValueError("bad escape")
        return ESCAPES[match.group(1)]

    return RE_ESCAPE.sub(one, text)


def read_rulings(iter_dir):
    """The rows of ``<iteration folder>/rulings.tsv`` as dicts; each carries ``n``, its line after the header."""
    path = Path(iter_dir) / "rulings.tsv"
    iteration = Path(iter_dir).name
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    except OSError:
        raise StateError(
            STATE_INVALID, f"cannot read {path}", iteration=iteration
        ) from None
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if not lines or tuple(lines[0].split("\t")) != RULINGS_HEADER:
        raise StateError(
            STATE_INVALID, f"{path} has no valid header", iteration=iteration
        )
    rows = []
    for number, line in enumerate(lines[1:], 1):
        cells = line.split("\t")
        try:
            if len(cells) != len(RULINGS_HEADER):
                raise ValueError("column count")
            row = dict(zip(RULINGS_HEADER, (_unescape(c) for c in cells)))
        except ValueError:
            raise StateError(
                STATE_INVALID,
                f"{path} is unreadable at row {number}",
                iteration=iteration,
            ) from None
        if (
            row["kind"] not in _VOCAB["ruling_kinds"]
            or row["channel"] not in _VOCAB["channels"]
        ):
            raise StateError(
                STATE_INVALID,
                f"{path} has an unknown kind or channel at row {number}",
                iteration=iteration,
            )
        row["n"] = number
        rows.append(row)
    return rows


# ---------------------------------------------------------------- the one file written in a planning run folder
def write_contract(planning_run_dir, text):
    """Write ``<planning run dir>/clickup/return-contract.yaml`` whole: make ``clickup/``, write ``.tmp``, rename it over.

    This is the only write the skill makes in a planning run folder. The planning run folder itself is never made here.
    """
    base = Path(planning_run_dir)
    if not base.is_dir():
        raise StateError(
            PLAN_NOT_READY, f"the planning run folder {base} does not exist"
        )
    folder = base / "clickup"
    try:
        folder.mkdir(exist_ok=True)
        if not folder.is_dir():
            raise OSError("clickup is not a folder")
        _atomic_write(folder / "return-contract.yaml", text)
    except OSError:
        raise StateError(
            PLAN_NOT_READY, f"cannot write the contract in {folder}"
        ) from None
    return folder / "return-contract.yaml"
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## FILE tests/skills/iteration_clickup/test_state_root.py
```
"""The run folder, locks, iteration key and contract writer ``lib/state.py`` (design sections 5, 6 and 12.3).

Every test works in ``tmp_path``; the real home folder and the real state folders are never read. Each negative
sits beside the case it breaks. A fake clock and host name replace ``_now`` and ``_host`` of the module under test.
"""

import json
import os
import subprocess
from datetime import datetime, timedelta, timezone

import pytest

from .loader import DATA, load_lib

state = load_lib("state")

TEAM = "teamone"
ITER_A = {
    "id": "iter-a",
    "title": "Iteration 4",
    "start": "2027-01-04",
    "end": "2027-01-15",
}
ITER_B = {
    "id": "iter-b",
    "title": "Iteration 5",
    "start": "2027-01-18",
    "end": "2027-01-29",
}
T0 = datetime(2027, 1, 4, 9, 30, 12, tzinfo=timezone.utc)


@pytest.fixture
def root(tmp_path):
    folder = tmp_path / "state"
    folder.mkdir()
    return folder


@pytest.fixture
def clock(monkeypatch):
    """A settable fake clock and host name for the module under test."""
    now = {"t": T0, "host": "host-one"}
    monkeypatch.setattr(state, "_now", lambda: now["t"])
    monkeypatch.setattr(state, "_host", lambda: now["host"])
    return now


def listing(folder):
    return sorted(str(p.relative_to(folder)) for p in folder.rglob("*"))


def index_lines(folder):
    path = folder / "iterations.jsonl"
    return path.read_text(encoding="utf-8").splitlines() if path.exists() else []


def refusal(code, call, *args, **kwargs):
    with pytest.raises(state.StateError) as caught:
        call(*args, **kwargs)
    assert caught.value.code == code
    return caught.value


def start_run(root, key="teamone-iteration-4", **kwargs):
    run_id = state.make_run_id(root, key)
    return state.new_run(root, key, run_id, **kwargs)


# ---------------------------------------------------------------- error codes
def test_every_code_the_module_raises_is_in_the_data_file_with_its_exit():
    table = {
        c["code"]: c
        for c in json.loads((DATA / "error-codes.json").read_text())["codes"]
    }
    assert set(state.CODES) <= set(table)
    for code in state.CODES:
        assert state.StateError(code, "x").exit_code == table[code]["exit"]


def test_an_unknown_code_is_refused_by_the_error_class():
    with pytest.raises(ValueError):
        state.StateError("E-CLK-MADE-UP", "x")


# ---------------------------------------------------------------- slug and sha256
@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Iteration 4", "iteration-4"),
        ("  --Hello,   World!! ", "hello-world"),
        ("Café séance", "caf-s-ance"),
        ("a" * 60, "a" * 48),
        ("ab " * 20, "ab-" * 15 + "ab"),  # cut at 48 leaves a hyphen: trimmed again
    ],
)
def test_slug(text, expected):
    assert state.slug(text) == expected
    assert len(state.slug(text)) <= 48


def test_slug_of_only_symbols_is_empty_and_makes_no_key(root):
    assert state.slug("*** !!! ###") == ""
    odd = dict(ITER_A, title="*** !!! ###")
    error = refusal("E-CLK-PLAN-SHAPE", state.iteration_key, root, odd, TEAM)
    assert error.exit_code == 2
    assert listing(root) == []


def test_sha256_matches_known_value(tmp_path):
    path = tmp_path / "f.txt"
    path.write_bytes(b"abc")
    assert (
        state.sha256(path)
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )


# ---------------------------------------------------------------- run id and run folder
def test_run_id_is_utc_and_the_same_minute_gets_the_lowest_free_number(root):
    key = "teamone-iteration-4"
    plus_two = datetime(2027, 1, 4, 11, 30, 59, tzinfo=timezone(timedelta(hours=2)))
    first = state.make_run_id(root, key, plus_two)
    assert first == "icu-teamone-iteration-4-20270104-0930"
    state.new_run(root, key, first)
    second = state.make_run_id(root, key, plus_two)
    assert second == first + "-2"
    state.new_run(root, key, second)
    assert state.make_run_id(root, key, plus_two) == first + "-3"
    # another minute is a fresh base, and the first number is free again
    assert state.make_run_id(root, key, plus_two + timedelta(minutes=1)).endswith(
        "-20270104-0931"
    )


def test_a_run_id_that_exists_is_refused_not_reused(root):
    key = "teamone-iteration-4"
    run_id = state.make_run_id(root, key, T0)
    run_dir = state.new_run(root, key, run_id)
    (run_dir / "marker").write_text("kept")
    refusal("E-CLK-RUN-LOCKED", state.new_run, root, key, run_id)
    assert (run_dir / "marker").read_text() == "kept"


def test_a_naive_time_and_a_bad_id_are_refused(root):
    with pytest.raises(ValueError):
        state.make_run_id(root, "teamone-iteration-4", datetime(2027, 1, 4, 9, 30))
    with pytest.raises(ValueError):
        state.new_run(root, "teamone-iteration-4", "icu-other-key-20270104-0930")
    with pytest.raises(ValueError):
        state.new_run(root, "_probe", "icu-_probe-20270104-0930")


def test_new_run_makes_the_folder_stub_and_first_state(root, clock):
    run_dir = start_run(root, form="plan-run", plan_hash="h1")
    assert (
        run_dir
        == root
        / "teamone-iteration-4"
        / "runs"
        / "icu-teamone-iteration-4-20270104-0930"
    )
    for sub in ("inputs", "live", "prompts", "status"):
        assert (run_dir / sub).is_dir()
    assert (run_dir / "record.md").read_text().splitlines()[0] == "Status: incomplete"
    data = json.loads((run_dir / "state.json").read_text())
    assert data["v"] == 1 and data["gen"] == 1 and data["steps"] == {}
    assert (
        data["form"] == "plan-run"
        and data["plan_hash"] == "h1"
        and data["stop"] is None
    )
    assert data["codes"] == {"push": None, "rollover": None, "handmade": None}


def test_new_run_refuses_a_state_root_that_is_not_a_folder(tmp_path):
    error = refusal(
        "E-CLK-STATE-INVALID",
        state.new_run,
        tmp_path / "nope",
        "teamone-iteration-4",
        "icu-teamone-iteration-4-20270104-0930",
    )
    assert error.exit_code == 4
    assert not (tmp_path / "nope").exists()


# ---------------------------------------------------------------- the state root check
def test_state_root_check_accepts_a_plain_writable_folder(root):
    assert state.check_state_root(root) == root.resolve()


def test_state_root_check_refuses_missing_relative_and_file(tmp_path):
    refusal("E-CLK-STATE-INVALID", state.check_state_root, tmp_path / "missing")
    refusal("E-CLK-STATE-INVALID", state.check_state_root, "relative/state")
    plain = tmp_path / "plain"
    plain.write_text("x")
    refusal("E-CLK-STATE-INVALID", state.check_state_root, plain)


@pytest.mark.skipif(os.geteuid() == 0, reason="root can write to any folder")
def test_state_root_check_refuses_a_folder_that_cannot_be_written(tmp_path):
    folder = tmp_path / "closed"
    folder.mkdir()
    folder.chmod(0o500)
    try:
        refusal("E-CLK-STATE-INVALID", state.check_state_root, folder)
    finally:
        folder.chmod(0o700)


def test_state_root_inside_a_git_checkout_is_refused(tmp_path):
    checkout = tmp_path / "checkout"
    inner = checkout / "deep" / "state"
    inner.mkdir(parents=True)
    subprocess.run(
        ["git", "init", "-q", str(checkout)], check=True, capture_output=True
    )
    error = refusal("E-CLK-STATE-INVALID", state.check_state_root, inner)
    assert "git checkout" in error.message
    refusal("E-CLK-STATE-INVALID", state.check_state_root, checkout)
    outside = tmp_path / "outside"
    outside.mkdir()
    assert state.check_state_root(outside) == outside.resolve()


def test_a_git_file_as_in_a_linked_worktree_also_counts(tmp_path):
    checkout = tmp_path / "linked"
    inner = checkout / "state"
    inner.mkdir(parents=True)
    (checkout / ".git").write_text("gitdir: /elsewhere\n")
    refusal("E-CLK-STATE-INVALID", state.check_state_root, inner)


# ---------------------------------------------------------------- iteration key
def test_a_new_iteration_gets_team_slug_and_title_and_one_index_line(root, clock):
    assert state.iteration_key(root, ITER_A, TEAM) == "teamone-iteration-4"
    (line,) = index_lines(root)
    entry = json.loads(line)
    assert (
        entry["v"] == 1 and entry["ev"] == "new" and entry["iteration_id"] == "iter-a"
    )
    assert entry["key"] == "teamone-iteration-4" and entry["start"] == "2027-01-04"
    assert (
        entry["at"] == "2027-01-04T09:30:12Z"
        and entry["handoff"] is None
        and entry["run"] is None
    )


def test_a_known_iteration_id_keeps_its_key_after_a_title_change(root):
    first = state.iteration_key(root, ITER_A, TEAM)
    renamed = dict(ITER_A, title="Something else entirely")
    assert state.iteration_key(root, renamed, TEAM) == first
    assert len(index_lines(root)) == 1


def test_a_key_bound_to_another_id_is_the_wait_with_no_run_folder_and_no_index_line(
    root,
):
    state.iteration_key(root, ITER_A, TEAM)
    before = (listing(root), index_lines(root))
    twin = dict(
        ITER_A, id="iter-twin", start="2027-02-01", end="2027-02-12"
    )  # same title, other dates
    error = refusal("E-CLK-ITERATION-KEY", state.iteration_key, root, twin, TEAM)
    assert error.exit_code == 5
    assert error.detail["found"]["iteration_id"] == "iter-a"
    assert error.detail["ruling"] == "iteration-key iter-twin teamone-iteration-4"
    assert (listing(root), index_lines(root)) == before


def test_another_id_with_the_same_dates_is_the_wait_too(root):
    state.iteration_key(root, ITER_A, TEAM)
    before = (listing(root), index_lines(root))
    same_dates = dict(ITER_A, id="iter-recreated", title="A different title")
    error = refusal("E-CLK-ITERATION-KEY", state.iteration_key, root, same_dates, TEAM)
    assert error.detail["found"]["key"] == "teamone-iteration-4"
    assert (listing(root), index_lines(root)) == before


def test_the_same_start_sent_again_with_the_ruling_binds_the_key(root, clock):
    state.iteration_key(root, ITER_A, TEAM)
    recreated = dict(ITER_A, id="iter-recreated")
    error = refusal("E-CLK-ITERATION-KEY", state.iteration_key, root, recreated, TEAM)
    ruling = {
        "line": error.detail["ruling"],
        "quoted": "yes, same iteration, keep the old key",
        "channel": "chat",
        "relayed_by": "",
        "by": "clay",
    }
    assert (
        state.iteration_key(root, recreated, TEAM, ruling=ruling)
        == "teamone-iteration-4"
    )
    entry = json.loads(index_lines(root)[-1])
    assert entry["ev"] == "iteration-key" and entry["iteration_id"] == "iter-recreated"
    assert entry["quoted"] == "yes, same iteration, keep the old key"
    assert (entry["channel"], entry["by"], entry["relayed_by"]) == (
        "chat",
        "clay",
        None,
    )
    # the binding stands: the id keeps the key, with no ruling needed and no new line
    assert state.iteration_key(root, recreated, TEAM) == "teamone-iteration-4"
    assert len(index_lines(root)) == 2


@pytest.mark.parametrize(
    "change",
    [
        {
            "line": "iteration-key other-id teamone-iteration-4"
        },  # a ruling for another iteration
        {
            "line": "iteration-key iter-recreated teamone-never-made"
        },  # a key no iteration has
        {"line": "iteration-key iter-recreated teamone-iteration-4 now"},  # not exact
        {"channel": "dashboard"},  # a channel that is not allowed yet
        {"channel": "relay", "relayed_by": ""},  # a relay with no coordinator name
        {"quoted": "  "},  # no quoted words
    ],
)
def test_a_ruling_that_is_not_exact_is_refused_and_writes_nothing(root, change):
    state.iteration_key(root, ITER_A, TEAM)
    before = index_lines(root)
    good = {
        "line": "iteration-key iter-recreated teamone-iteration-4",
        "quoted": "yes",
        "channel": "chat",
        "relayed_by": "",
        "by": "clay",
    }
    recreated = dict(ITER_A, id="iter-recreated")
    assert (
        state.iteration_key(root, recreated, TEAM, ruling=good) == "teamone-iteration-4"
    )  # the passing case
    (root / "iterations.jsonl").write_text("\n".join(before) + "\n")  # undo it
    refusal(
        "E-CLK-APPROVAL-REFUSED",
        state.iteration_key,
        root,
        recreated,
        TEAM,
        ruling=dict(good, **change),
    )
    assert index_lines(root) == before


def test_a_bad_iteration_is_a_plan_shape_error_and_writes_nothing(root):
    for bad in (
        dict(ITER_A, id=""),
        dict(ITER_A, start="soon"),
        dict(ITER_A, start="2027-02-30"),
        dict(ITER_A, start="2027-01-20", end="2027-01-10"),
    ):
        refusal("E-CLK-PLAN-SHAPE", state.iteration_key, root, bad, TEAM)
    assert listing(root) == []


def test_an_unreadable_index_is_state_invalid(root):
    (root / "iterations.jsonl").write_text('{"v": 1, "ev": "new"}\n')
    refusal("E-CLK-STATE-INVALID", state.iteration_key, root, ITER_A, TEAM)
    (root / "iterations.jsonl").write_text("not json\n")
    refusal("E-CLK-STATE-INVALID", state.read_index, root)


# ---------------------------------------------------------------- previous iteration
def add_mapping(root, key, text=None):
    folder = root / key
    folder.mkdir(exist_ok=True)
    body = (
        text
        if text is not None
        else json.dumps({"schema": "iteration-clickup-map/1", "items": []})
    )
    (folder / "mapping.json").write_text(body)


def test_the_previous_iteration_is_found_by_dates(root):
    third = dict(id="iter-c", title="Iteration 6", start="2027-02-01", end="2027-02-12")
    for it in (ITER_A, ITER_B, third):
        state.iteration_key(root, it, TEAM)
        add_mapping(root, f"teamone-{state.slug(it['title'])}")
    found = state.previous_iteration(root, "2027-02-01")
    assert (found["from"], found["iteration_id"], found["key"]) == (
        "index",
        "iter-b",
        "teamone-iteration-5",
    )
    assert state.previous_iteration(root, "2027-01-18")["iteration_id"] == "iter-a"
    assert (
        state.previous_iteration(root, "2027-01-04") is None
    )  # nothing earlier: not named
    assert (
        state.previous_iteration(root, "2027-01-15") is None
    )  # an end on the start day is not before it


def test_previous_none_is_recorded_and_needs_no_mapping(root):
    state.iteration_key(root, ITER_A, TEAM)  # an earlier entry exists, with no mapping
    assert state.previous_iteration(root, "2027-02-01", previous="none") == {
        "from": "none",
        "iteration_id": None,
        "key": None,
        "title": None,
    }
    refusal(
        "E-CLK-PREVIOUS-MISSING", state.previous_iteration, root, "2027-02-01"
    )  # the same start, unnamed


def test_a_previous_handoff_folder_is_matched_against_the_index(root):
    state.iteration_key(root, dict(ITER_A, handoff="/handoffs/it4"), TEAM)
    add_mapping(root, "teamone-iteration-4")
    found = state.previous_iteration(root, "2027-02-01", previous="/handoffs/it4/")
    assert (found["from"], found["key"]) == ("flag", "teamone-iteration-4")
    refusal(
        "E-CLK-PREVIOUS-MISSING",
        state.previous_iteration,
        root,
        "2027-02-01",
        previous="/handoffs/unknown",
    )


def test_an_unreadable_mapping_is_state_invalid_for_that_iteration_only(root):
    state.iteration_key(root, ITER_A, TEAM)
    state.iteration_key(root, ITER_B, TEAM)
    add_mapping(root, "teamone-iteration-4", text="{not json")
    add_mapping(root, "teamone-iteration-5")
    error = refusal("E-CLK-STATE-INVALID", state.previous_iteration, root, "2027-01-18")
    assert error.iteration == "teamone-iteration-4"
    # the other iteration still reads, and keys are still assigned
    assert state.previous_iteration(root, "2027-02-01")["key"] == "teamone-iteration-5"
    third = dict(id="iter-c", title="Iteration 6", start="2027-02-01", end="2027-02-12")
    assert state.iteration_key(root, third, TEAM) == "teamone-iteration-6"
    add_mapping(root, "teamone-iteration-4", text=json.dumps({"schema": "another/1"}))
    refusal("E-CLK-STATE-INVALID", state.previous_iteration, root, "2027-01-18")


# ---------------------------------------------------------------- locks
def test_a_held_writer_lock_refuses_a_second_writer_and_is_never_removed_for_its_age(
    root, clock
):
    lock_path = root / "writer.lock"
    with state.writer_lock(root, "run-one", "intake"):
        held = json.loads(lock_path.read_text())
        assert held == {
            "host": "host-one",
            "run": "run-one",
            "started": "2027-01-04T09:30:12Z",
            "verb": "intake",
        }
        clock["t"] = T0 + timedelta(days=400)  # a long fake age
        os.utime(lock_path, (0, 0))  # and an old file time
        clock["host"] = "host-two"
        error = refusal(
            "E-CLK-RUN-LOCKED", state.writer_lock(root, "run-two", "derive").__enter__
        )
        assert error.exit_code == 4 and "intake" in error.message
        assert json.loads(lock_path.read_text()) == held  # still the first writer's
    assert not lock_path.exists()  # released by its own verb
    with state.writer_lock(root, "run-two", "derive"):  # and now free
        assert lock_path.exists()


def test_the_writer_lock_is_released_after_a_failure(root):
    with pytest.raises(RuntimeError):
        with state.writer_lock(root, "run-one", "derive"):
            raise RuntimeError("boom")
    assert not (root / "writer.lock").exists()


def test_a_verb_releases_only_a_lock_with_its_own_host_and_started(root, clock):
    path = root / "writer.lock"
    mine = state.lock(path, {"run": "r", "verb": "intake"})
    assert state.release(path, dict(mine, host="host-other")) is False
    assert state.release(path, dict(mine, started="2027-01-04T09:30:13Z")) is False
    assert path.exists()
    assert state.release(path, mine) is True
    assert state.release(path, mine) is False  # already gone


def test_an_unreadable_lock_still_blocks_and_is_not_released(root):
    path = root / "writer.lock"
    path.write_text("")
    refusal("E-CLK-RUN-LOCKED", state.lock, path, {"run": "r", "verb": "intake"})
    assert state.release(path, {"host": "h", "started": "s"}) is False
    assert path.exists()


def test_a_lock_in_a_missing_folder_is_state_invalid(tmp_path):
    refusal(
        "E-CLK-STATE-INVALID",
        state.lock,
        tmp_path / "nowhere" / "writer.lock",
        {"run": None, "verb": "x"},
    )


def test_the_run_lock_is_exclusive_and_records_its_form(root, clock):
    run_dir = start_run(root)
    owner = state.lock(
        run_dir / "run.lock", {"run": "r", "verb": "intake", "form": "plan-run"}
    )
    assert json.loads((run_dir / "run.lock").read_text())["form"] == "plan-run"
    refusal(
        "E-CLK-RUN-LOCKED",
        state.lock,
        run_dir / "run.lock",
        {"run": "r", "verb": "read", "form": "resume"},
    )
    assert state.release(run_dir / "run.lock", owner)


def test_take_over_moves_both_locks_and_records_the_quoted_words(root, clock):
    run_dir = start_run(root)
    run_id = run_dir.name
    state.lock(
        run_dir / "run.lock", {"run": run_id, "verb": "read", "form": "plan-run"}
    )
    state.lock(root / "writer.lock", {"run": run_id, "verb": "derive"})
    clock["host"], clock["t"] = "host-new", T0 + timedelta(hours=3)
    owner = state.take_over(run_dir, 'the old session died, "take it"')
    run_lock = json.loads((run_dir / "run.lock").read_text())
    writer = json.loads((root / "writer.lock").read_text())
    for held in (run_lock, writer):
        assert (held["host"], held["started"], held["verb"]) == (
            "host-new",
            "2027-01-04T12:30:12Z",
            "take-over",
        )
    assert run_lock["form"] == "resume" and writer.get("form") is None
    assert state.release(root / "writer.lock", owner) and state.release(
        run_dir / "run.lock", owner
    )
    last = (run_dir / "record.md").read_text().splitlines()[-1]
    assert "take-over moved=run.lock,writer.lock" in last
    assert json.dumps('the old session died, "take it"') in last


def test_take_over_leaves_a_writer_lock_of_another_run_alone(root, clock):
    run_dir = start_run(root)
    state.lock(
        run_dir / "run.lock", {"run": run_dir.name, "verb": "read", "form": "plan-run"}
    )
    state.lock(
        root / "writer.lock", {"run": "icu-other-run-20270104-0930", "verb": "intake"}
    )
    before = (root / "writer.lock").read_text()
    clock["host"] = "host-new"
    state.take_over(run_dir, "quoted words")
    assert (root / "writer.lock").read_text() == before
    assert "moved=run.lock " in (run_dir / "record.md").read_text().splitlines()[-1]


def test_take_over_needs_quoted_words(root):
    run_dir = start_run(root)
    with pytest.raises(ValueError):
        state.take_over(run_dir, "   ")


# ---------------------------------------------------------------- record and stale
def make_inputs(run_dir):
    (run_dir / "inputs" / "plan-projection.json").write_text("plan one")
    (run_dir / "live" / "clickup-1.json").write_text("live one")
    (run_dir / "desired.json").write_text("desired one")
    (run_dir / "texts.md").write_text("texts one")
    (run_dir / "preview.json").write_text("preview one")


def record_all(run_dir):
    make_inputs(run_dir)
    state.record(run_dir, "intake", [], ["inputs/plan-projection.json"], "ok")
    state.record(
        run_dir, "read", ["inputs/plan-projection.json"], ["live/clickup-1.json"], "ok"
    )
    state.record(run_dir, "derive", ["live/clickup-1.json"], ["desired.json"], "ok")
    state.record(run_dir, "texts", ["desired.json"], ["texts.md"], "ok")
    state.record(
        run_dir, "preview", ["desired.json", "texts.md"], ["preview.json"], "ok"
    )
    state.record(run_dir, "finish", ["preview.json"], ["result.md"], "ok")


def test_record_appends_a_line_and_the_hashes_and_step_end(root, clock):
    run_dir = start_run(root)
    make_inputs(run_dir)
    state.record(
        run_dir, "read", ["inputs/plan-projection.json"], ["live/clickup-1.json"], "ok"
    )
    data = json.loads((run_dir / "state.json").read_text())
    assert data["steps"]["S1"] == {
        "ended": True,
        "at": "2027-01-04T09:30:12Z",
        "inputs": {
            "inputs/plan-projection.json": state.sha256(
                run_dir / "inputs/plan-projection.json"
            )
        },
        "outputs": {
            "live/clickup-1.json": state.sha256(run_dir / "live/clickup-1.json")
        },
    }
    lines = (run_dir / "record.md").read_text().splitlines()
    assert lines[0] == "Status: incomplete"
    assert lines[-1] == "2027-01-04T09:30:12Z read ok step=S1"


def test_a_verb_that_does_not_end_leaves_its_step_unfinished_and_two_verbs_of_a_step_merge(
    root,
):
    run_dir = start_run(root)
    make_inputs(run_dir)
    state.record(run_dir, "intake", [], ["inputs/plan-projection.json"], "ok")
    state.record(
        run_dir, "import", ["desired.json"], [], "stop"
    )  # S0's second verb fails
    step = json.loads((run_dir / "state.json").read_text())["steps"]["S0"]
    assert step["ended"] is False
    assert set(step["outputs"]) == {"inputs/plan-projection.json"} and set(
        step["inputs"]
    ) == {"desired.json"}
    assert state.stale(run_dir) == "S0"


def test_a_verb_with_no_step_writes_only_the_record_line(root):
    run_dir = start_run(root)
    before = (run_dir / "state.json").read_text()
    state.record(run_dir, "status", [], [], "ok")
    assert (run_dir / "state.json").read_text() == before
    assert (run_dir / "record.md").read_text().splitlines()[-1].endswith("status ok")


def test_a_path_outside_the_run_folder_is_recorded_whole_and_a_missing_file_as_absent(
    root, tmp_path
):
    run_dir = start_run(root)
    outside = tmp_path / "rulings.tsv"
    outside.write_text("x")
    state.record(run_dir, "derive", [outside, "desired.json"], [], "ok")
    inputs = json.loads((run_dir / "state.json").read_text())["steps"]["S2"]["inputs"]
    assert inputs == {str(outside): state.sha256(outside), "desired.json": "absent"}


def test_a_finished_plan_run_start_is_current_and_an_unfinished_one_names_its_next_step(
    root,
):
    run_dir = start_run(root)
    assert state.stale(run_dir) == "S0"  # nothing recorded yet
    record_all(run_dir)
    assert state.stale(run_dir) is None and state.stale(run_dir, every=True) == []
    state_file = json.loads((run_dir / "state.json").read_text())
    del state_file["steps"]["S9"]
    (run_dir / "state.json").write_text(json.dumps(state_file))
    assert state.stale(run_dir) == "S9"  # S0 to S4 ended, finish has not


def test_a_changed_input_hash_marks_that_step_and_every_later_one_stale(root):
    run_dir = start_run(root)
    record_all(run_dir)
    (run_dir / "desired.json").write_text(
        "desired two"
    )  # the input of S3 and S4, the output of S2
    assert state.stale(run_dir) == "S3"
    assert state.stale(run_dir, every=True) == ["S3", "S4", "S9"]
    (run_dir / "live" / "clickup-1.json").write_text(
        "live two"
    )  # the input of S2: now earlier
    assert state.stale(run_dir) == "S2"
    assert state.stale(run_dir, every=True) == ["S2", "S3", "S4", "S9"]


def test_a_removed_input_counts_as_changed(root):
    run_dir = start_run(root)
    record_all(run_dir)
    (run_dir / "texts.md").unlink()
    assert state.stale(run_dir) == "S4"


def test_a_refresh_marks_s1_and_every_later_step_stale_and_raises_the_generation(root):
    run_dir = start_run(root)
    record_all(run_dir)
    assert state.stale(run_dir) is None
    state.record(run_dir, "resume", [], [], "refresh")
    assert state.stale(run_dir) == "S1"
    assert state.stale(run_dir, every=True) == ["S1", "S2", "S3", "S4", "S9"]
    data = json.loads((run_dir / "state.json").read_text())
    assert data["gen"] == 2 and data["steps"]["S0"]["ended"] is True
    state.record(
        run_dir, "read", [], ["live/clickup-1.json"], "ok"
    )  # S1 ends again: the next is S2
    assert state.stale(run_dir) == "S2"


def test_an_unreadable_state_file_is_state_invalid(root):
    run_dir = start_run(root)
    (run_dir / "state.json").write_text("[]")
    refusal("E-CLK-STATE-INVALID", state.stale, run_dir)
    refusal("E-CLK-STATE-INVALID", state.record, run_dir, "read", [], [], "ok")


# ---------------------------------------------------------------- rulings.tsv
HEADER = "\t".join(state.RULINGS_HEADER)


def test_rulings_are_read_with_their_line_numbers_and_escapes(root):
    folder = root / "teamone-iteration-4"
    folder.mkdir()
    row1 = "\t".join(
        [
            "2027-01-04T10:12:40Z",
            "run-1",
            "adopt",
            '["task", "x"]',
            "task0001",
            "adopt it",
            "chat",
            "",
            "clay",
        ]
    )
    row2 = "\t".join(
        [
            "2027-01-04T10:13:00Z",
            "run-1",
            "decided",
            "Owner/Repo#1",
            "done",
            "line one\\nline two\\t\\\\end",
            "relay",
            "coord",
            "clay",
        ]
    )
    (folder / "rulings.tsv").write_text("\n".join([HEADER, row1, row2]) + "\n")
    rows = state.read_rulings(folder)
    assert [r["n"] for r in rows] == [1, 2]
    assert (
        rows[0]["kind"] == "adopt"
        and rows[0]["relayed_by"] == ""
        and rows[0]["by"] == "clay"
    )
    assert (
        rows[1]["quoted"] == "line one\nline two\t\\end"
        and rows[1]["relayed_by"] == "coord"
    )


def test_an_absent_rulings_file_is_an_empty_list(root):
    assert state.read_rulings(root / "teamone-iteration-4") == []


@pytest.mark.parametrize(
    "text",
    [
        "wrong\theader\n",
        HEADER + "\ntoo\tfew\n",
        HEADER
        + "\n"
        + "\t".join(["a", "r", "adopt", "k", "v", "bad \\q escape", "chat", "", "clay"])
        + "\n",
        HEADER
        + "\n"
        + "\t".join(["a", "r", "invented", "k", "v", "q", "chat", "", "clay"])
        + "\n",
        HEADER
        + "\n"
        + "\t".join(["a", "r", "adopt", "k", "v", "q", "dashboard", "", "clay"])
        + "\n",
    ],
)
def test_an_unreadable_rulings_file_is_state_invalid_for_that_iteration(root, text):
    folder = root / "teamone-iteration-4"
    folder.mkdir()
    (folder / "rulings.tsv").write_text(text)
    error = refusal("E-CLK-STATE-INVALID", state.read_rulings, folder)
    assert error.iteration == "teamone-iteration-4"


# ---------------------------------------------------------------- the one file written in a planning run
def planning_run(tmp_path):
    run = tmp_path / "planning-run"
    (run / "plan").mkdir(parents=True)
    (run / "record.md").write_text("Status: incomplete\n")
    (run / "state.json").write_text("{}")
    (run / "plan" / "map.json").write_text("{}")
    return run


def snapshot(folder, skip=()):
    out = {}
    for path in sorted(folder.rglob("*")):
        rel = path.relative_to(folder)
        if path.is_file() and rel.parts[0] not in skip:
            out[str(rel)] = (state.sha256(path), path.stat().st_mtime_ns)
    return out


def test_write_contract_leaves_only_the_contract_and_changes_no_other_planning_file(
    tmp_path,
):
    run = planning_run(tmp_path)
    before = snapshot(run)
    state.write_contract(run, "worker_status: partial\n")
    contract = run / "clickup" / "return-contract.yaml"
    assert contract.read_text() == "worker_status: partial\n"
    assert sorted(p.name for p in (run / "clickup").iterdir()) == [
        "return-contract.yaml"
    ]
    assert (
        snapshot(run, skip=("clickup",)) == before
    )  # nothing else changed, not even a file time
    assert sorted(p.name for p in run.iterdir()) == [
        "clickup",
        "plan",
        "record.md",
        "state.json",
    ]
    state.write_contract(
        run, "worker_status: succeeded\n"
    )  # a later start replaces it whole
    assert contract.read_text() == "worker_status: succeeded\n"
    assert sorted(p.name for p in (run / "clickup").iterdir()) == [
        "return-contract.yaml"
    ]
    assert snapshot(run, skip=("clickup",)) == before


def test_write_contract_replaces_a_stale_temporary_file(tmp_path):
    run = planning_run(tmp_path)
    (run / "clickup").mkdir()
    (run / "clickup" / "return-contract.yaml.tmp").write_text("left by a crash")
    state.write_contract(run, "fresh\n")
    assert sorted(p.name for p in (run / "clickup").iterdir()) == [
        "return-contract.yaml"
    ]


def test_write_contract_never_makes_the_planning_run_folder(tmp_path):
    error = refusal(
        "E-CLK-PLAN-NOT-READY", state.write_contract, tmp_path / "absent-run", "x"
    )
    assert error.exit_code == 4
    assert not (tmp_path / "absent-run").exists()


def test_a_failed_rename_leaves_the_old_contract_and_no_temporary_file(
    tmp_path, monkeypatch
):
    run = planning_run(tmp_path)
    state.write_contract(run, "old\n")

    def broken(src, dst):
        raise OSError("disk full")

    with (
        monkeypatch.context() as patch
    ):  # a narrow patch: the folder guard's own patches stay in force
        patch.setattr(state.os, "replace", broken)
        refusal("E-CLK-PLAN-NOT-READY", state.write_contract, run, "new\n")
    assert (run / "clickup" / "return-contract.yaml").read_text() == "old\n"
    assert sorted(p.name for p in (run / "clickup").iterdir()) == [
        "return-contract.yaml"
    ]


def test_a_clickup_name_that_is_a_file_is_refused_and_replaced_by_nothing(tmp_path):
    run = planning_run(tmp_path)
    (run / "clickup").write_text("not a folder")
    refusal("E-CLK-PLAN-NOT-READY", state.write_contract, run, "x")
    assert (run / "clickup").read_text() == "not a folder"
```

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
