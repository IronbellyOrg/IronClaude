"""The score refresh of the tier page (issue 1707). All models and scores are made up,
except in the one test that runs on a copy of the real page."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "src" / "superclaude" / "skills" / "ccsession-tag"))
import update_models  # noqa: E402

PAGE = """\
# Page

| Tier | Role | Models | Intelligence (v1.0) |
|---|---|---|---|
| **Tier 1** | top | Alpha | 50 |

### 2a. Scoreboard, v1.0

| Model | Provider | Status | Intelligence (v1.0) | HLE-Diamond % | Terminal-Bench 4.0 % | Input | Cached input | Output |
|---|---|---|---|---|---|---|---|---|
| Alpha (Max) [a] | X | **Tier 1** | 50 | 60.0 | 40.0 | $2.00 | $0.10 | $10.00 |
| Beta (0902) | X | Candidate | 40 (v1.1) | 30.0 | n/a | subscription | n/a | $5.00 |
| Old | X | Removed | 10 | 11.0 | 12.0 | $1.00 | $0.10 | $5.00 |

| Model | Status | Intelligence (v1.0) | HLE-Diamond % | Terminal 4.0 % | Input | Cached | Output |
|---|---|---|---|---|---|---|---|
| Alpha (Max) [a] | **Tier 1** | 50 | 60.0 | 40.0 | $2.00 | $0.10 | $10.00 |

| Model | Status | Intelligence | HLE % | Terminal 4.0 % |
|---|---|---|---|---|
| Ancient | Removed | 1.0 | 2.0 | 3.0 |
"""


def row(name, scores=(51, 61.5, "n/a", 77.7), effort="max", edition="v2.0", **extra):
    keys = update_models.BENCHMARKS
    return {
        "name": name,
        "lookup": {"outcome": "read", "link": f"https://example.invalid/{name[0]}"},
        "edition": edition,
        "effort": effort,
        "scores": dict(zip(keys, scores)),
        "price_per_million": {"input": 2.0, "cached_input": 0.1, "output": 10.0},
        **extra,
    }


def unreadable(name):
    return {
        "name": name,
        "lookup": {"outcome": "unreadable"},
        "edition": None,
        "effort": None,
        "scores": None,
        "price_per_million": None,
    }


def rows():
    beta = row("Beta (0902)", (41, 31.0, 21.0, 22.0), effort="xhigh")
    beta["price_per_million"] = {"input": "n/a", "cached_input": 0.02, "output": 5.0}
    return [row("Alpha (Max)"), beta]


def evidence(found, **extra):
    return {
        "schema": "model-edition-refresh/1",
        "read": "2030-01-01",
        "rows": found,
        **extra,
    }


def git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def checkout(tmp_path, page=PAGE):
    repo = tmp_path / "repo"
    path = repo / update_models.PAGE
    path.parent.mkdir(parents=True)
    path.write_text(page, encoding="utf-8")
    git(repo, "init", "-q")
    git(repo, "add", "-A")
    git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "base")
    return repo, path


def run(tmp_path, repo, data, *extra):
    source = tmp_path / "evidence.json"
    source.write_text(json.dumps(data), encoding="utf-8")
    out = tmp_path / "out"
    code = update_models.main(
        ["--refresh", str(source), "--out", str(out), "--repo", str(repo), *extra]
    )
    result = out / "refresh-result.json"
    return code, out, json.loads(result.read_text()) if result.exists() else None


def test_only_current_score_cells_change(tmp_path):
    repo, page = checkout(tmp_path)
    code, out, result = run(tmp_path, repo, evidence(rows()))
    assert code == 0 and result["status"] == "complete"
    assert page.read_text() == PAGE
    git(repo, "apply", str(out / "refresh.patch"))
    expected = PAGE.replace(
        "| **Tier 1** | 50 | 60.0 | 40.0 |",
        "| **Tier 1** | 51 (v2.0) | 61.5 (v2.0) | n/a (v2.0) |",
    ).replace("| 40 (v1.1) | 30.0 | n/a |", "| 41 (v2.0) | 31.0 (v2.0) | 21.0 (v2.0) |")
    assert page.read_text() == expected
    assert result["schema"] == "model-refresh-result/1"
    assert result["edition"] == "v2.0" and result["read"] == "2030-01-01"
    assert re.fullmatch(r"[0-9a-f]{40}", result["base_commit"])
    assert [r["name"] for r in result["rows"]] == ["Alpha (Max)", "Beta (0902)"]
    assert set(result["rows"][0]) == {
        "name",
        "written",
        "reason",
        "edition",
        "effort",
        "effort_labelled",
        "link",
        "scores",
        "price_per_million",
    }
    # Terminal-Bench 4.1 is reported and never written.
    assert result["rows"][0]["scores"]["terminal_bench_4_1"] == 77.7
    assert "77.7" not in page.read_text()
    assert [r["effort_labelled"] for r in result["rows"]] == [True, False]
    # `subscription` against n/a is no difference; a number against n/a is one.
    assert result["price_differences"] == [
        {
            "name": "Beta (0902)",
            "field": "cached_input",
            "page": "n/a",
            "evidence": 0.02,
        }
    ]
    stale = [entry["text"] for entry in result["stale_text"]]
    assert "| **Tier 1** | top | Alpha | 50 |" in stale
    assert "### 2a. Scoreboard, v1.0" in stale
    assert not any(line.startswith("| Old ") for line in stale)
    # A second run on the refreshed page changes nothing.
    code, out, result = run(tmp_path, repo, evidence(rows()))
    assert code == 0 and (out / "refresh.patch").read_text() == ""


@pytest.mark.parametrize(
    ("found", "reason"),
    [
        ([row("Alpha (Max)", effort="low"), rows()[1]], "effort_mismatch"),
        ([rows()[0]], "missing_from_evidence"),
        ([*rows(), row("Gamma")], "no_current_row"),
        ([rows()[0], unreadable("Beta (0902)")], "unreadable"),
        ([rows()[0], row("Beta (0902)", edition="v2.1")], None),
    ],
)
def test_incomplete_runs_patch_the_usable_rows_only(tmp_path, found, reason):
    repo, page = checkout(tmp_path)
    code, out, result = run(tmp_path, repo, evidence(found, complete=True))
    assert code == 3 and result["status"] == "incomplete"
    if reason:
        assert reason in [r["reason"] for r in result["rows"]]
    else:
        assert result["edition"] is None
    git(repo, "apply", str(out / "refresh.patch"))
    text = page.read_text()
    assert "| Old | X | Removed | 10 | 11.0 | 12.0 |" in text
    if reason == "unreadable":
        assert "| 40 (v1.1) | 30.0 | n/a |" in text
    if reason == "effort_mismatch":
        assert "| Alpha (Max) [a] | X | **Tier 1** | 50 | 60.0 | 40.0 |" in text


def test_a_changed_price_is_listed_for_an_unwritten_row(tmp_path):
    repo, _ = checkout(tmp_path)
    alpha = row("Alpha (Max)", effort="low")
    alpha["price_per_million"]["output"] = 12.0
    code, _, result = run(tmp_path, repo, evidence([alpha, rows()[1]]))
    assert code == 3
    assert {
        "name": "Alpha (Max)",
        "field": "output",
        "page": "$10.00",
        "evidence": 12.0,
    } in result["price_differences"]


def bad(change):
    data = evidence(rows())
    change(data)
    return data


@pytest.mark.parametrize(
    "data",
    [
        bad(lambda d: d.update(schema="other/1")),
        bad(lambda d: d["rows"].append(d["rows"][0])),
        bad(lambda d: d["rows"][0]["scores"].update(hle_diamond="61")),
        bad(lambda d: d["rows"][0]["scores"].pop("terminal_bench_4_1")),
        bad(lambda d: d["rows"][0].update(lookup={"outcome": "unreadable"})),
    ],
)
def test_bad_evidence_writes_nothing(tmp_path, data):
    repo, _ = checkout(tmp_path)
    code, out, _ = run(tmp_path, repo, data)
    assert code == 1 and not out.exists()


@pytest.mark.parametrize(
    "extra", [["--decisions", "d.json"], ["--extras", "e.json"], ["--unknown"]]
)
def test_refused_arguments_write_nothing(tmp_path, extra):
    repo, _ = checkout(tmp_path)
    code, out, _ = run(tmp_path, repo, evidence(rows()), *extra)
    assert code == 1 and not out.exists()


def test_missing_page_or_checkout_writes_nothing(tmp_path):
    repo, page = checkout(tmp_path)
    page.unlink()
    assert run(tmp_path, repo, evidence(rows()))[0] == 1
    assert run(tmp_path, tmp_path, evidence(rows()))[0] == 1
    assert not (tmp_path / "out").exists()


def test_the_real_page_round_trips(tmp_path):
    """A layout change on the real page fails here before the next release."""
    text = (REPO_ROOT / update_models.PAGE).read_text(encoding="utf-8")
    found = page_evidence(text, "v9.9")
    repo, page = checkout(tmp_path, text)
    code, out, result = run(tmp_path, repo, evidence(found))
    assert code == 0, result["rows"]
    git(repo, "apply", str(out / "refresh.patch"))
    assert page.read_text() != text
    code, out, _ = run(tmp_path, repo, evidence(found))
    assert code == 0 and (out / "refresh.patch").read_text() == ""


def page_evidence(text, edition):
    """Refresh evidence that restates every current row of the page on `edition`."""
    lines = text.split("\n")
    header = next(n for n, line in enumerate(lines) if line.startswith("| Model |"))
    columns = update_models._cells(lines[header])
    found = []
    for line in lines[header + 2 :]:
        if not line.startswith("|"):
            break
        cells = dict(zip(columns, update_models._cells(line)))
        if "Removed" in cells["Status"]:
            continue
        name = update_models.FOOTNOTE.sub("", cells["Model"]).strip()
        label = re.search(r"\((\w+)\)$", name)
        scores = []
        for key, value in cells.items():
            if key.startswith(("Intelligence", "HLE", "Terminal")):
                value = value.split(" (")[0]
                scores.append(value if value == "n/a" else float(value))
        found.append(
            row(
                name,
                (*scores, "n/a"),
                effort=label[1].lower() if label else "max",
                edition=edition,
            )
        )
    return found


# --- decisions: input, and the replay of pull request 1654 ----------------------

FIXTURES = Path(__file__).parent / "fixtures" / "model_decisions"
SKILL = "src/superclaude/skills/ccsession-tag"
TIERS = "src/superclaude/cli/review/data/review-tiers.default.json"
AGENTS = "src/superclaude/agents"
PINS = "tests/agents/test_agent_frontmatter_policy.py"
DAY = "2030-01-02"
COPIED = (
    ".github/branch-roles.conf",
    "src/superclaude",
    "tests/review",
    "tests/unit",
    "tests/agents",
    "tests/cli/eval",
    "docs/testing",
    "docs/reference",
    "docs/getting-started",
    "docs/swarm",
    ".dev/designs/spec-task-eval-framework",
)


def fixture(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def checkout_files(root):
    """The files to copy, as the checkout stands: a renamed seat file is listed once.

    The updater renames a seat file and stages nothing, so git still lists the old one.
    It is left out only when the tier file shows the same rename. Any other missing
    file stays listed, and copying it fails.
    """

    def git_text(*args):
        return subprocess.run(
            ["git", "-C", str(root), *args], check=True, capture_output=True, text=True
        ).stdout

    def listed(*flags):
        shown = git_text("ls-files", "-z", *flags, "--", *COPIED)
        return [name for name in shown.split("\0") if name]

    files = listed("--cached", "--others", "--exclude-standard")
    gone = set(listed("--deleted"))
    seat = f"{AGENTS}/decide-seat-"
    if not any(name.startswith(seat) for name in gone):
        return files
    # A replacement keeps the model's place in the tier file's name list.
    was, now = (
        list(json.loads(text)["names"])
        for text in (git_text("show", f":{TIERS}"), read(root, TIERS))
    )
    seat_agent = update_models._decide_rules(REPO_ROOT)[2]
    for old, new in zip(was, now):
        source = f"{AGENTS}/{seat_agent(old)}.md"
        target = root / AGENTS / f"{seat_agent(new)}.md"
        if old in now or new in was or source not in gone or not target.is_file():
            continue
        # The updater rewrites a seat's header lines and keeps its body.
        body = git_text("show", f":{source}").partition("\n---\n")[2]
        if target.read_text(encoding="utf-8").partition("\n---\n")[2] == body:
            files.remove(source)
    return files


@pytest.fixture(scope="module")
def copied(tmp_path_factory):
    """The files the updater reads and edits, as one committed git checkout."""
    repo = tmp_path_factory.mktemp("copied") / "repo"
    for name in checkout_files(REPO_ROOT):
        target = repo / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO_ROOT / name, target)
    # An upgrade that nobody has finished by hand leaves the version pins behind.
    version = json.loads(read(repo, TIERS))["version"]
    for name, pin in (
        (ROLES, '"tiers_version": "'),
        (HANDOFF_TEST, '["version"] == "'),
    ):
        text = re.sub(re.escape(pin) + r"[0-9.]+", pin + version, read(repo, name))
        (repo / name).write_text(text, encoding="utf-8")
    git(repo, "init", "-q")
    git(repo, "add", "-A")
    git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "base")
    for branch in ("master", "integration"):
        git(repo, "update-ref", f"refs/remotes/origin/{branch}", "HEAD")
    return repo


@pytest.fixture
def full(copied, tmp_path, monkeypatch):
    """A fresh copy of `copied`; the test run and the record rebuild are replaced."""
    repo = tmp_path / "repo"
    shutil.copytree(copied, repo)
    monkeypatch.setattr(update_models, "run_tests", lambda *args: [])
    monkeypatch.setattr(update_models, "regenerate", lambda *args: None)
    return repo


REGENERATE = update_models.regenerate


@pytest.fixture
def real(full, monkeypatch):
    """`full` with the panel records really rebuilt, as the replays need."""
    monkeypatch.setattr(update_models, "regenerate", REGENERATE)
    return full


def read(repo, name):
    return (repo / name).read_text(encoding="utf-8")


def seat_checkout(tmp_path):
    """A committed tier file that names two models, and the seat file of each."""
    repo = tmp_path / "repo"
    old, kept = (f"{AGENTS}/decide-seat-{name}.md" for name in ("old", "kept"))
    files = {
        TIERS: json.dumps({"names": {"old": "Old", "kept": "Kept"}}),
        old: "---\nname: decide-seat-old\n---\nbody\n",
        kept: "---\nname: decide-seat-kept\n---\nbody\n",
    }
    for name, text in files.items():
        (repo / name).parent.mkdir(parents=True, exist_ok=True)
        (repo / name).write_text(text, encoding="utf-8")
    git(repo, "init", "-q")
    git(repo, "add", "-A")
    git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "base")
    return repo, old, f"{AGENTS}/decide-seat-new.md", kept


def rename_model(repo):
    names = {"new": "New", "kept": "Kept"}
    (repo / TIERS).write_text(json.dumps({"names": names}), encoding="utf-8")


def test_the_copy_follows_an_unstaged_seat_rename(tmp_path):
    repo, old, new, kept = seat_checkout(tmp_path)
    rename_model(repo)
    (repo / old).rename(repo / new)
    assert sorted(checkout_files(repo)) == sorted([TIERS, new, kept])


@pytest.mark.parametrize(
    ("replaced", "body"),
    [(False, "body"), (True, "another body")],
    ids=["unrelated-new-seat", "body-not-kept"],
)
def test_the_copy_keeps_a_missing_seat_that_was_not_renamed(tmp_path, replaced, body):
    repo, old, new, kept = seat_checkout(tmp_path)
    if replaced:
        rename_model(repo)
    (repo / old).unlink()
    (repo / new).write_text(f"---\nname: x\n---\n{body}\n", encoding="utf-8")
    # Still listed, so copying the checkout fails on it.
    assert sorted(checkout_files(repo)) == sorted([TIERS, old, new, kept])


def test_the_copy_keeps_any_other_missing_file(tmp_path):
    repo, old, new, kept = seat_checkout(tmp_path)
    rename_model(repo)
    (repo / old).rename(repo / new)
    (repo / kept).unlink()
    assert sorted(checkout_files(repo)) == sorted([TIERS, new, kept])


def tier_models(repo, tier):
    return json.loads(read(repo, TIERS))["aliases"][tier]["models"]


def tier1a_pair(repo):
    """Tier 1a's Opus and Sonnet; another family may sit between them."""
    listed = tier_models(repo, "tier1a")
    return [
        next(m for m in listed if m.startswith(f"claude-{family}-"))
        for family in ("opus", "sonnet")
    ]


def bumped(repo):
    """The version the next change of the tier file gets."""
    major, minor, _ = json.loads(read(repo, TIERS))["version"].split(".")
    return f"{major}.{int(minor) + 1}.0"


def place(tier, before, new, old, **extra):
    after = [new.get(model, model) for model in before]
    return {
        "tier": tier,
        "index": after.index(new[old]),
        "before": before,
        "after": after,
        "tier_window": 850000,
        "slot_window": "preserve",
        **extra,
    }


def replacement(old, new, placements, group, edition, **evidence):
    record = fixture("replace-pair.json")["results"][0]
    record.update(
        candidate_id=f"gateway-model:{new}",
        upstream_id=new,
        group=group,
        predecessor=old,
        placements=placements,
    )
    record["availability"].update(requested_id=new, served_id=new)
    record["evidence"].update(
        edition=edition,
        predecessor_edition=edition,
        source=f"synthetic:{new}",
        **evidence,
    )
    return record


def decide(tmp_path, repo, records, *extra, name="decisions.json"):
    source = tmp_path / name
    source.write_text(
        json.dumps({"schema": "model-decisions/1", "results": records}),
        encoding="utf-8",
    )
    out = tmp_path / "out"
    code = update_models.main(
        ["--decisions", str(source), "--out", str(out), "--repo", str(repo)]
        + ["--date", DAY, *extra]
    )
    result = out / "result.json"
    return code, out, json.loads(result.read_text()) if result.exists() else None


def page_edition(repo):
    header = re.search(
        r"Intelligence \((v[0-9.]+)\) \| Price range", read(repo, update_models.PAGE)
    )
    return header[1]


def page_row(repo, name):
    """The cells of the first scoreboard row whose Model cell starts with `name`."""
    for line in read(repo, update_models.PAGE).split("\n"):
        if re.match(rf"\| {re.escape(name)}(?: \(\w+\))?(?: \[\w+\])? \|", line):
            return update_models._cells(line)
    raise AssertionError(f"no row for {name}")


def pair_1654(repo):
    """Two made-up successors of today's Tier 1a models, decided as one group."""
    opus, sonnet = tier1a_pair(repo)
    new = {m: f"{m.rsplit('-', 2)[0]}-9-9" for m in (opus, sonnet)}
    group = [f"gateway-model:{m}" for m in new.values()]
    records = []
    for old, tiers in ((opus, ["tier1a"]), (sonnet, ["tier1a", "tier1b"])):
        placements = [place(t, tier_models(repo, t), new, old) for t in tiers]
        records.append(
            replacement(old, new[old], placements, group, page_edition(repo))
        )
    return opus, sonnet, new, records


def test_replay_of_pull_request_1654(real, tmp_path):
    full = real
    opus, sonnet, new, records = pair_1654(full)
    names = json.loads(read(full, TIERS))["names"]
    before_1a = tier_models(full, "tier1a")
    before_1b = tier_models(full, "tier1b")
    before_rows = {m: page_row(full, names[m]) for m in (opus, sonnet)}
    picker = json.loads(read(full, f"{SKILL}/ccsession-models.json"))["picker"]
    settings = read(full, "src/superclaude/cli/user_settings_defaults.json")
    code, out, result = decide(tmp_path, full, records)
    # tier order first: the same places in both tiers
    assert tier_models(full, "tier1a") == [new.get(m, m) for m in before_1a]
    assert tier_models(full, "tier1b") == [new.get(m, m) for m in before_1b]
    assert new[sonnet] in tier_models(full, "tier5a")
    page = read(full, update_models.PAGE)
    cell = next(x for x in page.split("\n") if x.startswith("| **Tier 1a** |"))
    assert -1 < cell.find(f"`{new[opus]}`") < cell.find(f"`{new[sonnet]}`")
    assert code == 0, result["records"]
    # profile, picker, fallback names
    data = json.loads(read(full, f"{SKILL}/ccsession-models.json"))
    assert data["profiles"]["claude"]["model"] == f"{new[opus]}[1m]"
    assert data["picker"]["show"] == [new.get(m, m) for m in picker["show"]]
    assert read(full, "src/superclaude/cli/user_settings_defaults.json") == settings
    # old rows stay, marked removed, numbers untouched
    for old in (opus, sonnet):
        row = page_row(full, names[old])
        assert row[2].startswith(f"Removed {DAY} (replaced by ")
        assert row[:2] + row[3:] == before_rows[old][:2] + before_rows[old][3:]
    # the seat file follows; a Claude seat keeps its tier id
    seat = full / AGENTS / f"decide-seat-{new[sonnet]}.md"
    assert not (full / AGENTS / f"decide-seat-{sonnet}.md").exists()
    text = seat.read_text(encoding="utf-8")
    assert f"name: decide-seat-{new[sonnet]}\n" in text
    assert "model: claude-gw-tier1b\n" in text
    assert not (full / AGENTS / f"decide-seat-{new[opus]}.md").exists()
    # the pin list is a person's job
    assert result["status"] == "needs_person"
    assert any(item["file"] == PINS for item in result["checklist"])


@pytest.mark.parametrize(
    "change",
    [
        lambda r: r[0].update(candidate_id=r[1]["candidate_id"]),
        lambda r: r[0].update(candidate_id="gateway-model:other"),
        lambda r: r[0].update(upstream_id="m[1m]", candidate_id="gateway-model:m[1m]"),
        lambda r: r[0].update(
            upstream_id="claude-gw-tier1a",
            candidate_id="gateway-model:claude-gw-tier1a",
        ),
        lambda r: r[0].update(upstream_id="m\n", candidate_id="gateway-model:m\n"),
        lambda r: r.append(dict(r[0])),
        lambda r: r[0]["evidence"].update(source="a | b"),
        lambda r: r[0]["evidence"].update(source="a `b`"),
        lambda r: r[0]["evidence"]["scores"].update(hle_diamond="61"),
        lambda r: r[0].pop("open_questions"),
        lambda r: r[0].update(placements=[]),
    ],
)
def test_bad_decisions_write_nothing(tmp_path, change):
    repo, _ = checkout(tmp_path)
    records = fixture("replace-pair.json")["results"]
    change(records)
    code, out, _ = decide(tmp_path, repo, records)
    assert code == 1 and not out.exists()


def test_wrong_schema_link_checkout_and_mixed_modes_exit_1(tmp_path):
    repo, page = checkout(tmp_path)
    source = tmp_path / "d.json"
    source.write_text(json.dumps({"schema": "other/1", "results": []}))
    out = tmp_path / "out"
    args = ["--decisions", str(source), "--out", str(out), "--repo"]
    assert update_models.main([*args, str(repo)]) == 1
    records = fixture("retry.json")["results"]
    assert decide(tmp_path, tmp_path, records)[0] == 1
    assert update_models.main([*args, str(repo), "--refresh", str(source)]) == 1
    outside = tmp_path / "outside.md"
    outside.write_text("x")
    page.unlink()
    page.symlink_to(outside)
    assert decide(tmp_path, repo, records)[0] == 1
    assert not out.exists() and outside.read_text() == "x"


@pytest.mark.parametrize("name", ["held.json", "retry.json"])
def test_records_that_are_not_actionable_change_nothing(tmp_path, name):
    repo, page = checkout(tmp_path)
    before = page.read_text()
    records = fixture(name)["results"]
    source = tmp_path / "d.json"
    source.write_text(
        json.dumps({"schema": "model-decisions/1", "results": records, "carried": [1]})
    )
    out = tmp_path / "out"
    code = update_models.main(
        ["--decisions", str(source), "--out", str(out), "--repo", str(repo)]
    )
    result = json.loads((out / "result.json").read_text())
    assert code == 0 and page.read_text() == before
    assert [r["status"] for r in result["records"]] == ["passed_through"] * len(records)


@pytest.mark.parametrize(
    ("change", "reason"),
    [
        (lambda r: r[0]["availability"].update(served_id="other-1"), "availability"),
        (lambda r: r[0]["availability"].update(outcome="refused"), "availability"),
        (lambda r: r[0]["placements"][0]["after"].reverse(), "order_changed"),
        (lambda r: r[1]["placements"][0].update(index=0), "order_changed"),
    ],
)
def test_a_held_member_holds_its_group(tmp_path, change, reason):
    repo, page = checkout(tmp_path)
    before = page.read_text()
    records = fixture("replace-pair.json")["results"]
    change(records)
    code, _, result = decide(tmp_path, repo, records)
    assert code == 3 and page.read_text() == before
    assert {(r["status"], r["reason"]) for r in result["records"]} == {("held", reason)}


# --- decisions: picker data, fallback block and effort settings -----------------

PICKER = f"{SKILL}/ccsession-models.json"
SETTINGS = "src/superclaude/cli/user_settings_defaults.json"
EXTRAS_SCHEMA = "model-update-extras/1"


def snapshot(repo):
    return {
        str(p.relative_to(repo)): p.read_bytes()
        for p in repo.rglob("*")
        if p.is_file() and ".git" not in p.parts
    }


def commit(repo, name, text):
    (repo / name).write_text(text, encoding="utf-8")
    git(repo, "add", name)
    git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "edit")


def extras_file(tmp_path, models):
    path = tmp_path / "extras.json"
    path.write_text(json.dumps({"schema": EXTRAS_SCHEMA, "models": models}))
    return ["--extras", str(path)]


def page_tier(repo, tier):
    cell = next(
        line
        for line in read(repo, update_models.PAGE).split("\n")
        if line.startswith(f"| **Tier {tier[4:]}** |")
    ).split("|")[3]
    return re.findall(r"\(`([^`]+)`", cell)


def top_model(repo):
    """The Tier 0 model the tests replace, chosen by what it is and not by its place:
    not a Claude model, with its own effort entry."""
    entries = json.loads(read(repo, SETTINGS))["modelSettings"]
    return next(
        model
        for model in page_tier(repo, "tier0")
        if not model.startswith("claude-") and model in entries
    )


def unused_successor(repo, old):
    """A made-up newer id that the tier page does not name anywhere."""
    page = read(repo, update_models.PAGE)
    family = old.rsplit("-", 2)[0]
    return next(
        new
        for new in (f"{family}-9.{minor}-astra" for minor in range(9, 100))
        if f"`{new}`" not in page
    )


def successor_name(repo, old, new):
    """The page name of a made-up successor: the old name with its version."""
    return update_models.VERSION.sub(new.split("-")[-2], on_page(repo, old), count=1)


def astra(repo, **evidence):
    """A made-up successor of the top model."""
    old = top_model(repo)
    new = unused_successor(repo, old)
    before = page_tier(repo, "tier0")
    record = replacement(
        old,
        new,
        [place("tier0", before, {old: new}, old)],
        [f"gateway-model:{new}"],
        page_edition(repo),
        **evidence,
    )
    record["settings"]["effort"] = "xhigh"
    return old, new, record


def addition(repo, index, new="example-nova-1", **evidence):
    """A model added to Tier 0 at `index`, made up unless named."""
    before = page_tier(repo, "tier0")
    record = fixture("add-ranked-insertion.json")["results"][0]
    record.update(
        candidate_id=f"gateway-model:{new}",
        upstream_id=new,
        group=[f"gateway-model:{new}"],
    )
    record["availability"].update(requested_id=new, served_id=new)
    record["placements"] = [
        {
            "tier": "tier0",
            "index": index,
            "before": before,
            "after": [*before[:index], new, *before[index:]],
            "tier_window": 850000,
            "slot_window": "tier_default",
        }
    ]
    record["evidence"].update(edition=page_edition(repo), **evidence)
    return new, record


def nova_extras(**changes):
    values = {
        "display_name": "Example Nova 1",
        "provider": "Example",
        "class": "gpt",
        "picker_after": None,
        "slots": {"tier0": "T0Model03"},
        **changes,
    }
    return {k: v for k, v in values.items() if v != "drop"}


def version_of(text):
    return update_models.models._version_key(json.loads(text)["version"])


def test_the_made_up_successor_survives_a_new_order_and_a_taken_name(full, tmp_path):
    old, first, record = astra(full)
    assert decide(tmp_path, full, [record])[0] == 0
    top, second, _ = astra(full)
    assert top == first and second not in (old, first)
    tier0_second(full)
    assert astra(full)[:2] == (top, second)


def test_a_model_cannot_replace_itself(full, tmp_path):
    record = astra(full)[2]
    old = record["predecessor"]
    record.update(candidate_id=f"gateway-model:{old}", upstream_id=old)
    record["group"] = [f"gateway-model:{old}"]
    record["availability"].update(requested_id=old, served_id=old)
    for placement in record["placements"]:
        placement["after"] = placement["before"]
    before = snapshot(full)
    code, out, result = decide(tmp_path, full, [record])
    assert (code, out.exists()) == (1, False), result and result["records"]
    assert snapshot(full) == before


def test_a_replacement_updates_picker_fallback_and_effort(full, tmp_path):
    old, new, record = astra(full)
    before = json.loads(read(full, PICKER))
    entries = json.loads(read(full, SETTINGS))["modelSettings"]
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0, result["records"]
    data = json.loads(read(full, PICKER))
    for key in ("show", "one_million_context"):
        assert data["picker"][key] == [
            new if m == old else m for m in before["picker"][key]
        ]
    name = data["picker"]["display_overrides"][new]
    assert new.split("-")[-2] in name
    assert old not in data["picker"]["display_overrides"]
    after = json.loads(read(full, SETTINGS))["modelSettings"]
    assert after[new] == after[old] == entries[old]
    for branch in ("master", "integration"):
        assert version_of(read(full, PICKER)) > version_of(
            update_models._ref_text(full, f"origin/{branch}", PICKER)[1]
        )
    assert result["records"][0]["sources"]["display_name"] == "derived"


def test_a_claude_replacement_keeps_1m_and_swaps_the_fallback(full, tmp_path):
    opus, _, new, records = pair_1654(full)
    original = read(full, f"{SKILL}/models.py")
    code, _, result = decide(tmp_path, full, records)
    assert code == 0, result["records"]
    profile = json.loads(read(full, PICKER))["profiles"]["claude"]
    assert profile["model"] == f"{new[opus]}[1m]"
    assert profile["label"] == "Opus 9.9 and 1M context"
    reader = read(full, f"{SKILL}/models.py")
    block = reader[reader.index("\n_MINIMAL = {") :].split("\n}\n")[0]
    assert f'"{new[opus]}[1m]"' in block and f'"{opus}' not in block

    def outside(text):
        return (
            text[: text.index("\n_MINIMAL = {")]
            + text[text.index("\n}\n", text.index("\n_MINIMAL = {")) :]
        )

    assert outside(reader) == outside(original), "only the fallback block changes"


def test_a_newer_released_version_is_beaten(full, tmp_path):
    text = read(full, PICKER)
    version = json.loads(text)["version"]
    commit(full, PICKER, text.replace(version, "2031-05-05.7"))
    git(full, "update-ref", "refs/remotes/origin/master", "HEAD")
    commit(full, PICKER, text)
    code, _, result = decide(tmp_path, full, [astra(full)[2]])
    assert code == 0, result["records"]
    assert json.loads(read(full, PICKER))["version"] == "2031-05-05.8"


@pytest.mark.parametrize(("index", "place_at"), [(0, None), (1, 2), (2, -1)])
def test_an_addition_gets_an_optional_slot_and_a_picker_place(
    full, tmp_path, index, place_at
):
    new, record = addition(full, index)
    before = json.loads(read(full, PICKER))
    after = None if place_at is None else before["picker"]["show"][place_at]
    code, _, result = decide(
        tmp_path,
        full,
        [record],
        *extras_file(tmp_path, {new: nova_extras(picker_after=after)}),
    )
    assert code == 0, result["records"]
    data = json.loads(read(full, PICKER))
    slots = before["tiers"]["tier0"]["models_env"]
    assert data["tiers"]["tier0"]["models_env"] == slots
    assert data["tiers"]["tier0"]["order_env"] == [
        *slots[:index],
        "T0Model03",
        *slots[index:],
    ]
    show = before["picker"]["show"]
    at = 0 if after is None else show.index(after) + 1
    assert data["picker"]["show"] == [*show[:at], new, *show[at:]]
    assert result["records"][0]["sources"]["display_name"] == "extras"
    assert result["records"][0]["sources"]["slots"] == "extras"


def hold(tmp_path, repo, records, *extra):
    before = snapshot(repo)
    code, _, result = decide(tmp_path, repo, records, *extra)
    assert code == 3 and snapshot(repo) == before, result["records"]
    assert {r["status"] for r in result["records"]} == {"held"}
    return result["records"][0]["reason"]


@pytest.mark.parametrize("branch", ["master", "integration"])
def test_a_missing_reference_holds(full, tmp_path, branch):
    git(full, "update-ref", "-d", f"refs/remotes/origin/{branch}")
    assert hold(tmp_path, full, [astra(full)[2]]) == "version_reference_missing"


def test_an_uncommitted_target_holds(full, tmp_path):
    (full / SETTINGS).write_text(read(full, SETTINGS) + "\n")
    assert hold(tmp_path, full, [astra(full)[2]]) == "dirty_target"


def test_a_half_written_tree_holds(full, tmp_path):
    old, new, record = astra(full)
    data = json.loads(read(full, SETTINGS))
    data["modelSettings"][new] = data["modelSettings"][old]
    commit(full, SETTINGS, update_models._json_text(data))
    assert hold(tmp_path, full, [record]) == "partial_state"


def test_a_small_window_holds(full, tmp_path):
    record = astra(full, context_window_tokens=500000)[2]
    assert hold(tmp_path, full, [record]) == "window_below_1m"


def test_a_different_effort_holds(full, tmp_path):
    record = astra(full)[2]
    record["settings"]["effort"] = "low"
    assert hold(tmp_path, full, [record]) == "effort_conflict"


@pytest.mark.parametrize(
    "slot", ["T1Model03", "T0Model01", "t0model03", "ANTHROPIC_MODEL"]
)
def test_a_bad_slot_name_holds(full, tmp_path, slot):
    new, record = addition(full, 1)
    values = {new: nova_extras(slots={"tier0": slot})}
    reason = hold(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert reason == "slot_invalid"


@pytest.mark.parametrize(
    ("key", "reason"),
    [
        ("display_name", "missing_field:display_name"),
        ("provider", "missing_field:provider"),
        ("class", "missing_field:class"),
        ("picker_after", "missing_field:picker_after"),
        ("slots", "missing_field:slot"),
    ],
)
def test_an_addition_lacking_a_value_holds(full, tmp_path, key, reason):
    new, record = addition(full, 1)
    values = {new: nova_extras(**{key: "drop"})}
    assert hold(tmp_path, full, [record], *extras_file(tmp_path, values)) == reason


@pytest.mark.parametrize(
    "models_value",
    [
        {"example-nova-1": {"colour": "red"}},
        {"some-other-model": {}},
        {"example-nova-1": {"display_name": "a | b"}},
    ],
)
def test_bad_extras_write_nothing(full, tmp_path, models_value):
    _, record = addition(full, 1)
    before = snapshot(full)
    code, out, _ = decide(
        tmp_path, full, [record], *extras_file(tmp_path, models_value)
    )
    assert code == 1 and not out.exists() and snapshot(full) == before


def test_a_second_run_changes_nothing(full, tmp_path):
    record = astra(full)[2]
    assert decide(tmp_path, full, [record])[0] == 0
    before = snapshot(full)
    code, _, result = decide(tmp_path, full, [record], "--date", "2031-01-01")
    assert code == 0 and snapshot(full) == before
    assert result["records"][0]["status"] == "already_applied"


def listed_model(repo):
    """A model the picker already lists, with an effort entry, not in Tier 0."""
    entries = json.loads(read(repo, SETTINGS))["modelSettings"]
    show = json.loads(read(repo, PICKER))["picker"]["show"]
    tier0 = page_tier(repo, "tier0")
    model = next(m for m in show if m in entries and m not in tier0)
    return model, entries[model]["effortLevel"]


def listed_addition(repo, index=1):
    model, effort = listed_model(repo)
    _, record = addition(repo, index, new=model)
    record["settings"]["effort"] = effort
    return model, record


@pytest.mark.parametrize("positions", [(2, 1), (1, 2)])
def test_two_additions_to_one_tier_keep_their_places(full, tmp_path, positions):
    before = page_tier(full, "tier0")
    slots = json.loads(read(full, PICKER))["tiers"]["tier0"]["models_env"]
    records, values, after = two_additions(full, positions)
    code, _, result = decide(tmp_path, full, records, *extras_file(tmp_path, values))
    assert code == 0, result["records"]
    order = json.loads(read(full, PICKER))["tiers"]["tier0"]["order_env"]
    named = {values[m]["slots"]["tier0"]: m for m in values}
    named.update(zip(slots, before))
    assert [named[slot] for slot in order] == after


def two_additions(repo, positions):
    before = page_tier(repo, "tier0")
    new = dict(zip(("example-nova-1", "example-nova-2"), positions))
    after = list(before)
    for model, index in sorted(new.items(), key=lambda item: item[1]):
        after.insert(index, model)
    records, values = [], {}
    for number, (model, index) in enumerate(new.items(), 1):
        _, record = addition(repo, 0, new=model)
        record["group"] = [f"gateway-model:{m}" for m in new]
        record["placements"][0].update(index=index, after=after)
        records.append(record)
        values[model] = nova_extras(slots={"tier0": f"T0Model1{number}"})
    return records, values, after


def test_a_listed_model_with_a_taken_slot_holds(full, tmp_path):
    model, record = listed_addition(full, 0)
    values = {model: nova_extras(slots={"tier0": "T0Model01"})}
    reason = hold(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert reason == "slot_invalid"


def test_a_slot_already_added_for_another_model_holds(full, tmp_path):
    first, record = addition(full, 1)
    values = {first: nova_extras()}
    assert decide(tmp_path, full, [record], *extras_file(tmp_path, values))[0] == 0
    git(full, "add", "-A")
    git(full, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "added")
    model, record = listed_addition(full)
    values = {model: nova_extras()}
    reason = hold(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert reason == "slot_invalid"


def test_a_listed_model_needs_its_display_name(full, tmp_path):
    model, record = listed_addition(full)
    values = {model: nova_extras(display_name="drop")}
    reason = hold(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert reason == "missing_field:display_name"


def test_a_listed_model_is_added_once_at_the_supplied_place(full, tmp_path):
    model, record = listed_addition(full)
    values = {model: nova_extras()}
    code, _, result = decide(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert code == 0, result["records"]
    picker = json.loads(read(full, PICKER))["picker"]
    assert picker["show"][0] == model and picker["show"].count(model) == 1
    assert picker["one_million_context"].count(model) == 1


@pytest.mark.parametrize("case", ["one", "listed", "two"])
def test_a_second_run_of_an_addition_changes_nothing(full, tmp_path, case):
    if case == "two":
        records, values, _ = two_additions(full, (1, 2))
    else:
        model, record = addition(full, 1) if case == "one" else listed_addition(full)
        records, values = [record], {model: nova_extras()}
    extra = extras_file(tmp_path, values)
    assert decide(tmp_path, full, records, *extra)[0] == 0
    before = snapshot(full)
    later = ("--date", "2031-01-01")
    code, _, result = decide(tmp_path, full, records, *extra, *later)
    assert code == 0, result["records"]
    assert snapshot(full) == before
    assert {r["status"] for r in result["records"]} == {"already_applied"}


def test_a_picker_written_ahead_of_the_settings_holds(full, tmp_path):
    new, record = addition(full, 1)
    record["settings"]["effort"] = "low"
    extra = extras_file(tmp_path, {new: nova_extras()})
    original = read(full, SETTINGS)
    assert decide(tmp_path, full, [record], *extra)[0] == 0
    git(full, "add", "-A")
    git(full, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "added")
    commit(full, SETTINGS, original)
    assert hold(tmp_path, full, [record], *extra) == "partial_state"


def test_a_name_inside_a_longer_name_is_not_an_earlier_write(full, tmp_path):
    old, new, record = astra(full)
    short = new.removesuffix("-astra")
    settings = json.loads(read(full, SETTINGS))
    settings["modelSettings"][f"{short}-longer"] = {"effortLevel": "high"}
    commit(full, SETTINGS, update_models._json_text(settings))
    record.update(
        candidate_id=f"gateway-model:{short}",
        upstream_id=short,
        group=[f"gateway-model:{short}"],
    )
    record["availability"].update(requested_id=short, served_id=short)
    record["placements"][0]["after"] = [
        short if m == new else m for m in record["placements"][0]["after"]
    ]
    values = {short: {"display_name": "Example Short"}}
    code, _, result = decide(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert code == 0, result["records"]


@pytest.mark.parametrize(
    "change",
    [
        lambda r: r["evidence"].update(context_window_tokens=None),
        lambda r: r["evidence"].update(context_window_tokens="1000000"),
        lambda r: r["settings"].update(effort=None),
        lambda r: r["evidence"].update(predecessor_price_per_million=None),
        lambda r: r["evidence"].update(predecessor_price_per_million={"input": "4"}),
        lambda r: r["evidence"].update(predecessor_scores=[]),
        lambda r: r["evidence"].update(price_increase="yes"),
        lambda r: r["evidence"].update(price_increase=1),
        lambda r: r["evidence"].update(effort=None),
        lambda r: r["evidence"].update(read="2027\nstray"),
        lambda r: r["evidence"].update(edition=["v9"], predecessor_edition=["v9"]),
    ],
)
def test_a_value_of_the_wrong_type_is_bad_input(full, tmp_path, change):
    record = astra(full)[2]
    change(record)
    before = snapshot(full)
    code, out, _ = decide(tmp_path, full, [record])
    assert code == 1 and not out.exists() and snapshot(full) == before


# --- decisions: review tier data and current-name pages --------------------------

ROLES = "src/superclaude/cli/review/data/handoff-roles.default.json"
HANDOFF_TEST = "tests/review/test_review_handoff_template.py"
FROZEN = (
    "review-tiers.frozen-1.0.0.json",
    "review-panel.default.frozen.json",
    "panel-golden-default-live7.json",
)


def swap_record(repo, old, new, tiers, **evidence):
    """A replacement of `old` by `new` in the named review tiers."""
    placements = [place(t, tier_models(repo, t), {old: new}, old) for t in tiers]
    return replacement(
        old,
        new,
        placements,
        [f"gateway-model:{new}"],
        page_edition(repo),
        **evidence,
    )


def change_of(record, old_name, name, **extras):
    return update_models.Change(
        record, record["upstream_id"], record["predecessor"], name, old_name, extras, {}
    )


def edit_tiers(repo, *changes):
    context = update_models.Context(repo, list(changes), DAY)
    text = update_models._edit_review_tiers(read(repo, TIERS), context)
    return text, json.loads(text), context


def review_names(repo):
    return json.loads(read(repo, TIERS))["names"]


def next_one(text):
    return update_models.VERSION.sub("9.9", text, count=1)


def launcher_tiers(repo, model):
    return [t for t in update_models.LAUNCHER_TIERS if model in tier_models(repo, t)]


def successor(repo, old):
    """(a made-up newer id, the record that replaces `old` where it is placed)."""
    new = next_one(old)
    return new, swap_record(repo, old, new, launcher_tiers(repo, old))


def stand_in(repo):
    """A gateway backup model; all of them are in the handoff list."""
    data = json.loads(read(repo, TIERS))
    return data["environments"]["gateway"]["stand_ins"]["tier3"][1]


def unlisted(repo):
    """A non-Claude Tier 3 model outside the handoff list."""
    listed = json.loads(read(repo, ROLES))["models"]
    return next(m for m in tier_models(repo, "tier3") if m not in listed)


def test_a_gateway_stand_in_is_swapped_by_the_tier_editor(full):
    data = json.loads(read(full, TIERS))
    old = stand_in(full)
    new, record = successor(full, old)
    name = review_names(full)[old]
    version = bumped(full)
    text, after, context = edit_tiers(full, change_of(record, name, next_one(name)))

    def swap(listed):
        return [new if m == old else m for m in listed]

    for tier, entry in data["aliases"].items():
        assert after["aliases"][tier]["models"] == swap(entry["models"])
    for env, environment in data["environments"].items():
        for tier, listed in environment["stand_ins"].items():
            assert after["environments"][env]["stand_ins"][tier] == swap(listed)
    assert old not in after["names"] and old not in after["classes"]
    assert after["names"][new] == next_one(name)
    assert after["version"] == version != data["version"]
    assert update_models._panel_module(full).validate_tiers(after) == []
    # the hand layout stays outside the changed spans
    before = read(full, TIERS).split("\n")
    lines = text.split("\n")
    assert len(lines) == len(before)
    family = old.split("-")[0]
    for was, now in zip(before, lines):
        if family not in was.lower() and '"version"' not in was:
            assert was == now


def test_an_addition_lands_in_its_tiers_only_and_lists_the_count_pins(full):
    data = json.loads(read(full, TIERS))
    before = data["aliases"]["tier2"]["models"]
    record = fixture("add-ranked-insertion.json")["results"][0]
    record.update(upstream_id="nova-1", candidate_id="gateway-model:nova-1")
    record["placements"] = [
        {
            "tier": "tier2",
            "index": 2,
            "before": before,
            "after": [*before[:2], "nova-1", *before[2:]],
            "tier_window": 500000,
            "slot_window": "tier_default",
        }
    ]
    change = change_of(record, None, "Nova 1", **{"class": "gpt"})
    _, after, context = edit_tiers(full, change)
    assert after["aliases"]["tier2"]["models"][2] == "nova-1"
    assert after["classes"]["nova-1"] == "gpt" and after["names"]["nova-1"] == "Nova 1"
    for tier in ("tier5a", "tier5b", "tier5c"):
        assert after["aliases"][tier] == data["aliases"][tier]
    listed = [(item["file"], item["text"]) for item in context.checklist]
    assert any("eval_universe" in text for _, text in listed)
    assert any(file.endswith("handoff/roles.py") for file, _ in listed)
    assert all(item["line"] for item in context.checklist)


def test_a_handoff_listed_model_holds_and_changes_no_file(full, tmp_path):
    _, record = successor(full, stand_in(full))
    assert hold(tmp_path, full, [record]) == "handoff_listed"


def test_an_unlisted_model_applies_and_lists_both_version_lines(full, tmp_path):
    new, record = successor(full, unlisted(full))
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0, result["records"]
    assert new in tier_models(full, "tier3")
    files = {item["file"] for item in result["checklist"] if item["required"]}
    assert {ROLES, HANDOFF_TEST} <= files
    assert new in read(full, f"{SKILL}/README.md")


def test_two_groups_raise_the_tier_version_once(full, tmp_path):
    opus = tier_models(full, "tier1a")[0]
    records = [successor(full, m)[1] for m in (unlisted(full), opus)]
    version = bumped(full)
    code, _, result = decide(tmp_path, full, records)
    assert code == 0, result["records"]
    assert json.loads(read(full, TIERS))["version"] == version
    pins = [i for i in result["checklist"] if i.get("closes_on") == version]
    assert sorted(i["file"] for i in pins) == sorted([ROLES, HANDOFF_TEST])
    assert all(item["line"] for item in pins)


def test_dated_lines_stay_and_longer_names_are_not_touched(full):
    old = unlisted(full)
    new, record = successor(full, old)
    name = review_names(full)[old]
    change = change_of(record, name, next_one(name))
    context = update_models.Context(full, [change], DAY)
    hyphenated = name.replace(" ", "-", 1)
    longer = f"not {old}-flash, {hyphenated}-Flash or {hyphenated}.1."
    text = (
        f"{name} is `{old}`, {longer}\n"
        f"On 2026-11-30 `{old}` replaced it.\n"
        f"Pick claude-gw-{old} or {old}[1m] (issue 926).\n"
    )
    after = update_models._swap_lines(text, context, "page.md")
    assert after.split("\n")[0] == f"{next_one(name)} is `{new}`, {longer}"
    assert after.split("\n")[1:] == text.split("\n")[1:]
    kept = [(i["file"], i["line"], i["required"]) for i in context.checklist]
    assert kept == [("page.md", 2, False), ("page.md", 3, False)]


def test_a_dated_description_and_note_lines_are_listed_not_rewritten(full):
    old = tier_models(full, "tier1b")[0]
    new, record = successor(full, old)
    name = review_names(full)[old]
    # A note may still name an earlier model, so make one name the model replaced here.
    text = read(full, TIERS).replace('"note": "', f'"note": "{name} ({old}). ', 1)
    (full / TIERS).write_text(text, encoding="utf-8")
    change = change_of(record, name, next_one(name))
    context = update_models.Context(full, [change], DAY)
    line = f'  "description": "{old} since 2026-11-30",'
    assert update_models._edit_wonsol(line, context) == line
    assert [(i["line"], i["required"]) for i in context.checklist] == [(1, False)]
    _, after, context = edit_tiers(full, change)
    before = json.loads(read(full, TIERS))["environments"]
    for env, environment in after["environments"].items():
        assert environment["note"] == before[env]["note"]
    noted = [i for i in context.checklist if i["why"] == "note text left as written"]
    assert noted and all(i["file"] == TIERS and i["line"] for i in noted)


@pytest.mark.parametrize("name", FROZEN)
def test_frozen_files_cannot_be_written(full, name):
    path = f"tests/review/fixtures/{name}"
    if not (full / path).exists():
        path = f"src/superclaude/cli/review/data/{name}"
    assert (full / path).exists()
    before = snapshot(full)
    planned = update_models.Plan(files={path: "changed"})
    with pytest.raises(update_models.BadInput):
        update_models.write(full, planned)
    assert snapshot(full) == before


# --- decisions: the tier page -----------------------------------------------------


def page_lines(repo):
    return read(repo, update_models.PAGE).split("\n")


def model_rows(repo, name):
    """Every table row whose Model cell, label aside, is exactly `name`."""
    found = []
    for line in page_lines(repo):
        if (
            line.startswith("|")
            and update_models._plain_name(update_models._cells(line)[0]) == name
        ):
            found.append(update_models._cells(line))
    return found


def older_tables(repo):
    """Every table whose score header carries no edition: history."""
    lines, keep, inside = page_lines(repo), [], False
    for line in lines:
        if line.startswith("| Model |"):
            inside = "Intelligence |" in line
        elif not line.startswith("|"):
            inside = False
        if inside:
            keep.append(line)
    return keep


def on_page(repo, old):
    """The predecessor's name as section 1 writes it."""
    cell = next(x for x in page_lines(repo) if f"(`{old}`" in x).split("|")[3]
    entry = next(e for e in update_models._entries(cell) if f"(`{old}`" in e)
    return entry.split(" (")[0]


def test_the_new_model_has_one_sourced_row_and_history_keeps_its_numbers(
    full, tmp_path
):
    old = tier_models(full, "tier1b")[2]  # Meta, not in the handoff list
    new, record = successor(full, old)
    record["evidence"]["scores"].update(intelligence_index=47, hle_diamond="n/a")
    name, history = on_page(full, old), older_tables(full)
    new_name = next_one(name)
    edition = page_edition(full)
    before = model_rows(full, name)
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0, result["records"]
    rows = model_rows(full, new_name)
    assert len(rows) == 2  # table 2a and its provider table
    scores = record["evidence"]["scores"]
    assert f"{scores['intelligence_index']} ({edition})" in rows[0]
    assert f"n/a ({edition})" in rows[0] and "0" not in rows[0]
    assert (
        update_models._money(record["evidence"]["price_per_million"]["input"])
        in (rows[0])
    )
    after = model_rows(full, name)
    removed = [r for r in after if r[1].startswith("Removed from package")]
    assert len(removed) == 1
    for was, now in zip(before, [r for r in after if r not in removed]):
        assert [c for c in was if c not in now] == [c for c in was if "Tier" in c]
    assert older_tables(full) == history
    label = re.sub(r"[^a-z0-9]", "", new)
    text = read(full, update_models.PAGE)
    note = text[text.index(f"- **[{label}]**") :].split("\n- **[")[0]
    for wanted in (record["evidence"]["source"], record["evidence"]["read"], edition):
        assert wanted in note
    assert "effort max" in note and "Context window: 1,000,000" in note
    # a score refresh finds the new row by its name
    shown = f"{new_name} (Max)"
    _, refreshed = update_models.refresh(text, evidence([row(shown, edition=edition)]))
    assert any(r["name"] == shown and r["written"] for r in refreshed["rows"])


def test_each_provider_table_is_edited_under_its_own_heading(full, tmp_path):
    text = read(full, update_models.PAGE)
    listed = json.loads(read(full, ROLES))["models"]
    olds = [
        top_model(full),
        tier_models(full, "tier1a")[0],
        tier_models(full, "tier1b")[2],
        unlisted(full),
    ]
    assert not set(olds) & set(listed)
    # a provider header on another index edition is still its table
    text = text.replace(
        "| Model | Status | Intelligence (v5.0.2)",
        "| Model | Status | Intelligence (v5.0.9)",
    )
    commit(full, update_models.PAGE, text)
    names = {old: on_page(full, old) for old in olds}
    for number, old in enumerate(olds):
        record = astra(full)[2] if number == 0 else successor(full, old)[1]
        code, _, result = decide(tmp_path, full, [record], name=f"d{number}.json")
        assert code == 0, result["records"]
        git(full, "add", "-A")
        git(full, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "one")
    lines = page_lines(full)
    start = lines.index(next(x for x in lines if x.startswith("## 3.")))
    heading, placed = "", {}
    for line in lines[start : lines.index(next(x for x in lines if x[:5] == "## 4."))]:
        if line.startswith("**"):
            heading = line.strip("*")
        elif "replaced by" in line and line.startswith("|"):
            placed[update_models._plain_name(update_models._cells(line)[0])] = heading
    wanted = ["OpenAI", "Anthropic", "Meta", "xAI, Alibaba, Z AI"]
    # a provider table may leave a first release unnumbered
    shown = [n if n in placed else n.removesuffix(" 1.0") for n in names.values()]
    assert [placed[n] for n in shown] == wanted


def test_the_two_edition_page_is_held_by_the_edition_check(full):
    lines = (
        (FIXTURES.parent / "MODEL-TIERS.two-editions.md")
        .read_text(encoding="utf-8")
        .split("\n")
    )
    record = astra(full)[2]
    record["evidence"].update(edition="v5.1", predecessor_edition="v5.1")
    change = change_of(record, None, "Nova")
    context = update_models.Context(full, [change], DAY)
    with pytest.raises(update_models.Hold) as held:
        update_models._check_edition(lines, context)
    assert held.value.reason == "edition_changed"
    assert held.value.detail.startswith("refresh to v5.1: ")


@pytest.mark.parametrize(
    "change",
    [
        lambda t: t.replace("| Model | Provider | Status |", "| Model | Maker |"),
        lambda t: t.replace("### 2a.", "### 2a. copy\n\n### 2a."),
        lambda t: t.replace("| Model | Decision | Why |", "| Model | What | Why |"),
        lambda t: t.replace("| Cached input | Output |", "| Cached input | Out |", 1),
        lambda t: t.replace("Models in failover order (gateway id)", "Models"),
        lambda t: t.replace("| Model | Status |", "| Model | State |"),
        lambda t: t.replace(
            "**OpenAI**\n",
            "**OpenAI**\n\n| Model | Status | Intelligence (v1.0) |\n\n**OpenAI**\n",
        ),
    ],
)
def test_a_renamed_or_duplicated_header_holds(full, tmp_path, change):
    record = astra(full)[2]
    commit(full, update_models.PAGE, change(read(full, update_models.PAGE)))
    assert hold(tmp_path, full, [record]) == "format_drift"


def test_the_real_page_still_has_the_layout_the_updater_edits():
    lines = (REPO_ROOT / update_models.PAGE).read_text(encoding="utf-8").split("\n")
    text = "\n".join(lines)
    # each call holds on a renamed or repeated header or column
    tiers = update_models._tier_table(lines)
    board = update_models._scoreboard(lines)
    assert tiers.rows and board.rows and board.edition().startswith("v")
    for provider in ("OpenAI", "Anthropic", "Meta", "xAI", "Alibaba", "Z AI"):
        table = update_models._provider_table(lines, provider)
        assert table is not None and table.rows, provider
    for tier in update_models.SHARED_TIERS:
        for model in update_models.page_tier(text, tier):
            line = next(x for x in lines if f"(`{model}`" in x)
            entry = next(
                e
                for e in update_models._entries(update_models._cells(line)[2])
                if f"(`{model}`" in e
            )
            rows = update_models._named_rows(lines, board, entry.split(" (")[0])
            assert rows, model
    decisions = update_models._table(
        lines, 0, len(lines), "| Model | Decision | Why |", "section 4"
    )
    assert decisions.rows and any(x.startswith("- **[") for x in lines)


def test_an_existing_candidate_row_keeps_no_old_number(full, tmp_path):
    old = top_model(full)
    _, new, record = astra(full)
    name = successor_name(full, old, new)
    text = read(full, update_models.PAGE).split("\n")
    board = update_models._scoreboard(text)
    mark = f"({page_edition(full)})"
    stale = (
        f"| {name} (Max) [zz] | OpenAI | Candidate | 1 {mark} | 2 {mark} | 3 {mark} "
        "| $4 | $5 | $6 | $7 | no |"
    )
    text.insert(board.rows[-1] + 1, stale)
    commit(full, update_models.PAGE, "\n".join(text))
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0, result["records"]
    row_cells = model_rows(full, name)[0]
    assert row_cells[-2:] == ["n/a", "yes"]
    stale_values = {"$4", "$5", "$6", "$7", f"1 {mark}", f"2 {mark}", f"3 {mark}"}
    assert not stale_values & set(row_cells)


def test_a_name_like_the_predecessors_holds(full, tmp_path):
    old = top_model(full)
    record = astra(full)[2]
    values = {record["upstream_id"]: {"display_name": on_page(full, old)}}
    reason = hold(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert reason == "missing_field:display_name"


def test_a_tier_window_that_differs_from_the_page_is_noted(full, tmp_path):
    record = astra(full)[2]
    record["placements"][0]["tier_window"] = 700000
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0, result["records"]
    assert any("700000" in note and "850K" in note for note in result["notes"])


# --- decisions: seat files, Decide panels, records --------------------------------


def seat(model):
    return update_models._decide_rules(REPO_ROOT)[2](model)


def listings(repo):
    return [read(repo, name) for name in update_models.SEAT_PAGES]


def test_a_gateway_seat_is_renamed_and_listed(full, tmp_path):
    old = unlisted(full)
    new, record = successor(full, old)
    assert (full / AGENTS / f"{seat(old)}.md").exists()
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0, result["records"]
    assert not (full / AGENTS / f"{seat(old)}.md").exists()
    front = read(full, f"{AGENTS}/{seat(new)}.md").split("\n---\n")[0]
    assert f"name: {seat(new)}\n" in front
    assert f"model: claude-gw-{new}" in front
    assert next_one(review_names(REPO_ROOT)[old]) in front and old not in front
    for text in listings(full):
        assert not re.search(rf"{seat(old)}(?![a-z0-9-])", text)
    assert any(seat(new) in text for text in listings(full))
    # an added and a deleted file both count as already done on a rerun
    before = snapshot(full)
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0 and snapshot(full) == before
    assert result["records"][0]["status"] == "already_applied"


def test_an_opus_replacement_touches_no_seat_file(full, tmp_path):
    old = tier_models(full, "tier1a")[0]
    before = sorted(p.name for p in (full / AGENTS).glob("decide-seat-*.md"))
    code, _, result = decide(tmp_path, full, [successor(full, old)[1]])
    assert code == 0, result["records"]
    assert sorted(p.name for p in (full / AGENTS).glob("decide-seat-*.md")) == before


def test_a_model_the_code_calls_by_name_holds(full, tmp_path):
    direct = update_models._decide_rules(full)[0].values()
    placed = json.loads(read(full, TIERS))["aliases"]
    named = {
        model
        for tier in update_models.LAUNCHER_TIERS
        for model in placed[tier]["models"]
        if seat(model) in direct
    }
    assert len(named) == len(direct)
    for model in sorted(named):
        _, record = successor(full, model)
        assert hold(tmp_path, full, [record]) == "seat_hardcoded", model


def test_an_addition_that_moves_a_panel_holds(full, tmp_path):
    before = tier_models(full, "tier4")
    new, record = "example-nova-1", fixture("add-ranked-insertion.json")["results"][0]
    record["placements"] = [
        {
            "tier": "tier4",
            "index": 0,
            "before": before,
            "after": [new, *before],
            "tier_window": 500000,
            "slot_window": "tier_default",
        }
    ]
    record["evidence"]["edition"] = page_edition(full)
    values = {new: nova_extras(slots={"tier4": "T4Model09"})}
    reason = hold(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert reason == "panel_moved"


def test_todays_records_are_rebuilt_byte_for_byte(full, monkeypatch, tmp_path):
    own = tmp_path / "own-tiers.json"
    own.write_text("{}")
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_TIERS", str(own))
    before = [read(full, name) for name in update_models.GENERATED]
    for name in update_models.GENERATED:
        (full / name).write_text("stale\n")
    REGENERATE(full)
    assert [read(full, name) for name in update_models.GENERATED] == before


def test_regeneration_refuses_another_copy_of_the_package(tmp_path):
    repo, _ = checkout(tmp_path)
    (repo / "src").mkdir(exist_ok=True)
    with pytest.raises(update_models.BadInput, match="not the checkout's package"):
        REGENERATE(repo)


# --- decisions: writing, tests, patch and result ----------------------------------

RUN_TESTS = update_models.run_tests


def outcomes(exit_code=0):
    """A test run stand-in: every listed command ends with `exit_code`."""

    def run_tests(repo, extra=()):
        return [
            {
                "command": " ".join(c[3:]),
                "path": c[-1],
                "exit_code": exit_code,
                "tail": [],
            }
            for c in update_models.test_commands(repo, list(extra))
        ]

    return run_tests


def head_and_index(repo):
    shown = [
        subprocess.run(
            ["git", "-C", str(repo), *args], check=True, capture_output=True
        ).stdout
        for args in (["rev-parse", "HEAD"], ["ls-files", "-s"])
    ]
    return shown


def open_items(result):
    return [item for item in result["checklist"] if item["open"]]


def glm(repo):
    old = unlisted(repo)
    new, record = successor(repo, old)
    return old, new, record


@pytest.mark.parametrize("failing", ["write", "regenerate", "patch", "result"])
def test_a_failure_restores_only_the_runs_own_writes(
    full, tmp_path, monkeypatch, failing
):
    _, new, record = glm(full)
    before, git_state = snapshot(full), head_and_index(full)
    later = f"{SKILL}/README.md"
    real_replace, real_write = update_models._replace, update_models.write

    def broken_write(repo, planned):
        real_write(repo, planned)
        (repo / later).write_text("a person's later edit\n", encoding="utf-8")
        raise OSError("disk full")

    def broken_regenerate(repo):
        (repo / later).write_text("a person's later edit\n", encoding="utf-8")
        (repo / update_models.GENERATED[0]).write_text("half", encoding="utf-8")
        raise update_models.BadInput("writer failed")

    def broken_replace(path, text):
        target = {"patch": "update.patch", "result": "result.json"}.get(failing)
        if path.name == target and (path.parent / "update.patch").exists() == (
            failing == "result"
        ):
            (full / later).write_text("a person's later edit\n", encoding="utf-8")
            raise OSError("no space")
        real_replace(path, text)

    if failing == "write":
        monkeypatch.setattr(update_models, "write", broken_write)
    elif failing == "regenerate":
        monkeypatch.setattr(update_models, "regenerate", broken_regenerate)
    else:
        monkeypatch.setattr(update_models, "_replace", broken_replace)
    code, out, result = decide(tmp_path, full, [record])
    assert code == 1
    after = snapshot(full)
    assert after.pop(later) == b"a person's later edit\n"
    before.pop(later)
    assert after == before and head_and_index(full) == git_state
    assert result is None or result["status"] != "ready"
    if result is not None:
        assert {r["status"] for r in result["records"]} <= {"failed", "unconfirmed"}
        assert result["coder"] == []
    patch = out / "update.patch"
    assert not patch.exists() or TIERS not in patch.read_text()


def test_the_patch_is_exactly_the_updaters_edits(full, tmp_path, monkeypatch):
    old, new, record = glm(full)
    base = tmp_path / "base"
    shutil.copytree(full, base)
    unrelated = f"{SKILL}/sc-unrelated.md"
    mine = "tests/review/test_review_panel_live7.py"  # also a checklist file

    def edits_while_running(repo, extra=()):
        (repo / mine).write_text(read(repo, mine) + "# mine\n", encoding="utf-8")
        (repo / unrelated).write_text("mine too\n", encoding="utf-8")
        return outcomes()(repo, extra)

    monkeypatch.setattr(update_models, "run_tests", edits_while_running)
    monkeypatch.setattr(update_models, "regenerate", REGENERATE)
    code, out, result = decide(tmp_path, full, [record])
    assert code == 0, result["records"]
    patch = (out / "update.patch").read_text()
    assert "# mine" not in patch and "mine too" not in patch
    assert any(item["file"] == mine for item in result["checklist"])
    git(base, "apply", str(out / "update.patch"))
    applied, edited = snapshot(base), snapshot(full)
    assert edited.pop(unrelated) == b"mine too\n"
    assert edited.pop(mine).endswith(b"# mine\n")
    applied.pop(mine)
    assert applied == edited
    old_seat = f"{AGENTS}/{seat(old)}.md"
    assert old_seat not in edited and f"{AGENTS}/{seat(new)}.md" in edited
    assert old_seat in patch
    assert result["manual_changes"] == [mine]
    stale = f".claude/agents/{seat(old)}.md"
    assert stale in result["rollback"]["delete_after_sync_dev"]


def test_the_result_carries_the_evidence_the_caller_needs(full, tmp_path, monkeypatch):
    old, new, record = glm(full)
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    code, out, result = decide(tmp_path, full, [record])
    assert code == 0
    assert result["base_commit"] == head_and_index(full)[0].decode().strip()
    assert set(result["compared"]) == {"origin/master", "origin/integration"}
    (entry,) = result["records"]
    assert entry["status"] == "applied" and entry["reason"] is None
    assert entry["evidence"]["source"] == record["evidence"]["source"]
    assert entry["files"] and result["tests"]
    assert all("command" in t and "exit_code" in t for t in result["tests"])
    assert {"file", "line", "text", "why"} <= set(result["checklist"][0])
    row = result["coder"][0]
    assert row["model"] == new and row["slot_window"] == "preserve"
    assert {"tier", "index", "left", "right", "tier_window_default"} <= set(row)
    steps = result["rollback"]
    assert any(c.startswith("git restore --source=") for c in steps["before_merge"])
    assert any(c.startswith("rm -- ") for c in steps["before_merge"])
    version = json.loads(read(full, PICKER))["version"]
    assert version in steps["after_release"]


def finish_by_hand(repo, result):
    """What the thin skill or a person does for the open items of this run."""
    for item in open_items(result):
        path = repo / item["file"]
        if " range: " in item["why"]:
            wanted = item["why"].split(": ", 1)[1].removeprefix("members are ")
            text = path.read_text(encoding="utf-8").split("\n")
            text[item["line"] - 1] = text[item["line"] - 1].replace(
                f"| {item['text']} |", f"| {wanted} |"
            )
            path.write_text("\n".join(text), encoding="utf-8")
        elif item.get("test"):
            continue
        elif item.get("closes_on"):
            text = path.read_text(encoding="utf-8")
            pinned = re.sub(r"\d+\.\d+\.\d+", item["closes_on"], item["text"])
            path.write_text(text.replace(item["text"], pinned), encoding="utf-8")
        else:
            text = path.read_text(encoding="utf-8").split("\n")
            text = ["(edited)" if x == item["text"] else x for x in text]
            path.write_text("\n".join(text), encoding="utf-8")


def test_needs_person_becomes_ready_after_the_edits_and_keeps_them(
    full, tmp_path, monkeypatch
):
    old, new, record = glm(full)
    monkeypatch.setattr(update_models, "run_tests", outcomes(1))
    version = bumped(full)
    code, out, result = decide(tmp_path, full, [record])
    assert code == 0 and result["status"] == "needs_person"
    reasons = " ".join(item["why"] for item in open_items(result))
    assert "score range" in reasons and "price range" in reasons
    assert any(item.get("test") == PINS for item in open_items(result))
    assert any(item.get("closes_on") == version for item in open_items(result))
    # an unchanged range cell stays open, and a failing named test does too
    monkeypatch.setattr(update_models, "run_tests", outcomes(0))
    code, _, result = decide(tmp_path, full, [record])
    assert result["status"] == "needs_person"
    assert any(" range: " in item["why"] for item in open_items(result))
    assert not any(item.get("test") for item in open_items(result))
    assert result["records"][0]["status"] == "already_applied"
    finish_by_hand(full, result)
    (full / PINS).write_text(read(full, PINS) + "# pinned\n", encoding="utf-8")
    edited = snapshot(full)
    patch = (out / "update.patch").read_bytes()
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0 and open_items(result) == [], open_items(result)
    assert result["status"] == "ready"
    assert snapshot(full) == edited, "a rerun changes no source file"
    assert (out / "update.patch").read_bytes() == patch, "a person's edits stay out"
    assert PINS in result["manual_changes"]
    history = [i for i in result["checklist"] if not i["required"]]
    assert history and old in read(full, update_models.PAGE)


def test_an_absent_provider_table_stays_open(full, tmp_path, monkeypatch):
    old, new, record = glm(full)
    text = read(full, update_models.PAGE).replace(
        "**xAI, Alibaba, Z AI**", "**xAI, Alibaba**"
    )
    commit(full, update_models.PAGE, text)
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    for _ in range(2):
        code, _, result = decide(tmp_path, full, [record])
        assert code == 0 and result["status"] == "needs_person"
        assert any("section 3 table" in i["why"] for i in open_items(result))


def test_a_held_group_keeps_its_diff_beside_an_applied_one(full, tmp_path, monkeypatch):
    _, _, record = glm(full)
    # a listed model that shares no tier with the other group
    roles = json.loads(read(full, ROLES))["models"]
    direct = update_models._decide_rules(full)[0].values()
    listed = next(
        m
        for m in tier_models(full, "tier4")
        if m in roles and seat(m) not in direct and launcher_tiers(full, m) == ["tier4"]
    )
    _, held = successor(full, listed)
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    code, out, result = decide(tmp_path, full, [record, held])
    assert code == 3 and result["status"] == "needs_person"
    assert [r["status"] for r in result["records"]] == ["applied", "held"]
    assert result["records"][1]["reason"] == "handoff_listed"
    proposed = (out / "proposed.diff").read_text()
    assert held["upstream_id"] in proposed
    assert held["upstream_id"] not in (out / "update.patch").read_text()


@pytest.mark.parametrize("damage", ["garbled", "no copy", "no record"])
def test_unknown_ownership_refuses_without_writing(full, tmp_path, monkeypatch, damage):
    _, _, record = glm(full)
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    _, out, _ = decide(tmp_path, full, [record])
    if damage == "garbled":
        (out / "result.json").write_text("{", encoding="utf-8")
    elif damage == "no copy":
        shutil.rmtree(out / "owned")
    else:
        shutil.rmtree(out)
    kept = snapshot(out) if out.exists() else {}
    before = snapshot(full)
    code = (
        decide(tmp_path, full, [record])[0]
        if damage != "garbled"
        else (
            update_models.main(
                ["--decisions", str(tmp_path / "decisions.json"), "--out", str(out)]
                + ["--repo", str(full), "--date", DAY]
            )
        )
    )
    assert code == 1 and snapshot(full) == before
    assert (snapshot(out) if out.exists() else {}) == kept


def test_the_fixed_test_commands_and_one_real_run(tmp_path, monkeypatch):
    # The tiny checkout's files only share their names with the ones running now.
    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    monkeypatch.delenv(update_models.RUNNING_ENV, raising=False)
    named = ["tests/review/test_x.py", "tests/other/test_y.py"]
    commands = update_models.test_commands(REPO_ROOT, named)
    paths = [command[-1] for command in commands]
    # A named file gets its own command also inside a fixed folder; a missing
    # one gets none.
    assert paths == list(update_models.FIXED_TESTS)
    held = "tests/review/test_grader_evaluation.py"
    assert update_models.test_commands(REPO_ROOT, [held])[-1][-1] == held
    assert commands[0][:3] == [sys.executable, "-m", "pytest"]
    repo = tmp_path / "tiny"
    (repo / "tests" / "unit").mkdir(parents=True)
    (repo / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
    for name, body in (("test_update_models.py", "1"), ("test_ccsession_tag.py", "0")):
        (repo / "tests" / "unit" / name).write_text(
            f"def test_it():\n    assert {body}\n", encoding="utf-8"
        )
    ran = RUN_TESTS(repo)
    assert [r["exit_code"] for r in ran] == [0, 1]
    assert ran[0]["path"] == "tests/unit/test_update_models.py"


NESTED = """
import sys
from pathlib import Path

sys.path.insert(0, {skill!r})
import update_models


def test_drives_the_runner_again():
    root = Path(__file__).resolve().parents[2]
    with open(root / "runs.txt", "a") as log:
        log.write("run\\n")
    assert len((root / "runs.txt").read_text().split()) < 5, "the chain does not end"
    rows = update_models.run_tests(root, [{name!r}])
    (row,) = [r for r in rows if {name!r}.startswith(r["path"])]
    assert row["exit_code"] is None
    assert row["not_verified"] == update_models.DEFERRED
"""


def tiny(tmp_path, monkeypatch):
    """An empty checkout, and a test run that starts outside any other one."""
    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    monkeypatch.delenv(update_models.RUNNING_ENV, raising=False)
    repo = tmp_path / "tiny"
    (repo / "tests" / "skills").mkdir(parents=True)
    (repo / "tests" / "review").mkdir()
    (repo / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
    return repo


@pytest.mark.parametrize(
    "name", ["tests/skills/test_drives.py", "tests/review/test_drives.py"]
)
def test_a_file_that_runs_the_updater_again_runs_once(tmp_path, monkeypatch, name):
    repo = tiny(tmp_path, monkeypatch)
    skill = str(Path(update_models.__file__).parent)
    (repo / name).write_text(NESTED.format(skill=skill, name=name), encoding="utf-8")
    (row,) = [r for r in RUN_TESTS(repo, [name]) if r["path"] == name]
    assert row["exit_code"] == 0 and "not_verified" not in row, row
    assert (repo / "runs.txt").read_text().split() == ["run"]


def test_a_folder_runs_without_the_file_an_outer_run_holds(tmp_path, monkeypatch):
    repo = tiny(tmp_path, monkeypatch)
    held = "tests/review/test_held.py"
    (repo / held).write_text("def test_it():\n    assert 0\n", encoding="utf-8")
    (repo / "tests" / "review" / "test_other.py").write_text(
        "def test_it():\n    pass\n", encoding="utf-8"
    )
    monkeypatch.setenv("PYTEST_CURRENT_TEST", f"{held}::test_it (call)")
    left, folder = RUN_TESTS(repo)
    assert (left["path"], left["not_verified"]) == (held, update_models.DEFERRED)
    assert (folder["path"], folder["exit_code"]) == ("tests/review", 0)


@pytest.mark.parametrize(
    "body,reason",
    [
        ("    pytest.skip('no checkout')\n", "NO_PASS"),
        ("    pass\n\n\ndef test_b():\n    pytest.skip('no checkout')\n", "SKIPPED"),
        # A reason that claims not to matter clears nothing.
        ("    pass\n\n\ndef test_b():\n    pytest.skip('optional: no')\n", "SKIPPED"),
    ],
)
def test_a_named_file_with_a_skipped_case_is_not_a_pass(
    tmp_path, monkeypatch, body, reason
):
    repo = tiny(tmp_path, monkeypatch)
    # Inside a folder that passes as a whole: the file's own row still counts.
    name = "tests/review/test_skips.py"
    (repo / name).write_text(
        "import pytest\n\n\ndef test_a():\n" + body, encoding="utf-8"
    )
    (repo / "tests" / "review" / "test_other.py").write_text(
        "import pytest\n\n\ndef test_it():\n    pass\n\n\n"
        "def test_elsewhere():\n    pytest.skip('another machine')\n",
        encoding="utf-8",
    )
    rows = {r["path"]: r for r in RUN_TESTS(repo, [name])}
    # A skip in a file nothing names is reported and decides nothing.
    folder = rows["tests/review"]
    assert folder["exit_code"] == 0 and "not_verified" not in folder
    assert "another machine" in folder["skipped"][0]
    row = rows[name]
    assert row["exit_code"] == 0 and row["skipped"]
    assert row["not_verified"].startswith(getattr(update_models, reason))


@pytest.mark.parametrize(
    "body",
    [
        "@pytest.mark.xfail(run=False)\ndef test_b():\n    assert 0\n",
        "def test_b():\n    pytest.xfail('no checkout')\n",
        "def test_b():\n    pytest.exit('enough', returncode=0)\n",
    ],
)
def test_a_named_file_that_excuses_a_case_is_not_a_pass(tmp_path, monkeypatch, body):
    repo = tiny(tmp_path, monkeypatch)
    name = "tests/skills/test_excused.py"
    (repo / name).write_text(
        "import pytest\n\n\ndef test_a():\n    pass\n\n\n" + body,
        encoding="utf-8",
    )
    (row,) = [r for r in RUN_TESTS(repo, [name]) if r["path"] == name]
    assert row["exit_code"] == 0 and row["not_verified"] == update_models.NOT_ALL_RUN


def test_inherited_pytest_settings_neither_hide_cases_nor_the_summary(
    tmp_path, monkeypatch
):
    repo = tiny(tmp_path, monkeypatch)
    monkeypatch.setenv("FORCE_COLOR", "1")
    monkeypatch.setenv("PYTEST_ADDOPTS", "-q -k test_a")
    name = "tests/skills/test_two.py"
    (repo / name).write_text(
        "def test_a():\n    pass\n\n\ndef test_b():\n    assert 0\n",
        encoding="utf-8",
    )
    (row,) = [r for r in RUN_TESTS(repo, [name]) if r["path"] == name]
    assert row["exit_code"] == 1
    (repo / name).write_text("def test_a():\n    pass\n", encoding="utf-8")
    (row,) = [r for r in RUN_TESTS(repo, [name]) if r["path"] == name]
    assert row["exit_code"] == 0 and "not_verified" not in row, row


def test_skips_a_folder_is_left_with_and_a_missing_named_file_get_rows(
    tmp_path, monkeypatch
):
    repo = tiny(tmp_path, monkeypatch)
    named = "tests/review/test_named.py"
    (repo / named).write_text("def test_it():\n    pass\n", encoding="utf-8")
    (repo / "tests" / "review" / "test_other.py").write_text(
        "import pytest\n\npytest.skip('not here', allow_module_level=True)\n",
        encoding="utf-8",
    )
    gone = "tests/review/test_gone.py"
    rows = {r["path"]: r for r in RUN_TESTS(repo, [named, gone])}
    assert rows["tests/review"]["exit_code"] == 5 and rows["tests/review"]["skipped"]
    assert rows[gone]["not_verified"] == update_models.MISSING
    assert rows[named]["exit_code"] == 0 and "not_verified" not in rows[named]


def test_a_file_under_a_folder_an_outer_run_holds_is_not_started(tmp_path, monkeypatch):
    repo = tiny(tmp_path, monkeypatch)
    name = "tests/review/test_held.py"
    (repo / name).write_text("def test_it():\n    assert 0\n", encoding="utf-8")
    monkeypatch.setenv(update_models.RUNNING_ENV, "tests/review")
    rows = {r["path"]: r for r in RUN_TESTS(repo, [name])}
    assert set(rows) == {"tests/review", name}
    assert {r["not_verified"] for r in rows.values()} == {update_models.DEFERRED}


PIN_CHECK = "test_body_pin_detects_a_one_character_edit"
OTHER_CASE = "test_missing_artifact_tool_is_detected"
EXCUSED = "test_artifact_tools_stay_disallowed[merge-executor-plugin]"
# Forces the one by-design case to skip although its plugin copy exists.
FORCED = (
    "    if text is None:\n",
    '    if text is None or (root, name) == ("plugin", "merge-executor"):\n',
)


def pin_row(repo):
    rows = [r for r in RUN_TESTS(repo, [PINS]) if r["path"] == PINS]
    assert len(rows) == 1
    return rows[0]


@pytest.fixture
def pins_only(full, monkeypatch):
    """A copy of the repository whose test run is the pin file alone."""
    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    monkeypatch.delenv(update_models.RUNNING_ENV, raising=False)
    monkeypatch.setattr(update_models, "FIXED_TESTS", ())
    # The pin file also reads the plugin mirror, which the copy leaves out.
    mirror = update_models.PLUGIN_AGENTS
    shutil.copytree(REPO_ROOT / mirror, full / mirror)
    return full


def edit_pins(repo, old="", new="", tail=""):
    text = read(repo, PINS)
    if old:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    (repo / PINS).write_text(text + tail, encoding="utf-8")


def marked(case, mark):
    return f"def {case}", f"{mark}\ndef {case}"


def test_the_pin_file_passes_with_only_its_two_designed_skips(pins_only):
    row = pin_row(pins_only)
    assert row["exit_code"] == 0 and "not_verified" not in row, row
    assert len(row["skipped"]) == 2


@pytest.mark.parametrize(
    "old,new,named",
    [
        (f"def {PIN_CHECK}", "def _unused", f"{PIN_CHECK} (missing)"),
        (
            *marked(PIN_CHECK, "@pytest.mark.skip(reason='optional: by design')"),
            f"{PIN_CHECK} (skipped)",
        ),
        (
            *marked(OTHER_CASE, "@pytest.mark.skip(reason='no plugin copy of x')"),
            f"{OTHER_CASE} (skipped)",
        ),
        (*marked(OTHER_CASE, "@pytest.mark.xfail"), f"{OTHER_CASE} (expected to fail)"),
        (*marked(PIN_CHECK, "@pytest.mark.xfail"), f"{PIN_CHECK} (expected to fail)"),
        (
            *marked(OTHER_CASE, "@pytest.mark.xfail(run=False)"),
            f"{OTHER_CASE} (expected to fail)",
        ),
        (
            "    assert _body_sha256(_SAMPLE) != ",
            "    pytest.exit('enough', returncode=0)\n    assert _body_sha256(_SAMPLE) != ",
            f"{PIN_CHECK} (did not finish)",
        ),
    ],
)
def test_a_pin_case_that_did_not_pass_is_named(pins_only, old, new, named):
    edit_pins(pins_only, old, new)
    row = pin_row(pins_only)
    assert row["exit_code"] == 0 and named in row["not_verified"], row


def test_a_changed_agent_body_names_its_case(pins_only):
    agent = pins_only / AGENTS / "merge-executor.md"
    agent.write_text(agent.read_text(encoding="utf-8") + "x\n", encoding="utf-8")
    row = pin_row(pins_only)
    assert row["exit_code"] == 1
    assert (
        "test_agent_body_is_unchanged[merge-executor] (failed)" in row["not_verified"]
    )


def test_a_case_the_settings_leave_out_is_named_and_no_other_stands_in(pins_only):
    twin = pins_only / "tests" / "agents" / "test_twin.py"
    twin.write_text(f"def {PIN_CHECK}():\n    pass\n", encoding="utf-8")
    (pins_only / "pytest.ini").write_text(
        f"[pytest]\naddopts = --deselect {PINS}::{PIN_CHECK} tests/agents/test_twin.py\n",
        encoding="utf-8",
    )
    row = pin_row(pins_only)
    assert f"{PINS}::{PIN_CHECK} (did not finish)" in row["not_verified"], row
    edit_pins(pins_only, f"def {PIN_CHECK}", "def _unused")
    assert f"{PINS}::{PIN_CHECK} (missing)" in pin_row(pins_only)["not_verified"]


def test_a_case_a_conftest_drops_is_named(pins_only):
    (pins_only / "tests" / "agents" / "conftest.py").write_text(
        "def pytest_collection_modifyitems(items):\n"
        f"    items[:] = [i for i in items if i.name != '{PIN_CHECK}']\n",
        encoding="utf-8",
    )
    assert f"{PIN_CHECK} (did not finish)" in pin_row(pins_only)["not_verified"]


def test_the_pin_run_keeps_the_guards_of_the_tests_folder(pins_only):
    (pins_only / "tests" / "conftest.py").write_text(
        "import pytest\n\n\n@pytest.fixture(autouse=True)\n"
        "def guard():\n    pytest.fail('guard')\n",
        encoding="utf-8",
    )
    row = pin_row(pins_only)
    assert row["exit_code"] == 1 and f"{PIN_CHECK} (failed)" in row["not_verified"]


def test_the_pin_file_of_this_checkout_passes_under_its_own_settings(monkeypatch):
    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    monkeypatch.delenv(update_models.RUNNING_ENV, raising=False)
    monkeypatch.setattr(update_models, "FIXED_TESTS", ())
    row = pin_row(REPO_ROOT)
    assert row["exit_code"] == 0 and "not_verified" not in row, row
    assert len(row["skipped"]) == 2


def test_a_class_skipped_while_collected_is_named(pins_only):
    third = (
        "\n\nclass TestThird:\n"
        "    def pytest_generate_tests(self, metafunc):\n"
        "        pytest.skip('by design')\n\n"
        "    def test_x(self):\n        pass\n"
    )
    edit_pins(pins_only, tail=third)
    row = pin_row(pins_only)
    assert row["exit_code"] == 0
    assert "TestThird (skipped while collected)" in row["not_verified"], row


def test_a_case_a_plugin_of_the_pin_file_drops_is_named(pins_only):
    (pins_only / "dropper.py").write_text(
        "def pytest_collection_modifyitems(items):\n"
        f"    items[:] = [i for i in items if i.name != '{OTHER_CASE}']\n",
        encoding="utf-8",
    )
    edit_pins(pins_only, tail="\npytest_plugins = ['dropper']\n")
    assert f"{OTHER_CASE} (did not finish)" in pin_row(pins_only)["not_verified"]


def test_a_pin_check_of_another_file_stands_in_for_none(tmp_path):
    done = {"setup": "passed", "call": "passed", "teardown": "passed"}
    report = tmp_path / "cases.json"
    other = f"tests/agents/test_twin.py::{PIN_CHECK}"
    report.write_text(json.dumps({other: done}), encoding="utf-8")
    gap = update_models._pin_gap(tmp_path, report)
    assert f"{PINS}::{PIN_CHECK} (missing)" in gap


def test_a_class_case_of_the_same_name_hides_no_skipped_pin_check(pins_only):
    twin = f"\n\nclass TestTwin:\n    def {PIN_CHECK}(self):\n        pass\n"
    edit_pins(pins_only, *marked(PIN_CHECK, "@pytest.mark.skip"), tail=twin)
    assert f"{PIN_CHECK} (skipped)" in pin_row(pins_only)["not_verified"]


def test_the_pin_row_with_a_plugin_copy_present_excuses_no_skip(pins_only):
    mirror = pins_only / update_models.PLUGIN_AGENTS / "merge-executor.md"
    source = pins_only / AGENTS / "merge-executor.md"
    mirror.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    edit_pins(pins_only, *FORCED)
    assert f"{EXCUSED} (skipped)" in pin_row(pins_only)["not_verified"]


@pytest.mark.parametrize("act", ["REPORT.write_text('<')", "REPORT.unlink()"])
def test_the_pin_row_without_a_readable_case_report_is_not_proof(pins_only, act):
    # Runs after the report is written, and spoils or removes it.
    spoil = (
        "\n\nimport atexit\nimport sys\n\n"
        f"atexit.register(lambda: sys.modules['pin_cases'].{act})\n"
    )
    edit_pins(pins_only, tail=spoil)
    row = pin_row(pins_only)
    assert row["exit_code"] == 0
    assert "no readable case report" in row["not_verified"], row


def test_a_deferred_or_skipped_test_file_keeps_its_item_open(
    full, tmp_path, monkeypatch
):
    _, _, record = astra(full)
    left = []

    def one_unverified(repo, extra=()):
        rows = outcomes()(repo, extra)
        left.append(sorted(extra)[0])
        (row,) = [r for r in rows if r["path"] == left[0]]
        row["not_verified"] = update_models.DEFERRED
        return rows

    monkeypatch.setattr(update_models, "run_tests", one_unverified)
    _, _, result = decide(tmp_path, full, [record])
    assert result["status"] == "needs_person"
    assert {i["test"] for i in open_items(result) if i.get("test")} == {left[0]}


def test_the_effort_row_is_listed_until_it_names_the_new_model(
    full, tmp_path, monkeypatch
):
    old, new, record = astra(full)
    page = "docs/getting-started/installation.md"
    assert f".{old}`" in read(full, page)
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    _, _, result = decide(tmp_path, full, [record])
    (item,) = [i for i in result["checklist"] if i["file"] == page and i["open"]]
    assert "effort row" in item["why"] and item["text"] in read(full, page)
    text = read(full, page).replace(f".{old}`", f".{old}`, `.{new}`", 1)
    (full / page).write_text(text, encoding="utf-8")
    _, _, result = decide(tmp_path, full, [record])
    assert not [i for i in open_items(result) if i["file"] == page]


def test_seat_pin_lines_are_listed_with_their_text(full, tmp_path, monkeypatch):
    old, _, record = glm(full)
    pin = next(x for x in read(full, PINS).split("\n") if seat(old) in x)
    monkeypatch.setattr(update_models, "run_tests", outcomes(1))
    _, _, result = decide(tmp_path, full, [record])
    pins = [i for i in result["checklist"] if i["file"] == PINS]
    assert any(i["text"] == pin and i["line"] for i in pins)
    assert all(i["line"] and i["text"] for i in pins)


ORDER = "docs/reference/order.md"


def add_nova(repo, lists):
    """A made-up addition to Tier 2 and a committed file holding `lists`."""
    before = tier_models(repo, "tier2")
    record = fixture("add-ranked-insertion.json")["results"][0]
    record["placements"] = [
        {"tier": "tier2", "index": 1, "before": before, "after": before}
    ]
    commit(repo, ORDER, lists(before))
    return before, update_models.Change(
        record, "example-nova-1", None, "Nova", None, {}, {}
    )


def per_line(ids):
    return "order = [\n" + "".join(f'    "{m}",\n' for m in ids) + "]\n"


def one_line(ids):
    return f"order = [{', '.join(repr(m) for m in ids)}]\n"


def listed_lines(repo, change):
    found = update_models._mentions(repo, [change])
    return [(i["line"], i["required"]) for i in found if i["file"] == ORDER]


@pytest.mark.parametrize("layout", [per_line, one_line])
@pytest.mark.parametrize("at", [0, 1, 99])
def test_an_old_list_closes_wherever_the_new_id_is_added(full, layout, at):
    before, change = add_nova(full, layout)
    assert listed_lines(full, change) == [(2 if layout is per_line else 1, True)]
    edited = [*before[:at], change.new, *before[at:]]
    (full / ORDER).write_text(layout(edited), encoding="utf-8")
    assert listed_lines(full, change) == []


def test_each_old_list_is_listed_by_itself(full):
    def lists(before):
        longer = one_line([*before, "other-1"])
        return per_line(before) + per_line(before) + one_line(before) + longer

    before, change = add_nova(full, lists)
    size = len(before) + 2
    found = [(2, True), (2 + size, True), (1 + 2 * size, True)]
    assert listed_lines(full, change) == found
    # fixing the first leaves the others, each at its own line
    text = per_line([change.new, *before]) + per_line(before) + one_line(before)
    (full / ORDER).write_text(text, encoding="utf-8")
    assert listed_lines(full, change) == [(3 + size, True), (2 + 2 * size, True)]


def test_a_run_stopped_during_the_tests_loses_no_required_item(
    full, tmp_path, monkeypatch
):
    _, _, record = glm(full)

    def stopped(repo, extra=()):
        raise KeyboardInterrupt

    monkeypatch.setattr(update_models, "run_tests", stopped)
    version = bumped(full)
    with pytest.raises(KeyboardInterrupt):
        decide(tmp_path, full, [record])
    out = tmp_path / "out"
    saved = json.loads((out / "result.json").read_text())
    assert saved["status"] == "writing" and (out / "update.patch").stat().st_size
    assert saved["records"][0]["status"] == "unconfirmed" and saved["coder"] == []
    pins = {i["file"] for i in saved["checklist"] if i.get("closes_on") == version}
    assert pins == {ROLES, HANDOFF_TEST}
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0 and result["status"] == "needs_person"
    assert result["records"][0]["status"] == "already_applied" and result["coder"]
    kept = {i["file"] for i in open_items(result) if i.get("closes_on") == version}
    assert kept == {ROLES, HANDOFF_TEST}


def test_records_stay_when_an_edited_file_cannot_be_restored(
    full, tmp_path, monkeypatch
):
    _, new, record = glm(full)
    later = f"{SKILL}/README.md"

    def broken_regenerate(repo):
        (repo / later).write_text(read(repo, later) + "mine\n", encoding="utf-8")
        raise update_models.BadInput("writer failed")

    monkeypatch.setattr(update_models, "regenerate", broken_regenerate)
    code, out, result = decide(tmp_path, full, [record])
    assert code == 1
    assert result["left_behind"] == [later] and list(result["owned"]) == [later]
    patch = (out / "update.patch").read_text()
    assert new in patch and "+mine" not in patch
    assert new not in read(full, TIERS), "every other write is undone"
    (entry,) = result["records"]
    assert result["status"] == "failed" and result["coder"] == []
    assert (entry["status"], entry["reason"]) == ("failed", "run_failed")
    assert entry["files"] == [later]
    monkeypatch.setattr(update_models, "regenerate", lambda *args: None)
    code, _, result = decide(tmp_path, full, [record])
    assert code == 3 and result["records"][0]["reason"] == "partial_state"
    assert result["coder"] == []


def test_a_held_groups_diff_never_undoes_an_applied_one(full, tmp_path, monkeypatch):
    _, new, record = glm(full)
    _, held = successor(full, tier_models(full, "tier1b")[1])
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    code, out, result = decide(tmp_path, full, [held, record])
    assert code == 3
    assert [r["status"] for r in result["records"]] == ["held", "applied"]
    # planned before the applied group, so it removes nothing that group wrote
    diff = (out / "proposed.diff").read_text().split("\n")
    assert held["upstream_id"] in "\n".join(diff)
    assert not [x for x in diff if x.startswith("-") and new in x]
    assert not [x for x in diff if x.startswith("+") and new in x]


def test_an_uncommitted_target_also_keeps_its_diff(full, tmp_path):
    record = astra(full)[2]
    (full / SETTINGS).write_text(read(full, SETTINGS) + "\n")
    code, out, result = decide(tmp_path, full, [record])
    assert code == 3 and result["records"][0]["reason"] == "dirty_target"
    assert record["upstream_id"] in (out / "proposed.diff").read_text()


def test_a_named_test_outside_the_fixed_list_stays_open_until_it_passes(
    full, tmp_path, monkeypatch
):
    old, _, record = glm(full)
    name = "tests/unit/test_made_up.py"
    commit(full, name, f"MODEL = '{old}'\n")
    ran = []

    def failing(repo, extra=()):
        ran.append(list(extra))
        return [{"command": "pytest", "path": p, "exit_code": 1} for p in extra]

    monkeypatch.setattr(update_models, "run_tests", failing)
    decide(tmp_path, full, [record])
    (full / name).write_text("MODEL = 'edited'\n", encoding="utf-8")
    _, _, result = decide(tmp_path, full, [record])
    assert name in ran[-1]
    assert [i for i in open_items(result) if i.get("test") == name]


def killed(run):
    """Run `run` in a child process that stops with no cleanup."""
    child = os.fork()
    if not child:
        try:
            run()
        finally:
            os._exit(1)
    assert os.waitstatus_to_exitcode(os.waitpid(child, 0)[1]) == 9


def patch_matches(tmp_path, full, base, out):
    git(base, "apply", str(out / "update.patch"))
    assert snapshot(base) == snapshot(full)


@pytest.mark.parametrize("point", ["one record", "both records"])
def test_a_run_killed_during_the_rebuild_still_owns_the_records(
    full, tmp_path, monkeypatch, point
):
    _, _, record = glm(full)
    base = tmp_path / "base"
    shutil.copytree(full, base)
    monkeypatch.setattr(update_models, "run_tests", outcomes())

    def stop(repo):
        if point == "both records":
            REGENERATE(repo)
        else:
            record_file = repo / update_models.GENERATED[0]
            record_file.write_text("{}\n", encoding="utf-8")
        os._exit(9)

    monkeypatch.setattr(update_models, "regenerate", stop)
    killed(lambda: decide(tmp_path, full, [record]))
    monkeypatch.setattr(update_models, "regenerate", REGENERATE)
    code, out, result = decide(tmp_path, full, [record])
    assert code == 0, result["records"]
    changed = [n for n in update_models.GENERATED if read(full, n) != read(base, n)]
    assert changed and set(changed) <= set(result["owned"])
    assert all(n in " ".join(result["rollback"]["before_merge"]) for n in changed)
    patch_matches(tmp_path, full, base, out)


@pytest.mark.parametrize("edited", [False, True])
def test_a_run_killed_between_two_writes(full, tmp_path, monkeypatch, edited):
    _, _, record = glm(full)
    base = tmp_path / "base"
    shutil.copytree(full, base)
    real_replace = update_models._replace

    def stop_after_first(path, text):
        real_replace(path, text)
        if path.is_relative_to(full):
            os._exit(9)

    monkeypatch.setattr(update_models, "_replace", stop_after_first)
    killed(lambda: decide(tmp_path, full, [record]))
    monkeypatch.setattr(update_models, "_replace", real_replace)
    out = tmp_path / "out"
    pending = json.loads((out / "result.json").read_text())["pending"]
    written = [
        n
        for n, mark in pending.items()
        if update_models._sha(update_models._text_of(full / n)) == mark["after"]
    ]
    assert len(written) == 1 and len(pending) > 1
    saved = json.loads((out / "result.json").read_text())
    assert saved["records"][0]["status"] == "unconfirmed" and saved["coder"] == []
    if edited:
        other = next(n for n in pending if n not in written)
        (full / other).write_text("a person's edit\n", encoding="utf-8")
    before = snapshot(full), snapshot(out)
    code, _, result = decide(tmp_path, full, [record])
    if edited:
        assert code == 1 and (snapshot(full), snapshot(out)) == before
        return
    assert code == 3 and result["records"][0]["reason"] == "partial_state"
    assert list(result["owned"]) == written and "pending" not in result
    assert result["coder"] == []
    patch_matches(tmp_path, full, base, out)


@pytest.mark.parametrize("fails", [False, True])
def test_an_edit_made_before_the_tool_reaches_a_file_is_kept(
    full, tmp_path, monkeypatch, fails
):
    _, _, record = glm(full)
    real_replace = update_models._replace
    planned = update_models.plan(full, [record], {}, DAY)
    first, later = list(planned.files)[0], list(planned.files)[-1]
    before = snapshot(full)

    def edit_then(path, text):
        if path == full / first:
            (full / later).write_text("a person's edit\n", encoding="utf-8")
            if fails:
                raise OSError("disk full")
        real_replace(path, text)

    monkeypatch.setattr(update_models, "_replace", edit_then)
    code, out, result = decide(tmp_path, full, [record])
    assert code == 1 and result is None and not (out / "update.patch").exists()
    after = snapshot(full)
    assert after.pop(later) == b"a person's edit\n"
    before.pop(later, None)  # a seat file not yet there
    assert after == before


def test_a_failed_second_run_keeps_the_earlier_records(full, tmp_path, monkeypatch):
    _, _, record = glm(full)
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    _, out, _ = decide(tmp_path, full, [record])
    kept = [(out / n).read_bytes() for n in ("result.json", "update.patch")]

    def broken(repo):
        raise update_models.BadInput("writer failed")

    monkeypatch.setattr(update_models, "regenerate", broken)
    assert decide(tmp_path, full, [record])[0] == 1
    assert [(out / n).read_bytes() for n in ("result.json", "update.patch")] == kept


def test_only_the_last_save_says_applied(full, tmp_path, monkeypatch):
    _, _, record = glm(full)
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    saves, real_save = [], update_models._save_result

    def keep(out, result):
        saves.append(json.loads(json.dumps(result, default=float)))
        real_save(out, result)

    monkeypatch.setattr(update_models, "_save_result", keep)
    assert decide(tmp_path, full, [record])[0] == 0
    first, second, last = saves
    for save in (first, second):
        assert save["records"][0]["status"] == "unconfirmed" and save["coder"] == []
    assert not first["records"][0]["files"] and second["records"][0]["files"]
    assert last["records"][0]["status"] == "applied" and last["coder"] and last["tests"]


def test_unfinished_records_never_say_applied():
    records = [
        {"status": status, "files": ["a", "b"]}
        for status in ("applied", "already_applied", "held", "passed_through")
    ]
    shown = update_models._unproven(records, ["a"], OSError("disk full"))
    assert [r["status"] for r in shown] == [
        "failed",
        "unconfirmed",
        "held",
        "passed_through",
    ]
    assert shown[0]["files"] == ["a"] and records[0]["status"] == "applied"


# --- decisions: the replay of pull request 1457 and the contract examples -------


def tier0_second(repo):
    """The copied page with the model that has its own effort entry put second."""
    old = top_model(repo)
    if page_tier(repo, "tier0")[1] != old:
        lines = page_lines(repo)
        at = next(n for n, x in enumerate(lines) if x.startswith("| **Tier 0** |"))
        parts = lines[at].split("|")
        first, second = update_models._entries(parts[3].strip())
        parts[3] = f" {second}, {first} "
        lines[at] = "|".join(parts)
        commit(repo, update_models.PAGE, "\n".join(lines))
    assert page_tier(repo, "tier0")[1] == old
    assert old in json.loads(read(repo, SETTINGS))["modelSettings"]
    return old


def replay_1457(repo, after_of):
    old = tier0_second(repo)
    new = unused_successor(repo, old)
    before = page_tier(repo, "tier0")
    after = after_of(before, old, new)
    placement = {
        "tier": "tier0",
        "index": after.index(new),
        "before": before,
        "after": after,
        "tier_window": 850000,
        "slot_window": "preserve",
    }
    record = replacement(
        old, new, [placement], [f"gateway-model:{new}"], page_edition(repo)
    )
    record["settings"]["effort"] = "xhigh"
    return old, new, record


REVIEW_FILES = (
    TIERS,
    ROLES,
    "src/superclaude/cli/review/data/review-panel.wonsol.json",
)


def test_replay_of_pull_request_1457(real, tmp_path):
    old, new, record = replay_1457(
        real, lambda before, o, n: [n if m == o else m for m in before]
    )
    review = [read(real, name) for name in REVIEW_FILES]
    code, _, result = decide(tmp_path, real, [record])
    assert code == 0, result["records"]
    assert page_tier(real, "tier0")[1] == new, "the successor keeps second place"
    assert [read(real, name) for name in REVIEW_FILES] == review
    entries = json.loads(read(real, SETTINGS))["modelSettings"]
    assert entries[new] == entries[old] == {"effortLevel": "xhigh"}
    show = json.loads(read(real, PICKER))["picker"]["show"]
    assert new in show and old not in show
    assert result["coder"][0]["index"] == 1


def test_replay_of_pull_request_1457_asking_for_first_place_is_held(full, tmp_path):
    _, _, record = replay_1457(
        full, lambda before, o, n: [n, *(m for m in before if m != o)]
    )
    assert hold(tmp_path, full, [record]) == "order_changed"


def test_the_replaced_pair_keeps_windows_names_and_order(real, tmp_path):
    opus, sonnet, new, records = pair_1654(real)
    records[1]["placements"][1].update(tier_window=500000, slot_window="preserve")
    aliases = {
        t: e["alias"] for t, e in json.loads(read(real, TIERS))["aliases"].items()
    }
    after = {p["tier"]: p["after"] for r in records for p in r["placements"]}
    code, _, result = decide(tmp_path, real, records)
    assert code == 0, result["records"]
    # failover order, in the review data and on the page
    for tier, listed in after.items():
        assert tier_models(real, tier) == listed == page_tier(real, tier)
    # a tier shortcut is not a model name and never changes
    now = json.loads(read(real, TIERS))["aliases"]
    assert {t: e["alias"] for t, e in now.items()} == aliases
    # each placement keeps its own tier default and slot rule
    rows = {(r["model"], r["tier"]): r for r in result["coder"]}
    assert rows[(new[sonnet], "tier1a")]["tier_window_default"] == 850000
    assert rows[(new[sonnet], "tier1b")]["tier_window_default"] == 500000
    assert {r["slot_window"] for r in rows.values()} == {"preserve"}
    # the named tier window and the standalone profile are separate numbers
    data = json.loads(read(real, PICKER))
    env = {"T1a_WINDOW": "850000"}
    named = update_models.models.model_window("claude-gw-tier1a[1m]", data, env)
    assert named == (850000, "T1a_WINDOW")
    profile = data["profiles"]["claude"]
    assert profile["model"] == f"{new[opus]}[1m]" and profile["context"] == 1000000
    assert update_models.models.model_window(new[opus], data, env)[0] == 1000000
    assert (
        update_models.models.model_window(f"{new[opus]}[1m]", data, env)[0] == 1000000
    )
    assert new[opus] in data["picker"]["show"]


@pytest.mark.parametrize("served", ["{new}[1m]", "claude-gw-{new}", "{old}"])
def test_a_served_name_in_another_form_is_not_the_same_model(full, tmp_path, served):
    old, new, record = astra(full)
    record["availability"]["served_id"] = served.format(old=old, new=new)
    assert hold(tmp_path, full, [record]) == "availability"


def adapted(repo, record, placements, predecessor=None):
    """A contract example's record, placed on the copied tiers (which have every
    Decide panel tier with enough members) on the page's edition."""
    record.update(placements=placements)
    if predecessor:
        record["predecessor"] = predecessor
    edition = page_edition(repo)
    record["evidence"].update(edition=edition)
    if predecessor:
        record["evidence"].update(predecessor_edition=edition)
    return record


def test_the_replace_pair_example_applies_as_one_group(full, tmp_path):
    opus, sonnet = tier1a_pair(full)
    before = tier_models(full, "tier1a")
    records = fixture("replace-pair.json")["results"]
    new = {m: r["upstream_id"] for m, r in zip((opus, sonnet), records)}
    for record, old, tiers in zip(
        records, (opus, sonnet), (["tier1a"], ["tier1a", "tier1b"])
    ):
        places = [place(t, tier_models(full, t), new, old) for t in tiers]
        adapted(full, record, places, old)
    values = {
        new[opus]: {"display_name": "Example Opus 5.6"},
        new[sonnet]: {"display_name": "Example Sonnet 5.6"},
    }
    code, _, result = decide(tmp_path, full, records, *extras_file(tmp_path, values))
    assert code == 0, result["records"]
    assert tier_models(full, "tier1a") == [new.get(m, m) for m in before]
    assert {r["status"] for r in result["records"]} == {"applied"}


@pytest.mark.parametrize("number", [0, 1, 2])
def test_each_ranked_insertion_lands_alone(full, tmp_path, number):
    record = fixture("add-ranked-insertion.json")["results"][number]
    before = page_tier(full, "tier0")
    wanted = record["placements"][0]["index"]
    index = {0: 0, 1: 1}.get(wanted, len(before))  # first, middle, last
    new = record["upstream_id"]
    after = [*before[:index], new, *before[index:]]
    placement = {**record["placements"][0], "tier": "tier0", "index": index}
    placement.update(before=before, after=after)
    adapted(full, record, [placement])
    values = {new: nova_extras(display_name=new, slots={"tier0": "T0Model03"})}
    code, _, result = decide(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert code == 0, result["records"]
    assert page_tier(full, "tier0") == after


def test_a_refreshed_edition_then_a_replacement_reruns_cleanly(full, tmp_path):
    text = read(full, update_models.PAGE)
    found = page_evidence(text, "v9.9")
    (tmp_path / "r").mkdir()
    code, out, refreshed = run(tmp_path / "r", full, evidence(found))
    assert code in (0, 3), refreshed
    git(full, "apply", str(out / "refresh.patch"))
    git(full, "add", "-A")
    git(full, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "v9.9")
    old, new, record = astra(full)
    record["evidence"].update(edition="v9.9", predecessor_edition="v9.9")
    record["evidence"]["scores"]["hle_diamond"] = "n/a"
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0, result["records"]
    before = snapshot(full)
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0 and snapshot(full) == before
    assert result["records"][0]["status"] == "already_applied"
    assert "n/a (v9.9)" in next(
        x for x in page_lines(full) if f"[{re.sub(r'[^a-z0-9]', '', new)}]" in x
    )


def test_the_holds_the_other_cases_do_not_reach(full, tmp_path):
    old = tier1a_pair(full)[1]  # also in Tier 1b
    new = next_one(old)
    record = swap_record(full, old, new, ["tier1a"])
    assert hold(tmp_path, full, [record]) == "predecessor_elsewhere"
    _, new, record = astra(full)
    record["placements"][0]["before"].reverse()
    record["placements"][0]["after"].reverse()
    record["placements"][0]["index"] = record["placements"][0]["after"].index(new)
    assert hold(tmp_path, full, [record]) == "order_mismatch"
    record = addition(full, 1)[1]
    values = {record["upstream_id"]: nova_extras(display_name="Nova $1")}
    reason = hold(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert reason == "invalid_result"


def test_two_rows_of_the_new_model_hold(full, tmp_path):
    old, new, record = astra(full)
    name = successor_name(full, old, new)
    lines = page_lines(full)
    board = update_models._scoreboard(lines)
    mark = f"({page_edition(full)})"
    row_text = (
        f"| {name} (Max) | OpenAI | Candidate | 1 {mark} | 2 {mark} | 3 {mark} "
        "| $4 | $5 | $6 | $7 | no |"
    )
    lines[board.rows[-1] + 1 : board.rows[-1] + 1] = [row_text, row_text]
    commit(full, update_models.PAGE, "\n".join(lines))
    assert hold(tmp_path, full, [record]) == "duplicate_row"


def test_page_and_data_that_list_other_members_disagree(full):
    record = astra(full)[2]
    record["placements"][0]["tier"] = "tier2"
    data = json.loads(read(full, TIERS))
    data["aliases"]["tier2"]["models"] = data["aliases"]["tier2"]["models"][:-1]
    change = change_of(record, None, "Nova")
    context = update_models.Context(full, [change], DAY)
    with pytest.raises(update_models.Hold) as held:
        update_models._check_sources(full, context, {TIERS: json.dumps(data)})
    assert held.value.reason == "sources_disagree"


def test_a_tier_whose_page_and_data_differ_holds_the_run(full, tmp_path):
    # A person updated one tier row on the page by hand and left the data file.
    # Tier 1b, so that the Sonnet's old name is still on the Tier 1a row.
    _, sonnet, new, records = pair_1654(full)
    page = read(full, update_models.PAGE).split("\n")
    row = next(i for i, x in enumerate(page) if x.startswith("| **Tier 1b** |"))
    page[row] = page[row].replace(f"`{sonnet}`", f"`{new[sonnet]}`")
    commit(full, update_models.PAGE, "\n".join(page))
    assert hold(tmp_path, full, records) == "sources_disagree"


def test_a_replacement_read_on_another_edition_holds(full, tmp_path):
    record = astra(full)[2]
    record["evidence"]["predecessor_edition"] = "v0.1"
    assert hold(tmp_path, full, [record]) == "edition_changed"


def test_two_records_that_disagree_on_a_page_only_tier_hold(full, tmp_path):
    before = page_tier(full, "tier0")
    records, values = [], {}
    for number, (new, index) in enumerate(
        (("example-nova-1", 1), ("example-nova-2", 2)), 1
    ):
        record = addition(full, index, new=new)[1]
        record["group"] = [f"gateway-model:example-nova-{n}" for n in (1, 2)]
        records.append(record)
        values[new] = nova_extras(
            display_name=f"Nova {number}", slots={"tier0": f"T0Model1{number}"}
        )
    assert records[0]["placements"][0]["after"] != before
    reason = hold(tmp_path, full, records, *extras_file(tmp_path, values))
    assert reason == "format_drift"


@pytest.mark.parametrize(
    "change",
    [
        {"predecessor_scores": None, "price_increase": None},
        {"predecessor_price_per_million": {"input": "n/a", "output": "n/a"}},
    ],
)
def test_a_replacement_with_missing_old_measurements_still_applies(
    full, tmp_path, change
):
    record = astra(full)[2]
    record["evidence"].update(change)
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0, result["records"]


# Read-only on this repository's own tracked files: the records really there.
RECORDS = (
    "tests/review/grader_eval/results.jsonl",
    "tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl",
    "tests/review/grader_eval/arms.json",
    "tests/review/grader_eval/analysis-plan.md",
    "docs/testing/v6.5.0/post-release-manifest.json",
    "src/superclaude/cli/review/handoff/eval/data/past-panels.json",
    "docs/reference/complexity-test-set-counts.md",
)


STUDY_TIERS = "tests/review/fixtures/review-tiers.grader-eval-1438.json"


def test_recorded_evidence_is_listed_but_never_required():
    data = json.loads(read(REPO_ROOT, TIERS))
    page = read(REPO_ROOT, update_models.PAGE)
    # Records name the models of their time, which a replacement takes out of the
    # live data; the frozen study's tier list still names them. Tier 0 is in no
    # tier list, so the frozen page copy names its earlier members.
    study = json.loads(read(REPO_ROOT, STUDY_TIERS))
    names = {**study["names"], **data["names"]}
    frozen = (FIXTURES.parent / "MODEL-TIERS.two-editions.md").read_text("utf-8")
    models = sorted(
        {m for d in (data, study) for a in d["aliases"].values() for m in a["models"]}
        | set(update_models.page_tier(page, "tier0"))
        | set(update_models.page_tier(frozen, "tier0"))
    )
    replaced = [
        update_models.Change(
            {"placements": []},
            f"example-new-{n}",
            old,
            "Example",
            names.get(old),
            {},
            {},
        )
        for n, old in enumerate(models)
    ]
    # an addition to each tier, so the old-list search runs on the records too
    added = [
        update_models.Change(
            {"placements": [{"tier": t, "before": entry["models"]}]},
            f"example-added-{t}",
            None,
            "Example",
            None,
            {},
            {},
        )
        for t, entry in data["aliases"].items()
    ]
    found = update_models._mentions(REPO_ROOT, replaced + added)
    listed = {i["file"] for i in found}
    required = {i["file"] for i in found if i["required"]}
    assert set(RECORDS) <= listed
    assert not [f for f in required if update_models.EVIDENCE.match(f)]
    # live references stay required, the lists of an addition among them
    assert {
        TIERS,
        ROLES,
        update_models.PAGE,
        "docs/reference/model-aliases.md",  # its live rules
        "docs/testing/release/G03-review-reflect.md",
    } <= required
    # and its observation sections are listed only for information
    guide = [i for i in found if i["file"] == "docs/reference/model-aliases.md"]
    assert [i for i in guide if not i["required"]]
    assert [i for i in found if i["required"] and i["why"].startswith("a list")]
    # nothing the tool writes is a record
    assert not [
        f for f in update_models.TARGET_PATHS if update_models.EVIDENCE.match(f)
    ]


def test_a_replacement_leaves_the_records_byte_for_byte(full, tmp_path):
    old, _, record = astra(full)
    name = "tests/review/grader_eval/results.jsonl"
    text = f'{{"model": "{old}"}}\n'
    (full / name).parent.mkdir(parents=True, exist_ok=True)
    commit(full, name, text)
    code, _, result = decide(tmp_path, full, [record])
    assert code == 0 and read(full, name) == text
    rows = [i for i in result["checklist"] if i["file"] == name]
    assert rows and not any(i["required"] or i["open"] for i in rows)


def test_the_example_lines_are_information_and_real_names_stay_required(full):
    record = fixture("replace-pair.json")["results"][0]
    code_file = "src/superclaude/skills/ccsession-tag/models.py"
    guide = "docs/testing/release/G17-session-ccsession.md"
    other = "docs/reference/made-up.md"
    code, page = read(full, code_file), read(full, guide)
    example = next(x for x in code.split("\n") if "all reduce to" in x)
    # The old ids come from the example itself, so no model is named here.
    olds = sorted(set(re.findall(r"claude-[a-z]+-\d-\d(?!\d)", example)))
    assert len(olds) == 2
    changes = [
        change_of(dict(record, upstream_id=f"{o}-next", predecessor=o), None, "Next")
        for o in olds
    ]

    def found():
        files = (code_file, guide, other)
        rows = update_models._mentions(full, changes)
        return [i for i in rows if i["file"] in files]

    rows = found()
    assert [i["file"] for i in rows].count(code_file) == 3
    assert [i["file"] for i in rows].count(guide) == 1
    assert not [i for i in rows if i["required"]]

    stand_in = next(x for x in page.split("\n") if olds[0] in x)
    (full / other).parent.mkdir(parents=True, exist_ok=True)
    commit(full, other, example + "\n" + stand_in + "\n")
    commit(full, code_file, code + f'DEFAULT = "{olds[0]}"\n')
    commit(full, guide, page.replace(stand_in, f"{stand_in} Also `{olds[1]}`."))
    required = [(i["file"], i["text"]) for i in found() if i["required"]]
    assert {f for f, _ in required} == {code_file, guide, other}
    assert [t for f, t in required if f == code_file] == [f'DEFAULT = "{olds[0]}"']
    assert len([t for f, t in required if f == other]) == 2


def check_rows(result):
    """(file, the line it points at) of every declared check in the checklist."""
    checks = (
        *update_models.ANY_CHANGE_CHECKS,
        *update_models.ADDITION_CHECKS,
        *update_models.NEW_FAMILY_CHECKS,
    )
    whys = {why for _, _, why in checks}
    return [i for i in result["checklist"] if i["why"] in whys]


def declared(*tables):
    return sorted((name, why) for table in tables for name, _, why in table)


@pytest.mark.parametrize("family", ["gpt", "zeta"])
def test_an_addition_lists_each_check_it_can_fail(full, tmp_path, monkeypatch, family):
    _, record = addition(full, 1)
    values = {record["upstream_id"]: nova_extras(**{"class": family})}
    monkeypatch.setattr(update_models, "run_tests", outcomes(1))
    code, _, result = decide(tmp_path, full, [record], *extras_file(tmp_path, values))
    assert code == 0, result["records"]
    tables = [update_models.ANY_CHANGE_CHECKS, update_models.ADDITION_CHECKS]
    if family == "zeta":  # no other model has this family
        tables.append(update_models.NEW_FAMILY_CHECKS)
    rows = check_rows(result)
    assert sorted((i["file"], i["why"]) for i in rows) == declared(*tables)
    entries = [entry for table in tables for entry in table]
    for row in rows:
        # Every marker finds its line in today's files, and the row stays open.
        owner = update_models.OUTPUT_OF.get(row["file"], row["file"])
        assert row["required"] and row["open"] and row["test"] == owner
        assert any(
            marker in row["text"]
            for name, marker, why in entries
            if (name, why) == (row["file"], row["why"])
        )
        assert read(full, row["file"]).split("\n")[row["line"] - 1] == row["text"]


def test_every_declared_check_finds_its_line():
    checks = (
        *update_models.ANY_CHANGE_CHECKS,
        *update_models.ADDITION_CHECKS,
        *update_models.NEW_FAMILY_CHECKS,
    )
    for name, marker, _ in checks:
        text = read(REPO_ROOT, name)
        assert sum(marker in line for line in text.split("\n")) == 1, marker


def test_a_replacement_lists_only_the_saved_resolutions(full, tmp_path, monkeypatch):
    _, _, record = astra(full)
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    _, _, result = decide(tmp_path, full, [record])
    rows = check_rows(result)
    assert sorted((i["file"], i["why"]) for i in rows) == declared(
        update_models.ANY_CHANGE_CHECKS
    )
    assert not any(i["open"] for i in rows), "a passing file closes its row"


def test_the_generated_resolutions_are_listed_kept_and_submitted(
    full, tmp_path, monkeypatch
):
    _, _, record = astra(full)
    saved = update_models.SAVED_RESOLUTIONS

    def row_of(result):
        (row,) = [i for i in result["checklist"] if i["file"] == saved]
        return row

    monkeypatch.setattr(update_models, "run_tests", outcomes(1))
    _, _, result = decide(tmp_path, full, [record])
    assert row_of(result)["open"] and saved not in result["manual_changes"]
    assert row_of(result)["test"] == update_models.CROSS_CALLER
    # The one file the recording writes, changed after the comparison.
    text = read(full, saved).replace('": "', '": "0', 1)
    (full / saved).write_text(text, encoding="utf-8")
    for code, is_open in ((1, True), (0, False)):
        monkeypatch.setattr(update_models, "run_tests", outcomes(code))
        _, _, result = decide(tmp_path, full, [record])
        assert row_of(result)["open"] is is_open
        assert saved in result["manual_changes"]
        assert read(full, saved) == text


@pytest.mark.parametrize("higher", ["release", "development"])
def test_renamed_branch_roles_drive_the_version_comparison(full, higher):
    _, _, record = astra(full)
    names = {"release": "stable", "development": "trunk"}
    roles = read(full, update_models.BRANCH_ROLES)
    for role, name in names.items():
        roles = re.sub(rf"({role} = )\S+", rf"\g<1>{name}", roles)
    commit(full, update_models.BRANCH_ROLES, roles)
    picker = read(full, update_models.PICKER)
    version = json.loads(picker)["version"]
    for role, name in names.items():
        ahead = "2099-02-01.1" if role == higher else "2099-01-01.1"
        commit(full, update_models.PICKER, picker.replace(version, ahead, 1))
        git(full, "update-ref", f"refs/remotes/origin/{name}", "HEAD")
    commit(full, update_models.PICKER, picker)
    context = update_models.Context(full, [change_of(record, "x", "y")], DAY)
    assert update_models._next_version(context, version) == "2099-02-01.2"
    assert [ref.split("/")[1] for ref in context.compared] == ["stable", "trunk"]


@pytest.mark.parametrize("roles", [None, "[roles]\n\tdevelopment = trunk\n"])
def test_a_missing_branch_role_holds_the_change(full, tmp_path, roles):
    _, _, record = astra(full)
    if roles is None:
        git(full, "rm", "-q", update_models.BRANCH_ROLES)
        git(full, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "gone")
    else:
        commit(full, update_models.BRANCH_ROLES, roles)
    assert hold(tmp_path, full, [record]) == "version_reference_missing"


def test_only_the_dated_sections_of_a_guide_are_history(full):
    old, _, record = astra(full)
    name = "docs/reference/made-up.md"
    text = "\n".join(
        [
            "## Rules",
            f"Use `{old}`.",  # 2: live
            "## What was observed on 2026-11-30",
            f"`{old}` answered.",  # 4
            "## Routes",
            "",
            "The first three were run on 2026-12-01 in a fresh session.",
            f"`{old}` answered.",  # 8
            "### Window of a route",
            f"`{old}` has 850,000.",  # 10: live
            "## Commands",
            "```bash",
            "# observed on 2026-12-01",  # a comment, not a heading
            f"run {old}",  # 14: live
            "```",
        ]
    )
    (full / name).parent.mkdir(parents=True, exist_ok=True)
    commit(full, name, text + "\n")
    change = change_of(record, old, "Example")
    found = [i for i in update_models._mentions(full, [change]) if i["file"] == name]
    assert [i["line"] for i in found if i["required"]] == [2, 10, 14]
    assert [i["line"] for i in found if not i["required"]] == [4, 8]


def test_a_fresh_run_on_an_applied_change_requires_no_record(
    full, tmp_path, monkeypatch
):
    old, _, record = astra(full)
    monkeypatch.setattr(update_models, "run_tests", outcomes())
    assert decide(tmp_path, full, [record])[0] == 0
    git(full, "add", "-A")
    git(full, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "done")
    other = tmp_path / "second"
    other.mkdir()
    code, _, result = decide(other, full, [record])
    assert code == 0 and result["records"][0]["status"] == "already_applied"
    still = {i["file"] for i in open_items(result)}
    assert not [f for f in still if update_models.EVIDENCE.match(f)]
    assert still, "an edit a person has not made yet is still required"
