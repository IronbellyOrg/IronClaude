"""The planning run as this skill reads it: the intake test, the plan hash and the plan projection (design sections 6, 12.6 and 14).

Standard library only. The planning run folder is read, never written, and only through the files that
``READ_CONTRACT`` names (a test opens the module under a recording ``open`` and compares). The planning skill's own
modules are never imported: the few rules this module needs from it are documented copies, pinned by the test that
replays a real planning run (``test_inputs_contract.py``):

* the plan hash (``plan_hash``) copies the planning skill's ``state.plan_hash`` and its table of which config keys
  feed which wave (``CONFIG_FIRST_WAVE``), because the planning run's ``state.json`` does not record the current
  plan hash;
* the wave check reads what the planning run really records (design 12.6 asks for more: a flag per wave saying that
  its end check held on the current input hashes, which the planning skill does not write).

Every refusal is an ``InputError`` whose ``code`` is one of ``data/error-codes.json``: ``E-CLK-PLAN-NOT-READY`` (the
``detail`` is the name of the first failed condition of the intake test) or ``E-CLK-PLAN-SHAPE`` (the ``detail`` says
which file or key has a shape the contract does not know).
"""

import hashlib
import json
import re
from pathlib import Path

from lib import texts

SKILL_BASE = Path(__file__).resolve().parents[2]
with open(SKILL_BASE / "data" / "error-codes.json", encoding="utf-8") as _fh:
    _CODES = {c["code"]: c for c in json.load(_fh)["codes"]}

PLAN_NOT_READY = "E-CLK-PLAN-NOT-READY"
PLAN_SHAPE = "E-CLK-PLAN-SHAPE"
STATE_INVALID = "E-CLK-STATE-INVALID"
PREVIOUS_MISSING = "E-CLK-PREVIOUS-MISSING"

# The names of the failed conditions, in the order the intake test checks them (design 6, "The intake test").
COND_RUN = "planning run folder"
COND_WAVES = "waves 0 to 12 ended"
COND_APPROVED = "plan approved"
COND_ITERATION = "iteration agrees"

SCHEMA = "iteration-plan-read/1"
MAP_SCHEMAS = ("iteration-plan-map/1",)
RECORD_FIRST_LINES = ("Status: incomplete", "Status: complete")
UNBUILT_LINE = "wave {n} not built in this version"
WAVES = range(
    13
)  # waves 0 to 12; wave 13 is the wave that calls this skill and is never checked

# Every file this module may open in a planning run folder (a pattern relative to the run folder; ``*`` also crosses
# folders), with the keys of each and whether the planning skill's first increment (I-1) really writes the key.
# ``False`` is UNVERIFIED against a real run: the design's contract names the key, the built planning skill does not
# write it. The first block of ``plan/map.json`` and ``state.json`` are the shapes I-1 really has (a replay of I-1
# in ``test_inputs_contract.py`` checks them); the keys flagged ``False`` are not read by this module.
READ_CONTRACT = {
    "schema": SCHEMA,
    "files": {
        "state.json": {
            "waves.<n>.status": True,  # "ok" once the wave's last verb ended ok (waves 0 to 7 and 10 in a real run)
            "qa.plan": True,  # wave 9 has no waves.9 record in I-1: a plan review round was prepared
            "waves.<n>.ended": False,  # design 12.6: ends_<n>() held on the current input hashes
            "plan_hash": False,  # design 12.6: the current plan hash (recomputed here instead)
        },
        "record.md": {
            "first line": True,  # Status: incomplete or Status: complete
            "wave <n> not built in this version": True,  # waves 8, 11 and 12 in I-1
        },
        "facts.json": {
            "iteration.id": True,
            "iteration.title": True,
            "iteration.start": True,
            "iteration.end": True,  # always written by I-1; may be missing (E-CLK-NO-DUE-DATE is the intake verb's)
        },
        "approvals.tsv": {"plan_hash": True, "line": True},
        "config.lock.json": {
            "people[].id": True,
            "people[].name": True,
            "people[].role": True,
            "features[].id": True,
            "features[].name": True,
            "time_zone": True,
            "clickup_skill": True,  # only when the team file sets it
        },
        "keys.tsv": {"key": True, "repo": True, "number": True},
        "plan/map.json": {
            "schema": True,
            "features[].id": True,
            "features[].stories": True,
            "tasks[].id": True,
            "tasks[].feature": True,
            "tasks[].person": True,
            "tasks[].themes[].stories": True,
            "stories.<key>.title": True,
            "stories.<key>.task": True,
            "iteration": True,  # I-1: the iteration's title only
            "iteration id": False,
            "iteration start": False,
            "iteration end": False,
        },
        "handoff/features/*.md": {"the feature's text for the S3 worker": False},
        # read only to compute the plan hash
        "rulings.tsv": {"whole file": True},
        "apply-plan.tsv": {"whole file": True},
        "cards/*": {"whole file": True},
        "plan/*": {"whole file": True},
        "handoff/*": {"text between BUILT-START and BUILT-END": True},
    },
}

# PLANSKILL data/vocabulary.json `config_first_wave`: the first wave each config key feeds. A copy; the test compares.
CONFIG_FIRST_WAVE = {
    "*": 1,
    "areas": 2,
    "capability_tags": 2,
    "features": 3,
    "tasks": 7,
    "people": 5,
    "people[].launch": 8,
    "light_profile": 6,
    "minimum_stories": 7,
    "repositories": 1,
    "repositories[].watched": 8,
    "handoff": 8,
    "writes": 10,
    "release": 10,
    "writer": 10,
    "time_zone": 10,
    "publish_skill": 12,
    "publish_monitor": 12,
    "clickup_skill": 13,
}
PLAN_CONFIG_WAVE = (
    10  # the plan hash covers the config keys that feed waves up to the approval
)
PLAN_FILES = ("config.lock.json", "rulings.tsv", "keys.tsv", "apply-plan.tsv")

RE_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
RE_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}")
RE_NUMBER = re.compile(r"[0-9]{1,10}")
RE_APPROVAL = re.compile(r"approved ap-\S+-plan-([0-9a-f]{12})(?:\s|$)")
RE_REF = re.compile(r"(" + RE_REPO.pattern + r")#([0-9]{1,10})")
RE_STORY_FILE = re.compile(r"(?:([A-Za-z0-9][A-Za-z0-9.-]*)-)?([0-9]{1,10})\.md")
RE_FILE_REPO = re.compile(r"Repository `(" + RE_REPO.pattern + r")`")
RECEIPT_TYPES = (
    "story",
    "subtask",
)  # a feature or legacy parent, and a task or legacy task


class InputError(Exception):
    """A refusal: a closed code and what failed (a condition name, or the file and key whose shape is unknown)."""

    def __init__(self, code, detail):
        if code not in _CODES:
            raise ValueError(f"unknown error code {code!r}")
        self.code = code
        self.detail = detail
        self.message = detail
        self.exit_code = _CODES[code]["exit"]
        super().__init__(f"{code}: {detail}")


def unwritten_keys():
    """Every ``file: key`` of the contract that the planning skill's first increment does not write (UNVERIFIED)."""
    return sorted(
        f"{name}: {key}"
        for name, keys in READ_CONTRACT["files"].items()
        for key, written in keys.items()
        if not written
    )


def _shape(where, what):
    return InputError(PLAN_SHAPE, f"{where}: {what}")


# ---------------------------------------------------------------- reading (the only place a file is opened)
def _run(plan_run):
    run = Path(plan_run)
    if not run.is_dir():
        raise InputError(PLAN_NOT_READY, COND_RUN)
    return run


def _bytes(run, rel):
    """The file's bytes, or None when it does not exist."""
    try:
        with open(run / rel, "rb") as fh:
            return fh.read()
    except FileNotFoundError:
        return None
    except OSError:
        raise _shape(rel, "cannot be read") from None


def _text(raw):
    """What ``Path.read_text`` gives the planning skill: UTF-8 with bad bytes replaced and line ends made ``\\n``."""
    return (
        raw.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")
    )


def _json(run, rel):
    """The parsed JSON object of a file, or None when the file does not exist."""
    raw = _bytes(run, rel)
    if raw is None:
        return None
    try:
        data = json.loads(raw.decode("utf-8"))
    except ValueError:
        raise _shape(rel, "is not JSON") from None
    if not isinstance(data, dict):
        raise _shape(rel, "is not a JSON object")
    return data


def _need_json(run, rel):
    data = _json(run, rel)
    if data is None:
        raise _shape(rel, "is missing")
    return data


def _table(run, rel, columns):
    """The rows of a TSV (a list of dicts), or None when the file does not exist. Every column of ``columns`` must exist."""
    raw = _bytes(run, rel)
    if raw is None:
        return None
    lines = _text(raw).split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    header = lines[0].split("\t") if lines else []
    missing = [c for c in columns if c not in header]
    if missing:
        raise _shape(rel, f"has no column {missing[0]}")
    rows = []
    for line in lines[1:]:
        cells = line.split("\t")
        if len(cells) != len(header):
            raise _shape(rel, "has a row with the wrong number of columns")
        rows.append(dict(zip(header, cells)))
    return rows


def _field(obj, key, kind, where):
    """``obj[key]`` of the wanted type, or a shape refusal that names the file and the key."""
    if not isinstance(obj, dict) or key not in obj:
        raise _shape(where, f"has no {key}")
    value = obj[key]
    if not isinstance(value, kind) or isinstance(value, bool):
        raise _shape(where, f"{key} has the wrong type")
    return value


# ---------------------------------------------------------------- the plan hash (a copy of the planning skill's)
def _config_leaves(obj, path="", rule_path=""):
    """(full path, rule path, value) for every leaf; a list item is ``[i]`` in the full path and ``[]`` in the rule path."""
    if isinstance(obj, dict) and obj:
        for key in sorted(obj):
            yield from _config_leaves(
                obj[key],
                f"{path}.{key}" if path else key,
                f"{rule_path}.{key}" if rule_path else key,
            )
    elif isinstance(obj, list) and obj:
        for index, item in enumerate(obj):
            yield from _config_leaves(item, f"{path}[{index}]", f"{rule_path}[]")
    else:
        yield path, rule_path, obj


def _first_wave(rule_path):
    """The longest rule of ``CONFIG_FIRST_WAVE`` that is a path prefix of ``rule_path``."""
    best, best_len = CONFIG_FIRST_WAVE["*"], -1
    for rule, wave in CONFIG_FIRST_WAVE.items():
        if rule == "*":
            continue
        if (
            rule_path == rule
            or rule_path.startswith(rule + ".")
            or rule_path.startswith(rule + "[")
        ) and len(rule) > best_len:
            best, best_len = wave, len(rule)
    return best


def _config_slice(raw):
    """The part of ``config.lock.json`` the plan depends on (a file that is not a JSON object hashes whole)."""
    try:
        obj = json.loads(raw)
    except ValueError:
        return raw
    if not isinstance(obj, dict):
        return raw
    kept = [
        [full, value]
        for full, rule, value in _config_leaves(obj)
        if _first_wave(rule) <= PLAN_CONFIG_WAVE
    ]
    return json.dumps(kept, sort_keys=True).encode()


def _rulings_bytes(raw):
    """``rulings.tsv`` without its ``config-change`` rows; None when only the header is left."""
    lines = _text(raw).split("\n")
    kept = [
        ln for ln in lines if ln.split("\t")[2:3] != ["config-change"] and ln.strip()
    ]
    if len(kept) == 1 and kept[0].startswith("id\t"):
        return None
    return "\n".join(kept).encode()


def _fenced_body(text):
    out, inside = [], False
    for line in text.split("\n"):
        if "BUILT-END" in line:
            inside = False
        if inside:
            out.append(line)
        if "BUILT-START" in line:
            inside = True
    return "\n".join(out)


def _files_under(run, sub):
    base = run / sub
    if not base.is_dir():
        return []
    return sorted(
        f for f in base.rglob("*") if f.is_file() and not f.name.startswith(".tmp-")
    )


def plan_hash(plan_run):
    """The SHA-256 (hex) of the plan: config slice, rulings, keys, cards, plan files, write plan and handoff bodies."""
    run = _run(plan_run)
    pairs = []
    for name in PLAN_FILES:
        raw = _bytes(run, name)
        if raw is None:
            continue
        if name == "config.lock.json":
            pairs.append((name, _config_slice(raw)))
        elif name == "rulings.tsv":
            data = _rulings_bytes(raw)
            if data is not None:
                pairs.append((name, data))
        else:
            pairs.append((name, raw))
    for sub in ("cards", "plan"):
        for f in _files_under(run, sub):
            rel = f.relative_to(run).as_posix()
            pairs.append((rel, _bytes(run, rel)))
    for f in _files_under(run, "handoff"):
        rel = f.relative_to(run).as_posix()
        pairs.append((rel, _fenced_body(_text(_bytes(run, rel))).encode()))
    digest = hashlib.sha256()
    for name, data in sorted(pairs, key=lambda pair: pair[0]):
        digest.update(
            name.encode() + b"\0" + str(len(data)).encode() + b"\0" + data + b"\0"
        )
    return digest.hexdigest()


# ---------------------------------------------------------------- the intake test
def _waves_ended(run):
    """Condition 1 and the record's first line (condition 4: either word passes, anything else is not a record)."""
    raw = _bytes(run, "record.md")
    lines = _text(raw).split("\n") if raw is not None else []
    if raw is not None and lines[0] not in RECORD_FIRST_LINES:
        raise _shape("record.md", "the first line is not a Status line")
    state = _json(run, "state.json")
    if state is None:
        return False
    waves = _field(state, "waves", dict, "state.json")
    for n in WAVES:
        if UNBUILT_LINE.format(n=n) in lines:
            continue
        record = waves.get(str(n))
        if record is None:
            # I-1 records no waves.9 entry: its end check is the plan review ledger, whose round state.json names
            qa = state.get("qa")
            if n == 9 and isinstance(qa, dict) and isinstance(qa.get("plan"), dict):
                continue
            return False
        if _field(record, "status", str, f"state.json waves.{n}") != "ok":
            return False
    return True


def _approved(run):
    """Condition 2: an approval row for the plan hash as it is now, whose line names the same plan code."""
    rows = _table(run, "approvals.tsv", ("plan_hash", "line"))
    if not rows:
        return False
    current = plan_hash(run)
    for row in rows:
        found = RE_APPROVAL.match(row["line"])
        if row["plan_hash"] == current and found and found.group(1) == current[:12]:
            return True
    return False


def _date(value, where):
    if not isinstance(value, str) or not RE_DATE.fullmatch(value):
        raise _shape(where, "is not a yyyy-mm-dd date")
    return value


def _facts_iteration(run):
    """``facts.json``'s iteration (id, title, start, end or None), or None when the file does not exist."""
    facts = _json(run, "facts.json")
    if facts is None:
        return None
    found = _field(facts, "iteration", dict, "facts.json")
    end = found.get("end")
    return {
        "id": _field(found, "id", str, "facts.json iteration"),
        "title": _field(found, "title", str, "facts.json iteration"),
        "start": _field(found, "start", str, "facts.json iteration"),
        "end": None if end is None else _date(end, "facts.json iteration.end"),
    }


def _iteration_agrees(run, iteration_id):
    found = _facts_iteration(run)
    if found is None or not found["title"] or not found["start"]:
        return False
    _date(found["start"], "facts.json iteration.start")
    return iteration_id is None or found["id"] == iteration_id


def intake_test(plan_run, iteration_id=None):
    """The name of the first failed condition of the intake test, or None when the planning run is ready.

    The conditions, in order: waves 0 to 12 ended (a record line ``wave <n> not built in this version`` counts as
    ended; wave 13 is not checked); the plan approval row whose plan hash equals the plan hash now; the iteration:
    ``facts.json`` holds its title and start date and, when ``iteration_id`` is given, its id equals it. The record's
    first line (``Status: incomplete`` or ``Status: complete``) never fails the test, and neither does a missing end
    date: the intake verb's own check handles that.
    """
    run = _run(plan_run)
    if not _waves_ended(run):
        return COND_WAVES
    if not _approved(run):
        return COND_APPROVED
    if not _iteration_agrees(run, iteration_id):
        return COND_ITERATION
    return None


# ---------------------------------------------------------------- the projection
def _people(config):
    people = []
    for entry in _field(config, "people", list, "config.lock.json"):
        people.append(
            {
                "id": _field(entry, "id", str, "config.lock.json people"),
                "name": _field(entry, "name", str, "config.lock.json people"),
                "role": _field(entry, "role", str, "config.lock.json people"),
            }
        )
    return people


def _repos(run):
    """Story key -> (repository, number) from ``keys.tsv``."""
    rows = _table(run, "keys.tsv", ("key", "repo", "number"))
    if rows is None:
        raise _shape("keys.tsv", "is missing")
    found = {}
    for row in rows:
        if not RE_REPO.fullmatch(row["repo"]) or not RE_NUMBER.fullmatch(row["number"]):
            raise _shape("keys.tsv", "a repository or number has an unknown form")
        found[row["key"]] = (row["repo"], row["number"])
    return found


def plan_projection(plan_run, iteration_id):
    """What ``derive`` and ``preview`` read of the plan: features, tasks (one feature and one person each), stories
    (``Owner/Repo#N``, cleaned title, url), people, the iteration's dates and the plan hash.

    A planning run that fails the intake test is ``E-CLK-PLAN-NOT-READY`` naming the condition; a file whose shape the
    contract does not know, a missing key, or one story on two tasks is ``E-CLK-PLAN-SHAPE``. ``end`` is None when
    ``facts.json`` has no end date.
    """
    run = _run(plan_run)
    failed = intake_test(run, iteration_id)
    if failed:
        raise InputError(PLAN_NOT_READY, failed)
    found = _facts_iteration(run)
    config = _need_json(run, "config.lock.json")
    plan = _need_json(run, "plan/map.json")
    if plan.get("schema") not in MAP_SCHEMAS:
        raise _shape("plan/map.json", "the schema word is not one this skill knows")
    people = _people(config)
    person_ids = {p["id"] for p in people}
    names = {}
    for entry in _field(config, "features", list, "config.lock.json"):
        names[_field(entry, "id", str, "config.lock.json features")] = _field(
            entry, "name", str, "config.lock.json features"
        )
    repos = _repos(run)
    story_rows = _field(plan, "stories", dict, "plan/map.json")

    features = []
    for entry in _field(plan, "features", list, "plan/map.json"):
        fid = _field(entry, "id", str, "plan/map.json features")
        if not _field(entry, "stories", list, "plan/map.json features"):
            continue
        if fid not in names:
            raise _shape("config.lock.json", "has no name for a feature of the plan")
        features.append({"id": fid, "name": names[fid]})
    feature_ids = {f["id"] for f in features}

    tasks, stories, task_of, refs = [], [], {}, set()
    for entry in _field(plan, "tasks", list, "plan/map.json"):
        tid = _field(entry, "id", str, "plan/map.json tasks")
        feature = _field(entry, "feature", str, "plan/map.json tasks")
        person = _field(entry, "person", str, "plan/map.json tasks")
        if feature not in feature_ids or person not in person_ids:
            raise _shape("plan/map.json", "a task names an unknown feature or person")
        task_refs = []
        for theme in _field(entry, "themes", list, "plan/map.json tasks"):
            for key in _field(theme, "stories", list, "plan/map.json themes"):
                if key in task_of:
                    raise _shape("plan/map.json", "one story is on two tasks")
                story = story_rows.get(key)
                if story is None or key not in repos:
                    raise _shape("plan/map.json", "a task holds an unknown story")
                if _field(story, "task", str, "plan/map.json stories") != tid:
                    raise _shape("plan/map.json", "a story names another task")
                repo, number = repos[key]
                ref = f"{repo}#{number}"
                if ref in refs:
                    raise _shape("keys.tsv", "two story keys name one issue")
                refs.add(ref)
                task_of[key] = tid
                task_refs.append(ref)
                stories.append(
                    {
                        "ref": ref,
                        "title": texts.clean_title(
                            _field(story, "title", str, "plan/map.json stories")
                        ),
                        "url": f"https://github.com/{repo}/issues/{number}",
                    }
                )
        tasks.append(
            {"id": tid, "feature": feature, "person": person, "stories": task_refs}
        )
    if set(story_rows) != set(task_of):
        raise _shape("plan/map.json", "a story is on no task")

    return {
        "v": 1,
        "iteration_id": found["id"],
        "title": found["title"],
        "start": found["start"],
        "end": found["end"],
        "time_zone": _field(config, "time_zone", str, "config.lock.json"),
        "clickup_skill": config.get("clickup_skill"),
        "plan_hash": plan_hash(run),
        "people": people,
        "features": features,
        "tasks": tasks,
        "stories": stories,
    }


# ---------------------------------------------------------------- a receipt made by hand
def _bad_receipt(path, what):
    return InputError(STATE_INVALID, f"receipt {Path(path).name}: {what}")


def _receipt_issue(value, default_repo, path):
    """One listed issue: a full ``Owner/Repo#N``, or a bare number that takes ``default_repo`` only provisionally."""
    if isinstance(value, bool):
        raise _bad_receipt(path, "an issue has an unknown form")
    if isinstance(value, int) or (isinstance(value, str) and value.isdecimal()):
        number = int(value)
        repo = default_repo
        return {
            "number": number,
            "repo": repo,
            "ref": f"{repo}#{number}" if repo else None,
            "bare": True,
            "repo_source": "default-repo" if repo else None,
        }
    found = RE_REF.fullmatch(value) if isinstance(value, str) else None
    if not found:
        raise _bad_receipt(path, "an issue has an unknown form")
    return {
        "number": int(found.group(2)),
        "repo": found.group(1),
        "ref": value,
        "bare": False,
        "repo_source": "receipt",
    }


def _receipt_entry(raw, default_repo, path):
    if not isinstance(raw, dict):
        raise _bad_receipt(path, "an item is not an object")
    cid, kind = raw.get("clickup_id"), raw.get("type")
    if not isinstance(cid, str) or not cid.strip():
        raise _bad_receipt(path, "an item has no ClickUp id")
    if kind not in RECEIPT_TYPES:
        raise _bad_receipt(path, f"item {cid} has a type this skill does not know")
    parent = raw["parent"] if "parent" in raw else raw.get("parent_clickup_id")
    if parent is not None and (not isinstance(parent, str) or parent == cid):
        raise _bad_receipt(path, f"item {cid} has an unusable parent")
    names = raw.get("assignees", [])
    issues = raw.get("issues", [])
    if not isinstance(names, list) or not all(isinstance(n, str) for n in names):
        raise _bad_receipt(path, f"item {cid} has assignees that are not names")
    if not isinstance(issues, list):
        raise _bad_receipt(path, f"item {cid} has issues that are not a list")
    for key in ("url", "name"):
        if not isinstance(raw.get(key, ""), str):
            raise _bad_receipt(path, f"item {cid} has a {key} that is not text")
    return {
        "clickup_id": cid,
        "url": raw.get("url") or None,
        "name": raw.get("name") or "",
        "type": kind,
        "parent": parent,
        "assignees": names,
        "issues": [_receipt_issue(v, default_repo, path) for v in issues],
        "raw": raw,
    }


def read_receipt(path, default_repo=None):
    """A push receipt made by hand, in either of the two shapes of design 7, as one dict.

    Returns ``path``, ``sha256`` (of the file's bytes), ``list_id``, ``due``, ``status``, ``source`` and ``entries``:
    one dict per item with ``clickup_id``, ``url``, ``name``, ``type`` (``story`` or ``subtask``), ``parent`` (the key
    ``parent`` or ``parent_clickup_id``, whichever the item has), ``assignees`` (names), ``issues`` and ``raw`` (the
    receipt's own item). Each issue has ``number``, ``repo``, ``ref`` (``Owner/Repo#N`` or None), ``bare`` and
    ``repo_source`` (``receipt``, ``default-repo`` or None). A bare number takes ``default_repo`` here only provisionally:
    the import keeps it when the published handoff holds an unprefixed story file of that number, and otherwise the
    story stays unknown. A receipt that cannot be read, or has a shape this skill does not know, is
    ``E-CLK-STATE-INVALID``.
    """
    if default_repo is not None and not (
        isinstance(default_repo, str) and RE_REPO.fullmatch(default_repo)
    ):
        raise ValueError("default_repo is Owner/Name")
    try:
        raw = Path(path).read_bytes()
        data = json.loads(raw.decode("utf-8"))
    except (OSError, ValueError):
        raise _bad_receipt(path, "cannot be read as JSON") from None
    created = data.get("created") if isinstance(data, dict) else None
    if not isinstance(created, list):
        raise _bad_receipt(path, "has no list of created items")
    entries = [_receipt_entry(item, default_repo, path) for item in created]
    ids = [e["clickup_id"] for e in entries]
    if len(set(ids)) != len(ids):
        raise _bad_receipt(path, "names one ClickUp id twice")
    return {
        "path": str(path),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "list_id": data.get("list_id"),
        "due": data.get("due"),
        "status": data.get("status"),
        "source": data.get("source"),
        "entries": entries,
    }


# ---------------------------------------------------------------- the previous published handoff
def _story_files(folder):
    """``(files, warnings)``: each story file name in ``stories/`` as ``(name, prefix or None, number)``."""
    base = Path(folder) / "stories"
    if not base.is_dir():
        return [], ["the published handoff has no stories folder"]
    files, warnings = [], []
    for path in sorted(base.iterdir(), key=lambda p: p.name):
        found = RE_STORY_FILE.fullmatch(path.name) if path.is_file() else None
        if found:
            files.append((path.name, found.group(1), int(found.group(2))))
        elif path.is_file():
            warnings.append(
                f"{path.name} in the stories folder is not a story file name"
            )
    return files, warnings


def _file_repo(folder, name, prefix):
    """The repository a prefixed story file states about itself, when its name part agrees with the file's prefix."""
    try:
        head = (Path(folder) / "stories" / name).read_text(
            encoding="utf-8", errors="replace"
        )[:2000]
    except OSError:
        return None
    found = RE_FILE_REPO.search(head)
    if found and found.group(1).split("/")[1].casefold() == prefix.casefold():
        return found.group(1)
    return None


def _mapping_lookup(mapping):
    """``(item of each ref, [(ref, item)] of each bare number that an import resolved by default_repo)``."""
    by_ref, by_number, items = {}, {}, (mapping or {}).get("items") or []
    keyed = {json.dumps(i.get("item_key")): i for i in items}
    for ref, found in ((mapping or {}).get("issue_index") or {}).items():
        item = keyed.get(json.dumps(found.get("item_key")))
        if item is not None:
            by_ref[ref] = item
    for item in items:
        sources = item.get("repo_sources") or {}
        for ref in item.get("issues") or []:
            by_ref.setdefault(ref, item)
            if sources.get(ref) == "default-repo":
                by_number.setdefault(int(ref.rsplit("#", 1)[1]), []).append((ref, item))
    return by_ref, by_number


def previous_projection(handoff_dir, mapping=None):
    """Every story of a published handoff with its previous owner and its previous ClickUp item (design 5.2 and 8).

    ``handoff_dir`` holds ``stories.json`` (a list of rows) and a ``stories/`` folder of story files. A row's ``file``
    key names its file; a row without one is joined to the unprefixed file of its number in the folder's listing; no file
    name is ever built from a guess. Every story file that no row names is its own story with a warning that
    ``stories.json`` omits it. ``mapping`` is the previous iteration's ``mapping.json`` (or None): a story whose
    ``Owner/Repo#N`` an item holds gets that item's ``item_key``, ``clickup_id`` and ``person_id``, and a bare number
    takes the repository an import gave it through ``default_repo`` (``repo_source`` ``default-repo``), never another
    repository's. A story file with a prefix takes the repository its own first lines state when the name agrees with the
    prefix. A story whose repository is not known has ``ref`` None.

    Returns ``v``, ``handoff``, ``stories`` (each with ``ref``, ``number``, ``repo``, ``repo_source``, ``owner``,
    ``title``, ``story_id``, ``file``, ``in_stories_json``, ``warning``, ``item_key``, ``clickup_id``, ``person_id``),
    ``bare_files`` (the numbers of the unprefixed story files) and ``warnings``.
    """
    folder = Path(handoff_dir)
    if not folder.is_dir():
        raise InputError(
            PREVIOUS_MISSING, f"the handoff folder {folder.name} does not exist"
        )
    try:
        rows = json.loads((folder / "stories.json").read_bytes().decode("utf-8"))
    except FileNotFoundError:
        raise _shape("stories.json", "is missing") from None
    except (OSError, ValueError):
        raise _shape("stories.json", "cannot be read as JSON") from None
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise _shape("stories.json", "is not a list of stories")
    files, warnings = _story_files(folder)
    listed = {name for name, _, _ in files}
    bare_by_number = {n: name for name, prefix, n in files if prefix is None}
    claimed, stories = set(), []
    for row in rows:
        number = next(
            (
                row[k]
                for k in ("num", "issue", "key")
                if type(row.get(k)) is int and row[k] >= 0
            ),
            None,
        )
        repo = row.get("repo")
        if number is None or not (repo is None or RE_REPO.fullmatch(str(repo))):
            raise _shape(
                "stories.json", "a story has no issue number or a bad repository"
            )
        name = row.get("file")
        if name is not None and not isinstance(name, str):
            raise _shape("stories.json", "a story has a file that is not a name")
        if name is None:
            name = bare_by_number.get(number)
            warning = None if name else f"no story file for issue {number}"
        else:
            warning = (
                None
                if name in listed
                else f"{name} is named by stories.json but is not in the stories folder"
            )
        if name in listed:
            claimed.add(name)
        stories.append(
            _story(number, repo, "handoff" if repo else None, row, name, True, warning)
        )
    for name, prefix, number in files:
        if name in claimed:
            continue
        repo = _file_repo(folder, name, prefix) if prefix else None
        note = f"stories.json omits the story file {name}"
        if prefix and repo is None:
            note += ", and the file does not say which repository it belongs to"
        warnings.append(note)
        stories.append(
            _story(number, repo, "story-file" if repo else None, {}, name, False, note)
        )
    by_ref, by_number = _mapping_lookup(mapping)
    for s in stories:
        if s["ref"] is None:
            found = by_number.get(s["number"], [])
            bare_file = bare_by_number.get(s["number"])
            if len(found) == 1 and bare_file is not None and s["file"] == bare_file:
                s["ref"], s["repo"] = found[0][0], found[0][0].rsplit("#", 1)[0]
                s["repo_source"] = "default-repo"
        item = by_ref.get(s["ref"]) if s["ref"] else None
        if item is not None:
            s.update(
                item_key=item.get("item_key"),
                clickup_id=item.get("clickup_id"),
                person_id=item.get("person_id"),
            )
    warnings += [s["warning"] for s in stories if s["warning"] and s["in_stories_json"]]
    return {
        "v": 1,
        "handoff": str(folder),
        "stories": stories,
        "bare_files": sorted(bare_by_number),
        "warnings": warnings,
    }


def _story(number, repo, source, row, name, in_json, warning):
    owner, title = row.get("owner"), row.get("title")
    return {
        "ref": f"{repo}#{number}" if repo else None,
        "number": number,
        "repo": repo,
        "repo_source": source,
        "owner": owner if isinstance(owner, str) else None,
        "title": texts.clean_title(title) if isinstance(title, str) else "",
        "story_id": row.get("story_id"),
        "file": name,
        "in_stories_json": in_json,
        "warning": warning,
        "item_key": None,
        "clickup_id": None,
        "person_id": None,
    }
