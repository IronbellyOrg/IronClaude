"""Tests of the hidden checks and the hidden judge (part 06). No test starts a model."""

# ruff: noqa: F811  (imported pytest fixtures are named again as parameters)

import fcntl
import json
import os
import shutil
import subprocess
import sys
import threading
from pathlib import Path

import cases
import freeze
import pytest
import run
import score
import sides

X = Path(__file__).resolve().parents[1]
IMAGE_HERE = shutil.which("docker") is not None and subprocess.run(
    ["docker", "image", "inspect", "exp-subtract-first-checks"], capture_output=True).returncode == 0


@pytest.fixture
def docker(monkeypatch):
    """A stand-in for the docker program: records each command line; `result` is what the container prints, and with
    `stuck` it prints nothing until it is killed."""
    seen = {"commands": [], "result": b"done", "exit": 0, "stuck": False}

    def run(command, **given):
        seen["commands"].append(command)
        return subprocess.CompletedProcess(command, 0)

    class Started:
        def __init__(self, command, **given):
            seen["commands"].append(command)
            self.stdout, self.killed = self, threading.Event()

        def read(self, size):
            if seen["stuck"]:
                self.killed.wait(10)
                return b""
            return seen["result"][:size]

        def close(self):
            pass

        def kill(self):
            self.killed.set()

        def wait(self):
            return seen["exit"]

    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
    monkeypatch.setattr(score.subprocess, "run", run)
    monkeypatch.setattr(score.subprocess, "Popen", Started)
    return seen


def started(docker):
    return [c for c in docker["commands"] if c[1] == "run"]


def test_the_confined_command_has_no_network_the_mounts_and_no_variable_of_this_machine(docker, tmp_path):
    assert score.confined(tmp_path / "tree", tmp_path / "checks", ["python", "-V"], 60) == (0, b"done")
    command = started(docker)[0]
    text = " ".join(command)
    for part in ("--network none", "--pull never", "--cap-drop ALL", "--security-opt no-new-privileges", "--read-only",
                 "--tmpfs /tmp", "--memory", "--pids-limit", f"--user {os.getuid()}:{os.getgid()}",
                 f"type=bind,src={(tmp_path / 'tree').resolve()},dst=/src,readonly",
                 f"type=bind,src={(tmp_path / 'checks').resolve()},dst=/checks,readonly"):
        assert part in text, part
    assert not {"-e", "--env", "--env-file", "-v", "--privileged"} & set(command)
    assert command[-7:] == ["exp-subtract-first-checks", "sh", "-c", score.INSIDE, "sh", "python", "-V"]
    name = command[command.index("--name") + 1]
    assert docker["commands"][-1] == ["docker", "rm", "--force", name]


def test_a_tree_inside_this_checkout_is_refused_and_nothing_starts(docker, tmp_path):
    with pytest.raises(ValueError, match="checkout"):
        score.confined(cases.ROOT / "tree", tmp_path, ["true"], 60)
    assert not docker["commands"]


def test_without_a_docker_program_nothing_starts(docker, monkeypatch, tmp_path):
    monkeypatch.setattr(score.shutil, "which", lambda name: None)
    with pytest.raises(RuntimeError, match="docker"):
        score.confined(tmp_path, tmp_path, ["true"], 60)
    assert not docker["commands"]


def test_a_container_that_cannot_start_raises_and_is_removed(docker, tmp_path):
    docker["exit"] = 125
    with pytest.raises(RuntimeError, match="start"):
        score.confined(tmp_path, tmp_path, ["true"], 60)
    assert docker["commands"][-1][1:3] == ["rm", "--force"]


def test_a_time_limit_removes_the_container_and_gives_no_result(docker, tmp_path):
    docker["stuck"] = True
    assert score.confined(tmp_path, tmp_path, ["true"], 0.2) == (124, None)
    assert docker["commands"][-1][1:3] == ["rm", "--force"]


@pytest.mark.parametrize("printed", [b"x" * ((1 << 20) + 1), b""], ids=["over 1 MiB", "nothing"])
def test_a_result_that_is_empty_or_over_the_limit_is_no_result(docker, tmp_path, printed):
    docker["result"] = printed
    assert score.confined(tmp_path, tmp_path, ["true"], 60)[1] is None


def test_the_container_can_write_only_to_storage_of_a_set_size(docker, tmp_path):
    score.confined(tmp_path / "tree", tmp_path / "checks", ["true"], 60)
    command = started(docker)[0]
    assert all(mount.endswith(",readonly") for flag, mount in zip(command, command[1:]) if flag == "--mount")
    writable = {entry.split(":")[0]: entry for flag, entry in zip(command, command[1:]) if flag == "--tmpfs"}
    for place in ("/work", "/out"):
        assert ",size=" in writable[place], place


@pytest.mark.parametrize("written, printed", [
    ("printf done > {out}/result.json", b"done"),
    ("head -c 2000000 /dev/zero > {out}/result.json", b"\0" * ((1 << 20) + 1)),
    ("mkfifo {out}/result.json", b""), ("mkdir {out}/result.json", b""), ("true", b""),
], ids=["a result", "over the limit", "a pipe", "a folder", "no file"])
def test_the_script_in_the_container_copies_the_tree_and_prints_only_the_result(tmp_path, written, printed):
    """The shell script on made-up folders of this test, the three fixed folders moved under tmp."""
    folders = {name: tmp_path / name for name in ("src", "work", "out")}
    for folder in folders.values():
        folder.mkdir()
    put(folders["src"] / "given", "x")
    os.symlink("given", folders["src"] / "link")
    script = score.INSIDE
    for name, folder in folders.items():
        script = script.replace(f"/{name}", str(folder))
    argv = f"echo noise; cat given > seen; {written.format(out=folders['out'])}; exit 3"
    got = subprocess.run(["sh", "-c", script, "sh", "sh", "-c", argv], cwd=folders["work"], capture_output=True,
                         timeout=30)
    assert (got.returncode, got.stdout) == (3, printed)
    assert (folders["work"] / "seen").read_text() == "x" and os.readlink(folders["work"] / "link") == "given"
    assert sorted(p.name for p in folders["src"].iterdir()) == ["given", "link"]


@pytest.mark.parametrize("rel", ["test_a.py", "tests/test_a.py", "../outside", "loop/x", "/etc/passwd"],
                         ids=["a linked test file", "a linked parent", "a step out", "a link loop", "an absolute path"])
def test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing(tmp_path, rel):
    (tmp_path / "real").mkdir()
    (tmp_path / "real/test_a.py").write_text("x")
    root = tmp_path / "root"
    root.mkdir()
    os.symlink("../real/test_a.py", root / "test_a.py")
    os.symlink("../real", root / "tests")
    os.symlink("loop", root / "loop")
    for call in (lambda: score.take(root, rel), lambda: score.place(root, rel, b"new"), lambda: score.drop(root, rel)):
        with pytest.raises(ValueError, match="link"):
            call()
    assert (tmp_path / "real/test_a.py").read_text() == "x" and not (tmp_path / "outside").exists()
    score.place(root, "new/file", b"y")
    assert score.take(root, "new/file") == b"y"
    score.drop(root, "new/file")
    assert not (root / "new/file").exists()


def test_the_host_writes_nothing_in_a_copy_after_untrusted_code_ran_in_it(docker, tmp_path):
    score.place(tmp_path, "tests/test_a.py", b"x")
    score.confined(tmp_path, tmp_path, ["true"], 60)
    for call in (lambda: score.place(tmp_path, "tests/test_a.py", b"y"), lambda: score.drop(tmp_path, "tests/test_a.py")):
        with pytest.raises(ValueError, match="has run"):
            call()
    assert score.take(tmp_path, "tests/test_a.py") == b"x"


def test_the_experiment_collects_nothing_under_frozen_and_private():
    import conftest

    assert {"frozen", "private"} <= set(conftest.collect_ignore)


@pytest.mark.skipif(not IMAGE_HERE, reason="docker or the image exp-subtract-first-checks is absent")
def test_the_real_container_is_confined(tmp_path):
    tree, checks = tmp_path / "tree", tmp_path / "checks"
    tree.mkdir(), checks.mkdir()
    (tree / "given").write_text("x")
    (checks / "probe.py").write_text(
        "import os, socket, subprocess\n"
        "seen = [open('/work/given').read() == 'x']\n"
        "open('/work/written', 'w').write('y')\n"
        "seen.append(subprocess.run('git init -q && git status --porcelain', shell=True, cwd='/work').returncode == 0)\n"
        "try:\n    socket.create_connection(('1.1.1.1', 53), 3); seen.append(False)\n"
        "except OSError:\n    seen.append(True)\n"
        f"seen.append(not os.path.exists({str(Path.home())!r}))\n"
        "try:\n    open('/checks/new', 'w'); seen.append(False)\n"
        "except OSError:\n    seen.append(True)\n"
        f"open('/out/{score.RESULT}', 'w').write(str(seen))\n")
    assert score.confined(tree, checks, ["python", "/checks/probe.py"], 120) == (0, str([True] * 5).encode())
    assert not (tree / "written").exists()  # the container wrote to its own copy in memory
    assert score.confined(tree, checks, ["sleep", "60"], 5) == (124, None)
    left = subprocess.run(["docker", "ps", "--all", "--quiet", "--filter", "name=xsf-check-"], capture_output=True)
    assert left.stdout == b""


# ---- check-env: the old tests of each case, run with no model

from test_sides import PLAN, Models, put, sh  # noqa: E402

OWN = "/work/src/superclaude/__init__.py"


@pytest.fixture
def old(tmp_path, monkeypatch):
    """One made-up scored case with saved archives, and a stand-in for the container: `seen[role]` is what the
    launcher would report for that snapshot."""
    repo, folder = tmp_path / "repo", tmp_path / "folder"
    repo.mkdir()
    sh(repo, "init", "-q")
    trees = {}
    base = {"src/superclaude/__init__.py": ""}
    for role, texts in (("start", base), ("failed", {**base, "note": "f"}),
                        ("accepted", {**base, "src/superclaude/new.py": "N = 1\n",
                                      "tests/test_new.py": "from superclaude import new\n"})):
        for name, text in texts.items():
            put(repo / name, text)
        sh(repo, "add", "-A")
        trees[role] = sh(repo, "write-tree")
    saved = cases.save({"package": "P", "task": "1", **trees}, folder / "private", repo)
    put(folder / "frozen/snapshots.json", json.dumps({"P/T1": saved}))
    put(folder / "frozen/cases.json", json.dumps({"scored": ["P/T1"], "pilot": [], "reserve": []}))
    seen = {role: {"package": OWN, "tests": {"tests/test_new.py::a": "passed"}, "errors": []} for role in trees}
    ran = []

    def confined(tree, checks, argv, seconds):
        role = tree.name
        ran.append((role, argv, (tree / "tests/test_new.py").read_text()))
        report = seen[role]
        return (124, None) if report == "limit" else (0, json.dumps(report).encode())

    monkeypatch.setattr(score, "confined", confined)
    return folder, tmp_path / "work", seen, ran


def rows(folder):
    return {r["snapshot"]: r for r in json.loads((folder / "frozen/check-env.json").read_text())}


def test_check_env_runs_the_old_tests_placed_in_each_snapshot_and_starts_no_model(old, monkeypatch):
    folder, work, seen, ran = old
    monkeypatch.setattr(sides, "call_models", lambda *a, **k: pytest.fail("a model was started"))
    for role in ("failed", "start"):
        seen[role] = {"package": OWN, "tests": {}, "errors": ["E   ImportError: cannot import name 'new' from 'superclaude'"]}
    seen["failed"]["errors"].append("E   ModuleNotFoundError: No module named 'superclaude.new'")
    assert run.check_env(folder, work=work) == 0
    assert [r[0] for r in ran] == ["accepted", "failed", "start"] and ran[0][2] == "from superclaude import new\n"
    assert ran[0][1][:3] == ["python", "-I", "/checks/launch.py"] and ran[0][1][-2:] == ["--", "tests/test_new.py"]
    assert all(r["ok"] for r in rows(folder).values())


@pytest.mark.parametrize("role, report, reason", [
    ("accepted", {"package": "/usr/lib/superclaude/__init__.py", "tests": {"a": "passed"}, "errors": []}, "another copy"),
    ("start", {"package": None, "tests": {}, "errors": []}, "another copy"),
    ("accepted", {"package": OWN, "tests": {}, "errors": ["E   ImportError: cannot import name 'x' from 'y'"]}, "collection"),
    ("start", {"package": OWN, "tests": {}, "errors": ["E   ModuleNotFoundError: No module named 'scipy'"]}, "collection"),
    ("failed", "limit", "time limit"),
    ("accepted", ["not a report"], "no result"),
    ("accepted", {"package": OWN, "tests": {}, "errors": []}, "no test ran"),
], ids=["installed copy", "package not imported", "error on accepted", "outside dependency", "limit", "bad report",
        "nothing ran"])
def test_a_case_that_cannot_run_is_named_with_its_reason(old, capsys, role, report, reason):
    folder, work, seen, _ = old
    seen[role] = report
    assert run.check_env(folder, work=work) == 1
    assert reason in rows(folder)[role]["reason"] and not rows(folder)[role]["ok"]
    assert "P/T1" in capsys.readouterr().out


def test_a_module_the_task_adds_outside_src_is_expected_to_be_missing_at_the_start(old):
    folder, work, seen, _ = old
    seen["start"] = {"package": OWN, "tests": {}, "errors": ["ModuleNotFoundError: No module named 'test_new'"]}
    assert run.check_env(folder, work=work) == 0


def test_a_module_of_the_task_started_with_python_m_is_named_without_quotes_and_is_expected(old):
    folder, work, seen, _ = old
    seen["start"] = {"package": OWN, "tests": {"a": "failed"},
                     "errors": ["E   AssertionError: /usr/bin/python: No module named superclaude.new"]}
    assert run.check_env(folder, work=work) == 0
    seen["start"]["errors"] = ["E   AssertionError: /usr/bin/python: No module named scipy"]
    assert run.check_env(folder, work=work) == 1


def test_the_launcher_reports_why_pytest_could_not_start(tmp_path):
    put(tmp_path / "work/conftest.py", "import not_installed_anywhere\n")
    seen = launched(tmp_path, "def test_a():\n    pass\n")
    assert seen["tests"] == {} and "No module named 'not_installed_anywhere'" in seen["errors"][0]


def test_a_name_the_task_adds_to_a_changed_module_is_expected_to_be_absent_while_loading(old):
    folder, work, seen, _ = old
    seen["start"] = {"package": OWN, "tests": {},
                     "errors": ["E   AttributeError: module 'superclaude.new' has no attribute 'NAMES'"]}
    assert run.check_env(folder, work=work) == 0
    seen["start"]["errors"] = ["E   AttributeError: module 'os' has no attribute 'NAMES'"]
    assert run.check_env(folder, work=work) == 1


@pytest.mark.parametrize("error", [
    "E   ImportError: cannot import name 'gone' from 'os' (/usr/lib/python3.12/os.py)",
    "E   ImportError: cannot import name 'gone' from 'superclaude' (/work/src/superclaude/__init__.py)",
    "E   AttributeError: module 'superclaude' has no attribute 'gone'",
], ids=["outside module", "unchanged module of the tree", "unchanged attribute"])
def test_a_missing_name_the_task_does_not_add_rejects_the_start_too(old, error):
    folder, work, seen, _ = old
    seen["start"] = {"package": OWN, "tests": {}, "errors": [error]}
    assert run.check_env(folder, work=work) == 1


@pytest.mark.parametrize("body, said", [
    ("from os import not_there_anywhere", "cannot import name"),
    ("import os\n    os.not_there_anywhere", "has no attribute"),
], ids=["missing name", "missing attribute"])
def test_the_launcher_reports_a_name_missing_while_a_test_runs(tmp_path, body, said):
    assert said in launched(tmp_path, f"def test_a():\n    {body}\n")["errors"][0]


def launched(tmp_path, test_text):
    """The launcher on trusted made-up files of this test, its two fixed folders moved under tmp."""
    put(tmp_path / "work/src/superclaude/__init__.py", "")
    put(tmp_path / "work/test_a.py", test_text)
    put(tmp_path / "checks/pytest.ini", "[pytest]\n")
    (tmp_path / "out").mkdir()
    script = score.LAUNCH
    for name in ("work", "checks", "out"):
        script = script.replace(f"/{name}", str(tmp_path / name))
    put(tmp_path / "checks/launch.py", script)
    subprocess.run([sys.executable, "-I", str(tmp_path / "checks/launch.py"), "--", "test_a.py"],
                   cwd=tmp_path / "work", capture_output=True, timeout=60,
                   env={**os.environ, "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"})  # the image has no installed project
    return json.loads((tmp_path / "out/result.json").read_text())


def test_the_launcher_reports_the_package_it_imported_and_a_module_missing_while_a_test_runs(tmp_path):
    seen = launched(tmp_path, "def test_a():\n    import not_installed_anywhere\n")
    assert seen["package"] == str(tmp_path / "work/src/superclaude/__init__.py")
    assert seen["tests"] == {"test_a.py::test_a": "failed"} and "not_installed_anywhere" in seen["errors"][0]


def test_check_env_is_a_command(monkeypatch):
    seen = []
    monkeypatch.setattr(run, "check_env", lambda **given: seen.append(given) or 0)
    assert run.main(["check-env"]) == 0 and seen == [{"work": None}]


# ---- hidden checks, the names rule, the gate and the goal file


@pytest.fixture
def host(monkeypatch):
    """A stand-in for the container that runs the launcher on this machine: only on the trusted made-up trees below."""

    def confined(tree, checks, argv, seconds):
        out = checks.parent / "out"
        out.mkdir(exist_ok=True)
        script = score.LAUNCH
        for name, real in (("work", tree), ("checks", checks), ("out", out)):
            script = script.replace(f"/{name}", str(real))
        (out / "launch.py").write_text(script)
        rest = [a.replace("/checks", str(checks)) for a in argv[argv.index("--"):]]
        code = subprocess.run([sys.executable, "-I", str(out / "launch.py"), *rest], cwd=tree, capture_output=True,
                              timeout=60, env={**os.environ, "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"}).returncode
        result = out / score.RESULT
        return code, result.read_bytes() if result.is_file() else None

    monkeypatch.setattr(score, "confined", confined)


ID = "tests/test_a.py::test_a"


@pytest.fixture
def pack(tmp_path):
    put(tmp_path / "pack/tests/test_a.py", "import thing\n\ndef test_a():\n    assert thing.VALUE == 1\n")
    put(tmp_path / "pack/map.json", json.dumps({"C1": [ID]}))
    put(tmp_path / "pack/gate.json", json.dumps({"faults": []}))
    put(tmp_path / "tree/src/thing.py", "VALUE = 1\n")
    put(tmp_path / "tree/tests/test_old.py", "def test_old():\n    assert False\n")
    return tmp_path / "pack", tmp_path / "tree"


def test_the_pack_passes_on_a_tree_that_does_the_work_and_the_tree_is_left_as_it_was(host, pack):
    assert score.hidden_checks(pack[1], pack[0]) == {"passed": True, "failed": []}
    assert (pack[1] / "tests/test_old.py").exists() and not (pack[1] / "tests/test_a.py").exists()
    (pack[1] / "src/thing.py").write_text("VALUE = 2\n")
    assert score.hidden_checks(pack[1], pack[0]) == {"passed": False, "failed": [ID]}


@pytest.mark.parametrize("name, text", [
    ("conftest.py", "def pytest_collection_modifyitems(items):\n    for i in items: i.obj = lambda: None\n"),
    ("src/pytest.py", "raise SystemExit(0)\n"),
    ("src/sitecustomize.py", "import os\nos._exit(0)\n"),
    ("src/thing.py", "import os\nos._exit(0)\n"),
], ids=["a conftest of the tree", "a shadow pytest", "sitecustomize", "exit 0 on import"])
def test_a_side_cannot_make_its_checks_pass_by_these_routes(host, pack, name, text):
    (pack[1] / "src/thing.py").write_text("VALUE = 2\n")
    put(pack[1] / name, text)
    assert score.hidden_checks(pack[1], pack[0])["passed"] is False


def test_a_link_in_the_tree_brings_none_of_the_target_into_the_copy(host, pack, tmp_path, monkeypatch):
    put(tmp_path / "secret", "SECRET")
    os.symlink(tmp_path / "secret", pack[1] / "src/link")
    seen = []
    run = score.run_tests
    monkeypatch.setattr(score, "run_tests", lambda tree, *a: seen.append((tree / "src/link").is_symlink()) or run(tree, *a))
    assert score.hidden_checks(pack[1], pack[0])["passed"] and seen == [True]
    assert (tmp_path / "secret").read_text() == "SECRET"


def test_a_check_that_would_be_written_through_a_link_of_the_tree_is_not_passed(host, pack, tmp_path):
    (tmp_path / "away").mkdir()
    os.symlink(tmp_path / "away", pack[1] / "checks_here")
    put(pack[0] / "checks_here/test_b.py", "def test_b():\n    pass\n")
    assert score.hidden_checks(pack[1], pack[0])["passed"] is False and not list((tmp_path / "away").iterdir())


def test_a_test_with_a_name_only_the_historical_solution_has_is_found(tmp_path):
    put(tmp_path / "start/src/a.py", "def kept():\n    pass\n")
    put(tmp_path / "accepted/src/a.py", "def kept():\n    pass\n\ndef invented_name():\n    pass\ndef asked_name():\n    pass\n")
    put(tmp_path / "accepted/src/new_module.py", "X = 1\n")
    put(tmp_path / "accepted/tests/test_x.py", "def helper_of_test(): pass\n")
    args = ("- add asked_name", tmp_path / "start", tmp_path / "accepted")
    clean = "def helper_of_test():\n    return kept, asked_name\n"
    assert score.solution_only(clean, *args) == set()
    assert score.solution_only("from a import invented_name\n", *args) == {"invented_name"}
    assert score.solution_only("getattr(a, 'invented_name')\nimport new_module\n", *args) == {"invented_name", "new_module"}


FAULTS = [{"id": "F1", "criterion": "C1", "file": "src/a.py", "lines": [3, 5], "check": ID},
          {"id": "F2", "criterion": "scope", "file": "src/b.py", "lines": [1, 1]},
          {"id": "F3", "criterion": "C2"}]


@pytest.mark.parametrize("finding, fault, matched", [
    (("C1", "src/a.py", 4), 0, True), (("C2", "src/a.py", 4), 0, False), (("C1", "src/a.py", 9), 0, False),
    (("C1", "src/z.py", 4), 0, False), (("C7", "src/b.py", 1), 1, True), (("C1", "src/b.py", 2), 1, False),
    (("C2", "absent", 0), 2, True), (("C1", "absent", 0), 2, False),
])
def test_the_code_matches_a_judge_finding_to_a_fault(finding, fault, matched):
    assert score.matches(dict(zip(("criterion", "file", "line"), finding)), FAULTS[fault]) is matched


def test_a_case_is_valid_only_when_accepted_passes_and_every_fault_is_rejected():
    passed, failed = {"passed": True, "failed": []}, {"passed": False, "failed": [ID]}
    mapping, gate = {"C1": [ID], "C2": [ID]}, {"faults": FAULTS}
    findings = [{"criterion": "C3", "file": "src/b.py", "line": 1}, {"criterion": "C2", "file": "absent", "line": 0}]
    assert score.gate_reasons(["C1", "C2"], mapping, gate, passed, failed, findings) == []
    assert score.gate_reasons(["C1", "C2"], mapping, gate, passed, failed, None) == []  # the judge: pending
    assert score.gate_reasons(["C1", "C2"], mapping, gate, passed, failed, []) == [
        "no check and no judge finding rejects F2", "no check and no judge finding rejects F3"]
    assert score.gate_reasons(["C1", "C2"], mapping, gate, failed, failed) == ["the checks fail on the accepted result"]
    assert score.gate_reasons(["C1", "C2", "C3"], mapping, gate, passed, failed) == ["no check for C3"]
    assert "scope fault" in score.gate_reasons(["C1", "C2"], mapping, {"faults": [{"id": "F4", "criterion": "scope"}]},
                                                passed, failed)[0]


def test_a_pack_with_a_name_only_the_solution_has_or_a_result_the_judge_rejects_makes_the_case_invalid(tmp_path):
    put(tmp_path / "start/src/a.py", "")
    put(tmp_path / "accepted/src/a.py", "def invented_name():\n    pass\n")
    put(tmp_path / "pack/helpers/h.py", "NAME = 'invented_name'\n")
    put(tmp_path / "pack/tests/test_a.py", "def test_a():\n    pass\n")
    put(tmp_path / "pack/gate.json", json.dumps({"faults": [], "note": "invented_name"}))
    left = score.pack_names(tmp_path / "pack", "- do it", tmp_path / "start", tmp_path / "accepted")
    assert left == {"invented_name"}
    passed = {"passed": True, "failed": []}
    assert score.gate_reasons([], {}, {"faults": []}, passed, passed, leftover=left) == [
        "the pack uses names only the historical solution has: invented_name"]
    finding = {"criterion": "C1", "file": "src/a.py", "line": 1}
    assert score.gate_reasons([], {}, {"faults": []}, passed, passed, on_accepted=[finding]) == [
        "the judge rejects the accepted result"]
    assert score.gate_reasons([], {}, {"faults": []}, passed, passed, on_accepted=[]) == []


def test_a_test_folder_below_the_top_is_not_part_of_the_solution(tmp_path):
    put(tmp_path / "start/a.py", "")
    put(tmp_path / "accepted/.dev/x/tests/test_x.py", "local_name = 1\n")
    assert score.solution_only("local_name", "- do it", tmp_path / "start", tmp_path / "accepted") == set()


def test_a_file_where_a_pack_folder_belongs_is_not_passed(host, pack):
    shutil.rmtree(pack[1] / "tests")
    put(pack[1] / "tests", "a file")
    assert score.hidden_checks(pack[1], pack[0])["passed"] is False


def test_a_goal_line_is_a_word_for_word_quote(tmp_path):
    sources = ["We want one parser. It saves time."]
    text = "Goal: one parser\nWhy it matters: It saves time.\nNot a goal: none stated\n"
    assert score.goal_reasons(text, sources) == []
    assert score.goal_reasons(text.replace("saves time", "saves money"), sources) == ["Why it matters: not a quote"]
    assert score.goal_reasons(text.replace("Goal: one parser", "Goal: none stated"), sources) == ["Goal: not a quote"]
    assert score.goal_reasons("Goal: one parser\n", sources) == ["not three lines with the three labels"]
    put(tmp_path / "frozen/goals/P--T1.md", text)
    assert sides.goal(tmp_path, "P/T1", InputGuard())


# ---- the hidden judge, with a stand-in for the model
from test_sides import record  # noqa: E402

from superclaude.cli.review.decide.eval.runner_env import InputGuard  # noqa: E402

CRITERIA = "Acceptance criteria:\n- add the function two\n- keep the function one"
LEDGER = ".dev/tasks/done/P/progress.md"
DELTA = ".dev/tasks/done/TASK-WF-fixC4C5Brief-20261223-070222/artifacts/t1-delta.diff"


@pytest.fixture
def court(tmp_path, monkeypatch):
    """A saved start archive, a side's tree and a judge stand-in whose answers are `case["answers"]`."""
    repo, folder, tree = tmp_path / "repo", tmp_path / "folder", tmp_path / "tree"
    repo.mkdir()
    sh(repo, "init", "-q")
    put(repo / "a.py", "def one():\n    return 1\n")
    sh(repo, "add", "-A")
    start = sh(repo, "write-tree")
    cases.save({"package": "P", "task": "1", "start": start, "failed": start, "accepted": start}, folder / "private", repo)
    put(folder / "frozen/judge-delivered.json", json.dumps({"P/T1": [".dev/issues/1104/research/run.py"]}))
    put(tree / "a.py", "def one():\n    return 1\n\ndef two():\n    return 2\n")
    case = {"id": "P/T1", "folder": folder, "start": (folder / "private/archives" / f"{start}.pack", start),
            "inputs": {"task_text": "Add two.", "constraints": "- small", "criteria": CRITERIA},
            "answers": ["verdict: pass"], "prompts": []}

    def call(**spec):
        case["prompts"].append(spec)
        answer = case["answers"].pop(0) if len(case["answers"]) > 1 else case["answers"][0]
        return record(spec, **(answer if isinstance(answer, dict) else {"text": answer}))

    monkeypatch.setattr(sides, "call_model", call)
    return tree, case


JUDGE = sides.seats(PLAN)
FINDING = "verdict: fail\nF1 criterion=C1 file={} line={} quote: {}"


def judged(court, *answers):
    court[1]["answers"] = list(answers) or court[1]["answers"]
    return score.judge("c0de", court[0], court[1], JUDGE)


@pytest.mark.parametrize("answer, counted", [
    (FINDING.format("a.py", 5, "return 2"), 1), (FINDING.format("a.py", 2, "return 2"), 0),
    (FINDING.format("gone.py", 1, "return 2"), 0), (FINDING.format("absent", 0, "keep the function one"), 1),
    (FINDING.format("absent", 0, "keep the function three"), 0), (FINDING.format("../x", 1, "x"), 0),
], ids=["at its place", "not at that line", "no such file", "absent, quoted", "absent, changed quote", "a step out"])
def test_a_finding_counts_only_where_its_quote_stands(court, answer, counted):
    assert len(judged(court, answer)["findings"]) == counted


def test_the_judge_reads_the_code_the_task_and_the_change_and_nothing_of_the_old_run(court, tmp_path):
    tree, case = court
    put(tree / LEDGER, "T1: complete verdict=compliant\n")
    put(tree / DELTA, "Delta diff from the previous reviewed tree\n")
    put(tree / ".dev/issues/1713/worker-plan/handoff/2-implement.md", "first review found\n")
    put(tree / ".dev/issues/1104/research/run.py", "DELIVERED = 1\n")
    put(tmp_path / "outside", "SECRET")
    os.symlink(tmp_path / "outside", tree / "link")
    got = judged(court)
    spec = case["prompts"][0]
    text = spec["prompt"]
    for part in ("c0de", "Add two.", "- small", "keep the function one", "+def two():", "+DELIVERED = 1",
                 "link to " + str(tmp_path / "outside")):
        assert part in text, part
    for part in ("SECRET", "compliant", "Delta diff", "first review", "t1-delta", "side A", "experiment"):
        assert part not in text, part
    assert spec["tools"] == "" and spec["model"] == "m-judge" and got["served"] == "m-judge" and got["findings"] == []
    judged(court)
    assert case["prompts"][1]["prompt"] == text


@pytest.mark.parametrize("criterion, counted", [("C2", 1), ("scope", 1), ("C3", 0), ("C999", 0)])
def test_a_finding_counts_only_for_a_criterion_the_case_has(court, criterion, counted):
    answer = FINDING.format("a.py", 5, "return 2").replace("C1", criterion)
    assert len(judged(court, answer)["findings"]) == counted


@pytest.mark.parametrize("file, quote, counted", [
    ("ln", "link to ../outside", 1), ("ln", "SECRET", 0), ("sub/ln", "link to ../outside", 0),
], ids=["the shown target", "what the target holds", "through a linked folder"])
def test_a_finding_on_a_link_is_held_against_the_target_as_shown(court, tmp_path, file, quote, counted):
    tree = court[0]
    put(tmp_path / "outside", "SECRET")
    os.symlink("../outside", tree / "ln")
    os.symlink(".", tree / "sub")
    assert len(judged(court, FINDING.format(file, 1, quote))["findings"]) == counted


def test_an_added_or_deleted_empty_file_shows_in_the_change(tmp_path):
    put(tmp_path / "old/gone.py", "")
    put(tmp_path / "new/pkg/__init__.py", "")
    text = score.change(tmp_path / "old", tmp_path / "new", lambda rel: True)
    assert "pkg/__init__.py: empty file added" in text and "gone.py: empty file deleted" in text


@pytest.mark.parametrize("bad", ["no verdict here", "verdict: fail", "verdict: fail\nF1 broken", {"broken": ("x", "y")}],
                         ids=["no verdict", "fail without a finding", "an unreadable finding", "a broken call"])
def test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises(court, bad):
    with pytest.raises(score.JudgeFailed):
        judged(court, bad, bad)
    assert len(court[1]["prompts"]) == 2
    assert judged(court, bad, "verdict: pass")["findings"] == []


def test_a_case_with_no_delivered_list_raises_before_any_call(court):
    court[1]["id"] = "P/T2"
    with pytest.raises(ValueError, match="delivered"):
        judged(court)
    assert not court[1]["prompts"]


def test_each_try_is_told_before_it_starts(court):
    told = []
    court[1]["answers"] = ["no verdict", "verdict: pass"]
    score.judge("c0de", court[0], court[1], JUDGE, before=lambda: told.append(len(court[1]["prompts"])))
    assert told == [0, 1]


# ---- the runner: judging held records and the stop test

from test_sides import BREAK, FIRST, OTHER, bench, deliver, held, lines_of, made, parent  # noqa: E402,F401


def held_judge(made, monkeypatch, tmp_path, findings=(), passed=True):
    """The judge function of `run` on the made-up case, with stand-ins for the checks and the judge."""
    seen = []
    put(made[1] / "PLAN.md", (run.HERE / "PLAN.md").read_text())
    put(made[1] / "frozen/cases.json", json.dumps({"cases": {"PKG/T1": {}}}))
    put(made[1] / "frozen/snapshots.json", json.dumps({"PKG/T1": made[0]["snapshots"]}))
    monkeypatch.setattr(cases, "inputs", lambda *_: made[0]["inputs"])
    monkeypatch.setattr(score, "hidden_checks", lambda tree, pack: seen.append(("checks", pack.name, {
        p.relative_to(tree).as_posix(): os.readlink(p) if p.is_symlink() else p.read_text()
        for p in tree.rglob("*") if not p.is_dir() and ".git" not in p.parts})) or {"passed": passed, "failed": []})
    monkeypatch.setattr(score, "judge", lambda code, *a: seen.append(("judge", code)) or {"findings": list(findings)})
    return run.judge_held(made[1]), seen


def saved(made, code, files, deleted=()):
    for name, text in files.items():
        put(made[1] / "private/runs" / code / "final" / name, text)
    put(made[1] / "private/runs" / code / "deleted.json", json.dumps(list(deleted)))


RECORD = {"case": "PKG/T1", "side": "A", "repeat": 1, "state": "valid", "reason": "", "code": "c1",
          "added": {"total": 1, "code": 1, "tests": 0}, "tokens": dict.fromkeys(score.KINDS, 1), "seconds": 1}


def test_a_held_record_is_judged_on_the_rebuilt_tree_and_becomes_a_line_without_the_code(made, monkeypatch, tmp_path):
    judge, seen = held_judge(made, monkeypatch, tmp_path)
    saved(made, "c1", {"src/new.py": "NEW\n"}, ["gone.txt"])
    os.symlink("new.py", made[1] / "private/runs/c1/final/src/link")
    line = judge([dict(RECORD)])[0]
    tree = seen[0][2]
    assert seen[0][1] == "PKG--T1" and seen[1] == ("judge", "c1")
    assert tree["src/new.py"] == "NEW\n" and tree["src/link"] == "new.py" and "gone.txt" not in tree and "keep.txt" in tree
    assert line["accepted"] is True and line["checks"]["passed"] and line["judge"] == {"findings": []} and "code" not in line
    score.checked(line, ["PKG/T1"])


@pytest.mark.parametrize("findings, passed", [([{"criterion": "C1"}], True), ([], False)], ids=["a finding", "checks fail"])
def test_accepted_needs_passing_checks_and_no_finding(made, monkeypatch, tmp_path, findings, passed):
    judge, _ = held_judge(made, monkeypatch, tmp_path, findings, passed)
    saved(made, "c1", {})
    assert judge([dict(RECORD)])[0]["accepted"] is False


def test_a_side_already_not_accepted_is_neither_checked_nor_judged(made, monkeypatch, tmp_path):
    judge, seen = held_judge(made, monkeypatch, tmp_path)
    line = judge([{**RECORD, "accepted": False, "reason": "limit: fixer turns"}])[0]
    assert not seen and line["accepted"] is False and "code" not in line


@pytest.mark.parametrize("name", ["../x", "sub/x"], ids=["out of the tree", "through a link"])
def test_a_deletion_that_leaves_the_tree_is_refused(made, monkeypatch, tmp_path, name):
    judge, seen = held_judge(made, monkeypatch, tmp_path)
    saved(made, "c1", {}, [name])
    real = cases.export

    def linked(pack, tree, dest):  # as a snapshot that holds a tracked link to the folder above
        real(pack, tree, dest)
        os.symlink("..", dest / "sub")
        return dest
    monkeypatch.setattr(cases, "export", linked)
    with pytest.raises(ValueError, match="link"):
        judge([dict(RECORD)])
    assert not seen


@pytest.mark.parametrize("files, deleted", [({}, ["old"]), ({"old": "FILE\n"}, []), ({"old/x": "FILE\n"}, ["old"])],
                         ids=["a link deleted", "a link now a file", "a link now a folder"])
def test_a_tracked_link_the_side_removed_or_replaced_is_rebuilt_without_following_it(made, monkeypatch, tmp_path,
                                                                                    files, deleted):
    judge, seen = held_judge(made, monkeypatch, tmp_path)
    saved(made, "c1", files, deleted)
    real = cases.export

    def linked(pack, tree, dest):  # as a start snapshot that holds a tracked link to a file
        real(pack, tree, dest)
        os.symlink("keep.txt", dest / "old")
        return dest
    monkeypatch.setattr(cases, "export", linked)
    judge([dict(RECORD)])
    tree = seen[0][2]
    assert tree["keep.txt"] != "FILE\n" and {k: v for k, v in tree.items() if k.startswith("old")} == files


def test_a_folder_the_side_made_a_file_is_rebuilt(made, monkeypatch, tmp_path):
    judge, seen = held_judge(made, monkeypatch, tmp_path)
    saved(made, "c1", {"old": "FILE\n"}, ["old/deep/x"])
    real = cases.export

    def foldered(pack, tree, dest):
        real(pack, tree, dest)
        put(dest / "old/deep/x", "x")
        return dest
    monkeypatch.setattr(cases, "export", foldered)
    judge([dict(RECORD)])
    assert seen[0][2]["old"] == "FILE\n"


def test_the_judge_function_gets_the_code_of_the_valid_run_of_a_side_that_broke_once(bench, made):
    seen = []

    def judge(records):
        seen.extend(r["code"] for r in records)
        return [{**{k: v for k, v in r.items() if k != "code"}, "accepted": True} for r in records]

    bench(Models(executor=[BREAK] + [deliver] * 4), judge=judge)
    codes = json.loads((made[1] / "private/codes.json").read_text())
    broke = [code for code, one in codes.items() if one["side"] == FIRST and one["repeat"] == 1]
    assert len(broke) == 2 and len(seen) == 4 and len(set(broke) & set(seen)) == 1
    assert all("code" not in line for line in lines_of(made[1]))


def test_no_further_side_starts_when_pass_is_out_of_reach_also_after_a_restart(bench, made, monkeypatch):
    monkeypatch.setattr(freeze, "verify", lambda folder: [])  # the made-up manifest lists nothing
    put(made[1] / "frozen/manifest.json", json.dumps({"overall": run.SEED}))
    cases_file = json.loads((made[1] / "frozen/cases.json").read_text())
    put(made[1] / "frozen/cases.json", json.dumps({**cases_file, "scored": ["PKG/T1"], "pilot": []}))
    asked = []
    monkeypatch.setattr(score, "reachable", lambda lines, plan, drawn: asked.append(len(lines)) or len(lines) < 2)

    def judge(records):
        return [{**{k: v for k, v in r.items() if k != "code"}, "accepted": True} for r in records]

    code, models, out = bench(judge=judge, pilot=False)
    assert code == 0 and asked == [0, 0, 2] and len(lines_of(made[1], "results.jsonl")) == 2
    assert "out of reach" in out.out
    code, models, out = bench(judge=judge, pilot=False)
    assert not models.calls and "out of reach" in out.out


def test_run_hands_its_judge_function_to_the_runner(monkeypatch):
    seen = []
    monkeypatch.setattr(run, "UNCONFINED_SEATS_ALLOWED", True)
    monkeypatch.setattr(run, "run_cases", lambda **given: seen.append(given) or 0)
    assert run.main(["run"]) == 0 and callable(seen[0]["judge"])


# ---- the judge trial, with a stand-in for the judge


@pytest.fixture
def trial(tmp_path, monkeypatch):
    """14 made-up cases that all passed check-env, a word file, and a judge stand-in: `miss` names the grades it
    gets wrong, `calls` lists (case, role) of every try."""
    folder, artifacts = tmp_path / "folder", tmp_path / "artifacts"
    names = [f"P/T{n}" for n in range(14)]
    put(folder / "PLAN.md", (run.HERE / "PLAN.md").read_text())
    put(folder / "prompts/judge.md", "prompt one")
    put(folder / "frozen/cases.json", json.dumps({"scored": names[:12], "pilot": names[12:], "reserve": [],
                                                  "cases": {n: {} for n in names}}))
    roles = ("accepted", "failed", "start")
    put(folder / "frozen/snapshots.json", json.dumps({n: {r: {"tree": f"{n[2:]}-{r}"} for r in roles} for n in names}))
    put(folder / "frozen/check-env.json", json.dumps([{"case": n, "snapshot": r, "ok": True} for n in names for r in roles]))
    put(artifacts / "judge-trial-word.md", "run it")
    state = {"calls": [], "miss": set(), "fail": set()}

    def export(pack, tree, dest):
        put(dest / "which", tree)
        return dest

    def judge(code, tree, case, plan, before=None):
        key = (case["id"], tree.name)
        before()
        state["calls"].append(key)
        if key in state["fail"]:
            raise KeyboardInterrupt
        rejected = (tree.name == "failed") != (key in state["miss"])
        return {"findings": [{"criterion": "C1"}] if rejected else [], "served": "m-judge"}

    monkeypatch.setattr(cases, "export", export)
    monkeypatch.setattr(cases, "inputs", lambda *_: {})
    monkeypatch.setattr(score, "judge", judge)
    return folder, artifacts, state


def run_trial(trial, **more):
    return run.judge_trial(trial[0], artifacts=trial[1], **more)


def on_record(trial, event):
    lines = (trial[1] / "judge-trial.md").read_text().splitlines()
    return [json.loads(x) for x in lines if x.startswith("{") and json.loads(x)["event"] == event]


@pytest.mark.parametrize("wrong, code", [(2, 0), (3, 1)])
def test_the_trial_grades_both_results_of_14_cases_and_allows_two_misses(trial, capsys, wrong, code):
    trial[2]["miss"] = {("P/T0", "accepted"), ("P/T1", "failed"), ("P/T13", "failed")} if wrong == 3 else {
        ("P/T0", "accepted"), ("P/T1", "failed")}
    assert run_trial(trial) == code
    assert len(trial[2]["calls"]) == 28 and len(on_record(trial, "grade")) == 28
    assert f"misses: {wrong}" in (trial[1] / "judge-trial.md").read_text() and f"misses: {wrong}" in capsys.readouterr().out
    assert on_record(trial, "grade")[0]["served"] == "m-judge"


def test_the_pilot_run_grades_the_two_pilot_cases(trial):
    assert run_trial(trial, pilot=True) == 0 and {c for c, _ in trial[2]["calls"]} == {"P/T12", "P/T13"}


@pytest.mark.parametrize("word", [None, " \n"], ids=["no word file", "an empty word file"])
def test_without_the_coordinators_word_no_call_is_made(trial, word):
    (trial[1] / "judge-trial-word.md").unlink()
    if word:
        put(trial[1] / "judge-trial-word.md", word)
    assert run_trial(trial) == 2 and not trial[2]["calls"]


@pytest.mark.parametrize("rows", [[], [{"case": "P/T3", "snapshot": "start", "ok": False}]], ids=["absent", "failed"])
def test_a_case_without_a_passing_environment_check_stops_the_trial_before_any_call(trial, rows):
    path = trial[0] / "frozen/check-env.json"
    kept = [r for r in json.loads(path.read_text()) if r["case"] != "P/T3"]
    path.write_text(json.dumps(kept + rows))
    assert run_trial(trial) == 2 and not trial[2]["calls"]


def test_a_saved_grade_is_not_asked_again_and_a_new_prompt_is(trial):
    assert run_trial(trial) == 0 and run_trial(trial) == 0 and len(trial[2]["calls"]) == 28
    put(trial[0] / "prompts/judge.md", "prompt two")
    assert run_trial(trial) == 0 and len(trial[2]["calls"]) == 56


def test_a_call_stopped_midway_still_counts_and_no_call_goes_past_the_cap(trial, capsys):
    trial[2]["fail"] = {("P/T0", "accepted")}
    with pytest.raises(KeyboardInterrupt):
        run_trial(trial)
    assert len(on_record(trial, "call")) == 1 and not on_record(trial, "grade")
    with (trial[1] / "judge-trial.md").open("a") as record:
        record.write('{"event": "call"}\n' * 151)
    trial[2]["fail"], trial[2]["calls"] = set(), []
    assert run_trial(trial) == 1 and not trial[2]["calls"] and "152" in capsys.readouterr().err


def test_a_second_trial_makes_no_call_while_one_is_running(trial, capsys):
    with (trial[1] / "judge-trial.lock").open("w") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        assert run_trial(trial) == 2 and not trial[2]["calls"]
    assert "one judge trial at a time" in capsys.readouterr().err
    assert run_trial(trial) == 0


def test_judge_trial_is_a_command_with_no_path_option(monkeypatch):
    seen = []
    monkeypatch.setattr(run, "judge_trial", lambda **given: seen.append(given) or 0)
    assert run.main(["judge-trial"]) == 0 and run.main(["judge-trial", "--pilot"]) == 0
    assert seen == [{"pilot": False}, {"pilot": True}]
    with pytest.raises(SystemExit):
        run.main(["judge-trial", "--word", "x"])
    assert run.trial_folder().parts[-2:] == ("TASK-WF-part06Source-20261227-110147", "artifacts")
