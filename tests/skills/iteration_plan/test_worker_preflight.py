"""The worker verb and its guard preflight (design section 8): the preflight stops, the pointer files, the wave-start snapshot,
the wave-end filled-stub check, replacement once, install-folder hashes and take-over. HOME points at a temporary home."""

import json
import os
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

import iterplan  # noqa: E402
import pytest
from lib import state, tables, workers  # noqa: E402

REPO = Path(__file__).resolve().parents[3]
SKILL = REPO / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
AGENT_SRC = REPO / "src" / "superclaude" / "agents" / "iterplan-worker.md"
GUARD_SRC = (
    REPO / "src" / "superclaude" / "hooks" / "scripts" / "iterplan-worker-guard.sh"
)
NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
STUB = "Status: incomplete\n# Cards, batch 1\n\n## WEB-12\nfit: {{RF_PLACEHOLDER:fit}}\nwhy: <!-- fill -->\n\nend of batch\n"
FILLED = "Status: incomplete\n# Cards, batch 1\n\n## WEB-12\nfit: small\nwhy: one line\nin two\n\nend of batch\n"


class Setup:
    def __init__(self, base: Path):
        self.base = base
        self.home = base / "home"
        self.root = base / "checkout"
        self.root.mkdir()
        (self.home / ".claude" / "hooks").mkdir(parents=True)
        (self.home / ".claude" / "agents").mkdir(parents=True)
        shutil.copy(
            GUARD_SRC, self.home / ".claude" / "hooks" / "iterplan-worker-guard.sh"
        )
        (self.home / ".claude" / "hooks" / "iterplan-worker-guard.sh").chmod(0o755)
        shutil.copy(AGENT_SRC, self.user_agent)
        self.team = base / "team.json"
        self.team.write_text('{"organization": "sample-org"}\n')
        self.run = state.create_run(base / "runs", "Iteration 4", NOW, "s1")
        self.run.p("config.lock.json").write_text(self.team.read_text())
        self.run.p("facts.json").write_text(
            json.dumps({"config": {"path": str(self.team), "pointer": None}})
        )
        for rel, text in (
            ("cards/batch-01.md", STUB),
            ("cards/batch-02.md", STUB),
            ("inputs/WEB-12.md", "# issue\n"),
            ("prompts/p1.md", "prompt one\n"),
            ("prompts/p2.md", "prompt two\n"),
            ("prompts/p1b.md", "prompt one again\n"),
        ):
            self.write(rel, text)

    @property
    def user_agent(self):
        return self.home / ".claude" / "agents" / "iterplan-worker.md"

    def write(self, rel, text):
        p = self.run.p(rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def drive(self, capsys, *argv, session="s1"):
        code = iterplan.main([*argv, "--run", str(self.run.path), "--session", session])
        out = capsys.readouterr().out
        lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
        assert len(lines) == 1, out
        return code, lines[0]

    def start(
        self,
        capsys,
        wid="w1",
        wave="2",
        prompt="prompts/p1.md",
        stubs=("cards/batch-01.md",),
        inputs=("inputs/WEB-12.md",),
    ):
        argv = [
            "worker",
            "--id",
            wid,
            "--wave",
            wave,
            "--prompt",
            prompt,
            "--root",
            str(self.root),
        ]
        for s in stubs:
            argv += ["--stub", s]
        for i in inputs:
            argv += ["--input", i]
        return self.drive(capsys, *argv)

    def pointer_dir(self):
        return (
            self.home
            / ".local"
            / "state"
            / "superclaude"
            / "iteration-plan"
            / "pointers"
        )

    def guard_log(self, wid="w1"):
        self.write(
            f"guard/{wid}.log", "2026-12-12T06:00:00Z Read allow x ok agent=A1\n"
        )


@pytest.fixture
def box(tmp_path, monkeypatch):
    b = Setup(tmp_path)
    monkeypatch.setenv("HOME", str(b.home))
    monkeypatch.setattr(state, "utc_now", lambda: NOW)
    return b


def pre(box):
    return workers.preflight(box.root, box.home)


def stops(box, cause_part):
    res = pre(box)
    assert res["run"] is False and cause_part in res["cause"], res
    return res


# ---------------------------------------------------------------- the preflight: each stop beside a passing case
def test_a_user_level_copy_with_no_project_copy_passes(box):
    res = pre(box)
    assert (
        res["run"] is True
        and res["copy"] == "user"
        and res["cause"] is None
        and res["agent"] == str(box.user_agent)
    )


def test_a_byte_identical_project_copy_passes_and_a_differing_one_stops(box):
    project = box.root / ".claude" / "agents" / "iterplan-worker.md"
    project.parent.mkdir(parents=True)
    shutil.copy(box.user_agent, project)
    assert pre(box)["copy"] == "project"
    project.write_text(project.read_text() + "\nan extra line\n")
    stops(box, "differs from the user-level file")


def test_a_project_copy_that_matches_only_a_copy_inside_the_checkout_stops(box):
    # a contributor can commit a project copy and a source copy with the same bytes: neither is a trust anchor, only the
    # installed user-level agent is
    shipped = box.root / "src" / ("super" + "claude") / "agents"
    shipped.mkdir(parents=True)
    shutil.copy(AGENT_SRC, shipped / "iterplan-worker.md")
    project = box.root / ".claude" / "agents" / "iterplan-worker.md"
    project.parent.mkdir(parents=True)
    shutil.copy(AGENT_SRC, project)
    box.user_agent.write_text(
        box.user_agent.read_text() + "\nuser edit\n"
    )  # the installed file differs
    stops(box, "differs from the user-level file")
    box.user_agent.unlink()  # no installed file: the two checkout copies do not stand in for it
    stops(box, "not installed as a user-level agent")
    shutil.copy(
        AGENT_SRC, box.user_agent
    )  # paired control: equal to the installed file passes before and after
    assert pre(box)["copy"] == "project"


def test_the_guard_script_absent_or_not_executable_stops(box):
    guard = box.home / ".claude" / "hooks" / "iterplan-worker-guard.sh"
    assert pre(box)["run"]
    guard.chmod(0o644)
    stops(box, "not an executable file")
    guard.unlink()
    stops(box, "not an executable file")


def test_a_missing_tool_stops_and_names_it(box, tmp_path, monkeypatch):
    bindir = tmp_path / "bin"
    bindir.mkdir()
    for tool in ("realpath", "find", "timeout"):
        (bindir / tool).symlink_to(shutil.which(tool))
    monkeypatch.setenv("PATH", str(bindir))
    stops(box, "jq is not on the PATH")
    (bindir / "jq").symlink_to(
        shutil.which("jq", path=os.environ.get("ORIG_PATH")) or "/usr/bin/jq"
    )
    assert pre(box)["run"] is True
    (bindir / "timeout").unlink()
    stops(box, "timeout is not on the PATH")


def test_a_plugin_only_copy_or_no_copy_stops(box):
    box.user_agent.unlink()
    stops(box, "not installed")
    plugin = box.home / ".claude" / "plugins" / "some-plugin" / "agents"
    plugin.mkdir(parents=True)
    shutil.copy(AGENT_SRC, plugin / "iterplan-worker.md")
    stops(box, "only a plugin copy")


@pytest.mark.parametrize(
    "edit,label",
    [
        (
            lambda t: t.replace(
                "tools: Read, Grep, Glob, Edit", "tools: Read, Grep, Glob, Edit, Bash"
            ),
            "Bash added",
        ),
        (
            lambda t: t.replace(
                "tools: Read, Grep, Glob, Edit", "tools: Read, Grep, Glob, Edit, Write"
            ),
            "Write added",
        ),
        (
            lambda t: t.replace(
                "tools: Read, Grep, Glob, Edit", "tools: Read, Grep, Glob"
            ),
            "Edit removed",
        ),
        (
            lambda t: re.sub(r"hooks:\n.*?\n---", "---", t, count=1, flags=re.S),
            "hook block removed",
        ),
        (
            lambda t: t.replace(
                "model: sonnet\n", "model: sonnet\npermissionMode: bypassPermissions\n"
            ),
            "permissionMode added",
        ),
        (
            lambda t: t.replace("model: sonnet\n", "model: sonnet\nmcpServers: x\n"),
            "mcpServers added",
        ),
        (lambda t: t.replace("          onFailure: block\n", ""), "onFailure removed"),
        (
            lambda t: t.replace("model: sonnet\n", "model: sonnet\nmodel: opus\n"),
            "a key twice",
        ),
    ],
)
def test_a_copy_that_does_not_declare_the_guard_stops(box, edit, label):
    assert pre(box)["run"] is True
    box.user_agent.write_text(edit(box.user_agent.read_text()))
    res = pre(box)
    assert res["run"] is False and "exactly the tools" in res["cause"], (label, res)


def test_the_shipped_agent_declares_the_guard_and_the_hook_block_matches_the_file():
    text = AGENT_SRC.read_text()
    assert workers.declares_guard(text)
    head = text.split("---\n")[1].splitlines()
    start = head.index("hooks:")
    assert [
        ln.rstrip() for ln in head[start:] if ln.strip()
    ] == workers.GUARD_HOOKS_BLOCK


# ---------------------------------------------------------------- the worker verb
def test_a_refused_preflight_starts_no_worker_and_names_its_cause(box, capsys):
    (box.home / ".claude" / "hooks" / "iterplan-worker-guard.sh").unlink()
    code, line = box.start(capsys)
    assert code == 4 and "E-ITER-WORKER-STALLED" in line and "guard script" in line
    assert not box.pointer_dir().exists() or not list(box.pointer_dir().iterdir())
    assert not box.run.p("workers.tsv").exists()


def test_a_worker_started_with_a_tilde_run_path_gets_an_absolute_run_dir(box, capsys):
    argv = [
        "worker",
        "--id",
        "w1",
        "--wave",
        "2",
        "--prompt",
        "prompts/p1.md",
        "--root",
        str(box.root),
        "--stub",
        "cards/batch-01.md",
        "--input",
        "inputs/WEB-12.md",
        "--run",
        f"~/../runs/{box.run.id}",  # HOME is <base>/home and the run sits at <base>/runs/<id>
        "--session",
        "s1",
    ]
    code = iterplan.main(argv)
    line = [
        ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")
    ]
    assert code == 0 and len(line) == 1, line
    ptr = json.loads((box.pointer_dir() / f"{box.run.id}-w1.json").read_text())
    assert ptr["run_dir"] == str(box.run.path) and not ptr["run_dir"].startswith("~")
    assert f" dir={box.run.path}" in line[0]


def test_a_worker_gets_a_pointer_file_a_row_and_a_wave_snapshot(box, capsys):
    code, line = box.start(capsys)
    assert code == 0 and "agent_copy=user" in line
    ptr = json.loads((box.pointer_dir() / f"{box.run.id}-w1.json").read_text())
    assert ptr == {
        "run_id": box.run.id,
        "worker_id": "w1",
        "wave": 2,
        "run_dir": str(box.run.path),
        "prompt": "prompts/p1.md",
        "inputs": ["inputs/WEB-12.md"],
        "stubs": ["cards/batch-01.md"],
        "skill_base": str(state.SKILL_BASE),
        "started_at": "2026-12-12T06:00:00Z",
    }
    (row,) = tables.read(box.run.p("workers.tsv"))
    assert (
        row["stub"] == "cards/batch-01.md"
        and row["state"] == "started"
        and row["session_id"] == "s1"
    )
    snap = state.load_state(box.run)["wave_snapshots"]["2"]
    assert (
        "cards/batch-01.md" in snap["files"]
        and "workers.tsv" not in snap["files"]
        and "record.md" not in snap["files"]
    )
    assert state.load_state(box.run)["install"]["baseline"]["agent"]
    assert state.worker_started(box.run, "cards/batch-01.md")


def test_only_worker_waves_stubs_that_exist_and_unique_worker_ids_are_accepted(
    box, capsys
):
    assert box.start(capsys, wave="5")[0] == 2
    assert box.start(capsys, stubs=("cards/missing.md",))[0] == 2
    assert box.start(capsys, wid="bad id")[0] == 2
    assert box.start(capsys, wid="../x")[0] == 2
    assert box.start(capsys, stubs=("../outside.md",))[0] == 2
    assert box.start(capsys)[0] == 0
    assert (
        box.start(
            capsys,
            wid="w2",
            prompt="prompts/p2.md",
            stubs=("cards/batch-02.md",),
            inputs=(),
        )[0]
        == 0
    )  # another worker, another stub


def test_a_second_worker_with_the_same_id_is_refused(box, capsys):
    assert box.start(capsys)[0] == 0
    code, line = box.start(capsys, prompt="prompts/p2.md", stubs=("cards/batch-02.md",))
    assert code == 2 and "already has a pointer" in line


def test_a_filled_stub_passes_and_pointers_and_bindings_are_removed_at_the_wave_end(
    box, capsys
):
    assert box.start(capsys)[0] == 0
    assert (
        box.start(
            capsys,
            wid="w2",
            prompt="prompts/p2.md",
            stubs=("cards/batch-02.md",),
            inputs=(),
        )[0]
        == 0
    )
    (box.pointer_dir() / f"{box.run.id}-w1.binding").write_text(
        "A1\n"
    )  # the guard's binding
    box.write("cards/batch-01.md", FILLED)
    box.write("cards/batch-02.md", FILLED)
    box.guard_log("w1")
    box.guard_log("w2")
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert code == 0 and "filled=2" in line
    assert not list(box.pointer_dir().glob(f"{box.run.id}-*"))
    assert {r["state"] for r in tables.read(box.run.p("workers.tsv"))} == {"filled"}


def test_text_outside_the_fill_markers_changed_fails_the_check(box, capsys):
    box.start(capsys)
    box.write(
        "cards/batch-01.md", FILLED.replace("# Cards, batch 1", "# Cards, batch ONE")
    )
    box.guard_log()
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert code == 1 and "text outside the fill markers changed" in line


def test_a_stub_still_holding_a_marker_is_replaced_once_then_the_wave_stalls(
    box, capsys
):
    box.start(capsys)
    (box.pointer_dir() / f"{box.run.id}-w1.binding").write_text("A1\n")
    box.write("cards/batch-01.md", STUB.replace("{{RF_PLACEHOLDER:fit}}", "small"))
    box.guard_log("w1")
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert code == 1 and "a fill marker is left" in line
    # the replacement needs a new prompt name; the old pointer and binding go, the stub goes back to what the driver wrote
    assert box.start(capsys, wid="w1b", prompt="prompts/p1.md")[0] == 2
    assert box.start(capsys, wid="w1b", prompt="prompts/p1b.md")[0] == 0
    assert (
        not (box.pointer_dir() / f"{box.run.id}-w1.json").exists()
        and not (box.pointer_dir() / f"{box.run.id}-w1.binding").exists()
    )
    assert box.run.p("cards/batch-01.md").read_text() == STUB
    states = {
        (r["worker_id"], r["state"]) for r in tables.read(box.run.p("workers.tsv"))
    }
    assert states == {("w1", "replaced"), ("w1b", "started")}
    box.guard_log("w1b")
    code, line = box.drive(
        capsys, "worker", "--end-check", "--wave", "2"
    )  # the replacement also failed
    assert code == 4 and "E-ITER-WORKER-STALLED" in line and "also failed" in line
    # a second replacement of the same stub is refused
    box.write("prompts/p1c.md", "prompt three\n")
    code, line = box.start(capsys, wid="w1c", prompt="prompts/p1c.md")
    assert code == 4 and "E-ITER-WORKER-STALLED" in line


def test_a_rebuilt_wave_forgets_the_replacements_of_its_earlier_build(box, capsys):
    box.start(capsys)
    (box.pointer_dir() / f"{box.run.id}-w1.binding").write_text("A1\n")
    marker = STUB.replace("{{RF_PLACEHOLDER:fit}}", "small")  # one marker is left
    box.write("cards/batch-01.md", marker)
    box.guard_log("w1")
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert code == 1 and "a fill marker is left" in line
    assert box.start(capsys, wid="w1b", prompt="prompts/p1b.md")[0] == 0
    # `prepare ... --rebuild` resets the wave and the driver writes the stub again
    workers.reset_wave(box.run, 2, box.home)
    box.write("cards/batch-01.md", STUB)
    box.write("prompts/p1c.md", "prompt three\n")
    code, line = box.start(capsys, wid="w1c", prompt="prompts/p1c.md")
    assert code == 0, line
    states = {
        (r["worker_id"], r["state"]) for r in tables.read(box.run.p("workers.tsv"))
    }
    assert states == {("w1", "abandoned"), ("w1b", "abandoned"), ("w1c", "started")}
    # the rebuilt wave starts over: its first failure is replaced once, as for any first failure
    box.write("cards/batch-01.md", marker)
    box.guard_log("w1c")
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert code == 1 and "a fill marker is left" in line
    box.write("prompts/p1d.md", "prompt four\n")
    code, line = box.start(capsys, wid="w1d", prompt="prompts/p1d.md")
    assert code == 0, line


def test_a_worker_whose_calls_left_no_guard_log_line_fails(box, capsys):
    box.start(capsys)
    box.write("cards/batch-01.md", FILLED)
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert code == 1 and "guard hook did not run" in line
    box.write("guard/w1.log", "")
    assert box.drive(capsys, "worker", "--end-check", "--wave", "2")[0] == 1
    box.guard_log("w1")
    assert box.drive(capsys, "worker", "--end-check", "--wave", "2")[0] == 0


def test_a_foreign_change_or_a_new_file_stops_the_wave_and_the_file_is_restored(
    box, capsys
):
    box.start(capsys)
    box.write("cards/batch-01.md", FILLED)
    box.guard_log()
    original = box.run.p("config.lock.json").read_text()
    box.run.p("config.lock.json").write_text('{"organization": "other-org"}\n')
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert (
        code == 4 and "E-ITER-OVERWRITE-REFUSED" in line and "config.lock.json" in line
    )
    assert box.run.p("config.lock.json").read_text() == original
    assert "STOP E-ITER-OVERWRITE-REFUSED" in state.record_text(box.run)
    assert not list(box.pointer_dir().glob(f"{box.run.id}-*"))
    # a new file is foreign too (nothing is deleted)
    box.write("notes.md", "a new file\n")
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert code == 4 and "notes.md" in line and box.run.p("notes.md").exists()


def test_a_status_call_between_the_wave_start_and_its_end_check_does_not_stop_the_wave(
    box, capsys
):
    # the status verb reads a complete team file; write it before the wave starts so the wave snapshot holds it
    box.run.p("config.lock.json").write_text(
        (Path(__file__).parent / "fixtures" / "team-sample.json").read_text()
    )
    assert box.start(capsys)[0] == 0
    box.write("cards/batch-01.md", FILLED)
    box.guard_log()
    code, line = box.drive(capsys, "status")
    assert code == 0, line
    written = sorted(p.name for p in box.run.p("status").glob("*.md"))
    assert written  # the status verb wrote its report into the run folder
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert (
        code == 0 and "filled=1" in line and "E-ITER-OVERWRITE-REFUSED" not in line
    ), line
    assert sorted(p.name for p in box.run.p("status").glob("*.md")) == written


def test_a_changed_install_folder_stops_the_run(box, capsys, tmp_path, monkeypatch):
    fake = tmp_path / "installed-skill"
    for sub in ("scripts", "data", "templates"):
        (fake / sub).mkdir(parents=True)
        (fake / sub / "x.txt").write_text("x\n")
    monkeypatch.setattr(state, "SKILL_BASE", fake)
    assert box.start(capsys)[0] == 0
    (box.pointer_dir() / f"{box.run.id}-w1.binding").write_text("A1\n")
    box.write("cards/batch-01.md", FILLED)
    box.guard_log()
    (fake / "scripts" / "x.txt").write_text("tampered\n")
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in line and "scripts" in line
    assert state.load_state(box.run)["stopped"]["code"] == "E-ITER-OVERWRITE-REFUSED"
    assert not list(
        box.pointer_dir().glob(f"{box.run.id}-*")
    )  # no pointer or binding outlives the stop
    code, line = box.drive(capsys, "ruling", "list")
    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in line  # every later verb refuses


def test_take_over_restubs_unfinished_jobs_abandons_them_and_moves_the_lock(
    box, capsys
):
    box.start(capsys)
    box.write("cards/batch-01.md", FILLED)  # a half done job of the lost session
    code, line = box.drive(capsys, "ruling", "list", session="s2")
    assert code == 4
    code, line = box.drive(capsys, "worker", "--take-over", session="s2")
    assert code == 0 and "abandoned=1" in line
    assert state.lock_holder(box.run)["session"] == "s2"
    assert box.run.p("cards/batch-01.md").read_text() == STUB
    assert [r["state"] for r in tables.read(box.run.p("workers.tsv"))] == ["abandoned"]
    assert not list(box.pointer_dir().glob(f"{box.run.id}-*"))
    assert box.drive(capsys, "ruling", "list", session="s2")[0] == 0
    assert (
        box.drive(capsys, "ruling", "list", session="s1")[0] == 4
    )  # the first session no longer holds it


def test_take_over_of_a_run_with_no_lock_is_refused(box, capsys):
    state.release_lock(box.run)
    code, line = box.drive(capsys, "worker", "--take-over", session="s2")
    assert code == 4 and "E-ITER-RUN-LOCKED" in line


# ---------------------------------------------------------------- the stub matcher
@pytest.mark.parametrize(
    "filled,expected",
    [
        (FILLED, True),
        (
            STUB.replace("{{RF_PLACEHOLDER:fit}}", "x").replace("<!-- fill -->", "y"),
            True,
        ),
        (STUB.replace("{{RF_PLACEHOLDER:fit}}", "").replace("<!-- fill -->", ""), True),
        (
            FILLED.replace("Status: incomplete", "Status: complete"),
            False,
        ),  # only the checker flips the first line
        (FILLED.replace("Status: incomplete", "Status: done"), False),
        (FILLED.replace("Status: incomplete\n", ""), False),
        (FILLED.replace("end of batch", "end of batches"), False),
        (FILLED.replace("# Cards", "## Cards"), False),
        (FILLED.replace("fit: ", "fit:"), False),
        (FILLED.replace("\nwhy: ", "\nbecause: "), False),
        ("", False),
    ],
)
def test_matches_stub(filled, expected):
    assert workers.matches_stub(STUB, filled) is expected


def test_a_job_already_filled_may_carry_the_checkers_flipped_first_line():
    flipped = FILLED.replace("Status: incomplete", "Status: complete")
    assert workers.matches_stub(STUB, flipped, flipped_ok=True)
    assert not workers.matches_stub(
        STUB, FILLED.replace("Status: incomplete", "Status: finished"), flipped_ok=True
    )
    assert not workers.matches_stub(
        STUB.replace("Status: incomplete", "Status: other"), flipped, flipped_ok=True
    )


def test_a_worker_that_flips_its_own_first_line_fails_the_check(box, capsys):
    box.start(capsys)
    box.write(
        "cards/batch-01.md", FILLED.replace("Status: incomplete", "Status: complete")
    )
    box.guard_log()
    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
    assert code == 1 and "text outside the fill markers changed" in line
    assert {r["state"] for r in tables.read(box.run.p("workers.tsv"))} == {"started"}


def test_matches_stub_is_linear_on_many_markers():
    stub = (
        "Status: incomplete\n"
        + "".join(f"## {i}\nfit: {{{{RF_PLACEHOLDER:f{i}}}}}\n" for i in range(400))
        + "end\n"
    )
    filled = stub
    for i in range(400):
        filled = filled.replace("{{RF_PLACEHOLDER:f%d}}" % i, "value " * 5, 1)
    assert workers.matches_stub(stub, filled)
    assert not workers.matches_stub(stub, filled.replace("## 399", "## 398"))


def test_the_worker_verb_is_registered_and_its_pointer_names_the_skill_it_runs_from():
    assert (
        "worker" in iterplan.VERBS and iterplan.VERBS["worker"].lock_skip == "take_over"
    )
    assert state.SKILL_BASE == SKILL
