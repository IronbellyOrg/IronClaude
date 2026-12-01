e50e6f7af6be4f6da86fabed6b5b121e48a0d7c4
Review one task for spec compliance.

Task brief: ## Task 2: Test the facts script

Depends on: Task 1

Create `tests/complexity_facts/__init__.py` (empty, as `tests/merged_pr_log/__init__.py`) and `tests/complexity_facts/test_complexity_facts.py`, loading the script with `importlib.util.spec_from_file_location` as `tests/merged_pr_log/test_merged_pr_log.py` does. Hand-written dicts in the shape of `gh ... --json` output cover: `area_of` for a skill file (`skills/<name>`), a cli subfolder file (`cli/<name>`), a top-level cli file (`cli`), a flat-folder file under agents, commands and core (the folder name), a hooks file, a doc, a script, a `.github` file, a test file (expected value `tests`), a `.dev` file, a `plugins` file and a root file (expected value `meta`); `areas_of` ignoring `tests` and `meta` and de-duplicating, and an empty list; `paths_named` on a body that names two paths and one non-path; `facts_from` with and without a pull request, with `areas_named`, with referenced issue numbers de-duplicated and the issue's own number excluded.

Acceptance criteria:
T2.AC1: `uv run pytest tests/complexity_facts -v` passes with at least one test for each pure function, the exact expected values above, and one failing-input case (empty file list).
T2.AC2: No test calls `gh` or the network.
Global constraints: - Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call and no paid model run.
- GitHub is read-only: `gh issue view`, `gh issue list`, `gh pr view` and `gh api` GET calls on IronbellyOrg/IronClaude are allowed on any issue whatever its state (the sibling issues 721, 898, 899, 930, 921, the evidence issues 923, 520, 549, 611, 346, and the labelled items). No comment, label, edit, close or any other write. Open issues are read, never scored or relabelled; the labelled set uses closed issues only.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged, and so is `.dev/issues/923/` (M-01). Review folders under `.dev/reflect/` stay on disk, are not staged and are not part of the change set.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/__init__.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.
- The area rule is one rule, defined in Task 1 and stated in Task 5: product areas only. `src/superclaude/skills/<name>/...` is `skills/<name>`; `src/superclaude/cli/<name>/...` is `cli/<name>`; every other file under `src/superclaude/` (flat folders agents, commands, core, hooks, and the top-level files of skills and cli) is `<first folder under src/superclaude>`; `docs/...` is `docs`; `scripts/...` is `scripts`; any other first segment (for example `.github`) is its own area; paths under `tests/` are reported as `tests`, paths under `.dev/` and `plugins/` and files at the repository root as `meta`, and `tests` and `meta` never count as an area.
Start sha: e50e6f7af6be4f6da86fabed6b5b121e48a0d7c4
Diff against the start snapshot: diff --git a/tests/complexity_facts/__init__.py b/tests/complexity_facts/__init__.py
new file mode 100644
index 000000000..56ce141c9
--- /dev/null
+++ b/tests/complexity_facts/__init__.py
@@ -0,0 +1 @@
+"""Tests for scripts/complexity_facts.py."""
diff --git a/tests/complexity_facts/test_complexity_facts.py b/tests/complexity_facts/test_complexity_facts.py
new file mode 100644
index 000000000..2d8e1d2f2
--- /dev/null
+++ b/tests/complexity_facts/test_complexity_facts.py
@@ -0,0 +1,268 @@
+"""Tests for scripts/complexity_facts.py.
+
+The dicts below are hand-written in the shape of `gh issue view --json ...` and
+`gh pr view --json ...` output, trimmed to the fields the script reads. No test calls
+`gh` or the network: the fetch functions are replaced where `main` is exercised.
+"""
+
+import importlib.util
+import json
+import sys
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+SCRIPT = ROOT / "scripts" / "complexity_facts.py"
+
+_spec = importlib.util.spec_from_file_location("complexity_facts", SCRIPT)
+cf = importlib.util.module_from_spec(_spec)
+sys.modules["complexity_facts"] = cf
+_spec.loader.exec_module(cf)
+
+REPO = "IronbellyOrg/IronClaude"
+
+
+@pytest.mark.parametrize(
+    ("path", "area"),
+    [
+        (
+            "src/superclaude/skills/sc-issue-protocol/SKILL.md",
+            "skills/sc-issue-protocol",
+        ),
+        ("src/superclaude/cli/review/panel.py", "cli/review"),
+        ("src/superclaude/cli/main.py", "cli"),
+        ("src/superclaude/agents/rf-qa.md", "agents"),
+        ("src/superclaude/commands/implement.md", "commands"),
+        ("src/superclaude/core/CLAUDE.md", "core"),
+        ("src/superclaude/hooks/hooks.json", "hooks"),
+        ("src/superclaude/hooks/scripts/x.sh", "hooks"),
+        ("src/superclaude/__init__.py", "superclaude"),
+        ("docs/reference/README.md", "docs"),
+        ("./docs/reference/README.md", "docs"),
+        ("scripts/merged_pr_log.py", "scripts"),
+        (".github/workflows/ci.yml", ".github"),
+        ("tests/cli/test_x.py", "tests"),
+        (".dev/issues/923/plan-source.md", "meta"),
+        ("plugins/superclaude/skills/x/SKILL.md", "meta"),
+        ("CLAUDE.md", "meta"),
+    ],
+)
+def test_area_of_table(path, area):
+    assert cf.area_of(path) == area
+
+
+def test_area_of_rejects_an_empty_path():
+    with pytest.raises(ValueError):
+        cf.area_of("  ")
+
+
+def test_areas_of_ignores_tests_and_meta_and_deduplicates():
+    paths = [
+        "src/superclaude/cli/review/panel.py",
+        "src/superclaude/cli/review/merge_cmd.py",
+        "tests/review/test_x.py",
+        ".dev/tasks/x.md",
+        "CLAUDE.md",
+        "docs/a.md",
+    ]
+    assert cf.areas_of(paths) == ["cli/review", "docs"]
+
+
+def test_areas_of_an_empty_list_is_empty():
+    assert cf.areas_of([]) == []
+
+
+def test_paths_named_finds_two_paths_and_skips_the_rest():
+    text = "Edit src/superclaude/cli/main.py and docs/reference/README.md, not the foo/bar idea."
+    assert cf.paths_named(text) == [
+        "src/superclaude/cli/main.py",
+        "docs/reference/README.md",
+    ]
+
+
+def test_paths_named_strips_formatting_and_keeps_a_leading_dot():
+    text = "see `src/superclaude/cli/main.py:37`, (docs/a.md). and .github/workflows/ci.yml"
+    assert cf.paths_named(text) == [
+        "src/superclaude/cli/main.py",
+        "docs/a.md",
+        ".github/workflows/ci.yml",
+    ]
+    assert cf.areas_of(cf.paths_named(text)) == [".github", "cli", "docs"]
+
+
+def test_paths_named_deduplicates_and_handles_no_text():
+    assert cf.paths_named("docs/a.md docs/a.md") == ["docs/a.md"]
+    assert cf.paths_named("") == []
+
+
+def test_referenced_issues_dedups_and_excludes_the_own_number():
+    body = "Blocked by #12 and #12, see https://github.com/o/r/issues/13 and /pull/14. abc#99 is not one. This is #5."
+    assert cf.referenced_issues(body, own=5) == [12, 13, 14]
+
+
+def test_closing_pr_numbers_keeps_the_same_repository_only():
+    issue = {
+        "closedByPullRequestsReferences": [
+            {"number": 7, "url": f"https://github.com/{REPO}/pull/7"},
+            {"number": 8, "url": "https://github.com/other/repo/pull/8"},
+            {"number": 7, "url": f"https://github.com/{REPO}/pull/7"},
+        ]
+    }
+    assert cf.closing_pr_numbers(issue, REPO) == [7]
+    assert cf.closing_pr_numbers({}, REPO) == []
+
+
+def _issue(**extra):
+    base = {
+        "number": 42,
+        "title": "[BUG] something",
+        "state": "CLOSED",
+        "stateReason": "COMPLETED",
+        "issueType": {"name": "Bug"},
+        "labels": [{"name": "bug"}, {"name": "enhancement"}],
+        "body": "Touches `src/superclaude/skills/sc-x/SKILL.md` and docs/a.md. Related #42 and #9.",
+        "comments": [{"body": "a"}, {"body": "b"}],
+        "closedByPullRequestsReferences": [
+            {"number": 50, "url": f"https://github.com/{REPO}/pull/50"}
+        ],
+    }
+    base.update(extra)
+    return base
+
+
+def _pr(number=50, head="clay/fix", changed=3, files=None, **extra):
+    base = {
+        "number": number,
+        "headRefName": head,
+        "changedFiles": changed,
+        "additions": 40,
+        "deletions": 10,
+        "commits": [{"oid": "a"}, {"oid": "b"}],
+        "reviews": [{"state": "APPROVED"}],
+        "files": files
+        if files is not None
+        else [
+            {
+                "path": "src/superclaude/cli/review/panel.py",
+                "additions": 20,
+                "deletions": 5,
+            },
+            {"path": ".dev/tasks/x.md", "additions": 15, "deletions": 5},
+            {"path": "tests/review/test_x.py", "additions": 5, "deletions": 0},
+        ],
+    }
+    base.update(extra)
+    return base
+
+
+def test_facts_from_without_a_pull_request():
+    facts = cf.facts_from(_issue(closedByPullRequestsReferences=[]))
+    assert facts["pr"] is None
+    assert facts["pr_skipped"] == []
+    assert facts["number"] == 42
+    assert facts["issue_type"] == "Bug"
+    assert facts["state_reason"] == "COMPLETED"
+    assert facts["labels"] == ["bug", "enhancement"]
+    assert facts["comments"] == 2
+    assert facts["body_chars"] == len(facts["body"])
+    assert facts["referenced_issues"] == [9]  # its own number 42 is excluded
+    assert facts["areas_named"] == ["docs", "skills/sc-x"]
+    assert facts["closing_prs"] == []
+
+
+def test_facts_from_with_one_pull_request_counts_only_counting_areas():
+    facts = cf.facts_from(_issue(), _pr())
+    pr = facts["pr"]
+    assert pr["numbers"] == [50]
+    assert pr["areas"] == ["cli/review"]
+    assert (pr["additions"], pr["deletions"]) == (40, 10)
+    assert (pr["counted_additions"], pr["counted_deletions"]) == (20, 5)
+    assert pr["commits"] == 2
+    assert pr["reviews"] == 1
+    assert pr["files_truncated"] is False
+    assert facts["closing_prs"] == [50]
+
+
+def test_facts_from_marks_a_truncated_file_list():
+    facts = cf.facts_from(_issue(), _pr(changed=150))
+    assert facts["pr"]["changed_files"] == 150
+    assert facts["pr"]["files_listed"] == 3
+    assert facts["pr"]["files_truncated"] is True
+
+
+def test_facts_from_combines_a_list_of_pull_requests():
+    second = _pr(
+        number=51,
+        changed=1,
+        files=[{"path": "docs/a.md", "additions": 7, "deletions": 1}],
+        additions=7,
+        deletions=1,
+    )
+    facts = cf.facts_from(_issue(), [_pr(), second])
+    pr = facts["pr"]
+    assert pr["numbers"] == [50, 51]
+    assert pr["areas"] == ["cli/review", "docs"]
+    assert (pr["additions"], pr["deletions"]) == (47, 11)
+    assert pr["counted_additions"] == 27
+    assert pr["commits"] == 4
+
+
+def test_facts_from_does_not_use_a_release_pull_request():
+    facts = cf.facts_from(_issue(), [_pr(number=640, head="integration")])
+    assert facts["pr"] is None
+    assert facts["pr_skipped"] == [
+        {"number": 640, "head": "integration", "reason": "release pull request"}
+    ]
+
+
+def test_gh_wrapper_refuses_anything_but_issue_view_and_pr_view(monkeypatch):
+    def boom(*a, **k):
+        raise AssertionError("gh must not run")
+
+    monkeypatch.setattr(cf.subprocess, "run", boom)
+    for args in (["issue", "create"], ["pr", "merge", "1"], ["api", "x"]):
+        with pytest.raises(ValueError):
+            cf._gh(args)
+
+
+def test_script_has_no_gh_write_call():
+    text = SCRIPT.read_text(encoding="utf-8")
+    for bad in ('"create"', '"edit"', '"comment"', '"close"', '"merge"', '"delete"'):
+        assert bad not in text
+
+
+def test_help_exits_zero_and_lists_the_number_pr_form(capsys):
+    with pytest.raises(SystemExit) as exc:
+        cf.main(["--help"])
+    assert exc.value.code == 0
+    assert "NUMBER[:PR" in capsys.readouterr().out
+
+
+def test_main_rejects_a_bad_item(capsys):
+    with pytest.raises(SystemExit) as exc:
+        cf.main(["abc"])
+    assert exc.value.code == 2
+
+
+def test_main_prints_a_json_list_and_fetches_named_pull_requests(monkeypatch, capsys):
+    calls = []
+    monkeypatch.setattr(cf, "fetch_issue", lambda repo, n: _issue(number=n))
+    monkeypatch.setattr(
+        cf, "fetch_pr", lambda repo, n: calls.append(n) or _pr(number=n)
+    )
+    assert cf.main(["42:50,51", "43"]) == 0
+    out = json.loads(capsys.readouterr().out)
+    assert [item["number"] for item in out] == [42, 43]
+    assert out[0]["pr"]["numbers"] == [50, 51]
+    assert calls == [50, 51, 50]  # item 43 has no :PR, so its closing PR 50 is fetched
+
+
+def test_main_records_a_failed_item_and_returns_one(monkeypatch, capsys):
+    def fail(repo, n):
+        raise RuntimeError("gh issue view 7: not found")
+
+    monkeypatch.setattr(cf, "fetch_issue", fail)
+    assert cf.main(["7"]) == 1
+    out = json.loads(capsys.readouterr().out)
+    assert out == [{"number": 7, "error": "gh issue view 7: not found"}]
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
