"""Tests for the /sc:handoff verbs assemble and publish and the registration of the group.

Every log is synthetic and lives under tmp_path. No complete secret literal lives in
this file: the canary token is built at run time from a prefix and a random suffix.
Nothing here calls a model or the network; the roles file reaches the verbs only through
the click context object (the test seam), never through an option.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import secrets
import stat
import string
from pathlib import Path

import pytest
from click.testing import CliRunner
from test_review_handoff_prepare import make_seam, write_roles

from superclaude.cli.main import main
from superclaude.cli.review import handoff_cmd, ledger, review_group
from superclaude.cli.review.handoff import assemble as assemble_mod
from superclaude.cli.review.handoff import contract
from superclaude.cli.review.handoff.roles import Budget
from superclaude.cli.review.handoff.runstate import load, save, transition
from superclaude.cli.review.handoff_cmd import HandoffSeam, command

ALNUM = string.ascii_letters + string.digits
SMALL = {"chunk_chars": 1000, "page_chars": 400}  # two lines of a chunk, one per page
FAILURE = (
    r"^handoff: failed code=(\d) reason=(\w+) output_unchanged=(true|false|unknown) "
    r"run=(\S+) diagnostic=(\S+)$"
)


def canary() -> str:
    return "ghs_" + "".join(secrets.choice(ALNUM) for _ in range(40))


def jl(*records: dict) -> str:
    return "".join(json.dumps(r) + "\n" for r in records)


def human(text: str, n: int = 1) -> dict:
    return {
        "type": "user",
        "timestamp": f"2026-12-23T00:00:{n % 60:02d}Z",
        "cwd": "/work/tree",
        "gitBranch": "feature/x",
        "message": {"role": "user", "content": text},
    }


def assistant(*blocks: dict) -> dict:
    return {
        "type": "assistant",
        "cwd": "/work/tree",
        "gitBranch": "feature/x",
        "message": {"role": "assistant", "content": list(blocks)},
    }


def tool_use(use_id: str, name: str, **given: str) -> dict:
    return {"type": "tool_use", "id": use_id, "name": name, "input": given}


def tool_result(use_id: str, content: str) -> dict:
    block = {
        "type": "tool_result",
        "tool_use_id": use_id,
        "content": content,
        "is_error": False,
    }
    return {"type": "user", "message": {"role": "user", "content": [block]}}


def mode_of(path: Path) -> int:
    return stat.S_IMODE(os.stat(path).st_mode)


# ---- roles file and invoking ---------------------------------------------------


@pytest.fixture
def seam(tmp_path: Path) -> HandoffSeam:
    return HandoffSeam(roles_file=write_roles(tmp_path / "roles.json"))


CONTEXT: dict[str, HandoffSeam] = {}  # filled per test by ``context_object``


@pytest.fixture(autouse=True)
def context_object(tmp_path_factory, monkeypatch) -> None:
    """What ``prepare`` needs: a gateway, proven models, agent files and briefs."""
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_ENV", "gateway")
    monkeypatch.setitem(CONTEXT, "seam", make_seam(tmp_path_factory.mktemp("context")))


def invoke(*args: str, obj=None):
    if obj is None and args[0] == "prepare":
        obj = CONTEXT["seam"]
    return CliRunner().invoke(command, list(args), obj=obj)


def payload(result) -> dict:
    return json.loads(result.stdout)


# ---- building a run --------------------------------------------------------------


def prepare_log(tmp_path: Path, records: list[dict], monkeypatch=None, small=False):
    log = tmp_path / "session.jsonl"
    log.write_text(jl(*records), encoding="utf-8")
    out = tmp_path / "out" / "handoff.md"
    if small:  # a small budget is patched in for prepare only
        with monkeypatch.context() as patch:
            patch.setitem(CONTEXT, "seam", make_seam(tmp_path, budget=SMALL))
            result = invoke("prepare", "--log", str(log), "--output", str(out))
    else:
        result = invoke("prepare", "--log", str(log), "--output", str(out))
    assert result.exit_code == 0, result.stdout
    return log, out, Path(payload(result)["run_dir"])


def small_records(secret: str = "") -> list[dict]:
    return [
        human("please finish the report " + secret, 1),
        assistant(
            {"type": "text", "text": "I will edit the file and run the tests"},
            tool_use("t1", "Edit", file_path="/work/tree/report.py"),
        ),
        tool_result("t1", "edited " + secret),
        assistant(tool_use("t2", "Bash", command="uv run pytest " + secret)),
        tool_result("t2", "1 failed"),
        assistant({"type": "text", "text": "the test failed, fixing it"}),
        human("good, now write the summary", 7),
    ]


def many_chunks(tmp_path: Path, monkeypatch) -> Path:
    records = [human(f"step {i} " + "x" * 250, i) for i in range(26)]
    return prepare_log(tmp_path, records, monkeypatch, small=True)[2]


def summary_of(chunk: dict, source: str = "model", **over) -> dict:
    body = {
        "schema": "chunk-summary/1",
        "source": source,
        "range": [chunk["ln_start"], chunk["ln_end"]],
        "goal_signals": [],
        "decisions": [],
        "ruled_out": [],
        "state_changes": [],
        "open_items": [],
        "standing_instructions": [],
        "errors": [],
        "uncovered": [],
    }
    body.update(over)
    return body


def settle(
    run_dir: Path, make=summary_of, *, skip: tuple[str, ...] = (), enter: bool = True
) -> None:
    """Write a summary for every chunk (but those in ``skip``); enter ``mapping``."""
    state = load(run_dir)
    (run_dir / "summaries").mkdir(mode=0o700, exist_ok=True)
    for chunk in state.chunks:
        if chunk["id"] not in skip:
            path = run_dir / "summaries" / f"{chunk['id']}.json"
            path.write_text(json.dumps(make(chunk)), encoding="utf-8")
    if enter and state.state == "prepared":
        transition(state, "mapping")
        save(run_dir, state)


def edit_state(run_dir: Path, change) -> None:
    state = load(run_dir)
    change(state)
    save(run_dir, state)


def to_state(run_dir: Path, *names: str) -> None:
    state = load(run_dir)
    for name in names:
        transition(state, name)
    save(run_dir, state)


def assemble_draft(run_dir: Path, obj=None):
    return invoke("assemble", "--run", str(run_dir), "--step", "draft", obj=obj)


def input_of(run_dir: Path) -> dict:
    return json.loads((run_dir / "assembler-input.json").read_text(encoding="utf-8"))


# ---- registration ------------------------------------------------------------------


def test_review_help_lists_handoff_and_the_group_holds_the_new_verbs():
    result = CliRunner().invoke(main, ["review", "--help"])
    assert result.exit_code == 0, result.output
    assert "handoff" in result.output
    assert review_group.commands["handoff"] is handoff_cmd.command
    assert {"assemble", "publish"} <= set(command.commands)
    sub = CliRunner().invoke(main, ["review", "handoff", "--help"])
    assert sub.exit_code == 0 and "assemble" in sub.output and "publish" in sub.output


def test_the_new_verbs_have_no_option_that_names_a_test_seam_file():
    for name in ("assemble", "publish"):
        for param in command.commands[name].params:
            assert param.envvar is None, (name, param.name)
            assert not any(w in param.name for w in ("roles", "agents", "briefs"))


# ---- assemble --step draft: refusals -------------------------------------------------


def test_draft_refuses_a_chunk_with_neither_summary_nor_stand_in(
    tmp_path, monkeypatch, seam
):
    run_dir = many_chunks(tmp_path, monkeypatch)
    ids = [c["id"] for c in load(run_dir).chunks]
    assert len(ids) > 3
    settle(run_dir, skip=(ids[2],))
    result = assemble_draft(run_dir, seam)
    assert result.exit_code == 2
    assert f"no summary or stand-in for chunk {ids[2]}" in result.output
    assert not (run_dir / "assembler-input.json").exists()
    assert load(run_dir).state == "mapping"


def test_draft_refuses_a_run_state_that_forbids_it(tmp_path, seam):
    _, _, run_dir = prepare_log(tmp_path, small_records())
    settle(run_dir)
    to_state(run_dir, "assembling", "reviewing")
    result = assemble_draft(run_dir, seam)
    assert result.exit_code == 2 and "run state" in result.output
    assert not (run_dir / "assembler-input.json").exists()
    fresh = tmp_path / "fresh"
    fresh.mkdir()
    _, _, prepared = prepare_log(fresh, small_records())
    settle(
        prepared, enter=False
    )  # every summary is there, but the run is still prepared
    again = assemble_draft(prepared, seam)
    assert again.exit_code == 2 and "run state" in again.output
    assert not (prepared / "assembler-input.json").exists()


def test_draft_refuses_an_unreadable_run_or_roles_file(tmp_path, seam):
    assert assemble_draft(tmp_path / "none", seam).exit_code == 2
    _, _, run_dir = prepare_log(tmp_path, small_records())
    settle(run_dir)
    bad = tmp_path / "bad-roles.json"
    bad.write_text("{}", encoding="utf-8")
    assert assemble_draft(run_dir, HandoffSeam(roles_file=bad)).exit_code == 2


# ---- assemble --step draft: the input --------------------------------------------------


def test_draft_writes_the_input_and_moves_the_run_to_assembling(tmp_path, seam):
    _, _, run_dir = prepare_log(tmp_path, small_records())
    settle(
        run_dir,
        lambda c: summary_of(
            c, decisions=[{"text": "use A", "why": "b", "ln": c["ln_start"]}]
        ),
    )
    result = assemble_draft(run_dir, seam)
    assert result.exit_code == 0, result.output
    data = payload(result)
    assert list(data)[0] == "schema" and data["schema"] == "handoff-assemble/1"
    path = run_dir / "assembler-input.json"
    assert data["input"] == str(path) and mode_of(path) == 0o600
    text = path.read_text(encoding="utf-8")
    assert data["input_chars"] == len(text)
    body = json.loads(text)
    assert list(body)[0] == "schema" and body["schema"] == "handoff-assembler-input/1"
    state = load(run_dir)
    assert state.state == "assembling"
    assert body["run_id"] == state.run_id == data["run_id"]
    assert (data["step"], data["subject"]) == ("draft", "draft-1")
    assert [s["chunk"] for s in body["summaries"]] == ["c01"]
    assert body["summaries"][0]["summary"]["decisions"][0]["text"] == "use A"
    facts = json.loads((run_dir / "facts.json").read_text(encoding="utf-8"))
    assert body["facts"]["critical"] == facts["critical"]
    assert body["coverage"] == [
        {"id": "c01", "ln_start": 1, "ln_end": 7, "fidelity": "F0", "source": "model"}
    ]
    assert body["frozen_lines"] == 7
    assert assemble_draft(run_dir, seam).exit_code == 0  # a rebuild is allowed


def test_draft_lists_summaries_in_line_order_and_marks_stand_ins(
    tmp_path, monkeypatch, seam
):
    run_dir = many_chunks(tmp_path, monkeypatch)
    chunks = load(run_dir).chunks
    first = chunks[0]["id"]
    settle(
        run_dir,
        lambda c: summary_of(c, "facts" if c["id"] == first else "model"),
    )
    assert assemble_draft(run_dir, seam).exit_code == 0
    body = input_of(run_dir)
    starts = [s["ln_start"] for s in body["summaries"]]
    assert starts == sorted(starts) and len(starts) == len(chunks)
    assert [r["id"] for r in body["coverage"]] == [
        s["chunk"] for s in body["summaries"]
    ]
    rows = {r["id"]: r["source"] for r in body["coverage"]}
    assert rows[first] == "facts" and set(rows.values()) == {"facts", "model"}
    assert [r["ln_start"] for r in body["coverage"]] == starts


def test_draft_prints_the_agent_ladder_and_the_brief_path(tmp_path, seam):
    _, _, run_dir = prepare_log(tmp_path, small_records())
    settle(run_dir)
    data = payload(assemble_draft(run_dir, seam))
    assert data["agents"] == [
        {"model": "gpt-6.1-sol", "agent": "handoff-gpt-6-1-sol"},
        {"model": "muse-wonder-1.0", "agent": "handoff-muse-wonder-1-0"},
        {"model": "grok-4.7", "agent": "handoff-grok-4-7"},
        {"model": "muse-spark-1.3", "agent": "handoff-muse-spark-1-3"},
    ]
    # prepare copied the briefs into the run folder and recorded their hashes
    assert data["brief"] == str(run_dir / "briefs" / "assembler-brief.md")
    recorded = load(run_dir).briefs["assembler-brief.md"]
    assert data["brief_sha256"] == recorded
    assert hashlib.sha256(Path(data["brief"]).read_bytes()).hexdigest() == recorded


def test_the_ladder_skips_unproven_models_and_is_empty_when_none_is_proven(
    tmp_path,
):
    _, _, run_dir = prepare_log(tmp_path, small_records())
    settle(run_dir)
    some = HandoffSeam(
        roles_file=write_roles(tmp_path / "r.json", ("grok-4.7", "muse-spark-1.3"))
    )
    agents = payload(assemble_draft(run_dir, some))["agents"]
    assert [a["model"] for a in agents] == ["grok-4.7", "muse-spark-1.3"]
    none = assemble_draft(
        run_dir, HandoffSeam(roles_file=write_roles(tmp_path / "none.json", ()))
    )
    assert none.exit_code == 0 and payload(none)["agents"] == []


# ---- assemble --step draft: the tail and the budget -----------------------------------


def test_the_input_keeps_the_last_30_reduced_records(tmp_path, seam):
    records = [human(f"message {n}", n) for n in range(1, 46)]
    _, _, run_dir = prepare_log(tmp_path, records)
    settle(run_dir)
    assert assemble_draft(run_dir, seam).exit_code == 0
    kept = input_of(run_dir)["recent_records"]
    assert [r["ln"] for r in kept] == list(range(16, 46))
    last = json.loads(kept[-1]["text"])
    assert last["ln"] == 45 and "message 45" in kept[-1]["text"]


def test_each_record_is_capped_at_2000_and_all_at_24000(tmp_path, seam):
    records = [human(f"line {n} " + "w" * 6000, n) for n in range(1, 41)]
    _, _, run_dir = prepare_log(tmp_path, records)
    settle(run_dir)
    assert assemble_draft(run_dir, seam).exit_code == 0
    kept = input_of(run_dir)["recent_records"]
    assert [len(r["text"]) for r in kept] == [2000] * 12  # 12 x 2,000 = 24,000
    assert [r["ln"] for r in kept] == list(range(29, 41))  # the newest ones


def test_a_cut_record_is_redacted_before_it_is_cut(tmp_path):
    # the secret starts 10 characters before the cut: cut first, it would leave a stub
    # (a prefix too short to match any pattern); redacted first, it leaves only a marker
    secret = canary()
    line = {"ln": 1, "type": "user", "text": "x" * 1960 + secret + " tail"}
    kept = assemble_mod.recent_records([json.dumps(line)])
    assert len(kept) == 1 and len(kept[0]["text"]) == 2000
    assert "ghs_" not in kept[0]["text"] and "REDACTED" in kept[0]["text"]


def test_the_input_never_exceeds_the_character_budget(tmp_path, monkeypatch, seam):
    run_dir = many_chunks(tmp_path, monkeypatch)

    def big(chunk: dict) -> dict:
        return summary_of(
            chunk,
            goal_signals=[f"signal {n} " + "g" * 90 for n in range(200)],
            standing_instructions=[{"text": "keep me", "ln": chunk["ln_start"]}],
        )

    settle(run_dir, big)
    raw = sum(
        len((run_dir / "summaries" / f"{c['id']}.json").read_text(encoding="utf-8"))
        for c in load(run_dir).chunks
    )
    cap = Budget().assembler_input_chars
    assert raw > cap  # the summaries alone are over the budget
    result = assemble_draft(run_dir, seam)
    assert result.exit_code == 0, result.output
    text = (run_dir / "assembler-input.json").read_text(encoding="utf-8")
    assert len(text) <= cap and payload(result)["input_chars"] == len(text)
    body = json.loads(text)
    kept = [len(s["summary"]["goal_signals"]) for s in body["summaries"]]
    assert 0 < sum(kept) < 200 * len(kept)  # the low-priority arrays were cut
    assert all(  # the standing instructions are the last thing to go
        s["summary"]["standing_instructions"]
        == [{"text": "keep me", "ln": s["ln_start"]}]
        for s in body["summaries"]
    )
    assert len(body["recent_records"]) == 26  # every record of this log, untouched


def test_a_lower_budget_in_the_run_is_obeyed_and_an_impossible_one_is_refused(
    tmp_path, monkeypatch, seam
):
    run_dir = many_chunks(tmp_path, monkeypatch)
    settle(
        run_dir,
        lambda c: summary_of(
            c,
            state_changes=[{"kind": "file", "text": "f" * 80, "ln": c["ln_start"]}] * 4,
        ),
    )
    edit_state(run_dir, lambda s: s.budget.update({"assembler_input_chars": 14000}))
    assert assemble_draft(run_dir, seam).exit_code == 0
    assert len((run_dir / "assembler-input.json").read_text(encoding="utf-8")) <= 14000
    (run_dir / "assembler-input.json").unlink()
    edit_state(run_dir, lambda s: s.budget.update({"assembler_input_chars": 100}))
    result = assemble_draft(run_dir, seam)
    assert result.exit_code == 2 and "budget" in result.output
    assert not (run_dir / "assembler-input.json").exists()


def test_the_current_branch_and_folder_outlive_older_commands_in_the_facts_cut():
    facts = {
        "branches": [{"name": "feature/x", "first_ln": 1, "last_ln": 900}],
        "cwds": [{"name": "/work/tree", "first_ln": 1, "last_ln": 900}],
        "files_edited": [{"path": "/a", "last_ln": 800}, {"path": "/z", "last_ln": 2}],
        "commands": [{"cmd": "c" * 900, "ln": n} for n in range(3, 60)],
        "urls": ["https://example.invalid/1"],
        "critical": [],
    }
    text = assemble_mod.build_draft_input(
        run_id="r", frozen_lines=900, chunks=[], summaries={}, skeleton=None,
        facts=facts, frozen=[], cap=200_000,
    )  # fmt: skip
    kept = json.loads(text)["facts"]
    assert [b["name"] for b in kept["branches"]] == ["feature/x"]
    assert [c["name"] for c in kept["cwds"]] == ["/work/tree"]
    assert kept["urls"] == []  # no line number: cut first
    # by line, not by list position: /z was last edited long before /a
    assert [f["path"] for f in kept["files_edited"]] == ["/a"]
    assert len(json.dumps(kept, separators=(",", ":"))) <= assemble_mod.FACTS_CAP


def test_the_facts_are_cut_to_30000_characters_but_the_critical_ones_stay(
    tmp_path, seam
):
    _, _, run_dir = prepare_log(tmp_path, small_records())
    settle(run_dir)
    path = run_dir / "facts.json"
    facts = json.loads(path.read_text(encoding="utf-8"))
    facts["files_edited"] = [
        {"path": f"/work/tree/file_{n}_" + "p" * 90, "last_ln": 1} for n in range(600)
    ]
    path.write_text(json.dumps(facts), encoding="utf-8")
    assert assemble_draft(run_dir, seam).exit_code == 0
    body = input_of(run_dir)
    assert len(json.dumps(body["facts"], separators=(",", ":"))) <= 30000
    assert 0 < len(body["facts"]["files_edited"]) < 600
    assert body["facts"]["critical"] == facts["critical"]


# ---- secrets ---------------------------------------------------------------------------


def test_a_canary_in_a_tool_result_a_command_and_a_prompt_is_absent(tmp_path, seam):
    secret = canary()
    _, _, run_dir = prepare_log(tmp_path, small_records(secret))
    settle(run_dir)
    result = assemble_draft(run_dir, seam)
    assert result.exit_code == 0, result.output
    assert secret not in result.output
    assert secret not in (run_dir / "assembler-input.json").read_text(encoding="utf-8")


def test_assemble_redacts_what_the_run_files_still_hold(tmp_path, seam):
    # defence in depth: even if a file of the run folder holds a raw secret, the input
    # does not (every string passes safety.redact_text on its way into the input)
    secret = canary()
    _, _, run_dir = prepare_log(tmp_path, small_records())
    facts_path = run_dir / "facts.json"
    facts = json.loads(facts_path.read_text(encoding="utf-8"))
    facts["human_prompts"][0]["text"] += f" use {secret}"
    facts["commands"][0]["cmd"] += f" --token {secret}"
    facts["tool_histogram"][f"Tool{secret}"] = 1
    facts_path.write_text(json.dumps(facts), encoding="utf-8")
    frozen = run_dir / "frozen.jsonl"
    lines = frozen.read_text(encoding="utf-8").splitlines()
    lines[-3:] = [
        json.dumps(
            {"ln": 5, "type": "user", "content": [
                {"type": "tool_result", "is_error": False, "content": f"out {secret}"}
            ]}
        ),
        json.dumps(
            {"ln": 6, "type": "assistant", "content": [
                {"type": "tool_use", "name": "Bash", "input": {"command": f"curl {secret}"}}
            ]}
        ),
        json.dumps(
            {"ln": 7, "type": "user", "content": [{"type": "text", "text": f"go {secret}"}]}
        ),
    ]  # fmt: skip
    frozen.write_text("\n".join(lines) + "\n", encoding="utf-8")
    settle(
        run_dir,
        lambda c: summary_of(
            c, decisions=[{"text": f"deploy with {secret}", "why": "x", "ln": 1}]
        ),
    )
    result = assemble_draft(run_dir, seam)
    assert result.exit_code == 0, result.output
    text = (run_dir / "assembler-input.json").read_text(encoding="utf-8")
    assert secret not in text and secret not in result.output
    assert "REDACTED" in text
    assert len(json.loads(text)["recent_records"]) >= 3


# ---- assemble --step revise ------------------------------------------------------------


def row(n: int, blocking: bool, status: str, claim: str = "a claim") -> dict:
    return {
        "lid": f"L{n}",
        "fp": f"fp{n}",
        "blocking": blocking,
        "severity_max": "CRITICAL" if blocking else "MINOR",
        "category": "omission",
        "confidence": "single",
        "status": status,
        "anchor": f"the passage of finding {n} in the draft",
        "anchor2": None,
        "span": None,
        "span2": None,
        "refs": [],
        "claim": claim,
        "members": [],
        "history": [],
    }


def revising_run(
    tmp_path: Path, rows: list[dict] | None, *, state: bool = True
) -> Path:
    _, _, run_dir = prepare_log(tmp_path, small_records())
    settle(run_dir)
    (run_dir / "draft-1.md").write_text("## Goal and current status\n- x\n")
    if rows is not None:
        book = ledger.new_ledger("draft-1.md")
        book["rows"] = rows
        ledger.save(book, str(run_dir / "ledger.json"))
    if state:
        to_state(run_dir, "assembling", "reviewing", "revising")
    return run_dir


def assemble_revise(run_dir: Path, obj=None):
    return invoke("assemble", "--run", str(run_dir), "--step", "revise", obj=obj)


def test_revise_bundles_the_open_and_regressed_blocking_rows(tmp_path, seam):
    secret = canary()
    rows = [
        row(1, True, "open", f"missing the deploy step {secret}"),
        row(2, True, "resolved_check"),
        row(3, False, "open"),
        row(4, True, "regressed"),
        row(5, True, "deferred"),
    ]
    run_dir = revising_run(tmp_path, rows)
    result = assemble_revise(run_dir, seam)
    assert result.exit_code == 0, result.output
    data = payload(result)
    assert (data["step"], data["subject"], data["ids"]) == (
        "revise",
        "draft-2",
        ["L1", "L4"],
    )
    assert data["input"] == str(run_dir / "revise-input.json")
    assert [a["model"] for a in data["agents"]][0] == "gpt-6.1-sol"
    assert data["brief"] == str(run_dir / "briefs" / "assembler-brief.md")
    text = (run_dir / "revise-input.json").read_text(encoding="utf-8")
    assert secret not in text and secret not in result.output
    body = json.loads(text)
    assert list(body)[0] == "schema" and body["schema"] == "handoff-revise-input/1"
    assert body["ids"] == ["L1", "L4"]
    assert [f["id"] for f in body["findings"]] == ["L1", "L4"]
    assert body["findings"][0]["anchor"] == "the passage of finding 1 in the draft"
    assert body["draft"] == {
        "name": "draft-1.md",
        "text": "## Goal and current status\n- x\n",
    }
    assert "## Fix map" in body["instruction"] and "fixmap-v1" in body["instruction"]
    assert (
        load(run_dir).state == "revising"
        and mode_of(run_dir / "revise-input.json") == 0o600
    )


def test_revise_refuses_a_wrong_state_a_missing_ledger_and_no_open_row(tmp_path, seam):
    wrong = revising_run(tmp_path, [row(1, True, "open")], state=False)
    assert assemble_revise(wrong, seam).exit_code == 2
    other = tmp_path / "b"
    other.mkdir()
    assert assemble_revise(revising_run(other, None), seam).exit_code == 2
    third = tmp_path / "c"
    third.mkdir()
    done = revising_run(third, [row(1, True, "resolved"), row(2, False, "open")])
    assert assemble_revise(done, seam).exit_code == 2
    assert not (done / "revise-input.json").exists()


# ---- publish --abort -----------------------------------------------------------------


def test_abort_prints_the_failure_line_and_exits_with_the_given_code():
    result = invoke("publish", "--abort", "--code", "3", "--reason", "prefix_changed")
    assert result.exit_code == 3
    line = result.stdout.strip()
    assert re.match(FAILURE, line), line
    assert line == (
        "handoff: failed code=3 reason=prefix_changed output_unchanged=unknown "
        "run=none diagnostic=none"
    )


def test_abort_sets_the_run_failed(tmp_path):
    _, out, run_dir = prepare_log(tmp_path, small_records())
    state = load(run_dir)
    result = invoke(
        "publish", "--abort", "--code", "2", "--reason", "internal_usage",
        "--run", str(run_dir),
    )  # fmt: skip
    assert result.exit_code == 2
    assert result.stdout.strip() == (
        f"handoff: failed code=2 reason=internal_usage output_unchanged=true "
        f"run={state.run_id} diagnostic=none"
    )
    assert load(run_dir).state == "failed" and not out.exists()


def test_abort_from_a_reviewed_run_goes_through_publishing_to_failed(tmp_path):
    _, _, run_dir = prepare_log(tmp_path, small_records())
    to_state(run_dir, "mapping", "assembling", "reviewing", "reviewed")
    result = invoke(
        "publish", "--abort", "--code", "7", "--reason", "out_changed",
        "--run", str(run_dir),
    )  # fmt: skip
    assert result.exit_code == 7 and load(run_dir).state == "failed"


def test_abort_from_a_revising_run_goes_through_reviewing_to_failed(tmp_path):
    _, _, run_dir = prepare_log(tmp_path, small_records())
    to_state(run_dir, "mapping", "assembling", "reviewing", "revising")
    result = invoke(
        "publish", "--abort", "--code", "2", "--reason", "internal_usage",
        "--run", str(run_dir),
    )  # fmt: skip
    assert result.exit_code == 2 and load(run_dir).state == "failed"


def test_abort_says_output_changed_when_out_is_not_as_prepare_saw_it(tmp_path):
    _, out, run_dir = prepare_log(tmp_path, small_records())
    out.write_text("written after prepare\n", encoding="utf-8")
    result = invoke(
        "publish", "--abort", "--code", "7", "--reason", "out_changed",
        "--run", str(run_dir),
    )  # fmt: skip
    assert "output_unchanged=false" in result.stdout
    again = invoke("publish", "--run", str(run_dir))  # the run is failed now
    assert again.exit_code == 2 and "output_unchanged=false" in again.stdout


def test_abort_still_prints_its_line_when_the_run_state_forbids_failed(tmp_path):
    _, _, run_dir = prepare_log(tmp_path, small_records())
    to_state(run_dir, "mapping", "assembling", "degraded")
    result = invoke(
        "publish",
        "--abort",
        "--code",
        "5",
        "--reason",
        "degraded",
        "--run",
        str(run_dir),
    )
    assert result.exit_code == 5 and re.match(FAILURE, result.stdout.strip())
    assert load(run_dir).state == "degraded"
    missing = invoke(
        "publish", "--abort", "--code", "2", "--reason", "internal_usage",
        "--run", str(tmp_path / "none"),
    )  # fmt: skip
    assert missing.exit_code == 2 and "run=none" in missing.stdout


@pytest.mark.parametrize(
    "args",
    [
        ["--abort"],
        ["--abort", "--code", "3"],
        ["--abort", "--reason", "degraded"],
        ["--abort", "--code", "9", "--reason", "degraded"],
        ["--abort", "--code", "3", "--reason", "not_a_reason"],
        [],
        ["--code", "3", "--reason", "degraded"],
    ],
)
def test_publish_misuse_is_a_usage_error_with_no_line(args):
    result = invoke("publish", *args)
    assert result.exit_code == 2 and "handoff: " not in result.stdout


# ---- publish --run ----------------------------------------------------------------------


def model_draft(run_dir: Path, *, drop_citation: bool = False) -> str:
    """The nine model sections: every critical fact in the first, a bullet in the rest."""
    facts = json.loads((run_dir / "facts.json").read_text(encoding="utf-8"))
    lines: list[str] = []
    for section in contract.MODEL_SECTIONS:
        lines.append(section.heading)
        if section.heading == "## Goal and current status":
            for fact in facts["critical"]:
                text = " ".join(fact["text"].split())
                cite = "" if drop_citation else f" [L{fact['ln']}]"
                lines.append(f"- {text} (observed){cite}")
        elif section.heading == contract.STANDING_HEADING:
            lines.append("- none (unknown) [L1-7]")
        else:
            lines.append("- nothing noted (unknown) [L1-7]")
    return "\n".join(lines) + "\n"


LENSES = [
    {"reviewer_id": f"r{i}", "requested_model": f"m{i}", "lens": lens,
     "completion": "complete"}
    for i, lens in enumerate(("support", "coverage", "operations"), 1)
]  # fmt: skip


def reviewed_run(
    tmp_path: Path, *, drop_citation: bool = False, old: bytes | None = None
):
    out = tmp_path / "out" / "handoff.md"
    if old is not None:
        out.parent.mkdir()
        out.write_bytes(old)
    log, out, run_dir = prepare_log(tmp_path, small_records())
    (run_dir / "draft-1.md").write_text(
        model_draft(run_dir, drop_citation=drop_citation), encoding="utf-8"
    )

    def finish(state) -> None:
        state.chunks[0]["state"] = "accepted"
        state.rounds = [
            {
                "n": 1,
                "reviewers": LENSES,
                "verdict": {"decision": "PASS", "blocking_ids": []},
            }
        ]
        for name in ("mapping", "assembling", "reviewing", "reviewed"):
            transition(state, name)

    edit_state(run_dir, finish)
    return log, out, run_dir


def test_publish_writes_out_and_prints_the_result_line_with_the_path_last(tmp_path):
    _, out, run_dir = reviewed_run(tmp_path)
    result = invoke("publish", "--run", str(run_dir))
    assert result.exit_code == 0, result.output
    run_id = load(run_dir).run_id
    first, last = result.stdout.strip().splitlines()
    assert first == f"handoff: success status=COMPLETE reused=false run={run_id}"
    assert last == str(out) and Path(last).is_absolute()
    text = out.read_text(encoding="utf-8")
    assert text.splitlines()[0] == "status: COMPLETE"
    assert (
        contract.check(
            text,
            json.loads((run_dir / "facts.json").read_text(encoding="utf-8")),
            7,
            json.loads((run_dir / "facts.json").read_text(encoding="utf-8"))[
                "critical"
            ],
            "final",
        )
        == []
    )
    done = load(run_dir)
    assert (done.state, done.status) == ("published", "COMPLETE")


def test_publish_prefers_the_revised_draft(tmp_path):
    _, out, run_dir = reviewed_run(tmp_path)
    revised = model_draft(run_dir).replace("nothing noted", "second draft marker", 1)
    (run_dir / "draft-2.md").write_text(revised, encoding="utf-8")
    assert invoke("publish", "--run", str(run_dir)).exit_code == 0
    assert "second draft marker" in out.read_text(encoding="utf-8")


def test_publish_ends_degraded_with_exit_5_when_the_final_check_fails(tmp_path):
    old = b"older handoff\n"
    _, out, run_dir = reviewed_run(tmp_path, drop_citation=True, old=old)
    result = invoke("publish", "--run", str(run_dir))
    assert result.exit_code == 5
    path = run_dir / "degraded-handoff.md"
    assert result.stdout.strip() == (
        f"handoff: failed code=5 reason=degraded output_unchanged=true "
        f"run={load(run_dir).run_id} diagnostic={path}"
    )
    assert out.read_bytes() == old and path.is_file()
    assert load(run_dir).state == "degraded"


def test_publish_on_a_run_already_degraded_prints_exit_5_with_its_document(tmp_path):
    _, out, run_dir = prepare_log(tmp_path, small_records())
    to_state(run_dir, "mapping", "assembling")
    assert invoke("fallback", "--run", str(run_dir), "--for", "document").exit_code == 0
    result = invoke("publish", "--run", str(run_dir))
    assert result.exit_code == 5 and not out.exists()
    assert result.stdout.strip().endswith(
        f"diagnostic={run_dir / 'degraded-handoff.md'}"
    )
    assert "reason=degraded output_unchanged=true" in result.stdout


def test_publish_exits_3_when_the_covered_prefix_changed(tmp_path):
    old = b"older handoff\n"
    log, out, run_dir = reviewed_run(tmp_path, old=old)
    data = log.read_bytes()
    log.write_bytes(b"X" + data[1:])
    result = invoke("publish", "--run", str(run_dir))
    assert result.exit_code == 3 and "reason=prefix_changed" in result.stdout
    assert out.read_bytes() == old and load(run_dir).state == "failed"


def test_publish_refuses_a_run_that_has_not_finished_review(tmp_path):
    _, out, run_dir = prepare_log(tmp_path, small_records())
    (run_dir / "draft-1.md").write_text(model_draft(run_dir), encoding="utf-8")
    result = invoke("publish", "--run", str(run_dir))
    assert result.exit_code == 2
    assert (
        f"reason=internal_usage output_unchanged=true run={load(run_dir).run_id}"
        in (result.stdout)
    )
    assert not out.exists() and load(run_dir).state == "prepared"
    gone = invoke("publish", "--run", str(tmp_path / "none"))
    assert gone.exit_code == 2 and "run=none" in gone.stdout


def test_publish_without_a_draft_is_refused(tmp_path):
    _, out, run_dir = reviewed_run(tmp_path)
    (run_dir / "draft-1.md").unlink()
    result = invoke("publish", "--run", str(run_dir))
    assert result.exit_code == 2 and not out.exists()


def test_publish_documents_that_its_status_is_valid_only_after_the_last_round():
    assert "last review round" in (handoff_cmd.publish_cmd.help or "")


def test_the_files_the_assembler_reads_have_no_line_it_cannot_page():
    """``Read`` pages by lines: a whole document on one line cannot be read."""
    items = [{"text": "x" * 900, "ln": n} for n in range(1, 101)]
    draft = assemble_mod.build_draft_input(
        run_id="r",
        frozen_lines=100,
        chunks=[{"id": "c01", "ln_start": 1, "ln_end": 100}],
        summaries={"c01": {"decisions": items}},
        skeleton=None,
        facts={},
        frozen=[],
        cap=50_000,
    )
    revise = assemble_mod.build_revise_input(
        run_id="r",
        draft_name="draft-1.md",
        draft_text="a draft line\n",
        rows=[
            {"lid": f"L{n}", "status": "open", "claim": "y" * 900}
            for n in range(1, 101)
        ],
    )
    assert len(draft) <= 50_000
    for text in (draft, revise):
        assert len(text) > 40_000 and max(map(len, text.splitlines())) < 1_200
