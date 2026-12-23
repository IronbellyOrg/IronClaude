"""The observer finds the sweep folder from a linked worktree (issue 1099, Task 12).

``find_sweep_dir`` keeps ``--sweep-dir`` first, then the nearest ancestor holding ``.dev/sweeps``,
then the ``.dev/sweeps`` of the main checkout named by the worktree's ``.git`` pointer file. The
observer may not import ``cli/sweep``, so ``_main_checkout`` is its own helper; the parity tests
compare it with ``project_scope`` on the same fixtures.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from superclaude.cli.observe import commands, sweepfile
from superclaude.cli.observe.sweepfile import find_sweep_dir, read_sweep
from superclaude.cli.sweep.scope import GIT_POINTER_LIMIT, project_scope


def make_main(base: Path, *, sweeps: bool = True) -> Path:
    main = base / "IronClaude"
    (main / ".git" / "worktrees" / "wt1").mkdir(parents=True)
    if sweeps:
        (main / ".dev" / "sweeps").mkdir(parents=True)
    return main


def make_worktree(base: Path, main: Path, pointer: str | None = None) -> Path:
    """A linked worktree under Orca's folder; ``pointer`` replaces the ``.git`` file text."""
    wt = base / "worktrees" / main.name / "wt1"
    (wt / "src" / "deep").mkdir(parents=True)
    text = pointer if pointer is not None else f"gitdir: {main}/.git/worktrees/wt1\n"
    (wt / ".git").write_text(text, encoding="utf-8")
    return wt


def test_a_linked_worktree_without_its_own_sweeps_finds_the_main_checkouts(tmp_path):
    main = make_main(tmp_path)
    wt = make_worktree(tmp_path, main)

    found = find_sweep_dir(None, True, str(wt / "src" / "deep"))

    assert found == main / ".dev" / "sweeps"


def test_the_nearest_ancestor_still_wins_and_the_explicit_folder_stays_first(tmp_path):
    main = make_main(tmp_path)
    wt = make_worktree(tmp_path, main)
    own = wt / ".dev" / "sweeps"
    own.mkdir(parents=True)
    explicit = tmp_path / "explicit"

    assert find_sweep_dir(None, True, str(wt)) == own
    assert find_sweep_dir(explicit, True, str(wt)) == explicit
    assert find_sweep_dir(None, False, str(wt)) is None  # a search needs the permission


def test_a_main_checkout_without_sweeps_gives_nothing(tmp_path):
    main = make_main(tmp_path, sweeps=False)
    wt = make_worktree(tmp_path, main)

    assert find_sweep_dir(None, True, str(wt)) is None


def test_the_reader_reads_the_main_checkouts_file_from_the_worktree(tmp_path):
    main = make_main(tmp_path)
    wt = make_worktree(tmp_path, main)
    (main / ".dev" / "sweeps" / "latest.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "observed_at": "2026-12-03T12:00:06Z",
                "collected": {"end": "2026-12-03T12:00:05Z"},
                "scope": {"runs": [], "root": "/repo"},
                "rows": [],
            }
        ),
        encoding="utf-8",
    )

    read = read_sweep(None, True, str(wt))

    assert read.state == "OK" and read.folder == str(main / ".dev" / "sweeps")


BAD_POINTERS = {
    "no gitdir": "not a pointer\n",
    "empty": "",
    "empty target": "gitdir:\n",
    "nul in target": "gitdir: /x\x00y\n",
    "wrong shape": "gitdir: /somewhere/else\n",
    "not a worktrees entry": "gitdir: {main}/.git/modules/wt1\n",
    "too long": "gitdir: {main}/.git/worktrees/wt1\n" + "x" * (GIT_POINTER_LIMIT + 1),
}


@pytest.mark.parametrize("name", sorted(BAD_POINTERS))
def test_a_pointer_of_an_unexpected_shape_or_size_gives_not_configured(tmp_path, name):
    main = make_main(tmp_path)
    wt = make_worktree(tmp_path, main, BAD_POINTERS[name].replace("{main}", str(main)))

    assert find_sweep_dir(None, True, str(wt)) is None  # no error
    assert sweepfile._main_checkout(wt) is None
    assert read_sweep(None, True, str(wt)).state == "NOT_CONFIGURED"
    assert project_scope(wt).known is False  # the sweep side agrees


def test_a_pointer_to_a_folder_that_is_not_a_main_checkout_gives_nothing(tmp_path):
    main = make_main(tmp_path)
    (main / ".git").rename(main / ".gitx")  # the target has no .git folder any more
    wt = make_worktree(tmp_path, main, f"gitdir: {main}/.git/worktrees/wt1\n")

    assert sweepfile._main_checkout(wt) is None
    assert find_sweep_dir(None, True, str(wt)) is None


def test_the_helper_and_project_scope_find_the_same_main_checkout(tmp_path):
    main = make_main(tmp_path)
    relative = make_worktree(tmp_path, main)
    absolute = make_worktree(tmp_path / "other", main)
    # a relative pointer, as git writes with ``worktree.useRelativePaths``
    relative_wt = tmp_path / "rel"
    relative_wt.mkdir()
    (relative_wt / ".git").write_text(
        "gitdir: ../IronClaude/.git/worktrees/wt1\n", encoding="utf-8"
    )

    for wt in (relative, absolute, relative_wt):
        scope = project_scope(wt)
        assert scope.known is True
        assert sweepfile._main_checkout(wt) == scope.main


def test_the_pointer_cap_is_the_one_the_sweep_uses():
    assert sweepfile.GIT_POINTER_LIMIT == GIT_POINTER_LIMIT == 4096


def test_the_search_runs_no_process(tmp_path, monkeypatch):
    main = make_main(tmp_path)
    wt = make_worktree(tmp_path, main)

    def forbidden(*args, **kwargs):
        raise AssertionError("a process was started")

    monkeypatch.setattr(subprocess, "run", forbidden)
    monkeypatch.setattr(subprocess, "Popen", forbidden)

    assert find_sweep_dir(None, True, str(wt)) == main / ".dev" / "sweeps"


def test_the_help_names_the_worktree_case_and_no_text_says_ten_minutes():
    sweep_dir = next(p for p in commands.observe_group.params if p.name == "sweep_dir")
    assert "worktree" in sweep_dir.help
    source = Path(commands.__file__).read_text(encoding="utf-8")
    assert "10 minute" not in source and "ten minute" not in source.lower()
    assert "300 second" in source
