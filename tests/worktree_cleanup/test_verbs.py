"""The four verbs (Task 12): list, archive, retire and prune, their lock, files and exit codes.

Git runs on throwaway repositories under ``tmp_path`` with a local bare evidence remote;
``gh`` and ``orca`` answer from canned replies. Nothing here touches a real worktree.
"""

from __future__ import annotations

import argparse
import dataclasses
import hashlib
import inspect
import json
import os
import time
from pathlib import Path

import pytest

from .conftest import git_in, make_fake_proc
from .test_facts import write

FAR = time.time() + 30 * 86400  # every worktree looks 30 days idle and old enough


class World:
    """A throwaway repo with worktrees, canned gh and orca replies, and an evidence remote."""

    def __init__(self, wc, runner_cls, repo, evidence_bare, tmp_path, listed=()):
        self.wc, self.repo, self.tmp, self.bare = wc, repo, tmp_path, evidence_bare
        self.clone = str(tmp_path / "evidence-clone")
        self.out = tmp_path / "out"
        self.proc = str(make_fake_proc(tmp_path / "proc", {}))
        self.states: dict[str, str] = {}  # branch -> pull request state
        self.paths: dict[str, Path] = {}
        self.listed = set(listed)  # worktrees Orca lists
        self.gh_override = {}
        self.orca_calls: list[list[str]] = []
        self.runner = runner_cls(
            evidence_dir=self.clone, replies={"gh": self.gh, "orca": self.orca}
        )

    def add(self, name, state="MERGED", dev=True):
        path = self.repo.add_worktree(name)
        if dev:
            write(path / ".dev" / "tasks" / "note.md", f"{name}\n")
        self.paths[name] = path
        self.states[name] = state
        return path

    def head(self, name):
        return git_in(self.paths[name], "rev-parse", "HEAD").strip()

    def gh(self, argv, cwd):
        wc = self.wc
        key = tuple(argv[1:3])
        if key in self.gh_override:
            return self.gh_override[key](argv)
        if key == ("pr", "list"):
            branch = argv[argv.index("--head") + 1]
            state = self.states.get(branch)
            rows = []
            if state:
                rows = [
                    {
                        "number": 700, "state": state, "headRefOid": self.head(branch),
                        "headRefName": branch, "author": {"login": "example-user"},
                        "mergedAt": "2026-11-10T12:00:00Z" if state == "MERGED" else None,
                        "title": "t", "body": "", "closingIssuesReferences": [],
                    }
                ]  # fmt: skip
            return wc.Result(0, json.dumps(rows), "")
        if key == ("pr", "view"):
            return wc.Result(
                0,
                json.dumps({"state": "MERGED", "mergedAt": "2026-11-10T12:00:00Z"}),
                "",
            )
        return wc.Result(1, "", "unexpected gh call")

    def orca(self, argv, cwd):
        wc = self.wc
        self.orca_calls.append(list(argv))
        key = tuple(argv[1:3])
        if key == ("repo", "list"):
            repos = [
                {"id": "r1", "path": str(self.repo.main), "displayName": "example"}
            ]
            return wc.Result(
                0, json.dumps({"ok": True, "result": {"repos": repos}}), ""
            )
        if key == ("worktree", "ps"):
            rows = [
                {
                    "worktreeId": f"id-{n}", "path": str(p), "isPinned": False,
                    "liveTerminalCount": 0, "lastActivityAt": None, "linkedPR": None, "comment": "",
                }
                for n, p in self.paths.items() if n in self.listed and p.exists()
            ]  # fmt: skip
            return wc.Result(
                0, json.dumps({"ok": True, "result": {"worktrees": rows}}), ""
            )
        if key == ("worktree", "list"):
            return wc.Result(0, '{"ok": true, "result": {"worktrees": []}}', "")
        if key == ("reference", "list"):
            return wc.Result(0, '{"ok": true, "result": {"references": []}}', "")
        if key == ("worktree", "rm"):
            name = next(n for n, p in self.paths.items() if f"id:id-{n}" == argv[4])
            git_in(self.repo.main, "worktree", "remove", str(self.paths[name]))
            return wc.Result(0, "", "")
        return wc.Result(0, "", "")

    def env(self):
        return {"RUN_EVIDENCE_DIR": self.clone, "RUN_EVIDENCE_REPO": str(self.bare)}

    def run(self, *argv, cwd=None, out=True):
        extra = ["--out", str(self.out)] if out else []
        self.runner.commands.clear()
        return self.wc.main(
            [*argv, *extra], runner=self.runner, env=self.env(), now=FAR,
            proc_root=self.proc, cwd=cwd or str(self.tmp),
        )  # fmt: skip

    def verbs(self):
        return [" ".join(c.argv[:3]) for c in self.runner.commands]

    def removal_commands(self):
        return [
            c.argv for c in self.runner.commands
            if c.argv[:3] in (["git", "worktree", "remove"], ["orca", "worktree", "rm"])
            or c.argv[:2] == ["xargs", "-0"]
            or c.argv[1:3] == ["branch", "-d"]
            or c.argv[:3] == ["orca", "terminal", "close"]
            or "push" in c.argv
        ]  # fmt: skip

    def snapshot(self):
        seen = {}
        for path in self.paths.values():
            for dirpath, _dirs, names in os.walk(path):
                if ".git" in Path(dirpath).parts:
                    continue
                for n in names:
                    full = os.path.join(dirpath, n)
                    seen[full] = hashlib.sha256(Path(full).read_bytes()).hexdigest()
        return seen


@pytest.fixture
def world(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
    return World(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)


def table_lines(text):
    return [ln for ln in text.splitlines() if ln.startswith("| ")]


# -- list and prune without --apply: a table, no removal ---------------------------------------


def test_list_prints_the_table_and_records_no_removal_command(world, capsys):
    world.add("done")
    world.add("open", state="OPEN")
    before = world.snapshot()
    assert world.run("list", out=False) == 0
    shown = capsys.readouterr().out
    lines = table_lines(shown)
    assert (
        lines[0].startswith("| repo | folder | branch | in orca |")
        and lines[0].count(" | ") == 10
    )
    by_folder = {
        ln.split(" | ")[1]: ln for ln in lines[1:]
    }  # the dashes row is not a "| " line
    assert (
        "removable" in by_folder["done"]
        and "pull request #700 is open" in by_folder["open"]
    )
    assert "main" in by_folder and "main checkout" in by_folder["main"]
    assert world.removal_commands() == []
    assert world.snapshot() == before
    assert (
        "summary: removed 0, kept 3, failed 0 (1 removable; dry run, nothing was removed)"
        in shown
    )
    assert not world.out.exists()  # list writes no files


def test_prune_without_apply_writes_both_files_and_nothing_inside_a_worktree(
    wc, world, capsys
):
    world.add("done")
    before = world.snapshot()
    assert world.run("prune") == 0
    md = list(world.out.glob("prune-*.md"))
    js = list(world.out.glob("prune-*.json"))
    assert len(md) == 1 and len(js) == 1
    doc = json.loads(js[0].read_text())
    assert set(doc) >= {"columns", "rows", "commands", "summary"}
    assert {r["folder"] for r in doc["rows"]} == {"main", "done"}
    assert (
        all(set(c) == {"argv", "cwd", "stdin_paths"} for c in doc["commands"])
        and doc["commands"]
    )
    assert doc["summary"]["dry_run"] is True and doc["summary"]["removed"] == 0
    assert md[0].read_text() == wc.render_markdown(doc["rows"])
    assert world.removal_commands() == [] and world.snapshot() == before
    # both files are under --out, which is outside every worktree
    assert all(
        not str(p).startswith(str(path))
        for p in (*md, *js)
        for path in world.paths.values()
    )
    assert (
        world.paths["done"].exists()
        and (world.paths["done"] / ".dev" / "tasks" / "note.md").exists()
    )
    assert "(1 removable; dry run, nothing was removed)" in capsys.readouterr().out


def test_removable_row_with_terminals_open_says_they_will_be_closed_first(
    wc, world, capsys
):
    world.add("done")
    world.listed = {"done"}

    def with_terminals(argv, cwd):
        if tuple(argv[1:3]) == ("worktree", "ps"):
            rows = [{"worktreeId": "id-done", "path": str(world.paths["done"]), "isPinned": False,
                     "liveTerminalCount": 2, "lastActivityAt": None, "linkedPR": None, "comment": ""}]  # fmt: skip
            return wc.Result(
                0, json.dumps({"ok": True, "result": {"worktrees": rows}}), ""
            )
        return World.orca(world, argv, cwd)

    world.runner.replies["orca"] = with_terminals
    assert world.run("list", out=False) == 0
    assert "its Orca terminals will be closed first" in capsys.readouterr().out
    assert not any(
        a[:3] == ["orca", "terminal", "close"]
        for a in [c.argv for c in world.runner.commands]
    )


# -- prune --apply: only removable rows are processed ------------------------------------------------


def test_prune_apply_removes_only_the_removable_rows_and_a_second_run_has_nothing_to_do(
    world, capsys
):
    world.add("done")
    world.add("open", state="OPEN")
    world.add("plain", dev=False)
    assert world.run("prune", "--apply") == 0
    shown = capsys.readouterr().out
    assert not world.paths["done"].exists() and not world.paths["plain"].exists()
    assert (
        world.paths["open"].exists()
        and (world.paths["open"] / ".dev" / "tasks" / "note.md").exists()
    )
    assert "summary: removed 2, kept 2, failed 0" in shown
    removed_paths = {
        c[-1]
        for c in world.removal_commands()
        if c[:3] == ["git", "worktree", "remove"]
    }
    assert removed_paths == {str(world.paths["done"]), str(world.paths["plain"])}
    cleared = [c for c in world.runner.commands if c.argv[:2] == ["xargs", "-0"]]
    assert len(cleared) == 1 and cleared[0].cwd == str(world.paths["done"])
    doc = json.loads(next(world.out.glob("prune-*.json")).read_text())
    decisions = {r["folder"]: r["decision"] for r in doc["rows"]}
    assert decisions == {
        "main": "kept",
        "done": "removed",
        "plain": "removed",
        "open": "kept",
    }
    # the save reached the evidence remote before the clear
    assert (
        git_in(world.bare, "ls-tree", "-r", "--name-only", "main").count("note.md") == 1
    )
    # a second run after the removal: nothing more to do
    assert world.run("prune", "--apply") == 0
    assert "nothing more to do" in capsys.readouterr().out
    assert world.removal_commands() == []


def test_removal_through_orca_when_orca_lists_the_worktree(world, capsys):
    world.add("done")
    world.listed = {"done"}
    assert world.run("prune", "--apply") == 0
    assert ["orca", "worktree", "rm", "--worktree", "id:id-done"] in world.orca_calls
    assert not world.paths["done"].exists()
    assert not any(
        c.argv[:3] == ["git", "worktree", "remove"] for c in world.runner.commands
    )


# -- the lock ---------------------------------------------------------------------------------------------


def test_a_second_run_cannot_remove_what_a_run_holding_the_lock_is_removing(
    wc, world, capsys
):
    world.add("done")
    holder = wc.RepoLocks(world.out)
    assert holder.acquire(str(world.repo.main)) is True
    try:
        assert world.run("prune", "--apply") == 0
    finally:
        holder.release_all()
    shown = capsys.readouterr().out
    assert "another run holds the lock" in shown
    assert world.paths["done"].exists() and world.removal_commands() == []
    locks = list(world.out.glob("lock-*.lock"))
    assert len(locks) == 1 and locks[0].exists()  # the lock file is never deleted
    # once the first run is over the lock is free and the removal goes through
    assert world.run("prune", "--apply") == 0
    assert (
        not world.paths["done"].exists()
        and len(list(world.out.glob("lock-*.lock"))) == 1
    )


def test_the_lock_is_per_repo(wc, tmp_path):
    a, b = tmp_path / "a", tmp_path / "b"
    a.mkdir()
    b.mkdir()
    one, two = wc.RepoLocks(tmp_path / "o"), wc.RepoLocks(tmp_path / "o")
    assert one.acquire(str(a)) and one.acquire(str(a))  # the same run may ask again
    assert two.acquire(str(a)) is False and two.acquire(str(b)) is True
    one.release_all()
    two.release_all()
    assert wc.RepoLocks(tmp_path / "o").acquire(str(a)) is True


# -- retire ------------------------------------------------------------------------------------------------


def test_retire_by_folder_name_or_path_removes_one_worktree_under_apply(world, capsys):
    world.add("done")
    world.add("other")
    assert world.run("retire", "done") == 0  # dry run: nothing happens
    assert world.paths["done"].exists() and "dry run" in capsys.readouterr().out
    assert world.removal_commands() == []
    assert world.run("retire", str(world.paths["done"]) + "/", "--apply") == 0
    assert not world.paths["done"].exists() and world.paths["other"].exists()
    assert world.run("retire", "other", "--apply") == 0
    assert not world.paths["other"].exists()


def test_retire_exit_64_for_unknown_ambiguous_not_removable_or_run_from_inside(
    wc, world, runner_cls, capsys
):
    world.add("done")
    world.add("open", state="OPEN")
    assert world.run("retire", "nope", "--apply") == 64
    assert "is not a git worktree of one of our repos" in capsys.readouterr().err
    assert world.run("retire", "open", "--apply") == 64
    assert "not removable: pull request #700 is open" in capsys.readouterr().err
    assert (
        world.run("retire", "main", "--apply") == 64
    )  # the main checkout is never removable
    assert (
        world.run("retire", "done", "--apply", cwd=str(world.paths["done"] / ".dev"))
        == 64
    )
    assert "outside the worktree" in capsys.readouterr().err
    assert world.paths["done"].exists() and world.removal_commands() == []
    # two worktrees with the same folder name in two repos: ambiguous
    found = wc.Found(
        [(wc.GitWorktree(f"/a/{n}", "/a", "h", "b", False, False, False, False, False), None) for n in ("same",)]
        + [(wc.GitWorktree("/b/same", "/b", "h", "b", False, False, False, False, False), None)],
        [], [],
    )  # fmt: skip
    match, problem = wc.resolve_selector(found, "same")
    assert match is None and "matches 2 worktrees" in problem
    assert wc.resolve_selector(found, "/b/same")[0] is found.worktrees[1]


def test_resolve_selector_accepts_repo_slash_folder(wc):
    def wt(path, repo):
        return (wc.GitWorktree(path, repo, "h", "b", False, False, False, False, False), None)  # fmt: skip

    found = wc.Found(
        [wt("/a/IronFlow-wts/issue-5", "/a/IronFlow"), wt("/b/x/issue-5", "/b/IronOrca")],
        [], [],
    )  # fmt: skip
    assert wc.resolve_selector(found, "IronFlow/issue-5")[0] is found.worktrees[0]
    assert wc.resolve_selector(found, "IronOrca/issue-5")[0] is found.worktrees[1]
    assert wc.resolve_selector(found, "IronFlow/issue-5/")[0] is found.worktrees[0]
    assert wc.resolve_selector(found, "Iron/issue-5")[0] is None
    assert wc.resolve_selector(found, "ironflow/issue-5")[0] is None  # case-sensitive
    match, problem = wc.resolve_selector(found, "issue-5")
    assert match is None and "matches 2 worktrees; give the full path" in problem
    # two repos with the same base name and the same folder stay ambiguous
    twin = wc.Found(
        [wt("/p/one/issue-5", "/p/IronFlow"), wt("/q/two/issue-5", "/q/IronFlow")],
        [], [],
    )  # fmt: skip
    match, problem = wc.resolve_selector(twin, "IronFlow/issue-5")
    assert match is None and "matches 2 worktrees" in problem


def test_retire_accepts_repo_slash_folder_through_main(world):
    world.add("done")
    assert world.paths["done"].exists()
    assert world.run("retire", "main/done", "--apply") == 0
    assert not world.paths["done"].exists()


# -- archive -------------------------------------------------------------------------------------------------


def test_archive_saves_and_prints_verified_and_removes_nothing(world, capsys):
    world.add("done")
    before = world.snapshot()
    assert world.run("archive", "done") == 0
    shown = capsys.readouterr().out
    assert any(
        ln.startswith("VERIFIED IronClaude/") or ln.startswith("VERIFIED example/")
        for ln in shown.splitlines()
    )
    assert world.snapshot() == before and world.paths["done"].exists()
    assert not any(
        c[:3] == ["git", "worktree", "remove"] for c in world.removal_commands()
    )
    assert world.run("archive", "done") == 0  # a repeat verifies the same folder


def test_archive_reports_a_left_out_file_a_committed_record_names_and_removes_nothing(
    wc, world, throwaway_repo, capsys, monkeypatch
):
    record = ".dev/tasks/T1/artifacts/evidence.md"
    write(
        throwaway_repo.main / record,
        f"| big.bin | {hashlib.sha256(b'payload').hexdigest()} |\n",
    )
    git_in(throwaway_repo.main, "add", "--", record)
    git_in(throwaway_repo.main, "commit", "-q", "-m", "record")
    path = world.add("done")
    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 1)  # the note is saved, the rest left out
    write(path / ".dev" / "out" / "big.bin", "no record names this\n")
    assert world.run("archive", "done") == 0
    plain = capsys.readouterr().out
    assert "committed record" not in plain  # nothing named: the output is as before
    assert plain.splitlines()[-1].startswith("VERIFIED ")

    write(path / ".dev" / "out" / "big.bin", "payload")
    before = world.snapshot()
    assert world.run("archive", "done") == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines[-1].startswith("VERIFIED ")
    assert f"HEAD:{record}" in lines[-3] and ".dev/out/big.bin" in lines[-3]
    assert "retire will keep this worktree" in lines[-2]
    assert world.snapshot() == before and (path / ".dev" / "out" / "big.bin").exists()

    monkeypatch.setattr(
        wc, "check_left_out_records", lambda *a: wc.RecordCheck(problem="no answer")
    )
    assert world.run("archive", "done") == 0
    lines = capsys.readouterr().out.splitlines()
    assert "could not be checked against the committed records" in lines[-2]
    assert lines[-1].startswith("VERIFIED ")


def test_archive_refuses_a_worktree_with_a_tracked_edit_or_without_a_merged_request(
    world, capsys
):
    path = world.add("edited")
    (path / "README.md").write_text("edited\n", encoding="utf-8")
    assert world.run("archive", "edited") == 64
    assert "cannot archive: 1 changed tracked file" in capsys.readouterr().err
    world.add("unmerged", state="OPEN")
    assert world.run("archive", "unmerged") == 64
    assert not Path(world.clone).exists()  # nothing was cloned or saved


# -- exit codes --------------------------------------------------------------------------------------------------


def test_exit_69_when_a_lookup_fails_and_the_table_still_shows_it(wc, world, capsys):
    world.add("done")
    world.gh_override[("pr", "list")] = lambda argv: wc.Result(1, "", "HTTP 502")
    assert world.run("prune") == 69
    shown = capsys.readouterr().out
    assert "pull request lookup failed" in shown and "failed 1" in shown
    assert world.removal_commands() == []


def test_exit_69_when_a_removal_fails_and_the_summary_carries_the_three_counts(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path, capsys
):
    w = World(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)
    w.add("done")

    def refuse(argv, cwd):
        if argv[1:3] == ["worktree", "remove"]:
            return wc.Result(128, "", "fatal: refused")
        return None

    w.runner.replies["git"] = refuse
    assert w.run("prune", "--apply") == 69
    shown = capsys.readouterr().out
    assert "summary: removed 0, kept 1, failed 1" in shown
    assert w.paths["done"].exists()


def test_exit_64_when_out_is_inside_a_worktree(world, capsys):
    path = world.add("done")
    assert world.run("prune", "--out", str(path / "inside"), out=False) == 64
    assert "--out must not be inside a worktree" in capsys.readouterr().err
    assert not (path / "inside").exists()
    assert world.removal_commands() == []


def test_exit_69_when_no_repo_can_be_found(wc, runner_cls, tmp_path, capsys):
    runner = runner_cls(evidence_dir=str(tmp_path / "e"))
    code = wc.main(
        ["list"], runner=runner, env={}, cwd=str(tmp_path), proc_root=str(tmp_path)
    )
    assert code == 69
    assert "not a git checkout" in capsys.readouterr().err


def test_a_folder_that_is_not_a_git_worktree_never_appears(world, capsys):
    world.add("done")
    stray = world.repo.root / "wts" / "stray-folder"
    stray.mkdir()
    write(stray / "file.txt")
    assert world.run("list", out=False) == 0
    assert "stray-folder" not in capsys.readouterr().out
    assert (stray / "file.txt").exists()


def test_the_orca_repo_list_failing_falls_back_to_the_current_repo_and_says_so(
    wc, world, capsys
):
    world.add("done")

    def orca_down(argv, cwd):
        return wc.Result(1, "", "down")

    world.runner.replies["orca"] = orca_down
    # unreadable Orca facts (pinned, terminals) are a lookup failure: exit 69, nothing removable
    assert world.run("list", out=False, cwd=str(world.repo.main)) == 69
    shown = capsys.readouterr().out
    assert "note: Orca unavailable" in shown and "current checkout" in shown
    assert "| done |" in shown
    assert "Orca unavailable, so whether it is pinned is unknown" in shown
    assert "removable" not in shown.replace("no worktree can be removed", "")


def test_an_orca_repo_list_that_is_empty_also_falls_back_to_the_current_repo(
    wc, world, capsys
):
    world.add("done")

    def orca_lists_no_repos(argv, cwd):
        if tuple(argv[1:3]) == ("repo", "list"):
            return wc.Result(0, json.dumps({"ok": True, "result": {"repos": []}}), "")
        return World.orca(world, argv, cwd)

    world.runner.replies["orca"] = orca_lists_no_repos
    world.run("list", out=False, cwd=str(world.repo.main))
    shown = capsys.readouterr().out
    assert "note: Orca lists no repos" in shown and "current checkout" in shown
    assert "| done |" in shown


def test_an_unreadable_orca_never_lets_a_pinned_worktree_be_removed(wc, world, capsys):
    world.add("done")
    world.listed = {"done"}

    def pinned_but_unreadable(argv, cwd):
        if tuple(argv[1:3]) == ("worktree", "ps"):
            return wc.Result(0, "<html>", "")  # Orca answered, but not with a list
        return World.orca(world, argv, cwd)

    world.runner.replies["orca"] = pinned_but_unreadable
    assert world.run("prune", "--apply") == 69
    assert world.paths["done"].exists() and world.removal_commands() == []
    assert "failed 1" in capsys.readouterr().out
    assert world.run("retire", "done", "--apply") == 69
    assert world.paths["done"].exists() and world.removal_commands() == []


# -- every unreadable fact is a lookup failure (exit 69), for every verb ----------------------------------------------


def test_a_landed_check_that_says_unknown_is_exit_69_for_prune_retire_and_archive(
    wc, world, capsys
):
    world.add("done")
    world.gh_override[("pr", "view")] = lambda argv: wc.Result(1, "", "HTTP 502")
    assert world.run("prune") == 69
    assert "landed check said UNKNOWN" in capsys.readouterr().out
    assert world.run("retire", "done", "--apply") == 69
    assert world.run("archive", "done") == 69
    assert world.paths["done"].exists() and world.removal_commands() == []


def test_a_pull_request_lookup_that_fails_is_exit_69_for_retire_and_archive(
    wc, world, capsys
):
    world.add("done")
    world.gh_override[("pr", "list")] = lambda argv: wc.Result(1, "", "HTTP 502")
    assert world.run("retire", "done", "--apply") == 69
    assert "pull request lookup failed" in capsys.readouterr().err
    assert world.run("archive", "done") == 69
    assert world.run("prune") == 69


def test_a_selector_in_a_repo_whose_worktree_list_failed_is_exit_69(wc, world, capsys):
    world.add("done")

    def list_fails(argv, cwd):
        return (
            wc.Result(128, "", "fatal") if argv[1:3] == ["worktree", "list"] else None
        )

    world.runner.replies["git"] = list_fails
    assert world.run("retire", "done", "--apply") == 69
    assert "git worktree list failed" in capsys.readouterr().err


# -- the output folder -------------------------------------------------------------------------------------------


def test_archive_and_retire_also_refuse_an_output_folder_inside_a_worktree(
    world, capsys
):
    path = world.add("done")
    for verb in (("archive", "done"), ("retire", "done", "--apply"), ("list",)):
        assert world.run(*verb, "--out", str(path / ".dev" / "out"), out=False) == 64
        assert "--out must not be inside a worktree" in capsys.readouterr().err
    assert not (path / ".dev" / "out").exists() and world.removal_commands() == []
    assert path.exists()


def test_an_output_folder_that_cannot_be_used_stops_before_any_removal(world, capsys):
    world.add("done")
    blocker = world.tmp / "a-file"
    blocker.write_text("not a folder\n", encoding="utf-8")
    assert world.run("prune", "--apply", "--out", str(blocker / "sub"), out=False) == 69
    assert "--out cannot be used" in capsys.readouterr().err
    assert world.paths["done"].exists() and world.removal_commands() == []
    # retire and archive hit the same problem when they take the lock
    assert (
        world.run("retire", "done", "--apply", "--out", str(blocker / "sub"), out=False)
        == 69
    )
    assert "lock could not be taken" in capsys.readouterr().out
    assert world.paths["done"].exists() and world.removal_commands() == []
    assert world.run("archive", "done", "--out", str(blocker / "sub"), out=False) == 69
    assert "lock could not be taken" in capsys.readouterr().err


def test_output_files_that_cannot_be_written_give_exit_69_after_the_table(
    wc, world, capsys, monkeypatch
):
    world.add("done")

    def refuse(self, *a, **k):
        raise OSError(30, "Read-only file system")

    monkeypatch.setattr(Path, "write_text", refuse)
    assert world.run("prune") == 69
    shown = capsys.readouterr()
    assert "summary:" in shown.out  # the table and the summary were printed first
    assert "the output files could not be written" in shown.err


# -- a fact that cannot be read at the re-check is a failure (exit 69); a change is a plain "kept" -----------------------


def _break_the_recheck(wc, world, monkeypatch, case):
    """Let the first read of the worktree through; make the read after the save fail."""
    plain = str(world.paths["plain"])
    if case == "scan":
        calls = []
        real_scan = wc.scan_processes

        def scan(*a, **k):
            calls.append(1)
            return (
                real_scan(*a, **k)
                if len(calls) == 1
                else wc.ProcScan(False, failure="x")
            )

        monkeypatch.setattr(wc, "scan_processes", scan)
        return
    seen = []
    real = wc.gather_facts

    def facts(runner, wt, orca=None, **kw):
        got = real(runner, wt, orca, **kw)
        if wt.path != plain:
            return got
        seen.append(1)
        if len(seen) == 1:
            return got
        if case == "status":
            return dataclasses.replace(got, state=None)
        return dataclasses.replace(got, present=False)

    monkeypatch.setattr(wc, "gather_facts", facts)


@pytest.mark.parametrize("case", ["status", "folder", "scan"])
def test_prune_apply_exits_69_when_the_re_check_cannot_read_a_fact(
    wc, world, capsys, monkeypatch, case
):
    world.add("plain", dev=False)
    _break_the_recheck(wc, world, monkeypatch, case)
    assert world.run("prune", "--apply") == 69
    shown = capsys.readouterr().out
    assert "failed 1" in shown
    doc = json.loads(next(world.out.glob("prune-*.json")).read_text())
    assert {r["folder"]: r["decision"] for r in doc["rows"]}["plain"] == "failed"
    assert doc["summary"]["failed"] == 1
    assert world.paths["plain"].exists()
    assert world.removal_commands() == []


@pytest.mark.parametrize("case", ["status", "folder", "scan"])
def test_retire_apply_exits_69_when_the_re_check_cannot_read_a_fact(
    wc, world, capsys, monkeypatch, case
):
    world.add("plain", dev=False)
    _break_the_recheck(wc, world, monkeypatch, case)
    assert world.run("retire", "plain", "--apply") == 69
    assert world.paths["plain"].exists() and world.removal_commands() == []


def test_a_real_change_during_the_terminal_close_is_still_kept(wc, world, capsys):
    world.add("done")
    world.listed = {"done"}
    path = world.paths["done"]

    def busy(argv, cwd):
        key = tuple(argv[1:3])
        if key == ("worktree", "ps"):
            rows = [{"worktreeId": "id-done", "path": str(path), "isPinned": False,
                     "liveTerminalCount": 1, "lastActivityAt": None, "linkedPR": None, "comment": ""}]  # fmt: skip
            return wc.Result(
                0, json.dumps({"ok": True, "result": {"worktrees": rows}}), ""
            )
        if key == ("terminal", "close"):
            write(path / "made-by-the-terminal.txt")  # an agent was still working
            return wc.Result(0, "", "")
        return World.orca(world, argv, cwd)

    world.runner.replies["orca"] = busy
    assert world.run("prune", "--apply") == 0
    assert "changed since the terminals were closed" in capsys.readouterr().out
    assert path.exists()
    assert not any(c[:2] == ["xargs", "-0"] for c in world.removal_commands())
    assert world.run("retire", "done", "--apply") == 64
    assert path.exists()


# -- --as: the reason label and exit 64 for every usage error ------------------------------------


def test_as_is_parsed_and_carried_on_archive_and_retire(wc):
    a = wc.parse_args(["archive", "w", "--as", "abandoned"])
    assert (a.verb, a.worktree, a.reason) == ("archive", "w", "abandoned")
    r = wc.parse_args(["retire", "w", "--as", "closed-pr12", "--apply"])
    assert (r.verb, r.reason, r.apply) == ("retire", "closed-pr12", True)
    assert wc.parse_args(["archive", "w"]).reason is None
    assert wc.parse_args(["retire", "w", "--apply"]).reason is None


def test_skip_is_repeatable_and_lands_in_the_namespace(wc):
    a = wc.parse_args(["archive", "w", "--skip", ".dev/a/", "--skip", "./docs/x.md"])
    assert a.skip == [".dev/a", "docs/x.md"]
    r = wc.parse_args(["retire", "w", "--skip", ".dev/b", "--apply", "--as", "oneoff"])
    assert (r.skip, r.reason, r.apply) == ([".dev/b"], "oneoff", True)
    assert wc.parse_args(["archive", "w"]).skip is None
    assert wc.parse_args(["retire", "w"]).skip is None


@pytest.mark.parametrize("verb", ["archive", "retire"])
def test_the_skip_help_says_it_is_for_a_person_only(wc, capsys, verb):
    with pytest.raises(SystemExit) as exc:
        wc.parse_args([verb, "--help"])
    assert exc.value.code == 0
    shown = " ".join(capsys.readouterr().out.split())
    assert "--skip PATH" in shown and "for a person only" in shown


@pytest.mark.parametrize(
    "label",
    ["oneoff", "abandoned", "cancelled", "detached", "closed-pr1", "landed-pr4096"],
)
def test_parse_reason_accepts_exactly_the_six_label_shapes(wc, label):
    assert wc.parse_reason(label) == label


@pytest.mark.parametrize(
    "label",
    ["", "nonsense", "closed-pr", "landed-pr", "closed-prx", "Abandoned", "oneoff ",
     "closed-pr1 ", "closed-pr-1", "landed-pr١", "xclosed-pr1"],
)  # fmt: skip
def test_parse_reason_refuses_anything_else(wc, label):
    with pytest.raises(argparse.ArgumentTypeError):
        wc.parse_reason(label)


@pytest.mark.parametrize(
    "argv",
    [
        ("prune", "--as", "abandoned"),
        ("list", "--as", "abandoned"),
        ("archive", "w", "--as", "nonsense"),
        ("archive", "w", "--as", "closed-pr"),
        ("retire", "w", "--as", "nonsense", "--apply"),
        ("retire", "w", "--as"),
    ],
)
def test_a_bad_or_misplaced_as_exits_64_with_the_usage_on_stderr(world, capsys, argv):
    with pytest.raises(SystemExit) as exc:
        world.run(*argv)
    assert exc.value.code == 64
    err = capsys.readouterr().err
    assert "usage:" in err and "error:" in err
    assert world.removal_commands() == []


@pytest.mark.parametrize(
    "argv",
    [("list", "--skip", "x"), ("prune", "--skip", "x"), ("prune", "--skip", "x", "--apply")]
    + [
        (verb, "w", "--skip", bad)
        for verb in ("archive", "retire")
        for bad in ("", ".", "./", "/", "..", "../x", "/abs/x", ".dev/../README.md",
                    "a\0b", "a\nb")
    ],
)  # fmt: skip
def test_a_bad_or_misplaced_skip_exits_64_with_the_usage_on_stderr(world, capsys, argv):
    world.add("w")
    with pytest.raises(SystemExit) as exc:
        world.run(*argv)
    assert exc.value.code == 64
    err = capsys.readouterr().err
    assert "usage:" in err and "error:" in err
    assert world.removal_commands() == [] and world.paths["w"].exists()


def test_any_other_usage_error_also_exits_64_not_2(world, capsys):
    with pytest.raises(SystemExit) as exc:
        world.run("nonsense-verb")
    assert exc.value.code == 64
    with pytest.raises(SystemExit) as exc:
        world.run()
    assert exc.value.code == 64


# -- --as: the rules under a stated reason, through main --------------------------------------------


def canned_git(world, fetch_ok=True, count_ok=True):
    """Answer ``git fetch --prune origin`` without the network: a success runs a real fetch
    from a local bare repository into the remote-tracking refs, a failure is a non-zero reply."""
    wc = world.wc
    remote = world.tmp / "remote.git"
    if not remote.exists():
        git_in(world.tmp, "init", "-q", "--bare", "-b", "main", str(remote))
        git_in(world.repo.main, "push", "-q", str(remote), "main")

    def handler(argv, cwd):
        if argv[1:4] == ["fetch", "--prune", "origin"]:
            if not fetch_ok:
                return wc.Result(1, "", "fatal: unable to access the remote")
            git_in(
                cwd,
                "fetch",
                "-q",
                "--prune",
                str(remote),
                "+refs/heads/*:refs/remotes/origin/*",
            )
            return wc.Result(0, "", "")
        if not count_ok and argv[1:3] == ["rev-list", "--count"]:
            return wc.Result(128, "", "fatal: bad object")
        return None

    world.runner.replies["git"] = handler


def commands_of(world, *words):
    return [
        i
        for i, c in enumerate(world.runner.commands)
        if all(w in c.argv for w in words)
    ]


def test_retire_as_dry_run_reads_the_last_fetched_refs_and_says_so(world, capsys):
    world.add("gone", state="")  # a branch with no pull request
    assert world.run("retire", "gone", "--as", "abandoned") == 0
    shown = capsys.readouterr().out
    assert "no git fetch ran" in shown and "refs fetched last time" in shown
    assert "dry run: nothing was removed" in shown and "as abandoned" in shown
    # the count ran in the registered folder (the allowlist did not refuse it); no fetch
    assert commands_of(world, "rev-list", "--count", "--remotes")
    assert not commands_of(world, "fetch")
    assert world.removal_commands() == []


def test_retire_as_with_apply_fetches_before_it_counts(world):
    world.add("gone", state="")
    canned_git(world)
    world.run("retire", "gone", "--as", "abandoned", "--apply")
    fetch = commands_of(world, "fetch", "--prune", "origin")
    count = commands_of(world, "rev-list", "--count", "--remotes")
    assert fetch and count and fetch[0] < count[0]


def test_without_a_reason_nothing_is_fetched_and_no_commit_is_counted(world):
    world.add("done")
    assert world.run("retire", "done") == 0
    assert not commands_of(world, "fetch") and not commands_of(world, "--remotes")


def test_a_failed_fetch_is_exit_69_and_removes_nothing(world, capsys):
    world.add("gone", state="")
    canned_git(world, fetch_ok=False)
    assert world.run("retire", "gone", "--as", "abandoned", "--apply") == 69
    assert "local commit count unread: git fetch failed" in capsys.readouterr().err
    assert world.paths["gone"].exists() and world.removal_commands() == []


def test_a_failed_count_is_exit_69_in_the_dry_run(world, capsys):
    world.add("gone", state="")
    canned_git(world, count_ok=False)
    assert world.run("retire", "gone", "--as", "abandoned") == 69
    assert "local commit count unread" in capsys.readouterr().err
    assert world.removal_commands() == []


def test_a_failed_fetch_is_exit_69_also_when_the_pull_request_is_merged_and_after_is_known(
    wc, world, capsys
):
    world.add("done")  # merged pull request 700, HEAD is its head
    canned_git(world, fetch_ok=False)
    world.gh_override[("pr", "view")] = lambda argv: wc.Result(
        0,
        json.dumps({"number": 700, "state": "MERGED", "mergedAt": "2026-11-10T12:00:00Z",
                    "headRefName": "done", "headRefOid": world.head("done")}),
        "",
    )  # fmt: skip
    assert world.run("retire", "done", "--as", "landed-pr700", "--apply") == 69
    assert "local commit count unread" in capsys.readouterr().err
    assert world.paths["done"].exists() and world.removal_commands() == []


def test_a_label_that_contradicts_the_pull_request_is_kept_with_exit_64(
    wc, world, capsys
):
    world.add("done", state="")
    world.gh_override[("pr", "view")] = lambda argv: wc.Result(
        0,
        json.dumps({"number": 5, "state": "CLOSED", "mergedAt": None,
                    "headRefName": "done", "headRefOid": "a" * 40}),
        "",
    )  # fmt: skip
    assert world.run("retire", "done", "--as", "landed-pr5") == 64
    assert "contradicts label landed-pr5" in capsys.readouterr().err


def two_prs(world, wc, body_of_closed, closing=()):
    """Branch ``old`` with an older closed pull request 5 and a newer merged pull request 9;
    only pull request 5 can name an issue (#44, open), in its body or as a closing reference."""
    path = world.add("old", state="")
    head = world.head("old")

    def row(number, state, merged, body):
        return {
            "number": number, "state": state, "headRefOid": head, "headRefName": "old",
            "author": {"login": "example-user"}, "mergedAt": merged, "title": "t",
            "body": body, "closingIssuesReferences": list(closing) if number == 5 else [],
        }  # fmt: skip

    older = row(5, "CLOSED", None, body_of_closed)
    newer = row(9, "MERGED", "2026-11-10T12:00:00Z", "")
    world.gh_override[("pr", "list")] = lambda argv: wc.Result(
        0, json.dumps([older, newer]), ""
    )

    def view(argv):
        if argv[3] == "5":
            return wc.Result(0, json.dumps(older), "")
        return wc.Result(1, "", "no pull request found")

    world.gh_override[("pr", "view")] = view
    world.gh_override[("issue", "view")] = lambda argv: wc.Result(
        0, '{"state": "OPEN"}', ""
    )
    return path


def test_an_issue_closed_by_the_label_pull_request_keeps_the_worktree(
    wc, world, capsys
):
    two_prs(world, wc, "", closing=[{"number": 44}])
    assert world.run("retire", "old", "--as", "closed-pr5") == 64
    assert "issue #44 is open" in capsys.readouterr().err
    assert world.removal_commands() == []


def test_an_issue_only_mentioned_in_the_label_pull_request_does_not_keep_it(wc, world):
    two_prs(world, wc, "see #44")
    assert world.run("retire", "old", "--as", "closed-pr5") == 0


def test_the_same_worktree_without_that_reference_is_still_removable(wc, world):
    two_prs(world, wc, "nothing to see")
    assert world.run("retire", "old", "--as", "closed-pr5") == 0


def test_the_reason_pull_request_is_asked_for_every_field_the_lookup_reads(wc, world):
    two_prs(world, wc, "")
    world.run("retire", "old", "--as", "closed-pr5")
    views = [c.argv for c in world.runner.commands if c.argv[1:3] == ["pr", "view"]]
    assert any(a[3] == "5" and wc.PR_JSON_FIELDS in a for a in views)


def test_a_failed_pull_request_lookup_under_a_reason_is_an_unread_fact_exit_69(
    wc, world, capsys
):
    world.add("gone", state="")
    world.gh_override[("pr", "list")] = lambda argv: wc.Result(1, "", "HTTP 502")
    assert world.run("retire", "gone", "--as", "oneoff") == 69
    assert "issue lookup failed: gh pr list failed" in capsys.readouterr().err
    assert world.paths["gone"].exists() and world.removal_commands() == []


# -- archive --as, through main ---------------------------------------------------------------------


def saved_on_remote(world):
    return git_in(world.bare, "ls-tree", "-r", "--name-only", "main").splitlines()


def evidence_writes(world):
    return [
        c.argv for c in world.runner.commands
        if c.argv[1] in ("add", "commit", "push") and c.cwd == world.clone
    ]  # fmt: skip


def with_live_session(world, name):
    """The worktree is listed with a live terminal."""
    world.listed.add(name)
    base = world.orca

    def handler(argv, cwd):
        res = base(argv, cwd)
        if tuple(argv[1:3]) == ("worktree", "ps"):
            doc = json.loads(res.stdout)
            for row in doc["result"]["worktrees"]:
                row["liveTerminalCount"] = 2
            return world.wc.Result(0, json.dumps(doc), "")
        return res

    world.runner.replies["orca"] = handler


def add_nested(path):
    nested = path / ".dev" / "nested"
    nested.mkdir(parents=True)
    git_in(nested, "init", "-q", "-b", "main")
    write(nested / "a.txt", "hello\n")
    git_in(nested, "add", "-A")
    git_in(nested, "commit", "-q", "-m", "one")


def test_archive_as_without_apply_is_a_dry_run_that_runs_no_save_command(world, capsys):
    world.add("gone", state="")
    assert world.run("archive", "gone", "--as", "abandoned") == 0
    shown = capsys.readouterr().out
    assert "dry run" in shown and "_abandoned_gone" in shown and "VERIFIED" not in shown
    assert evidence_writes(world) == [] and not Path(world.clone).exists()
    assert not commands_of(world, "fetch") and saved_on_remote(world) == ["README.md"]


def test_archive_as_with_apply_saves_and_prints_verified(world, capsys):
    world.add("gone", state="")
    canned_git(world)
    assert world.run("archive", "gone", "--as", "abandoned", "--apply") == 0
    shown = capsys.readouterr().out
    line = next(ln for ln in shown.splitlines() if ln.startswith("VERIFIED "))
    assert "_abandoned_gone" in line
    kept = saved_on_remote(world)
    assert any(n.endswith("/MANIFEST.md") and "_abandoned_gone" in n for n in kept)
    assert world.paths["gone"].exists()
    assert [
        c for c in world.removal_commands() if c[-3:-1] != ["push", "origin"]
    ] == []  # only the evidence push


def test_archive_as_apply_saves_a_nested_folder_with_its_own_git_as_git_embedded(
    world, capsys
):
    add_nested(world.add("gone", state=""))
    canned_git(world)
    assert (
        world.run("archive", "gone", "--as", "abandoned", "--apply") == 0
    )  # no earlier register_saved
    assert "VERIFIED " in capsys.readouterr().out
    kept = saved_on_remote(world)
    assert any(".git-embedded" in n for n in kept)
    assert not any("/.git/" in n for n in kept)


@pytest.mark.parametrize("live", [False, True])
def test_archive_as_apply_with_a_process_inside_saves_nothing(world, capsys, live):
    path = world.add("gone", state="")
    canned_git(world)
    world.proc = str(make_fake_proc(world.tmp / "proc2", {4242: str(path)}))
    if live:
        with_live_session(world, "gone")
    assert world.run("archive", "gone", "--as", "abandoned", "--apply") != 0
    assert "in use: process 4242 (proc4242)" in capsys.readouterr().err
    assert evidence_writes(world) == [] and not Path(world.clone).exists()


@pytest.mark.parametrize("live", [False, True])
def test_archive_as_apply_with_a_failed_process_scan_saves_nothing(world, capsys, live):
    world.add("gone", state="")
    canned_git(world)
    world.proc = str(world.tmp / "no-such-proc")  # a proc folder that cannot be listed
    if live:
        with_live_session(world, "gone")
    assert world.run("archive", "gone", "--as", "abandoned", "--apply") == 69
    assert "process scan failed" in capsys.readouterr().err
    assert evidence_writes(world) == [] and not Path(world.clone).exists()


def test_a_nested_checkout_keeps_retire_as_but_not_archive_as(world, capsys):
    add_nested(world.add("gone", state=""))
    canned_git(world)
    assert world.run("retire", "gone", "--as", "abandoned") == 64  # rule 6 keeps it
    assert "holds another checkout" in capsys.readouterr().err
    assert world.run("archive", "gone", "--as", "abandoned", "--apply") == 0


# -- retire --as, through main ----------------------------------------------------------------------


def add_unshared_work(world, name="gone"):
    """A worktree with a tracked edit, a staged rename and a staged new file, a local-only
    commit and a .superclaude note, on top of the .dev note World adds."""
    path = world.add(name, state="")
    write(path / "b.txt", "local\n")
    git_in(path, "add", "b.txt")
    git_in(path, "commit", "-q", "-m", "a commit on no remote")
    git_in(path, "mv", "README.md", "READ.md")
    write(path / "READ.md", "example\nedited\n")
    write(path / "a.txt", "staged\n")
    git_in(path, "add", "a.txt")
    write(path / ".superclaude" / "memory" / "note.md", "a note\n")
    return path


def test_retire_as_without_apply_prints_the_table_and_runs_no_write_command_and_no_fetch(
    world, capsys
):
    path = add_unshared_work(world)
    before = world.snapshot()
    assert world.run("retire", "gone", "--as", "abandoned") == 0
    shown = capsys.readouterr().out
    assert "dry run: nothing was removed" in shown and "| gone" in shown
    assert not commands_of(world, "fetch") and world.removal_commands() == []
    verbs = world.verbs()
    assert not any(
        v.startswith(("git restore", "git apply", "git add", "git commit"))
        for v in verbs
    )
    assert path.exists() and world.snapshot() == before


def test_retire_as_apply_removes_the_worktree_and_saves_everything_through_main(
    world, capsys
):
    from .test_safety import forbidden  # imported here: test_safety imports this module

    path = add_unshared_work(world)
    canned_git(world)
    assert world.run("retire", "gone", "--as", "abandoned", "--apply") == 0
    assert "removed:" in capsys.readouterr().out and not path.exists()
    saved = saved_on_remote(world)
    names = {n.rsplit("/", 1)[1] for n in saved if "_abandoned_gone" in n}
    assert names >= {
        "MANIFEST.md", "local-commits.bundle", "saved-paths.txt", "tracked-changes-staged.patch",
        "tracked-changes.patch", "tracked-paths.txt", "note.md",
    }  # fmt: skip
    assert any(v.startswith("git restore") for v in world.verbs())
    # the whole command log of the run: nothing that could lose work
    assert world.runner.commands
    for rec in world.runner.commands:
        argv = rec.argv
        assert forbidden(rec, world.clone) == [], argv
        assert (
            "--force" not in argv
            and "-D" not in argv
            and os.path.basename(argv[0]) != "rm"
        )
        if "push" in argv:
            assert rec.cwd == world.clone  # no push outside the evidence clone
            assert not any(t == "--delete" or t.startswith(":") for t in argv[1:])
    assert git_in(
        world.repo.main, "branch", "--list", "gone"
    ).strip()  # the local-only commit keeps it


@pytest.mark.parametrize("what", ["issue", "process", "nested", "secret"])
def test_retire_as_apply_stops_with_a_named_cause_and_removes_nothing(
    wc, world, capsys, what
):
    from .test_archive import token_like

    name = "issue-42-x" if what == "issue" else "gone"
    path = world.add(name, state="")
    canned_git(world)
    if what == "issue":
        world.gh_override[("pr", "view")] = lambda argv: wc.Result(
            1, "", "no pull request found"
        )
        world.gh_override[("issue", "view")] = lambda argv: wc.Result(
            0, '{"state": "OPEN"}', ""
        )
    elif what == "process":
        world.proc = str(make_fake_proc(world.tmp / "proc2", {4242: str(path)}))
    elif what == "nested":
        add_nested(path)
    else:
        write(path / "README.md", f"example\nkey = {token_like()}\n")
    code = world.run("retire", name, "--as", "abandoned", "--apply")
    shown = capsys.readouterr()
    err = (
        shown.out + shown.err
    )  # a refusal by a rule is on stderr, a failed removal on stdout
    assert code != 0 and path.exists()
    cause = {
        "issue": "issue #42 is open", "process": "in use: process 4242",
        "nested": "holds another checkout", "secret": "possible secret",
    }[what]  # fmt: skip
    assert cause in err and token_like() not in err
    assert world.removal_commands() == []
    assert not any(v.startswith(("git restore", "git apply")) for v in world.verbs())


def _reason_of(fn, *args, **kwargs):
    """The ``reason`` a call to ``fn`` would bind, whether it was passed by position or name."""
    bound = inspect.signature(fn).bind(*args, **kwargs)
    bound.apply_defaults()
    return bound.arguments["reason"]


def test_the_prune_spy_reads_a_positional_reason():
    def inert(
        runner,
        inp,
        pr,
        evidence_dir,
        evidence_repo,
        proc_root="/proc",
        log=None,
        reason=None,
    ):  # remove_worktree's signature; removes nothing
        return None

    def old_extraction(*args, **kwargs):  # what the spy did before
        return kwargs.get("reason")

    call = (1, 2, 3, "e", "r", "/proc", None, "x")
    assert _reason_of(inert, *call) == "x"
    assert old_extraction(*call) is None  # it saw nothing for a positional reason
    assert _reason_of(inert, 1, 2, 3, "e", "r") is None  # the default applies


def test_prune_never_passes_a_reason_and_removes_only_a_merged_worktree(
    wc, world, monkeypatch
):
    world.add("done")  # merged
    world.add("gone", state="")  # no pull request: prune keeps it
    seen = []
    real = wc.remove_worktree

    def spy(*args, **kwargs):
        seen.append(_reason_of(real, *args, **kwargs))
        return real(*args, **kwargs)

    monkeypatch.setattr(wc, "remove_worktree", spy)
    assert world.run("prune", "--apply") == 0
    assert seen == [None]
    assert not world.paths["done"].exists() and world.paths["gone"].exists()
    assert not commands_of(
        world, "fetch", "--prune", "origin"
    )  # no fetch of a worktree's refs
    assert not any(v.startswith(("git restore", "git apply")) for v in world.verbs())


def _skip_of(fn, *args, **kwargs):
    """The ``skip`` a call to ``fn`` would bind, whether it was passed by position or name."""
    bound = inspect.signature(fn).bind(*args, **kwargs)
    bound.apply_defaults()
    return bound.arguments["skip"]


def test_prune_never_passes_a_skip(wc, world, monkeypatch):
    world.add("done")
    seen = []
    real = wc.remove_worktree

    def spy(*args, **kwargs):
        seen.append(_skip_of(real, *args, **kwargs))
        return real(*args, **kwargs)

    monkeypatch.setattr(wc, "remove_worktree", spy)
    assert world.run("prune", "--apply") == 0
    assert seen == [()] and not world.paths["done"].exists()


# -- --skip through main: a person leaves paths out of the save ---------------------------------------


def saved_paths_on_remote(world):
    """Every line of every saved-paths.txt on the evidence remote."""
    lines = []
    for name in saved_on_remote(world):
        if name.endswith("/saved-paths.txt"):
            lines += git_in(world.bare, "show", f"main:{name}").splitlines()
    return lines


def files_in_clone(world):
    return {
        n for dirpath, _dirs, names in os.walk(world.clone)
        if ".git" not in Path(dirpath).relative_to(world.clone).parts for n in names
    }  # fmt: skip


def test_a_skipped_secret_named_file_no_longer_stops_the_save(world, capsys):
    path = world.add("done")
    write(path / ".dev" / "troubleshoot" / "gw-key.pem", "not a real key\n")
    write(path / ".dev" / "troubleshoot" / "notes.md", "notes\n")
    assert world.run("archive", "done") == 69
    assert "possible secret in .dev/troubleshoot/gw-key.pem" in capsys.readouterr().err
    assert world.run("archive", "done", "--skip", ".dev/troubleshoot/") == 0
    capsys.readouterr()
    saved = saved_paths_on_remote(world)
    assert ".dev/tasks/note.md" in saved
    assert not any("troubleshoot" in ln for ln in saved)
    assert "gw-key.pem" not in files_in_clone(world)
    assert not any(n.endswith("gw-key.pem") for n in saved_on_remote(world))
    # retire without the skip refuses before any close or clear
    assert world.run("retire", "done", "--apply") == 69
    assert "possible secret in .dev/troubleshoot/gw-key.pem" in capsys.readouterr().out
    key = path / ".dev" / "troubleshoot" / "gw-key.pem"
    assert world.removal_commands() == [] and key.exists()
    # retire with it clears the skipped file and removes the worktree
    assert world.run("retire", "done", "--skip", ".dev/troubleshoot", "--apply") == 0
    assert "removed:" in capsys.readouterr().out and not path.exists()
    assert "gw-key.pem" not in files_in_clone(world)


def test_a_skip_is_not_remembered_by_the_next_archive(world, capsys):
    path = world.add("done")
    write(path / ".dev" / "troubleshoot" / "gw-key.pem", "not a real key\n")
    assert world.run("archive", "done", "--skip", ".dev/troubleshoot") == 0
    capsys.readouterr()
    assert world.run("archive", "done") == 69
    assert "possible secret in .dev/troubleshoot/gw-key.pem" in capsys.readouterr().err


def test_a_nested_folder_with_a_url_password_refuses_unless_the_whole_folder_is_skipped(
    world, capsys
):
    path = world.add("done")
    add_nested(path)
    nested = path / ".dev" / "nested"
    url = "https://someone:hunter2pass@example.invalid/r.git"
    git_in(nested, "remote", "add", "origin", url)
    conf = ".dev/nested/" + ".git" + "/config"
    shown = []
    for skip in ((), ("--skip", conf), ("--skip", ".dev/nested/a.txt")):
        assert world.run("archive", "done", *skip) == 69
        out = capsys.readouterr()
        shown.append(out.out + out.err)
    assert f"possible secret in {conf}" in shown[0]
    assert f"--skip {conf} lies inside .dev/nested" in shown[1]
    assert "--skip .dev/nested/a.txt lies inside .dev/nested" in shown[2]
    assert evidence_writes(world) == []
    assert world.run("archive", "done", "--skip", ".dev/nested") == 0
    out = capsys.readouterr()
    shown.append(out.out + out.err)
    assert not any(ln.startswith(".dev/nested") for ln in saved_paths_on_remote(world))
    assert "hunter2pass" not in " ".join(shown)


NO_MATCH = "saved copy failed: --skip .dev/nope matches no file to save"


@pytest.mark.parametrize("case", ["retire", "retire-as", "archive-as", "gate-logs"])
def test_a_skip_that_matches_no_candidate_refuses_with_nothing_written(
    world, capsys, case
):
    if case in ("retire-as", "archive-as"):
        path = world.add("gone", state="", dev=False)  # no pull request: --as is needed
        canned_git(world)
        argv: tuple[str, ...] = (case.split("-")[0], "gone", "--as", "abandoned")
    else:
        path = world.add("done", dev=False)
        if case == "gate-logs":
            write(path / ".dev" / "issues" / "12" / "gate-a.log", "test output\n")
        argv = ("retire", "done")
    skip = ("--skip", ".dev/nope")
    before = world.snapshot()
    assert world.run(*argv, *skip) == 0  # a dry run checks only the value's shape
    assert world.snapshot() == before
    capsys.readouterr()
    assert world.run(*argv, *skip, "--apply") == 69
    out = capsys.readouterr()
    assert NO_MATCH in out.out + out.err
    assert evidence_writes(world) == [] and not Path(world.clone).exists()
    assert world.removal_commands() == [] and world.snapshot() == before
    assert not any(v.startswith(("git restore", "git apply")) for v in world.verbs())


def test_a_plain_archive_with_no_candidates_refuses_a_skip_with_nothing_written(
    world, capsys
):
    world.add("done", dev=False)
    assert world.run("archive", "done") == 0  # nothing to save
    capsys.readouterr()
    assert world.run("archive", "done", "--skip", ".dev/nope") == 69
    assert NO_MATCH in capsys.readouterr().err
    assert evidence_writes(world) == [] and not Path(world.clone).exists()
