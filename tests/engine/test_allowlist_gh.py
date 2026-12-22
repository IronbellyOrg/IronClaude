"""The read-only ``gh`` family of the engine allowlist (issue 1347, Task 10).

The allowlist had only ``orca`` and ``git`` families. ``gh`` gets one template, ``gh pr list`` for one
repository, and ``check_gh`` rejects every other ``gh`` argv. The limit is written once, as
``PR_LIST_LIMIT``.
"""

from __future__ import annotations

import ast
import dataclasses
from pathlib import Path

import pytest

from superclaude.cli.asks import module as ask_module
from superclaude.cli.coord_watch import module as watch_module
from superclaude.cli.engine import allowlist
from superclaude.cli.engine.allowlist import (
    GH_PR_LIST,
    PR_LIST_LIMIT,
    ArgvRejected,
    check,
    check_gh,
)
from superclaude.cli.engine.contract import Allowlist
from superclaude.cli.sweep import module as sweep_module

REPO = "ironbellyorg/ironclaude"
GOOD = (
    *("gh", "pr", "list", "--repo", REPO, "--state", "open"),
    *("--json", "number,title,headRefName,isDraft", "--limit", "300"),
)


def test_the_one_template_passes():
    check_gh(GOOD)
    check_gh(list(GOOD))  # any iterable
    check_gh(("gh", *GOOD[1:4], "Owner-1/name_x.y", *GOOD[5:]))  # a plain owner/name


def test_the_limit_is_written_once_as_a_named_constant():
    assert PR_LIST_LIMIT == 300
    assert GH_PR_LIST.templates[0][-1] == str(PR_LIST_LIMIT)
    source = Path(allowlist.__file__).read_text(encoding="utf-8")
    assert source.count("300") == 1  # the constant's own line; nothing else spells it


def _swap(argv, old, new):
    out = list(argv)
    out[out.index(old)] = new
    return tuple(out)


REJECTED = {
    "pr merge": ("gh", "pr", "merge", "12", "--repo", REPO),
    "pr comment": ("gh", "pr", "comment", "12", "--repo", REPO, "--body", "x"),
    "api": ("gh", "api", f"repos/{REPO}/pulls"),
    "api write": ("gh", "api", "-X", "DELETE", f"repos/{REPO}/pulls/1"),
    "extra flag": (*GOOD, "--web"),
    "extra word": (*GOOD, "--jq", "."),
    "second limit": (*GOOD, "--limit", "300"),
    "a different limit": _swap(GOOD, "300", "301"),
    "limit 100": _swap(GOOD, "300", "100"),
    "no limit": GOOD[:-2],
    "state all": _swap(GOOD, "open", "all"),
    "different json fields": _swap(
        GOOD, "number,title,headRefName,isDraft", "number,body"
    ),
    "reordered": (*GOOD[:3], *GOOD[5:7], *GOOD[3:5], *GOOD[7:]),
    "gh alone": ("gh",),
    "empty": (),
    "pr ls alias": _swap(GOOD, "list", "ls"),
    "short repo flag": _swap(GOOD, "--repo", "-R"),
    "not gh": _swap(GOOD, "gh", "git"),
    "repo is a url": _swap(GOOD, REPO, "https://github.com/ironbellyorg/ironclaude"),
    "repo with a host": _swap(GOOD, REPO, "github.com/ironbellyorg/ironclaude"),
    "repo with three parts": _swap(GOOD, REPO, "a/b/c"),
    "repo with no owner": _swap(GOOD, REPO, "ironclaude"),
    "repo empty": _swap(GOOD, REPO, ""),
    "repo starts with a dash": _swap(GOOD, REPO, "-x/y"),
    "repo name starts with a slash": _swap(GOOD, REPO, "/a/b"),
    "repo with a space": _swap(GOOD, REPO, "a/b c"),
    "repo with a newline": _swap(GOOD, REPO, "a/b\n"),
    "repo with a flag": _swap(GOOD, REPO, "a/b --web"),
    "a word that is not text": (*GOOD[:4], 7, *GOOD[5:]),
}


@pytest.mark.parametrize("argv", REJECTED.values(), ids=list(REJECTED))
def test_every_other_gh_argv_is_rejected(argv):
    with pytest.raises(ArgvRejected):
        check_gh(argv)


def test_a_rejection_is_an_oserror_and_the_policy_is_the_one_check_uses():
    assert issubclass(ArgvRejected, OSError)
    check(GH_PR_LIST, GOOD)
    with pytest.raises(ArgvRejected):
        check(GH_PR_LIST, REJECTED["pr merge"])
    [template] = GH_PR_LIST.templates
    assert template[:4] == GOOD[:4] and template[5:] == GOOD[5:]
    # the repository is the one placeholder
    assert template[4] in GH_PR_LIST.placeholders
    assert len(GH_PR_LIST.placeholders) == 1


def test_the_allowlist_has_an_empty_gh_family_by_default():
    empty = Allowlist()
    assert empty.gh == () and empty.check_gh is None
    assert {f.name for f in dataclasses.fields(Allowlist)} >= {"gh", "check_gh"}
    for spec in (watch_module.SPEC, ask_module.SPEC):
        assert spec.allowlist.gh == () and spec.allowlist.check_gh is None, spec.name
    # the sweep names the family since Task 11 (the open pull request source reads with it)
    sweep = sweep_module.SPEC.allowlist
    assert sweep.gh == GH_PR_LIST.templates and sweep.check_gh is check_gh


def test_the_family_can_be_named_on_a_module_allowlist():
    named = Allowlist(gh=GH_PR_LIST.templates, check_gh=check_gh)
    assert named.gh == GH_PR_LIST.templates
    named.check_gh(GOOD)


def test_the_gh_template_is_a_read_only_one():
    # no word of the one template is a write verb or a way to reach another endpoint
    words = set(GH_PR_LIST.templates[0])
    assert words.isdisjoint({"merge", "comment", "api", "close", "edit", "review"})


def test_the_helpers_of_the_call_site_check_can_read_the_template_form():
    # Task 11 writes ``gh_pr_list_argv(repo)`` as one list literal; the static check resolves it with
    # the constant of this module and compares it with the template, ``repo`` standing in as a placeholder.
    from tests.engine.callsites import _returned_list, shape_ok, tokens

    source = (
        "def gh_pr_list_argv(repo):\n"
        '    return ["gh", "pr", "list", "--repo", repo, "--state", "open",\n'
        '            "--json", "number,title,headRefName,isDraft", "--limit", str(PR_LIST_LIMIT)]\n'
    )
    tree = ast.parse(source)
    found = _returned_list(tree, "gh_pr_list_argv")
    assert found is not None
    argv = tokens(found, {"PR_LIST_LIMIT": PR_LIST_LIMIT})
    assert argv[4] is None and argv[-1] == "300"
    assert shape_ok(GH_PR_LIST, argv)
    assert not shape_ok(GH_PR_LIST, (*argv[:-1], "301"))
    assert not shape_ok(GH_PR_LIST, ("gh", "pr", "merge", *argv[3:]))
