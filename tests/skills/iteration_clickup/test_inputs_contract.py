"""The planning-run adapter ``lib/inputs.py`` and ``clean_title`` of ``lib/texts.py`` (design sections 6, 12.6, 14 and 15).

Every planning run here is made up in ``tmp_path`` (``planrun.py``), except one: the planning skill's own first
increment is replayed offline in a child process (also in a temporary folder) and the run folder it leaves is read by
the same module. Nothing reads the real home folder, a real state folder, a planning run of the person or the network.
"""

import ast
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
from .loader import REPO, SCRIPTS, load_iterclick, load_lib
from .planrun import RealRunUnavailable, build_planning_run, edit_json

inputs = load_lib("inputs")
texts = load_lib("texts")
iterclick = load_iterclick()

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


# ---------------------------------------------------------------- the ref states what the contract says
RETURN_CONTRACT_REF = (
    REPO
    / "src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md"
)
READ_SECTION = "## What this skill reads of a planning run"
# the one file this skill writes in a planning run folder (``state.write_contract``); the first paragraph of the section
# names it and never says the folder is "never written"
WRITTEN_FILE = "clickup/return-contract.yaml"


def _read_section(text):
    """The text of the section, or None when the ref has no such heading."""
    start = text.find(READ_SECTION)
    if start < 0:
        return None
    body = text[start + len(READ_SECTION) :]
    after = re.search(r"(?m)^## ", body)
    return body[: after.start()] if after else body


def _read_blocks(section):
    """File name -> the whole backticked tokens of its ``- read:`` and ``- not read:`` bullets."""
    blocks = {}
    for part in re.split(r"(?m)^### ", section)[1:]:
        heading, _, rest = part.partition("\n")
        lists = {}
        for line in rest.splitlines():
            found = re.match(r"- (read|not read): (.*)$", line)
            if found:
                lists[found.group(1)] = re.findall(r"`([^`]+)`", found.group(2))
        blocks[heading.strip().strip("`")] = lists
    return blocks


def check_read_section(text, contract):
    """Problems of the ref's section against ``READ_CONTRACT``, judged per file block: a file with no block, a key flagged
    True that is not a token under ``read`` in its file's block, a key flagged False that is, a missing schema word, and
    a first paragraph that says the planning run is never written or does not name the one file the skill writes there.
    It goes from the contract to the ref only: a token under ``read`` that the contract lacks is not looked for."""
    section = _read_section(text)
    if section is None:
        return [f"no section {READ_SECTION!r}"]
    found = []
    first = section.strip().split("\n\n", 1)[0]
    if re.search(
        r"never (written|changed|modified)|only read|read-only", first.lower()
    ):
        found.append("the first paragraph says the planning run is never written")
    if WRITTEN_FILE not in first:
        found.append(f"the first paragraph does not name the file {WRITTEN_FILE}")
    if contract["schema"] not in section:
        found.append(f"the schema word {contract['schema']} is not named")
    blocks = _read_blocks(section)
    for name, keys in contract["files"].items():
        block = blocks.get(name)
        if block is None:
            found.append(f"{name}: no block")
            continue
        for key, flagged in keys.items():
            listed = key in block.get("read", [])
            if flagged and not listed:
                found.append(f"{name}: {key!r} is flagged True and is not under read")
            if not flagged and listed:
                found.append(f"{name}: {key!r} is flagged False and is under read")
    return found


READ_SECTION_BREAKS = {
    "a file's block is gone": lambda t: re.sub(
        r"(?ms)^### `facts.json`.*?(?=^### )", "", t
    ),
    "a True key is gone from read": lambda t: t.replace(", `iteration.end`", ""),
    "a False key is listed under read": lambda t: t.replace(
        "- read: `waves.<n>.status`, `qa.plan`",
        "- read: `waves.<n>.status`, `qa.plan`, `waves.<n>.ended`",
    ),
    "the schema word is gone": lambda t: t.replace("iteration-plan-read/1", "x"),
    # the false sentence of C-1c, put back
    "the sentence says never written": lambda t: t.replace(
        "The planning run folder is read, except for the one file this skill writes there, "
        "`clickup/return-contract.yaml` (see `## The contract file`).",
        "The planning run folder is read, never written. `clickup/return-contract.yaml` (see `## The contract file`).",
    ),
    "the written file is not named": lambda t: t.replace(
        "there, `clickup/return-contract.yaml` (see", "there, one file (see"
    ),
    "the section is gone": lambda t: t.replace(READ_SECTION, "## Something else"),
}


def test_the_return_contract_ref_states_what_the_contract_says_per_file():
    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
    assert check_read_section(text, inputs.READ_CONTRACT) == []
    # a key flagged False in one file and True in another is judged per file
    assert "plan_hash" in _read_blocks(_read_section(text))["approvals.tsv"]["read"]
    assert "plan_hash" in _read_blocks(_read_section(text))["state.json"]["not read"]


@pytest.mark.parametrize("name", sorted(READ_SECTION_BREAKS))
def test_the_read_section_check_fails_on(name):
    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
    broken = READ_SECTION_BREAKS[name](text)
    assert broken != text
    assert check_read_section(broken, inputs.READ_CONTRACT) != []


# ----------------------------------------------- the ref against the rest of the driver, not only against inputs.py
# ``READ_CONTRACT`` says what ``inputs.py`` looks up. The driver also hands planning-run files on (the S3 text worker is
# given each ``handoff/features/<feature id>.md`` that exists), so the ref must say so. A new use of a planning-run path
# in the scripts fails until it is added to the table of paths below; the table alone is checked, so its ref text is a
# review step.
DRIVER_USES = {"handoff/features/*.md": "S3 text worker"}
TMP_CLAUSE_BLOCKS = ("cards/*", "plan/*", "handoff/*")
FOLDER_NAMES = (
    "plan_run",
    "planning_run_dir",
)  # the names the scripts give the planning run folder
DRIVER_PLAN_RUN_PATHS = {
    ("iterclick.py", "handoff/features/*"),
    ("state.py", "clickup/return-contract.yaml"),
}


def _block_texts(section):
    """File name -> the whole text of its ``###`` block (the bullets and the prose under them)."""
    blocks = {}
    for part in re.split(r"(?m)^### ", section)[1:]:
        heading, _, rest = part.partition("\n")
        blocks[heading.strip().strip("`")] = rest
    return blocks


def check_driver_uses(text):
    """Problems of the ref's blocks for the files the driver itself uses: the block must name the use and must not say
    the files are never read."""
    section = _read_section(text)
    if section is None:
        return [f"no section {READ_SECTION!r}"]
    blocks = _block_texts(section)
    found = []
    for name, words in DRIVER_USES.items():
        block = blocks.get(name)
        if block is None:
            found.append(f"{name}: no block")
            continue
        if words not in block:
            found.append(
                f"{name}: the block does not name the driver's use ({words!r})"
            )
        if re.search(r"never reads?\b", block):
            found.append(f"{name}: the block says the files are never read")
    return found


def check_tmp_clause(text):
    """Problems of the ref's blocks that must say a file starting ``.tmp-`` is left out of the plan hash."""
    section = _read_section(text)
    if section is None:
        return [f"no section {READ_SECTION!r}"]
    blocks = _block_texts(section)
    return [
        f"{name}: the block does not say a .tmp- file is left out of the plan hash"
        for name in TMP_CLAUSE_BLOCKS
        if ".tmp-" not in blocks.get(name, "")
    ]


def plan_run_chains(source):
    """The paths that one Python source builds from the planning run folder, each as its longest chain of joined names.

    A scope is one function (the module's own statements are one more). A name is followed only inside the scope that
    assigns it from the folder name or from a join on a followed name. A non-constant part of a join (an f-string) is
    written ``*``. A use that joins nothing is not a path; a chain that is the start of a longer one in the same scope
    is dropped."""
    tree = ast.parse(source)

    def chain(node, followed):
        if isinstance(node, ast.Name):
            return [] if node.id in FOLDER_NAMES else followed.get(node.id)
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "Path"
            and len(node.args) == 1
        ):
            return chain(node.args[0], followed)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            left = chain(node.left, followed)
            if left is None:
                return None
            right = node.right
            is_text = isinstance(right, ast.Constant) and isinstance(right.value, str)
            return left + [right.value if is_text else "*"]
        return None

    scopes = [
        n
        for n in ast.walk(tree)
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
    ]
    module = ast.Module(
        body=[
            s
            for s in tree.body
            if not isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        ],
        type_ignores=[],
    )
    found = set()
    for scope in [module, *scopes]:
        followed, seen = {}, []
        nodes = sorted(
            ast.walk(scope),
            key=lambda n: (getattr(n, "lineno", 0), getattr(n, "col_offset", 0)),
        )
        for node in nodes:
            if isinstance(node, ast.Assign) and len(node.targets) == 1:
                target = node.targets[0]
                parts = chain(node.value, followed)
                if isinstance(target, ast.Name) and parts is not None:
                    followed[target.id] = parts
                    seen.append(parts)
            elif isinstance(node, ast.BinOp):
                parts = chain(node, followed)
                if parts:
                    seen.append(parts)
        for parts in seen:
            if parts and not any(
                other != parts and other[: len(parts)] == parts for other in seen
            ):
                found.add("/".join(parts))
    return found


def driver_plan_run_paths():
    """The (file name, chain) pairs of every script of the skill but ``lib/inputs.py``."""
    pairs = set()
    for path in sorted(SCRIPTS.rglob("*.py")):
        if path.name == "inputs.py":
            continue
        for found in plan_run_chains(path.read_text(encoding="utf-8")):
            pairs.add((path.name, found))
    return pairs


def check_driver_plan_run_paths(pairs):
    """Problems of a set of (file name, chain) pairs against ``DRIVER_PLAN_RUN_PATHS``."""
    found = [
        f"{name}: a new use of the planning run folder, {chain!r}; add it to DRIVER_PLAN_RUN_PATHS "
        "and describe it in refs/return-contract.md (the table alone is checked here)"
        for name, chain in sorted(pairs - DRIVER_PLAN_RUN_PATHS)
    ]
    found += [
        f"{name}: {chain!r} is in DRIVER_PLAN_RUN_PATHS and no longer found"
        for name, chain in sorted(DRIVER_PLAN_RUN_PATHS - pairs)
    ]
    return found


DRIVER_USE_BREAKS = {
    "the S3 text worker is not named": lambda t: t.replace(
        "S3 text worker", "S3 worker"
    ),
    "the block says the code never reads them": lambda t: t.replace(
        "`inputs.py` does not look the feature files up.", "the code never reads them."
    ),
}
TMP_CLAUSE_BREAKS = {
    "the .tmp- clause is gone from the plan block": lambda t: re.sub(
        r"(### `plan/\*`.*?)A file whose name starts `\.tmp-`[^\n]*\n",
        r"\1",
        t,
        count=1,
        flags=re.S,
    ),
}
SCAN_FAILING = {
    "a new top folder": 'x = Path(plan_run) / "cards"\n',
    "a new file under handoff": 'x = Path(plan_run) / "handoff" / "other.md"\n',
    "the same join through a name": (
        "def f(plan_run):\n"
        "    base = Path(plan_run)\n"
        '    return base / "handoff" / "other.md"\n'
    ),
}
SCAN_PASSING = {
    "the two-step chain of state.py": (
        (
            "def write(planning_run_dir):\n"
            "    base = Path(planning_run_dir)\n"
            '    folder = base / "clickup"\n'
            "    folder.mkdir(exist_ok=True)\n"
            '    return folder / "return-contract.yaml"\n'
        ),
        {"clickup/return-contract.yaml"},
    ),
    "an unrelated name in another function": (
        (
            "def find(real):\n"
            "    for folder in (real, *real.parents):\n"
            '        if (folder / ".git").exists():\n'
            "            return folder\n"
        ),
        set(),
    ),
    "a use that joins nothing": ("ok = Path(plan_run).is_dir()\n", set()),
}


def test_the_ref_names_how_the_driver_uses_the_files_inputs_py_does_not_read():
    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
    assert check_driver_uses(text) == []
    assert check_tmp_clause(text) == []


@pytest.mark.parametrize("name", sorted(DRIVER_USE_BREAKS))
def test_the_driver_use_check_fails_on(name):
    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
    broken = DRIVER_USE_BREAKS[name](text)
    assert broken != text
    assert check_driver_uses(broken) != []


@pytest.mark.parametrize("name", sorted(TMP_CLAUSE_BREAKS))
def test_the_tmp_clause_check_fails_on(name):
    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
    broken = TMP_CLAUSE_BREAKS[name](text)
    assert broken != text
    assert check_tmp_clause(broken) != []


def test_the_driver_lists_each_existing_feature_file_for_the_text_worker(tmp_path):
    features = tmp_path / "handoff" / "features"
    features.mkdir(parents=True)
    (features / "alpha.md").write_text("BUILT-START\ntext\nBUILT-END\n")
    facts = {"flags": {"plan_run": str(tmp_path)}}
    desired = {
        "items": [
            {"key": ["feature", "alpha"]},
            {"key": ["feature", "beta"]},
            {"key": ["task", "t-1"]},
        ]
    }
    found, omitted = iterclick._feature_files(facts, desired)
    assert found == [str(features / "alpha.md")]
    assert omitted == [
        "beta"
    ]  # no file is the usual case and no error; a task item is not a feature


def test_the_scripts_join_a_path_to_the_planning_run_only_where_the_table_says_for_the_joins_it_sees():
    assert check_driver_plan_run_paths(driver_plan_run_paths()) == []


@pytest.mark.parametrize("name", sorted(SCAN_FAILING))
def test_the_scan_reports(name):
    pairs = {("x.py", chain) for chain in plan_run_chains(SCAN_FAILING[name])}
    assert pairs
    assert check_driver_plan_run_paths(pairs | DRIVER_PLAN_RUN_PATHS) != []


def test_the_scan_reports_a_table_pair_that_is_no_longer_found():
    pair = sorted(DRIVER_PLAN_RUN_PATHS)[0]
    problems = check_driver_plan_run_paths(DRIVER_PLAN_RUN_PATHS - {pair})
    assert len(problems) == 1 and "no longer found" in problems[0]


@pytest.mark.parametrize("name", sorted(SCAN_PASSING))
def test_the_scan_finds_exactly(name):
    source, expected = SCAN_PASSING[name]
    assert plan_run_chains(source) == expected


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
