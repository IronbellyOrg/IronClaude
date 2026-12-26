"""Tests for the roles, route proof, briefs and reuse parts of /sc:handoff ``prepare``.

Every log is synthetic and lives under tmp_path. The roles file, the agents folder and
the briefs folder reach ``prepare`` only through the click context object. Nothing here
calls a model or the network.
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
import os
import stat
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

import superclaude
from superclaude.cli.review import handoff_cmd, panel
from superclaude.cli.review.handoff import chunking, contract
from superclaude.cli.review.handoff.roles import agent_name, load_roles, route_ok
from superclaude.cli.review.handoff.runstate import load, save, transition
from superclaude.cli.review.handoff_cmd import HandoffSeam, command

DATA = Path(handoff_cmd.__file__).parent / "data"
PACKAGE_REFS = Path(superclaude.__file__).parent.joinpath(
    "skills", "sc-handoff-protocol", "refs"
)
BRIEFS = (
    "chunk-brief.md",
    "assembler-brief.md",
    "reviewer-brief.md",
    "output-contract.md",
)
SEAT_MODELS = (  # every seat model; gpt-6.1-terra is eval-only and stays unproven
    "claude-haiku-5-5",
    "muse-ember-1.1",
    "muse-wonder-1.0",
    "muse-spark-1.3",
    "gpt-6-luna",
    "gpt-6.1-sol",
    "grok-4.7",
)
MINIMUM = ("gpt-6.1-sol", "claude-haiku-5-5", "muse-wonder-1.0", "muse-ember-1.1")


@pytest.fixture(autouse=True)
def gateway(tmp_path, monkeypatch):
    """A gateway environment, and a HOME that is never the real one."""
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_ENV", "gateway")
    monkeypatch.delenv("T3Model01", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path / "home"))


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    """One second per call, so two runs of one test never share a run id."""
    ticks = itertools.count()

    class Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime(2026, 12, 23, tzinfo=tz or timezone.utc) + timedelta(
                seconds=next(ticks)
            )

    monkeypatch.setattr(handoff_cmd, "datetime", Clock)


# ---- fixtures of the context object ------------------------------------------


def write_roles(path: Path, proven=SEAT_MODELS, budget: dict | None = None) -> Path:
    raw = json.loads((DATA / "handoff-roles.default.json").read_text(encoding="utf-8"))
    raw["budget"].update(budget or {})
    for mid, entry in raw["models"].items():
        passed = mid in proven
        entry["route_proof"] = {
            "passed": passed,
            "calls": 3 if passed else 0,
            "probe_id": "probe-1" if passed else None,
            "date": "2026-12-23" if passed else None,
        }
    path.write_text(json.dumps(raw), encoding="utf-8")
    return path


def make_agents(folder: Path, models=SEAT_MODELS) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    for model in models:
        (folder / f"{agent_name(model)}.md").write_text("agent\n", encoding="utf-8")
    return folder


def make_briefs(folder: Path, skip: str = "") -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    for name in BRIEFS:
        if name != skip:
            (folder / name).write_bytes(f"# {name}\r\nbrief bytes\n".encode())
    return folder


def make_seam(
    tmp_path: Path, proven=SEAT_MODELS, *, budget=None, skip_brief: str = ""
) -> HandoffSeam:
    base = tmp_path / "seam"
    base.mkdir(exist_ok=True)
    return HandoffSeam(
        roles_file=write_roles(base / "roles.json", proven, budget),
        agents_dir=make_agents(base / "agents"),
        briefs_dir=make_briefs(base / "briefs", skip_brief),
    )


def jl(*records: dict) -> str:
    return "".join(json.dumps(r) + "\n" for r in records)


def human(text: str) -> dict:
    return {"type": "user", "message": {"role": "user", "content": text}}


def make_log(tmp_path: Path, lines: int = 3, width: int = 0) -> Path:
    path = tmp_path / "session.jsonl"
    records = [human(f"step {i} " + "x" * width) for i in range(lines)]
    path.write_text(jl(*records), encoding="utf-8")
    return path


def prepare(tmp_path: Path, seam, out: Path | None = None, *extra: str):
    log = tmp_path / "session.jsonl"
    if not log.exists():
        make_log(tmp_path)
    out = out or tmp_path / "out" / "handoff.md"
    args = ["prepare", "--log", str(log), "--output", str(out), *extra]
    return CliRunner().invoke(command, args, obj=seam)


def ok(result) -> dict:
    assert result.exit_code == 0, result.output
    return json.loads(result.stdout)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def runs(tmp_path: Path) -> list[Path]:
    root = tmp_path / "out" / ".handoff-runs"
    return sorted(root.iterdir()) if root.exists() else []


def assert_refused(tmp_path: Path, result, code: int, reason: str) -> None:
    """The failure line, no run folder, OUT as it was."""
    assert result.exit_code == code, result.output
    assert result.stdout.strip() == (
        f"handoff: failed code={code} reason={reason} "
        "output_unchanged=true run=none diagnostic=none"
    )
    assert not (tmp_path / "out" / ".handoff-runs").exists()


def laddered(data: dict) -> set[str]:
    return {a["model"] for ladder in data["agents"].values() for a in ladder}


# ---- environment -------------------------------------------------------------


@pytest.mark.parametrize(
    ("review_env", "t3"), [(None, None), ("anthropic-only", "set")]
)
def test_prepare_outside_the_gateway_exits_6(tmp_path, monkeypatch, review_env, t3):
    monkeypatch.delenv("SUPERCLAUDE_REVIEW_ENV")
    if review_env:
        monkeypatch.setenv("SUPERCLAUDE_REVIEW_ENV", review_env)
    if t3:
        monkeypatch.setenv("T3Model01", t3)
    result = prepare(tmp_path, make_seam(tmp_path))
    assert_refused(tmp_path, result, 6, "env_not_gateway")


def test_the_gateway_variable_alone_is_enough(tmp_path, monkeypatch):
    monkeypatch.delenv("SUPERCLAUDE_REVIEW_ENV")
    monkeypatch.setenv("T3Model01", "set")
    ok(prepare(tmp_path, make_seam(tmp_path)))


# ---- route proof -------------------------------------------------------------


@pytest.mark.parametrize(
    "proven",
    [
        (),
        tuple(m for m in SEAT_MODELS if m != "gpt-6.1-sol"),  # first assembler model
        ("gpt-6.1-sol", "muse-spark-1.3", "grok-4.7"),  # no summarizer
        ("gpt-6.1-sol", "claude-haiku-5-5", "grok-4.7"),  # no ra
        ("gpt-6.1-sol", "claude-haiku-5-5", "muse-wonder-1.0"),  # one rb
    ],
)
def test_below_the_release_minimum_exits_6_and_leaves_out(tmp_path, proven):
    out = tmp_path / "out" / "handoff.md"
    out.parent.mkdir()
    out.write_bytes(b"older handoff\n")
    result = prepare(tmp_path, make_seam(tmp_path, proven))
    assert_refused(tmp_path, result, 6, "route_unproven")
    assert out.read_bytes() == b"older handoff\n"


def test_an_unproven_eval_only_model_does_not_matter(tmp_path):
    data = ok(prepare(tmp_path, make_seam(tmp_path, SEAT_MODELS)))
    assert laddered(data) == set(SEAT_MODELS)  # gpt-6.1-terra is unproven


def test_unproven_models_are_skipped_from_every_ladder(tmp_path):
    data = ok(prepare(tmp_path, make_seam(tmp_path, MINIMUM)))
    assert data["agents"] == {
        seat: [{"model": m, "agent": agent_name(m)} for m in models]
        for seat, models in {
            "summarizer": ["claude-haiku-5-5", "muse-ember-1.1", "muse-wonder-1.0"],
            "assembler": ["gpt-6.1-sol", "muse-wonder-1.0"],
            "reviewer_ra": ["muse-wonder-1.0"],
            "reviewer_rb": ["claude-haiku-5-5", "muse-ember-1.1"],
        }.items()
    }
    tiers = json.loads(
        (Path(data["run_dir"]) / "tiers.json").read_text(encoding="utf-8")
    )
    tier4 = tiers["aliases"]["tier4"]["models"]
    assert tier4 == ["claude-haiku-5-5", "muse-ember-1.1"]


def test_one_failed_fallback_seat_succeeds_on_the_remaining_ladder(tmp_path):
    proven = tuple(m for m in SEAT_MODELS if m != "muse-spark-1.3")
    data = ok(prepare(tmp_path, make_seam(tmp_path, proven)))
    assert laddered(data) == set(proven)


def test_the_roles_fixture_ignores_the_committed_route_proof(tmp_path, monkeypatch):
    name = "handoff-roles.default.json"
    raw = json.loads((DATA / name).read_text(encoding="utf-8"))
    for entry in raw["models"].values():
        entry["route_proof"]["passed"] = True
    (tmp_path / name).write_text(json.dumps(raw), encoding="utf-8")
    monkeypatch.setitem(globals(), "DATA", tmp_path)
    roles = load_roles(write_roles(tmp_path / "roles.json", MINIMUM))
    assert {m for m in roles.models if route_ok(roles, m)} == set(MINIMUM)


# ---- agent files -------------------------------------------------------------


def test_a_missing_agent_file_of_a_ladder_model_exits_6(tmp_path):
    seam = make_seam(tmp_path)
    (seam.agents_dir / f"{agent_name('gpt-6-luna')}.md").unlink()
    assert_refused(tmp_path, prepare(tmp_path, seam), 6, "route_unproven")


def test_agent_files_are_found_at_home_or_in_the_project(tmp_path, monkeypatch):
    seam = make_seam(tmp_path)
    seam = HandoffSeam(roles_file=seam.roles_file, briefs_dir=seam.briefs_dir)
    project = tmp_path / "project"
    home = make_agents(tmp_path / "home" / ".claude" / "agents", SEAT_MODELS[:3])
    local = make_agents(project / ".claude" / "agents", SEAT_MODELS[3:])
    monkeypatch.chdir(project)
    ok(prepare(tmp_path, seam, tmp_path / "first" / "h.md"))
    (local / f"{agent_name(SEAT_MODELS[3])}.md").unlink()
    assert_refused(tmp_path, prepare(tmp_path, seam), 6, "route_unproven")
    make_agents(home, SEAT_MODELS[3:4])
    ok(prepare(tmp_path, seam))


# ---- briefs and roles file ---------------------------------------------------


@pytest.mark.parametrize("name", BRIEFS)
def test_a_missing_brief_exits_2(tmp_path, name):
    result = prepare(tmp_path, make_seam(tmp_path, skip_brief=name))
    assert_refused(tmp_path, result, 2, "internal_usage")


@pytest.mark.parametrize("content", [None, "{}", "not json"])
def test_a_bad_roles_file_exits_2(tmp_path, content):
    seam = make_seam(tmp_path)
    if content is None:
        seam.roles_file.unlink()
    else:
        seam.roles_file.write_text(content, encoding="utf-8")
    assert_refused(tmp_path, prepare(tmp_path, seam), 2, "internal_usage")


def test_briefs_are_copied_into_the_run_folder_and_hashed(tmp_path):
    seam = make_seam(tmp_path)
    data = ok(prepare(tmp_path, seam))
    run_dir = Path(data["run_dir"])
    assert data["briefs"] == {n: str(run_dir / "briefs" / n) for n in BRIEFS}
    for name, path in data["briefs"].items():
        assert Path(path).read_bytes() == (seam.briefs_dir / name).read_bytes()
        assert stat.S_IMODE(os.stat(path).st_mode) == 0o600
    assert stat.S_IMODE(os.stat(run_dir / "briefs").st_mode) == 0o700
    assert load(run_dir).briefs == {n: sha(seam.briefs_dir / n) for n in BRIEFS}


def test_the_assemble_brief_is_the_copy_in_the_run_folder(tmp_path):
    seam = make_seam(tmp_path)
    run_dir = Path(ok(prepare(tmp_path, seam))["run_dir"])
    state = load(run_dir)
    (run_dir / "summaries").mkdir(mode=0o700)
    for chunk in state.chunks:
        summary = {"schema": "chunk-summary/1", "source": "model", "uncovered": []}
        (run_dir / "summaries" / f"{chunk['id']}.json").write_text(
            json.dumps(summary), encoding="utf-8"
        )
    transition(state, "mapping")
    save(run_dir, state)
    args = ["assemble", "--run", str(run_dir), "--step", "draft"]
    data = ok(CliRunner().invoke(command, args, obj=seam))
    assert data["brief"] == str(run_dir / "briefs" / "assembler-brief.md")
    assert data["brief_sha256"] == sha(seam.briefs_dir / "assembler-brief.md")
    assert sha(Path(data["brief"])) == data["brief_sha256"]


@pytest.mark.skipif(
    not PACKAGE_REFS.is_dir(),
    reason="the refs folder of the sc-handoff-protocol skill is not written yet",
)
def test_the_run_folder_briefs_equal_the_packaged_bytes(tmp_path):
    seam = make_seam(tmp_path)
    seam = HandoffSeam(roles_file=seam.roles_file, agents_dir=seam.agents_dir)
    data = ok(prepare(tmp_path, seam))
    for name, path in data["briefs"].items():
        assert Path(path).read_bytes() == (PACKAGE_REFS / name).read_bytes()


# ---- what run.json records ---------------------------------------------------


def test_the_run_state_holds_the_hashes_and_the_content_keys(tmp_path):
    seam = make_seam(tmp_path)
    run_dir = Path(ok(prepare(tmp_path, seam))["run_dir"])
    state = load(run_dir)
    assert state.roles_sha256 == sha(seam.roles_file)
    assert state.tiers_sha256 == sha(run_dir / "tiers.json")
    assert state.template_sha256 == panel.sha256_json(
        panel.load_panel("@handoff-review")
    )
    assert len(state.policy_sha256) == 64
    plan = chunking.plan(chunking.load_lines(run_dir / "frozen.jsonl"))
    assert state.chunks[0]["content_key"] == chunking.content_key(
        plan.chunks[0],
        state.briefs["chunk-brief.md"],
        "claude-haiku-5-5",
        state.policy_sha256,
    )


def test_the_budget_of_the_roles_file_is_used(tmp_path):
    data = ok(prepare(tmp_path, make_seam(tmp_path, budget={"wall_s": 3000})))
    assert data["budget"]["wall_s"] == 3000 and data["n_max"] == 30


# ---- chunk and page files ----------------------------------------------------


def test_every_chunk_has_its_text_and_page_files(tmp_path):
    make_log(tmp_path, lines=12, width=250)
    seam = make_seam(tmp_path, budget={"chunk_chars": 1000, "page_chars": 400})
    data = ok(prepare(tmp_path, seam))
    run_dir = Path(data["run_dir"])
    meta = json.loads((run_dir / "chunks.json").read_text(encoding="utf-8"))["chunks"]
    assert len(data["chunk_files"]) == len(meta) > 1
    named: set[str] = set()
    for chunk, files in zip(meta, data["chunk_files"], strict=True):
        assert (files["id"], files["ln_start"], files["ln_end"]) == (
            chunk["id"],
            chunk["ln_start"],
            chunk["ln_end"],
        )
        assert files["text"] == str(run_dir / "chunks" / f"{chunk['id']}.txt")
        assert sha(Path(files["text"])) == chunk["sha256"]
        assert files["pages"] == [
            str(run_dir / "chunks" / f"{chunk['id']}.p{k}.txt")
            for k in range(1, len(chunk["pages"]) + 1)
        ]
        pages = [Path(p).read_text(encoding="utf-8") for p in files["pages"]]
        assert "".join(pages) == Path(files["text"]).read_text(encoding="utf-8")
        assert [len(p) for p in pages] == [p["chars"] for p in chunk["pages"]]
        named |= {files["text"], *files["pages"]}
    assert max(len(c["pages"]) for c in meta) > 1
    assert {str(p) for p in (run_dir / "chunks").iterdir()} == named
    assert all(stat.S_IMODE(os.stat(p).st_mode) == 0o600 for p in named)
    assert stat.S_IMODE(os.stat(run_dir / "chunks").st_mode) == 0o700


def test_a_failure_after_the_run_folder_leaves_no_run_folder(tmp_path, monkeypatch):
    def boom(*args, **kwargs):
        raise OSError("disk")

    monkeypatch.setattr(handoff_cmd.chunking, "write_waves", boom)
    result = prepare(tmp_path, make_seam(tmp_path))
    assert_refused(tmp_path, result, 2, "internal_usage")
    assert not (tmp_path / "out").exists()


# ---- reuse -------------------------------------------------------------------


def publish_run_of(run_dir: Path, seam) -> Path:
    """Give the prepared run a good first draft and review, then run ``publish``."""
    facts = json.loads((run_dir / "facts.json").read_text(encoding="utf-8"))
    state = load(run_dir)
    last = state.source["frozen_lines"]
    lines: list[str] = []
    for section in contract.MODEL_SECTIONS:
        lines.append(section.heading)
        if section.heading == "## Goal and current status":
            for fact in facts["critical"]:
                text = " ".join(fact["text"].split())
                lines.append(f"- {text} (observed) [L{fact['ln']}]")
        elif section.heading == contract.STANDING_HEADING:
            lines.append(f"- none (unknown) [L1-{last}]")
        else:
            lines.append(f"- nothing noted (unknown) [L1-{last}]")
    (run_dir / "draft-1.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    for chunk in state.chunks:
        chunk["state"] = "accepted"
    state.rounds = [
        {
            "n": 1,
            "reviewers": [
                {
                    "reviewer_id": f"r{i}",
                    "requested_model": f"m{i}",
                    "lens": lens,
                    "completion": "complete",
                }
                for i, lens in enumerate(("support", "coverage", "operations"), 1)
            ],
            "verdict": {"decision": "PASS", "blocking_ids": []},
        }
    ]
    for name in ("mapping", "assembling", "reviewing", "reviewed"):
        transition(state, name)
    save(run_dir, state)
    result = CliRunner().invoke(command, ["publish", "--run", str(run_dir)], obj=seam)
    assert result.exit_code == 0, result.output
    return Path(state.out)


def published(tmp_path: Path) -> tuple[HandoffSeam, Path, Path]:
    seam = make_seam(tmp_path)
    run_dir = Path(ok(prepare(tmp_path, seam))["run_dir"])
    return seam, run_dir, publish_run_of(run_dir, seam)


def test_an_unchanged_published_run_is_reused(tmp_path):
    seam, run_dir, out = published(tmp_path)
    before, text = load(run_dir), out.read_bytes()
    data = ok(prepare(tmp_path, seam))
    assert list(data)[0] == "schema"
    assert (data["reused"], data["run_dir"], data["run_id"]) == (
        True,
        str(run_dir),
        before.run_id,
    )
    assert (data["state"], data["status"]) == ("published", "COMPLETE")
    assert data["result"].splitlines() == [
        f"handoff: success status=COMPLETE reused=true run={before.run_id}",
        str(out),
    ]
    assert runs(tmp_path) == [run_dir]
    assert load(run_dir) == before and out.read_bytes() == text


def test_an_edited_out_exits_7(tmp_path):
    seam, run_dir, out = published(tmp_path)
    out.write_text("edited by a person\n", encoding="utf-8")
    result = prepare(tmp_path, seam)
    assert result.exit_code == 7, result.output
    assert result.stdout.strip() == (
        "handoff: failed code=7 reason=out_edited output_unchanged=true "
        f"run={load(run_dir).run_id} diagnostic=none"
    )
    assert runs(tmp_path) == [run_dir]
    assert out.read_text(encoding="utf-8") == "edited by a person\n"


def test_a_deleted_out_makes_a_new_run(tmp_path):
    seam, run_dir, out = published(tmp_path)
    out.unlink()
    data = ok(prepare(tmp_path, seam))
    assert data["reused"] is False and data["run_dir"] != str(run_dir)


def test_a_changed_policy_makes_a_new_run(tmp_path):
    seam, run_dir, _ = published(tmp_path)
    (seam.briefs_dir / "reviewer-brief.md").write_bytes(b"new brief\n")
    data = ok(prepare(tmp_path, seam))
    assert data["reused"] is False and len(runs(tmp_path)) == 2


def test_only_the_newest_published_run_of_out_counts(tmp_path):
    seam, first, out = published(tmp_path)
    make_log(tmp_path, lines=5)  # the log grew
    second = Path(ok(prepare(tmp_path, seam))["run_dir"])
    assert second != first
    publish_run_of(second, seam)
    assert ok(prepare(tmp_path, seam))["run_dir"] == str(second)
    make_log(tmp_path, lines=3)  # the first log again: OUT holds the second output
    data = ok(prepare(tmp_path, seam))
    assert data["reused"] is False and len(runs(tmp_path)) == 3


def test_another_out_in_a_shared_run_root_is_not_reused(tmp_path):
    seam = make_seam(tmp_path)
    root = ("--run-root", str(tmp_path / "root"))
    a, b = tmp_path / "a" / "h.md", tmp_path / "b" / "h.md"
    run_dir = Path(ok(prepare(tmp_path, seam, a, *root))["run_dir"])
    publish_run_of(run_dir, seam)
    assert ok(prepare(tmp_path, seam, b, *root))["reused"] is False
    assert ok(prepare(tmp_path, seam, a, *root))["reused"] is True


# ---- the test seam -----------------------------------------------------------


def test_no_option_flag_or_variable_names_the_fixtures():
    params = command.commands["prepare"].params
    assert {p.name for p in params} == {"log", "output", "run_root"}
    assert all(p.envvar is None for p in params)
    tree = ast.parse(Path(handoff_cmd.__file__).read_text(encoding="utf-8"))
    used = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
    used |= {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    assert not used & {"environ", "getenv"}
