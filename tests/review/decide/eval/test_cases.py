"""Case schemas, the public loader, holdback and `build-case` (synthetic fixtures only).

Nothing here uses owner text: every transcript, issue and file is invented. Git
repositories are built with plain `subprocess` calls in this file; the module under
test reaches git only through `_proc.run_readonly`.
"""

from __future__ import annotations

import ast
import builtins
import hashlib
import importlib
import inspect
import io
import json
import os
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.eval import cases
from superclaude.cli.review.decide.eval.cases import CaseError

FIXTURES = Path(__file__).resolve().parent / "fixtures"
V1_DATE = "2026-01-01T00:00:00Z"
V2_DATE = "2026-03-01T00:00:00Z"
RULE_TEXT = "Standing rule: keep every cache simple and small."


def git(repo: Path, *args: str, date: str | None = None) -> str:
    env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null")
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    out = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
        env=env,
    )
    return out.stdout.strip()


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A repository whose `origin/integration` has one commit before and one after the cutoff."""
    path = tmp_path / "checkout"
    path.mkdir()
    git(path, "init", "-q", "-b", "main")
    git(path, "config", "user.email", "t@example.invalid")
    git(path, "config", "user.name", "Tester")
    (path / "cache.py").write_text("TTL_SECONDS = 60\n", encoding="utf-8")
    (path / "CLAUDE.md").write_text(RULE_TEXT + "\n", encoding="utf-8")
    git(path, "add", ".")
    git(path, "commit", "-q", "-m", "v1", date=V1_DATE)
    (path / "cache.py").write_text("TTL_SECONDS = 999\n", encoding="utf-8")
    git(path, "commit", "-q", "-am", "v2", date=V2_DATE)
    git(path, "update-ref", "refs/remotes/origin/integration", "HEAD")
    (path / "cache.py").write_text(
        "TTL_SECONDS = 12345\n", encoding="utf-8"
    )  # working tree only
    return path


def transcript(tmp_path: Path, *, rule_used: bool = True) -> Path:
    text = (FIXTURES / "transcript.jsonl").read_text(encoding="utf-8")
    if not rule_used:
        text = text.replace("CLAUDE.md", "the project notes")
    path = tmp_path / ("session.jsonl" if rule_used else "session-unused.jsonl")
    path.write_text(text, encoding="utf-8")
    return path


def make_spec(tmp_path: Path, repo: Path, **over) -> dict:
    spec = {
        "case_id": "c07",
        "transcript": str(transcript(tmp_path)),
        "ask_line": 3,
        "answer_line": 7,
        "transcript_ranges": [[1, 2], [4, 6]],
        "repo": str(repo),
        "files": ["cache.py"],
        "standing_rules": [{"path": "CLAUDE.md", "from": "repo"}],
        "issues": [
            {
                "kind": "issue",
                "number": 7,
                "text": "Issue seven body.",
                "created_at": "2026-01-10T00:00:00Z",
                "updated_at": "2026-01-12T00:00:00Z",
            },
            {
                "kind": "issue",
                "number": 8,
                "text": "Issue eight edited late.",
                "created_at": "2026-01-10T00:00:00Z",
                "updated_at": "2026-03-05T00:00:00Z",
            },
            {
                "kind": "comment",
                "number": 7,
                "comment_id": 99,
                "text": "Comment edited late.",
                "created_at": "2026-01-11T00:00:00Z",
                "updated_at": "2026-02-02T00:00:00Z",
            },
            {
                "kind": "issue",
                "number": 9,
                "text": "Issue created late.",
                "created_at": "2026-02-02T00:00:00Z",
                "updated_at": "2026-02-02T00:00:00Z",
            },
        ],
        "options": ["Fixed time to live", "Sliding window (Recommended)"],
        "human_option_id": "o1",
        "agent_recommended_option_id": "o2",
        "domain": "tooling",
    }
    spec.update(over)
    return spec


@pytest.fixture
def built(tmp_path: Path, repo: Path):
    root = tmp_path / "private" / "owner30-s1"
    summary = cases.build_case(make_spec(tmp_path, repo), root)
    return root, summary


def public_of(root: Path, case_id: str = "c07") -> dict:
    return cases.load_public(root / "cases" / f"{case_id}.public.json")


def all_text(public: dict) -> str:
    return "\n".join(e["text"] for e in public["excerpts"])


# ------------------------------------------------------- context assembly (FR-A-029, FR-A-038)


def test_owner_turn_between_ask_and_answer_is_dropped(built):
    root, summary = built
    text = all_text(public_of(root))
    assert "purple walrus" not in text
    assert "per-entry timers" in text  # the agent turn in the gap is context
    assert (
        "Please settle how the sample cache should expire." in text
    )  # owner turn before the ask
    assert {
        "what": "transcript line 4",
        "reason": "owner turn between ask and answer",
    } in summary["dropped"]
    assert "purple walrus" not in (root / "cases" / "c07.public.json").read_text(
        encoding="utf-8"
    )


def test_cutoff_is_the_answer_time_and_nothing_later_enters(built):
    root, _ = built
    public = public_of(root)
    assert public["cutoff_at"] == "2026-02-01T12:00:00Z"
    assert all(e["source_at"] <= public["cutoff_at"] for e in public["excerpts"])
    assert "Understood, using the fixed time" not in all_text(
        public
    )  # line 8 is after the answer


def test_file_comes_from_the_pre_cutoff_commit_not_the_working_tree(built, repo):
    root, _ = built
    public = public_of(root)
    files = [e for e in public["excerpts"] if e["origin_ref"].startswith("cache.py@")]
    assert len(files) == 1
    assert files[0]["text"] == "TTL_SECONDS = 60\n"
    assert files[0]["origin_ref"] == f"cache.py@{git(repo, 'rev-list', '-1', 'HEAD~1')}"
    assert files[0]["source_at"] == "2026-01-01T00:00:00Z"
    assert "999" not in all_text(public) and "12345" not in all_text(public)


def test_issue_and_comment_edited_or_created_after_cutoff_are_excluded(built):
    root, summary = built
    refs = [e["origin_ref"] for e in public_of(root)["excerpts"]]
    assert "issue 7" in refs
    assert not any(r in refs for r in ("issue 8", "issue 7 comment 99", "issue 9"))
    assert {d["what"] for d in summary["dropped"]} >= {
        "issue 8",
        "issue 7 comment 99",
        "issue 9",
    }
    assert "edited late" not in all_text(public_of(root))


def test_standing_rule_is_included_only_when_the_transcript_shows_it_used(
    tmp_path, repo
):
    used = tmp_path / "used"
    cases.build_case(make_spec(tmp_path, repo, files=[]), used)
    assert RULE_TEXT in all_text(public_of(used))

    spec = make_spec(
        tmp_path, repo, files=[], transcript=str(transcript(tmp_path, rule_used=False))
    )
    unused = tmp_path / "unused"
    summary = cases.build_case(spec, unused)
    assert RULE_TEXT not in all_text(public_of(unused))
    assert any(d["what"] == "standing rule CLAUDE.md" for d in summary["dropped"])


def test_memory_rule_file_needs_a_date_and_must_not_hold_the_answer(tmp_path, repo):
    rule = tmp_path / "memory-rule.md"
    rule.write_text("Memory rule: caches stay simple.\n", encoding="utf-8")
    spec = make_spec(
        tmp_path, repo, files=[], standing_rules=[{"path": str(rule), "from": "file"}]
    )
    before = datetime(2026, 1, 20, tzinfo=timezone.utc).timestamp()
    os.utime(rule, (before, before))
    # the rule counts as used only if the transcript names it
    transcript_text = (tmp_path / "session.jsonl").read_text(encoding="utf-8")
    (tmp_path / "session.jsonl").write_text(
        transcript_text.replace("CLAUDE.md", str(rule)), encoding="utf-8"
    )
    with pytest.raises(CaseError, match="dated"):
        cases.build_case(spec, tmp_path / "a")
    spec["standing_rules"][0]["dated"] = "2026-01-20T00:00:00Z"
    cases.build_case(spec, tmp_path / "b")
    assert "Memory rule: caches stay simple." in all_text(public_of(tmp_path / "b"))
    rule.write_text(
        "Note: Go with the fixed time to live, it is simpler for the sample cache.\n",
        encoding="utf-8",
    )
    os.utime(rule, (before, before))
    with pytest.raises(CaseError) as err:
        cases.build_case(spec, tmp_path / "c")
    assert err.value.code == "E-LEAK"


def test_snapshot_commit_after_the_cutoff_is_refused(tmp_path, repo):
    later = git(repo, "rev-parse", "HEAD")
    with pytest.raises(CaseError) as err:
        cases.build_case(make_spec(tmp_path, repo, commit=later), tmp_path / "x")
    assert err.value.code == "E-LEAK"


def test_recommendation_is_stripped_and_kept_only_in_the_key(built):
    root, _ = built
    public = public_of(root)
    decision = public["decision"]
    shown = " ".join(
        [
            decision["question"],
            decision["context"],
            *(o["text"] for o in decision["options"]),
        ]
    )
    assert "recommend" not in shown.lower()
    assert "recommend" not in all_text(public).lower()
    assert [o["text"] for o in public["decision"]["options"]] == [
        "Fixed time to live",
        "Sliding window",
    ]
    key = cases.load_key(root / "keys" / "c07.key.json")
    assert (
        key["agent_recommended_option_id"] == "o2" and key["had_recommendation"] is True
    )
    assert key["human_option_id"] == "o1"
    assert key["owner_words"].startswith("Go with the fixed time to live")
    assert public["strata"] == {
        "option_count": 2,
        "binary": True,
        "override": True,
        "domain": "tooling",
        "week": "2026-W05",
    }


def test_recommendation_is_stripped_from_issue_comment_file_and_rule_excerpts(
    tmp_path, repo
):
    tag = "Sliding window (recommended)"
    pick = "I recommend option B for this."
    (repo / "notes.md").write_text(
        f"Notes line.\n{tag}\n{pick}\nLast line.\n", encoding="utf-8"
    )
    (repo / "CLAUDE.md").write_text(
        f"{RULE_TEXT}\n{pick}\nRule tail.\n", encoding="utf-8"
    )
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "v1b", date="2026-01-20T00:00:00Z")
    snapshot = git(repo, "rev-parse", "HEAD")
    comment = {
        "kind": "comment",
        "number": 7,
        "comment_id": 5,
        "text": f"Comment head.\n{tag}\n{pick}",
        "created_at": "2026-01-11T00:00:00Z",
        "updated_at": "2026-01-12T00:00:00Z",
    }
    issue = {
        "kind": "issue",
        "number": 7,
        "text": f"Issue head {tag}\n{pick}\nIssue tail.",
        "created_at": "2026-01-10T00:00:00Z",
        "updated_at": "2026-01-12T00:00:00Z",
    }
    spec = make_spec(
        tmp_path, repo, files=["notes.md"], commit=snapshot, issues=[issue, comment]
    )
    root = tmp_path / "private" / "owner30-s1"
    cases.build_case(spec, root)
    public = public_of(root)  # load_public checks the schema and every sha256
    by_ref = {e["origin_ref"]: e for e in public["excerpts"]}
    expected = {
        f"notes.md@{snapshot}": "Notes line.\nLast line.",
        f"CLAUDE.md@{snapshot}": f"{RULE_TEXT}\nRule tail.",
        "issue 7": "Issue tail.",
        "issue 7 comment 5": "Comment head.",
    }
    for ref, text in expected.items():
        assert by_ref[ref]["text"] == text
        assert by_ref[ref]["sha256"] == hashlib.sha256(text.encode("utf-8")).hexdigest()
    assert "recommend" not in all_text(public).lower()
    assert public["recommendation_stripped"] is True


def test_bundle_files_and_transcript_hash_are_recorded(built):
    root, _ = built
    record = json.loads((root / "keys" / "c07.build.json").read_text(encoding="utf-8"))
    assert len(record["transcript_sha256"]) == 64
    for name in ("cases/c07.public.json", "requests/c07.json", "keys/c07.key.json"):
        assert (root / name).is_file()
    assert sorted(p.name for p in (root / "excerpts" / "c07").iterdir())[0] == "x01.txt"


def test_secret_in_case_text_fails_the_build(tmp_path, repo):
    spec = make_spec(
        tmp_path, repo, question="Which one? token = abcdefghijklmnopqrstuvwx"
    )
    with pytest.raises(CaseError) as err:
        cases.build_case(spec, tmp_path / "s")
    assert err.value.code == "E-SECRET"


def test_existing_case_is_not_overwritten(built, tmp_path, repo):
    root, _ = built
    with pytest.raises(CaseError, match="already exists"):
        cases.build_case(make_spec(tmp_path, repo), root)


# ------------------------------------------------------- private root (FR-A-035)


def test_build_case_refuses_a_target_folder_inside_a_git_checkout(tmp_path, repo):
    with pytest.raises(CaseError) as err:
        cases.build_case(make_spec(tmp_path, repo), repo / "study")
    assert err.value.code == "E-PRIVATE-ROOT"
    assert not (repo / "study").exists()


def test_build_case_main_refuses_a_git_checkout_and_exits_1(tmp_path, repo, capsys):
    spec = tmp_path / "spec.json"
    spec.write_text(json.dumps(make_spec(tmp_path, repo)), encoding="utf-8")
    with pytest.raises(SystemExit) as exit_info:
        cases.build_case_main(
            ["--spec", str(spec), "--study", "s1", "--data-root", str(repo)]
        )
    assert exit_info.value.code == 1
    assert "E-PRIVATE-ROOT" in capsys.readouterr().err


def test_build_case_main_writes_under_the_data_root(tmp_path, repo, capsys):
    spec = tmp_path / "spec.json"
    spec.write_text(json.dumps(make_spec(tmp_path, repo)), encoding="utf-8")
    base = tmp_path / "data"
    with pytest.raises(SystemExit) as exit_info:
        cases.build_case_main(
            ["--spec", str(spec), "--study", "s1", "--data-root", str(base)]
        )
    assert exit_info.value.code == 0
    assert (base / "s1" / "cases" / "c07.public.json").is_file()
    with pytest.raises(SystemExit) as dev_exit:
        cases.build_case_main(["--spec", str(spec), "--dev", "--data-root", str(base)])
    assert (
        dev_exit.value.code == 0
        and (base / "dev" / "cases" / "c07.public.json").is_file()
    )
    assert json.loads(capsys.readouterr().out.splitlines()[0])["case_id"] == "c07"


def test_build_case_main_usage_error_exits_2(tmp_path):
    with pytest.raises(SystemExit) as exit_info:
        cases.build_case_main(["--study", "s1"])
    assert exit_info.value.code == 2


def test_select_forwards_to_harvest_or_says_not_built(monkeypatch, capsys):
    from superclaude.cli.review.decide.eval import harvest

    monkeypatch.delattr(harvest, "select_main", raising=False)
    with pytest.raises(SystemExit) as exit_info:
        cases.select_main([])
    assert exit_info.value.code == 2 and "not built yet" in capsys.readouterr().err
    seen: list[list[str]] = []
    monkeypatch.setattr(harvest, "select_main", seen.append, raising=False)
    cases.select_main(["--x"])
    assert seen == [["--x"]]


# ------------------------------------------------------- loader hygiene (FR-A-034)


def rewrite(path: Path, edit) -> Path:
    obj = json.loads(path.read_text(encoding="utf-8"))
    edit(obj)
    path.write_text(json.dumps(obj), encoding="utf-8")
    return path


def public_path(root: Path) -> Path:
    return root / "cases" / "c07.public.json"


def test_loader_accepts_the_built_case(built):
    root, _ = built
    assert cases.load_public(public_path(root))["case_id"] == "c07"


def test_loader_rejects_a_duplicate_json_key(built):
    root, _ = built
    path = public_path(root)
    text = path.read_text(encoding="utf-8")
    path.write_text(
        text.replace('"case_id": "c07",', '"case_id": "c07",\n  "case_id": "c08",', 1),
        encoding="utf-8",
    )
    with pytest.raises(CaseError, match="duplicate JSON key"):
        cases.load_public(path)


def test_loader_rejects_a_duplicate_key_in_a_key_file(built):
    root, _ = built
    path = root / "keys" / "c07.key.json"
    path.write_text(
        path.read_text(encoding="utf-8").replace(
            '"later_reversed"', '"later_reversed": false, "later_reversed"', 1
        ),
        encoding="utf-8",
    )
    with pytest.raises(CaseError, match="duplicate JSON key"):
        cases.load_key(path)


@pytest.mark.parametrize("bad", ["x1", "x001", "y01", "X01", ""])
def test_loader_rejects_an_excerpt_id_not_of_the_form_x_two_digits(built, bad):
    root, _ = built
    rewrite(public_path(root), lambda o: o["excerpts"][0].update(id=bad))
    with pytest.raises(CaseError, match="id must look like x01"):
        cases.load_public(public_path(root))


def test_loader_rejects_a_duplicate_excerpt_id(built):
    root, _ = built
    rewrite(
        public_path(root), lambda o: o["excerpts"][1].update(id=o["excerpts"][0]["id"])
    )
    with pytest.raises(CaseError, match="duplicate excerpt id"):
        cases.load_public(public_path(root))


@pytest.mark.parametrize("bad", ["a" * 63, "A" * 64, "g" * 64, "a" * 65, ""])
def test_loader_rejects_a_hash_that_is_not_64_lowercase_hex(built, bad):
    root, _ = built
    rewrite(public_path(root), lambda o: o["excerpts"][0].update(sha256=bad))
    with pytest.raises(CaseError, match="64 lowercase hex"):
        cases.load_public(public_path(root))


def test_loader_rejects_an_excerpt_that_no_longer_matches_its_hash(built):
    root, _ = built
    first = public_of(root)["excerpts"][0]
    Path(first["text_file"]).write_text("changed text", encoding="utf-8")
    with pytest.raises(CaseError, match="sha256"):
        cases.load_public(public_path(root))


@pytest.mark.parametrize(
    "bad",
    [
        "2026-02-01T12:00:00",
        "2026-02-01 12:00:00Z",
        "2026-02-01T12:00:00+00:00",
        "2026-02-01T12:00:00.5Z",
    ],
)
def test_loader_rejects_a_time_without_z(built, bad):
    root, _ = built
    rewrite(public_path(root), lambda o: o.update(cutoff_at=bad))
    with pytest.raises(CaseError, match="cutoff_at must be a UTC time"):
        cases.load_public(public_path(root))
    rewrite(public_path(root), lambda o: o.update(cutoff_at="2026-02-01T12:00:00Z"))
    rewrite(public_path(root), lambda o: o["excerpts"][0].update(source_at=bad))
    with pytest.raises(CaseError, match="source_at must be a UTC time"):
        cases.load_public(public_path(root))


def test_loader_rejects_an_excerpt_dated_after_the_cutoff(built):
    root, _ = built
    rewrite(
        public_path(root),
        lambda o: o["excerpts"][0].update(source_at="2026-02-02T00:00:00Z"),
    )
    with pytest.raises(CaseError, match="later than cutoff_at"):
        cases.load_public(public_path(root))


def test_loader_rejects_a_context_that_is_not_the_excerpts(built):
    root, _ = built
    rewrite(
        public_path(root),
        lambda o: o["decision"].update(context="a builder-written fact"),
    )
    with pytest.raises(CaseError, match="context is not the excerpts"):
        cases.load_public(public_path(root))


def test_loader_rejects_an_unknown_decision_key_and_a_bad_case_id(built):
    root, _ = built
    rewrite(public_path(root), lambda o: o["decision"].update(recommendation="o2"))
    with pytest.raises(CaseError, match="unknown key: recommendation"):
        cases.load_public(public_path(root))
    rewrite(
        public_path(root),
        lambda o: (o["decision"].pop("recommendation"), o.update(case_id="c31")),
    )
    with pytest.raises(CaseError, match="case_id"):
        cases.load_public(public_path(root))


def test_load_public_dir_rejects_duplicate_and_colliding_case_ids(
    built, tmp_path, repo
):
    root, _ = built
    folder = root / "cases"
    assert [c["case_id"] for c in cases.load_public_dir(folder)] == ["c07"]
    shutil.copy(
        public_path(root), folder / "c08.public.json"
    )  # file says c07: ids collide
    with pytest.raises(CaseError, match="collide"):
        cases.load_public_dir(folder)
    (folder / "c08.public.json").unlink()
    cases.build_case(make_spec(tmp_path, repo, case_id="c08"), root)
    assert [c["case_id"] for c in cases.load_public_dir(folder)] == ["c07", "c08"]
    # two case files that share one excerpt file also collide
    first = public_of(root, "c07")["excerpts"][0]["text_file"]
    rewrite(
        folder / "c08.public.json",
        lambda o: o["excerpts"][0].update(
            text_file=first, sha256=public_of(root, "c07")["excerpts"][0]["sha256"]
        ),
    )
    with pytest.raises(CaseError):
        cases.load_public_dir(folder)


def test_key_hygiene(built):
    root, _ = built
    path = root / "keys" / "c07.key.json"
    rewrite(path, lambda o: o.update(had_recommendation=False))
    with pytest.raises(CaseError, match="had_recommendation"):
        cases.load_key(path)
    rewrite(
        path,
        lambda o: (
            o.update(had_recommendation=True),
            o["owner_words_ref"].update(at="2026-02-01T12:00:00"),
        ),
    )
    with pytest.raises(CaseError, match="owner_words_ref"):
        cases.load_key(path)


# ------------------------------------------------------- contract compatibility (AC-A-20)

CONTRACT_REQUEST_KEYS = {
    "schema": str,
    "run_id": str,
    "output_dir": str,
    "repo": str,
    "decisions": list,
    "sources": list,
    "records": list,
    "owner_origin": list,
    "depth": str,
    "config": str,
    "call_cap": int,
    "max_parallel": (int, dict),
    "stage_timeout_s": (int, float),
    "origin": dict,
}
CONTRACT_DECISION_KEYS = {
    "id": str,
    "title": str,
    "question": str,
    "options": list,
    "source_refs": list,
    "context": str,
    "aliases": list,
}


def test_every_prebuilt_request_matches_contract_section_2(tmp_path, repo):
    root = tmp_path / "private" / "s1"
    for case_id in ("c01", "c02"):
        cases.build_case(make_spec(tmp_path, repo, case_id=case_id), root)
    for path in sorted((root / "requests").glob("*.json")):
        request = json.loads(path.read_text(encoding="utf-8"))
        assert contract.validate_request(request) == []
        assert set(request) <= set(CONTRACT_REQUEST_KEYS)
        for key, value in request.items():
            assert isinstance(value, CONTRACT_REQUEST_KEYS[key]), key
        assert (
            request["schema"] == "decide-request/1"
            and request["repo"] == "IronbellyOrg/IronClaude"
        )
        assert os.path.isabs(request["output_dir"]) and request["config"] == "v0"
        assert request["origin"] == {"kind": "eval"}
        assert not set(request) & set(contract.FORBIDDEN_FIELDS)
        assert len(request["decisions"]) == 1
        decision = request["decisions"][0]
        assert set(decision) <= set(CONTRACT_DECISION_KEYS)
        for key, value in decision.items():
            assert isinstance(value, CONTRACT_DECISION_KEYS[key]), key
        assert not set(decision) & set(contract.FORBIDDEN_FIELDS)
        assert [o["id"] for o in decision["options"]] == ["o1", "o2"]
        public = cases.load_public(root / "cases" / f"{path.stem}.public.json")
        for ex in public["excerpts"]:
            assert f"[{ex['id']} {ex['source_at']}]" in decision["context"]


def test_build_request_needs_an_explicit_config(built):
    root, _ = built
    public = public_of(root)
    with pytest.raises(TypeError):
        cases.build_request(public, output_dir="/tmp/x")  # type: ignore[call-arg]
    with pytest.raises(CaseError):
        cases.build_request(public, config="", output_dir="/tmp/x")
    request = cases.build_request(public, config="panel-small3", output_dir="/tmp/x")
    assert request["config"] == "panel-small3" and request["decisions"][0]["id"] == "d1"


# ------------------------------------------------------- holdback by construction (FR-A-028, RV-2)


def resolve(dotted: str):
    module, _, name = dotted.rpartition(".")
    return getattr(importlib.import_module(module), name)


def _under_keys(path) -> bool:
    if isinstance(path, int):
        return False
    return cases.KEYS_DIRNAME in os.path.realpath(os.fspath(path)).split(os.sep)


@pytest.fixture
def key_guard(monkeypatch):
    """Patch every way of opening or listing a path; raise when it is under `keys/`."""
    touched: list[str] = []

    def wrap(original):
        def guarded(path, *args, **kwargs):
            if _under_keys(path):
                touched.append(os.fspath(path))
                raise AssertionError(f"opened a key path: {path}")
            return original(path, *args, **kwargs)

        return guarded

    def wrap_method(original):
        def guarded(self, *args, **kwargs):
            if _under_keys(self):
                touched.append(str(self))
                raise AssertionError(f"opened a key path: {self}")
            return original(self, *args, **kwargs)

        return guarded

    monkeypatch.setattr(builtins, "open", wrap(builtins.open))
    monkeypatch.setattr(io, "open", wrap(io.open))
    monkeypatch.setattr(os, "open", wrap(os.open))
    monkeypatch.setattr(os, "scandir", wrap(os.scandir))
    monkeypatch.setattr(os, "listdir", wrap(os.listdir))
    for name in ("open", "read_text", "read_bytes", "iterdir"):
        monkeypatch.setattr(Path, name, wrap_method(getattr(Path, name)))
    return touched


def test_model_input_path_never_touches_a_key_path(built, key_guard):
    root, _ = built
    public = cases.load_public(public_path(root))
    assert cases.load_public_dir(root / "cases")[0]["case_id"] == "c07"
    request = cases.build_request(public, config="v0", output_dir=root / "out")
    assert request["decisions"][0]["context"] == cases.render_context(
        public["excerpts"]
    )
    assert key_guard == []


def test_the_guard_does_catch_a_key_open(built, key_guard):
    root, _ = built
    with pytest.raises(AssertionError):
        cases.load_key(root / "keys" / "c07.key.json")
    with pytest.raises(AssertionError):
        (root / "keys" / "c07.key.json").read_text()
    assert key_guard


def test_load_public_refuses_a_key_path_and_a_key_excerpt_path(built):
    root, _ = built
    with pytest.raises(CaseError) as err:
        cases.load_public(root / "keys" / "c07.key.json")
    assert err.value.code == "E-KEYS-PATH"
    with pytest.raises(CaseError) as err:
        cases.load_public_dir(root / "keys")
    assert err.value.code == "E-KEYS-PATH"
    stolen = root / "keys" / "x01.txt"
    stolen.write_text("not an excerpt", encoding="utf-8")
    rewrite(public_path(root), lambda o: o["excerpts"][0].update(text_file=str(stolen)))
    with pytest.raises(CaseError) as err:
        cases.load_public(public_path(root))
    assert err.value.code == "E-KEYS-PATH"


def _local_calls(tree: ast.Module, start: str) -> set[str]:
    """Names reachable from function `start` through functions defined in the same module."""
    defs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    reached: set[str] = set()
    todo = [start]
    while todo:
        name = todo.pop()
        if name in reached or name not in defs:
            continue
        reached.add(name)
        for node in ast.walk(defs[name]):
            if isinstance(node, ast.Name):
                todo.append(node.id)
            elif isinstance(node, ast.Attribute):
                todo.append(node.attr)
    return reached


def _leaf(dotted: str) -> str:
    return dotted.rpartition(".")[2]


def test_registries_name_real_functions_and_do_not_overlap():
    assert cases.MODEL_INPUT_PATH and cases.KEY_OPENERS
    for dotted in (*cases.MODEL_INPUT_PATH, *cases.KEY_OPENERS):
        assert callable(resolve(dotted)), dotted
    assert not set(cases.MODEL_INPUT_PATH) & set(cases.KEY_OPENERS)
    assert f"{cases.__name__}.load_public" in cases.MODEL_INPUT_PATH


def test_key_openers_are_outside_the_model_input_path():
    """No registered model-input function reaches a registered key opener in its own module."""
    openers = {_leaf(d) for d in cases.KEY_OPENERS}
    for dotted in cases.MODEL_INPUT_PATH:
        module = importlib.import_module(dotted.rpartition(".")[0])
        tree = ast.parse(inspect.getsource(module))
        reached = _local_calls(tree, _leaf(dotted))
        assert _leaf(dotted) in reached, dotted
        assert not reached & openers, f"{dotted} reaches {sorted(reached & openers)}"
        assert "keys" not in {
            n.value
            for f in reached
            for n in ast.walk(
                next(
                    d
                    for d in tree.body
                    if isinstance(d, ast.FunctionDef) and d.name == f
                )
            )
            if isinstance(n, ast.Constant)
            and isinstance(n.value, str)
            and n.value == "keys"
        }, f"{dotted} spells the key folder name"


def test_key_openers_are_the_only_functions_that_open_the_key_folder():
    """Inside cases.py, only registered openers (and their helpers) name KEYS_DIRNAME for I/O."""
    tree = ast.parse(inspect.getsource(cases))
    openers = {_leaf(d) for d in cases.KEY_OPENERS}
    naming = {
        n.name
        for n in tree.body
        if isinstance(n, ast.FunctionDef)
        and any(isinstance(x, ast.Name) and x.id == "KEYS_DIRNAME" for x in ast.walk(n))
    }
    assert naming <= openers | {"_check_not_keys"}, naming


# ------------------------------------------------------- comment form of the spec (Task 8)

ASK_BODY = (
    "DECISION NEEDED: how should the sample cache expire?\n"
    "A. Fixed time to live\n"
    "B. Sliding window (recommended)\n"
    "I recommend option B for this."
)
ANSWER_BODY = "Go with the fixed time to live, it is simpler."
ASK_AT = "2026-01-30T09:00:00Z"
ANSWER_AT = "2026-02-01T12:00:00Z"


def comment_obj(
    cid: int, body: str, created: str, updated: str | None, issue: int = 7
) -> dict:
    obj = {
        "id": cid,
        "user": {"login": "invented-user"},
        "body": body,
        "created_at": created,
        "issue_url": f"https://api.github.com/repos/example/invented/issues/{issue}",
    }
    if updated is not None:
        obj["updated_at"] = updated
    return obj


def comment_list(
    ask_updated: str | None = ASK_AT, answer_created: str = ANSWER_AT
) -> list[dict]:
    return [
        comment_obj(101, ASK_BODY, ASK_AT, ask_updated),
        comment_obj(102, ANSWER_BODY, answer_created, answer_created),
        comment_obj(
            103,
            "A comment on another issue.",
            "2026-01-31T00:00:00Z",
            "2026-01-31T00:00:00Z",
            issue=8,
        ),
    ]


def comment_spec(
    tmp_path: Path, repo: Path, comments: list[dict] | None = None, **over
) -> dict:
    path = tmp_path / "comments.json"
    path.write_text(
        json.dumps(comment_list() if comments is None else comments), encoding="utf-8"
    )
    spec = {
        "case_id": "c05",
        "comments_file": str(path),
        "ask_comment_id": 101,
        "answer_comment_id": 102,
        "repo": str(repo),
        "files": ["cache.py"],
        "issues": [
            {
                "kind": "comment",
                "number": 7,
                "comment_id": 100,
                "text": "Earlier note about the cache.\nI recommend B.",
                "created_at": "2026-01-29T00:00:00Z",
                "updated_at": "2026-01-29T00:00:00Z",
            },
        ],
        "standing_rules": [{"path": "CLAUDE.md", "from": "repo"}],
        "transcript_ranges": [[1, 2]],
        "options": ["Fixed time to live", "Sliding window (Recommended)"],
        "human_option_id": "o1",
        "agent_recommended_option_id": "o2",
        "domain": "tooling",
    }
    spec.update(over)
    return spec


@pytest.fixture
def built_comment(tmp_path: Path, repo: Path):
    root = tmp_path / "private" / "owner30-s1"
    summary = cases.build_case(comment_spec(tmp_path, repo), root)
    return root, summary


def test_comment_form_builds_a_case_the_loader_and_key_check_accept(
    built_comment, repo
):
    root, summary = built_comment
    public = cases.load_public(root / "cases" / "c05.public.json")
    assert (
        cases.validate_public(
            json.loads(public_path_of(root, "c05").read_text(encoding="utf-8"))
        )
        == []
    )
    assert public["cutoff_at"] == ANSWER_AT
    assert public["strata"]["week"] == "2026-W05"
    decision = public["decision"]
    assert "how should the sample cache expire" in decision["question"]
    assert "recommend" not in (decision["question"] + all_text(public)).lower()
    assert [o["text"] for o in decision["options"]] == [
        "Fixed time to live",
        "Sliding window",
    ]
    by_ref = {e["origin_ref"]: e for e in public["excerpts"]}
    assert set(by_ref) == {
        f"cache.py@{git(repo, 'rev-list', '-1', 'HEAD~1')}",
        "issue 7 comment 100",
    }
    assert by_ref["issue 7 comment 100"]["text"] == "Earlier note about the cache."
    assert not [e for e in public["excerpts"] if e["kind"] == "transcript-excerpt"]
    key = json.loads((root / "keys" / "c05.key.json").read_text(encoding="utf-8"))
    assert cases.validate_key(key) == []
    assert key["owner_words_ref"] == {
        "kind": "comment",
        "ref": "issue 7 comment 102",
        "at": ANSWER_AT,
    }
    assert key["owner_words"] == ANSWER_BODY and key["human_option_id"] == "o1"
    assert key["agent_recommended_option_id"] == "o2"
    assert (root / "requests" / "c05.json").is_file()
    assert summary["case_id"] == "c05" and ANSWER_BODY not in json.dumps(summary)


def public_path_of(root: Path, case_id: str) -> Path:
    return root / "cases" / f"{case_id}.public.json"


def test_comment_form_build_record_has_the_comment_ids_and_no_transcript_hash(
    built_comment, repo
):
    root, summary = built_comment
    record = json.loads((root / "keys" / "c05.build.json").read_text(encoding="utf-8"))
    assert "transcript_sha256" not in record
    assert (record["ask_comment_id"], record["answer_comment_id"]) == (101, 102)
    expected = hashlib.sha256(
        json.dumps([ASK_BODY, ANSWER_BODY], ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    assert record["comment_texts_sha256"] == expected
    assert record["snapshot_commit"] == git(repo, "rev-list", "-1", "HEAD~1")
    dropped = {d["what"] for d in record["dropped"]}
    assert dropped == {"transcript excerpts", "standing rule CLAUDE.md"}
    assert record["dropped"] == summary["dropped"]


def test_comment_form_default_owner_words_can_be_narrowed_to_a_quote(tmp_path, repo):
    spec = comment_spec(tmp_path, repo, owner_words="fixed time to live")
    cases.build_case(spec, tmp_path / "a")
    assert (
        json.loads(
            (tmp_path / "a" / "keys" / "c05.key.json").read_text(encoding="utf-8")
        )["owner_words"]
        == "fixed time to live"
    )
    with pytest.raises(CaseError) as err:
        cases.build_case(
            comment_spec(tmp_path, repo, owner_words="not said by the owner"),
            tmp_path / "b",
        )
    assert err.value.code == "E-SPEC"


def test_the_model_input_path_never_touches_a_key_path_for_a_comment_form_case(
    built_comment, key_guard
):
    root, _ = built_comment
    public = cases.load_public(public_path_of(root, "c05"))
    assert cases.load_public_dir(root / "cases")[0]["case_id"] == "c05"
    cases.build_request(public, config="v0", output_dir=root / "out")
    assert key_guard == []


def test_the_leak_check_reads_a_comment_form_build_record_without_a_failure(
    built_comment,
):
    from superclaude.cli.review.decide.eval import leak

    root, _ = built_comment
    assert [f for f in leak.check_case(root, "c05") if f[0] == "FAIL"] == []


def refused(tmp_path, repo, **over):
    with pytest.raises(CaseError) as err:
        cases.build_case(comment_spec(tmp_path, repo, **over), tmp_path / "x")
    assert not (tmp_path / "x" / "cases" / "c05.public.json").exists()
    return err.value


def test_a_spec_naming_both_forms_or_neither_is_refused_with_e_spec(tmp_path, repo):
    both = refused(
        tmp_path, repo, transcript=str(transcript(tmp_path)), ask_line=3, answer_line=7
    )
    assert both.code == "E-SPEC"
    spec = comment_spec(tmp_path, repo)
    for name in ("comments_file", "ask_comment_id", "answer_comment_id"):
        del spec[name]
    with pytest.raises(CaseError) as err:
        cases.build_case(spec, tmp_path / "y")
    assert err.value.code == "E-SPEC"


def test_a_comment_spec_missing_one_of_its_keys_is_refused_with_e_spec(tmp_path, repo):
    spec = comment_spec(tmp_path, repo)
    del spec["answer_comment_id"]
    with pytest.raises(CaseError) as err:
        cases.build_case(spec, tmp_path / "x")
    assert err.value.code == "E-SPEC"


def test_an_answer_comment_not_later_than_the_ask_is_refused_with_e_spec(
    tmp_path, repo
):
    for answer_at in (ASK_AT, "2026-01-29T00:00:00Z"):
        comments = comment_list(answer_created=answer_at)
        assert refused(tmp_path, repo, comments=comments).code == "E-SPEC"


def test_an_unknown_comment_id_is_refused_with_e_spec(tmp_path, repo):
    assert refused(tmp_path, repo, ask_comment_id=999).code == "E-SPEC"
    assert refused(tmp_path, repo, answer_comment_id=998).code == "E-SPEC"


def test_comments_on_two_issues_or_an_unreadable_file_are_refused_with_e_spec(
    tmp_path, repo
):
    assert refused(tmp_path, repo, answer_comment_id=103).code == "E-SPEC"
    assert (
        refused(tmp_path, repo, comments_file=str(tmp_path / "missing.json")).code
        == "E-SPEC"
    )


def test_an_ask_comment_edited_after_the_cutoff_is_refused_with_e_leak(tmp_path, repo):
    for edited in ("2026-02-03T00:00:00Z", ANSWER_AT):
        err = refused(tmp_path, repo, comments=comment_list(ask_updated=edited))
        assert err.code == "E-LEAK"


def test_an_ask_comment_with_no_updated_at_is_refused_with_e_leak(tmp_path, repo):
    assert (
        refused(tmp_path, repo, comments=comment_list(ask_updated=None)).code
        == "E-LEAK"
    )


def test_build_case_main_builds_a_comment_form_case(tmp_path, repo, capsys):
    spec = tmp_path / "spec.json"
    spec.write_text(json.dumps(comment_spec(tmp_path, repo)), encoding="utf-8")
    base = tmp_path / "data"
    with pytest.raises(SystemExit) as exit_info:
        cases.build_case_main(
            ["--spec", str(spec), "--study", "s1", "--data-root", str(base)]
        )
    assert exit_info.value.code == 0
    assert (base / "s1" / "keys" / "c05.build.json").is_file()
    assert ANSWER_BODY not in capsys.readouterr().out


# ------------------------------------------------------- clicked answers (the issue 917 ruling)

Q1 = "How should the sample cache expire?"
Q2 = "Where should the sample cache live?"
LONG_LABEL = "Keep a fixed time to live per entry"  # 35 characters, 8 words
NOTE = "Keep it small because the memory budget is tight for this sample."


def click_entries(
    labels: tuple[str, str] = ("Fixed time to live", "Sliding window (Recommended)"),
    answers: dict[str, str] | None = None,
    note: str | None = None,
) -> list[dict]:
    """A synthetic session: a lead-in, an ask with two AskUserQuestion questions, a click."""
    questions = [
        {
            "question": Q1,
            "header": "Expiry",
            "options": [{"label": lb} for lb in labels],
        },
        {
            "question": Q2,
            "header": "Place",
            "options": [{"label": "In memory"}, {"label": "On disk"}],
        },
    ]
    picked = answers if answers is not None else {Q1: labels[0], Q2: "On disk"}
    text = "User has answered your questions: " + ", ".join(
        f'"{q}"="{a}"' for q, a in picked.items()
    )
    blocks: list[dict] = [
        {"type": "tool_result", "tool_use_id": "tu9", "content": text + ". Continue."}
    ]
    if note:
        blocks.append({"type": "text", "text": note})
    return [
        {
            "type": "user",
            "timestamp": "2026-02-01T10:00:00.000Z",
            "message": {
                "role": "user",
                "content": "Please settle how the sample cache should expire.",
            },
        },
        {
            "type": "assistant",
            "timestamp": "2026-02-01T10:10:00.000Z",
            "message": {
                "role": "assistant",
                "content": [
                    {"type": "text", "text": "Two questions for you."},
                    {
                        "type": "tool_use",
                        "id": "tu9",
                        "name": "AskUserQuestion",
                        "input": {"questions": questions},
                    },
                ],
            },
        },
        {
            "type": "user",
            "timestamp": "2026-02-01T12:00:00.500Z",
            "message": {"role": "user", "content": blocks},
        },
    ]


def click_spec(
    tmp_path: Path, repo: Path, entries: list[dict] | None = None, **over
) -> dict:
    path = tmp_path / "click-session.jsonl"
    path.write_text(
        "\n".join(json.dumps(e) for e in (entries or click_entries())) + "\n",
        encoding="utf-8",
    )
    spec = make_spec(
        tmp_path,
        repo,
        transcript=str(path),
        ask_line=2,
        answer_line=3,
        transcript_ranges=[[1, 1]],
        standing_rules=[],
        options=["Fixed time to live", "Sliding window"],
        human_option_id="o1",
        agent_recommended_option_id=None,
    )
    spec.update(over)
    return spec


def build_click(
    tmp_path: Path, repo: Path, entries=None, name: str = "click", **over
) -> tuple[Path, dict]:
    root = tmp_path / "private" / name
    cases.build_case(click_spec(tmp_path, repo, entries, **over), root)
    return root, json.loads(
        (root / "keys" / "c07.key.json").read_text(encoding="utf-8")
    )


def test_a_pure_click_builds_and_the_key_holds_the_label(tmp_path, repo):
    root, key = build_click(tmp_path, repo)
    assert (
        key["owner_words"] == "Fixed time to live"
        and key["selection_label"] == "Fixed time to live"
    )
    assert key["owner_words_ref"]["kind"] == "transcript"
    assert key["owner_words_ref"]["ref"].endswith("click-session.jsonl:3")
    assert key["owner_words_ref"]["at"] == "2026-02-01T12:00:00Z"
    assert cases.validate_key(key) == []
    assert cases.load_key(root / "keys" / "c07.key.json") == key
    assert public_of(root)["cutoff_at"] == "2026-02-01T12:00:00Z"


def test_a_click_with_a_typed_note_has_owner_words_label_newline_note(tmp_path, repo):
    root, key = build_click(tmp_path, repo, click_entries(note=NOTE))
    assert key["owner_words"] == f"Fixed time to live\n{NOTE}"
    assert key["selection_label"] == "Fixed time to live"
    assert cases.typed_words(key) == NOTE
    assert cases.validate_key(key) == []


def test_the_recommended_tag_is_not_part_of_the_label(tmp_path, repo):
    answers = {Q1: "Sliding window (Recommended)", Q2: "On disk"}
    _, key = build_click(
        tmp_path, repo, click_entries(answers=answers), human_option_id="o2"
    )
    assert (
        key["owner_words"] == "Sliding window"
        and key["selection_label"] == "Sliding window"
    )


def test_ask_index_picks_the_second_question(tmp_path, repo):
    _, first = build_click(tmp_path, repo)
    assert first["owner_words"] == "Fixed time to live"  # ask_index defaults to 0
    root = tmp_path / "private" / "second"
    cases.build_case(
        click_spec(
            tmp_path,
            repo,
            ask_index=1,
            options=["In memory", "On disk"],
            human_option_id="o2",
        ),
        root,
    )
    key = json.loads((root / "keys" / "c07.key.json").read_text(encoding="utf-8"))
    assert key["owner_words"] == "On disk" and key["selection_label"] == "On disk"


@pytest.mark.parametrize(
    "over",
    [{"ask_index": 2}, {"ask_index": -1}, {"ask_index": "1"}, {"ask_index": True}],
)
def test_an_ask_index_outside_the_asks_is_e_spec(tmp_path, repo, over):
    with pytest.raises(CaseError) as err:
        cases.build_case(click_spec(tmp_path, repo, **over), tmp_path / "x")
    assert err.value.code == "E-SPEC"


def test_a_question_with_no_pair_in_the_answer_is_e_spec(tmp_path, repo):
    entries = click_entries(
        answers={Q1: "Fixed time to live"}
    )  # question 2 has no pair
    with pytest.raises(CaseError) as err:
        cases.build_case(
            click_spec(tmp_path, repo, entries, ask_index=1), tmp_path / "x"
        )
    assert err.value.code == "E-SPEC"
    assert not (tmp_path / "x" / "cases" / "c07.public.json").exists()


def test_a_label_that_is_not_an_option_is_the_owners_own_text_and_is_checked_as_typed(
    tmp_path, repo
):
    own = "Neither, expire entries when the process restarts"
    _, key = build_click(
        tmp_path, repo, click_entries(answers={Q1: own, Q2: "On disk"})
    )
    assert key["owner_words"] == own and "selection_label" not in key
    assert cases.typed_words(key) == own


def test_an_owner_words_quote_must_be_part_of_label_plus_note(tmp_path, repo):
    entries = click_entries(note=NOTE)
    _, key = build_click(
        tmp_path, repo, entries, owner_words="because the memory budget is tight"
    )
    assert (
        "selection_label" not in key
    )  # the quote leaves the label out: checked as typed words
    _, whole = build_click(
        tmp_path, repo, entries, name="whole", owner_words=f"Fixed time to live\n{NOTE}"
    )
    assert whole["selection_label"] == "Fixed time to live"
    with pytest.raises(CaseError) as err:
        cases.build_case(
            click_spec(
                tmp_path, repo, entries, owner_words="never said by anyone here"
            ),
            tmp_path / "x",
        )
    assert err.value.code == "E-SPEC"


def test_a_typed_answer_key_has_no_selection_label(built):
    root, _ = built
    key = json.loads((root / "keys" / "c07.key.json").read_text(encoding="utf-8"))
    assert "selection_label" not in key
    assert cases.typed_words(key) == key["owner_words"]


def test_an_answer_that_is_neither_typed_nor_a_click_of_the_ask_is_e_spec(
    tmp_path, repo
):
    entries = click_entries()
    entries[2]["message"]["content"][0]["tool_use_id"] = (
        "other"  # answers some other call
    )
    with pytest.raises(CaseError) as err:
        cases.build_case(click_spec(tmp_path, repo, entries), tmp_path / "x")
    assert err.value.code == "E-SPEC"


@pytest.mark.parametrize(
    "key_edit",
    [
        {"selection_label": ""},
        {"selection_label": "   "},
        {"selection_label": 3},
        {"selection_label": "Not the start"},
    ],
)
def test_validate_key_checks_the_optional_selection_label(tmp_path, repo, key_edit):
    _, key = build_click(tmp_path, repo)
    assert cases.validate_key({**key, **key_edit})
    assert (
        cases.validate_key({k: v for k, v in key.items() if k != "selection_label"})
        == []
    )


def test_selection_ask_index_counts_asks_as_harvest_does(tmp_path):
    from superclaude.cli.review.decide.eval import harvest

    entry = click_entries()[1]
    entry["message"]["content"][0]["text"] = (
        "DECISION NEEDED: first, which way?\nA) Left\nB) Right"
    )
    asks = harvest._asks_in(entry)
    assert [a["tool_id"] for a in asks] == [None, "tu9", "tu9"]
    answer = click_entries()[2]
    for index in (1, 2):
        label, note, is_option = cases._selection_answer(entry, answer, index)
        assert (
            label == {1: "Fixed time to live", 2: "On disk"}[index]
            and note == ""
            and is_option
        )
        assert asks[index]["raw_question"] == {1: Q1, 2: Q2}[index]
    with pytest.raises(CaseError):  # the text ask is not answered by a click
        cases._selection_answer(entry, answer, 0)


def test_harvest_reads_clicked_answers_through_the_moved_helpers():
    from superclaude.cli.review.decide.eval import harvest

    assert harvest._result_text is cases.result_text
    assert harvest._PAIR_RE is cases.PAIR_RE and harvest._DN_RE is cases.DECISION_RE


def test_a_click_whose_label_is_option_text_passes_the_leak_check_and_a_note_run_fails_it(
    tmp_path, repo
):
    from superclaude.cli.review.decide.eval import leak

    entries = click_entries(labels=(LONG_LABEL, "Use a sliding window per entry"))
    root, key = build_click(
        tmp_path, repo, entries, options=[LONG_LABEL, "Use a sliding window per entry"]
    )
    assert key["selection_label"] == LONG_LABEL
    assert str(LONG_LABEL) in json.dumps(public_of(root)["decision"]["options"])
    assert {1, 5}.isdisjoint(
        f[1] for f in leak.check_case(root, "c07") if f[0] == "FAIL"
    )
    # the same key without the label marker is checked in full and fails checks 1 and 5
    key_path = root / "keys" / "c07.key.json"
    rewrite(key_path, lambda o: o.pop("selection_label"))
    assert {1, 5} <= {f[1] for f in leak.check_case(root, "c07") if f[0] == "FAIL"}


def test_the_leak_check_fails_when_the_public_file_holds_a_run_of_the_typed_note(
    tmp_path, repo
):
    from superclaude.cli.review.decide.eval import leak

    root, key = build_click(tmp_path, repo, click_entries(note=NOTE))
    assert key["selection_label"] and {1, 5}.isdisjoint(
        f[1] for f in leak.check_case(root, "c07") if f[0] == "FAIL"
    )
    rewrite(
        public_path(root),
        lambda o: o["decision"].update(question=o["decision"]["question"] + " " + NOTE),
    )
    assert {1, 5} <= {f[1] for f in leak.check_case(root, "c07") if f[0] == "FAIL"}


@pytest.fixture
def click_built(tmp_path, repo):
    return build_click(tmp_path, repo)


def test_the_model_input_path_never_touches_a_key_path_for_a_clicked_case(
    click_built, key_guard
):
    root, _ = click_built
    public = cases.load_public(root / "cases" / "c07.public.json")
    cases.load_public_dir(root / "cases")
    cases.build_request(public, config="v0", output_dir=root / "out")
    assert key_guard == []


# ------------------------------------------------------- the question keeps its other sentences

ONE_LINE_QUESTION = (
    "The sample cache holds entries for a fixed time today. "
    "I recommend a sliding window for the next release. "
    "Which expiry rule should the cache use? "
    "Pick one of the two options below."
)
KEPT_SENTENCES = (
    "The sample cache holds entries for a fixed time today. "
    "Which expiry rule should the cache use? "
    "Pick one of the two options below."
)


@pytest.mark.parametrize(
    "text",
    [
        "How should the cache expire?\nI recommend B.\nA or B?",
        "How should the cache expire? (Recommended)\nA or B?",
        "How should the cache expire?\nA or B?",
        "Intro line.\nWe suggest A.\nMiddle line.\nMy pick is B.\nLast line?",
        "  padded question \n",
        "",
        "   \n",
    ],
)
def test_strip_question_equals_strip_recommendation_when_the_line_strip_leaves_text(
    text,
):
    assert cases.strip_recommendation(text) or not text.strip()
    assert cases.strip_question(text) == cases.strip_recommendation(text)


def test_strip_recommendation_still_empties_a_one_line_keyword_question():
    assert cases.strip_recommendation(ONE_LINE_QUESTION) == ""


def test_strip_question_drops_only_the_keyword_sentence_of_a_one_line_question():
    assert cases.strip_question(ONE_LINE_QUESTION) == KEPT_SENTENCES
    assert (
        cases.strip_question("One sentence; I suggest B; last part?")
        == "One sentence; last part?"
    )
    assert cases.strip_question("Only this one: I recommend B.") == ""


def test_a_one_line_question_with_one_keyword_sentence_builds_in_the_transcript_form(
    tmp_path, repo
):
    root = tmp_path / "private" / "owner30-s1"
    cases.build_case(make_spec(tmp_path, repo, question=ONE_LINE_QUESTION), root)
    assert public_of(root)["decision"]["question"] == KEPT_SENTENCES


def test_a_one_line_ask_comment_with_one_keyword_sentence_builds_in_the_comment_form(
    tmp_path, repo
):
    comments = comment_list()
    comments[0] = comment_obj(101, ONE_LINE_QUESTION, ASK_AT, ASK_AT)
    root = tmp_path / "private" / "owner30-s1"
    cases.build_case(comment_spec(tmp_path, repo, comments=comments), root)
    public = cases.load_public(root / "cases" / "c05.public.json")
    assert public["decision"]["question"] == KEPT_SENTENCES


@pytest.mark.parametrize("make", ["transcript", "comment"])
def test_a_question_that_is_one_keyword_sentence_is_still_refused_with_e_spec(
    tmp_path, repo, make
):
    only = "I recommend the sliding window."
    if make == "transcript":
        spec = make_spec(tmp_path, repo, question=only)
    else:
        spec = comment_spec(
            tmp_path,
            repo,
            comments=[comment_obj(101, only, ASK_AT, ASK_AT), *comment_list()[1:]],
        )
    with pytest.raises(CaseError) as err:
        cases.build_case(spec, tmp_path / "x")
    assert err.value.code == "E-SPEC" and "question is empty" in str(err.value)


# ---------------------------------------------------------------- issue 1770


def test_a_rule_file_changed_after_the_cutoff_is_refused(tmp_path, repo):
    rule = tmp_path / "memory-rule.md"
    rule.write_text("Memory rule: caches stay simple.\n", encoding="utf-8")
    spec = make_spec(tmp_path, repo, files=[])
    spec["standing_rules"] = [
        {"path": str(rule), "from": "file", "dated": "2026-01-20T00:00:00Z"}
    ]
    log = tmp_path / "session.jsonl"
    log.write_text(log.read_text().replace("CLAUDE.md", str(rule)), encoding="utf-8")
    with pytest.raises(CaseError) as err:
        cases.build_case(spec, tmp_path / "a")
    assert err.value.code == "E-LEAK" and "changed at or after" in str(err.value)


@pytest.mark.parametrize(
    "line",
    ["I am recommending the second one.", "Suggesting the first option here."],
)
def test_ing_forms_of_a_recommendation_are_stripped(line):
    assert cases.strip_recommendation(f"Which one?\n{line}") == "Which one?"


@pytest.mark.parametrize(
    "bad",
    [
        {"transcript_ranges": "1-2"},
        {"transcript_ranges": [[1]]},
        {"issues": {"kind": "issue"}},
        {"standing_rules": ["CLAUDE.md"]},
        {"files": "README.md"},
        {"question": 5},
        {"branch": ["main"]},
        {"commit": 1},
    ],
)
def test_a_badly_shaped_spec_field_is_e_spec(tmp_path, repo, bad):
    with pytest.raises(CaseError) as err:
        cases.build_case(make_spec(tmp_path, repo, **bad), tmp_path / "a")
    assert err.value.code == "E-SPEC" and next(iter(bad)) in str(err.value)


def test_a_build_that_fails_part_way_can_be_run_again(tmp_path, repo, monkeypatch):
    spec, root = make_spec(tmp_path, repo), tmp_path / "a"
    real = cases.build_request

    def boom(*args, **kwargs):
        raise OSError("disk full")

    monkeypatch.setattr(cases, "build_request", boom)
    with pytest.raises(OSError):
        cases.build_case(spec, root)
    assert not [p for p in root.rglob("*") if p.is_file()]
    monkeypatch.setattr(cases, "build_request", real)
    assert cases.build_case(spec, root)["case_id"] == "c07"


def test_write_text_leaves_a_leftover_tmp_file_alone(tmp_path):
    (tmp_path / "a.json.tmp").write_text("left over")
    cases.write_text(tmp_path / "a.json", "new")
    assert (tmp_path / "a.json.tmp").read_text() == "left over"
    assert (tmp_path / "a.json").read_text() == "new"


@pytest.mark.parametrize("value", ["text", 5])
def test_a_message_that_is_not_an_object_reads_as_empty(value):
    entry = {"type": "assistant", "message": value}
    assert cases.entry_role(entry) == "assistant" and cases.entry_text(entry) == ""


def _asked(tool_input, tool_id="tu1") -> dict:
    block = {"type": "tool_use", "name": "AskUserQuestion", "id": tool_id}
    return {"message": {"content": [{**block, "input": tool_input}]}}


def _clicked(tool_id, *texts) -> dict:
    content = [{"type": "text", "text": t} for t in texts]
    block = {"type": "tool_result", "tool_use_id": tool_id, "content": content}
    return {"message": {"content": [block]}}


@pytest.mark.parametrize(
    "tool_input,tool_id",
    [
        ({"questions": "which one?"}, "tu1"),
        ({"questions": 5}, "tu1"),
        ("text", "tu1"),
        ({"questions": [{"question": "q"}]}, ["tu1"]),
    ],
)
def test_a_badly_shaped_ask_matches_no_answer(tool_input, tool_id):
    answer = _clicked(tool_id, '"q"="x"')
    assert cases._selection_answer(_asked(tool_input, tool_id), answer, 0) is None


def test_number_options_and_non_text_results_do_not_crash_case_building():
    asked = _asked({"questions": [{"question": "q", "options": 5}]})
    answer = _clicked("tu1", None, 5, '"q"="x"')
    assert cases._selection_answer(asked, answer, 0) == ("x", "", False)
