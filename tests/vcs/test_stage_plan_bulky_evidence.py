"""``stage-plan`` refuses bulky evidence: the rules of ``vcs_evidence.py`` in the planner.

Path and ledger modes judge the work-tree bytes, a pathless commit the index blobs, and a
ledger candidate the blobs of its tree. Every case runs on a real temporary repository.
"""

from __future__ import annotations

import importlib
import json
import os
import re
import shutil
import subprocess
import sys

import pytest

from .conftest import SCRIPTS
from .test_crash_points import PKG, Exec, row
from .test_stage_plan import Scene

TASK = ".dev/tasks/to-do/pkg/artifacts"
MOVED = ".dev/tasks/done/pkg/artifacts"
# 400 KiB of raw log and a full copy of a retry prompt: over 1000 lines, below 1000 KB.
RAW_LOG = ("x" * 255 + "\n") * 1600
RETRY_PROMPT = "a line of the prompt\n" * 5000
LONG_LOG = "x\n" * 1001  # over the line limit at a small byte size
LINE = re.compile(r"EVIDENCE-E\d: (.*) \d+ (?:lines|bytes|spool file) > ")


@pytest.fixture
def vcs(scripts_dir):
    return importlib.import_module("vcs")


@pytest.fixture
def no_probe(scripts_dir, monkeypatch):
    """The process probe of the retry decision is not a fact these cases depend on."""
    module = importlib.import_module("vcs_plan")
    monkeypatch.setattr(module, "_live_git_processes", lambda top: [])


@pytest.fixture
def plan(vcs, repo):
    """``plan(*paths)`` is path mode; ``plan()`` plans a pathless commit of the index."""

    def run(*paths):
        return vcs.run_stage_plan(str(repo.work), list(paths) if paths else None)

    return run


def hits(result):
    """The paths of the refusal lines, one per line."""
    assert (result["status"], result.get("reason")) == ("refused", "bulky-evidence"), (
        result
    )
    assert result["commit_paths"] == [] and result["commit_argv"] == []
    assert result["add_argv"] == [] and result["pathspec_file"] is None
    lines = result["detail"].split("\n")
    found = [LINE.match(line) for line in lines]
    assert all(found), lines
    return [match.group(1) for match in found]


def stage(repo, path, content):
    repo.write(path, content)
    repo.git("add", "--", path)


# --- the two fixtures of the task -------------------------------------------------------------
@pytest.mark.parametrize("named", [True, False], ids=["path-mode", "pathless"])
@pytest.mark.parametrize(
    "path, content",
    [
        (f"{TASK}/raw.log", RAW_LOG),
        (f"{TASK}/review-input-T1-A1.md", RETRY_PROMPT),
    ],
    ids=["raw-log", "saved-prompt"],
)
def test_bulky_evidence_is_refused(repo, plan, path, content, named):
    assert content.count("\n") > 1000 and len(content) < 1000 * 1024
    stage(repo, path, content)
    result = plan(path) if named else plan()
    assert (result["status"], result.get("reason")) == ("refused", "bulky-evidence")
    assert f"EVIDENCE-E1: {path} " in result["detail"]
    assert "a line of the prompt" not in result["detail"]
    # the planner only reads: what `.dev/tasks` staging put in the index stays there
    assert repo.git("diff", "--cached", "--name-only").split() == [path]


@pytest.mark.parametrize("named", [True, False], ids=["path-mode", "pathless"])
def test_a_summary_and_an_elided_prompt_are_planned(repo, plan, named):
    paths = [f"{TASK}/review-input-T1-A1.md", f"{TASK}/t1.md"]
    stage(repo, paths[0], "start sha\n<<slot elided: name=diff lines=5000>>>\n")
    stage(
        repo,
        paths[1],
        (
            "argv: uv run pytest -q\nexit code: 0\nresult: pass\ncomplete: yes\n"
            "summary: kind=pytest kept=2 of=2 truncated=no\n"
            f"raw: .dev/evidence/pkg/t1.log sha256={'a' * 64} bytes=4 lines=2 "
            "redactions=0\n"
            f"@@ raw 1-2 sha256={'a' * 64}\nx\ny\n"
        ),
    )
    result = plan(*paths) if named else plan()
    assert result["status"] == "ok", result
    assert result["commit_paths"] == paths


@pytest.mark.parametrize("named", [True, False], ids=["path-mode", "pathless"])
def test_code_and_planning_documents_of_any_length_are_planned(repo, plan, named):
    long = "a line\n" * 3000
    paths = [
        f"{TASK}/old-plan.md",
        f"{TASK}/prior-findings.md",
        "docs/notes.log",
        "src/big.py",
    ]
    for path in paths:
        stage(repo, path, long)
    result = plan(*paths) if named else plan()
    assert result["status"] == "ok", result


# --- which bytes are judged -------------------------------------------------------------------
def test_a_file_that_grows_after_the_first_plan_is_refused_with_only(repo, plan):
    path = f"{TASK}/t1.log"
    stage(repo, path, "x\n")
    assert plan(path)["status"] == "ok"
    repo.write(path, LONG_LOG)  # not staged: `commit --only` takes the work tree
    assert hits(plan(path)) == [path]


def test_a_pathless_plan_judges_the_index_not_the_work_tree(repo, plan):
    path = f"{TASK}/t1.log"
    stage(repo, path, "x\n")
    assert plan()["status"] == "ok"
    repo.write(path, LONG_LOG)
    assert plan()["status"] == "ok"  # the index still holds the short file
    repo.git("add", "--", path)
    assert hits(plan()) == [path]  # 1001 lines, 2002 bytes
    repo.write(path, "x\n")  # a short work-tree file does not excuse the staged one
    assert hits(plan()) == [path]


@pytest.mark.parametrize("named", [True, False], ids=["path-mode", "pathless"])
def test_a_lone_carriage_return_does_not_count_as_a_line(repo, plan, named):
    path = f"{TASK}/progress-bar.log"
    repo.write(path, "")
    (repo.work / path).write_bytes(b"step\r" * 3000 + b"\n")
    repo.git("add", "--", path)
    assert (plan(path) if named else plan())["status"] == "ok"


def test_a_link_is_judged_by_its_target_text_and_never_followed(repo, plan, tmp_path):
    outside = tmp_path / "big.log"
    outside.write_text(RAW_LOG, encoding="utf-8")
    path = f"{TASK}/latest.log"
    (repo.work / path).parent.mkdir(parents=True)
    (repo.work / path).symlink_to(outside)
    assert plan(path)["status"] == "ok"
    repo.git("add", "--", path)
    assert plan()["status"] == "ok"


# --- added or changed only --------------------------------------------------------------------
def test_a_deleted_path_in_the_commit_set_is_skipped(repo, plan):
    path = f"{TASK}/old.log"
    repo.write(path, LONG_LOG)
    repo.commit("an old log")
    os.remove(repo.work / path)
    assert plan(path)["commit_paths"] == [path]
    repo.git("rm", "-q", "--cached", "--", path)
    assert plan()["commit_paths"] == [path]


def test_a_bulky_file_head_already_holds_is_refused_only_once_changed(repo, plan):
    path = f"{TASK}/old.log"
    repo.write(path, LONG_LOG)
    repo.commit("an old log")
    repo.write("a.txt", "x\n")
    assert plan(path, "a.txt")["commit_paths"] == [path, "a.txt"]
    assert plan(path)["reason"] == "no-change"
    repo.write(path, LONG_LOG + "more\n")
    assert hits(plan(path)) == [path]


def move_package(repo, *names):
    """Commit a package with two bulky logs in ``to-do``; move ``names`` to ``done``."""
    for name in ("a.log", "b.log"):
        repo.write(f"{TASK}/{name}", LONG_LOG + name + "\n")
    repo.commit("package")
    (repo.work / MOVED).mkdir(parents=True)
    for name in names:
        os.rename(repo.work / TASK / name, repo.work / MOVED / name)
    return [f"{folder}/{name}" for folder in (TASK, MOVED) for name in names]


@pytest.mark.parametrize("named", [True, False], ids=["path-mode", "pathless"])
def test_a_whole_package_move_of_unchanged_logs_is_planned(repo, plan, named):
    paths = move_package(repo, "a.log", "b.log")
    if not named:
        repo.git("add", "-A")
    result = plan(*paths) if named else plan()
    assert result["status"] == "ok", result


@pytest.mark.parametrize("named", [True, False], ids=["path-mode", "pathless"])
def test_a_part_of_a_package_or_a_copy_is_checked(repo, plan, named):
    paths = move_package(repo, "a.log")  # b.log stays behind
    if not named:
        repo.git("add", "-A")
    assert hits(plan(*paths) if named else plan()) == [f"{MOVED}/a.log"]
    shutil.copy(repo.work / TASK / "b.log", repo.work / ".dev/copy.log")
    repo.git("add", "-A")
    assert hits(plan(".dev/copy.log")) == [".dev/copy.log"]


@pytest.mark.parametrize("named", [True, False], ids=["path-mode", "pathless"])
def test_a_move_that_drops_the_rest_of_the_package_is_checked(repo, plan, named):
    paths = move_package(repo, "a.log")
    os.remove(repo.work / TASK / "b.log")  # deleted, not moved
    paths.append(f"{TASK}/b.log")
    if not named:
        repo.git("add", "-A")
    assert hits(plan(*paths) if named else plan()) == [f"{MOVED}/a.log"]


def test_a_new_package_committed_without_its_old_paths_is_checked(repo, plan):
    move_package(repo, "a.log", "b.log")
    # only the new paths are committed, so HEAD keeps the old ones: this is a copy
    assert hits(plan(f"{MOVED}/a.log")) == [f"{MOVED}/a.log"]


# --- many hits, odd names ---------------------------------------------------------------------
@pytest.mark.parametrize("named", [True, False], ids=["path-mode", "pathless"])
def test_the_detail_stops_at_the_list_cap(repo, plan, vcs, named):
    paths = [f"{TASK}/t{i:03}.log" for i in range(201)]
    for path in paths:
        repo.write(path, LONG_LOG)
    repo.git("add", "--", ".dev")
    result = plan(*paths) if named else plan()
    # pathless: over the list cap, and still named as bulky, not as too-many-paths
    assert hits(result) == paths[:200]
    assert result["truncated"] is True
    assert json.loads(vcs.emit_text(result))["reason"] == "bulky-evidence"


def test_very_long_names_keep_the_reason(repo, plan, vcs):
    folder = f".dev/{'d' * 200}/{'e' * 200}"
    paths = [f"{folder}/{i:03}.log" for i in range(200)]
    for path in paths:
        repo.write(path, LONG_LOG)
    result = plan(*paths)
    assert result["truncated"] is True
    assert json.loads(vcs.emit_text(result))["reason"] == "bulky-evidence"


@pytest.mark.parametrize(
    "name, shown",
    [
        ("has space.log", "has space.log"),
        ("line\nbreak.log", "line\\nbreak.log"),
        (os.fsdecode(b"odd\xff.log"), "odd\\udcff.log"),
    ],
    ids=["space", "newline", "non-utf8"],
)
def test_an_odd_name_gives_one_line(repo, plan, name, shown):
    path = f".dev/{name}"
    repo.write(path, LONG_LOG)
    repo.git("add", "--", path)
    result = plan()
    assert result["detail"].count("\n") == 0
    assert f"EVIDENCE-E1: .dev/{shown} " in result["detail"]


def test_a_forced_spool_file_is_refused(repo, plan):
    path = ".dev/evidence/run/x.txt"
    repo.write(".gitignore", ".dev/evidence/\n")
    repo.write(path, "x\n")
    repo.git("add", "-f", "--", path)
    assert "EVIDENCE-E4: " in plan()["detail"]
    assert "EVIDENCE-E4: " in plan(path)["detail"]


# --- what cannot be checked is never ok -------------------------------------------------------
@pytest.mark.skipif(os.geteuid() == 0, reason="root reads every file")
def test_an_unreadable_file_is_a_failed_lookup(repo, vcs, capsys):
    path = f"{TASK}/t1.log"
    repo.write(path, "x\n")
    (repo.work / path).chmod(0)
    args = ["stage-plan", "--cwd", str(repo.work), "--path", path]
    assert vcs.main(args) == vcs.EXIT_LOOKUP
    assert capsys.readouterr().out == ""


def test_a_pipe_in_place_of_a_file_is_a_failed_lookup(repo, plan, vcs):
    path = f"{TASK}/t1.log"
    repo.write(path, "x\n")
    repo.commit("log")
    os.remove(repo.work / path)
    os.mkfifo(repo.work / path)
    with pytest.raises(vcs.LookupFailed):
        plan(path)


@pytest.mark.parametrize(
    "verb, named", [("cat-file", False), ("hash-object", True)], ids=["cat", "hash"]
)
def test_a_git_read_that_fails_is_a_failed_lookup(repo, vcs, verb, named):
    path = f"{TASK}/t1.log"
    stage(repo, path, LONG_LOG)

    class Broken(vcs.GitRunner):
        def run(self, argv, **kw):
            return (128, "") if argv[0] == verb else super().run(argv, **kw)

    with pytest.raises(vcs.LookupFailed):
        vcs.run_stage_plan(
            str(repo.work), [path] if named else None, make_runner=Broken
        )


# --- ledger mode ------------------------------------------------------------------------------
def managed_scene(repo, vcs):
    repo.write("src/a.py", "old\n")
    repo.commit("base")
    s = Scene(repo, vcs, managed=True)
    s.start("1")
    repo.write("src/a.py", "new\n")
    s.accept("1", ["src/a.py"])
    return s, f".dev/tasks/to-do/{s.slug}/artifacts/t1.log"


def test_ledger_mode_refuses_a_bulky_package_file(repo, vcs):
    s, log = managed_scene(repo, vcs)
    repo.write(log, LONG_LOG)
    result = s.plan()
    assert hits(result) == [log]
    assert result["tasks"] == ["1"] and result["candidate_tree"] is None


def test_the_candidate_tree_blobs_are_judged(repo, vcs):
    s, log = managed_scene(repo, vcs)
    repo.write(log, "short\n")
    first = s.plan()
    assert first["status"] == "ok", first
    s.side.prepared("1", key=first["key"], parent=first["parent"])
    assert s.plan(candidate=True)["candidate_tree"]
    # a filter makes the stored blob long while the work-tree file stays short, so only
    # the check over the tree can see it
    repo.write(".gitattributes", "*.log filter=grow\n")
    repo.git("config", "filter.grow.clean", "cat >/dev/null; seq 1 1001")
    result = s.plan(candidate=True)
    assert hits(result) == [log]
    assert result["candidate_tree"] is None and result["key"] == first["key"]


# --- the helper as installed: a copy of the skill's scripts folder ----------------------------
def test_a_copied_scripts_folder_finds_the_policy(repo, tmp_path):
    folder = tmp_path / "skill" / "scripts"
    shutil.copytree(SCRIPTS, folder, ignore=shutil.ignore_patterns("__pycache__"))
    repo.write(f"{TASK}/t1.log", LONG_LOG)
    done = subprocess.run(
        [sys.executable, str(folder / "vcs.py"), "stage-plan", "--path"]
        + [f"{TASK}/t1.log"],
        cwd=repo.work,
        capture_output=True,
        text=True,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )
    assert done.returncode == 0, done.stderr
    assert json.loads(done.stdout)["reason"] == "bulky-evidence"


# --- the retry after a bulky-evidence refusal -------------------------------------------------
LOG = f"{PKG}/artifacts/t1-test.log"


def refused_for_bulk(repo, vcs, reason="bulky-evidence", staged=False):
    """A managed run whose first plan refused ``LOG``, with the executor's refused line."""
    for name in ("src/a.py", f"{PKG}/plan1.md", f"{PKG}/source.md"):
        repo.write(name, "old\n")
    repo.git("add", "src/a.py")
    repo.git("commit", "-q", "-m", "base")
    ex = Exec(Scene(repo, vcs, True), repo, vcs, True)
    ex.task()
    repo.write(LOG, LONG_LOG)
    if staged:  # .dev/tasks is always staged
        repo.git("add", ".dev/tasks")
    ex.new_run()
    refusal = ex.s.plan()
    assert hits(refusal) == [LOG]
    ex.s.side.refused("1", key=refusal["key"], attempt=1, reason=reason)
    ex.new_run()
    return ex


def replace_with_summary(repo):
    (repo.work / LOG).unlink()
    repo.write(f"{PKG}/artifacts/t1-test.md", "result: pass\n")


@pytest.mark.parametrize("staged", [False, True], ids=["untracked", "staged"])
def test_a_repaired_bulky_refusal_is_retried_and_commits(repo, vcs, staged, no_probe):
    ex = refused_for_bulk(repo, vcs, staged=staged)
    replace_with_summary(repo)
    assert row(ex.only()) == ("refused", "retry", "retry-allowed")
    ex.attempt()


def test_a_changed_product_path_is_not_retried_after_a_bulky_refusal(
    repo, vcs, no_probe
):
    ex = refused_for_bulk(repo, vcs)
    replace_with_summary(repo)
    repo.write("src/a.py", "not reviewed\n")
    assert row(ex.only()) == ("refused", "stop-unsettled", "candidate-changed")


@pytest.mark.parametrize("product", ["new\n", "not reviewed\n"])
def test_a_cited_bulky_refusal_is_never_retried(repo, vcs, product, no_probe):
    ex = refused_for_bulk(repo, vcs, reason="bulky-evidence-cited")
    replace_with_summary(repo)
    repo.write("src/a.py", product)
    assert row(ex.only()) == ("refused", "stop-unsettled", "bulky-evidence-cited")
    plan = ex.s.plan()
    assert (plan["status"], plan["reason"]) == ("refused", "bulky-evidence-cited")


@pytest.mark.parametrize("reason", ["bulky-evidence", "bulky-evidence-cited"])
def test_the_sidecar_refused_line_takes_both_reasons(scripts_dir, reason):
    plan = importlib.import_module("vcs_plan")
    key = "a" * 64
    line = f"T1: commit refused key={key} attempt=1 reason={reason}\n"
    assert plan.parse_sidecar(line).terminal[key].reason == reason
