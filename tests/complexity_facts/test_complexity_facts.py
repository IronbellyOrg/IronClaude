"""Tests for scripts/complexity_facts.py.

The dicts below are hand-written in the shape of `gh issue view --json ...` and
`gh pr view --json ...` output, trimmed to the fields the script reads. No test calls
`gh` or the network: the fetch functions are replaced where `main` is exercised.
"""

import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "complexity_facts.py"

_spec = importlib.util.spec_from_file_location("complexity_facts", SCRIPT)
cf = importlib.util.module_from_spec(_spec)
sys.modules["complexity_facts"] = cf
_spec.loader.exec_module(cf)

REPO = "IronbellyOrg/IronClaude"


@pytest.mark.parametrize(
    ("path", "area"),
    [
        (
            "src/superclaude/skills/sc-issue-protocol/SKILL.md",
            "skills/sc-issue-protocol",
        ),
        ("src/superclaude/cli/review/panel.py", "cli/review"),
        ("src/superclaude/cli/main.py", "cli"),
        ("src/superclaude/agents/rf-qa.md", "agents"),
        ("src/superclaude/commands/implement.md", "commands"),
        ("src/superclaude/core/CLAUDE.md", "core"),
        ("src/superclaude/hooks/hooks.json", "hooks"),
        ("src/superclaude/hooks/scripts/x.sh", "hooks"),
        ("src/superclaude/__init__.py", "superclaude"),
        ("docs/reference/README.md", "docs"),
        ("./docs/reference/README.md", "docs"),
        ("scripts/merged_pr_log.py", "scripts"),
        (".github/workflows/ci.yml", ".github"),
        ("tests/cli/test_x.py", "tests"),
        (".dev/issues/923/plan-source.md", "meta"),
        ("plugins/superclaude/skills/x/SKILL.md", "meta"),
        ("CLAUDE.md", "meta"),
    ],
)
def test_area_of_table(path, area):
    assert cf.area_of(path) == area


def test_area_of_rejects_an_empty_path():
    with pytest.raises(ValueError):
        cf.area_of("  ")


def test_areas_of_ignores_tests_and_meta_and_deduplicates():
    paths = [
        "src/superclaude/cli/review/panel.py",
        "src/superclaude/cli/review/merge_cmd.py",
        "tests/review/test_x.py",
        ".dev/tasks/x.md",
        "CLAUDE.md",
        "docs/a.md",
    ]
    assert cf.areas_of(paths) == ["cli/review", "docs"]


def test_areas_of_an_empty_list_is_empty():
    assert cf.areas_of([]) == []


def test_paths_named_finds_two_paths_and_skips_the_rest():
    text = "Edit src/superclaude/cli/main.py and docs/reference/README.md, not the foo/bar idea."
    assert cf.paths_named(text) == [
        "src/superclaude/cli/main.py",
        "docs/reference/README.md",
    ]


def test_paths_named_strips_formatting_and_keeps_a_leading_dot():
    text = "see `src/superclaude/cli/main.py:37`, (docs/a.md). and .github/workflows/ci.yml"
    assert cf.paths_named(text) == [
        "src/superclaude/cli/main.py",
        "docs/a.md",
        ".github/workflows/ci.yml",
    ]
    assert cf.areas_of(cf.paths_named(text)) == [".github", "cli", "docs"]


def test_paths_named_deduplicates_and_handles_no_text():
    assert cf.paths_named("docs/a.md docs/a.md") == ["docs/a.md"]
    assert cf.paths_named("") == []


def test_referenced_issues_dedups_and_excludes_the_own_number():
    body = "Blocked by #12 and #12, see https://github.com/o/r/issues/13 and /pull/14. abc#99 is not one. This is #5."
    assert cf.referenced_issues(body, own=5) == [12, 13, 14]


def test_closing_pr_numbers_keeps_the_same_repository_only():
    issue = {
        "closedByPullRequestsReferences": [
            {"number": 7, "url": f"https://github.com/{REPO}/pull/7"},
            {"number": 8, "url": "https://github.com/other/repo/pull/8"},
            {"number": 7, "url": f"https://github.com/{REPO}/pull/7"},
        ]
    }
    assert cf.closing_pr_numbers(issue, REPO) == [7]
    assert cf.closing_pr_numbers({}, REPO) == []


def _issue(**extra):
    base = {
        "number": 42,
        "title": "[BUG] something",
        "state": "CLOSED",
        "stateReason": "COMPLETED",
        "issueType": {"name": "Bug"},
        "labels": [{"name": "bug"}, {"name": "enhancement"}],
        "body": "Touches `src/superclaude/skills/sc-x/SKILL.md` and docs/a.md. Related #42 and #9.",
        "comments": [{"body": "a"}, {"body": "b"}],
        "closedByPullRequestsReferences": [
            {"number": 50, "url": f"https://github.com/{REPO}/pull/50"}
        ],
    }
    base.update(extra)
    return base


def _pr(number=50, head="clay/fix", changed=3, files=None, **extra):
    base = {
        "number": number,
        "headRefName": head,
        "changedFiles": changed,
        "additions": 40,
        "deletions": 10,
        "commits": [{"oid": "a"}, {"oid": "b"}],
        "reviews": [{"state": "APPROVED"}],
        "files": files
        if files is not None
        else [
            {
                "path": "src/superclaude/cli/review/panel.py",
                "additions": 20,
                "deletions": 5,
            },
            {"path": ".dev/tasks/x.md", "additions": 15, "deletions": 5},
            {"path": "tests/review/test_x.py", "additions": 5, "deletions": 0},
        ],
    }
    base.update(extra)
    return base


def test_facts_from_without_a_pull_request():
    facts = cf.facts_from(_issue(closedByPullRequestsReferences=[]))
    assert facts["pr"] is None
    assert facts["pr_skipped"] == []
    assert facts["number"] == 42
    assert facts["issue_type"] == "Bug"
    assert facts["state_reason"] == "COMPLETED"
    assert facts["labels"] == ["bug", "enhancement"]
    assert facts["comments"] == 2
    assert facts["body_chars"] == len(facts["body"])
    assert facts["referenced_issues"] == [9]  # its own number 42 is excluded
    assert facts["areas_named"] == ["docs", "skills/sc-x"]
    assert facts["closing_prs"] == []


def test_facts_from_with_one_pull_request_counts_only_counting_areas():
    facts = cf.facts_from(_issue(), _pr())
    pr = facts["pr"]
    assert pr["numbers"] == [50]
    assert pr["areas"] == ["cli/review"]
    assert (pr["additions"], pr["deletions"]) == (40, 10)
    assert (pr["counted_additions"], pr["counted_deletions"]) == (20, 5)
    assert pr["commits"] == 2
    assert pr["reviews"] == 1
    assert pr["files_truncated"] is False
    assert facts["closing_prs"] == [50]


def test_facts_from_marks_a_truncated_file_list():
    facts = cf.facts_from(_issue(), _pr(changed=150))
    assert facts["pr"]["changed_files"] == 150
    assert facts["pr"]["files_listed"] == 3
    assert facts["pr"]["files_truncated"] is True


def _one_file_pr(number, path="scripts/a.py", changed=1):
    return _pr(
        number=number,
        changed=changed,
        files=[{"path": path, "additions": 1, "deletions": 0}],
    )


def test_a_path_shared_by_two_complete_pull_requests_is_not_truncated():
    pr = cf.facts_from(_issue(), [_one_file_pr(10), _one_file_pr(11)])["pr"]
    assert (pr["changed_files"], pr["files_listed"]) == (2, 1)
    assert pr["files_truncated"] is False


def test_one_cut_pull_request_marks_the_block_truncated_even_with_a_shared_path():
    cut = _one_file_pr(11, changed=5)
    assert (
        cf.facts_from(_issue(), [_one_file_pr(10), cut])["pr"]["files_truncated"]
        is True
    )
    other = _one_file_pr(11, path="docs/b.md", changed=5)
    assert (
        cf.facts_from(_issue(), [_one_file_pr(10), other])["pr"]["files_truncated"]
        is True
    )


def test_truncation_is_judged_per_pull_request_not_on_the_sum():
    # PR 10 lists more files than it reports, so 4 distinct paths equal the 4 changed in total and a
    # check on the sum would call this complete; PR 11 alone lists 1 of its 3 files
    three = _pr(
        number=10,
        changed=1,
        files=[{"path": f"docs/{n}.md", "additions": 1, "deletions": 0} for n in "abc"],
    )
    cut = _one_file_pr(11, path="scripts/x.py", changed=3)
    assert cf.facts_from(_issue(), [three, cut])["pr"]["files_truncated"] is True


def test_facts_from_combines_a_list_of_pull_requests():
    second = _pr(
        number=51,
        changed=1,
        files=[{"path": "docs/a.md", "additions": 7, "deletions": 1}],
        additions=7,
        deletions=1,
    )
    facts = cf.facts_from(_issue(), [_pr(), second])
    pr = facts["pr"]
    assert pr["numbers"] == [50, 51]
    assert pr["areas"] == ["cli/review", "docs"]
    assert (pr["additions"], pr["deletions"]) == (47, 11)
    assert pr["counted_additions"] == 27
    assert pr["commits"] == 4


def test_facts_from_does_not_use_a_release_pull_request():
    facts = cf.facts_from(_issue(), [_pr(number=640, head="integration")])
    assert facts["pr"] is None
    assert facts["pr_skipped"] == [
        {"number": 640, "head": "integration", "reason": "release pull request"}
    ]


def test_facts_from_does_not_use_a_staging_pull_request():
    facts = cf.facts_from(_issue(), [_pr(number=641, head="staging")])
    assert facts["pr"] is None
    assert facts["pr_skipped"] == [
        {"number": 641, "head": "staging", "reason": "release pull request"}
    ]


def test_facts_from_does_not_use_a_main_pull_request_of_another_repo():
    # `--repo` can select a repository whose release branch is `main`.
    facts = cf.facts_from(_issue(), [_pr(number=642, head="main")], "acme/other")
    assert facts["pr"] is None
    assert facts["pr_skipped"] == [
        {"number": 642, "head": "main", "reason": "release pull request"}
    ]


def test_gh_wrapper_refuses_anything_but_issue_view_and_pr_view(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("gh must not run")

    monkeypatch.setattr(cf.subprocess, "run", boom)
    for args in (["issue", "create"], ["pr", "merge", "1"], ["api", "x"]):
        with pytest.raises(ValueError):
            cf._gh(args)


def test_gh_wrapper_error_names_the_command_and_the_number(monkeypatch):
    done = cf.subprocess.CompletedProcess([], 1, stdout="", stderr="not found\n")
    monkeypatch.setattr(cf.subprocess, "run", lambda *a, **k: done)
    with pytest.raises(RuntimeError, match="^gh issue view 7: not found$"):
        cf.fetch_issue("o/r", 7)


def test_script_has_no_gh_write_call():
    text = SCRIPT.read_text(encoding="utf-8")
    for bad in ('"create"', '"edit"', '"comment"', '"close"', '"merge"', '"delete"'):
        assert bad not in text


def test_help_exits_zero_and_lists_the_number_pr_form(capsys):
    with pytest.raises(SystemExit) as exc:
        cf.main(["--help"])
    assert exc.value.code == 0
    assert "NUMBER[:PR" in capsys.readouterr().out


def test_main_rejects_a_bad_item(capsys):
    with pytest.raises(SystemExit) as exc:
        cf.main(["abc"])
    assert exc.value.code == 2


def test_main_prints_a_json_list_and_fetches_named_pull_requests(monkeypatch, capsys):
    calls = []
    monkeypatch.setattr(cf, "fetch_issue", lambda repo, n: _issue(number=n))
    monkeypatch.setattr(
        cf, "fetch_pr", lambda repo, n: calls.append(n) or _pr(number=n)
    )
    assert cf.main(["42:50,51", "43"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert [item["number"] for item in out] == [42, 43]
    assert out[0]["pr"]["numbers"] == [50, 51]
    assert calls == [50, 51, 50]  # item 43 has no :PR, so its closing PR 50 is fetched


def test_main_records_a_failed_item_and_returns_one(monkeypatch, capsys):
    def fail(repo, n):
        raise RuntimeError("gh issue view 7: not found")

    monkeypatch.setattr(cf, "fetch_issue", fail)
    assert cf.main(["7"]) == 1
    out = json.loads(capsys.readouterr().out)
    assert out == [{"number": 7, "error": "gh issue view 7: not found"}]


DOC = ROOT / "docs" / "reference" / "complexity-framework.md"


def _scores(*values):
    return dict(zip(cf.FACTORS, values))


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ((0, 0, 0, 0, 0, 0, 0), "Trivial"),
        ((1, 1, 1, 0, 0, 0, 0), "Trivial"),  # sum 3, Consequence 0, Authority 0
        ((1, 0, 0, 0, 0, 1, 1), "Trivial"),  # sum 3, Authority 1 is still allowed
        ((1, 1, 0, 1, 0, 0, 0), "Simple"),  # sum 3 but Consequence 1
        ((1, 0, 0, 0, 0, 2, 0), "Simple"),  # sum 3 but Authority 2
        ((1, 1, 1, 1, 0, 0, 0), "Simple"),  # sum 4
        ((1, 1, 1, 1, 1, 1, 0), "Simple"),  # sum 6, the Simple edge
        ((1, 1, 1, 1, 1, 1, 1), "Medium"),  # sum 7
        ((2, 2, 2, 2, 2, 2, 2), "Medium"),  # sum 14, the Medium edge
        ((3, 2, 2, 2, 2, 2, 2), "Complex"),  # sum 15
        ((3, 3, 3, 3, 3, 3, 3), "Complex"),  # sum 21
    ],
)
def test_band_at_each_threshold_edge(values, expected):
    assert cf.band(_scores(*values)) == expected


def test_band_consequence_three_is_never_simple():
    # sum 3 with Consequence 3: not Trivial (Consequence is not 0), Simple by sum, raised to Medium
    assert cf.band(_scores(0, 0, 0, 3, 0, 0, 0)) == "Medium"
    # sum 6 with Consequence 3: still raised
    assert cf.band(_scores(1, 1, 0, 3, 1, 0, 0)) == "Medium"
    # the override only raises Simple: a Medium or Complex sum keeps its band
    assert cf.band(_scores(2, 2, 2, 3, 2, 2, 2)) == "Complex"
    assert cf.band(_scores(1, 1, 1, 3, 1, 1, 1)) == "Medium"


def test_band_refuses_a_missing_factor_and_a_score_out_of_range():
    with pytest.raises(ValueError, match="Options"):
        cf.band({f: 1 for f in cf.FACTORS if f != "Options"})
    with pytest.raises(ValueError):
        cf.band(_scores(1, 1, 1, 1, 1, 1, 4))


def _labelled_rows():
    """Rows of the Labelled set table of the framework document, split on the pipes."""
    text = DOC.read_text(encoding="utf-8")
    section = text.split("\n## Labelled set\n", 1)[1].split("\n## ", 1)[0]
    rows = []
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0].isdigit():
            rows.append(cells)
    return rows


def test_labelled_set_table_matches_band():
    rows = _labelled_rows()
    assert len(rows) >= 30
    kinds = {}
    for cells in rows:
        # item, kind, outcome, 7 scores, sum, computed band, reference band, split, evidence
        assert len(cells) == 15, cells[0]
        scores = _scores(*(int(c) for c in cells[3:10]))
        assert int(cells[10]) == sum(scores.values()), f"sum of item {cells[0]}"
        assert cf.band(scores) == cells[11], f"computed band of item {cells[0]}"
        assert cells[12] in ("Simple", "Medium", "Complex"), cells[0]
        assert cells[13] in ("fit", "holdout"), cells[0]
        kinds[cells[1]] = kinds.get(cells[1], 0) + 1
    assert set(kinds) == {"bug", "feature", "task", "decision", "question"}
    assert all(count >= 5 for count in kinds.values()), kinds
