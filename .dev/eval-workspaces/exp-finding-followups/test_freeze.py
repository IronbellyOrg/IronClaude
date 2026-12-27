"""Tests for the code export and the freeze of the finding follow-ups experiment (issue 1674, part 7)."""

import hashlib
import json
import pathlib

import freeze
import issues
import pytest
from test_answer import finding, issue, new_repo
from test_notes import git, save

PKG = "TASK-WF-x-20261214-150147"
CITED = f".dev/tasks/done/{PKG}/artifacts/t1-green.md"
HIDDEN = (f".dev/tasks/done/{PKG}/artifacts/retries/T1/notes.md", f".dev/tasks/done/{PKG}/progress.md",
          f".dev/reflect/pre-x/{PKG}.md", f".dev/tasks/done/{PKG}/artifacts/final-review.md")


def sha(data):
    return hashlib.sha256(data).hexdigest()


# --- Task 1: the code export ------------------------------------------------


@pytest.fixture
def world(tmp_path):
    """A repository that ignores `lib/` and still tracks a file below it, with a snapshot of two issues."""
    repo = new_repo(tmp_path)
    (repo / "src/lib").mkdir(parents=True)
    (repo / ".gitignore").write_text("lib/\n", encoding="utf-8")
    (repo / "src/lib/cards.py").write_text("def fill_prompt():\n    return 1\n", encoding="utf-8")
    git(repo, "add", "-f", "src/lib/cards.py")
    files = {"src/a.py": "a = 1\n", ".claude/agents/x.md": "x\n", ".dev/other.md": "other\n", CITED: "cited\n"}
    pool = save(repo, dict(files, **dict.fromkeys(HIDDEN, "hidden\n")))
    issues.write_snapshot([issue(1), issue(2)], tmp_path / "local" / "issues")
    findings = [finding(n, "a text", path=path) for n, path in enumerate(("src/a.py", CITED, *HIDDEN), 2)]
    return repo, pool, findings, tmp_path / "local" / "issues", tmp_path / "out" / "export"


def export(world, **more):
    repo, pool, findings, issues_dir, out = world
    given = dict(repo=repo, pool=pool, findings=findings, issues_dir=issues_dir, out_dir=out)
    return freeze.build_export(**dict(given, **more))


def names(folder):
    return sorted(str(path.relative_to(folder)) for path in folder.rglob("*") if path.is_file())


def test_export_holds_the_tracked_files_of_the_commit_and_one_cited_file_alone(world):
    listed = export(world)
    out = world[4]
    assert names(out) == sorted([".gitignore", CITED, "issues/index.tsv", "issues/issue-1.md", "issues/issue-2.md",
                                 "src/a.py", "src/lib/cards.py"])
    assert (out / "src/lib/cards.py").read_bytes() == (world[0] / "src/lib/cards.py").read_bytes()
    assert listed == sorted((name, sha((out / name).read_bytes())) for name in names(out))


def test_export_holds_no_dev_or_dot_folder_file_by_default(world):
    repo, pool, _, issues_dir, out = world
    freeze.build_export(repo, pool, [], issues_dir, out)
    assert not [name for name in names(out) if name.startswith((".dev/", ".claude/"))]


def test_export_holds_the_issue_index_and_one_file_per_issue(world):
    export(world)
    out, issues_dir = world[4], world[3]
    for name in ("index.tsv", "issue-1.md", "issue-2.md"):
        assert (out / "issues" / name).read_bytes() == (issues_dir / name).read_bytes()
    assert not (out / "issues" / "snapshot.json").exists()


def test_export_reads_the_commit_and_never_the_working_folder(world):
    (world[0] / "src/a.py").write_text("a = 2\n", encoding="utf-8")
    (world[0] / "src/new.py").write_text("new\n", encoding="utf-8")
    export(world)
    assert (world[4] / "src/a.py").read_text(encoding="utf-8") == "a = 1\n"
    assert not (world[4] / "src/new.py").exists()


def test_export_refuses_a_folder_inside_the_repository_or_one_that_exists(world, tmp_path):
    with pytest.raises(ValueError, match="inside"):
        export(world, out_dir=world[0] / "export")
    assert not (world[0] / "export").exists()
    world[4].mkdir(parents=True)
    with pytest.raises(ValueError, match="exists"):
        export(world)
    assert names(world[4]) == []
    link = tmp_path / "link"
    link.symlink_to(tmp_path / "no-target")
    with pytest.raises(ValueError, match="exists"):
        export(world, out_dir=link)
    assert not (tmp_path / "no-target").exists()


def test_a_failure_midway_leaves_no_export(world, tmp_path, monkeypatch):
    with pytest.raises(OSError):
        export(world, issues_dir=tmp_path / "no-such-folder")
    with monkeypatch.context() as patch:  # every file is written, then the last step fails
        patch.setattr(pathlib.Path, "rename", lambda self, target: (_ for _ in ()).throw(OSError("injected")))
        with pytest.raises(OSError, match="injected"):
            export(world)
    assert not world[4].exists() and not list(world[4].parent.glob("*"))
    assert export(world)  # and a later call still builds it


def test_a_link_at_the_part_folder_is_never_written_through(world, tmp_path):
    target = tmp_path / "victim"
    (target / "src").mkdir(parents=True)
    (target / "src/a.py").write_text("victim\n", encoding="utf-8")
    world[4].parent.mkdir(parents=True)
    world[4].with_name(world[4].name + ".part").symlink_to(target)
    with pytest.raises(FileExistsError):
        export(world)
    assert names(target) == ["src/a.py"] and (target / "src/a.py").read_text(encoding="utf-8") == "victim\n"
    assert not world[4].is_symlink() and not world[4].exists()


# --- Task 2: the freeze, its check and the void rule --------------------------

GATES = ("starter confirmed", "lib search", "known match", "helper runs", "replies parse", "served models",
         "no leak", "proof failures")
MODELS = {"answer": "claude-sonnet-5-6", "reader-1": "gpt-6.1-sol", "reader-2": "qwen4-max"}
HELPERS = {"answer": "decide-seat-claude-sonnet-5-6", "reader-1": "decide-seat-gpt-6-1-sol",
           "reader-2": "decide-seat-qwen4-max"}
TRIAL = {"gates": dict.fromkeys(GATES, True), "calls": [], "served_models": MODELS}
AGENTS = pathlib.PurePosixPath(".claude", "agents")


def test_the_helper_names_are_one_fixed_list_with_every_role_of_the_pass_rule():
    """A served-model spelling corrected in pass-rule.json (reading R5) must not rename a helper."""
    rule = json.loads((pathlib.Path(freeze.__file__).parent / "pass-rule.json").read_text(encoding="utf-8"))
    assert freeze.HELPERS == HELPERS and set(HELPERS) == set(rule["models"])


@pytest.fixture
def frozen(tmp_path):
    """An experiment folder inside a made-up repository, a made-up export and the three helper definitions."""
    repo = new_repo(tmp_path)
    folder = repo / ".dev" / "eval-workspaces" / "exp"
    texts = dict.fromkeys(("PLAN.md", "pass-rule.json", "prompts/answer.md", "prompts/reader.md", "steps.py",
                           "test_steps.py", "trial.json", "local/issues/snapshot.json"), "text\n")
    texts["cases.json"] = json.dumps({"packages": [{"package": "p1", "role": "stage1"},
                                                   {"package": "p2", "role": "stage2"},
                                                   {"package": "p3", "role": "pilot"}]})
    texts.update({f"local/packets/answer-{name}.md": f"packet {name}\n" for name in ("p1", "p2")})
    for name, text in texts.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text, encoding="utf-8")
    save(repo, {"src/a.py": "a = 1\n", ".dev/other.md": "other\n", ".gitignore": f"{AGENTS}/\n"})
    (repo / AGENTS).mkdir(parents=True)
    for name in HELPERS.values():
        (repo / AGENTS / f"{name}.md").write_text(
            f"---\nname: {name}\nmodel: gateway-{name}\neffort: high\n---\nbody\n", encoding="utf-8")
    export_dir = tmp_path / "export"
    export_dir.mkdir()
    (export_dir / "a.py").write_text("a = 1\n", encoding="utf-8")
    return repo, folder, export_dir, [("a.py", sha(b"a = 1\n"))]


def make(frozen, trial=TRIAL):
    repo, folder, _, export_list = frozen
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)


def freeze_now(frozen):
    """What the `freeze` step does: write the export list and freeze.json."""
    folder = frozen[1]
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
    (folder / "freeze.json").write_text(json.dumps(make(frozen)), encoding="utf-8")


def check(frozen, **more):
    repo, folder, export_dir, _ = frozen
    return freeze.check(folder, repo, export_dir, **more)


def test_the_freeze_holds_every_frozen_file_the_commit_and_the_helpers(frozen):
    repo, folder = frozen[0], frozen[1]
    got = make(frozen)
    assert sorted(got["files"]) == sorted(
        ["PLAN.md", "pass-rule.json", "prompts/answer.md", "prompts/reader.md", "steps.py", "test_steps.py",
         "cases.json", "trial.json", "local/packets/answer-p1.md", "local/packets/answer-p2.md",
         "local/issues/snapshot.json"])
    assert got["files"]["PLAN.md"] == sha(b"text\n")
    assert got["commit"] == git(repo, "rev-parse", "HEAD")
    assert got["tree"] and got["tree"] != git(repo, "rev-parse", "HEAD^{tree}")
    assert got["export_sha256"] == sha(freeze.export_text(frozen[3]).encode())
    definition = (repo / AGENTS / "decide-seat-qwen4-max.md").read_bytes()
    assert got["helpers"]["reader-2"] == {
        "name": "decide-seat-qwen4-max", "definition_sha256": sha(definition), "model": "gateway-decide-seat-qwen4-max",
        "effort": "high", "served_model": "qwen4-max"}
    assert not (folder / "freeze.json").exists()


def test_a_matching_freeze_passes_the_check(frozen):
    freeze_now(frozen)
    assert check(frozen) == "" and check(frozen, served=["qwen4-max", "gpt-6.1-sol"]) == ""


@pytest.mark.parametrize("name", ["PLAN.md", "steps.py", "trial.json", "local/packets/answer-p2.md",
                                  "local/issues/snapshot.json"])
def test_a_changed_or_missing_frozen_file_is_named(frozen, name):
    freeze_now(frozen)
    (frozen[1] / name).write_text("other\n", encoding="utf-8")
    assert name in check(frozen)
    (frozen[1] / name).unlink()
    assert name in check(frozen)


def test_a_tracked_file_changed_outside_dev_is_named(frozen):
    freeze_now(frozen)
    (frozen[0] / ".dev" / "other.md").write_text("changed\n", encoding="utf-8")
    assert check(frozen) == ""
    save(frozen[0], {"src/a.py": "a = 2\n"}, when=1_700_000_100)
    assert "src/a.py" in check(frozen)


@pytest.mark.parametrize("change", ["changed", "added", "removed"])
def test_a_changed_added_or_removed_export_file_is_named(frozen, change):
    freeze_now(frozen)
    target = frozen[2] / ("new.py" if change == "added" else "a.py")
    target.unlink() if change == "removed" else target.write_text("x\n", encoding="utf-8")
    assert f"export file differs: {target.name}" in check(frozen)


def test_a_changed_helper_definition_and_another_served_model_are_named(frozen):
    freeze_now(frozen)
    assert "other-model" in check(frozen, served=["other-model"])
    (frozen[0] / AGENTS / "decide-seat-gpt-6-1-sol.md").write_text("model: x\n", encoding="utf-8")
    assert "decide-seat-gpt-6-1-sol" in check(frozen, served=["other-model"])  # the served model is listed last


def test_without_a_project_copy_the_definition_of_the_home_folder_is_frozen(frozen, tmp_path, monkeypatch):
    home = tmp_path / "home" / AGENTS
    home.mkdir(parents=True)
    (frozen[0] / AGENTS / "decide-seat-qwen4-max.md").rename(home / "decide-seat-qwen4-max.md")
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    assert make(frozen)["helpers"]["reader-2"]["definition_sha256"] == sha((home / "decide-seat-qwen4-max.md").read_bytes())


@pytest.mark.parametrize("gate", GATES)
def test_every_gate_that_is_not_met_refuses_the_freeze(frozen, gate):
    with pytest.raises(ValueError, match=f"gate not met: {gate}"):
        make(frozen, dict(TRIAL, gates=dict(TRIAL["gates"], **{gate: False})))


def test_the_gates_are_named_before_a_missing_file(frozen):
    (frozen[1] / "PLAN.md").unlink()
    with pytest.raises(ValueError, match="missing frozen file: PLAN.md"):
        make(frozen)
    with pytest.raises(ValueError, match="gate not met: starter confirmed"):
        make(frozen, {})


@pytest.mark.parametrize("stage", ["1", "2"])
def test_a_usage_file_of_a_scored_stage_refuses_the_freeze(frozen, stage):
    (frozen[1] / "local" / "rows").mkdir()
    (frozen[1] / "local" / "rows" / f"usage-{stage}.json").write_text("[]", encoding="utf-8")
    with pytest.raises(ValueError, match=f"usage-{stage}.json"):
        make(frozen)


def moved(folder, name):
    return sorted(str(path.relative_to(folder / "local" / name)) for path in (folder / "local" / name).rglob("*"))


def test_void_moves_every_output_and_leaves_the_snapshot(frozen):
    folder = frozen[1]
    for name in ("local/replies/c.json", "local/rows/usage-1.json", "local/drafts/1/d.md", "local/result-1/result.md",
                 "local/export-list.json", "freeze.json", "result.md", "result.json"):
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text("x", encoding="utf-8")
    assert freeze.void(folder) == "void-1"
    for name in ("replies/c.json", "rows/usage-1.json", "drafts/1/d.md", "packets/answer-p1.md", "export-list.json",
                 "result-1/result.md", "freeze.json", "result.md", "result.json"):
        assert name in moved(folder, "void-1")
    assert sorted(path.name for path in (folder / "local").iterdir()) == ["issues", "void-1"]
    assert not any((folder / name).exists() for name in ("freeze.json", "result.md", "result.json"))
    assert (folder / "local/issues/snapshot.json").exists()


def test_a_second_void_makes_an_empty_folder_and_voids_marks_each(frozen):
    folder = frozen[1]
    assert freeze.void(folder) == "void-1" and freeze.void(folder) == "void-2"  # only packets, then nothing
    assert moved(folder, "void-2") == []
    for number, stage in ((3, "1"), (4, "trial")):
        rows = folder / "local" / "rows"
        rows.mkdir()
        (rows / f"usage-{stage}.json").write_text("[]", encoding="utf-8")
        assert freeze.void(folder) == f"void-{number}"
    assert freeze.voids(folder) == [("void-1", "no scored call"), ("void-2", "no scored call"),
                                    ("void-3", "scored"), ("void-4", "no scored call")]


def test_freeze_starts_no_shell():
    assert "shell=True" not in pathlib.Path(freeze.__file__).read_text(encoding="utf-8")
