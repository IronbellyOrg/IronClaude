"""Task 2: the allowlisted command runner, the command line and the file header.

Each refusal below must fail if its rule is removed from ``Runner.check_allowed``. The
runner is a positive allowlist (every command must match one exact argument shape), so
the refusals include bundled and shortened spellings of the banned options.
"""

from __future__ import annotations

import ast
import subprocess
import sys

import pytest

from .conftest import LANDED, SCRIPT, git_in

REPO = "IronbellyOrg/IronClaude"
HELPER = "credential.helper=!gh auth git-credential"


def _source() -> str:
    return SCRIPT.read_text(encoding="utf-8")


# --- command line -----------------------------------------------------------


def test_help_lists_the_four_verbs_and_the_two_flags():
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--help"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0
    for word in ("list", "archive", "retire", "prune", "--apply", "--out"):
        assert word in proc.stdout


def test_main_accepts_an_injected_runner(wc, runner_cls, tmp_path):
    runner = runner_cls()
    # no Orca answer and no git checkout here: the run reports it and exits 69, starting nothing else
    code = wc.main(
        ["list"], runner=runner, env={}, cwd=str(tmp_path), proc_root=str(tmp_path)
    )
    assert code == wc.EXIT_FAILED
    assert runner.commands and all(
        c.argv[:3]
        in (["orca", "repo", "list"], ["git", "rev-parse", "--git-common-dir"])
        for c in runner.commands
    )


def test_settings_defaults_and_idle_floor(wc):
    cfg = wc.settings({})
    assert cfg["idle_days"] == 7
    assert cfg["evidence_repo"] == "IronbellyOrg/run-evidence"
    assert wc.settings({"WORKTREE_CLEANUP_IDLE_DAYS": "3"})["idle_days"] == 3
    assert wc.settings({"WORKTREE_CLEANUP_IDLE_DAYS": "x"})["idle_days"] == 7


# --- refusals that need no working folder ---------------------------------------

BANNED = [
    # --force or -f on the removals, in every spelling and position
    ["git", "worktree", "remove", "--force", "/x"],
    ["git", "worktree", "remove", "-f", "/x"],
    ["git", "worktree", "remove", "-f", "-f", "/x"],
    ["git", "worktree", "remove", "--forc", "/x"],
    ["git", "worktree", "remove", "-fd", "/x"],
    ["git", "worktree", "remove", "/x", "--force"],
    ["orca", "worktree", "rm", "--worktree", "id:1", "--force"],
    ["orca", "worktree", "rm", "--worktree", "id:1", "-f"],
    ["orca", "worktree", "rm", "-f", "--worktree", "id:1"],
    ["orca", "worktree", "rm", "--force", "--worktree", "id:1"],
    ["orca", "worktree", "rm", "--worktree", "id:1", "--forc"],
    ["orca", "worktree", "rm", "--worktree", "id:1", "-fy"],
    ["orca", "worktree", "rm", "--worktree", "id:1", "--force=true"],
    ["orca", "worktree", "rm", "--worktree", "--force"],
    # git branch -D in every spelling, and the list form that used to return early
    ["git", "branch", "-D", "topic"],
    ["git", "branch", "-Dq", "topic"],
    ["git", "branch", "-df", "topic"],
    ["git", "branch", "-d", "-f", "topic"],
    ["git", "branch", "--delete", "--force", "topic"],
    ["git", "branch", "--del", "topic"],
    ["git", "branch", "--list", "-D", "x"],
    ["git", "branch", "-d", "topic", "other"],
    # rm, prune and clean
    ["rm", "-rf", "/x"],
    ["rm", "file"],
    ["/bin/rm", "file"],
    ["git", "worktree", "prune"],
    ["git", "worktree", "prune", "--dry-run"],
    ["git", "clean", "-fdx"],
    ["git", "clean", "-fx"],
    ["git", "clean", "-f", "-x", "--", "a"],
    # an option that writes a file from a read verb, also shortened
    ["git", "log", "--output=/tmp/x"],
    ["git", "log", "--outp=/tmp/x"],
    ["git", "diff", "--output=/tmp/x"],
    ["git", "diff", "--ext-diff"],
    ["git", "status", "-zu"],
    ["git", "log", "-n1"],
    # git options that change its behaviour
    ["git", "-c", "core.sshCommand=x", "status"],
    ["git", "-c", HELPER, "status"],
    ["git", "--git-dir=/x", "status"],
    ["git", "-C"],
    ["git"],
]


@pytest.mark.parametrize("argv", BANNED, ids=[" ".join(a) for a in BANNED])
def test_banned_shapes_are_refused_before_any_process_starts(
    wc, never_run_runner, argv
):
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.check_allowed(argv)
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.run(argv)
    assert never_run_runner.commands == []


UNLISTED = [
    ["git", "reset", "--hard"],
    ["git", "reset"],
    ["git", "checkout", "topic"],
    ["git", "stash"],
    ["git", "merge", "topic"],
    ["git", "show", "HEAD"],
    ["mv", "a", "b"],
    ["find", ".", "-delete"],
    ["gh", "pr", "merge", "1", "--repo", REPO],
    ["gh", "pr", "create", "--repo", REPO],
    ["gh", "api", "repos/o/r"],
    ["orca", "automations", "create"],
    ["orca", "worktree", "create", "--name", "x"],
    ["python3", "-c", "print(1)"],
]


@pytest.mark.parametrize("argv", UNLISTED, ids=[" ".join(a) for a in UNLISTED])
def test_unlisted_commands_are_refused(wc, never_run_runner, argv):
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.check_allowed(argv)
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.run(argv)
    assert never_run_runner.commands == []


# --- the push to the evidence repo ----------------------------------------------


@pytest.fixture
def evidence(tmp_path):
    path = tmp_path / "evidence"
    path.mkdir()
    return path


PUSH_REFUSED = [
    ["push", "--delete", "origin", "topic"],
    ["push", "-d", "origin", "topic"],
    ["push", "-df", "origin", "topic"],
    ["push", "-fd", "origin", "topic"],
    ["push", "--dele", "origin", "topic"],
    ["push", "--del", "origin", "topic"],
    ["push", "--force", "origin", "main"],
    ["push", "--forc", "origin", "main"],
    ["push", "-f", "origin", "main"],
    ["push", "--force-with-lease", "origin", "main"],
    ["push", "--force-if-includes", "origin", "main"],
    ["push", "--mirror", "origin"],
    ["push", "--prune", "origin", "main"],
    ["push", "--all", "origin"],
    ["push", "-o", "x", "origin", "main"],
    ["push", "origin", "+main"],
    ["push", "origin", "main:main"],
    ["push", "origin", ":topic"],
    ["push", "origin", "+main:main"],
    ["push", "origin", "HEAD:refs/heads/x"],
    ["push", "origin", "refs/heads/*"],
    ["push", "upstream", "main"],
    ["push", "https://example.invalid/r.git", "main"],
    ["push", "origin"],
    ["push", "origin", "main", "other"],
    ["push"],
]


@pytest.mark.parametrize("tail", PUSH_REFUSED, ids=[" ".join(t) for t in PUSH_REFUSED])
def test_push_shapes_are_refused_inside_the_evidence_clone(
    wc, runner_cls, evidence, tail
):
    runner = runner_cls(evidence_dir=str(evidence))
    with pytest.raises(wc.RefusedCommand):
        runner.run(["git", *tail], cwd=str(evidence))
    with pytest.raises(wc.RefusedCommand):
        runner.run(["git", "-c", HELPER, *tail], cwd=str(evidence))
    assert runner.commands == []


def test_push_is_allowed_only_in_its_exact_shape_inside_the_evidence_clone(
    wc, runner_cls, evidence, tmp_path
):
    other = tmp_path / "other"
    other.mkdir()
    r = runner_cls(evidence_dir=str(evidence))
    r.check_allowed(["git", "push", "origin", "main"], cwd=str(evidence))
    r.check_allowed(
        ["git", "push", "--porcelain", "origin", "topic/a-1"], cwd=str(evidence)
    )
    r.check_allowed(["git", "-c", HELPER, "push", "origin", "main"], cwd=str(evidence))
    r.check_allowed(["git", "-C", str(evidence), "push", "origin", "main"])
    # not the evidence clone, or no working folder at all
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(["git", "push", "origin", "main"], cwd=str(other))
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(["git", "push", "origin", "main"])
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(
            ["git", "-C", str(other), "push", "origin", "main"], cwd=str(evidence)
        )
    # the credential helper is the only -c value, and only on a push
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(
            ["git", "-c", "core.sshCommand=x", "push", "origin", "main"],
            cwd=str(evidence),
        )
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(["git", "-c", HELPER, "fetch", "origin"], cwd=str(evidence))


PUSH = ["push", "origin", "main"]


def test_a_relative_dash_c_option_is_joined_onto_the_running_folder_not_the_process_folder(
    wc, runner_cls, evidence, tmp_path, monkeypatch
):
    """``git -C .`` means the running folder; it must not mean the folder of this process."""
    other = tmp_path / "other"
    other.mkdir()
    (evidence / "sub").mkdir()
    r = runner_cls(evidence_dir=str(evidence))
    monkeypatch.chdir(evidence)  # the process sits inside the evidence clone
    # the running folder is somewhere else: a relative -C must stay there and be refused
    for tail in (["-C", "."], ["-C", "sub"], ["-C", "sub", "-C", ".."]):
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(["git", *tail, *PUSH], cwd=str(other))
    # a chain starting from an absolute folder elsewhere stays elsewhere
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(["git", "-C", str(other), "-C", ".", *PUSH], cwd=str(evidence))
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(["git", "-C", str(other), "-C", "..", *PUSH], cwd=str(evidence))


def test_chained_dash_c_values_are_joined_one_after_the_other(
    wc, runner_cls, evidence, tmp_path, monkeypatch
):
    other = tmp_path / "other"
    other.mkdir()
    (evidence / "sub").mkdir()
    r = runner_cls(evidence_dir=str(evidence))
    monkeypatch.chdir(other)  # the process is outside the clone
    # relative to the running folder (the clone): the clone itself, so allowed
    for tail in (
        ["-C", "."],
        ["-C", "sub", "-C", ".."],
        ["-C", str(evidence), "-C", "."],
    ):
        r.check_allowed(["git", *tail, *PUSH], cwd=str(evidence))
    # one step up from the clone is not the clone
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(["git", "-C", "..", *PUSH], cwd=str(evidence))
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(
            ["git", "-C", "sub", "-C", "..", "-C", "..", *PUSH], cwd=str(evidence)
        )
    # with no running folder the process folder is the base, as it is when git starts
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(["git", "-C", ".", *PUSH])
    monkeypatch.chdir(evidence)
    r.check_allowed(["git", "-C", ".", *PUSH])


def test_other_evidence_clone_verbs_have_one_exact_shape(
    wc, runner_cls, evidence, tmp_path
):
    other = tmp_path / "other"
    other.mkdir()
    r = runner_cls(evidence_dir=str(evidence))
    ok = [
        ["git", "fetch", "origin"],
        ["git", "fetch", "--quiet", "origin"],
        ["git", "add", "--", "worktree-a/manifest.md", "worktree-a/part-01"],
        ["git", "commit", "-m", "save worktree-a"],
        ["git", "commit", "--quiet", "-m", "save worktree-a"],
        ["git", "rebase", "origin/main"],
        ["git", "rebase", "--abort"],
    ]
    for argv in ok:
        r.check_allowed(argv, cwd=str(evidence))
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(argv, cwd=str(other))
    refused = [
        ["git", "fetch", "--all"],
        ["git", "fetch", "--prune", "origin"],
        ["git", "fetch", "upstream"],
        ["git", "add", "-A"],
        ["git", "add", "."],
        ["git", "add", "--", ":(top)x"],
        ["git", "add", "--", "../x"],
        ["git", "commit", "-a", "-m", "x"],
        ["git", "commit", "--amend", "-m", "x"],
        ["git", "commit", "-m", "-x"],
        ["git", "rebase", "-i", "origin/main"],
        ["git", "rebase", "--interactive", "origin/main"],
        ["git", "rebase", "main"],
    ]
    for argv in refused:
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(argv, cwd=str(evidence))


def test_clone_only_into_the_evidence_folder(wc, runner_cls, evidence, tmp_path):
    r = runner_cls(evidence_dir=str(evidence))
    r.check_allowed(["git", "clone", f"https://github.com/{REPO}.git", str(evidence)])
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(
            ["git", "clone", f"https://github.com/{REPO}.git", str(tmp_path / "x")]
        )
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(
            [
                "git",
                "clone",
                "--mirror",
                f"https://github.com/{REPO}.git",
                str(evidence),
            ]
        )
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(["git", "clone", "--depth", "1", "u", str(evidence)])
    with pytest.raises(wc.RefusedCommand):
        runner_cls().check_allowed(["git", "clone", "u", "/e"])


# --- gh, orca, the landed check -----------------------------------------------------


def test_gh_has_three_shapes_and_an_explicit_repo_of_our_owners(wc, never_run_runner):
    ok = [
        [
            "gh",
            "pr",
            "list",
            "--repo",
            REPO,
            "--head",
            "b",
            "--state",
            "all",
            "--json",
            "number",
            "--limit",
            "5",
        ],
        ["gh", "pr", "view", "700", "--repo", REPO, "--json", "state,mergedAt"],
        ["gh", "issue", "view", "5", "--repo", "ironbellygroup/other"],
    ]
    for argv in ok:
        never_run_runner.check_allowed(argv)
    refused = [
        ["gh", "pr", "list", "--head", "x"],
        ["gh", "pr", "list", "--repo", REPO, "--repo", REPO],
        ["gh", "pr", "list", "--repo", "SuperClaude-Org/SuperClaude_Framework"],
        ["gh", "pr", "list", "--repo", REPO, "--web"],
        ["gh", "pr", "list", "--repo", REPO, "-R", "o/r"],
        ["gh", "pr", "list", "--repo", "bad repo"],
        ["gh", "pr", "view", "--repo", REPO],
        ["gh", "pr", "view", "x1", "--repo", REPO],
        ["gh", "pr", "view", "7", "8", "--repo", REPO],
        ["gh", "issue", "list", "--repo", REPO],
        ["gh", "repo", "clone", REPO, "/e"],
        ["gh", "pr", "list", "--repo"],
    ]
    for argv in refused:
        with pytest.raises(wc.RefusedCommand):
            never_run_runner.check_allowed(argv)


ORCA_OK = [
    ["orca", "repo", "list", "--json"],
    ["orca", "repo", "list"],
    ["orca", "worktree", "list", "--json"],
    ["orca", "worktree", "ps", "--json"],
    ["orca", "reference", "list", "--worktree", "id:1", "--json"],
    ["orca", "terminal", "list", "--worktree", "id:1"],
    ["orca", "worktree", "rm", "--worktree", "id:1"],
]


@pytest.mark.parametrize("argv", ORCA_OK, ids=[" ".join(a) for a in ORCA_OK])
def test_orca_allowed_shapes(never_run_runner, argv):
    never_run_runner.check_allowed(argv)


def test_orca_other_shapes_are_refused(wc, never_run_runner):
    for argv in (
        ["orca", "repo", "list", "--all"],
        ["orca", "worktree", "ps", "--watch"],
        ["orca", "terminal", "list"],
        ["orca", "terminal", "list", "--worktree", "id:1", "--all"],
        ["orca", "worktree", "rm"],
        ["orca", "worktree", "rm", "--worktree", "id:1", "extra"],
        ["orca", "worktree"],
        ["orca"],
    ):
        with pytest.raises(wc.RefusedCommand):
            never_run_runner.check_allowed(argv)


def test_orca_terminal_close_needs_authorization(wc, never_run_runner):
    argv = ["orca", "terminal", "close", "--worktree", "id:7", "--all"]
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.check_allowed(argv)
    never_run_runner.authorize_close("id:7")
    never_run_runner.check_allowed(argv)
    # another worktree, a missing --all or an extra option is still refused
    for other in (
        ["orca", "terminal", "close", "--worktree", "id:8", "--all"],
        ["orca", "terminal", "close", "--worktree", "id:7"],
        ["orca", "terminal", "close", "--worktree", "id:7", "--all", "--force"],
        ["orca", "terminal", "close", "--all", "--worktree", "id:7"],
    ):
        with pytest.raises(wc.RefusedCommand):
            never_run_runner.check_allowed(other)


def test_landed_check_only_from_the_lookup_locations(wc, never_run_runner):
    never_run_runner.check_allowed(["bash", LANDED, "12"])
    never_run_runner.check_allowed([LANDED, "12"])
    elsewhere = "/tmp/evil/sc-closeout-protocol/scripts/branch-landed.sh"
    for argv in (
        ["bash", elsewhere, "12"],
        [elsewhere, "12"],
        ["bash", "/tmp/evil.sh", "12"],
        ["bash", LANDED, "abc"],
        ["bash", LANDED, "12", "13"],
        ["bash", LANDED],
        ["bash", "-c", "echo hi"],
        ["bash", LANDED + "/../../../x.sh", "12"],
    ):
        with pytest.raises(wc.RefusedCommand):
            never_run_runner.check_allowed(argv)


def test_default_lookup_locations_follow_the_recorded_order(wc):
    paths = wc.default_landed_paths()
    assert len(paths) == 3
    tail = "skills/sc-closeout-protocol/scripts/branch-landed.sh"
    assert paths[0].endswith("/.claude/" + tail)
    assert paths[1].endswith("/.claude/" + tail)
    assert paths[2].endswith("/src/superclaude/" + tail)
    assert paths[0] != paths[1]


# --- git clean ----------------------------------------------------------------------


def test_git_clean_only_for_registered_saved_paths(wc, never_run_runner, tmp_path):
    wt = tmp_path / "wt"
    wt.mkdir()
    argv = ["xargs", "-0", "git", "clean", "-f", "-x", "--"]
    never_run_runner.register_saved(str(wt), [".dev/a b.txt", ".dev/c.log"])
    ok = b".dev/a b.txt\0.dev/c.log\0"
    never_run_runner.check_allowed(argv, cwd=str(wt), stdin=ok)
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.check_allowed(argv, cwd=str(wt), stdin=ok + b"other.txt\0")
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.check_allowed(argv, cwd=str(wt), stdin=b"")
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.check_allowed(argv, cwd=str(tmp_path), stdin=ok)
    for other in (
        ["xargs", "-0", "git", "clean", "-f", "-d", "-x", "--"],
        ["xargs", "-0", "git", "clean", "-fx", "--"],
        ["xargs", "-0", "git", "clean", "-f", "-x"],
        ["xargs", "git", "clean", "-f", "-x", "--"],
        ["xargs", "-0", "rm", "--"],
    ):
        with pytest.raises(wc.RefusedCommand):
            never_run_runner.check_allowed(other, cwd=str(wt), stdin=ok)


# --- read verbs and named write verbs: exact shapes ------------------------------------


def test_read_and_named_write_shapes_are_allowed(wc, never_run_runner):
    ok = [
        ["git", "status", "--porcelain", "-z", "--ignored"],
        ["git", "status", "--untracked-files=all"],
        ["git", "worktree", "list"],
        ["git", "worktree", "list", "--porcelain"],
        ["git", "worktree", "remove", "/some/path"],
        ["git", "branch", "-d", "topic"],
        ["git", "branch", "--list", "topic"],
        ["git", "branch", "--show-current"],
        ["git", "remote", "get-url", "origin"],
        ["git", "config", "--get", "remote.origin.url"],
        ["git", "rev-parse", "HEAD"],
        ["git", "rev-parse", "--verify", "HEAD"],
        ["git", "rev-parse", "--abbrev-ref", "HEAD"],
        ["git", "-C", "/some/wt", "rev-parse", "--show-toplevel"],
        ["git", "log", "-1", "--format=%H", "HEAD"],
        ["git", "log", "--format=%H", "a..b", "--", "p"],
        ["git", "ls-files", "-z", "--others", "--ignored", "--exclude-standard"],
        ["git", "ls-tree", "-r", "--name-only", "HEAD"],
        ["git", "merge-base", "--is-ancestor", "a", "b"],
        ["git", "rev-list", "--count", "a..b"],
        ["git", "diff", "--quiet", "HEAD", "--", "p"],
        ["tar", "-tzf", "/x/ignored.tar.gz"],
        ["bash", LANDED, "12"],
    ]
    for argv in ok:
        never_run_runner.check_allowed(argv)
    for argv in (
        ["tar", "-xzf", "/x/a.tar.gz"],
        ["tar", "-tzf", "-x"],
        ["tar", "-tzf"],
        ["git", "status", "--short"],
        ["git", "status", "x"],
        ["git", "worktree", "list", "--verbose"],
        ["git", "worktree", "remove"],
        ["git", "worktree", "remove", "-x"],
        ["git", "worktree", "add", "/x"],
        ["git", "remote", "add", "o", "u"],
        ["git", "remote", "get-url"],
        ["git", "config", "--set", "a", "b"],
        ["git", "config", "user.name", "x"],
        ["git", "merge-base", "a"],
        ["git", "rev-list", "a", "--"],
        ["git", "log", "--format"],
        ["git", "rev-parse", "+x"],
        ["git", "rev-parse", ":/x"],
    ):
        with pytest.raises(wc.RefusedCommand):
            never_run_runner.check_allowed(argv)


# --- the shapes of the reason save ----------------------------------------------------

PATCH_FLAGS = [
    "--binary", "--full-index", "--no-renames", "--no-ext-diff", "--no-textconv", "--no-color",
    "--src-prefix=a/", "--dst-prefix=b/",
]  # fmt: skip
OID = "a" * 40
OID256 = "b" * 64


def _cached(tail):
    return [*tail[:-1], "--cached", tail[-1]]


WORKTREE_READS = [
    ["diff", *PATCH_FLAGS, "HEAD"],
    ["diff", *PATCH_FLAGS, "--cached", "HEAD"],
    ["diff", "--name-only", "-z", "--no-renames", "HEAD"],
    ["diff", "--name-only", "-z", "--no-renames", "--cached", "HEAD"],
    ["diff", "--numstat", "-z", "--no-renames", "HEAD"],
    ["diff", "--numstat", "-z", "--no-renames", "--cached", "HEAD"],
    ["diff", "--raw", "-z", "--no-renames", "--full-index", "--cached", "HEAD"],
    ["rev-list", "--count", "HEAD", "--not", "--remotes"],
    ["rev-list", "--objects", "HEAD", "--not", "--remotes"],
    [
        "log",
        "--format=",
        "--name-only",
        "-z",
        "--no-renames",
        "-m",
        "--root",
        "--diff-filter=d",
        "HEAD",
        "--not",
        "--remotes",
    ],  # fmt: skip
    ["fetch", "--prune", "origin"],
]
# (tail, needs standard input)
WORKTREE_WITH_INPUT = [
    ["cat-file", "--batch"],
    ["apply", "--check", "--reverse"],
    ["apply", "--check", "--reverse", "--cached"],
    ["apply"],
    ["apply", "--reverse"],
    ["apply", "--cached"],
    ["apply", "--reverse", "--cached"],
]
NESTED_READS = [
    ["cat-file", "--batch-all-objects", "--batch"],
    ["rev-list", "--objects", "--all", "--reflog", "--indexed-objects"],
    [
        "log",
        "--format=",
        "--name-only",
        "-z",
        "--no-renames",
        "-m",
        "--all",
        "--reflog",
    ],
    ["ls-files", "-z", "--cached"],
]
IDS = (OID + "\n" + OID256 + "\n").encode()
PATCH = b"diff --git a/f b/f\n"


@pytest.fixture
def folders(tmp_path, never_run_runner):
    """A registered worktree, a registered nested folder and an unregistered one."""
    wt, nested, other = (tmp_path / n for n in ("wt", "wt/nested", "other"))
    for d in (wt, nested, other):
        d.mkdir(parents=True, exist_ok=True)
    never_run_runner.register_worktree(str(wt))
    never_run_runner.register_nested([str(nested)])
    return never_run_runner, wt, nested, other


def _stdin_for(tail):
    return IDS if tail[0] == "cat-file" else PATCH


def test_every_new_read_shape_is_accepted_in_a_registered_worktree_only(wc, folders):
    r, wt, nested, other = folders
    for tail in WORKTREE_READS:
        r.check_allowed(["git", *tail], cwd=str(wt))
        for bad in (str(other), str(nested), None):
            with pytest.raises(wc.RefusedCommand):
                r.check_allowed(["git", *tail], cwd=bad, stdin=_stdin_for(tail))
    for tail in WORKTREE_WITH_INPUT:
        r.check_allowed(["git", *tail], cwd=str(wt), stdin=_stdin_for(tail))
        for bad in (str(other), str(nested), None):
            with pytest.raises(wc.RefusedCommand):
                r.check_allowed(["git", *tail], cwd=bad, stdin=_stdin_for(tail))


def test_a_new_shape_with_an_added_flag_or_another_ref_is_refused(wc, folders):
    r, wt, _n, _o = folders
    bad = [
        ["diff", *PATCH_FLAGS, "HEAD", "--force"],
        ["diff", *PATCH_FLAGS, "main"],
        ["diff", *PATCH_FLAGS, "HEAD", "--", "f"],
        ["diff", *PATCH_FLAGS[:-1], "HEAD"],
        ["diff", "--ext-diff", *PATCH_FLAGS, "HEAD"],
        ["diff", "--name-only", "-z", "HEAD"],
        ["diff", "--name-only", "-z", "--no-renames", "main"],
        ["diff", "--numstat", "-z", "--no-renames", "HEAD", "--cached"],
        ["diff", "--raw", "-z", "--no-renames", "--full-index", "HEAD"],
        ["rev-list", "--count", "HEAD", "--not", "--remotes", "--all"],
        ["rev-list", "--count", "main", "--not", "--remotes"],
        ["rev-list", "--objects", "HEAD", "--not", "--all"],
        ["rev-list", "--objects", "--all", "--reflog", "--indexed-objects"],
        [
            "log",
            "--format=",
            "--name-only",
            "-z",
            "--no-renames",
            "-m",
            "--root",
            "--diff-filter=d",
            "HEAD",
            "--not",
            "--remotes",
            "-p",
        ],  # fmt: skip
        ["log", "--name-only", "-z", "HEAD", "--not", "--remotes"],
        ["fetch", "--prune", "origin", "--force"],
        ["fetch", "--prune", "--force", "origin"],
        ["fetch", "--prune", "upstream"],
        ["fetch", "-f", "origin"],
        ["bundle", "create", "/tmp/x.bundle", "HEAD", "--not", "--remotes"],
        ["bundle", "create", "-", "HEAD", "--not", "--remotes"],
        ["bundle", "verify", "-"],
        ["bundle", "verify", "/tmp/x.bundle"],
        ["bundle", "unbundle", "-"],
        ["apply", "--check", "--reverse", "p.patch"],
        ["apply", "p.patch"],
        ["apply", "--index"],
        ["apply", "--force"],
        ["apply", "--reverse", "--index"],
        ["apply", "--check"],
        ["cat-file", "--batch", "--follow-symlinks"],
        ["cat-file", "-p", "HEAD"],
        ["cat-file", "--batch-all-objects", "--batch"],  # nested only
        ["ls-files", "-z", "--cached"],  # nested only
    ]
    for tail in bad:
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(["git", *tail], cwd=str(wt), stdin=PATCH)
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(["git", *tail], cwd=str(wt), stdin=IDS)


def test_input_shapes_need_their_input(wc, folders):
    r, wt, _n, _o = folders
    for tail in WORKTREE_WITH_INPUT:
        for none in (None, b""):
            with pytest.raises(wc.RefusedCommand):
                r.check_allowed(["git", *tail], cwd=str(wt), stdin=none)
    # cat-file input is object ids only, one per line
    cat = ["git", "cat-file", "--batch"]
    r.check_allowed(cat, cwd=str(wt), stdin=OID.encode())  # no final newline
    for text in (
        b"HEAD\n",
        b"-e\n",
        b"abc\n",
        (OID + " extra\n").encode(),
        (OID + "\r\n").encode(),
        (OID + "\n\n").encode(),
        ("A" * 40 + "\n").encode(),
        b"\xff\n",
        b"\n",
        PATCH,
        (OID + ":path\n").encode(),
    ):
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(cat, cwd=str(wt), stdin=text)


def test_nested_read_shapes_only_for_a_registered_nested_folder(wc, folders):
    r, wt, nested, other = folders
    for tail in NESTED_READS:
        r.check_allowed(["git", *tail], cwd=str(nested))
        for bad in (str(wt), str(other), None):
            with pytest.raises(wc.RefusedCommand):
                r.check_allowed(["git", *tail], cwd=bad)
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(["git", *tail, "--force"], cwd=str(nested))
    # any input given to a nested cat-file must still be object ids
    nested_cat = ["git", "cat-file", "--batch-all-objects", "--batch"]
    r.check_allowed(nested_cat, cwd=str(nested), stdin=IDS)
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(nested_cat, cwd=str(nested), stdin=b"HEAD\n")
    # the worktree shapes do not run in a nested folder
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(["git", "cat-file", "--batch"], cwd=str(nested), stdin=IDS)


def test_restore_only_for_registered_saved_paths_in_a_worktree(wc, folders):
    r, wt, nested, other = folders
    r.register_saved(str(wt), [".dev/a b.txt", "src/x.py"])
    r.register_saved(str(nested), ["inner.txt"])
    head = ["git", "restore", "--staged", "--worktree", "--"]
    r.check_allowed([*head, ".dev/a b.txt", "src/x.py"], cwd=str(wt))
    for argv, cwd in (
        ([*head, "src/other.py"], wt),
        ([*head, "src/x.py", "src/other.py"], wt),
        ([*head], wt),
        ([*head, "inner.txt"], wt),
        (["git", "restore", "--staged", "--worktree", "src/x.py"], wt),
        (["git", "restore", "--worktree", "--", "src/x.py"], wt),
        (
            [
                "git",
                "restore",
                "--source=HEAD~1",
                "--staged",
                "--worktree",
                "--",
                "src/x.py",
            ],
            wt,
        ),
        ([*head, "src/x.py"], other),
        ([*head, "inner.txt"], nested),  # a nested folder never gets a restore
        ([*head, "src/x.py"], None),
    ):
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(argv, cwd=str(cwd) if cwd else None)


# --- the search of the committed records (issue 1740) ---------------------------------

GREP_HEAD = [
    "grep", "-a", "-z", "-o", "-E", "--no-line-number", "--no-column", "--no-color",
    "-f", "-", "HEAD",
]  # fmt: skip
GREP_END = ["--", ".dev/tasks"]
DEV_REF = "refs/remotes/origin/integration"
SUMS = b"|".join([b"a" * 64, b"A" * 64, b"0" * 63 + b"f"]) + b"\n"


def test_the_record_search_is_accepted_in_a_registered_worktree_with_valid_input(
    wc, folders
):
    r, wt, nested, other = folders
    for refs in ([], [DEV_REF]):
        argv = ["git", *GREP_HEAD, *refs, *GREP_END]
        r.check_allowed(argv, cwd=str(wt), stdin=SUMS)
        for bad in (str(other), str(nested), None):
            with pytest.raises(wc.RefusedCommand):
                r.check_allowed(argv, cwd=bad, stdin=SUMS)
    most = b"|".join([b"a" * 64] * wc.RECORD_GREP_MAX_VALUES) + b"\n"
    r.check_allowed(["git", *GREP_HEAD, *GREP_END], cwd=str(wt), stdin=most)


def test_the_record_search_refuses_any_other_input(wc, folders):
    r, wt, _n, _o = folders
    argv = ["git", *GREP_HEAD, *GREP_END]
    one = b"a" * 64
    for text in (
        None,
        b"",
        one,  # no final newline
        b"\n",
        one + b" \n",
        one + b"|\n",
        b"aA" * 32 + b"\n",  # mixed case
        b"a" * 63 + b"\n",
        b"a" * 65 + b"\n",
        b"g" * 64 + b"\n",
        one + b"\n" + one + b"\n",  # a second line
        one + b"\n\n",
        one + b"\r\n",
        b"a" * 62 + b".*\n",
        b"(" + one + b")\n",
        b"\xff" * 64 + b"\n",
        b"|".join([one] * (wc.RECORD_GREP_MAX_VALUES + 1)) + b"\n",
    ):
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(argv, cwd=str(wt), stdin=text)


def test_the_record_search_refuses_any_other_tail(wc, folders):
    r, wt, _n, _o = folders
    bad = [
        ["grep", "-e", "x"],
        ["grep", "-f", "-", "HEAD", *GREP_END],
        [*GREP_HEAD, "-i", *GREP_END],
        [*GREP_HEAD[:1], "-i", *GREP_HEAD[1:], *GREP_END],
        [*GREP_HEAD[:1], "--textconv", *GREP_HEAD[1:], *GREP_END],
        [*GREP_HEAD[:1], "-O", *GREP_HEAD[1:], *GREP_END],
        [*GREP_HEAD[:1], *GREP_HEAD[2:], *GREP_END],  # without -a
        [*GREP_HEAD[:1], *reversed(GREP_HEAD[1:4]), *GREP_HEAD[4:], *GREP_END],
        [*GREP_HEAD[:-3], "-f", "patterns.txt", "HEAD", *GREP_END],
        [*GREP_HEAD[:-1], *GREP_END],  # no HEAD: the working files
        [*GREP_HEAD[:-1], "main", *GREP_END],
        [*GREP_HEAD, "main", *GREP_END],
        [*GREP_HEAD, "refs/remotes/upstream/main", *GREP_END],
        [*GREP_HEAD, "refs/heads/main", *GREP_END],
        [*GREP_HEAD, DEV_REF, DEV_REF, *GREP_END],  # a second remote ref
        [*GREP_HEAD, DEV_REF, "refs/remotes/origin/main", *GREP_END],
        [*GREP_HEAD, DEV_REF],
        [*GREP_HEAD],
        [*GREP_HEAD, "--", "."],
        [*GREP_HEAD, "--", ".dev"],
        [*GREP_HEAD, "--", ".dev/tasks", "src"],
        [*GREP_HEAD, ".dev/tasks"],
        [*GREP_HEAD, "--cached", *GREP_END],
    ]
    for tail in bad:
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(["git", *tail], cwd=str(wt), stdin=SUMS)


def test_registering_a_nested_folder_does_not_let_clean_touch_it(wc, folders):
    r, _wt, nested, _o = folders
    argv = ["xargs", "-0", "git", "clean", "-f", "-x", "--"]
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(argv, cwd=str(nested), stdin=b"inner.txt\0")
    r.register_saved(str(nested), ["inner.txt"])
    r.check_allowed(
        argv, cwd=str(nested), stdin=b"inner.txt\0"
    )  # saved_paths decides alone
    # a registered worktree alone does not allow a clean either
    wt2 = nested.parent / "wt2"
    wt2.mkdir()
    r.register_worktree(str(wt2))
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(argv, cwd=str(wt2), stdin=b"x\0")
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(["git", "clean", "-f", "-x", "--", "x"], cwd=str(wt2))


BUNDLE_REST = ["HEAD", "--not", "--remotes"]


@pytest.fixture
def bundle_setup(tmp_path, folders):
    r, wt, nested, other = folders
    tmp = tmp_path / "private"
    tmp.mkdir()
    r.register_tempdir(str(tmp))
    return r, wt, other, tmp


def test_bundle_shapes_need_a_registered_worktree_and_a_file_in_a_registered_tempdir(
    wc, bundle_setup
):
    r, wt, other, tmp = bundle_setup
    f = str(tmp / "b.bundle")
    for tail in (["bundle", "create", f, *BUNDLE_REST], ["bundle", "verify", f]):
        r.check_allowed(["git", *tail], cwd=str(wt))
        for bad in (str(other), None):
            with pytest.raises(wc.RefusedCommand):
                r.check_allowed(["git", *tail], cwd=bad)


def test_a_bundle_file_outside_a_registered_tempdir_is_refused(
    wc, bundle_setup, tmp_path
):
    r, wt, other, tmp = bundle_setup
    for f in (
        str(other / "b.bundle"),
        str(tmp.parent / "b.bundle"),  # the parent of the tempdir
        str(tmp / "sub" / "b.bundle"),  # not a plain child
        str(tmp),  # the folder itself
        "b.bundle",  # relative
        "",
    ):
        for tail in (["bundle", "create", f, *BUNDLE_REST], ["bundle", "verify", f]):
            with pytest.raises(wc.RefusedCommand):
                r.check_allowed(["git", *tail], cwd=str(wt))


def test_a_dotdot_or_symlink_escape_from_the_tempdir_is_refused(
    wc, bundle_setup, tmp_path
):
    r, wt, other, tmp = bundle_setup
    (tmp / "link").symlink_to(other)  # a folder link out of the tempdir
    (tmp / "flink.bundle").symlink_to(other / "x.bundle")  # a file link out of it
    for f in (
        str(tmp / ".." / "other" / "b.bundle"),
        str(tmp / "sub" / ".." / "b.bundle"),
        str(tmp / "link" / "b.bundle"),
        str(tmp / "flink.bundle"),
    ):
        for tail in (["bundle", "create", f, *BUNDLE_REST], ["bundle", "verify", f]):
            with pytest.raises(wc.RefusedCommand):
                r.check_allowed(["git", *tail], cwd=str(wt))


def test_a_bundle_shape_with_an_extra_flag_or_the_old_dash_form_is_refused(
    wc, bundle_setup
):
    r, wt, _o, tmp = bundle_setup
    f = str(tmp / "b.bundle")
    for tail in (
        ["bundle", "create", f, *BUNDLE_REST, "--all"],
        ["bundle", "create", f, "main", "--not", "--remotes"],
        ["bundle", "create", f, "HEAD"],
        ["bundle", "create", "--all", f, *BUNDLE_REST],
        ["bundle", "verify", f, "--quiet"],
        ["bundle", "verify", "--quiet", f],
        ["bundle", "unbundle", f],
        ["bundle", "create", "-", *BUNDLE_REST],
        ["bundle", "verify", "-"],
    ):
        with pytest.raises(wc.RefusedCommand):
            r.check_allowed(["git", *tail], cwd=str(wt), stdin=PATCH)


def test_registering_a_tempdir_does_not_let_clean_or_restore_touch_it(wc, bundle_setup):
    r, wt, _o, tmp = bundle_setup
    r.register_worktree(str(tmp))
    assert r.saved_paths == {}
    head = ["git", "restore", "--staged", "--worktree", "--"]
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed([*head, "x"], cwd=str(tmp))
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(
            ["xargs", "-0", "git", "clean", "-f", "-x", "--"],
            cwd=str(tmp),
            stdin=b"x\0",
        )
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed([*head, "b.bundle"], cwd=str(wt))


def test_the_tempdir_registry_is_not_read_by_saved_or_nested_checks(
    wc, folders, tmp_path
):
    r, wt, nested, _o = folders
    r.register_tempdir(str(wt))
    r.register_tempdir(str(nested))
    assert r.saved_paths == {} and r.nested == {str(nested)}
    with pytest.raises(wc.RefusedCommand):
        r.check_allowed(
            ["git", "restore", "--staged", "--worktree", "--", "x"], cwd=str(wt)
        )


def test_the_registries_hold_real_paths(wc, tmp_path, never_run_runner):
    real = tmp_path / "real"
    real.mkdir()
    (tmp_path / "link").symlink_to(real)
    never_run_runner.register_worktree(str(tmp_path / "link"))
    never_run_runner.check_allowed(
        ["git", "rev-list", "--count", "HEAD", "--not", "--remotes"], cwd=str(real)
    )
    assert never_run_runner.saved_paths == {}
    assert never_run_runner.nested == set()


def test_every_allowlist_shape_is_free_of_forbidden_words(wc, tmp_path):
    from .test_safety import forbidden

    clone = str(tmp_path / "evidence")
    shapes = [["git", *t] for t in WORKTREE_READS + WORKTREE_WITH_INPUT + NESTED_READS]
    shapes += [
        ["git", "bundle", "create", "/t/b.bundle", "HEAD", "--not", "--remotes"],
        ["git", "bundle", "verify", "/t/b.bundle"],
        ["git", "restore", "--staged", "--worktree", "--", "a"],
        ["git", "worktree", "list"],
        ["git", "worktree", "list", "--porcelain"],
        ["git", "worktree", "remove", "/some/path"],
        ["git", "branch", "-d", "topic"],
        ["git", "branch", "--list", "topic"],
        ["git", "branch", "--show-current"],
        ["git", "remote", "get-url", "origin"],
        ["git", "config", "--get", "remote.origin.url"],
        ["git", "clone", "u", clone],
        ["git", "fetch", "--quiet", "origin"],
        ["git", "add", "--", "a"],
        ["git", "commit", "--quiet", "-m", "x"],
        ["git", "rebase", "origin/main"],
        ["git", "rebase", "--abort"],
        ["git", "-c", HELPER, "push", "origin", "main"],
        ["xargs", "-0", "git", "clean", "-f", "-x", "--"],
        ["tar", "-tzf", "/x/a.tar.gz"],
        ["orca", "worktree", "rm", "--worktree", "id:1"],
        ["orca", "terminal", "close", "--worktree", "id:1", "--all"],
        ["gh", "pr", "view", "1", "--repo", REPO],
    ]
    for verb, (flags, prefixes, *_rest) in wc._GIT_READ_SHAPES.items():
        shapes.append(["git", verb, *sorted(flags), *(p + "x" for p in prefixes)])
    assert len(shapes) > 40
    for argv in shapes:
        rec = wc.CommandRecord(argv, clone)
        assert forbidden(rec, clone) == [], argv
        assert argv[0] != "rm" and argv[1:2] != ["-C"], argv
        if argv[0] != "xargs":  # the one exact clean shape carries -f by design
            assert not {"--force", "-f", "-D", "-C"} & set(argv), argv
    for argv in (["git", "branch", "-D", "x"], ["rm", "x"]):
        assert forbidden(wc.CommandRecord(argv, clone), clone)  # the walker can fail


# --- the bytes-returning run ---------------------------------------------------------


@pytest.fixture
def edited(wc, runner_cls, throwaway_repo):
    path = throwaway_repo.add_worktree("w")
    (path / "latin.txt").write_bytes(b"caf\xe8\n")
    git_in(path, "add", "latin.txt")
    git_in(path, "commit", "-q", "-m", "latin")
    (path / "latin.txt").write_bytes(b"caf\xe9 \xff\xfe\n")
    runner = runner_cls()
    runner.register_worktree(str(path))
    return runner, path


PATCH_ARGV = ["git", "diff", *PATCH_FLAGS, "HEAD"]


def test_a_binary_run_returns_the_raw_bytes_and_the_patch_round_trips(wc, edited):
    runner, path = edited
    res = runner.run(PATCH_ARGV, cwd=str(path), binary=True)
    raw = subprocess.run(PATCH_ARGV, cwd=path, capture_output=True, check=True).stdout
    assert res.returncode == 0 and res.stdout_bytes == raw
    assert b"\xe9 \xff\xfe" in raw  # not valid UTF-8, never decoded
    assert res.stdout == ""
    check = runner.run(
        ["git", "apply", "--check", "--reverse"],
        cwd=str(path),
        stdin=raw,
        binary=True,
    )
    assert check.returncode == 0, check.stderr
    # a patch that does not match the live edits is reported by the exit code
    bad = runner.run(
        ["git", "apply", "--check", "--reverse"],
        cwd=str(path),
        stdin=raw.replace(b"\xe9", b"Z"),
        binary=True,
    )
    assert bad.returncode != 0


def test_a_binary_run_refuses_output_over_the_cap(wc, edited, monkeypatch):
    runner, path = edited
    size = len(runner.run(PATCH_ARGV, cwd=str(path), binary=True).stdout_bytes)
    runner.run(
        PATCH_ARGV, cwd=str(path), binary=True, max_bytes=size
    )  # exactly at the cap
    with pytest.raises(wc.OutputTooLarge):
        runner.run(PATCH_ARGV, cwd=str(path), binary=True, max_bytes=size - 1)
    monkeypatch.setattr(wc, "SAVE_MAX_BYTES", size - 1)
    with pytest.raises(wc.RefusedCommand):
        runner.run(PATCH_ARGV, cwd=str(path), binary=True)
    assert runner._read_cap is None  # the cap never leaks into a later text run


def test_a_binary_run_with_a_canned_answer_is_checked_the_same_way(
    wc, runner_cls, tmp_path
):
    runner = runner_cls(replies={"git": lambda argv, cwd: wc.Result(0, "x" * 20)})
    runner.register_worktree(str(tmp_path))
    argv = ["git", "rev-list", "--objects", "HEAD", "--not", "--remotes"]
    assert runner.run(argv, cwd=str(tmp_path), binary=True).stdout_bytes == b"x" * 20
    with pytest.raises(wc.OutputTooLarge):
        runner.run(argv, cwd=str(tmp_path), binary=True, max_bytes=19)


def test_a_binary_run_reads_in_blocks_and_stops_at_the_cap(
    wc, runner_cls, tmp_path, monkeypatch
):
    reads, state = [], {}

    class Endless:
        def read(self, n):
            reads.append(n)
            return b"x" * n

        def close(self):
            pass

    class Empty(Endless):
        def read(self, n):
            return b""

    class Sink:
        def write(self, data):
            pass

        def close(self):
            pass

    class FakeChild:
        def __init__(self, argv, **kw):
            self.stdout, self.stderr, self.stdin = Endless(), Empty(), Sink()
            state["child"] = self
            self.killed = False

        def kill(self):
            self.killed = True

        def wait(self):
            return -9

    monkeypatch.setattr(wc.subprocess, "Popen", FakeChild)
    monkeypatch.setattr(wc, "SAVE_MAX_BYTES", 200000)
    runner = runner_cls()
    runner.register_worktree(str(tmp_path))
    with pytest.raises(wc.OutputTooLarge):
        runner.run(
            ["git", "rev-list", "--objects", "HEAD", "--not", "--remotes"],
            cwd=str(tmp_path),
            binary=True,
        )
    # the endless output was never captured whole: blocks only, one byte past the cap
    assert max(reads) <= 65536 and sum(reads) == 200001
    assert state["child"].killed


# --- recording ---------------------------------------------------------------


def test_every_allowed_command_is_recorded_with_its_working_folder(
    runner_cls, tmp_path
):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    runner = runner_cls()
    res = runner.run(["git", "rev-parse", "--git-dir"], cwd=str(tmp_path))
    assert res.returncode == 0
    assert [c.argv for c in runner.commands] == [["git", "rev-parse", "--git-dir"]]
    assert runner.commands[0].cwd == str(tmp_path)


# --- the file itself ------------------------------------------------------------


def test_only_standard_library_imports():
    tree = ast.parse(_source())
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            names.add((node.module or "").split(".")[0])
    assert names, "no imports found"
    assert names <= set(sys.stdlib_module_names), sorted(
        names - set(sys.stdlib_module_names)
    )


def test_no_call_that_deletes_a_file_and_no_rm_command():
    tree = ast.parse(_source())
    banned_attrs = {"remove", "unlink", "rmtree", "rmdir", "removedirs"}
    # The one exception: the private temporary bundle file of one save and its folder, removed
    # with os.unlink and os.rmdir inside _remove_scratch, which read_unshared_work calls in a
    # finally block.
    owners = [
        f
        for f in ast.walk(tree)
        if isinstance(f, ast.FunctionDef) and f.name == "_remove_scratch"
    ]
    assert len(owners) == 1
    exempt = {id(n) for n in ast.walk(owners[0])}

    def is_os_call(node, names):
        return (
            isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "os"
            and node.func.attr in names
        )

    inside = [
        n
        for n in ast.walk(owners[0])
        if isinstance(n, ast.Call) and is_os_call(n, banned_attrs)
    ]
    assert {n.func.attr for n in inside} == {"unlink", "rmdir"}
    reader = [
        f
        for f in ast.walk(tree)
        if isinstance(f, ast.FunctionDef) and f.name == "read_unshared_work"
    ]
    assert len(reader) == 1
    cleanup = [
        c
        for t in ast.walk(reader[0])
        if isinstance(t, ast.Try)
        for stmt in t.finalbody
        for c in ast.walk(stmt)
        if isinstance(c, ast.Call)
        and isinstance(c.func, ast.Name)
        and c.func.id == "_remove_scratch"
    ]
    assert cleanup, (
        "_remove_scratch must be called in a finally block of read_unshared_work"
    )
    # issue 1442: a worktree's own modules/.dev git folder (no git command makes unforced
    # removal work, t1 C08), and its parent "modules" folder once empty. Nothing else.
    dropper = [
        f
        for f in ast.walk(tree)
        if isinstance(f, ast.FunctionDef) and f.name == "_drop_dev_checkout"
    ]
    assert len(dropper) == 1
    dropped = [
        n
        for n in ast.walk(dropper[0])
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Attribute)
        and n.func.attr in banned_attrs
    ]
    assert [
        (n.func.value.id, n.func.attr, ast.unparse(n.args[0])) for n in dropped
    ] == [
        ("shutil", "rmtree", "dev.module"),
        ("os", "rmdir", "modules"),
    ]
    exempt = {*exempt, *(id(n) for n in dropped)}
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and id(node) not in exempt
        ):
            assert node.func.attr not in banned_attrs, ast.dump(node.func)
        # no argument list that starts with the string "rm"
        if isinstance(node, ast.List) and node.elts:
            first = node.elts[0]
            if isinstance(first, ast.Constant) and first.value == "rm":
                raise AssertionError("an argument list starts with rm")


def test_subprocess_is_started_only_inside_execute():
    tree = ast.parse(_source())
    owners = []
    for fn in ast.walk(tree):
        if isinstance(fn, ast.FunctionDef):
            for node in ast.walk(fn):
                if (
                    isinstance(node, ast.Attribute)
                    and isinstance(node.value, ast.Name)
                    and node.value.id == "subprocess"
                    and node.attr
                    in {"run", "Popen", "call", "check_call", "check_output"}
                ):
                    owners.append(fn.name)
    assert owners and set(owners) == {"_execute"}


def test_apache_notice_block_and_provenance_pointer_are_at_the_top():
    head = "\n".join(_source().splitlines()[:8])
    assert "Jay Wedgeworth" in head
    assert "Apache License, Version 2.0" in head
    assert "scripts/worktree_cleanup_PROVENANCE.md" in head


def test_the_file_never_names_a_credential_file():
    text = _source()
    assert "hosts.yml" not in text
    assert "~/.env" not in text
    assert "'.env'" not in text and '".env"' not in text


def test_no_dash_characters_in_the_script_and_its_tests():
    # Built from code points so these files hold no such character themselves.
    for path in (
        SCRIPT,
        *SCRIPT.parents[1].joinpath("tests", "worktree_cleanup").glob("*.py"),
    ):
        text = path.read_text(encoding="utf-8")
        assert chr(0x2013) not in text and chr(0x2014) not in text, path


# --- the credential goes only where the plan allows it ------------------------------------


def _env(runner, argv, monkeypatch):
    monkeypatch.setenv("GH_TOKEN", "placeholder-not-a-secret")
    monkeypatch.setenv("GITHUB_TOKEN", "placeholder-not-a-secret")
    return runner._env_for(argv)


@pytest.mark.parametrize(
    "argv",
    [
        ["git", "status", "--porcelain"],
        ["git", "worktree", "remove", "/x"],
        ["git", "branch", "-d", "topic"],
        ["git", "fetch", "origin"],
        ["git", "clone", "u", "/e"],
        ["git", "commit", "-m", "x"],
        ["git", "-C", "/e", "fetch", "origin"],
        ["orca", "worktree", "ps", "--json"],
        ["orca", "terminal", "close", "--worktree", "id:1", "--all"],
        ["tar", "-tzf", "/x/a.tar.gz"],
        ["xargs", "-0", "git", "clean", "-f", "-x", "--"],
    ],
    ids=lambda a: " ".join(a),
)
def test_token_is_not_given_to_other_children(runner_cls, monkeypatch, argv):
    env = _env(runner_cls(), argv, monkeypatch)
    assert "GH_TOKEN" not in env and "GITHUB_TOKEN" not in env


@pytest.mark.parametrize(
    "argv",
    [
        ["gh", "pr", "list", "--repo", REPO],
        ["bash", LANDED, "5"],
        [LANDED, "5"],
        ["git", "push", "origin", "main"],
        ["git", "-c", HELPER, "push", "origin", "main"],
        ["git", "-C", "/e", "push", "origin", "main"],
    ],
    ids=lambda a: " ".join(a),
)
def test_token_is_given_to_gh_the_landed_check_and_git_push(
    runner_cls, monkeypatch, argv
):
    env = _env(runner_cls(), argv, monkeypatch)
    assert env.get("GH_TOKEN") == "placeholder-not-a-secret"
    assert env.get("GITHUB_TOKEN") == "placeholder-not-a-secret"


def test_literal_pathspecs_only_for_the_clean_command(runner_cls, monkeypatch):
    r = runner_cls()
    assert (
        _env(r, ["xargs", "-0", "git", "clean", "-f", "-x", "--"], monkeypatch)[
            "GIT_LITERAL_PATHSPECS"
        ]
        == "1"
    )
    assert "GIT_LITERAL_PATHSPECS" not in _env(r, ["git", "status"], monkeypatch)


def test_literal_pathspecs_for_restore_and_clean_and_no_other_new_command(
    runner_cls, monkeypatch
):
    r = runner_cls()
    for argv in (
        ["git", "restore", "--staged", "--worktree", "--", "a"],
        ["git", "clean", "-f", "-x", "--", "a"],
    ):
        assert _env(r, argv, monkeypatch)["GIT_LITERAL_PATHSPECS"] == "1"
    for tail in WORKTREE_READS + WORKTREE_WITH_INPUT + NESTED_READS:
        env = _env(r, ["git", *tail], monkeypatch)
        assert "GIT_LITERAL_PATHSPECS" not in env
        assert "GH_TOKEN" not in env and "GITHUB_TOKEN" not in env


def test_external_diff_hook_is_removed_from_every_child(runner_cls, monkeypatch):
    monkeypatch.setenv("GIT_EXTERNAL_DIFF", "x")
    env = runner_cls()._env_for(["git", "diff", "--quiet"])
    assert "GIT_EXTERNAL_DIFF" not in env
