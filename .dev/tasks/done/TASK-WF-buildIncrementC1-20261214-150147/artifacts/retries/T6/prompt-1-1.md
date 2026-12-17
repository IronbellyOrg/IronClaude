25e71b2b27c8869720e5c49ee400b49e66f9c82e
Review one task for spec compliance.

Task brief: 
Depends on: Task 1, Task 2, Task 4

Create `SB/scripts/lib/journal.py`, `TD/test_mapping_journal.py` and `TD/test_reconcile_read_side.py` from DESIGN sections 5.4 (`journal.jsonl`, `mapping.json`), 7 ("The journal is the truth", "A torn last line", "The recovery line", "The reconcile") and 14 ("`lib/journal.py`" row). Public: `SCHEMA` (`iteration-clickup-map/1`), `append(iter_dir, event)` (one whole line with its newline in one write call, flushed and synced before it returns; when the last line lacks its newline it first writes a newline and then a `torn` event with the fragment's byte offset and length), `events(iter_dir)` (skips exactly a torn last line; any other unparsable line, or two events of one action id that disagree, or one item key with two different `clickup_id` values and no `released` or `duplicate` event between them, or a `verified` after no `intent`, `created`, `adopted` or `imported`, raises `E-CLK-STATE-INVALID` for that iteration only), `rebuild(iter_dir)` (the whole `mapping.json` from the journal, via a temporary file and a rename; an unknown schema word is refused; item state is the last event without a `duplicate_id`, with the table of 5.4), `recovery_line(team_slug, iteration_key, kind, feature_id, person_id)` and `parse_recovery_line(text)` (a JSON array in `Sync reference: [...]`), `marker(iteration_key, kind, task_id)` (`Sync record: <key> <kind> <task id>`), `probe_task(probe_journal, probe_run_id)` (reads the probe journal if it exists; None when there is none or more than one), `unmapped_matches(listing, state_root, imports, desired)` (a task carrying this team's recovery line, or the exact planned name under the planned parent, that is in no mapping under `state_root`, no `duplicates` list and no imported receipt; the ids of probe items count as mapped), and the read side of `reconcile(iter_dir, listing, rulings, facts, read_back)`: exactly one task carrying the recovery line is adopted (append `created` with `found_by: recovery-line`, then `verified` only when the `read_back` callable returns the task); two or more are the wait finding `E-CLK-AMBIGUOUS` with id, link and creation time of each; none leaves the item `unknown` with candidates (exact name and parent) listed; an existing `adopt` ruling journals the other tasks `duplicate`. Reconcile covers open creates of every iteration under `state_root`. It sends no request and never resends a create: the `failed` with `not-sent` resend and `recreate` are C-2.

Acceptance criteria:
T6.AC1: `TD/test_mapping_journal.py` passes: `rebuild` from the journal is byte-equal to an incrementally maintained mapping; a torn last line is skipped and the next append writes the newline and a `torn` event while the fragment stays in the file; an unknown schema, a disagreeing pair of events and a `verified` with no cause each raise `E-CLK-STATE-INVALID`; `parse_recovery_line(recovery_line(...))` round-trips including a feature item's null person.
T6.AC2: `TD/test_reconcile_read_side.py` passes: one match is adopted and read back with zero further events; two matches are `E-CLK-AMBIGUOUS` and append nothing; zero matches keep the item `unknown` and list candidates; a task with the exact name and no recovery line is never adopted; a task of an earlier iteration's open create is settled in its own journal; probe-item ids are counted as mapped.
T6.AC3: No function of `lib/journal.py` takes or calls a ClickUp client; a static test asserts the module imports only the standard library and `lib/state.py`.
T6.AC4: Under E0 `uv run pytest TD/test_mapping_journal.py TD/test_reconcile_read_side.py -q` and pinned ruff pass.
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
Start sha: 25e71b2b27c8869720e5c49ee400b49e66f9c82e
Diff against the start snapshot: # diff against the start snapshot 25e71b2b27c8869720e5c49ee400b49e66f9c82e (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
```
"""The journal, the mapping, the recovery line and the read side of the reconcile (design sections 5.4 and 7).

Standard library and ``lib/state.py`` only. No function here takes or calls a ClickUp client: the reconcile reads a
listing it is given, and the one read it needs after an adoption is a callable the caller passes (``read_back``). It
sends no request and never resends a create (the send side, ``failed`` with ``not-sent`` and ``recreate``, is a later
increment).

``journal.jsonl`` is the truth; ``mapping.json`` is a view that only ``rebuild`` writes. ``append`` writes the journal
line and nothing else, so the write-ahead path does as little as possible; the caller (or ``reconcile``, for the
iterations it changed) calls ``rebuild`` at the end of its step.

Every refusal that concerns one iteration's records is a ``state.StateError`` with code ``E-CLK-STATE-INVALID`` and the
iteration's folder name in ``iteration``. This module uses ``state._now``, ``state._iso``, ``state._dump`` and
``state._atomic_write`` of its sibling, so one fake clock serves both in the tests.
"""

import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from lib import state

SCHEMA = state.MAP_SCHEMA
VERSION = state.VERSION
STATE_INVALID = state.STATE_INVALID
AMBIGUOUS = "E-CLK-AMBIGUOUS"
UNMAPPED_MATCH = "E-CLK-UNMAPPED-MATCH"
# Every code this module raises or reports (a test checks each against the data file).
CODES = (STATE_INVALID, AMBIGUOUS, UNMAPPED_MATCH)

RECOVERY_PREFIX = "Sync reference: "
MARKER_PREFIX = "Sync record: "
MARKER_KINDS = ("close", "comment")
LINE_KINDS = ("feature", "task", "probe")
TORN = "torn"

with open(state.SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    _VOCAB = json.load(_fh)
EVENTS = tuple(_VOCAB["journal_events"])
OPS = tuple(_VOCAB["op_words"])
CAUSES = ("intent", "created", "adopted", "imported")
# The fields two events of one action, item and kind must agree on (design 7, "A torn last line").
SAME_FIELDS = {
    "intent": ("op", "list", "parent_clickup_id", "name", "sent_sha256"),
    "created": ("clickup_id",),
    "adopted": ("clickup_id",),
    "imported": ("clickup_id",),
}
# Fields an event may carry that fill the mapping item (design 5.4; the design leaves their event names open).
ITEM_FIELDS = (
    "kind",
    "parent_key",
    "person_id",
    "issues",
    "due_ms",
    "recovery_line",
    "assignee_ids",
)
IMPORT_FIELDS = (
    "name",
    "parent_clickup_id",
    "live_name_sha256",
    "live_desc_sha256",
) + ITEM_FIELDS


def _stamp():
    return state._iso(state._now())


def _invalid(folder, message):
    return state.StateError(STATE_INVALID, message, iteration=Path(folder).name)


def _key_text(item_key):
    return json.dumps(item_key)


def _digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- the recovery line and the marker
def _text(value, what):
    if not isinstance(value, str) or not value.strip() or "\n" in value:
        raise ValueError(f"{what} must be one non-empty line of text")
    return value


def recovery_line(team_slug, iteration_key, kind, feature_id, person_id):
    """``Sync reference: [<team slug>, <iteration key>, <kind>, <feature id>, <person id or null>]`` (a JSON array).

    A task item names its person; a feature item and the probe's scratch task have ``null`` in that place.
    """
    for what, value in (
        ("team slug", team_slug),
        ("iteration key", iteration_key),
        ("feature id", feature_id),
    ):
        _text(value, what)
    if kind not in LINE_KINDS:
        raise ValueError(f"a recovery line is for one of {LINE_KINDS}, not {kind!r}")
    if kind == "task":
        _text(person_id, "person id")
    elif person_id is not None:
        raise ValueError("only a task item names a person in its recovery line")
    return RECOVERY_PREFIX + json.dumps(
        [team_slug, iteration_key, kind, feature_id, person_id]
    )


def _valid_array(value):
    return (
        isinstance(value, list)
        and len(value) == 5
        and all(isinstance(v, str) and v for v in value[:4])
        and value[2] in LINE_KINDS
        and (
            (value[2] == "task" and isinstance(value[4], str) and value[4])
            or (value[2] != "task" and value[4] is None)
        )
    )


def _parsed_lines(text):
    """Every valid recovery line of a text (one per line that starts with the prefix), as parsed arrays."""
    if not isinstance(text, str):
        return
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith(RECOVERY_PREFIX):
            continue
        try:
            value = json.loads(line[len(RECOVERY_PREFIX) :])
        except ValueError:
            continue
        if _valid_array(value):
            yield value


def parse_recovery_line(text):
    """The array of the first valid ``Sync reference: [...]`` line of ``text``, or None."""
    return next(_parsed_lines(text), None)


def _item_key_of_line(parsed):
    kind = parsed[2]
    return ["task", parsed[3], parsed[4]] if kind == "task" else [kind, parsed[3]]


def marker(iteration_key, kind, task_id):
    """``Sync record: <iteration key> <kind> <task id>``, the last line of a close or comment text."""
    if kind not in MARKER_KINDS:
        raise ValueError(f"a marker is for one of {MARKER_KINDS}, not {kind!r}")
    for what, value in (("iteration key", iteration_key), ("task id", task_id)):
        if _text(value, what) != value.strip() or " " in value:
            raise ValueError(f"{what} must hold no space")
    return f"{MARKER_PREFIX}{iteration_key} {kind} {task_id}"


# ---------------------------------------------------------------- the journal: write
def _complete(event):
    """The event as written: ``v`` first, then the common keys, ``at`` filled in; a bad event is a ``ValueError``."""
    if not isinstance(event, dict):
        raise ValueError("an event is a dict")
    if event.get("v", VERSION) != VERSION:
        raise ValueError("an event has version 1")
    for key in ("ev", "run", "action", "item_key"):
        if key not in event:
            raise ValueError(f"an event needs {key!r}")
    ev, item_key = event["ev"], event["item_key"]
    if ev not in EVENTS:
        raise ValueError(f"unknown event word {ev!r}")
    for key in ("run", "action"):
        _text(event[key], key)
    if not (
        isinstance(item_key, list)
        and item_key
        and all(isinstance(part, str) and part for part in item_key)
    ):
        raise ValueError("an item key is a non-empty list of text")
    if ev == "duplicate":
        _text(event.get("duplicate_id"), "duplicate_id")
    if ev == "intent":
        if event.get("op") not in OPS:
            raise ValueError("an intent names one op word")
        if (
            event["op"] == "create"
            and parse_recovery_line(event.get("recovery_line")) is None
        ):
            raise ValueError("a create intent carries its recovery line")
    out = {"v": VERSION}
    for key in ("ev", "run", "action", "item_key"):
        out[key] = event[key]
    out["at"] = event.get("at") or _stamp()
    out.update({k: v for k, v in event.items() if k not in out})
    return out


def _torn_tail(path):
    """``(offset, length)`` of a last line that lacks its newline, else None. A missing file has none."""
    try:
        data = path.read_bytes()  # shortcut: whole file; read only the tail if a journal grows past a few thousand lines
    except FileNotFoundError:
        return None
    if not data or data.endswith(b"\n"):
        return None
    start = data.rfind(b"\n") + 1
    return start, len(data) - start


def _write(fd, data):
    """One write call, then a flush to disk."""
    if os.write(fd, data) != len(data):
        raise OSError("short write")
    os.fsync(fd)


def _line(obj):
    return (json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8")


def append(iter_dir, event):
    """Write ``event`` as one whole line with its newline, by one write call, synced to disk before returning.

    ``event`` has ``ev``, ``run``, ``action`` and ``item_key``; ``v`` and ``at`` are filled in. When the last line of the
    file lacks its newline (a host crash in an earlier append) a newline and a ``torn`` event with the fragment's byte
    offset and length are written first; the fragment itself stays in the file. A create ``intent`` also carries its
    ``recovery_line``. Nothing else is touched: ``mapping.json`` is made by ``rebuild``.
    """
    folder = Path(iter_dir)
    event = _complete(event)
    path = folder / "journal.jsonl"
    try:
        folder.mkdir(exist_ok=True)
        new_file = not path.exists()
        tail = _torn_tail(path)
        fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
        try:
            if tail is not None:
                note = {
                    "v": VERSION,
                    "ev": TORN,
                    "run": event["run"],
                    "at": event["at"],
                    "offset": tail[0],
                    "length": tail[1],
                }
                _write(fd, b"\n" + _line(note))
            _write(fd, _line(event))
        finally:
            os.close(fd)
        if new_file:  # the new directory entry must survive a crash too
            dfd = os.open(folder, os.O_RDONLY)
            try:
                os.fsync(dfd)
            finally:
                os.close(dfd)
    except OSError:
        raise _invalid(folder, f"cannot write {path}") from None
    return event


# ---------------------------------------------------------------- the journal: read
def _parse(raw):
    try:
        obj = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return None
    return obj if isinstance(obj, dict) else None


def _whole(text):
    return isinstance(text, str) and bool(text)


def _well_formed(e):
    if e.get("v") != VERSION:
        return False
    if e.get("ev") == TORN:
        return all(type(e.get(k)) is int and e[k] >= 0 for k in ("offset", "length"))
    item_key = e.get("item_key")
    return (
        e.get("ev") in EVENTS
        and _whole(e.get("run"))
        and _whole(e.get("action"))
        and _whole(e.get("at"))
        and isinstance(item_key, list)
        and bool(item_key)
        and all(_whole(part) for part in item_key)
        and (e["ev"] != "duplicate" or _whole(e.get("duplicate_id")))
    )


def _check(evs, folder):
    """The rules of design 5.4 and 7 that make a journal unusable; the first one broken is refused."""
    shown = {}  # (action, item, ev, attempt, other task) -> the fields its first event named
    named = {}  # item -> the ClickUp id its events name, since its last released or duplicate event
    caused = set()  # items with an intent, created, adopted or imported event
    for e in evs:
        item, ev = _key_text(e["item_key"]), e["ev"]
        fields = SAME_FIELDS.get(ev)
        if fields:
            ident = (
                e["action"],
                item,
                ev,
                e.get("attempt") if ev == "intent" else None,
                e.get("duplicate_id"),
            )
            values = tuple(e.get(f) for f in fields)
            if shown.setdefault(ident, values) != values:
                raise _invalid(
                    folder, f"two {ev} events of action {e['action']} disagree"
                )
        if e.get("duplicate_id"):
            if ev == "duplicate":
                named.pop(item, None)
            continue
        if ev == "released":
            named.pop(item, None)
        cid = e.get("clickup_id")
        if cid is not None and named.setdefault(item, cid) != cid:
            raise _invalid(
                folder,
                f"item {item} names two ClickUp ids with no released or duplicate event between",
            )
        if ev in CAUSES:
            caused.add(item)
        elif ev == "verified" and item not in caused:
            raise _invalid(
                folder,
                f"item {item} is verified with no intent, created, adopted or imported",
            )


def events(iter_dir):
    """Every event of ``<iter_dir>/journal.jsonl`` in order; an absent file is an empty journal.

    A last line without its newline is skipped, and so is a line a later ``torn`` event records by offset and length
    (``torn`` events themselves are not returned). Any other line that does not read, two events of one action that
    disagree, an item that names two ClickUp ids with no ``released`` or ``duplicate`` event between, and a ``verified``
    after no ``intent``, ``created``, ``adopted`` or ``imported`` raise ``E-CLK-STATE-INVALID`` for this iteration.
    """
    folder = Path(iter_dir)
    path = folder / "journal.jsonl"
    try:
        data = path.read_bytes()
    except FileNotFoundError:
        return []
    except OSError:
        raise _invalid(folder, f"cannot read {path}") from None
    chunks = data.split(b"\n")
    chunks.pop()  # b"" when the file ends with a newline, else the torn last line
    lines, offset = [], 0
    for number, raw in enumerate(chunks, 1):
        lines.append((number, offset, len(raw), _parse(raw)))
        offset += len(raw) + 1
    recorded = {
        (o["offset"], o["length"])
        for _, _, _, o in lines
        if o is not None and o.get("ev") == TORN and _well_formed(o)
    }
    found = []
    for number, start, length, obj in lines:
        if (start, length) in recorded:
            continue
        if obj is None or not _well_formed(obj):
            raise _invalid(folder, f"{path} cannot be read at line {number}")
        if obj["ev"] != TORN:
            found.append(obj)
    _check(found, folder)
    return found


# ---------------------------------------------------------------- the mapping
def _new_item(e):
    head = e["item_key"][0]
    return {
        "item_key": e["item_key"],
        "kind": e.get("kind") or (head if head in _VOCAB["item_kinds"] else None),
        "parent_key": None,
        "state": None,
        "clickup_id": None,
        "url": None,
        "name": None,
        "parent_clickup_id": None,
        "person_id": None,
        "assignee_ids": [],
        "issues": [],
        "due_ms": None,
        "sent_sha256": None,
        "live_name_sha256": None,
        "live_desc_sha256": None,
        "recovery_line": None,
        "duplicates": [],
        "last_action": None,
        "run": None,
        "closed": None,
    }


def _take(item, e, names):
    for name in names:
        if name in e:
            item[name] = e[name]


def _fold_item(item, e, pending):
    """Apply one event without ``duplicate_id`` to its item; ``pending`` is the op of the item's last intent."""
    ev = e["ev"]
    item["last_action"], item["run"] = e["action"], e["run"]
    if ev == "intent":
        item["state"] = "intent"
        pending[_key_text(e["item_key"])] = e.get("op")
        if e.get("op") == "create":
            _take(item, e, ("name", "parent_clickup_id", "sent_sha256") + ITEM_FIELDS)
    elif ev == "released":
        item["state"] = "intent"
    elif ev in ("created", "adopted"):
        item["state"] = "created"
        _take(item, e, ("clickup_id", "url"))
    elif ev in ("verified", "already-correct"):
        key = _key_text(e["item_key"])
        item["state"] = "verified"
        if ev == "verified":
            if pending.pop(key, None) == "close":
                item["state"] = "closed"
                item["closed"] = {
                    "at": e["at"],
                    "reason": e.get("reason") or "close",
                    "run": e["run"],
                }
            _take(item, e, ("live_name_sha256", "live_desc_sha256", "assignee_ids"))
    elif ev in ("unknown", "missing", "inaccessible"):
        item["state"] = ev
    elif ev == "imported":
        item["state"] = "verified"
        _take(item, e, ("clickup_id", "url") + IMPORT_FIELDS)
    elif ev == "deleted-probe":
        item["state"] = "deleted-probe"
        _take(item, e, ("clickup_id",))


def _fold_other(item, e):
    """An event with a ``duplicate_id`` is about that other task: it never changes the item's state."""
    if e["ev"] == "duplicate":
        if all(d["clickup_id"] != e["duplicate_id"] for d in item["duplicates"]):
            item["duplicates"].append(
                {
                    "clickup_id": e["duplicate_id"],
                    "ruling": e["action"],
                    "quoted": e.get("quoted"),
                    "closed_at": None,
                }
            )
    elif e["ev"] == "verified":
        for d in item["duplicates"]:
            if d["clickup_id"] == e["duplicate_id"] and d["closed_at"] is None:
                d["closed_at"] = e["at"]


def _iteration_block(folder):
    found = {}
    for entry in state.read_index(folder.parent):
        if entry["key"] == folder.name:
            found = entry
    return {
        "key": folder.name,
        "id": found.get("iteration_id"),
        "title": found.get("title"),
        "start": found.get("start"),
        "end": found.get("end"),
    }


def _mapping_of(folder, evs):
    items, pending = {}, {}
    list_id = workspace = imported_from = None
    for e in evs:
        key = _key_text(e["item_key"])
        if list_id is None and e.get("list"):
            list_id = e["list"]
        if workspace is None and e.get("workspace_id"):
            workspace = e["workspace_id"]
        if e["ev"] == "imported" and imported_from is None:
            imported_from = {
                "path": e.get("receipt_path"),
                "sha256": e.get("receipt_sha256"),
            }
        if e.get("duplicate_id"):
            if key in items:
                _fold_other(items[key], e)
            continue
        if e["ev"] in ("drift", "failed"):
            if key in items:  # these two leave the state as it was
                items[key]["last_action"], items[key]["run"] = e["action"], e["run"]
            continue
        item = items.setdefault(key, _new_item(e))
        _fold_item(item, e, pending)
    issue_index = {}
    for item in items.values():
        if item["state"] != "closed":
            for story in item["issues"]:
                issue_index.setdefault(
                    story, {"item_key": item["item_key"], "earlier": []}
                )
    return {
        "schema": SCHEMA,
        "iteration": _iteration_block(folder),
        "list": {"id": list_id, "workspace_id": workspace},
        "origin": "imported" if imported_from else "skill",
        "imported_from": imported_from,
        "items": list(items.values()),
        "issue_index": issue_index,
    }


def _read_mapping(folder):
    """The existing ``mapping.json`` as a dict, or None when there is none; an unreadable one or another schema is refused."""
    path = Path(folder) / "mapping.json"
    try:
        found = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        raise _invalid(folder, f"cannot read {path}") from None
    if not isinstance(found, dict) or found.get("schema") != SCHEMA:
        raise _invalid(folder, f"{path} is not a mapping this skill knows")
    return found


def rebuild(iter_dir):
    """Write the whole ``mapping.json`` from the journal (temporary file, then rename) and return it.

    An existing ``mapping.json`` of another schema word, or one that cannot be read, is refused and left alone. An
    item's state is that of its last event without a ``duplicate_id`` (the table of design 5.4). The probe's journal has
    no mapping.
    """
    folder = Path(iter_dir)
    if folder.name.startswith("_"):
        raise ValueError("the probe's journal has no mapping")
    _read_mapping(folder)
    if not (folder / "journal.jsonl").exists():
        raise _invalid(folder, f"{folder} has no journal")
    mapping = _mapping_of(folder, events(folder))
    try:
        state._atomic_write(folder / "mapping.json", state._dump(mapping))
    except OSError:
        raise _invalid(folder, f"cannot write {folder / 'mapping.json'}") from None
    return mapping


# ---------------------------------------------------------------- the probe's scratch task
def probe_task(probe_journal, probe_run_id):
    """The one scratch task probe run ``probe_run_id`` created: ``clickup_id``, ``list``, ``url`` and ``state``.

    ``probe_journal`` is the probe journal file or its folder. None when there is no journal, no create, or more than
    one task created by that run.
    """
    path = Path(probe_journal)
    folder = path if path.is_dir() or path.suffix == "" else path.parent
    item_key = ["probe", probe_run_id]
    mine = [e for e in events(folder) if e["item_key"] == item_key]
    ids = {
        e["clickup_id"]
        for e in mine
        if e["ev"] == "created" and not e.get("duplicate_id") and e.get("clickup_id")
    }
    if len(ids) != 1:
        return None
    mapping = _mapping_of(folder, mine)
    item = mapping["items"][0]
    return {
        "clickup_id": item["clickup_id"],
        "list": next((e["list"] for e in mine if e.get("list")), None),
        "url": item["url"],
        "state": item["state"],
    }


# ---------------------------------------------------------------- what the state root already maps
def _iteration_folders(state_root):
    try:
        names = sorted(Path(state_root).iterdir())
    except OSError:
        raise state.StateError(
            STATE_INVALID, f"cannot read the state root {state_root}"
        ) from None
    return [
        p
        for p in names
        if p.is_dir()
        and not p.name.startswith("_")
        and ((p / "journal.jsonl").exists() or (p / "mapping.json").exists())
    ]


def _event_ids(evs):
    ids = set()
    for e in evs:
        for name in ("clickup_id", "duplicate_id"):
            if e.get(name):
                ids.add(str(e[name]))
    return ids


def _mapping_ids(folder):
    found = _read_mapping(folder)
    ids = set()
    for item in (found or {}).get("items") or []:
        if isinstance(item, dict):
            if item.get("clickup_id"):
                ids.add(str(item["clickup_id"]))
            for dup in item.get("duplicates") or []:
                if isinstance(dup, dict) and dup.get("clickup_id"):
                    ids.add(str(dup["clickup_id"]))
    return ids


def _mapped_ids(state_root, loaded):
    """Every ClickUp id any iteration's journal or mapping names, a duplicate's included, and the probe's."""
    ids = set()
    for folder in _iteration_folders(state_root):
        ids |= _event_ids(loaded[folder] if folder in loaded else events(folder))
        ids |= _mapping_ids(folder)
    ids |= _event_ids(events(Path(state_root) / "_probe"))
    return ids


def _task_lines(task):
    lines = list(
        _parsed_lines(task.get("markdown_description") or task.get("description"))
    )
    lines += _parsed_lines(task.get("recovery_line"))
    return lines


def _created_ms(task):
    try:
        return int(task.get("date_created"))
    except (TypeError, ValueError):
        return None


def _created(task):
    ms = _created_ms(task)
    if ms is None:
        return None
    try:
        return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%SZ"
        )
    except (OverflowError, OSError, ValueError):
        return None


def _summary(task):
    return {
        "clickup_id": str(task["id"]),
        "url": task.get("url"),
        "name": task.get("name"),
        "created": _created(task),
    }


def unmapped_matches(listing, state_root, imports, desired, team_slug):
    """The tasks of ``listing`` that look like this skill's items but that no record names.

    A task matches when it carries a recovery line with ``team_slug`` (any iteration key), or has the exact planned name
    of a create row of ``desired`` under its planned parent. ``desired`` is the list of create rows, each a dict with
    ``name``, ``parent_clickup_id`` (None when the parent is itself a create row, or for a feature: no parent
    condition) and optionally ``item_key``. A task whose id is in no iteration's journal or mapping, in no ``duplicates``
    list, not a probe item's id and not in ``imports`` (the ClickUp ids the imported receipts name) is returned as a dict
    of ``clickup_id``, ``url``, ``name``, ``created``, ``found_by`` (``recovery-line`` or ``name``) and ``item_key``.
    """
    mapped = _mapped_ids(state_root, {}) | {str(i) for i in imports}
    found = []
    for task in listing:
        if task.get("id") is None or str(task["id"]) in mapped:
            continue
        line = next((p for p in _task_lines(task) if p[0] == team_slug), None)
        if line is not None:
            found.append(
                dict(
                    _summary(task),
                    found_by="recovery-line",
                    item_key=_item_key_of_line(line),
                )
            )
            continue
        for row in desired:
            same_parent = row.get("parent_clickup_id") is None or str(
                task.get("parent") or ""
            ) == str(row["parent_clickup_id"])
            if task.get("name") == row["name"] and same_parent:
                found.append(
                    dict(_summary(task), found_by="name", item_key=row.get("item_key"))
                )
                break
    return found


# ---------------------------------------------------------------- the reconcile, read side
def _event(ev, run, action, item_key, **extra):
    return dict({"ev": ev, "run": run, "action": action, "item_key": item_key}, **extra)


def _open_creates(evs):
    """For each item whose last event (without a ``duplicate_id``) is an ``intent`` or an ``unknown`` of a create that no
    ``created``, ``adopted`` or ``imported`` event settled: ``(last event, the create intent)``."""
    seen = {}
    for e in evs:
        if e.get("duplicate_id"):
            continue
        row = seen.setdefault(
            _key_text(e["item_key"]), {"intent": None, "settled": False}
        )
        row["last"] = e
        if e["ev"] == "intent":
            row["intent"], row["settled"] = e, False
        elif e["ev"] in ("created", "adopted", "imported"):
            row["settled"] = True
    return [
        (row["last"], row["intent"])
        for row in seen.values()
        if row["last"]["ev"] in ("intent", "unknown")
        and row["intent"] is not None
        and row["intent"].get("op") == "create"
        and not row["settled"]
    ]


def _adopt_ruling(rows, item_key):
    """The latest ``adopt`` ruling for this item key: a row of ``state.read_rulings``."""
    hit = None
    for row in rows or []:
        if row.get("kind") != "adopt":
            continue
        try:
            same = json.loads(row.get("key")) == item_key
        except (TypeError, ValueError):
            same = False
        if same:
            hit = row
    return hit


def _status_word(task):
    status = task.get("status")
    return status.get("status") if isinstance(status, dict) else status


def _verify(folder, run, action, item_key, task_id, read_back):
    """Read the task back and, only when it comes back, append ``verified``; say whether it did."""
    task = read_back(task_id)
    if not isinstance(task, dict) or str(task.get("id")) != task_id:
        return False
    text = task.get("markdown_description") or task.get("description") or ""
    append(
        folder,
        _event(
            "verified",
            run,
            action,
            item_key,
            live_name_sha256=_digest(str(task.get("name") or "")),
            live_desc_sha256=_digest(text if isinstance(text, str) else ""),
            status=_status_word(task),
            assignee_ids=[
                a.get("id") if isinstance(a, dict) else a
                for a in task.get("assignees") or []
            ],
        ),
    )
    return True


def _settle(folder, last, intent, ctx):
    item_key, action, run = intent["item_key"], intent["action"], ctx["run"]
    parsed = parse_recovery_line(intent.get("recovery_line"))
    if parsed is None:
        raise _invalid(
            folder, f"the create of {_key_text(item_key)} has no readable recovery line"
        )
    by_id = ctx["by_id"]
    matches = [t for t in ctx["listing"] if parsed in _task_lines(t)]
    base = {"iteration": folder.name, "item_key": item_key}
    ruling = _adopt_ruling(ctx["rulings"][folder], item_key)
    if ruling is not None:
        chosen = by_id.get(str(ruling["value"]))
        if chosen is None:
            return dict(
                base, outcome="ruling-task-not-found", clickup_id=str(ruling["value"])
            )
        quoted, ruled = ruling["quoted"], f"ruling:{ruling['n']}"
        tid = str(chosen["id"])
        append(
            folder,
            _event(
                "adopted",
                run,
                ruled,
                item_key,
                clickup_id=tid,
                url=chosen.get("url"),
                quoted=quoted,
            ),
        )
        others = [str(t["id"]) for t in matches if str(t["id"]) != tid]
        for other in others:
            append(
                folder,
                _event(
                    "duplicate", run, ruled, item_key, duplicate_id=other, quoted=quoted
                ),
            )
        verified = _verify(folder, run, ruled, item_key, tid, ctx["read_back"])
        ctx["changed"].add(folder)
        return dict(
            base,
            outcome="adopted",
            clickup_id=tid,
            found_by="adopt",
            verified=verified,
            duplicates=others,
        )
    if len(matches) == 1:
        task = matches[0]
        tid = str(task["id"])
        append(
            folder,
            _event(
                "created",
                run,
                action,
                item_key,
                clickup_id=tid,
                url=task.get("url"),
                found_by="recovery-line",
            ),
        )
        verified = _verify(folder, run, action, item_key, tid, ctx["read_back"])
        ctx["changed"].add(folder)
        return dict(
            base,
            outcome="adopted",
            clickup_id=tid,
            found_by="recovery-line",
            verified=verified,
            duplicates=[],
        )
    if len(matches) > 1:
        tasks = sorted(
            matches,
            key=lambda t: (_created_ms(t) is None, _created_ms(t) or 0, str(t["id"])),
        )
        return dict(
            base,
            outcome="ambiguous",
            code=AMBIGUOUS,
            tasks=[_summary(t) for t in tasks],
            ruling=f"adopt {_key_text(item_key)} <task id>",
        )
    if (
        last["ev"] == "intent"
    ):  # an intent with no later event is `unknown` on resume (design 7)
        append(
            folder,
            _event("unknown", run, action, item_key, reason="intent-without-result"),
        )
        ctx["changed"].add(folder)
    wanted_parent = intent.get("parent_clickup_id") or None
    candidates = [
        _summary(t)
        for t in ctx["listing"]
        if t.get("name") == intent.get("name")
        and (t.get("parent") or None) == wanted_parent
        and str(t["id"]) not in ctx["mapped"]
    ]
    return dict(
        base,
        outcome="unknown",
        candidates=candidates,
        search={
            "scope": ctx["scope"],
            "at": _stamp(),
            "matches": 0,
            "candidates": len(candidates),
        },
    )


def reconcile(iter_dir, listing, rulings, facts, read_back):
    """Settle the open creates of every iteration under ``iter_dir``'s state root against ``listing``; return one dict each.

    ``listing`` is the complete task listing of the search scope (the caller refuses a partial one). ``rulings`` are
    the rows of ``state.read_rulings`` for ``iter_dir``'s iteration (other iterations' own ``rulings.tsv`` are read
    here). ``facts`` holds ``run`` (the run id) and may hold ``scope`` (the list ids searched). ``read_back(task_id)``
    returns the task as ClickUp now has it, or None.

    For each item whose last event is an ``intent`` or an ``unknown`` of a create: exactly one task with the item's
    recovery line is adopted (``created`` with ``found_by: recovery-line``, then ``verified`` when ``read_back``
    returns the task); two or more are an ``ambiguous`` result (code ``E-CLK-AMBIGUOUS``, each task's id, link and
    creation time) and nothing is appended; none leaves the item ``unknown`` with the tasks of its exact name and parent
    as ``candidates``. An ``adopt`` ruling adopts the task it names and journals every other task with the line
    ``duplicate``. Nothing is sent and no create is repeated. A journal that cannot be read raises
    ``E-CLK-STATE-INVALID`` for its iteration before anything is appended. The caller holds ``writer.lock``.
    """
    own = Path(iter_dir)
    root = own.parent
    folders = _iteration_folders(root)
    loaded = {folder: events(folder) for folder in folders}
    rulings_of = {
        folder: (rulings if folder == own else state.read_rulings(folder))
        for folder in folders
    }
    mapped = _mapped_ids(root, loaded)
    tasks = [t for t in listing if t.get("id") is not None]
    scope = facts.get("scope")
    if scope is None:
        scope = sorted(
            {
                str(
                    t["list"].get("id")
                    if isinstance(t.get("list"), dict)
                    else t.get("list")
                )
                for t in tasks
                if t.get("list")
            }
        )
    ctx = {
        "run": facts["run"],
        "listing": tasks,
        "by_id": {str(t["id"]): t for t in tasks},
        "rulings": rulings_of,
        "read_back": read_back,
        "mapped": mapped,
        "scope": scope,
        "changed": set(),
    }
    results = []
    for folder in folders:
        for last, intent in _open_creates(loaded[folder]):
            results.append(_settle(folder, last, intent, ctx))
    for folder in sorted(ctx["changed"]):
        rebuild(folder)
    return results
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## FILE tests/skills/iteration_clickup/journal_kit.py
```
"""Builders shared by ``test_mapping_journal.py`` and ``test_reconcile_read_side.py``.

Not a test module. Every id, name and url built here is made up (the rule of ``idrules.py`` is checked on each event
and task, leaving out the ``at`` times and the run id, which hold dates by design). Nothing here touches the real home
folder or a real state folder: the callers pass a ``tmp_path`` folder.
"""

import json
from datetime import datetime, timedelta, timezone

from .idrules import problems
from .loader import load_lib

state = load_lib("state")
journal = load_lib("journal")

TEAM = "teamone"
KEY = "teamone-iteration-4"
EARLIER = "teamone-iteration-3"
RUN = "icu-teamone-iteration-4-run-a"
FEATURE = ["feature", "coordinators"]
TASK = ["task", "coordinators", "william"]
SECOND = ["task", "coordinators", "clay"]
PROBE = ["probe", "icu-probe-run-a"]
T0 = datetime(2027, 1, 4, 9, 30, 12, tzinfo=timezone.utc)
HEX = "ab" * 32


def make_root(tmp_path):
    root = tmp_path / "state"
    root.mkdir()
    return root


def iteration_dir(root, key=KEY):
    folder = root / key
    folder.mkdir(exist_ok=True)
    return folder


def install_clock(monkeypatch):
    """Every ``at`` the module under test makes is one second after the one before."""
    count = {"n": 0}

    def tick():
        count["n"] += 1
        return T0 + timedelta(seconds=count["n"])

    monkeypatch.setattr(state, "_now", tick)


def made_up(obj):
    shown = {k: v for k, v in obj.items() if k not in ("at", "run")}
    assert problems(shown) == [], problems(shown)
    return obj


def line_for(key, iteration=KEY):
    if key[0] == "feature":
        return journal.recovery_line(TEAM, iteration, "feature", key[1], None)
    if key[0] == "task":
        return journal.recovery_line(TEAM, iteration, "task", key[1], key[2])
    return journal.recovery_line(TEAM, "_probe", "probe", key[1], None)


def ev(word, key=TASK, action="1:p-01", **extra):
    return made_up({"ev": word, "run": RUN, "action": action, "item_key": key, **extra})


def intent(key=TASK, action="1:p-01", iteration=KEY, **extra):
    """A create intent as the push writes it (the fields the design leaves open are named in deviations.md)."""
    fields = {
        "op": "create",
        "list": "list0001",
        "name": "Name of " + "-".join(key[1:]),
        "parent_clickup_id": None if key[0] == "feature" else "task0001",
        "sent_sha256": HEX,
        "attempt": 1,
        "recovery_line": line_for(key, iteration),
    }
    fields.update(extra)
    return ev("intent", key, action, **fields)


def full(event, at=None):
    """An event as it is written to the file (for journals the tests write by hand)."""
    return dict({"v": 1}, **event, at=at or "2027-01-04T09:30:12Z")


def write_journal(folder, events, tail=b"", at=None):
    folder.mkdir(exist_ok=True)
    text = "".join(json.dumps(full(e, at)) + "\n" for e in events)
    (folder / "journal.jsonl").write_bytes(text.encode("utf-8") + tail)
    return folder / "journal.jsonl"


def task(task_id, name, parent=None, line=None, created="1798000000000", **extra):
    text = "What this is for.\n" + (line + "\n" if line else "") + "Time logged here."
    out = {
        "id": task_id,
        "name": name,
        "parent": parent,
        "url": f"https://app.clickup.com/t/{task_id}",
        "date_created": created,
        "list": {"id": "list0001"},
        "markdown_description": text,
        "status": {"status": "to do"},
        "assignees": [{"id": 9000001}],
    }
    out.update(extra)
    made_up({k: v for k, v in out.items() if k != "markdown_description"})
    return out


class ReadBack:
    """The ``read_back`` callable of ``reconcile``: serves the tasks it holds and records every id asked."""

    def __init__(self, tasks=()):
        self.tasks = {t["id"]: t for t in tasks}
        self.calls = []

    def __call__(self, task_id):
        self.calls.append(task_id)
        return self.tasks.get(task_id)
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## FILE tests/skills/iteration_clickup/test_mapping_journal.py
```
"""The journal, the mapping, the recovery line and the marker of ``lib/journal.py`` (design sections 5.4 and 7).

Every test works in ``tmp_path``; the real home folder and the real state folders are never read. Each negative sits
beside the case it breaks. The reconcile and the unmapped-match search are in ``test_reconcile_read_side.py``.
"""

import ast
import json
import os
import sys

import pytest

from .journal_kit import (
    EARLIER,
    FEATURE,
    HEX,
    KEY,
    PROBE,
    RUN,
    SECOND,
    TASK,
    ev,
    full,
    install_clock,
    intent,
    iteration_dir,
    journal,
    line_for,
    make_root,
    state,
    write_journal,
)
from .loader import DATA, SCRIPTS

VOCAB = json.loads((DATA / "vocabulary.json").read_text(encoding="utf-8"))
CODES = {
    c["code"]: c
    for c in json.loads((DATA / "error-codes.json").read_text(encoding="utf-8"))[
        "codes"
    ]
}
IMPORT = "import:abcdefabcdef"
FRAGMENT = b'{"v": 1, "ev": "verif'


@pytest.fixture
def root(tmp_path):
    return make_root(tmp_path)


@pytest.fixture
def it(root):
    return iteration_dir(root)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)


def raw(folder):
    return (folder / "journal.jsonl").read_bytes()


def refused(call, *args, folder=None):
    with pytest.raises(state.StateError) as caught:
        call(*args)
    assert caught.value.code == "E-CLK-STATE-INVALID"
    assert caught.value.exit_code == 4
    if folder is not None:
        assert caught.value.iteration == folder.name
    return caught.value


def hand_written(folder, lines):
    """A journal of exactly these lines: an object is written as JSON, a string as it is."""
    folder.mkdir(exist_ok=True)
    text = "".join((x if isinstance(x, str) else json.dumps(x)) + "\n" for x in lines)
    (folder / "journal.jsonl").write_bytes(text.encode("utf-8"))


def plain(**extra):
    """One complete ``created`` line, as it stands in a file, with ``extra`` overriding any key."""
    return full(ev("created", clickup_id="task0001")) | extra


GOOD = [
    intent(TASK),
    ev("created", clickup_id="task0002", url="https://app.clickup.com/t/task0002"),
]


# ---------------------------------------------------------------- append
class Spy:
    """Stands in for the ``os`` name of the module under test and records its writes and syncs, in order."""

    def __init__(self, log):
        self.log = log

    def __getattr__(self, name):
        return getattr(os, name)

    def write(self, fd, data):
        self.log.append(("write", data))
        return os.write(fd, data)

    def fsync(self, fd):
        self.log.append(("fsync", None))
        return os.fsync(fd)


def test_append_is_one_whole_line_in_one_write_synced_before_it_returns(
    it, monkeypatch
):
    log = []
    monkeypatch.setattr(journal, "os", Spy(log))
    journal.append(it, ev("created", clickup_id="task0001"))
    # a new file: the line is written and synced, then the folder entry is synced
    assert [name for name, _ in log] == ["write", "fsync", "fsync"]
    del log[:]
    written = journal.append(it, intent(TASK))
    assert [name for name, _ in log] == [
        "write",
        "fsync",
    ]  # one write call, then the sync
    line = log[0][1]
    assert line.endswith(b"\n") and line.count(b"\n") == 1
    assert raw(it).endswith(line) and len(raw(it).splitlines()) == 2
    on_disk = json.loads(line)
    assert on_disk == written
    assert list(on_disk)[:5] == ["v", "ev", "run", "action", "item_key"]
    assert on_disk["v"] == 1 and on_disk["at"] == "2027-01-04T09:30:14Z"
    assert (it / "journal.jsonl").stat().st_mode & 0o777 == 0o600
    assert not (
        it / "mapping.json"
    ).exists()  # append writes the journal and nothing else


def test_append_keeps_a_given_time_and_adds_one_line_each_call(it):
    journal.append(it, ev("created", clickup_id="task0001", at="2027-02-01T00:00:00Z"))
    journal.append(it, ev("verified"))
    lines = raw(it).splitlines()
    assert len(lines) == 2 and json.loads(lines[0])["at"] == "2027-02-01T00:00:00Z"
    assert [e["ev"] for e in journal.events(it)] == ["created", "verified"]


def test_append_makes_the_iteration_folder_but_not_the_state_root(tmp_path):
    root = make_root(tmp_path)
    journal.append(root / "newkey", ev("created", clickup_id="task0001"))
    assert (root / "newkey" / "journal.jsonl").is_file()
    refused(journal.append, tmp_path / "missing-root" / "key", ev("created"))


BAD_EVENTS = [
    ("not a dict", ["ev"]),
    ("no ev", {"run": RUN, "action": "1:p-01", "item_key": TASK}),
    ("unknown ev word", ev("created") | {"ev": "sent"}),
    ("the torn word is the journal's own", ev("created") | {"ev": "torn"}),
    ("no run", {"ev": "created", "action": "1:p-01", "item_key": TASK}),
    ("empty action", ev("created") | {"action": ""}),
    ("item key not a list", ev("created") | {"item_key": "task"}),
    ("empty item key", ev("created") | {"item_key": []}),
    ("item key part not text", ev("created") | {"item_key": ["task", None]}),
    ("another version", ev("created") | {"v": 2}),
    ("duplicate without its other task", ev("duplicate")),
    ("intent without an op", ev("intent")),
    ("intent with an unknown op", ev("intent", op="delete-all")),
    ("create intent without a recovery line", ev("intent", op="create")),
    (
        "create intent with a bad recovery line",
        ev("intent", op="create", recovery_line="Sync reference: []"),
    ),
]


@pytest.mark.parametrize("why,event", BAD_EVENTS, ids=[w for w, _ in BAD_EVENTS])
def test_a_bad_event_is_refused_before_anything_is_written(it, why, event):
    with pytest.raises(ValueError):
        journal.append(it, event)
    assert not (it / "journal.jsonl").exists()


def test_a_non_create_intent_needs_no_recovery_line(it):
    journal.append(it, ev("intent", op="comment", text="Sync record: x close task0001"))
    assert journal.events(it)[0]["op"] == "comment"


# ---------------------------------------------------------------- the torn last line
def test_a_torn_last_line_is_skipped_and_the_file_is_not_changed(it):
    path = write_journal(it, GOOD, tail=FRAGMENT)
    before = path.read_bytes()
    assert [e["ev"] for e in journal.events(it)] == ["intent", "created"]
    assert path.read_bytes() == before


def test_a_last_line_that_parses_but_has_no_newline_is_still_torn(it):
    whole = json.dumps(full(ev("verified")))
    write_journal(it, GOOD, tail=whole.encode())
    assert [e["ev"] for e in journal.events(it)] == ["intent", "created"]


def test_the_next_append_writes_a_newline_and_a_torn_event_and_the_fragment_stays(it):
    path = write_journal(it, GOOD, tail=FRAGMENT)
    before = path.read_bytes()
    good_length = len(before) - len(FRAGMENT)
    journal.append(it, ev("verified"))
    after = path.read_bytes()
    assert after.startswith(before + b"\n")  # nothing deleted, nothing rewritten
    assert FRAGMENT in after
    lines = after.split(b"\n")
    note = json.loads(lines[-3])
    assert note["ev"] == "torn"
    assert (note["offset"], note["length"]) == (good_length, len(FRAGMENT))
    assert after[note["offset"] : note["offset"] + note["length"]] == FRAGMENT
    assert after.endswith(b"\n")
    # the reader skips exactly that line; the torn event is bookkeeping and is not returned
    assert [e["ev"] for e in journal.events(it)] == ["intent", "created", "verified"]
    journal.append(it, ev("already-correct"))
    assert (
        raw(it).count(b'"ev": "torn"') == 1
    )  # no second note without a second fragment


def test_a_fragment_that_is_the_whole_file_has_offset_zero(it):
    (it / "journal.jsonl").write_bytes(FRAGMENT)
    assert journal.events(it) == []
    journal.append(it, intent(TASK))
    note = json.loads(raw(it).split(b"\n")[1])
    assert (note["offset"], note["length"]) == (0, len(FRAGMENT))
    assert [e["ev"] for e in journal.events(it)] == ["intent"]


def test_a_complete_line_that_a_torn_event_records_stays_skipped_after_its_newline(it):
    whole = json.dumps(full(ev("verified"))).encode()
    write_journal(it, GOOD, tail=whole)
    journal.append(it, ev("already-correct"))
    assert [e["ev"] for e in journal.events(it)] == [
        "intent",
        "created",
        "already-correct",
    ]


def test_a_torn_fragment_never_reaches_the_mapping(it):
    write_journal(it, GOOD, tail=FRAGMENT)
    journal.append(it, ev("verified"))
    mapping = journal.rebuild(it)
    assert [i["state"] for i in mapping["items"]] == ["verified"]


# ---------------------------------------------------------------- what makes a journal unusable
BROKEN = {
    "a line that does not parse": [plain(), "{not json", plain()],
    "a line of JSON that is not an object": [plain(), "[1, 2]"],
    "a blank line": [plain(), "", plain()],
    "a line with a bad version": [plain(v=2)],
    "a line with an unknown event word": [plain(ev="sent")],
    "a line without its item key": [
        {k: v for k, v in plain().items() if k != "item_key"}
    ],
    "a line without its time": [{k: v for k, v in plain().items() if k != "at"}],
    "a torn record that names another place": [
        plain(),
        "{not json",
        {
            "v": 1,
            "ev": "torn",
            "run": RUN,
            "at": "2027-01-04T09:30:12Z",
            "offset": 3,
            "length": 9,
        },
    ],
    "two intents of one action and attempt that differ": [
        full(intent(TASK, "1:p-03", name="One name")),
        full(intent(TASK, "1:p-03", name="Another name")),
    ],
    "two created events of one action that name two ids": [
        plain(action="1:p-03"),
        plain(action="1:p-03", clickup_id="task0002"),
    ],
    "an item that names two ClickUp ids": [
        plain(),
        plain(action="1:p-04", clickup_id="task0002"),
    ],
    "a verified after nothing": [plain(ev="verified", clickup_id=None)],
    "a verified for an item that another item caused": [
        plain(),
        plain(ev="verified", item_key=SECOND),
    ],
}


@pytest.mark.parametrize("why", sorted(BROKEN))
def test_an_unusable_journal_raises_state_invalid_for_its_iteration_only(it, root, why):
    other = iteration_dir(root, EARLIER)
    write_journal(other, GOOD)
    hand_written(it, BROKEN[why])
    refused(journal.events, it, folder=it)
    assert [e["ev"] for e in journal.events(other)] == ["intent", "created"]


def test_the_codes_this_module_names_are_in_the_data_file():
    assert set(journal.CODES) <= set(CODES)
    invalid, ambiguous = CODES["E-CLK-STATE-INVALID"], CODES["E-CLK-AMBIGUOUS"]
    assert (invalid["kind"], invalid["exit"]) == ("stop", 4)
    assert (ambiguous["kind"], ambiguous["exit"]) == ("wait", 5)


@pytest.mark.parametrize("cause", ["intent", "created", "adopted", "imported"])
def test_a_verified_after_any_one_cause_is_fine(it, cause):
    first = intent(TASK) if cause == "intent" else ev(cause, clickup_id="task0001")
    journal.append(it, first)
    journal.append(it, ev("verified"))
    assert [e["ev"] for e in journal.events(it)] == [cause, "verified"]


def test_two_ids_for_one_item_are_fine_after_released_or_after_a_duplicate(it):
    hand_written(
        it,
        [plain(), full(ev("released")), plain(action="1:p-04", clickup_id="task0002")],
    )
    assert len(journal.events(it)) == 3
    hand_written(
        it,
        [
            plain(),
            full(ev("duplicate", action="ruling:1", duplicate_id="task0001")),
            plain(action="ruling:1", ev="adopted", clickup_id="task0002"),
        ],
    )
    assert len(journal.events(it)) == 3


def test_two_intents_of_one_action_may_differ_when_their_attempts_differ(it):
    hand_written(
        it,
        [
            full(intent(TASK, "1:p-03", attempt=1, name="One name")),
            full(intent(TASK, "1:p-03", attempt=2, name="Another name")),
        ],
    )
    assert len(journal.events(it)) == 2


def test_an_import_of_many_items_shares_one_action_without_disagreeing(it):
    imports = [
        full(ev("imported", key, IMPORT, clickup_id=f"task000{n}"))
        for n, key in enumerate([FEATURE, TASK, SECOND], 1)
    ]
    hand_written(it, imports)
    assert len(journal.events(it)) == 3


def test_an_absent_journal_is_an_empty_one(it):
    assert journal.events(it) == []


# ---------------------------------------------------------------- the mapping
INDEX = {
    "v": 1,
    "ev": "new",
    "iteration_id": "iter-a",
    "title": "Iteration 4",
    "start": "2027-01-04",
    "end": "2027-01-15",
    "key": KEY,
    "handoff": None,
    "at": "2027-01-04T09:30:12Z",
    "run": None,
}
URL1 = "https://app.clickup.com/t/task0001"
URL2 = "https://app.clickup.com/t/task0002"


def lifecycle():
    """A feature item and a task item created and verified, then the task closed."""
    seen = {"live_name_sha256": HEX, "live_desc_sha256": HEX, "status": "to do"}
    return [
        intent(FEATURE, "1:p-01", kind="feature", due_ms=1798000000000),
        ev(
            "created",
            FEATURE,
            "1:p-01",
            clickup_id="task0001",
            url=URL1,
            found_by="response",
        ),
        ev("verified", FEATURE, "1:p-01", assignee_ids=[], **seen),
        intent(
            TASK,
            "1:p-03",
            kind="task",
            parent_key=FEATURE,
            person_id="william",
            issues=["Owner/Repo#939", "Owner/Repo#940"],
            due_ms=1798000000000,
            assignee_ids=[9000001],
        ),
        ev(
            "created",
            TASK,
            "1:p-03",
            clickup_id="task0002",
            url=URL2,
            found_by="response",
        ),
        ev("verified", TASK, "1:p-03", assignee_ids=[9000001], **seen),
        ev("intent", TASK, "2:r-01", op="close", name="x"),
        ev("verified", TASK, "2:r-01", assignee_ids=[9000001], reason="done", **seen),
    ]


def expected_item(key, **over):
    base = {
        "item_key": key,
        "kind": key[0],
        "parent_key": None,
        "state": None,
        "clickup_id": None,
        "url": None,
        "name": None,
        "parent_clickup_id": None,
        "person_id": None,
        "assignee_ids": [],
        "issues": [],
        "due_ms": None,
        "sent_sha256": None,
        "live_name_sha256": None,
        "live_desc_sha256": None,
        "recovery_line": None,
        "duplicates": [],
        "last_action": None,
        "run": RUN,
        "closed": None,
    }
    return base | over


def test_rebuild_from_the_journal_is_byte_equal_to_a_mapping_kept_up_after_each_append(
    root, it
):
    (root / "iterations.jsonl").write_text(json.dumps(INDEX) + "\n", encoding="utf-8")
    kept = []
    for event in lifecycle():
        journal.append(it, event)
        journal.rebuild(it)  # the mapping a step keeps current as it goes
        kept.append((it / "mapping.json").read_bytes())
    assert len(set(kept)) > 1
    (it / "mapping.json").unlink()
    again = journal.rebuild(it)
    assert (it / "mapping.json").read_bytes() == kept[-1]
    assert journal.rebuild(it) == again
    assert (it / "mapping.json").read_bytes() == kept[-1]
    assert sorted(p.name for p in it.iterdir()) == [
        "journal.jsonl",
        "mapping.json",
    ]  # no temporary file


def test_the_mapping_holds_what_the_journal_says(root, it):
    (root / "iterations.jsonl").write_text(json.dumps(INDEX) + "\n", encoding="utf-8")
    for event in lifecycle():
        journal.append(it, event)
    mapping = journal.rebuild(it)
    assert mapping["schema"] == journal.SCHEMA == "iteration-clickup-map/1"
    assert mapping["iteration"] == {
        "key": KEY,
        "id": "iter-a",
        "title": "Iteration 4",
        "start": "2027-01-04",
        "end": "2027-01-15",
    }
    assert mapping["list"] == {"id": "list0001", "workspace_id": None}
    assert (mapping["origin"], mapping["imported_from"]) == ("skill", None)
    feature, task = mapping["items"]
    assert feature == expected_item(
        FEATURE,
        state="verified",
        clickup_id="task0001",
        url=URL1,
        name="Name of coordinators",
        recovery_line=line_for(FEATURE),
        sent_sha256=HEX,
        due_ms=1798000000000,
        live_name_sha256=HEX,
        live_desc_sha256=HEX,
        last_action="1:p-01",
    )
    assert task == expected_item(
        TASK,
        state="closed",
        clickup_id="task0002",
        url=URL2,
        name="Name of coordinators-william",
        parent_key=FEATURE,
        parent_clickup_id="task0001",
        person_id="william",
        assignee_ids=[9000001],
        issues=["Owner/Repo#939", "Owner/Repo#940"],
        due_ms=1798000000000,
        recovery_line=line_for(TASK),
        sent_sha256=HEX,
        live_name_sha256=HEX,
        live_desc_sha256=HEX,
        last_action="2:r-01",
        closed={"at": "2027-01-04T09:30:20Z", "reason": "done", "run": RUN},
    )
    assert mapping["issue_index"] == {}  # a closed item holds no story


def run_of(it, events):
    for event in events:
        journal.append(it, event)
    return journal.rebuild(it)["items"]


def created(key=TASK):
    return ev("created", key, clickup_id="task0001")


def probe_create():
    return ev(
        "intent", PROBE, "probe:create", op="create", recovery_line=line_for(PROBE)
    )


STATES = {
    "intent": ([intent(TASK)], "intent"),
    "created": ([intent(TASK), created()], "created"),
    "verified": ([intent(TASK), created(), ev("verified")], "verified"),
    "closed": (
        [
            intent(TASK),
            created(),
            ev("verified"),
            ev("intent", op="close"),
            ev("verified"),
        ],
        "closed",
    ),
    "a verified after a comment intent stays verified": (
        [
            intent(TASK),
            created(),
            ev("verified"),
            ev("intent", op="comment"),
            ev("verified"),
        ],
        "verified",
    ),
    "unknown": ([intent(TASK), ev("unknown", reason="timeout")], "unknown"),
    "missing": (
        [intent(TASK), created(), ev("missing", answer="not_found")],
        "missing",
    ),
    "inaccessible": (
        [intent(TASK), created(), ev("inaccessible", answer="auth")],
        "inaccessible",
    ),
    "released": (
        [
            intent(TASK),
            ev("unknown", reason="timeout"),
            ev("released", quoted="recreate"),
        ],
        "intent",
    ),
    "adopted": ([ev("adopted", clickup_id="task0001", quoted="adopt")], "created"),
    "imported": ([ev("imported", clickup_id="task0001")], "verified"),
    "already-correct": (
        [intent(TASK), created(), ev("already-correct", read="to do")],
        "verified",
    ),
    "drift leaves the state": (
        [
            intent(TASK),
            created(),
            ev("verified"),
            ev("drift", seen="a", read="b", reason="hand-edited"),
        ],
        "verified",
    ),
    "failed leaves the state": (
        [intent(TASK), ev("failed", reason="not-sent")],
        "intent",
    ),
    "deleted-probe": (
        [
            probe_create(),
            ev("created", PROBE, "probe:create", clickup_id="task0001"),
            ev("deleted-probe", PROBE, "probe:delete", clickup_id="task0001"),
        ],
        "deleted-probe",
    ),
}


@pytest.mark.parametrize("why", sorted(STATES))
def test_the_state_of_an_item_is_its_last_event_by_the_table(it, why):
    events, wanted = STATES[why]
    (item,) = run_of(it, events)
    assert item["state"] == wanted
    assert wanted in VOCAB["item_states"]


def test_a_failed_row_that_was_never_attempted_makes_no_item(it):
    assert run_of(it, [ev("failed", TASK, "1:p-03", reason="requires 1:p-01")]) == []


def test_events_with_a_duplicate_id_are_about_the_other_task_and_never_change_the_state(
    it,
):
    other = {"duplicate_id": "task0002"}
    (item,) = run_of(
        it,
        [
            intent(TASK),
            created(),
            ev("verified"),
            ev("duplicate", action="ruling:1", quoted="adopt x", **other),
            ev("intent", action="3:r-01", op="close", **other),
            ev("verified", action="3:r-01", **other),
        ],
    )
    assert item["state"] == "verified" and item["clickup_id"] == "task0001"
    (dup,) = item["duplicates"]
    assert dup["clickup_id"] == "task0002"
    assert (dup["ruling"], dup["quoted"]) == ("ruling:1", "adopt x")
    assert dup["closed_at"] is not None


def test_an_imported_iteration_says_where_it_came_from(it):
    parent = ev(
        "imported",
        FEATURE,
        IMPORT,
        clickup_id="task0001",
        kind="legacy-parent",
        name="Old parent",
        receipt_path="/tmp/receipt-a.json",
        receipt_sha256=HEX,
        issues=["Owner/Repo#7"],
        list="list0001",
    )
    child = ev(
        "imported",
        ["legacy", "task0002"],
        IMPORT,
        clickup_id="task0002",
        kind="legacy-task",
        parent_clickup_id="task0001",
        receipt_sha256=HEX,
    )
    items = run_of(it, [parent, child])
    mapping = json.loads((it / "mapping.json").read_text(encoding="utf-8"))
    assert (mapping["origin"], mapping["imported_from"]) == (
        "imported",
        {"path": "/tmp/receipt-a.json", "sha256": HEX},
    )
    assert [
        (i["kind"], i["state"], i["recovery_line"], i["sent_sha256"]) for i in items
    ] == [
        ("legacy-parent", "verified", None, None),
        ("legacy-task", "verified", None, None),
    ]
    assert mapping["issue_index"] == {
        "Owner/Repo#7": {"item_key": FEATURE, "earlier": []}
    }


def test_rebuild_refuses_what_it_must_not_replace(it, root):
    journal.append(it, intent(TASK))
    old = '{"schema": "iteration-clickup-map/2", "items": []}'
    (it / "mapping.json").write_text(old, encoding="utf-8")
    refused(journal.rebuild, it, folder=it)
    assert (it / "mapping.json").read_text(encoding="utf-8") == old  # left as it was
    (it / "mapping.json").write_text("[1]", encoding="utf-8")
    refused(journal.rebuild, it, folder=it)
    (it / "mapping.json").write_text("not json", encoding="utf-8")
    refused(
        journal.rebuild, it, folder=it
    )  # a damaged view is refused, never silently replaced
    (it / "mapping.json").unlink()
    assert journal.rebuild(it)["items"][0]["state"] == "intent"
    empty = iteration_dir(root, "teamone-iteration-9")
    refused(journal.rebuild, empty, folder=empty)  # no journal, no mapping made
    assert not (empty / "mapping.json").exists()
    with pytest.raises(ValueError):
        journal.rebuild(root / "_probe")  # the probe's journal has no mapping


def test_a_journal_that_cannot_be_read_stops_the_rebuild_and_leaves_the_mapping(it):
    journal.append(it, intent(TASK))
    journal.rebuild(it)
    before = (it / "mapping.json").read_bytes()
    with (it / "journal.jsonl").open("ab") as fh:
        fh.write(b"{not json\n")
    refused(journal.rebuild, it, folder=it)
    assert (it / "mapping.json").read_bytes() == before


# ---------------------------------------------------------------- the recovery line and the marker
def test_the_recovery_line_is_a_json_array_after_its_words():
    line = journal.recovery_line("teamone", KEY, "task", "coordinators", "william")
    assert (
        line
        == 'Sync reference: ["teamone", "teamone-iteration-4", "task", "coordinators", "william"]'
    )
    feature = journal.recovery_line("teamone", KEY, "feature", "coordinators", None)
    assert feature.endswith(', "coordinators", null]')


ROUND_TRIPS = [
    ("teamone", KEY, "task", "coordinators", "william"),
    ("teamone", KEY, "feature", "coordinators", None),
    ("teamone", "_probe", "probe", "icu-probe-run-a", None),
    ("team é", KEY, "feature", 'a "quoted" id', None),
]


@pytest.mark.parametrize("args", ROUND_TRIPS)
def test_the_recovery_line_round_trips_including_a_features_null_person(args):
    line = journal.recovery_line(*args)
    assert line.isascii()
    assert journal.parse_recovery_line(line) == list(args)
    text = "Why it matters.\n\n" + line + "\nTime logged on this task stays here."
    assert journal.parse_recovery_line(text) == list(args)


NOT_A_LINE = [
    "",
    None,
    42,
    "no line here",
    "Sync reference: not json",
    'Sync reference: ["a", "b", "task", "c"]',
    'Sync reference: ["a", "b", "task", "c", "d", "e"]',
    'Sync reference: ["a", "b", "task", "c", null]',
    'Sync reference: ["a", "b", "feature", "c", "d"]',
    'Sync reference: ["a", "b", "epic", "c", null]',
    'Sync reference: ["a", "b", "feature", 7, null]',
    'Sync reference: ["", "b", "feature", "c", null]',
    'Sync reference: {"a": 1}',
    'text before Sync reference: ["a", "b", "feature", "c", null]',
    'sync reference: ["a", "b", "feature", "c", null]',
]


@pytest.mark.parametrize("text", NOT_A_LINE)
def test_text_without_a_valid_line_gives_none(text):
    assert journal.parse_recovery_line(text) is None


def test_the_first_valid_line_wins_and_a_bad_one_before_it_is_passed_over():
    one = journal.recovery_line("teamone", KEY, "feature", "one", None)
    two = journal.recovery_line("teamone", KEY, "feature", "two", None)
    text = "Sync reference: oops\n  " + one + "  \n" + two
    assert journal.parse_recovery_line(text) == ["teamone", KEY, "feature", "one", None]


BAD_LINE_PARTS = [
    ("", KEY, "feature", "x", None),
    ("teamone", "", "feature", "x", None),
    ("teamone", KEY, "feature", "", None),
    ("teamone", KEY, "epic", "x", None),
    ("teamone", KEY, "feature", "x", "william"),
    ("teamone", KEY, "task", "x", None),
    ("teamone", KEY, "probe", "x", "william"),
    ("teamone", KEY, "task", "x", ""),
    ("teamone", KEY, "legacy-task", "x", None),
    ("two\nlines", KEY, "feature", "x", None),
    (None, KEY, "feature", "x", None),
]


@pytest.mark.parametrize("args", BAD_LINE_PARTS)
def test_a_recovery_line_is_refused_for_a_bad_part(args):
    with pytest.raises(ValueError):
        journal.recovery_line(*args)


def test_the_marker_is_the_sync_record_line():
    assert (
        journal.marker(KEY, "close", "task0001")
        == "Sync record: teamone-iteration-4 close task0001"
    )
    assert journal.marker(KEY, "comment", "task0001").endswith(" comment task0001")


@pytest.mark.parametrize(
    "args",
    [
        (KEY, "delete", "task0001"),
        ("", "close", "task0001"),
        (KEY, "close", ""),
        ("a b", "close", "task0001"),
        (KEY, "close", "task 1"),
        (KEY, "close", None),
    ],
)
def test_a_marker_is_refused_for_a_bad_part(args):
    with pytest.raises(ValueError):
        journal.marker(*args)


# ---------------------------------------------------------------- the probe's scratch task
RUN_A = "icu-probe-run-a"


def probe_events(run=RUN_A, ids=("task0001",)):
    key = ["probe", run]
    out = [
        ev(
            "intent",
            key,
            "probe:create",
            op="create",
            list="list0002",
            recovery_line=line_for(key),
        )
    ]
    out += [
        ev(
            "created",
            key,
            "probe:create",
            clickup_id=i,
            url=f"https://app.clickup.com/t/{i}",
        )
        for i in ids
    ]
    return out


def test_probe_task_reads_the_one_scratch_task_of_a_run(root):
    folder = root / "_probe"
    write_journal(folder, probe_events())
    found = journal.probe_task(folder / "journal.jsonl", RUN_A)
    assert found == {
        "clickup_id": "task0001",
        "list": "list0002",
        "url": URL1,
        "state": "created",
    }
    assert (
        journal.probe_task(folder, RUN_A) == found
    )  # the folder works as well as the file


def test_probe_task_says_where_the_cleanup_stands(root):
    folder = root / "_probe"
    gone = ev("deleted-probe", ["probe", RUN_A], "probe:delete", clickup_id="task0001")
    write_journal(folder, probe_events() + [gone])
    assert journal.probe_task(folder, RUN_A)["state"] == "deleted-probe"


def test_probe_task_is_none_for_no_journal_no_create_or_more_than_one(root):
    folder = root / "_probe"
    assert journal.probe_task(folder / "journal.jsonl", RUN_A) is None  # no journal
    write_journal(folder, probe_events()[:1])
    assert journal.probe_task(folder, RUN_A) is None  # an intent and no create
    key = ["probe", RUN_A]
    twice = probe_events() + [
        ev("released", key, "probe:create-2", quoted="again"),
        ev("created", key, "probe:create-2", clickup_id="task0002"),
    ]
    write_journal(folder, twice)
    assert journal.probe_task(folder, RUN_A) is None  # two scratch tasks
    write_journal(folder, probe_events(run="icu-probe-run-b"))
    assert (
        journal.probe_task(folder, RUN_A) is None
    )  # another run's task is not this run's
    assert journal.probe_task(folder, "icu-probe-run-b")["clickup_id"] == "task0001"


def test_probe_task_refuses_an_unusable_probe_journal(root):
    folder = root / "_probe"
    hand_written(folder, ["{not json", plain()])
    refused(journal.probe_task, folder, RUN_A, folder=folder)


# ---------------------------------------------------------------- what the module may import
def imported_names(tree):
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            assert node.level == 0
            if node.module == "lib":
                names |= {f"lib.{a.name}" for a in node.names}
            else:
                names.add(node.module)
    return names


def test_the_module_imports_only_the_standard_library_and_lib_state_and_calls_no_client():
    path = SCRIPTS / "lib" / "journal.py"
    text = path.read_text(encoding="utf-8")
    tree = ast.parse(text)
    names = imported_names(tree)
    assert "lib.state" in names
    for name in names:
        assert name == "lib.state" or name.split(".")[0] in sys.stdlib_module_names, (
            name
        )
    network = {"urllib", "http", "socket", "ssl", "subprocess", "ftplib", "smtplib"}
    assert not {n.split(".")[0] for n in names} & network
    for func in ast.walk(tree):
        if isinstance(func, (ast.FunctionDef, ast.AsyncFunctionDef)):
            # every import sits at the top of the module, none inside a function
            assert not [
                n for n in ast.walk(func) if isinstance(n, (ast.Import, ast.ImportFrom))
            ]
            params = [a.arg for a in func.args.args + func.args.kwonlyargs]
            assert not [
                p for p in params if "client" in p.lower() or "api" in p.lower()
            ], func.name
    assert "clickup_api" not in text
    assert "CLICKUP" + "_API_TOKEN" not in text
```
## FILE tests/skills/iteration_clickup/test_reconcile_read_side.py
```
"""The read side of the reconcile and the unmapped-match search of ``lib/journal.py`` (design section 7).

Every test works in ``tmp_path`` and passes a listing it built itself: nothing here reads ClickUp, sends a request or
resends a create. ``read_back`` is a plain callable the test owns. The journal, the mapping and the recovery line are in
``test_mapping_journal.py``.
"""

import hashlib
import inspect
import json
import re

import pytest

from .journal_kit import (
    EARLIER,
    FEATURE,
    KEY,
    PROBE,
    RUN,
    SECOND,
    TASK,
    TEAM,
    ReadBack,
    ev,
    install_clock,
    intent,
    iteration_dir,
    journal,
    line_for,
    make_root,
    state,
    task,
    write_journal,
)

FACTS = {"run": RUN}
NAME = "Name of coordinators-william"
SECOND_NAME = "Name of coordinators-clay"
EARLY = "1797990000000"
LATE = "1798000000000"
EARLY_ISO = "2026-12-23T01:40:00Z"
LATE_ISO = "2026-12-23T04:26:40Z"
HEADER = "\t".join(state.RULINGS_HEADER)


@pytest.fixture
def root(tmp_path):
    return make_root(tmp_path)


@pytest.fixture
def it(root):
    return iteration_dir(root)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)


def words(folder):
    return [e["ev"] for e in journal.events(folder)]


def raw(folder):
    return (folder / "journal.jsonl").read_bytes()


def mine(task_id="task0002", created=LATE, **extra):
    """A task as the listing shows it for the open create of ``TASK``: its name, its parent and its recovery line."""
    return task(
        task_id, NAME, parent="task0001", line=line_for(TASK), created=created, **extra
    )


def open_create(
    folder, key=TASK, action="1:p-03", unknown=False, iteration=KEY, **extra
):
    journal.append(folder, intent(key, action, iteration=iteration, **extra))
    if unknown:
        journal.append(folder, ev("unknown", key, action, reason="timeout"))


def ruling(n, value, key=TASK, kind="adopt"):
    """A row as ``state.read_rulings`` returns it (only the keys the reconcile reads)."""
    return {
        "n": n,
        "kind": kind,
        "key": json.dumps(key),
        "value": value,
        "quoted": f"{kind} {json.dumps(key)} {value}",
        "channel": "chat",
        "relayed_by": "",
        "by": "clay",
    }


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def mapping_of(folder):
    return json.loads((folder / "mapping.json").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- exactly one task carries the line
def test_one_match_is_adopted_and_read_back_with_zero_further_events(it):
    open_create(it)
    found = mine()
    stranger = task("task0003", "Another task", line=line_for(SECOND))
    back = ReadBack([found])
    result = journal.reconcile(it, [found, stranger], [], FACTS, back)
    assert result == [
        {
            "iteration": KEY,
            "item_key": TASK,
            "outcome": "adopted",
            "clickup_id": "task0002",
            "found_by": "recovery-line",
            "verified": True,
            "duplicates": [],
        }
    ]
    assert words(it) == ["intent", "created", "verified"]
    _, made, checked = journal.events(it)
    assert (made["clickup_id"], made["url"], made["found_by"]) == (
        "task0002",
        found["url"],
        "recovery-line",
    )
    assert (made["action"], made["run"], made["item_key"]) == ("1:p-03", RUN, TASK)
    assert checked["live_name_sha256"] == sha(NAME)
    assert checked["live_desc_sha256"] == sha(found["markdown_description"])
    assert (checked["status"], checked["assignee_ids"]) == ("to do", [9000001])
    assert back.calls == ["task0002"]
    item = mapping_of(it)["items"][0]
    assert (item["state"], item["clickup_id"]) == ("verified", "task0002")
    # a second run finds nothing open: no event, no read
    before = raw(it)
    assert journal.reconcile(it, [found, stranger], [], FACTS, back) == []
    assert raw(it) == before and back.calls == ["task0002"]


def test_an_item_the_run_marked_unknown_is_adopted_the_same_way(it):
    open_create(it, unknown=True)
    result = journal.reconcile(it, [mine()], [], FACTS, ReadBack([mine()]))
    assert [r["outcome"] for r in result] == ["adopted"]
    assert words(it) == ["intent", "unknown", "created", "verified"]


def test_a_task_that_does_not_read_back_is_adopted_but_not_verified(it):
    open_create(it)
    result = journal.reconcile(it, [mine()], [], FACTS, ReadBack())
    assert (result[0]["outcome"], result[0]["verified"]) == ("adopted", False)
    assert words(it) == ["intent", "created"]
    assert mapping_of(it)["items"][0]["state"] == "created"
    before = raw(it)
    assert (
        journal.reconcile(it, [mine()], [], FACTS, ReadBack()) == []
    )  # settled: the apply side verifies it later
    assert raw(it) == before


# ---------------------------------------------------------------- two or more carry it
def two_matches():
    return [mine("task0002", LATE), mine("task0003", EARLY)]


def test_two_matches_are_the_wait_finding_and_append_nothing(it):
    open_create(it)
    before = raw(it)
    back = ReadBack(two_matches())
    (result,) = journal.reconcile(it, two_matches(), [], FACTS, back)
    assert result["outcome"] == "ambiguous" and result["code"] == "E-CLK-AMBIGUOUS"
    assert result[
        "tasks"
    ] == [  # oldest first, each with its id, link and creation time
        {
            "clickup_id": "task0003",
            "url": "https://app.clickup.com/t/task0003",
            "name": NAME,
            "created": EARLY_ISO,
        },
        {
            "clickup_id": "task0002",
            "url": "https://app.clickup.com/t/task0002",
            "name": NAME,
            "created": LATE_ISO,
        },
    ]
    assert result["ruling"] == 'adopt ["task", "coordinators", "william"] <task id>'
    assert raw(it) == before and back.calls == []
    assert not (it / "mapping.json").exists()


def test_a_wait_leaves_the_item_open_so_the_next_run_asks_again(it):
    open_create(it)
    first = journal.reconcile(it, two_matches(), [], FACTS, ReadBack())
    again = journal.reconcile(it, two_matches(), [], FACTS, ReadBack())
    assert first == again and words(it) == ["intent"]


def test_an_adopt_ruling_keeps_one_task_and_journals_the_others_duplicate(it):
    open_create(it)
    back = ReadBack(two_matches())
    row = ruling(2, "task0003")
    (result,) = journal.reconcile(it, two_matches(), [row], FACTS, back)
    assert (result["outcome"], result["clickup_id"], result["found_by"]) == (
        "adopted",
        "task0003",
        "adopt",
    )
    assert (result["verified"], result["duplicates"]) == (True, ["task0002"])
    assert words(it) == ["intent", "adopted", "duplicate", "verified"]
    _, adopted, dup, checked = journal.events(it)
    assert (adopted["clickup_id"], adopted["action"], adopted["quoted"]) == (
        "task0003",
        "ruling:2",
        row["quoted"],
    )
    assert (dup["duplicate_id"], dup["action"], dup["quoted"]) == (
        "task0002",
        "ruling:2",
        row["quoted"],
    )
    assert checked["action"] == "ruling:2"
    item = mapping_of(it)["items"][0]
    assert (item["state"], item["clickup_id"]) == ("verified", "task0003")
    assert [
        (d["clickup_id"], d["ruling"], d["closed_at"]) for d in item["duplicates"]
    ] == [("task0002", "ruling:2", None)]
    # the duplicate now counts as mapped, so it is no unmapped match
    found = journal.unmapped_matches(two_matches(), it.parent, [], [], TEAM)
    assert found == []
    before = raw(it)
    assert (
        journal.reconcile(it, two_matches(), [row], FACTS, back) == []
        and raw(it) == before
    )


def test_an_adopt_ruling_for_a_task_that_is_not_in_the_listing_changes_nothing(it):
    open_create(it)
    before = raw(it)
    (result,) = journal.reconcile(
        it, two_matches(), [ruling(2, "task0009")], FACTS, ReadBack()
    )
    assert (result["outcome"], result["clickup_id"]) == (
        "ruling-task-not-found",
        "task0009",
    )
    assert raw(it) == before


def test_the_latest_adopt_ruling_for_the_item_wins_and_other_items_rulings_are_ignored(
    it,
):
    open_create(it)
    rows = [
        ruling(1, "task0002"),
        ruling(2, "task0005", key=SECOND),
        ruling(3, "task0003"),
        ruling(4, "task0002", kind="handled"),
    ]
    (result,) = journal.reconcile(
        it, two_matches(), rows, FACTS, ReadBack(two_matches())
    )
    assert result["clickup_id"] == "task0003"


def test_an_adopt_ruling_may_name_a_task_with_the_exact_name_and_no_line(it):
    open_create(it)
    named = task("task0004", NAME, parent="task0001")  # no recovery line
    (result,) = journal.reconcile(
        it, [named], [ruling(1, "task0004")], FACTS, ReadBack([named])
    )
    assert (result["outcome"], result["found_by"], result["duplicates"]) == (
        "adopted",
        "adopt",
        [],
    )
    assert words(it) == ["intent", "adopted", "verified"]


# ---------------------------------------------------------------- none carries it
def test_no_match_keeps_the_item_unknown_and_lists_the_candidates(it):
    open_create(it)
    journal.append(
        it, ev("created", SECOND, "1:p-04", clickup_id="task0005")
    )  # a mapping holds this id
    listing = [
        task(
            "task0004", NAME, parent="task0001"
        ),  # the exact name and parent, no line: a candidate
        task("task0006", NAME, parent="task0007"),  # another parent
        task("task0008", "Other name", parent="task0001"),  # another name
        task("task0005", NAME, parent="task0001"),  # exact, but a mapping holds its id
        task("task0010", NAME + " twin", parent="task0001", line=line_for(SECOND)),
    ]
    back = ReadBack(listing)
    (result,) = journal.reconcile(it, listing, [], FACTS, back)
    assert (result["outcome"], result["item_key"]) == ("unknown", TASK)
    assert [c["clickup_id"] for c in result["candidates"]] == ["task0004"]
    assert re.fullmatch(r"2027-01-04T09:30:\d\dZ", result["search"]["at"])
    assert {k: v for k, v in result["search"].items() if k != "at"} == {
        "scope": ["list0001"],
        "matches": 0,
        "candidates": 1,
    }
    assert words(it) == [
        "intent",
        "created",
        "unknown",
    ]  # one unknown event, and nothing adopted
    assert back.calls == []
    assert [i["state"] for i in mapping_of(it)["items"]] == ["unknown", "created"]
    # the next run lists it again and writes nothing more
    before = raw(it)
    (again,) = journal.reconcile(it, listing, [], FACTS, back)
    assert (again["outcome"], [c["clickup_id"] for c in again["candidates"]]) == (
        "unknown",
        ["task0004"],
    )
    assert raw(it) == before


def test_a_task_with_the_exact_name_and_no_recovery_line_is_never_adopted(it):
    open_create(it)
    listing = [task("task0004", NAME, parent="task0001")]
    (result,) = journal.reconcile(it, listing, [], FACTS, ReadBack(listing))
    assert result["outcome"] == "unknown"
    assert "created" not in words(it) and "adopted" not in words(it)


def test_the_search_record_names_the_scope_the_caller_gives(it):
    open_create(it)
    (result,) = journal.reconcile(
        it, [], [], {"run": RUN, "scope": ["list0001", "list0002"]}, ReadBack()
    )
    assert result["search"]["scope"] == ["list0001", "list0002"]
    assert result["candidates"] == []


def test_a_feature_item_has_no_parent_so_a_candidate_has_none_either(it):
    open_create(it, FEATURE, "1:p-01")
    listing = [
        task("task0004", "Name of coordinators"),
        task("task0006", "Name of coordinators", parent="task0007"),
    ]
    (result,) = journal.reconcile(it, listing, [], FACTS, ReadBack())
    assert [c["clickup_id"] for c in result["candidates"]] == ["task0004"]


# ---------------------------------------------------------------- every iteration under the state root
def test_a_task_of_an_earlier_iterations_open_create_is_settled_in_its_own_journal(
    root, it
):
    earlier = iteration_dir(root, EARLIER)
    open_create(earlier, TASK, "7:p-03", iteration=EARLIER)
    open_create(it, SECOND, "1:p-04")
    theirs = task("task0020", NAME, parent="task0001", line=line_for(TASK, EARLIER))
    back = ReadBack([theirs])
    results = journal.reconcile(it, [theirs], [], FACTS, back)
    by_iteration = {r["iteration"]: r for r in results}
    assert (
        by_iteration[EARLIER]["outcome"] == "adopted"
        and by_iteration[KEY]["outcome"] == "unknown"
    )
    assert words(earlier) == ["intent", "created", "verified"]
    assert (
        journal.events(earlier)[1]["action"] == "7:p-03"
        and journal.events(earlier)[1]["run"] == RUN
    )
    assert words(it) == [
        "intent",
        "unknown",
    ]  # this iteration's journal holds nothing of the other
    assert mapping_of(earlier)["items"][0]["clickup_id"] == "task0020"
    assert back.calls == ["task0020"]


def test_another_iterations_adopt_ruling_comes_from_its_own_rulings_file(root, it):
    earlier = iteration_dir(root, EARLIER)
    open_create(earlier, TASK, "7:p-03", iteration=EARLIER)
    listing = [
        task("task0020", NAME, parent="task0001", line=line_for(TASK, EARLIER)),
        task(
            "task0021",
            NAME,
            parent="task0001",
            line=line_for(TASK, EARLIER),
            created=EARLY,
        ),
    ]
    key = json.dumps(TASK)
    row = "\t".join(
        [
            "2027-01-04T10:00:00Z",
            RUN,
            "adopt",
            key,
            "task0021",
            "adopt it",
            "chat",
            "",
            "clay",
        ]
    )
    (earlier / "rulings.tsv").write_text(HEADER + "\n" + row + "\n", encoding="utf-8")
    wrong = [
        ruling(1, "task0020")
    ]  # this run's rulings never apply to the earlier iteration
    (result,) = journal.reconcile(it, listing, wrong, FACTS, ReadBack(listing))
    assert (result["iteration"], result["clickup_id"], result["duplicates"]) == (
        EARLIER,
        "task0021",
        ["task0020"],
    )
    assert words(earlier) == ["intent", "adopted", "duplicate", "verified"]
    assert journal.events(earlier)[1]["action"] == "ruling:1"


NOT_OPEN = {
    "a create that never left the process": [
        intent(TASK),
        ev("failed", reason="not-sent"),
    ],
    "a create the rate limit refused": [
        intent(TASK),
        ev("failed", reason="rate_limited"),
    ],
    "a create ClickUp refused": [intent(TASK), ev("failed", reason="http_400")],
    "a recreate that was ruled but not yet sent": [
        intent(TASK),
        ev("unknown", reason="timeout"),
        ev("released", quoted="recreate"),
    ],
    "a created item": [intent(TASK), ev("created", clickup_id="task0002")],
    "a verified item": [
        intent(TASK),
        ev("created", clickup_id="task0002"),
        ev("verified"),
    ],
    "an unknown that came after the task was created": [
        intent(TASK),
        ev("created", clickup_id="task0002"),
        ev("unknown", reason="timeout"),
    ],
    "a close that has no answer": [
        intent(TASK),
        ev("created", clickup_id="task0002"),
        ev("verified"),
        ev("intent", op="close"),
    ],
    "a comment that has no answer": [
        ev("imported", clickup_id="task0002"),
        ev("intent", op="comment"),
    ],
    "a task item imported without a create": [ev("imported", clickup_id="task0002")],
    "an item whose first event is unknown": [ev("unknown", reason="timeout")],
}


@pytest.mark.parametrize("why", sorted(NOT_OPEN))
def test_only_an_open_create_is_reconciled(it, why):
    write_journal(it, NOT_OPEN[why])
    before = raw(it)
    assert journal.reconcile(it, [mine()], [], FACTS, ReadBack([mine()])) == []
    assert raw(it) == before and not (it / "mapping.json").exists()


def test_a_journal_that_cannot_be_read_stops_the_reconcile_before_anything_is_written(
    root, it
):
    open_create(it)
    broken = iteration_dir(root, EARLIER)
    (broken / "journal.jsonl").write_bytes(b"{not json\n")
    before = raw(it)
    with pytest.raises(state.StateError) as caught:
        journal.reconcile(it, [mine()], [], FACTS, ReadBack([mine()]))
    assert (caught.value.code, caught.value.iteration) == (
        "E-CLK-STATE-INVALID",
        EARLIER,
    )
    assert raw(it) == before


def test_a_create_intent_with_no_readable_recovery_line_is_refused(it):
    bad = {**intent(TASK), "recovery_line": "nothing here"}
    write_journal(it, [bad])
    with pytest.raises(state.StateError) as caught:
        journal.reconcile(it, [mine()], [], FACTS, ReadBack())
    assert caught.value.code == "E-CLK-STATE-INVALID" and caught.value.iteration == KEY


def test_the_reconcile_never_resends_and_its_only_read_is_the_callable_it_is_given(it):
    assert list(inspect.signature(journal.reconcile).parameters) == [
        "iter_dir",
        "listing",
        "rulings",
        "facts",
        "read_back",
    ]
    open_create(it)
    reads = []
    journal.reconcile(it, [mine()], [], FACTS, lambda task_id: reads.append(task_id))
    assert reads == [
        "task0002"
    ]  # one read for the one adoption, nothing else asked of anyone
    assert words(it) == [
        "intent",
        "created",
    ]  # a read that gives nothing leaves the item created, not verified


# ---------------------------------------------------------------- the pre-create search
def populated(root):
    """KEY has a verified task item; EARLIER has a mapping file only; the probe journal holds one scratch task."""
    folder = iteration_dir(root)
    for event in (intent(TASK), ev("created", clickup_id="task0002"), ev("verified")):
        journal.append(folder, event)
    earlier = iteration_dir(root, EARLIER)
    (earlier / "mapping.json").write_text(
        json.dumps(
            {
                "schema": journal.SCHEMA,
                "items": [
                    {
                        "clickup_id": "task0005",
                        "duplicates": [{"clickup_id": "task0006"}],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    probe = root / "_probe"
    write_journal(
        probe,
        [
            ev(
                "intent",
                PROBE,
                "probe:create",
                op="create",
                recovery_line=line_for(PROBE),
            ),
            ev("created", PROBE, "probe:create", clickup_id="task0900"),
        ],
    )
    return folder


def test_a_task_no_record_names_is_an_unmapped_match_and_every_named_id_is_not(root):
    populated(root)
    here = line_for(TASK)
    listing = [
        task("task0002", NAME, parent="task0001", line=here),  # in the journal
        task(
            "task0005", "Whatever", line=line_for(FEATURE, EARLIER)
        ),  # in a mapping file
        task(
            "task0006", "Whatever", line=line_for(FEATURE, EARLIER)
        ),  # a duplicate in a mapping file
        task(
            "task0007", "Whatever", line=line_for(FEATURE, EARLIER)
        ),  # named by an imported receipt
        task(
            "task0900", "Scratch", line=line_for(PROBE)
        ),  # the probe's scratch task, moved into the list
        task(
            "task0010", "Stray", line=line_for(SECOND, "teamone-iteration-5")
        ),  # this team's line, no record
        task(
            "task0011", "Stray", line=line_for(SECOND).replace(TEAM, "othersquad")
        ),  # another team's line
        task("task0012", "Unrelated"),
    ]
    found = journal.unmapped_matches(listing, root, ["task0007"], [], TEAM)
    assert [(m["clickup_id"], m["found_by"], m["item_key"]) for m in found] == [
        ("task0010", "recovery-line", SECOND)
    ]
    assert (
        found[0]["url"] == "https://app.clickup.com/t/task0010"
        and found[0]["created"] == LATE_ISO
    )


def test_a_probe_scratch_task_is_a_match_only_when_the_probe_journal_does_not_name_it(
    root,
):
    populated(root)
    scratch = task("task0900", "Scratch", line=line_for(PROBE))
    assert journal.unmapped_matches([scratch], root, [], [], TEAM) == []
    (root / "_probe" / "journal.jsonl").unlink()
    assert [
        m["clickup_id"] for m in journal.unmapped_matches([scratch], root, [], [], TEAM)
    ] == ["task0900"]


def test_a_task_with_the_planned_name_under_the_planned_parent_is_a_match_without_a_line(
    root,
):
    populated(root)
    desired = [
        {"item_key": TASK, "name": NAME, "parent_clickup_id": "task0001"},
        {
            "item_key": FEATURE,
            "name": "Name of coordinators",
            "parent_clickup_id": None,
        },
    ]
    listing = [
        task("task0030", NAME, parent="task0001"),
        task("task0031", NAME, parent="task0099"),  # another parent
        task(
            "task0032", "Name of coordinators", parent="task0098"
        ),  # no parent condition for this row
        task("task0033", "Another name", parent="task0001"),
        task("task0002", NAME, parent="task0001"),  # the mapped one
    ]
    found = journal.unmapped_matches(listing, root, [], desired, TEAM)
    assert [(m["clickup_id"], m["found_by"], m["item_key"]) for m in found] == [
        ("task0030", "name", TASK),
        ("task0032", "name", FEATURE),
    ]


def test_an_empty_state_root_proves_nothing_so_every_live_item_is_a_match(root):
    live = [
        task("task0040", NAME, parent="task0001", line=line_for(TASK)),
        task("task0041", NAME, parent="task0001"),
    ]
    desired = [{"item_key": TASK, "name": NAME, "parent_clickup_id": "task0001"}]
    found = journal.unmapped_matches(live, root, [], desired, TEAM)
    assert [(m["clickup_id"], m["found_by"]) for m in found] == [
        ("task0040", "recovery-line"),
        ("task0041", "name"),
    ]
    # the paired passing case: the mapping present, nothing unmapped
    folder = iteration_dir(root)
    journal.append(folder, intent(TASK))
    journal.append(folder, ev("created", TASK, clickup_id="task0040"))
    journal.append(folder, ev("created", SECOND, "1:p-04", clickup_id="task0041"))
    assert journal.unmapped_matches(live, root, [], desired, TEAM) == []


def test_a_state_root_that_cannot_be_read_is_refused_not_taken_as_empty(root):
    folder = iteration_dir(root)
    (folder / "journal.jsonl").write_bytes(b"{not json\n")
    with pytest.raises(state.StateError) as caught:
        journal.unmapped_matches([mine()], root, [], [], TEAM)
    assert (caught.value.code, caught.value.iteration) == ("E-CLK-STATE-INVALID", KEY)
    (folder / "journal.jsonl").unlink()
    (folder / "mapping.json").write_text('{"schema": "other/9"}', encoding="utf-8")
    with pytest.raises(state.StateError):
        journal.unmapped_matches([mine()], root, [], [], TEAM)
    with pytest.raises(state.StateError):
        journal.unmapped_matches([mine()], root / "absent", [], [], TEAM)


def test_the_search_takes_no_client(root):
    names = list(inspect.signature(journal.unmapped_matches).parameters)
    assert names == ["listing", "state_root", "imports", "desired", "team_slug"]
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py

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
