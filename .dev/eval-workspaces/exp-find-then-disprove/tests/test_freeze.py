"""Freeze, verify and the launch marker (`ftd/freeze.py`), on a made-up repository under a temporary folder."""

import json
import os
import shutil
import subprocess
import sys

import pytest
from ftd import formats, freeze, robustness
from test_arm_a_purity import ROOT, named, read
from test_verdict import baseline

import superclaude

STUDY = "study-1"
EVAL = "src/superclaude/cli/review/decide/eval"
SKILL = "src/superclaude/skills/ccsession-tag"
FIXED = [f"{EVAL}/{name}.py" for name in ("runner_supervisor", "runner_env", "evidence", "proxy", "calls")]
FIXED += ["src/superclaude/cli/pipeline/process.py"]
FIXED += [f"{SKILL}/{name}" for name in ("local-gateway-alias-proxy.py", "models.py", "ccsession-models.json")]
REQUIRED = ["plan/analysis-plan.md", "plan/pass-rule.json", "plan/arms.json", "cases/case-list.jsonl", "wordlist.txt"]
CASE, PROMPT = "cases/scored/c01/task.md", "prompts/find.txt"
SCORER, PLAN = "ftd/score.py", "plan/analysis-plan.md"
IMPORTED = "src/superclaude/cli/safety_route.py"


class Tree:
    """A made-up repository that holds everything a freeze needs."""

    def __init__(self, repo):
        self.repo, self.experiment = repo, repo / "exp"
        for name in [*REQUIRED, CASE, PROMPT]:
            self.write(self.experiment / name, f"{name}\n")
        self.write(self.experiment / SCORER, "from superclaude.cli.safety_route import scan_text\n")
        self.write(self.experiment / "ftd/__init__.py", "")
        self.write(self.experiment / "score_study.py", "import sys\nfrom superclaude.pkg import part, value\n")
        for name in [*FIXED, IMPORTED]:
            self.write(repo / name, "x = 1\n")
        self.write(repo / IMPORTED, "from superclaude.deeper import thing\n")
        for name in ("__init__.py", "cli/__init__.py", "pkg/__init__.py", "pkg/part.py", "deeper.py"):
            self.write(repo / "src/superclaude" / name, "")

    def write(self, path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def path(self, name):
        """A file by its name in the experiment folder, or from the repository when it starts with `src/`."""
        return (self.repo if name.startswith("src/") else self.experiment) / name

    def relative(self, name):
        return self.path(name).relative_to(self.repo).as_posix()

    def freeze(self, study=STUDY):
        return freeze.write_freeze(self.repo, self.experiment, study)["root_hash"]

    def verify(self, root_hash, study=STUDY):
        return freeze.verify(self.repo, self.experiment, study, root_hash)


@pytest.fixture
def tree(tmp_path):
    return Tree(tmp_path / "repo")


def failed(tree, root_hash, name, study=STUDY):
    assert tree.verify(root_hash, study) == {
        "passed": False, "first_differing_file": tree.relative(name), "study": study, "root_hash": root_hash,
    }


def test_freeze_then_verify_passes_and_the_root_hash_does_not_hold_the_study_name(tree):
    root_hash = tree.freeze()
    assert tree.verify(root_hash) == {
        "passed": True, "first_differing_file": None, "study": STUDY, "root_hash": root_hash,
    }
    assert tree.freeze() == root_hash == tree.freeze("another")
    saved = json.loads(tree.path("plan/freeze.json").read_text())
    assert list(saved) == ["files", "format", "root_hash", "study"] and saved["study"] == "another"


@pytest.mark.parametrize("name", [CASE, PROMPT, PLAN, SCORER, IMPORTED])
def test_one_changed_byte_is_named(tree, name):
    root_hash = tree.freeze()
    tree.path(name).write_bytes(tree.path(name).read_bytes() + b" ")
    failed(tree, root_hash, name)


def test_a_missing_and_a_new_file_are_named_and_a_restored_file_passes(tree):
    root_hash = tree.freeze()
    before = tree.path(CASE).read_bytes()
    tree.path(CASE).write_bytes(b"other")
    tree.path(CASE).write_bytes(before)
    assert tree.verify(root_hash)["passed"]
    tree.path(CASE).unlink()
    failed(tree, root_hash, CASE)
    tree.path(CASE).write_bytes(before)
    tree.write(tree.path("prompts/new.txt"), "new\n")
    failed(tree, root_hash, "prompts/new.txt")


def test_the_set_holds_the_direct_imports_and_the_fixed_list_and_no_import_of_an_import(tree):
    tree.freeze()
    files = json.loads(tree.path("plan/freeze.json").read_text())["files"]
    outside = sorted(name for name in files if name.startswith("src/"))
    imported = ["__init__.py", "cli/__init__.py", "cli/safety_route.py", "pkg/__init__.py", "pkg/part.py"]
    assert outside == sorted([*FIXED, *(f"src/superclaude/{name}" for name in imported)])
    inside = sorted(name.removeprefix("exp/") for name in files if name.startswith("exp/"))
    assert inside == sorted([*REQUIRED, CASE, PROMPT, SCORER, "ftd/__init__.py", "score_study.py"])


@pytest.mark.parametrize("name", [*REQUIRED, CASE, PROMPT, *FIXED])
def test_a_missing_required_or_fixed_file_refuses_the_freeze(tree, name):
    tree.path(name).unlink()
    with pytest.raises(freeze.Refused):
        tree.freeze()
    assert not tree.path("plan/freeze.json").exists()


def test_an_unresolved_import_refuses_the_freeze(tree):
    tree.write(tree.path("ftd/extra.py"), "import superclaude.absent\n")
    with pytest.raises(freeze.Refused, match="superclaude.absent"):
        tree.freeze()


def test_an_edited_root_hash_and_another_study_are_refused(tree):
    root_hash = tree.freeze()
    path = tree.path("plan/freeze.json")
    saved = json.loads(path.read_text())
    path.write_text(json.dumps(saved | {"root_hash": "0" * 64}))
    failed(tree, root_hash, "plan/freeze.json")
    failed(tree, "0" * 64, "plan/freeze.json")
    tree.freeze("second")
    failed(tree, root_hash, "plan/freeze.json")


def linked_folder(tree, name):
    real = tree.path(name)
    moved = tree.repo / "moved"
    shutil.move(real, moved)
    real.symlink_to(moved)


def link_under_ftd(tree, name):
    tree.path(name).symlink_to(tree.repo / "src")


@pytest.mark.parametrize(
    ("change", "name", "named"),
    [
        (linked_folder, "cases/scored", "cases/scored"),
        (linked_folder, "prompts", "prompts"),
        (link_under_ftd, "ftd/linked", "ftd/linked"),
        (linked_folder, "wordlist.txt", "wordlist.txt"),
    ],
)
def test_a_link_is_refused_at_freeze_and_at_verify(tree, change, name, named):
    root_hash = tree.freeze()
    change(tree, name)
    failed(tree, root_hash, named)
    with pytest.raises(freeze.Refused):
        tree.freeze()


def test_a_broken_scorer_file_and_an_unparseable_new_one_are_named(tree):
    root_hash = tree.freeze()
    tree.write(tree.path("ftd/broken.py"), "def (\n")
    failed(tree, root_hash, "ftd/broken.py")
    tree.path(SCORER).write_text("def (\n")
    failed(tree, root_hash, SCORER)


def change_case(tree):
    tree.path(CASE).write_text("changed")


def new_link(tree):
    link_under_ftd(tree, "ftd/linked")


def damaged_freeze_file(tree):
    tree.path("plan/freeze.json").write_text('{"study": 1, "study": 2}')


def no_freeze_file(tree):
    tree.path("plan/freeze.json").unlink()


@pytest.mark.parametrize("change", [change_case, new_link, damaged_freeze_file, no_freeze_file])
def test_every_verify_failure_makes_a_check_record_the_scorer_turns_into_integrity(tree, change):
    root_hash = tree.freeze()
    change(tree)
    record = {"format": "ftd-check/1", "moment": "start", **tree.verify(root_hash)}
    check = formats.validate("ftd-check/1", record)
    outcome = robustness.verdict([], [], [], [check], None, STUDY, root_hash)
    assert (outcome["verdict"], outcome["reason"]) == ("FAIL", "integrity")


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads every folder")
@pytest.mark.parametrize("name", ["cases/scored/closed", "prompts/closed", "ftd/closed"])
def test_a_folder_that_cannot_be_read_is_named_and_not_skipped(tree, name):
    root_hash = tree.freeze()
    closed = tree.path(name)
    tree.write(closed / "hidden.py", "x = 1\n")
    closed.chmod(0)
    try:
        failed(tree, root_hash, name)
        with pytest.raises(freeze.Refused, match="cannot be read"):
            tree.freeze()
    finally:
        closed.chmod(0o755)


def test_a_folder_without_an_init_file_does_not_hide_the_module_beside_it(tree):
    (tree.repo / "src/superclaude/pkg/part").mkdir()
    tree.freeze()
    assert "src/superclaude/pkg/part.py" in json.loads(tree.path("plan/freeze.json").read_text())["files"]
    tree.write(tree.path("ftd/extra.py"), "import superclaude.pkg.part\n")
    tree.freeze()


MARKER = f"markers/{STUDY}.json"


def git(repo, *arguments):
    settings = ("user.name=t", "user.email=t@example.invalid", "commit.gpgsign=false", "core.hooksPath=/dev/null")
    command = ["git", "-C", str(repo), *(part for setting in settings for part in ("-c", setting)), *arguments]
    subprocess.run(command, check=True, capture_output=True)


def commit(tree, message="saved"):
    git(tree.repo, "add", "-A")
    git(tree.repo, "commit", "--allow-empty", "-m", message)


@pytest.fixture
def made(tree, monkeypatch):
    """The made-up tree as a git repository with one commit, and `superclaude` as if loaded from it."""
    git(tree.repo, "init", "-b", "main")
    commit(tree)
    monkeypatch.setattr(superclaude, "__file__", str(tree.repo / "src/superclaude/__init__.py"))
    return tree


def files(tree):
    return {path: path.read_bytes() for path in tree.repo.rglob("*") if path.is_file() and ".git" not in path.parts}


def refused(tree, study=STUDY):
    before = files(tree)
    with pytest.raises(freeze.Refused) as error:
        freeze.freeze(tree.repo, tree.experiment, study)
    assert files(tree) == before
    return str(error.value)


def rows(tree, scored):
    path = tree.path(f"results/{STUDY}/rows.jsonl")
    path.parent.mkdir(parents=True)
    row = baseline().records()[1][0]
    formats.write_records(path, "ftd-repeat-row/1", [{**row, "scored": scored}])


def only_a_marker(tree):
    tree.write(tree.path(MARKER), "{}")


def only_a_launch_record(tree):
    tree.write(tree.path(f"private/{STUDY}/deep/record"), "x")


def only_a_private_link(tree):
    path = tree.path(f"private/{STUDY}/link")
    path.parent.mkdir(parents=True)
    path.symlink_to(tree.repo / "absent")


def only_a_scored_row(tree):
    rows(tree, True)


def unreadable_rows(tree):
    tree.write(tree.path(f"results/{STUDY}/rows.jsonl"), "not a row\n")


@pytest.mark.parametrize(
    "change", [only_a_marker, only_a_launch_record, only_a_private_link, only_a_scored_row, unreadable_rows]
)
def test_a_used_study_name_is_refused_and_no_file_changes(made, change):
    change(made)
    refused(made)


def test_unscored_rows_and_an_empty_private_folder_do_not_refuse_and_a_second_name_is_accepted(made):
    rows(made, False)
    made.path(f"private/{STUDY}/empty").mkdir(parents=True)
    record = freeze.freeze(made.repo, made.experiment, STUDY)
    saved = made.path(MARKER).read_text()
    assert json.loads(saved) == {"study": STUDY, "root_hash": record["root_hash"]}
    refused(made)
    freeze.freeze(made.repo, made.experiment, "second")
    assert made.path(MARKER).read_text() == saved


@pytest.mark.parametrize("study", ["", "../x", ".hidden", "a b", "a/b"])
def test_a_study_name_that_is_not_plain_is_refused(made, study):
    refused(made, study)


def test_a_folder_outside_a_git_repository_is_refused(tree, monkeypatch):
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tree.repo.parent))
    refused(tree)


def deleted_from_disk(tree):
    tree.path(MARKER).unlink()


def deleted_in_a_later_commit(tree):
    tree.path(MARKER).unlink()
    commit(tree, "deleted")


@pytest.mark.parametrize("change", [deleted_from_disk, deleted_in_a_later_commit])
def test_a_marker_that_was_committed_once_still_refuses(made, change):
    only_a_marker(made)
    commit(made)
    change(made)
    refused(made)


def test_a_marker_of_a_merged_side_branch_and_a_shallow_clone_are_refused(made, tmp_path):
    git(made.repo, "switch", "-c", "side")
    only_a_marker(made)
    commit(made)
    deleted_in_a_later_commit(made)
    git(made.repo, "switch", "main")
    commit(made, "main moves on")
    git(made.repo, "merge", "--no-ff", "-m", "joined", "side")
    refused(made)
    clone = tmp_path / "clone"
    git(tmp_path, "clone", "--depth", "1", f"file://{made.repo}", str(clone))
    with pytest.raises(freeze.Refused, match="shallow"):
        freeze.freeze(clone, clone / "exp", "second")


@pytest.mark.parametrize("earlier", [False, True])
def test_a_failed_marker_write_leaves_no_marker_and_the_freeze_file_as_it_was(made, monkeypatch, earlier):
    if earlier:
        freeze.freeze(made.repo, made.experiment, "earlier")
    before = files(made)

    def fail(*arguments):
        raise OSError("no space")

    monkeypatch.setattr(os, "link", fail)
    with pytest.raises(OSError, match="no space"):
        freeze.freeze(made.repo, made.experiment, STUDY)
    assert files(made) == before


def start(tree):
    return freeze.check_start(tree.repo, tree.experiment, STUDY)


def frozen(tree):
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]


def test_a_start_passes_after_the_freeze_file_and_the_marker_are_committed(made):
    root_hash = frozen(made)
    commit(made)
    assert start(made) == {"passed": True, "first_differing_file": None, "study": STUDY, "root_hash": root_hash}


def no_marker(tree):
    tree.path(MARKER).unlink()


def marker_of(study=STUDY, root_hash=None):
    def change(tree):
        saved = json.loads(tree.path(MARKER).read_text())
        tree.path(MARKER).write_text(json.dumps({"study": study, "root_hash": root_hash or saved["root_hash"]}))
        commit(tree)

    return change


def not_committed(name):
    def change(tree):
        git(tree.repo, "rm", "--cached", tree.relative(name))
        git(tree.repo, "commit", "-m", "untracked")

    return change


def differs_from_head(name):
    def change(tree):
        tree.path(name).write_bytes(tree.path(name).read_bytes() + b"\n")

    return change


def linked_marker(tree):
    moved = tree.repo / "moved.json"
    shutil.move(tree.path(MARKER), moved)
    tree.path(MARKER).symlink_to(moved)


@pytest.mark.parametrize(
    "change",
    [
        no_marker, marker_of(root_hash="0" * 64), marker_of(study="other"), not_committed(MARKER),
        not_committed("plan/freeze.json"), differs_from_head(MARKER), differs_from_head("plan/freeze.json"),
        change_case, linked_marker,
    ],
)
def test_a_start_is_refused(made, change):
    frozen(made)
    commit(made)
    change(made)
    with pytest.raises(freeze.Refused):
        start(made)


def test_a_start_is_refused_when_superclaude_is_loaded_from_elsewhere(made, monkeypatch, tmp_path):
    frozen(made)
    commit(made)
    monkeypatch.setattr(superclaude, "__file__", str(tmp_path / "superclaude/__init__.py"))
    with pytest.raises(freeze.Refused, match="src"):
        start(made)


def earlier_study(tree, study, text=None):
    tree.write(tree.path(f"markers/{study}.json"), json.dumps({"study": study, "root_hash": "0" * 64}))
    if text is not None:
        tree.write(tree.path(f"results/{study}/result.md"), text)


def outcomes(tree):
    return [(found["study"], found["outcome"]) for found in freeze.listing(tree.experiment)]


def test_the_listing_shows_every_marker_in_file_name_order_with_its_committed_outcome(made):
    earlier_study(made, "b-study")
    earlier_study(made, "a-study", "text\nFAIL\n")
    assert outcomes(made) == [("a-study", "no result"), ("b-study", "no result")]
    commit(made)
    assert outcomes(made) == [("a-study", "FAIL"), ("b-study", "no result")]
    made.path("results/a-study/result.md").write_text("PASS\n")
    made.write(made.path("results/b-study/result.md"), "PASS\n")
    assert outcomes(made) == [("a-study", "FAIL"), ("b-study", "no result")]
    shutil.rmtree(made.path("results"))
    assert outcomes(made) == [("a-study", "FAIL"), ("b-study", "no result")]


def test_a_repository_with_no_commit_shows_no_result(tree):
    git(tree.repo, "init", "-b", "main")
    earlier_study(tree, "a-study", "PASS\n")
    assert outcomes(tree) == [("a-study", "no result")]


def test_outside_a_git_repository_the_listing_reads_the_disk(tree):
    earlier_study(tree, "a-study", "text\nPASS\n")
    earlier_study(tree, "b-study", "PASS\nmore\n")
    assert outcomes(tree) == [("a-study", "PASS"), ("b-study", "no result")]


def test_a_repository_that_git_cannot_read_is_an_error_and_not_a_disk_read(tree):
    earlier_study(tree, "a-study", "PASS\n")
    tree.write(tree.repo / ".git", "broken")
    with pytest.raises(freeze.BadInput):
        freeze.listing(tree.experiment)


def command(tree, *arguments):
    return freeze.main(list(arguments), tree.repo, tree.experiment)


def test_each_command_exits_0_when_it_is_done(made, capsys):
    assert command(made, "freeze", "--study", STUDY) == 0
    root_hash = json.loads(made.path(MARKER).read_text())["root_hash"]
    commit(made)
    assert command(made, "verify", "--study", STUDY) == 0
    assert command(made, "check-start", "--study", STUDY) == 0
    assert command(made, "markers") == 0
    printed = capsys.readouterr().out
    assert printed.count(root_hash) == 3 and f"{STUDY}: no result\n" in printed


def test_a_refused_command_and_a_differing_file_exit_1_and_write_no_file(made, capsys):
    assert command(made, "verify", "--study", STUDY) == 1
    assert command(made, "freeze", "--study", STUDY) == 0
    before = files(made)
    assert command(made, "freeze", "--study", STUDY) == 1
    assert command(made, "freeze", "--study", "../x") == 1
    assert command(made, "check-start", "--study", STUDY) == 1
    assert files(made) == before
    change_case(made)
    before = files(made)
    assert command(made, "verify", "--study", STUDY) == 1
    assert made.relative(CASE) in capsys.readouterr().err
    assert files(made) == before


@pytest.mark.parametrize("arguments", [[], ["nothing"], ["freeze"], ["markers", "--study", STUDY]])
def test_wrong_usage_exits_2_and_writes_no_file(made, arguments):
    before = files(made)
    assert command(made, *arguments) == 2
    assert files(made) == before


def test_unreadable_input_and_any_other_error_exit_2(made, monkeypatch, capsys):
    made.write(made.path("markers/bad.json"), "not json")
    assert command(made, "markers") == 2

    def fail(*arguments):
        raise RuntimeError("broken")

    monkeypatch.setattr(freeze, "write_freeze", fail)
    before = files(made)
    assert command(made, "freeze", "--study", STUDY) == 2
    assert files(made) == before and "RuntimeError" in capsys.readouterr().err


def test_the_script_starts_the_command():
    script = ROOT / "freeze_study.py"
    environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    done = subprocess.run(
        [sys.executable, str(script), "--help"], env=environment, capture_output=True, text=True, check=False
    )
    assert done.returncode == 0 and "check-start" in done.stdout


def test_no_new_file_names_a_model_family_and_the_documents_name_the_new_files():
    new = ["ftd/freeze.py", "freeze_study.py", "tests/test_freeze.py"]
    changed = [*new, "README.md", "LEFT-OUT-RULES.md"]
    assert {path: named(read(path)) for path in changed} == dict.fromkeys(changed, [])
    assert [path for path in new if f"`{path}`" not in read("README.md")] == []
    rules = read("LEFT-OUT-RULES.md").partition("## Freeze, verify and the launch marker")[2]
    assert [n for n in range(1, 12) if f"\n- P{n}: " not in rules] == []


@pytest.mark.parametrize("value", [{}, {"study": "../x"}, {"study": 1}, [1]])
def test_a_marker_that_is_not_a_marker_stops_the_listing(tree, value):
    tree.write(tree.path("markers/one.json"), json.dumps(value))
    with pytest.raises(freeze.BadInput):
        freeze.listing(tree.experiment)
