dd41f4a674cc0a0823a6d0f61ebf13079ac2657e
Review one task for spec compliance.

Task brief: 
Depends on: Task 2, Task 4

Create `SB/scripts/lib/inputs.py` (first half), `SB/scripts/lib/texts.py` (only `clean_title` for now; task 11 extends the module), `TD/planrun.py` (a helper module, not a test module) and `TD/test_inputs_contract.py` from DESIGN sections 6 ("The intake test"), 12.6 (the read contract paragraph), 14 ("`lib/inputs.py`" row) and 15 (`clean_title`). `clean_title(title)` drops a leading `[FEATURE]`, `[Feature]`, `[BUG]`, `[Bug]`, `[CHORE]`, `[Other]` or `[decision]` tag and an optional colon and cuts a title over 110 characters at the last space before character 108, adding `...`; it is built here so the projection can hold cleaned titles (DESIGN 5.2). Read first, from the built planning skill, the real shapes: `PLANSKILL/scripts/lib/state.py` (`state.json` wave records, `ends_<n>`, `plan_hash`), `PLANSKILL/scripts/lib/intake.py` (`facts.json` keys for iteration id, title, start, end), `PLANSKILL/data/tsv-schemas.json` (the `approvals.tsv` columns), `PLANSKILL/scripts/lib/workmap.py` (`plan/map.json`) and `config.lock.json`. Public in `lib/inputs.py`: `READ_CONTRACT` (the files and keys of `iteration-plan-read/1`, each key flagged `written_by_i1` true or false so the keys I-1 does not write, such as `handoff/features/<feature id>.md` and a top-level `schema` in `plan/map.json`, are visibly UNVERIFIED), `class InputError(code, detail)`, `intake_test(plan_run) -> str | None` (the name of the first failed condition of the design's four: waves 0 to 12 ended on the current input hashes, where a record line `wave <n> not built in this version` counts as ended; the plan approval row whose plan hash equals the plan hash now; the iteration id equals the one in `facts.json` and `facts.json` holds the iteration's title and start date; the record first line `Status: incomplete` or `Status: complete` both pass and wave 13 is not checked; the end date is deliberately not part of this test, so a missing end date reaches the intake verb's own `E-CLK-NO-DUE-DATE` check), `plan_hash(plan_run)`, and `plan_projection(plan_run, iteration_id) -> dict` (features, tasks as one feature and one person, each story as `Owner/Repo#N` with cleaned title and url, people with id, name and role, iteration id, title, start, `end` (None when absent), `time_zone`, `clickup_skill`, plan hash). A file whose shape the contract does not know, a missing key, or one story on two tasks is `E-CLK-PLAN-SHAPE`; a failed condition is `E-CLK-PLAN-NOT-READY` naming it. The module reads only files named in `READ_CONTRACT` and writes nothing. In `TD/planrun.py` write `build_planning_run(dest, ...)` that makes a made-up planning run folder in the contract shape, and `build_iteration4_shaped(dest)` for 5 features, 12 tasks and 129 stories over three made-up people (start from the synthetic shape file `tests/skills/iteration_plan/fixtures/recorded/iteration4-shape.json`, copying it to `TD/fixtures/planning/iteration4-shape.json` and removing any calendar year from its provenance text; add no real name).

Acceptance criteria:
T7.AC1: `TD/test_inputs_contract.py` passes: a run with waves 0 to 12 ended is accepted with the record first line `Status: incomplete` and with `Status: complete`; a `wave <n> not built in this version` line counts as ended; a wave not ended, no approval row, an approval row for another plan hash and another iteration id each give `E-CLK-PLAN-NOT-READY` naming the right condition; a missing key and one story on two tasks give `E-CLK-PLAN-SHAPE`; a run whose `facts.json` has no end date is accepted by `intake_test` and returns `end` None from `plan_projection`.
T7.AC2: `clean_title` has a passing case and a failing negative for each tag, the colon, and the 110-character cut.
T7.AC3: A test with a recording `open` wrapper shows the module opens only the files named in `READ_CONTRACT`, and a before-and-after listing of the planning run folder shows no change.
T7.AC4: `build_iteration4_shaped` yields exactly 5 features, 12 tasks and 129 stories, and `plan_projection` of it returns the same counts.
T7.AC5: `./artifacts/deviations.md` names every `READ_CONTRACT` key that a real I-1 run does not write.
T7.AC6: A check against a real I-1 run folder: read `tests/skills/iteration_plan/test_replay_fixture.py` and `tests/skills/iteration_plan/replay_data.py`; `TD/planrun.py` `build_real_i1_run(dest)` replays I-1 offline in a temporary directory (the replay ends at `brief`, exit 5, with no approval row), then records the plan approval through I-1's own verb `ruling approve` (`PLANSKILL/scripts/iterplan.py`, `_ruling_approve`) with `--message` the exact approval line the `brief` output prints, `--at` an ISO 8601 time, `--by` the approver id of the team file and `--channel chat`, so `approvals.tsv` holds a row for the current plan hash (B8); one test runs `intake_test` and `plan_projection` on that real folder, asserts `intake_test` returns None, and states which waves and keys it holds; task 23 reuses the helper. Only if the folder still fails `intake_test`, `./artifacts/deviations.md` names the exact refusal and the contract keys stay UNVERIFIED against a real run (B8).
T7.AC7: Under E0 `uv run pytest TD/test_inputs_contract.py -q` and pinned ruff pass.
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
Start sha: dd41f4a674cc0a0823a6d0f61ebf13079ac2657e
Diff against the start snapshot: # diff against the start snapshot dd41f4a674cc0a0823a6d0f61ebf13079ac2657e (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
```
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
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
```
"""The text of the items the skill builds (design sections 5.2 and 15). Standard library only, no I/O.

Only ``clean_title`` exists so far: the story titles of the plan projection are cleaned once, here, so that the
projection holds the title the item text will show. The two item templates, ``render``, ``check`` and ``worker_step``
join this module in a later task; nothing else in the skill builds item text.
"""

import re

# The tags the published Iteration 4 push script dropped, in exactly these spellings (a lower-case `[bug]` or an
# upper-case `[DECISION]` is not one of them and stays in the title).
TITLE_TAGS = ("FEATURE", "Feature", "BUG", "Bug", "CHORE", "Other", "decision")
TITLE_LIMIT = 110
TITLE_CUT = 108
_TAG = re.compile(r"^\[(?:" + "|".join(TITLE_TAGS) + r")\]\s*:?\s*")


def clean_title(title):
    """The title without a leading tag and its optional colon, cut when it is over 110 characters.

    A title over ``TITLE_LIMIT`` characters is cut at the last space before character ``TITLE_CUT`` (at character
    108 itself when there is no space) and ends in ``...``.
    """
    text = _TAG.sub("", title.strip(), count=1).strip()
    if len(text) <= TITLE_LIMIT:
        return text
    head = text[:TITLE_CUT]
    space = head.rfind(" ")
    if space > 0:
        head = head[:space]
    return head.rstrip() + "..."
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## FILE tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
```
{"_provenance": "The shape of the published Iteration 4 plan (design section 7.3: 129 stories in 19 themes, 5 features, 3 people) and nothing else: theme names are the shortened published titles, every issue title, body, login and number is generated by planrun.py and invented, so no issue text, person or token of the real run is in it. The three people are invented first names (their ids sort in the order of the three people of the design table); per-theme story counts were chosen so the per-person, per-feature counts are the ones of that table (45, 60 and 24 stories; 12 tasks).",
 "people": [
  {"id": "ceri", "name": "Ceri", "login": "ceri-sample", "role": "approver"},
  {"id": "rhea", "name": "Rhea", "login": "rhea-sample", "role": "member"},
  {"id": "wren", "name": "Wren", "login": "wren-sample", "role": "member"}],
 "features": [
  {"id": "coordinators", "name": "Coordinators and watchers", "meaning": "Coordinator skills and the issue watcher run claimed work end to end.",
   "themes": [
    {"name": "coordinator skill build", "owner": "rhea", "stories": 16},
    {"name": "issue watcher follow-ups and sandbox fixtures", "owner": "ceri", "stories": 18},
    {"name": "coordinator operation: sweep, wake, restart", "owner": "wren", "stories": 3},
    {"name": "claim, approval and hand-off pipeline", "owner": "wren", "stories": 3}]},
  {"id": "worker-safety", "name": "Worker safety and review quality", "meaning": "Workers stay inside their limits and reviews find real defects.",
   "themes": [
    {"name": "worker safety", "owner": "ceri", "stories": 11},
    {"name": "review panel and spec-panel variants", "owner": "ceri", "stories": 10},
    {"name": "reflect and workflow review", "owner": "wren", "stories": 4},
    {"name": "troubleshoot, Jev preflight, confidence check", "owner": "wren", "stories": 3}]},
  {"id": "platform", "name": "Platform, Orca and infrastructure", "meaning": "The workspace platform and the machines under it.",
   "themes": [
    {"name": "workspace platform", "owner": "rhea", "stories": 8},
    {"name": "Orca and the IronOrca repo", "owner": "rhea", "stories": 8},
    {"name": "upstream monitoring and Orca currency", "owner": "ceri", "stories": 9},
    {"name": "Proxmox and the claude-pve wrapper", "owner": "ceri", "stories": 9}]},
  {"id": "tooling", "name": "Developer tooling, release and harness", "meaning": "Local tooling, CI, releases and the evaluation harness.",
   "themes": [
    {"name": "closeout, worktrees, agent roster, local tooling", "owner": "rhea", "stories": 4},
    {"name": "IronFlow repo, CI and harness packaging", "owner": "rhea", "stories": 4},
    {"name": "release process and 6.0.0 leftovers", "owner": "ceri", "stories": 2},
    {"name": "eval framework", "owner": "wren", "stories": 11}]},
  {"id": "knowledge", "name": "Company knowledge and reporting", "meaning": "What people see and the knowledge base behind it.",
   "themes": [
    {"name": "person-facing views", "owner": "rhea", "stories": 3},
    {"name": "Ironeye reporting", "owner": "rhea", "stories": 2},
    {"name": "Ironbrain knowledge base", "owner": "ceri", "stories": 1}]}],
 "related_pair": [5, 6],
 "totals": {"stories": 129, "themes": 19, "features": 5, "tasks": 12, "by_owner": {"rhea": 45, "ceri": 60, "wren": 24}}}
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/journal_kit.py
## FILE tests/skills/iteration_clickup/planrun.py
```
"""Planning run folders for the tests of ``lib/inputs.py`` and the later steps. Not a test module.

``build_planning_run`` writes a made-up planning run in the shape of ``READ_CONTRACT`` (the shape the planning
skill's first increment really writes: a replay of it checks that in ``test_inputs_contract.py``).
``build_iteration4_shaped`` builds one with the shape of the published Iteration 4 plan (5 features, 12 tasks, 129
stories, 3 people) from ``fixtures/planning/iteration4-shape.json``. ``build_real_i1_run`` runs the planning skill
itself, offline, in a child process (``planrun_replay.py``), and returns its run folder.

Every id, name, login and url built here is made up. The folders are written under the caller's ``tmp_path``.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

from .guard import GUARDED
from .loader import FIXTURES, REPO, load_lib

inputs = load_lib("inputs")

SHAPE_FILE = FIXTURES / "planning" / "iteration4-shape.json"
REPLAY = Path(__file__).resolve().parent / "planrun_replay.py"
REPO_NAME = "sample-org/web"
KEY_PREFIX = "WEB"
HASH = "ab" * 32  # a made-up input hash for the wave records
ITERATION = {
    "id": "iter-four",
    "title": "Iteration 4",
    "start": "2027-01-04",
    "end": "2027-01-15",
}
SPEC = {
    "people": [
        {"id": "ana", "name": "Ana", "role": "approver"},
        {"id": "ben", "name": "Ben", "role": "member"},
    ],
    "features": [
        {"id": "alpha", "name": "Alpha work"},
        {"id": "beta", "name": "Beta work"},
    ],
    "tasks": [
        {
            "id": "alpha-ana",
            "feature": "alpha",
            "person": "ana",
            "stories": ["[BUG]: first story", "second story"],
        },
        {
            "id": "alpha-ben",
            "feature": "alpha",
            "person": "ben",
            "stories": ["third story"],
        },
        {
            "id": "beta-ben",
            "feature": "beta",
            "person": "ben",
            "stories": ["[Feature] fourth story", "fifth story"],
        },
    ],
}
KEYS_COLUMNS = (
    "key repo repo_node_id number issue_node_id state title assignees board_item_id iteration"
).split()


class RealRunUnavailable(Exception):
    """The real planning run could not be made offline; the message is the exact reason."""


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _dump(path, obj):
    _write(path, json.dumps(obj, indent=2, sort_keys=True) + "\n")


def write_approval(run):
    """Make ``approvals.tsv`` hold one plan approval row for the plan hash as it is now (the plan was approved)."""
    run = Path(run)
    current = inputs.plan_hash(run)
    line = f"approved ap-{run.name}-plan-{current[:12]}"
    header = "id time approver plan_code plan_hash line channel relayed_by without no_publish accept_findings"
    row = [
        "A1",
        "at-a-time",
        "ana",
        current[:12],
        current,
        line,
        "chat",
        "",
        "",
        "no",
        "",
    ]
    _write(
        run / "approvals.tsv", "\t".join(header.split()) + "\n" + "\t".join(row) + "\n"
    )


def edit_json(run, rel, change, approve=True):
    """Change one JSON file of the run with ``change(data)`` and, by default, approve the plan again as it now is."""
    path = Path(run) / rel
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    _dump(path, data)
    if approve:
        write_approval(run)


def _stories_and_tasks(spec):
    """Number the stories 1, 2, ... across the tasks; return the map's stories and tasks and the keys rows."""
    stories, tasks, rows, number = {}, [], [], 0
    for task in spec["tasks"]:
        keys = []
        for title in task["stories"]:
            number += 1
            key = f"{KEY_PREFIX}-{number}"
            keys.append(key)
            stories[key] = {
                "feature": task["feature"],
                "owner": task["person"],
                "task": task["id"],
                "title": title,
            }
            rows.append(
                [key, REPO_NAME, "R_web", str(number), f"I_{number}", "open", title]
                + [task["person"], f"item-{number}", "Iteration 4"]
            )
        tasks.append(
            {
                "feature": task["feature"],
                "id": task["id"],
                "person": task["person"],
                "stories": len(keys),
                "themes": [{"theme": f"theme of {task['id']}", "stories": keys}],
            }
        )
    return stories, tasks, rows


def build_planning_run(
    dest,
    spec=None,
    iteration=None,
    *,
    first_line="Status: incomplete",
    unbuilt=(8, 11, 12),
    approve=True,
):
    """A made-up planning run in the contract shape, at ``dest``; returns ``dest``.

    ``spec`` holds ``people``, ``features`` and ``tasks`` (each task: id, feature, person, story titles); the stories
    are numbered from 1 in task order. Waves 0 to 7 and 10 get a state record (an ``ok`` status), wave 9 the ``qa.plan``
    entry, the waves in ``unbuilt`` a record line. ``approve`` adds the plan approval row. An ``end`` of None in
    ``iteration`` leaves the end date out of ``facts.json``.
    """
    run = Path(dest)
    spec = spec or SPEC
    iteration = dict(ITERATION if iteration is None else iteration)
    stories, tasks, rows = _stories_and_tasks(spec)
    run.mkdir(parents=True, exist_ok=True)

    lines = [
        first_line,
        "# Iteration plan run record",
        "",
        "## Not built in this version",
    ]
    lines += [f"wave {n} not built in this version" for n in unbuilt]
    _write(run / "record.md", "\n".join(lines) + "\n")
    waves = {
        str(n): {"input_hash": HASH, "output_hash": HASH, "status": "ok", "verbs": {}}
        for n in (0, 1, 2, 3, 4, 5, 6, 7, 10)
        if n not in unbuilt
    }
    plan_review = {"ledger": "qa/plan-ledger.json", "loop_hash": HASH, "round": 1}
    _dump(
        run / "state.json",
        {"run_id": run.name, "waves": waves, "qa": {"plan": plan_review}},
    )
    facts = {k: v for k, v in iteration.items() if v is not None}
    _dump(run / "facts.json", {"iteration": facts})
    _dump(
        run / "config.lock.json",
        {
            "people": [dict(p, status="active") for p in spec["people"]],
            "features": [
                dict(f, meaning="what it means", themes=[]) for f in spec["features"]
            ],
            "time_zone": "UTC",
            "writer": spec["people"][0]["id"],
        },
    )
    _write(
        run / "keys.tsv",
        "\t".join(KEYS_COLUMNS) + "\n" + "".join("\t".join(r) + "\n" for r in rows),
    )
    _write(run / "apply-plan.tsv", "key\twrite\nWEB-1\tboard-add\n")
    _write(run / "cards" / "batch-01.md", "Status: complete\n## WEB-1\nA card.\n")
    by_feature = {f["id"]: [] for f in spec["features"]}
    for key, story in stories.items():
        by_feature[story["feature"]].append(key)
    _dump(
        run / "plan" / "map.json",
        {
            "schema": "iteration-plan-map/1",
            "iteration": iteration["title"],
            "features": [
                {
                    "id": fid,
                    "stories": keys,
                    "tasks": [t["id"] for t in tasks if t["feature"] == fid],
                }
                for fid, keys in by_feature.items()
            ],
            "tasks": tasks,
            "stories": stories,
        },
    )
    if approve:
        write_approval(run)
    return run


def build_iteration4_shaped(dest):
    """A planning run with 5 features, 12 tasks and 129 stories over three made-up people; returns ``dest``."""
    shape = json.loads(SHAPE_FILE.read_text(encoding="utf-8"))
    tasks, order = {}, []
    for feature in shape["features"]:
        for theme in feature["themes"]:
            tid = f"{feature['id']}-{theme['owner']}"
            if tid not in tasks:
                tasks[tid] = {
                    "id": tid,
                    "feature": feature["id"],
                    "person": theme["owner"],
                    "stories": [],
                }
                order.append(tid)
            tasks[tid]["stories"] += [
                f"{theme['name']} story {i}" for i in range(theme["stories"])
            ]
    spec = {
        "people": [{k: p[k] for k in ("id", "name", "role")} for p in shape["people"]],
        "features": [{"id": f["id"], "name": f["name"]} for f in shape["features"]],
        "tasks": [tasks[t] for t in order],
    }
    return build_planning_run(dest, spec)


def build_real_i1_run(dest):
    """Replay the planning skill's first increment offline under ``dest``, record the plan approval with its own verb
    ``ruling approve``, and return the run folder. Raises ``RealRunUnavailable`` (with the exact reason) when the
    replay does not reach the approval brief.

    The replay runs in a child process, so the planning skill's package ``lib`` never meets this skill's in
    ``sys.modules``. See ``planrun_replay.py`` for what it plays and the one thing it changes (the planning clock).
    """
    env = {k: v for k, v in os.environ.items() if k not in GUARDED}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        done = subprocess.run(
            [sys.executable, str(REPLAY), str(dest), str(REPO)],
            cwd=dest,
            env=env,
            capture_output=True,
            text=True,
            timeout=600,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise RealRunUnavailable(f"the planning replay did not start: {exc}") from None
    marker = [ln for ln in done.stdout.splitlines() if ln.startswith("PLANRUN ")]
    if done.returncode != 0 or not marker:
        tail = " | ".join((done.stderr or done.stdout).strip().splitlines()[-3:])
        raise RealRunUnavailable(
            f"the planning replay did not reach the approval brief offline (exit {done.returncode}): {tail}"
        )
    return Path(json.loads(marker[-1][len("PLANRUN ") :])["run"])
```
## FILE tests/skills/iteration_clickup/planrun_replay.py
```
"""Replay the planning skill's first increment offline, in one child process, up to its approval brief and the plan approval.

Not a test module and not imported by one: ``planrun.build_real_i1_run`` starts it with
``python planrun_replay.py <dest> <repo root>``. It runs in its own process because the planning skill's
package ``lib`` has the same name as this skill's, so the two must never share ``sys.modules``.

It plays the same session as ``tests/skills/iteration_plan/test_replay_fixture.py`` (it imports that file's
``Replay`` class and the data of ``replay_data.py``, and edits no planning file) with two differences:
the planning clock is fixed to the date the planning test data was written for (the replay's iteration
starts on a day that has passed, so intake would refuse it against the real clock), and the run stops at the
brief, where the approver's exact line is recorded with the planning skill's own verb ``ruling approve``.

Prints one JSON line: the run folder, the approver's id, the approval line and the clock used.
"""

import io
import json
import sys
import types
from datetime import datetime, timezone
from pathlib import Path

NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
APPROVED_AT = "2026-12-12T06:30:00Z"


class Capture:
    """The part of pytest's ``capsys`` that the planning ``Replay`` uses."""

    def __init__(self):
        self.buf = io.StringIO()
        sys.stdout = self.buf

    def readouterr(self):
        out = self.buf.getvalue()
        self.buf.seek(0)
        self.buf.truncate()
        return types.SimpleNamespace(out=out, err="")


def main(dest: Path, repo: Path) -> dict:
    skill = repo / "src/superclaude/skills/sc-iteration-plan-protocol"
    sys.path[:0] = [str(skill / "scripts"), str(repo)]
    from _pytest.monkeypatch import MonkeyPatch
    from lib import gh, state

    from tests.skills.iteration_plan import replay_data as d
    from tests.skills.iteration_plan.test_replay_fixture import Replay

    mp = MonkeyPatch()
    mp.setattr(state, "utc_now", lambda: NOW)
    mp.setattr(
        gh.SubprocessTransport,
        "run",
        lambda self, args: (_ for _ in ()).throw(AssertionError("real gh reached")),
    )
    cap = Capture()
    rp = Replay(dest, mp, cap)
    assert " intake ok " in rp.intake()
    for verb in ("pull", "carryover", "ongoing"):
        rp.drive(verb)
    rp.drive("prepare", "--root", str(rp.root))
    rp.play_workers(2, d.fill_cards)
    rp.drive("check", "cards")
    rp.drive("prepare", "merge", "--root", str(rp.root))
    rp.play_workers(3, d.fill_buckets)
    rp.drive("check", "buckets")
    rp.drive("pairs", "--root", str(rp.root))
    rp.play_workers(4, d.fill_links)
    rp.drive("check", "links")
    rp.drive("apply", "links", "--dry-run")
    rp.drive("apply", "links")
    verdict, _ = rp.review_round("links", d.fill_review)
    assert verdict["verdict"] == "PASS"
    for verb in ("select", "assign"):
        rp.drive(verb)
    rp.drive("build", "map")
    rp.drive("check", "map")
    verdict, _ = rp.review_round("plan", d.fill_review)
    assert verdict["verdict"] == "PASS"
    _, out = rp.drive("brief", "--root", str(rp.root), code=5)
    line = out.split("answers with exactly `", 1)[1].split("`", 1)[0]
    approver = next(p["id"] for p in d.SHAPE["people"] if p["role"] == "approver")
    rp.drive(
        "ruling",
        "approve",
        "--message",
        line,
        "--at",
        APPROVED_AT,
        "--by",
        approver,
        "--channel",
        "chat",
    )
    sys.stdout = sys.__stdout__
    return {
        "run": str(rp.run.path),
        "approver": approver,
        "line": line,
        "clock": NOW.isoformat(),
        "team": str(rp.team),
    }


if __name__ == "__main__":
    result = main(Path(sys.argv[1]), Path(sys.argv[2]))
    print("PLANRUN " + json.dumps(result))
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## FILE tests/skills/iteration_clickup/test_inputs_contract.py
```
"""The planning-run adapter ``lib/inputs.py`` and ``clean_title`` of ``lib/texts.py`` (design sections 6, 12.6, 14 and 15).

Every planning run here is made up in ``tmp_path`` (``planrun.py``), except one: the planning skill's own first
increment is replayed offline in a child process (also in a temporary folder) and the run folder it leaves is read by
the same module. Nothing reads the real home folder, a real state folder, a planning run of the person or the network.
"""

import builtins
import hashlib
import json
import re
import shutil
import sys
from contextlib import contextmanager
from fnmatch import fnmatchcase
from pathlib import Path

import pytest

from . import planrun
from .idrules import problems
from .loader import REPO, load_lib
from .planrun import RealRunUnavailable, build_planning_run, edit_json

inputs = load_lib("inputs")
texts = load_lib("texts")

PLAN_SKILL = REPO / "src/superclaude/skills/sc-iteration-plan-protocol"


def refusal(code, call, *args, **kwargs):
    with pytest.raises(inputs.InputError) as caught:
        call(*args, **kwargs)
    assert caught.value.code == code
    return caught.value


@contextmanager
def recording_open(monkeypatch):
    """Every path the code under test opens through ``open``, as text."""
    opened, real = [], builtins.open

    def spy(file, *args, **kwargs):
        opened.append(str(file))
        return real(file, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(builtins, "open", spy)
        yield opened


def snapshot(folder):
    """Every folder and file under ``folder`` with the SHA-256 and the modification time of each file."""
    found = {}
    for path in sorted(Path(folder).rglob("*")):
        rel = path.relative_to(folder).as_posix()
        if path.is_file():
            found[rel] = (
                hashlib.sha256(path.read_bytes()).hexdigest(),
                path.stat().st_mtime_ns,
            )
        else:
            found[rel] = "folder"
    return found


@pytest.fixture
def run(tmp_path):
    return build_planning_run(tmp_path / "run")


# ---------------------------------------------------------------- the intake test
@pytest.mark.parametrize("first", ["Status: incomplete", "Status: complete"])
def test_a_run_with_waves_0_to_12_ended_is_accepted_with_either_first_line(
    tmp_path, first
):
    run = build_planning_run(tmp_path / "run", first_line=first)
    assert inputs.intake_test(run) is None
    assert inputs.intake_test(run, "iter-four") is None
    assert inputs.plan_projection(run, "iter-four")["plan_hash"] == inputs.plan_hash(
        run
    )


def test_any_other_first_line_is_a_shape_the_contract_does_not_know(tmp_path):
    run = build_planning_run(tmp_path / "run", first_line="Status: unknown")
    assert refusal("E-CLK-PLAN-SHAPE", inputs.intake_test, run).detail.startswith(
        "record.md"
    )


def test_a_wave_line_not_built_in_this_version_counts_as_ended(tmp_path):
    run = build_planning_run(tmp_path / "run", unbuilt=(4, 8, 11, 12))
    assert "4" not in json.loads((run / "state.json").read_text())["waves"]
    assert inputs.intake_test(run) is None
    # the negative: the same run without the line, and no record of wave 4 either, has not ended wave 4
    record = (run / "record.md").read_text()
    (run / "record.md").write_text(
        record.replace("wave 4 not built in this version\n", "")
    )
    assert inputs.intake_test(run) == inputs.COND_WAVES


def test_a_wave_that_has_not_ended_names_the_waves_condition(run):
    def stop_wave_three(state):
        state["waves"]["3"]["status"] = "wait"

    edit_json(run, "state.json", stop_wave_three)
    assert inputs.intake_test(run) == inputs.COND_WAVES
    error = refusal("E-CLK-PLAN-NOT-READY", inputs.plan_projection, run, "iter-four")
    assert error.detail == inputs.COND_WAVES and error.exit_code == 4


@pytest.mark.parametrize("wave", ["0", "5", "10"])
def test_a_wave_with_no_record_has_not_ended(run, wave):
    edit_json(run, "state.json", lambda state: state["waves"].pop(wave))
    assert inputs.intake_test(run) == inputs.COND_WAVES


def test_wave_9_ends_with_the_plan_review_entry_and_not_without_it(run):
    edit_json(run, "state.json", lambda state: state.pop("qa"))
    assert inputs.intake_test(run) == inputs.COND_WAVES


def test_a_run_with_no_approval_row_is_not_approved(tmp_path):
    run = build_planning_run(tmp_path / "run", approve=False)
    assert inputs.intake_test(run) == inputs.COND_APPROVED
    assert (
        refusal("E-CLK-PLAN-NOT-READY", inputs.plan_projection, run, "iter-four").detail
        == inputs.COND_APPROVED
    )


def test_an_approval_row_for_another_plan_hash_does_not_approve_the_plan_as_it_is_now(
    run,
):
    assert inputs.intake_test(run) is None
    with open(run / "cards" / "batch-01.md", "a", encoding="utf-8") as fh:
        fh.write("a card changed after the approval\n")
    assert inputs.intake_test(run) == inputs.COND_APPROVED
    assert (
        refusal("E-CLK-PLAN-NOT-READY", inputs.plan_projection, run, "iter-four").detail
        == inputs.COND_APPROVED
    )


def test_an_approval_line_for_another_plan_code_does_not_approve(run):
    approvals = run / "approvals.tsv"
    text = approvals.read_text()
    code = inputs.plan_hash(run)[:12]
    approvals.write_text(text.replace(f"-plan-{code}", "-plan-" + "0" * 12))
    assert inputs.intake_test(run) == inputs.COND_APPROVED


def test_the_approval_row_must_name_the_plan_hash_exactly(run):
    approvals = run / "approvals.tsv"
    approvals.write_text(approvals.read_text().replace(inputs.plan_hash(run), "0" * 64))
    assert inputs.intake_test(run) == inputs.COND_APPROVED


def test_another_iteration_id_names_the_iteration_condition(run):
    assert inputs.intake_test(run, "iter-four") is None
    assert inputs.intake_test(run, "iter-five") == inputs.COND_ITERATION
    error = refusal("E-CLK-PLAN-NOT-READY", inputs.plan_projection, run, "iter-five")
    assert error.detail == inputs.COND_ITERATION


@pytest.mark.parametrize("field", ["title", "start"])
def test_facts_with_an_empty_title_or_start_fail_the_iteration_condition(run, field):
    edit_json(
        run, "facts.json", lambda facts: facts["iteration"].__setitem__(field, "")
    )
    assert inputs.intake_test(run) == inputs.COND_ITERATION


def test_the_conditions_are_checked_in_order(tmp_path):
    run = build_planning_run(tmp_path / "run", approve=False)
    edit_json(run, "state.json", lambda state: state["waves"].pop("2"), approve=False)
    assert inputs.intake_test(run, "other") == inputs.COND_WAVES


def test_a_run_folder_that_does_not_exist_is_not_ready(tmp_path):
    error = refusal("E-CLK-PLAN-NOT-READY", inputs.intake_test, tmp_path / "nothing")
    assert error.detail == inputs.COND_RUN


# ---------------------------------------------------------------- the end date
def test_a_run_whose_facts_hold_no_end_date_is_accepted_and_projects_end_none(tmp_path):
    run = build_planning_run(
        tmp_path / "run", iteration={**planrun.ITERATION, "end": None}
    )
    assert "end" not in json.loads((run / "facts.json").read_text())["iteration"]
    assert inputs.intake_test(run, "iter-four") is None
    projection = inputs.plan_projection(run, "iter-four")
    assert projection["end"] is None
    assert projection["start"] == planrun.ITERATION["start"]


def test_a_null_end_date_is_the_same_as_none_and_a_bad_one_is_a_shape_error(run):
    edit_json(
        run, "facts.json", lambda facts: facts["iteration"].__setitem__("end", None)
    )
    assert inputs.plan_projection(run, "iter-four")["end"] is None
    edit_json(
        run, "facts.json", lambda facts: facts["iteration"].__setitem__("end", "soon")
    )
    assert refusal(
        "E-CLK-PLAN-SHAPE", inputs.plan_projection, run, "iter-four"
    ).detail.startswith("facts.json")


# ---------------------------------------------------------------- shapes the contract does not know
@pytest.mark.parametrize(
    ("rel", "change"),
    [
        ("config.lock.json", lambda d: d.pop("time_zone")),
        ("config.lock.json", lambda d: d["people"][0].pop("name")),
        ("config.lock.json", lambda d: d.pop("features")),
        ("facts.json", lambda d: d["iteration"].pop("id")),
        ("facts.json", lambda d: d.pop("iteration")),
        ("plan/map.json", lambda d: d.pop("tasks")),
        ("plan/map.json", lambda d: d.pop("stories")),
        ("plan/map.json", lambda d: d["tasks"][0].pop("person")),
        ("plan/map.json", lambda d: d["stories"]["WEB-1"].pop("title")),
        ("plan/map.json", lambda d: d.pop("schema")),
        ("plan/map.json", lambda d: d.__setitem__("schema", "iteration-plan-map/2")),
        ("state.json", lambda d: d.pop("waves")),
        ("state.json", lambda d: d["waves"]["1"].pop("status")),
    ],
)
def test_a_missing_key_or_an_unknown_shape_is_a_shape_error(run, rel, change):
    edit_json(run, rel, change)
    refusal("E-CLK-PLAN-SHAPE", inputs.plan_projection, run, "iter-four")


def test_a_file_that_is_not_json_is_a_shape_error(run):
    (run / "plan" / "map.json").write_text("{not json")
    edit_json(run, "facts.json", lambda facts: None)  # approve the plan as it now is
    refusal("E-CLK-PLAN-SHAPE", inputs.plan_projection, run, "iter-four")


def test_a_tsv_without_its_columns_is_a_shape_error(run):
    (run / "keys.tsv").write_text("key\tnote\nWEB-1\tx\n")
    edit_json(run, "facts.json", lambda facts: None)
    assert (
        refusal("E-CLK-PLAN-SHAPE", inputs.plan_projection, run, "iter-four").detail
        == "keys.tsv: has no column repo"
    )


def test_one_story_on_two_tasks_is_a_shape_error(run):
    def add_story_to_another_task(plan):
        plan["tasks"][1]["themes"][0]["stories"].append("WEB-1")

    edit_json(run, "plan/map.json", add_story_to_another_task)
    error = refusal("E-CLK-PLAN-SHAPE", inputs.plan_projection, run, "iter-four")
    assert "two tasks" in error.detail and error.exit_code == 2


def test_one_story_twice_on_one_task_is_a_shape_error(run):
    edit_json(
        run,
        "plan/map.json",
        lambda plan: plan["tasks"][0]["themes"][0]["stories"].append("WEB-1"),
    )
    assert (
        "two tasks"
        in refusal("E-CLK-PLAN-SHAPE", inputs.plan_projection, run, "iter-four").detail
    )


def test_a_story_on_no_task_is_a_shape_error(run):
    edit_json(
        run,
        "plan/map.json",
        lambda plan: plan["tasks"][0]["themes"][0]["stories"].pop(),
    )
    assert (
        "no task"
        in refusal("E-CLK-PLAN-SHAPE", inputs.plan_projection, run, "iter-four").detail
    )


def test_two_story_keys_for_one_issue_are_a_shape_error(run):
    rows = (run / "keys.tsv").read_text().splitlines()
    first = rows[1].split("\t")
    second = rows[2].split("\t")
    second[3] = first[3]  # the same issue number in the same repository
    rows[2] = "\t".join(second)
    (run / "keys.tsv").write_text("\n".join(rows) + "\n")
    edit_json(run, "facts.json", lambda facts: None)
    assert (
        "one issue"
        in refusal("E-CLK-PLAN-SHAPE", inputs.plan_projection, run, "iter-four").detail
    )


def test_a_task_naming_an_unknown_person_or_feature_is_a_shape_error(run):
    edit_json(
        run,
        "plan/map.json",
        lambda plan: plan["tasks"][0].__setitem__("person", "nobody"),
    )
    refusal("E-CLK-PLAN-SHAPE", inputs.plan_projection, run, "iter-four")
    edit_json(
        run, "plan/map.json", lambda plan: plan["tasks"][0].__setitem__("person", "ana")
    )
    edit_json(
        run,
        "plan/map.json",
        lambda plan: plan["tasks"][0].__setitem__("feature", "nothing"),
    )
    refusal("E-CLK-PLAN-SHAPE", inputs.plan_projection, run, "iter-four")


def test_the_error_refuses_a_code_that_is_not_in_the_data_file_and_carries_the_exit_value():
    with pytest.raises(ValueError):
        inputs.InputError("E-CLK-NOPE", "x")
    assert inputs.InputError("E-CLK-PLAN-SHAPE", "x").exit_code == 2
    assert inputs.InputError("E-CLK-PLAN-NOT-READY", "x").exit_code == 4


# ---------------------------------------------------------------- the projection
def test_the_projection_holds_what_derive_and_preview_read(run):
    projection = inputs.plan_projection(run, "iter-four")
    assert projection["v"] == 1
    assert (projection["iteration_id"], projection["title"]) == (
        "iter-four",
        "Iteration 4",
    )
    assert (projection["start"], projection["end"]) == (
        planrun.ITERATION["start"],
        planrun.ITERATION["end"],
    )
    assert projection["time_zone"] == "UTC" and projection["clickup_skill"] is None
    assert projection["people"] == [
        {"id": "ana", "name": "Ana", "role": "approver"},
        {"id": "ben", "name": "Ben", "role": "member"},
    ]
    assert projection["features"] == [
        {"id": "alpha", "name": "Alpha work"},
        {"id": "beta", "name": "Beta work"},
    ]
    assert [
        (t["id"], t["feature"], t["person"], len(t["stories"]))
        for t in projection["tasks"]
    ] == [
        ("alpha-ana", "alpha", "ana", 2),
        ("alpha-ben", "alpha", "ben", 1),
        ("beta-ben", "beta", "ben", 2),
    ]
    first = projection["stories"][0]
    assert first == {
        "ref": "sample-org/web#1",
        "title": "first story",  # the tag and its colon are gone
        "url": "https://github.com/sample-org/web/issues/1",
    }
    assert projection["tasks"][0]["stories"] == ["sample-org/web#1", "sample-org/web#2"]
    assert projection["stories"][3]["title"] == "fourth story"


def test_a_feature_with_no_story_is_left_out_and_the_clickup_skill_is_passed_through(
    tmp_path,
):
    spec = json.loads(json.dumps(planrun.SPEC))
    spec["features"].append({"id": "gamma", "name": "Gamma work"})
    run = build_planning_run(tmp_path / "run", spec)
    edit_json(
        run,
        "config.lock.json",
        lambda config: config.__setitem__("clickup_skill", "iteration-clickup"),
    )
    projection = inputs.plan_projection(run, "iter-four")
    assert [f["id"] for f in projection["features"]] == ["alpha", "beta"]
    assert projection["clickup_skill"] == "iteration-clickup"


def test_the_plan_hash_changes_with_each_plan_input_and_not_with_the_approval(run):
    base = inputs.plan_hash(run)
    assert re.fullmatch(r"[0-9a-f]{64}", base)
    (run / "approvals.tsv").write_text("anything\n")
    assert inputs.plan_hash(run) == base  # approvals.tsv is not an input of the plan
    for rel in ("keys.tsv", "apply-plan.tsv", "cards/batch-01.md", "plan/map.json"):
        before = inputs.plan_hash(run)
        with open(run / rel, "a", encoding="utf-8") as fh:
            fh.write("\n")
        assert inputs.plan_hash(run) != before, rel
    before = inputs.plan_hash(run)
    (run / "rulings.tsv").write_text("id\tkind\tvalue\nR1\tinclude\tx\n")
    assert inputs.plan_hash(run) != before


def test_a_config_change_ruling_leaves_the_plan_hash_alone(run):
    (run / "rulings.tsv").write_text("id\ttime\tkind\nR1\tt\tinclude\n")
    before = inputs.plan_hash(run)
    (run / "rulings.tsv").write_text(
        "id\ttime\tkind\nR1\tt\tinclude\nR2\tt\tconfig-change\n"
    )
    assert inputs.plan_hash(run) == before


def test_only_config_keys_that_feed_the_waves_up_to_the_approval_are_in_the_plan_hash(
    tmp_path,
):
    same, other = (
        build_planning_run(tmp_path / "same"),
        build_planning_run(tmp_path / "other"),
    )
    assert inputs.plan_hash(same) == inputs.plan_hash(other)
    late = {"clickup_skill": "late"}  # feeds wave 13, after the approval
    edit_json(
        other, "config.lock.json", lambda config: config.update(late), approve=False
    )
    assert inputs.plan_hash(same) == inputs.plan_hash(other)
    edit_json(
        other,
        "config.lock.json",
        lambda config: config.update(time_zone="Europe/Lisbon"),
        approve=False,
    )
    assert inputs.plan_hash(same) != inputs.plan_hash(other)  # a wave 10 key
    third = build_planning_run(tmp_path / "third")
    edit_json(
        third,
        "config.lock.json",
        lambda c: c["people"][0].update(name="Changed"),
        approve=False,
    )
    assert inputs.plan_hash(same) != inputs.plan_hash(third)  # a wave 5 key


# ---------------------------------------------------------------- the module only reads what the contract names
def test_the_contract_flags_every_key_and_names_the_keys_i1_does_not_write():
    contract = inputs.READ_CONTRACT
    assert contract["schema"] == "iteration-plan-read/1"
    flags = [flag for keys in contract["files"].values() for flag in keys.values()]
    assert flags and all(isinstance(flag, bool) for flag in flags)
    unwritten = inputs.unwritten_keys()
    assert "handoff/features/*.md: the feature's text for the S3 worker" in unwritten
    assert (
        "state.json: plan_hash" in unwritten
        and "state.json: waves.<n>.ended" in unwritten
    )
    assert {
        "plan/map.json: iteration id",
        "plan/map.json: iteration start",
        "plan/map.json: iteration end",
    } <= set(unwritten)
    assert "plan/map.json: schema" not in unwritten  # I-1 does write the schema word


def test_the_module_opens_only_the_files_the_contract_names_and_changes_nothing(
    tmp_path, monkeypatch
):
    run = planrun.build_iteration4_shaped(tmp_path / "run")
    (run / "handoff" / "features").mkdir(parents=True)
    (run / "handoff" / "features" / "alpha.md").write_text(
        "BUILT-START\ntext\nBUILT-END\n"
    )
    (run / "rulings.tsv").write_text("id\ttime\tkind\nR1\tt\tinclude\n")
    edit_json(
        run, "facts.json", lambda facts: None
    )  # approve the plan with those files in it
    before = snapshot(run)
    with recording_open(monkeypatch) as opened:
        assert inputs.intake_test(run, "iter-four") is None
        inputs.plan_hash(run)
        inputs.plan_projection(run, "iter-four")
    assert opened and len(set(opened)) > 10
    patterns = list(inputs.READ_CONTRACT["files"])
    for name in set(opened):
        relative = Path(name).relative_to(run).as_posix()
        assert any(fnmatchcase(relative, pattern) for pattern in patterns), relative
    assert snapshot(run) == before


def test_the_open_check_would_catch_a_file_the_contract_does_not_name(run):
    patterns = list(inputs.READ_CONTRACT["files"])
    for stray in (
        "run.lock",
        "inputs/WEB-1.md",
        "guard/a.log",
        "workers.tsv",
        "live/plan-facts.tsv",
    ):
        assert not any(fnmatchcase(stray, pattern) for pattern in patterns), stray


def test_the_copied_rules_equal_the_planning_skills():
    vocabulary = json.loads(
        (PLAN_SKILL / "data/vocabulary.json").read_text(encoding="utf-8")
    )
    assert inputs.CONFIG_FIRST_WAVE == vocabulary["config_first_wave"]
    source = (PLAN_SKILL / "scripts/lib/state.py").read_text(encoding="utf-8")
    assert f"PLAN_CONFIG_WAVE = {inputs.PLAN_CONFIG_WAVE}" in source
    listed = re.search(r"PLAN_FILES = \[(.*?)\]", source).group(1)
    assert tuple(re.findall(r'"([^"]+)"', listed)) == inputs.PLAN_FILES
    assert vocabulary["unbuilt_wave_line"].format(n=8) == inputs.UNBUILT_LINE.format(
        n=8
    )


# ---------------------------------------------------------------- the Iteration 4 shaped run
def test_the_shape_file_holds_no_calendar_year_and_no_real_id():
    raw = planrun.SHAPE_FILE.read_text(encoding="utf-8")
    assert not re.search(r"\b(19|20)[0-9]{2}\b", raw)
    assert problems(json.loads(raw)) == []


def test_the_iteration4_shaped_run_has_5_features_12_tasks_and_129_stories(tmp_path):
    run = planrun.build_iteration4_shaped(tmp_path / "run")
    plan = json.loads((run / "plan/map.json").read_text())
    assert (len(plan["features"]), len(plan["tasks"]), len(plan["stories"])) == (
        5,
        12,
        129,
    )
    projection = inputs.plan_projection(run, "iter-four")
    assert (
        len(projection["features"]),
        len(projection["tasks"]),
        len(projection["stories"]),
    ) == (5, 12, 129)
    assert len(projection["people"]) == 3
    assert len({s["ref"] for s in projection["stories"]}) == 129
    assert sum(len(t["stories"]) for t in projection["tasks"]) == 129
    by_person = {}
    for task in projection["tasks"]:
        by_person.setdefault(task["person"], []).append(task)
    assert {p: len(t) for p, t in by_person.items()} == {
        "rhea": 4,
        "ceri": 5,
        "wren": 3,
    }
    assert {p: sum(len(t["stories"]) for t in ts) for p, ts in by_person.items()} == {
        "rhea": 45,
        "ceri": 60,
        "wren": 24,
    }
    # no id-like token in the names, titles and urls (the dates and the plan hash are built values, left out)
    assert (
        problems({k: projection[k] for k in ("people", "features", "tasks", "stories")})
        == []
    )


# ---------------------------------------------------------------- clean_title
TAGS = ["[FEATURE]", "[Feature]", "[BUG]", "[Bug]", "[CHORE]", "[Other]", "[decision]"]


@pytest.mark.parametrize("tag", TAGS)
def test_clean_title_drops_each_leading_tag(tag):
    assert texts.clean_title(f"{tag} Add the thing") == "Add the thing"
    assert texts.clean_title(f"{tag}Add the thing") == "Add the thing"


@pytest.mark.parametrize(
    "tag",
    [
        "[feature]",
        "[bug]",
        "[chore]",
        "[other]",
        "[Decision]",
        "[DECISION]",
        "[Task]",
        "[]",
    ],
)
def test_clean_title_keeps_a_tag_that_is_not_one_of_the_seven_spellings(tag):
    assert texts.clean_title(f"{tag} Add the thing") == f"{tag} Add the thing"


@pytest.mark.parametrize("tag", TAGS)
def test_clean_title_keeps_a_tag_that_is_not_at_the_start(tag):
    assert texts.clean_title(f"Add {tag} the thing") == f"Add {tag} the thing"


def test_clean_title_drops_the_optional_colon_and_only_one_tag():
    assert texts.clean_title("[BUG]: Fix it") == "Fix it"
    assert texts.clean_title("[BUG] : Fix it") == "Fix it"
    assert texts.clean_title("[BUG] [Feature] Fix it") == "[Feature] Fix it"
    assert (
        texts.clean_title("[BUG] Fix: it") == "Fix: it"
    )  # a colon later in the title stays
    assert (
        texts.clean_title("Fix it: now") == "Fix it: now"
    )  # no tag, so the colon stays


def test_clean_title_leaves_a_title_of_110_characters_and_cuts_one_of_111():
    exactly = "word " * 21 + "word!"
    assert len(exactly) == 110 and texts.clean_title(exactly) == exactly
    over = exactly + "x"
    assert len(over) == 111
    assert (
        texts.clean_title(over) == "word " * 20 + "word" + "..."
    )  # the last space before character 108 is at 104


def test_clean_title_cuts_at_the_last_space_before_character_108():
    title = (
        "a" * 100 + " bbbbbbb ccccc dddddd"
    )  # spaces at 100, 108 and 114: the last one before 108 is at 100
    cut = texts.clean_title(title)
    assert cut == "a" * 100 + "..."
    # the space at index 108 is not "before character 108", so the cut stays at 100
    assert texts.clean_title("a" * 100 + " bbbbbbb " + "c" * 20) == "a" * 100 + "..."
    # a space at 107 is the last one before character 108
    assert texts.clean_title("a" * 107 + " " + "c" * 20) == "a" * 107 + "..."


def test_clean_title_cuts_at_character_108_when_there_is_no_space_and_counts_after_the_tag():
    assert texts.clean_title("x" * 200) == "x" * 108 + "..."
    assert (
        texts.clean_title("[BUG] " + "y" * 110) == "y" * 110
    )  # the tag is gone first, then 110 is not over
    assert texts.clean_title("[BUG] " + "y" * 111) == "y" * 108 + "..."


def test_clean_title_strips_the_edges_and_survives_an_empty_title():
    assert texts.clean_title("  spaced  ") == "spaced"
    assert texts.clean_title("[BUG]") == ""
    assert texts.clean_title("") == ""


# ---------------------------------------------------------------- the real planning run
@pytest.fixture(scope="module")
def real_run(tmp_path_factory):
    """The planning skill's first increment replayed offline in a child process, with its plan approval recorded by its
    own verb. Skips with the exact reason when the replay cannot reach the approval brief."""
    before = {
        n: id(m) for n, m in sys.modules.items() if n == "lib" or n.startswith("lib.")
    }
    try:
        folder = planrun.build_real_i1_run(tmp_path_factory.mktemp("i1"))
    except RealRunUnavailable as exc:
        pytest.skip(str(exc))
    after = {
        n: id(m) for n, m in sys.modules.items() if n == "lib" or n.startswith("lib.")
    }
    assert before == after  # the child process left this process's `lib` modules alone
    return folder


def test_a_real_i1_run_passes_the_intake_test_and_projects_the_plan(
    real_run, monkeypatch
):
    facts = json.loads((real_run / "facts.json").read_text())["iteration"]
    with recording_open(monkeypatch) as opened:
        assert inputs.intake_test(real_run, facts["id"]) is None
        projection = inputs.plan_projection(real_run, facts["id"])
    assert (
        len(projection["features"]),
        len(projection["tasks"]),
        len(projection["stories"]),
    ) == (5, 12, 129)
    assert len(projection["people"]) == 3
    assert (projection["title"], projection["start"], projection["end"]) == (
        facts["title"],
        facts["start"],
        facts["end"],
    )
    assert (
        projection["time_zone"] == "Europe/Lisbon"
        and projection["clickup_skill"] is None
    )
    assert all(
        s["url"].startswith("https://github.com/sample-org/web/issues/")
        for s in projection["stories"]
    )
    patterns = list(inputs.READ_CONTRACT["files"])
    for name in set(opened):
        relative = Path(name).relative_to(real_run).as_posix()
        assert any(fnmatchcase(relative, pattern) for pattern in patterns), relative


def test_the_plan_hash_of_the_copy_equals_the_one_the_planning_verb_recorded(real_run):
    rows = [
        ln.split("\t") for ln in (real_run / "approvals.tsv").read_text().splitlines()
    ]
    header, row = rows[0], dict(zip(rows[0], rows[1]))
    assert len(rows) == 2 and "plan_hash" in header
    assert inputs.plan_hash(real_run) == row["plan_hash"]
    assert row["line"].startswith("approved ap-") and row["channel"] == "chat"


def test_which_waves_and_keys_a_real_i1_run_holds(real_run):
    state = json.loads((real_run / "state.json").read_text())
    assert sorted(state["waves"], key=int) == [
        "0",
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "10",
    ]
    assert all(w["status"] == "ok" for w in state["waves"].values())
    assert set(state["qa"]) == {
        "links",
        "plan",
    }  # wave 9 has no waves.9 entry, only the plan review entry
    record = (real_run / "record.md").read_text().splitlines()
    assert record[0] == "Status: incomplete"
    assert [
        ln
        for ln in record
        if ln.endswith("not built in this version") and ln.startswith("wave")
    ] == [
        "wave 8 not built in this version",
        "wave 11 not built in this version",
        "wave 12 not built in this version",
    ]
    # the keys the contract flags as not written by I-1 are really not there
    assert "plan_hash" not in state and not any(
        "ended" in w for w in state["waves"].values()
    )
    assert not (real_run / "handoff").exists()
    plan = json.loads((real_run / "plan/map.json").read_text())
    assert plan["schema"] == "iteration-plan-map/1" and isinstance(
        plan["iteration"], str
    )
    facts = json.loads((real_run / "facts.json").read_text())["iteration"]
    assert {"id", "title", "start", "end"} <= set(facts)
    config = json.loads((real_run / "config.lock.json").read_text())
    assert {"people", "features", "time_zone"} <= set(
        config
    ) and "clickup_skill" not in config


def test_a_change_to_a_real_run_after_its_approval_fails_the_approval_condition(
    real_run, tmp_path
):
    copy = tmp_path / "copy"
    shutil.copytree(real_run, copy)
    with open(copy / "cards" / "batch-01.md", "a", encoding="utf-8") as fh:
        fh.write("changed after the approval\n")
    assert inputs.intake_test(copy) == inputs.COND_APPROVED
    assert inputs.intake_test(real_run) is None
    # and a wave that has not ended is named first
    state = json.loads((copy / "state.json").read_text())
    state["waves"]["6"]["status"] = "wait"
    (copy / "state.json").write_text(json.dumps(state))
    assert inputs.intake_test(copy) == inputs.COND_WAVES
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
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
