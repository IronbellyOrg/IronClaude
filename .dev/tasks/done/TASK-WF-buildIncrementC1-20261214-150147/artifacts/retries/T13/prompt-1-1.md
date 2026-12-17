7e3b13e2a900bb14755a54b4ad33b704197e7fd0
Review one task for spec compliance.

Task brief: 
Depends on: Task 2

Create `SB/scripts/lib/approvals.py` and `TD/test_approvals.py` from DESIGN sections 10.2 and 14 ("`lib/approvals.py`" row). C-1 builds only what `preview` needs: `BLOCK_BEGIN` and `BLOCK_END` (the two HTML comment lines that open and close the one approval block, holding the words `approval-lines` and `/approval-lines`, exactly as DESIGN section 10.2 prints them), `strip_block(text)` (cut from the begin line through the end line, both included; a file with no block or with two blocks raises an error that a later apply step will treat as changed), `digest(kind, run_id, machine_file, owner_files)` (the projection `{"kind", "run", "machine", "owner_files": {name: sha256 of the bytes left after the block is cut}}` as canonical JSON, `json.dumps(sort_keys=True, separators=(",", ":"), ensure_ascii=False)`, hashed with SHA-256) and `code(digest)` (first 12 hex characters), plus a check that a machine file holds no code field. `parse`, `record`, `current` and every channel rule are C-2 and are not built (name them in `./artifacts/deviations.md`). Which files each kind binds (DESIGN 10.1 and 10.2): push binds `preview.json` and `preview.md`; rollover binds `changes.json`, `preview.md` and `rollover.md`; hand-made binds `handmade.json`, `preview.md` and `handmade.md`; so `preview.md` is part of all three digests.

Acceptance criteria:
T13.AC1: `TD/test_approvals.py` passes: a code found outside the block fails the "codes only inside the block" check; re-rendering only the block keeps the digest; a changed machine file changes it; an owner file changed outside its block changes it; a file with no block or two blocks cannot be hashed; the digest of fixed inputs equals a golden 64-hex value (so a later increment cannot drift the recipe); a machine file holding a code field is refused; a change to `preview.md` outside its block changes the digest of every kind that binds it, while a change to `rollover.md` changes only the rollover digest.
T13.AC2: `lib/approvals.py` has no function named `parse` or `record` (a static test pins that C-1 does not build them).
T13.AC3: Under E0 `uv run pytest TD/test_approvals.py -q` and pinned ruff pass.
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
Start sha: 7e3b13e2a900bb14755a54b4ad33b704197e7fd0
Diff against the start snapshot: # diff against the start snapshot 7e3b13e2a900bb14755a54b4ad33b704197e7fd0 (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py
```
"""The approval digest: what an approval line binds (design sections 10.1 and 10.2, increment C-1 part).

Standard library and ``lib/state.py`` only. It writes no file and sends no request. Built here: the block markers,
``strip_block``, ``digest``, ``code`` and the two checks that keep a code out of everything the digest reads (a machine
file holds no code field, a code appears only inside the one approval-lines block). Not built (a later increment):
``parse``, ``record``, ``current``, the channel rules and the ``probe-delete`` kind.

The digest is taken over a projection that leaves every code out, so a code can never be inside what it hashes:
``{"kind", "run", "machine", "owner_files": {file name: SHA-256 of the file's bytes with its one block cut out}}``,
written as canonical JSON and hashed with SHA-256. ``state.json`` and ``journal.jsonl`` are never part of it.

Arguments: ``machine_file`` is the path of the machine file (``preview.json``, ``changes.json`` or ``handmade.json``);
``owner_files`` is a dict from the owner file's name to its path. The names must be exactly the ones ``BINDS`` gives for
the kind, so a digest can never bind a wrong or a partial set of files.
"""

import hashlib
import json
import re
from pathlib import Path

from lib import state

BLOCK_BEGIN = "<!-- approval-lines -->"
BLOCK_END = "<!-- /approval-lines -->"

# kind -> (machine file, owner files). ``preview.md`` is part of all three digests; ``rollover.md`` only of the
# rollover one (design 10.1).
BINDS = {
    "push": ("preview.json", ("preview.md",)),
    "rollover": ("changes.json", ("preview.md", "rollover.md")),
    "handmade": ("handmade.json", ("preview.md", "handmade.md")),
}

STALE = "E-CLK-APPROVAL-STALE"
INVALID = "E-CLK-STATE-INVALID"
_CODE_KEY = re.compile(r"(^|_)codes?$", re.IGNORECASE)
_LINE = re.compile(
    r"approved ap-|\bap-\S+-(?:push|rollover|handmade|probe-delete)-[0-9a-f]{12}\b"
)
_BEGIN = BLOCK_BEGIN.encode("utf-8")
_END = BLOCK_END.encode("utf-8")


class ApprovalError(state.StateError):
    """A refusal with a closed code (``E-CLK-APPROVAL-STALE`` for a file that cannot be hashed)."""


def _line_ends(data):
    return [ln.rstrip(b"\r\n") for ln in data.splitlines(keepends=True)]


def _strip_bytes(data):
    lines = data.splitlines(keepends=True)
    bare = _line_ends(data)
    begins = [i for i, ln in enumerate(bare) if ln == _BEGIN]
    ends = [i for i, ln in enumerate(bare) if ln == _END]
    if len(begins) != 1 or len(ends) != 1 or ends[0] < begins[0]:
        raise ApprovalError(
            STALE,
            f"expected one approval-lines block, found {len(begins)} begin and {len(ends)} end lines",
        )
    return b"".join(lines[: begins[0]] + lines[ends[0] + 1 :])


def strip_block(text):
    """Cut the one block, from its begin line through its end line, both included; nothing else changes.

    Takes and returns ``str`` or ``bytes``. A file with no block, two blocks, or an end before its begin raises
    ``ApprovalError`` (``E-CLK-APPROVAL-STALE``): it cannot be hashed and counts as changed.
    """
    if isinstance(text, bytes):
        return _strip_bytes(text)
    return _strip_bytes(text.encode("utf-8")).decode("utf-8")


def check_machine(value):
    """Refuse a machine value that holds a code field or an approval line (machine files hold no code by construction)."""
    if isinstance(value, dict):
        for key, item in value.items():
            if _CODE_KEY.search(str(key)):
                raise ApprovalError(INVALID, "a machine file holds a code field")
            check_machine(item)
    elif isinstance(value, list):
        for item in value:
            check_machine(item)
    elif isinstance(value, str) and _LINE.search(value):
        raise ApprovalError(INVALID, "a machine file holds an approval line or code")


def check_codes_only_in_block(text, codes=()):
    """Refuse a file that shows an approval line, or one of ``codes``, anywhere but inside its one block."""
    outside = strip_block(text)
    if _LINE.search(outside) or any(c and c in outside for c in codes):
        raise ApprovalError(
            INVALID, "an approval code or line appears outside the approval-lines block"
        )


def _read_machine(path):
    try:
        value = json.loads(Path(path).read_bytes().decode("utf-8"))
    except (OSError, ValueError) as exc:
        raise ApprovalError(
            INVALID, f"the machine file {Path(path).name} cannot be read as JSON"
        ) from exc
    check_machine(value)
    return value


def digest(kind, run_id, machine_file, owner_files):
    """The 64-hex SHA-256 digest of what the owner read for ``kind`` (design 10.2)."""
    if kind not in BINDS:
        raise ValueError(f"unknown approval kind {kind!r}")
    machine_name, owner_names = BINDS[kind]
    if Path(machine_file).name != machine_name or set(owner_files) != set(owner_names):
        raise ValueError(
            f"the {kind} digest binds {machine_name} and {', '.join(owner_names)} exactly"
        )
    owners = {}
    for name in sorted(owner_files):
        try:
            data = Path(owner_files[name]).read_bytes()
        except OSError as exc:
            raise ApprovalError(STALE, f"{name} cannot be read") from exc
        owners[name] = hashlib.sha256(_strip_bytes(data)).hexdigest()
    projection = {
        "kind": kind,
        "run": run_id,
        "machine": _read_machine(machine_file),
        "owner_files": owners,
    }
    canonical = json.dumps(
        projection, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def code(full_digest):
    """The first 12 hex characters of a digest: the code the approval line shows."""
    return full_digest[:12]
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/prompts/prompt-clickup-text.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/texts.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-feature.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/301.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/302.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/303.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/304.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/305.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/306.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/307.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/308.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/309.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/310.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/311.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/321.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/322.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/611.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/701.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/702.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-3.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-5.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/1.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/129.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/17.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/35.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration3-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/journal_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun_replay.py
## FILE tests/skills/iteration_clickup/test_approvals.py
```
"""The approval digest ``lib/approvals.py`` (design 10.1 and 10.2, the C-1 part).

Every test works in ``tmp_path``. Each negative sits beside the case it breaks. ``parse``, ``record`` and ``current``
are a later increment: a static test pins that this module does not define them.
"""

import ast
import hashlib
import json

import pytest

from .loader import SCRIPTS, load_lib

approvals = load_lib("approvals")

RUN = "icu-demo-run"
BLOCK = f"{approvals.BLOCK_BEGIN}\nTo approve, send one of these lines.\n{approvals.BLOCK_END}\n"
# The digest of the fixed inputs of ``make_run`` below, pinned so a later increment cannot drift the recipe.
GOLDEN_PUSH = "09527e0105c195fb694ba6dedbb2d247aa57f8d757b285862399b8a93ef93fa2"
MACHINE = {"items": [{"name": "Alpha", "list": "90010"}], "total": 1}


def make_run(
    folder,
    preview_md="Preview body\n",
    rollover_md="Rollover body\n",
    handmade_md="Handmade body\n",
):
    """Write the seven files of a made-up run and return the folder."""
    folder.mkdir(exist_ok=True)
    for name in ("preview.json", "changes.json", "handmade.json"):
        (folder / name).write_text(
            json.dumps(MACHINE, sort_keys=True), encoding="utf-8"
        )
    for name, body in (
        ("preview.md", preview_md),
        ("rollover.md", rollover_md),
        ("handmade.md", handmade_md),
    ):
        (folder / name).write_text(body + BLOCK, encoding="utf-8")
    return folder


def args(folder, kind):
    machine, owners = approvals.BINDS[kind]
    return kind, RUN, folder / machine, {n: folder / n for n in owners}


def run_digest(folder, kind):
    return approvals.digest(*args(folder, kind))


# ---------------------------------------------------------------- markers and strip_block
def test_block_markers_are_the_two_design_lines():
    assert approvals.BLOCK_BEGIN == "<!-- approval-lines -->"
    assert approvals.BLOCK_END == "<!-- /approval-lines -->"


def test_strip_block_cuts_both_marker_lines_and_nothing_else():
    text = f"head\r\n\ntail line\n{BLOCK}after\n"
    assert approvals.strip_block(text) == "head\r\n\ntail line\nafter\n"
    assert approvals.strip_block(text.encode()) == b"head\r\n\ntail line\nafter\n"


def test_strip_block_refuses_no_block_two_blocks_and_a_lone_marker():
    for bad in (
        "no block here\n",
        BLOCK + BLOCK,
        approvals.BLOCK_BEGIN + "\n",
        approvals.BLOCK_END + "\n",
    ):
        with pytest.raises(approvals.ApprovalError) as err:
            approvals.strip_block(bad)
        assert err.value.code == "E-CLK-APPROVAL-STALE"
    with pytest.raises(
        approvals.ApprovalError
    ):  # the end line comes before the begin line
        approvals.strip_block(f"{approvals.BLOCK_END}\n{approvals.BLOCK_BEGIN}\n")


def test_a_marker_inside_a_longer_line_is_not_a_block():
    with pytest.raises(approvals.ApprovalError):
        approvals.strip_block(
            f"text {approvals.BLOCK_BEGIN}\nmore {approvals.BLOCK_END}\n"
        )


# ---------------------------------------------------------------- digest
def test_digest_of_fixed_inputs_equals_the_golden_value(tmp_path):
    full = run_digest(make_run(tmp_path / "run"), "push")
    assert len(full) == 64 and set(full) <= set("0123456789abcdef")
    assert full == GOLDEN_PUSH
    assert approvals.code(full) == GOLDEN_PUSH[:12]
    assert len(approvals.code(full)) == 12


def test_digest_recipe_is_the_canonical_projection(tmp_path):
    folder = make_run(tmp_path / "run")
    body = hashlib.sha256(b"Preview body\n").hexdigest()
    projection = {
        "kind": "push",
        "run": RUN,
        "machine": MACHINE,
        "owner_files": {"preview.md": body},
    }
    canonical = json.dumps(
        projection, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    assert run_digest(folder, "push") == hashlib.sha256(canonical.encode()).hexdigest()


def test_re_rendering_only_the_block_keeps_the_digest(tmp_path):
    folder = make_run(tmp_path / "run")
    before = {k: run_digest(folder, k) for k in approvals.BINDS}
    for name in ("preview.md", "rollover.md", "handmade.md"):
        path = folder / name
        path.write_text(
            path.read_text().replace(
                "To approve", "A different block text, with a code 0123456789ab"
            )
        )
    assert {k: run_digest(folder, k) for k in approvals.BINDS} == before


def test_a_changed_machine_file_changes_the_digest(tmp_path):
    folder = make_run(tmp_path / "run")
    before = run_digest(folder, "push")
    (folder / "preview.json").write_text(json.dumps({**MACHINE, "total": 2}))
    assert run_digest(folder, "push") != before


def test_the_same_machine_value_laid_out_differently_keeps_the_digest(tmp_path):
    folder = make_run(tmp_path / "run")
    before = run_digest(folder, "push")
    (folder / "preview.json").write_text(json.dumps(MACHINE, indent=4))
    assert run_digest(folder, "push") == before


def test_an_owner_file_changed_outside_its_block_changes_the_digest(tmp_path):
    folder = make_run(tmp_path / "run")
    before = run_digest(folder, "push")
    (folder / "preview.md").write_text("Preview body, edited\n" + BLOCK)
    assert run_digest(folder, "push") != before
    # a trailing space is a change too: no whitespace is normalised
    folder = make_run(tmp_path / "run2")
    (folder / "preview.md").write_text("Preview body \n" + BLOCK)
    assert run_digest(folder, "push") != run_digest(make_run(tmp_path / "run3"), "push")


def test_a_file_with_no_block_or_two_blocks_cannot_be_hashed(tmp_path):
    for body in ("Preview body\n", "Preview body\n" + BLOCK + BLOCK):
        folder = make_run(tmp_path / f"run{len(body)}")
        (folder / "preview.md").write_text(body)
        with pytest.raises(approvals.ApprovalError) as err:
            run_digest(folder, "push")
        assert err.value.code == "E-CLK-APPROVAL-STALE"
    # the same holds for the other owner file of a kind
    folder = make_run(tmp_path / "runr")
    (folder / "rollover.md").write_text("no block\n")
    with pytest.raises(approvals.ApprovalError):
        run_digest(folder, "rollover")
    assert run_digest(
        folder, "push"
    )  # a kind that does not bind rollover.md is not affected


def test_preview_md_is_bound_by_every_kind_and_rollover_md_by_the_rollover_kind_only(
    tmp_path,
):
    folder = make_run(tmp_path / "base")
    base = {k: run_digest(folder, k) for k in approvals.BINDS}
    assert len(set(base.values())) == 3  # the kind is part of the projection

    edited_preview = make_run(tmp_path / "p", preview_md="Preview body, edited\n")
    changed = {k: run_digest(edited_preview, k) != base[k] for k in approvals.BINDS}
    assert changed == {"push": True, "rollover": True, "handmade": True}

    edited_rollover = make_run(tmp_path / "r", rollover_md="Rollover body, edited\n")
    changed = {k: run_digest(edited_rollover, k) != base[k] for k in approvals.BINDS}
    assert changed == {"push": False, "rollover": True, "handmade": False}

    edited_handmade = make_run(tmp_path / "h", handmade_md="Handmade body, edited\n")
    changed = {k: run_digest(edited_handmade, k) != base[k] for k in approvals.BINDS}
    assert changed == {"push": False, "rollover": False, "handmade": True}


def test_the_run_id_and_the_kind_are_in_the_digest(tmp_path):
    folder = make_run(tmp_path / "run")
    kind, _, machine, owners = args(folder, "push")
    assert approvals.digest(kind, "icu-other-run", machine, owners) != run_digest(
        folder, "push"
    )


def test_a_wrong_file_set_or_kind_is_refused(tmp_path):
    folder = make_run(tmp_path / "run")
    with pytest.raises(ValueError):
        approvals.digest(
            "push",
            RUN,
            folder / "preview.json",
            {
                "preview.md": folder / "preview.md",
                "rollover.md": folder / "rollover.md",
            },
        )
    with pytest.raises(ValueError):
        approvals.digest(
            "push", RUN, folder / "changes.json", {"preview.md": folder / "preview.md"}
        )
    with pytest.raises(ValueError):
        approvals.digest(
            "probe-delete",
            RUN,
            folder / "preview.json",
            {"results.md": folder / "preview.md"},
        )


def test_a_missing_or_unreadable_machine_file_is_refused(tmp_path):
    folder = make_run(tmp_path / "run")
    (folder / "preview.json").write_text("not json")
    with pytest.raises(approvals.ApprovalError) as err:
        run_digest(folder, "push")
    assert err.value.code == "E-CLK-STATE-INVALID"
    (folder / "preview.json").unlink()
    with pytest.raises(approvals.ApprovalError):
        run_digest(folder, "push")


# ---------------------------------------------------------------- codes stay out
@pytest.mark.parametrize(
    "bad",
    [
        {"code": "0123456789ab"},
        {"items": [{"approval_code": "x"}]},
        {"push_codes": []},
        {"items": ["approved ap-icu-demo-run-push-0123456789ab"]},
        {"note": "ap-icu-demo-run-rollover-0123456789ab"},
    ],
)
def test_a_machine_file_holding_a_code_is_refused(tmp_path, bad):
    folder = make_run(tmp_path / "run")
    (folder / "preview.json").write_text(json.dumps(bad))
    with pytest.raises(approvals.ApprovalError) as err:
        run_digest(folder, "push")
    assert err.value.code == "E-CLK-STATE-INVALID"
    with pytest.raises(approvals.ApprovalError):
        approvals.check_machine(bad)


def test_a_machine_value_with_words_that_only_look_close_is_accepted():
    approvals.check_machine(
        {"decode": 1, "barcode_scan": "x", "items": [{"name": "Encode the codec"}]}
    )


def test_a_code_found_outside_the_block_fails_the_check(tmp_path):
    line = "approved ap-icu-demo-run-push-0123456789ab"
    inside = f"Body\n{approvals.BLOCK_BEGIN}\n{line}\n{approvals.BLOCK_END}\n"
    approvals.check_codes_only_in_block(inside)  # the passing case
    approvals.check_codes_only_in_block(inside, codes=["0123456789ab"])

    outside = f"Body mentions {line}\n{approvals.BLOCK_BEGIN}\n{line}\n{approvals.BLOCK_END}\n"
    with pytest.raises(approvals.ApprovalError) as err:
        approvals.check_codes_only_in_block(outside)
    assert err.value.code == "E-CLK-STATE-INVALID"

    bare = f"Body shows ap-icu-demo-run-handmade-0123456789ab\n{approvals.BLOCK_BEGIN}\n{approvals.BLOCK_END}\n"
    with pytest.raises(approvals.ApprovalError):
        approvals.check_codes_only_in_block(bare)

    with pytest.raises(
        approvals.ApprovalError
    ):  # a known code printed on its own, outside
        approvals.check_codes_only_in_block(
            f"Code 0123456789ab\n{BLOCK}", codes=["0123456789ab"]
        )

    with pytest.raises(approvals.ApprovalError):  # no block at all cannot be judged
        approvals.check_codes_only_in_block("nothing\n")


# ---------------------------------------------------------------- what C-1 does not build
def test_this_module_has_no_parse_or_record_and_imports_little():
    tree = ast.parse((SCRIPTS / "lib" / "approvals.py").read_text(encoding="utf-8"))
    defined = {
        n.name
        for n in ast.walk(tree)
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    assert not defined & {"parse", "record", "current"}
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module.split(".")[0])
    assert imports <= {"hashlib", "json", "re", "pathlib", "lib"}
    assert not hasattr(approvals, "parse") and not hasattr(approvals, "record")
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_item_templates.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts.py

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
